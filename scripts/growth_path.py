#!/usr/bin/env python3
"""The path from a search to a regular reader, one row a stage, measured by rule (2026-12-29).

WHY
---
The owner, 2026-12-29, shown that almost nobody comes back and the daily email had one sign-up in
four weeks: *"if the loop is not identifying the issues as you found out, can you update the
corresponding workflow to ensure it does?"* The analyst had reported both numbers that morning,
under "Issues filed: None". No goal could be set on them either: `growth_split.py`'s metric keys
were search, visitors and sessions, so every goal was about new people.

    found    of the 10 most-seen searches, how many rank in the top 5 (OBJECTIVE.md's lever)
    kundli   kundlis made, per engaged session
    signup   daily-email sign-ups, per engaged session
    return   the share of a day's readers who had been here before

The step between a landing page and the next one is `leave_check.py`'s, which picks one page a week.

HOW IT IS COUNTED
-----------------
Engaged sessions, not sessions: half of Direct is automated and stays 0 seconds. `return` leaves out
the sessions `ga4-cohorts*.json` flags as automated for the same reason; on 2026-12-29 the raw share
read 10.5% -> 8.9% and this one 11.8% -> 11.4%, so most of the fall was bots, not readers.
`target` is the smallest rise this much traffic can tell from chance (this window against the next
one, one-sided 5%, 80% power), so meeting it means something. An event can fire twice in a session,
so `kundli` and `signup` are rates, close to a share and not exactly one.

A stage whose files are missing, or whose windows disagree, has `value: null`. Never guessed.
No model, no network. `growth_split.py` calls it; run alone it prints the table.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

STAGES = {"found": "of the 10 most-seen searches, how many rank in the top 5",
          "kundli": "kundlis made, per 100 engaged sessions",
          "signup": "daily-email sign-ups, per 100 engaged sessions",
          "return": "readers of a day who had been here before, % (automated visits left out)"}
#: stage -> the metric_key a goal on it names (growth_split.METRIC_KEYS)
KEYS = {"found": "objective_top5", "kundli": "kundlis_28d", "signup": "email_signups_28d",
        "return": "returning_share_28d"}
Z = 1.645 + 0.842            # one-sided 5%, 80% power, as leave_check.py


def _num(x) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def _load(mdir: Path, name: str) -> dict:
    try:
        doc = json.loads((Path(mdir) / name).read_text())
    except (OSError, ValueError):
        return {}
    return doc if isinstance(doc, dict) else {}


def _event(events: dict, name: str) -> int | None:
    """The count, 0 when a complete listing does not hold the event, None when it cannot say."""
    e = (events.get("journey_events") or {}).get(name)
    if isinstance(e, dict) and _num(e.get("count")):
        return e["count"]
    rows = events.get("rows")
    if not isinstance(rows, list):
        return None
    hit = [r.get("count") for r in rows if isinstance(r, dict) and r.get("event") == name]
    return hit[0] if hit else (None if events.get("truncated") is not False else 0)


def _returning(trend: dict, which: str, window_key: str, cohorts: dict) -> tuple[int, int] | None:
    """(returning user-days, user-days that were not automated) for one window."""
    r = (trend.get("returning") or {}).get(which) or {}
    window, channels = trend.get(window_key), cohorts.get("channels")
    if r.get("status") != "ok" or not window or cohorts.get("window") != window or not isinstance(channels, list):
        return None
    bots = sum(c.get("zero_cohort_sessions") or 0 for c in channels)
    of = (r.get("active_user_days") or 0) - bots
    return (r["user_days"], of) if _num(r.get("user_days")) and of > 0 else None


def _target(count: int, of: int) -> float:
    p = (count + 2) / (of + 4)            # never 0, where the spread would read as none
    return min(100.0, 100 * (count / of + Z * math.sqrt(p * (1 - p) * 2 / of)))


def stages(mdir: Path) -> list[dict]:
    from growth_split import objective_top5  # noqa: PLC0415 -- growth_split imports this module too
    trend, events = _load(mdir, "ga4-trend.json"), _load(mdir, "ga4-events.json")
    totals = ((trend.get("totals") or {}).get("current") or {})
    engaged = totals.get("engaged_sessions")
    rows = {s: {"stage": s, "what": w, "metric_key": KEYS[s], "value": None, "previous": None,
                "target": None, "count": None, "of": None, "window": trend.get("window")}
            for s, w in STAGES.items()}
    top = objective_top5(Path(mdir))
    if top:
        rows["found"] |= {"value": top["value"], "count": top["value"], "of": top["of"],
                          "target": min(top["value"] + 1, top["of"]), "window": top["window"]}
    for stage, event in (("kundli", "kundli_generated"), ("signup", "subscribe_completed")):
        n = _event(events, event)
        if n is not None and _num(engaged) and 0 < n + 1 <= engaged and events.get("window") == trend.get("window"):
            rows[stage] |= {"value": round(100 * n / engaged, 1), "count": n, "of": engaged,
                            "target": round(_target(n, engaged), 1)}
    now = _returning(trend, "current", "window", _load(mdir, "ga4-cohorts.json"))
    before = _returning(trend, "previous", "window_prev", _load(mdir, "ga4-cohorts-prev.json"))
    if now:
        rows["return"] |= {"value": round(100 * now[0] / now[1], 1), "count": now[0], "of": now[1],
                           "target": round(_target(*now), 1)}
        if before:
            rows["return"]["previous"] = round(100 * before[0] / before[1], 1)
    for r in rows.values():       # the same two numbers in the metric_key's own unit, for a goal to copy
        counts = r["stage"] in ("kundli", "signup") and r["value"] is not None
        r["key_now"] = r["count"] if counts else r["value"]
        r["key_target"] = math.ceil(r["target"] * r["of"] / 100) if counts else r["target"]
    return list(rows.values())


def metrics(mdir: Path) -> dict[str, float]:
    """The metric keys growth_split.py did not have. Absent when the stage cannot be read."""
    return {r["metric_key"]: r["key_now"] for r in stages(mdir)
            if r["stage"] != "found" and r["value"] is not None}


def table(rows: list[dict]) -> str:
    lines = ["| stage | what | now | before | target | counted |", "|---|---|---:|---:|---:|---|"]
    for r in rows:
        show = [("not read" if r["value"] is None else r["value"]),
                "" if r["previous"] is None else r["previous"], "" if r["target"] is None else r["target"]]
        counted = "" if r["value"] is None else f"{r['count']} of {r['of']}"
        lines.append(f"| `{r['stage']}` | {r['what']} | " + " | ".join(map(str, show)) + f" | {counted} |")
    return "\n".join(lines)


if __name__ == "__main__":
    print(table(stages(Path(sys.argv[1] if len(sys.argv) > 1 else "measurements"))))
