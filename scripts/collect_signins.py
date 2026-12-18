#!/usr/bin/env python3
"""Export the server's own per-day count of successful sign-ins (#1861).

WHY THIS EXISTS
---------------
GA4 `login` is the only sign-in count the analyst can read, and it cannot be its own
control: it is a browser event, so a blocked tag or a broken client call reads as "no
sign-ins". POST /auth/google now writes a `signin` event after a verified sign-in (the
event log is the 30-day GCS log /admin/insights reads); this collector counts them per
UTC day and writes COUNTS ONLY.

WHAT THE NUMBER IS, AND IS NOT (read before comparing it to anything)
It counts successful POST /auth/google sign-ins, NOT unique users: a returning user on a
new session counts again. The same text is written into the file as `semantics`.

NULL IS UNKNOWN, NEVER 0. `storage.get` returns None for both "no blob" and "GCS error", so
a day with no events of ANY type cannot be told from a read failure and is null. A day at
the events cap (`events._MAX_EVENTS_PER_DAY`) dropped its oldest rows and is null too. A
day before SIGNIN_EVENT_FROM is null even when it has other events: the event did not
exist yet, so a zero there would be a lie.

PRIVACY. The event is written with no email and no data (the route passes only the type),
and events hold other types' emails and identity hashes. They are read in memory and only
integers and constant strings are written; no event field is ever copied through. This
script never reads users.json.

RETENTION. The log keeps `events.EVENT_RETENTION_DAYS` = 30 days, so the file is a rolling
window of at most 30 days. Older history lives only in the git history of this file.

Needs BHAGYA_STORAGE_BUCKET and GCS read access. On any failure it writes nothing and
exits 1, so the previous file stands. Read-only, idempotent, ~one GCS read per day,
sequential, none on a request path, 0 LLM tokens.

EXIT CODES: 0 written   1 could not read events (nothing written)   2 bad args
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

DAYS = 30
# events.EVENT_RETENTION_DAYS; `recent()` clamps silently, so the stated window must not exceed it.
MAX_DAYS = 30
_FALLBACK_CAP = 5000  # events._MAX_EVENTS_PER_DAY, if the private name ever moves

# First FULL UTC day after the route change deployed. PR #1893 merged 2026-12-15T14:10Z, so
# the first full UTC day is 2026-12-16; 2026-12-17 is deliberately one day conservative (the
# deploy lands part-way through a day, so the merge day under-counts). Days before this are
# null, never 0.
SIGNIN_EVENT_FROM = "2026-12-17"

SEMANTICS = (
    "Counts successful POST /auth/google sign-ins written as `signin` events, NOT unique "
    "users: a returning user on a new session counts again. The file is a rolling window of "
    "at most 30 days (events.EVENT_RETENTION_DAYS); older history exists only in the git "
    "history of this file. Days before `instrumented_from` are null, never 0 (the event "
    "did not exist yet), as are days with no events of any type and days at the per-day "
    "event cap. Compare to GA4 `login` only over non-null days. GA4's default window starts "
    "30 days back, so it never fits wholly inside this window: sum only the dates both "
    "cover. Days are UTC."
)


def _cap() -> int:
    try:
        from astro_ai import events  # noqa: PLC0415 -- needs src/ on the path
        return int(events._MAX_EVENTS_PER_DAY)
    except Exception:  # noqa: BLE001
        return _FALLBACK_CAP


def _read(days: int) -> list[dict]:
    # Runs on UTC hosts (CI); `events.recent` windows on the host's LOCAL date, which the
    # UTC day labels in `build` assume is the same day (#1408, accepted and documented).
    if not os.environ.get("BHAGYA_STORAGE_BUCKET"):
        raise RuntimeError("BHAGYA_STORAGE_BUCKET is unset")
    from astro_ai import events  # noqa: PLC0415 -- needs src/ on the path
    # All types (so "the day has any blob" is derivable) and an effectively
    # unbounded limit: limit=10_000 would silently drop the OLDEST days.
    return events.recent(types=None, limit=10**9, days=days)


def _sum(vals: list[int | None]) -> int | None:
    known = [v for v in vals if v is not None]
    total = sum(known)
    # Nothing known but something unknown is unknown, not a quiet 0.
    if total == 0 and len(known) < len(vals):
        return None
    return total


def build(evts: list[dict], now: datetime, days: int) -> dict:
    today = now.astimezone(timezone.utc).date()
    dates = [(today - timedelta(days=i)).isoformat() for i in range(days - 1, -1, -1)]
    any_events = {d: 0 for d in dates}
    signins = {d: 0 for d in dates}
    for e in evts:
        d = str(e.get("ts") or "")[:10]
        if d not in any_events:
            continue
        any_events[d] += 1
        if e.get("type") == "signin":
            signins[d] += 1
    cap = _cap()
    rows = []
    for d in dates:
        if d < SIGNIN_EVENT_FROM or any_events[d] == 0 or any_events[d] >= cap:
            rows.append({"date": d, "signins": None})
        else:
            rows.append({"date": d, "signins": signins[d]})
    return {
        "generated_at": now.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "window": {"from": dates[0], "to": dates[-1]},
        "retention_days": MAX_DAYS,
        "instrumented_from": SIGNIN_EVENT_FROM,
        "today_partial": True,
        "semantics": SEMANTICS,
        "days": rows,
        "totals": {
            "signins": _sum([r["signins"] for r in rows]),
            "days_unknown": sum(1 for r in rows if r["signins"] is None),
            "instrumented_from": SIGNIN_EVENT_FROM,
        },
    }


def main(argv: list[str], reader: Callable[[int], list[dict]] = _read,
         now: datetime | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", required=True)
    ap.add_argument("--days", type=int, default=DAYS)
    try:
        a = ap.parse_args(argv[1:])
    except SystemExit:
        return 2
    if not 1 <= a.days <= MAX_DAYS:
        print(f"--days must be 1..{MAX_DAYS} (the event log keeps {MAX_DAYS} days)")
        return 2
    try:
        evts = reader(a.days) or []
    except Exception as exc:  # GCS auth, network, a missing bucket: say so, write nothing
        print(f"::warning::sign-ins not read ({exc.__class__.__name__}: "
              f"{str(exc)[:160]}); the previous signins.json stands")
        return 1
    doc = build(evts, now or datetime.now(timezone.utc), a.days)
    if all(r["signins"] is None for r in doc["days"]):
        print("::warning::no day of the window had a usable count -- not written (that is "
              "a reading error or a window before instrumentation, not zero sign-ins); "
              "the previous signins.json stands")
        return 1
    Path(a.out).write_text(json.dumps(doc, indent=1) + "\n")
    t = doc["totals"]
    print(f"signins {doc['window']['from']}..{doc['window']['to']}: "
          f"{t['signins']}, days unknown {t['days_unknown']}, "
          f"instrumented from {t['instrumented_from']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
