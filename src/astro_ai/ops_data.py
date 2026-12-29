"""Everything /admin/ops renders: committed measurements, plus a live backlog.

Issues: #335 (the page), #345 (the team panel), #353 (the live backlog).

WHERE THE DATA COMES FROM, AND WHY IT IS NOT READ FROM DISK IN PRODUCTION
------------------------------------------------------------------------
`agent-measure` commits three files under `measurements/` (#338):

    loop.json    one row per completed `agent-work` cycle
    cost.json    one row per vendor; `monthly_usd` is null where unreadable
    issues.json  the open backlog with a derived area/type/priority, and its
                 28-day opened/closed `trend` (scripts/issue_flow.py)

The Docker image copies only `src/`, so **none of these files exist in the
deployed container** — the architect recorded that caveat on #338 before the
page was written. So this module reads from disk when a `measurements/`
directory is present (a developer's checkout, and the tests) and otherwise
fetches the files over HTTPS from the repository's committed `main`.

ONE PANEL IS LIVE: THE BACKLOG (#353)
-------------------------------------
Open issues are fetched from the GitHub API on the request, with the committed
`issues.json` as the fallback, because that panel is the only one where a live
read is affordable and the only one where staleness actively misleads:

    open issues          1 request    1.08 s      <- live
    agent performance   46 requests     38 s
    loop measurements   48 requests     92 s

The page always says which it is showing -- "live" or "as of 9h ago" -- and a
fallback raises its own amber alert, because a silent downgrade to yesterday's
count is the failure this page exists to catch rather than commit.

Every loader returns `None` on any failure instead of raising. A monitoring
page that 500s because one of its panels has no data is worse than a page that
renders the other three and says so — and a panel that silently shows zeros
would be the exact failure this page exists to catch (#313: four defects each
hid behind a green or absent status).

NO NUMBER ON THIS PAGE IS COMPUTED TWICE
----------------------------------------
The counts handed to the template are derived here from the same rows the
template lists, so a headline can never disagree with the list beneath it.
`cost.json`'s nulls are passed through as null; this module never coerces an
unknown cost to 0, and never sums a column containing one.
"""

from __future__ import annotations

import json
import logging
import math
import os
import threading
import time
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from astro_ai import hot_cache, issue_backlog, ops_today

log = logging.getLogger(__name__)

#: Files this page reads, in the order the template presents them.
FILES = ("loop.json", "cost.json", "issues.json", "agents.json",
         "ga4-daily.json", "gsc-daily.json",
         "gsc-trend-page.json", "gsc-trend-query.json", "index-status.json", "growth.json",
         "workflow-runs.json", "lessons.json", "gate_failures.json", "llm-usage.json")

#: Committed `main` of the repository the agents work in. Raw content, so no
#: API token and no API rate limit — raw.githubusercontent.com is a CDN.
RAW_BASE = os.environ.get(
    "OPS_RAW_BASE",
    "https://raw.githubusercontent.com/mahAnuj/astro-ai/main/measurements",
)

#: Short, because this runs inside a request. A slow fetch renders an empty
#: panel with a reason rather than holding the page open.
HTTP_TIMEOUT = float(os.environ.get("OPS_HTTP_TIMEOUT", "4"))

#: The files change at most twice a day (the `agent-measure` commit), so a
#: per-process cache this long costs nothing and keeps a reload instant.
CACHE_TTL = float(os.environ.get("OPS_CACHE_TTL", "300"))

#: The repository whose open issues ARE the backlog.
GH_REPO = os.environ.get("OPS_GH_REPO", "mahAnuj/astro-ai")

#: Live backlog, on by default. "0" pins the page to the committed snapshot —
#: what the tests set, and what an environment with no egress wants.
LIVE_ISSUES = os.environ.get("OPS_LIVE_ISSUES", "1") != "0"

#: Live "today" tiles, on by default. Same switch shape as LIVE_ISSUES: "0"
#: pins the three tiles to the committed snapshot, which is what the tests set
#: and what an environment with no egress wants.
LIVE_TODAY = os.environ.get("OPS_LIVE_TODAY", "1") != "0"

#: Optional. A token raises the API budget from 60/hour shared across every
#: tenant on this egress IP to 5,000/hour for this app alone. The live path
#: works without one — it just has less headroom before it falls back.
GH_TOKEN = os.environ.get("OPS_GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or None

#: Asia/Kolkata. The owner reads this page in IST and the schedules are
#: documented in IST ("04:30 IST, after the rolling cap resets"), so every
#: clock time rendered is IST. Fixed offset: India has no DST.
IST = timezone(timedelta(hours=5, minutes=30))

#: PROVIDER route -> the cached FEATURE it serves, for the rows where the two
#: names differ (#473). Everything else is its own feature and needs no entry.
#:
#: The split is real, not cosmetic. `llm.generate_rashifal` fans ONE cached
#: `rashifal` document out to TWELVE `rashifal_single` provider calls, so a
#: token figure attributed per cached request understates the job 12x before
#: any estimate is involved -- which is half of why the old panel read 7,692
#: input tokens for a job that measures ~38,500.
#:
#: tests/test_token_budget_measured.py scans both layers out of the source and
#: fails on any provider route that is neither a feature name nor listed here,
#: so a new route cannot arrive unmapped and silently lose its tokens.
PROVIDER_ROUTE_FEATURE = {
    "rashifal_single": "rashifal",
    "dasha": "dasha_deep_dive",
}

#: The two `agent-work` crons, as UTC hour/minute, from .github/workflows.
#: Used only to say when the next cycle is due.
CRONS_UTC = ((23, 0), (11, 0))

_cache: dict[str, tuple[float, Any]] = {}


def measurements_dir() -> Path | None:
    """The repository's `measurements/` directory, or None in the container.

    `OPS_MEASUREMENTS_DIR` wins when set (the tests set it). Otherwise walk up
    from this file looking for a directory named `measurements` that contains
    at least one of the files we want — a bare empty directory would otherwise
    shadow the HTTP path and leave every panel blank.
    """
    override = os.environ.get("OPS_MEASUREMENTS_DIR")
    if override:
        p = Path(override)
        return p if p.is_dir() else None
    for parent in Path(__file__).resolve().parents:
        cand = parent / "measurements"
        if cand.is_dir() and any((cand / f).is_file() for f in FILES):
            return cand
    return None


def _as_object(name: str, data: Any, where: str) -> dict | None:
    """`data` if it is a JSON object, else None with a log line (#1542).

    Every reader below calls `.get` on what `_fetch` returns, and `[1]`, `"x"` and
    `5` all parse: a hand-edited or half-written file of the wrong top level type
    was an AttributeError out of `snapshot()` and a 500 on every tab. Rejecting it
    here, at the one choke point, covers the views nobody has checked yet. The log
    names the file and the type, never the content.
    """
    if isinstance(data, dict):
        return data
    log.warning("ops_data: %s from %s is a %s, not a JSON object",
                name, where, type(data).__name__)
    return None


def _fetch(name: str) -> dict | None:
    """One file, disk first then HTTPS. A JSON object, or None on any failure, with a log line."""
    now = time.monotonic()
    hit = _cache.get(name)
    if hit and now - hit[0] < CACHE_TTL:
        return hit[1]

    data = None
    local = measurements_dir()
    if local is not None and (local / name).is_file():
        try:
            data = _as_object(name, json.loads((local / name).read_text()), "disk")
        except (OSError, ValueError) as exc:
            log.warning("ops_data: %s on disk is unreadable: %s", name, exc)
    if data is None:
        url = f"{RAW_BASE}/{name}"
        try:
            with urllib.request.urlopen(url, timeout=HTTP_TIMEOUT) as resp:  # noqa: S310
                data = _as_object(name, json.loads(resp.read().decode("utf-8")), "HTTPS")
        # DELIBERATELY BROAD, for the reason recorded on `_live_today`: the
        # four-type tuple read as exhaustive and was not.
        # `http.client.IncompleteRead` inherits from HTTPException and is none
        # of these, so it escaped and 500'd the WHOLE /admin/ops page.
        #
        # QA round 2 found this reader still narrow after the two live-API
        # callers were widened, and it is the HOTTER path: in the container
        # there is no `measurements/` directory, so EVERY file on a cold render
        # -- loop.json, issues.json, cost.json, agents.json, the ga4/gsc pair --
        # comes through here over HTTPS. Reproduced: a truncated read gave
        # `GET /admin/ops -> 500` with the traceback ending in this line, where
        # the docstring promises "None on any failure, with a log line". The
        # commit that widened the other two presented the class as closed.
        except Exception as exc:  # noqa: BLE001 -- see above
            log.warning("ops_data: could not fetch %s: %s", url, exc, exc_info=True)
            data = None

    if data is not None:
        _cache[name] = (now, data)
    return data


_live_cache: tuple[float, dict] | None = None

#: SINGLE-FLIGHT, one lock PER CACHE (#450). `routes/admin.py` runs `snapshot`
#: under `asyncio.to_thread`, so these are real threads, and the `await` that
#: yields while one render is inside the thread lets a second request see the
#: cache still empty and start its own full set of reads. Measured by
#: `tests/test_ops_single_flight.py` before the fix, 4 cold threads: 4 backlog
#: requests (one render's worth is 1), 8 today-tile requests (2), 12 for the
#: whole snapshot (3). The ceiling is 60/hour on a shared egress IP.
#:
#: A threading.Lock, not an asyncio.Lock: the callers are threads, and an
#: asyncio lock held across `to_thread` would guard nothing inside it. The
#: waiter blocks (up to HTTP_TIMEOUT per request) and then reads the warm cache.
#:
#: SEPARATE LOCKS, NOT ONE, for the reason the two caches are separate: a 403
#: or a slow read on one must not blank or delay the other. Always taken with
#: `with`, so an exception cannot leave a waiter hanging.
_live_lock = threading.Lock()


def _live_issues(objective: str) -> dict | None:
    """The backlog from the GitHub API, shaped exactly like issues.json.

    WHY THIS PANEL IS LIVE AND THE OTHERS ARE NOT
    ---------------------------------------------
    Because it is the only one that can be. Measured 2026-10-15:

        open issues          1 request    1.08 s
        agent performance   46 requests     38 s
        loop measurements   48 requests     92 s

    The backlog is one call; the other two walk workflow runs and their logs.
    `collect_agent_performance` is 1 workflow list + 2 run queries x 15 active
    workflows + up to 15 commit lookups -- ONE render would spend 46 of the
    60/hour unauthenticated budget, and the cheap shortcut does not exist:
    `/actions/runs?per_page=100` is one request but its newest 100 runs cover
    11 of 15 workflows, and the four it misses are the dormant ones, which are
    exactly the ones worth an alert.

    That panel could not be computed here at any price anyway: `liveness()`
    reads `.github/workflows/*.yml` and `schedule_since()` shells out to
    `git log`, and the image copies `src/` and three files.

    And the backlog is the panel where staleness actually misleads. On
    2026-10-14 the page read `66 open` against 65 actual and the number looked
    WRONG rather than OLD -- which is the whole reason `_age` exists. A count
    that disagrees with GitHub by two is worse than a count that admits it is
    a day behind, and both are worse than the right number.

    Returns None on ANY failure, including a 403 from a rate limit spent by
    another tenant on the same egress IP. The caller then renders the committed
    snapshot and labels it, so a failure here costs freshness, never the panel.
    """
    hit = _issues_fresh(time.monotonic())
    if hit:
        return hit[1]
    # Re-check under the lock: whoever held it before us has usually filled
    # the cache by the time we get in, and then this costs no request at all.
    with _live_lock:
        return _live_issues_locked(objective)


def _issues_fresh(now: float) -> tuple[float, dict] | None:
    """The cache entry if it is inside the TTL, else None. One copy, because
    the fast path and the re-check under the lock must never disagree."""
    if _live_cache and now - _live_cache[0] < CACHE_TTL:
        return _live_cache
    return None


def _live_issues_locked(objective: str) -> dict | None:
    """The body of `_live_issues`. Caller holds `_live_lock`."""
    global _live_cache
    # A fresh clock reading: the wait for the lock can be a whole fetch long.
    now = time.monotonic()
    hit = _issues_fresh(now)
    if hit:
        return hit[1]
    try:
        issues = issue_backlog.fetch_live(
            GH_REPO, timeout=HTTP_TIMEOUT, token=GH_TOKEN)
        # The objective comes from the committed snapshot: it lives in
        # OBJECTIVE.md, which the container does not have. Fetching the
        # backlog live does not make that file appear.
        doc = issue_backlog.build(issues, repo=GH_REPO, objective=objective)
    except Exception as exc:  # noqa: BLE001
        # Broad for the same reason as `_live_today` below, and it is the same
        # page: the old (URLError, OSError, ValueError, KeyError) tuple missed
        # `http.client.IncompleteRead` and anything else outside OSError, and
        # an escape here 500s the whole control room to protect one panel.
        log.warning("ops_data: live backlog unavailable, using the snapshot: %s",
                    exc, exc_info=True)
        return None
    _live_cache = (now, doc)
    return doc


#: (monotonic stamp, the IST day it describes, the answer or None).
#:
#: THE DAY IS PART OF THE KEY. Without it the entry survives IST midnight and
#: the page reports YESTERDAY's merges and failures as "today, live" for up to
#: CACHE_TTL. The tiles are bucketed by IST day and 00:00 IST is 18:30 UTC, so
#: the boundary falls in the middle of an ordinary working afternoon in UTC --
#: it is not a quiet hour anyone would notice it in.
#:
#: None IS CACHED TOO. A failure that is not remembered costs one request per
#: render forever, and the overwhelmingly likely failure here is a 403 from the
#: 60/hour unauthenticated budget -- so not caching it is what keeps the budget
#: spent. Re-asking on every reload is how an outage becomes a self-inflicted
#: one.
_today_cache: tuple[float, str, dict | None] | None = None

#: Single-flight for `_today_cache`; see `_live_lock` for why it is a
#: threading.Lock and why it is not shared with that one.
_today_lock = threading.Lock()


def _live_today(day_start: datetime) -> dict | None:
    """Today's shipped and failed counts from the API. None on ANY failure.

    Separate cache from `_live_issues` because the two have different failure
    modes and sharing one would make a 403 on either blank both panels.

    The caller renders the committed snapshot when this returns None and says
    so on the page, so a failure here costs freshness, never the tiles.
    """
    day = day_start.isoformat()
    hit = _today_fresh(day, time.monotonic())
    if hit:
        return hit[2]
    # Re-check under the lock -- see `_live_lock`. A cached None is a hit too,
    # so waiters behind a failed first read are served the failure rather than
    # each re-asking a budget that has just been refused.
    with _today_lock:
        return _live_today_locked(day_start, day)


def _today_fresh(day: str, now: float) -> tuple[float, str, dict | None] | None:
    """The cache entry if it describes `day` and is inside the TTL, else None.

    Returns the ENTRY, not its payload, because a cached None is a hit and
    `if payload:` would read it as a miss. One copy, as `_issues_fresh`."""
    if (_today_cache and _today_cache[1] == day
            and now - _today_cache[0] < CACHE_TTL):
        return _today_cache
    return None


def _live_today_locked(day_start: datetime, day: str) -> dict | None:
    """The body of `_live_today`. Caller holds `_today_lock`."""
    global _today_cache
    now = time.monotonic()
    hit = _today_fresh(day, now)
    if hit:
        return hit[2]
    try:
        doc = ops_today.fetch_today(
            GH_REPO, day_start, timeout=HTTP_TIMEOUT, token=GH_TOKEN)
    except Exception as exc:  # noqa: BLE001 -- see below
        # DELIBERATELY BROAD, and the docstring above is the contract: None on
        # ANY failure. The previous tuple was
        # (URLError, OSError, ValueError, KeyError), which reads as
        # exhaustive and is not: `http.client.IncompleteRead` -- a truncated
        # response, the ordinary failure of a long-poll over a flaky link --
        # inherits from HTTPException and is none of those four, so it escaped
        # and 500'd the WHOLE /admin/ops page rather than one tile.
        #
        # The asymmetry is what decides it. Letting an exception through here
        # takes down the one page you open when the system is broken, to
        # protect a freshness nicety; catching it costs a stale label that the
        # page already prints. `exc_info` keeps the bug visible in the log,
        # which is what a broad catch usually throws away.
        log.warning("ops_data: live today unavailable, using the snapshot: %s",
                    exc, exc_info=True)
        _today_cache = (now, day, None)
        return None
    _today_cache = (now, day, doc)
    return doc


def _ist(ts: str | None) -> datetime | None:
    """Parse an ISO-8601 Z timestamp into IST. None stays None.

    TypeError too: a measurement file is read as found, and `started: 123`
    raised out of `strptime` and took the whole control room with it (#1492).
    """
    if not ts:
        return None
    try:
        return datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ").replace(
            tzinfo=timezone.utc).astimezone(IST)
    except (ValueError, TypeError):
        return None


def next_cycle_ist(now: datetime | None = None) -> datetime:
    """When the next scheduled `agent-work` cycle is due, in IST.

    GitHub runs a cron late under load — the 23:00 UTC leg fired at 01:41 UTC
    on 2026-10-14 — so the page labels this "due", never "will run at".
    """
    now = now or datetime.now(timezone.utc)
    best = None
    for day in (0, 1):
        for hh, mm in CRONS_UTC:
            cand = (now + timedelta(days=day)).replace(
                hour=hh, minute=mm, second=0, microsecond=0)
            if cand > now and (best is None or cand < best):
                best = cand
    assert best is not None
    return best.astimezone(IST)


#: Days the per-day loop table shows, newest first.
BY_DAY_LIMIT = 14


def _by_day(rows: list[dict], now_ist: datetime | None = None,
            limit: int = BY_DAY_LIMIT) -> list[dict]:
    """One row per IST day: what the loop ran, what it produced, how long the
    build lane sat idle. Replaces the cycle ribbon (2026-11-09).

    WHY A TABLE, NOT THE RIBBON
    ---------------------------
    The ribbon placed each cycle on a 24 h axis against two dashed cron lines
    (04:30 and 16:30 IST), built to show a cron firing LATE (#345, 2026-10-14).
    By 2026-11-09 `agent-work` had six cron slots and finished cycles chain the
    next one (`chain_cycle.py`), so most blocks had no slot to be late against
    and the two lines it still drew were wrong. The owner could not read a
    benefit off it. The question the page exists for is "is the loop earning
    its time", and per-day counts answer that directly.

    `shipped` splits into `shipped_loop` (the loop alone), `shipped_helped` (the
    owner, or a session pushing for them, merged it or committed to it) and
    `shipped_unread` (not yet known), from loop.json's `owner_helped`.

    `build_cycles` excludes QA rounds (`kind == 'qa-round'`), which run in their
    own lane. `idle_h` is the build lane's idle time: the day (only up to now,
    for today) minus the union of build-cycle intervals clipped to the day, so
    two overlapping runs are not double-counted. A row whose start cannot be
    parsed is counted but contributes no busy time.
    """
    days: dict[str, dict] = {}
    spans: dict[str, list[tuple[datetime, datetime]]] = {}
    for r in rows:
        d = r.get("date_ist")
        if not d:
            continue
        day = days.setdefault(d, {"date": d, "build_cycles": 0, "qa_rounds": 0,
                                  "shipped": 0, "shipped_loop": 0, "shipped_helped": 0,
                                  "shipped_unread": 0, "pr_open": 0, "nothing": 0,
                                  "failed": 0})
        outcome = r.get("outcome")
        if r.get("kind") == "qa-round":
            day["qa_rounds"] += 1
        else:
            day["build_cycles"] += 1
            started = _ist(r.get("started"))
            if started is not None:
                end = started + timedelta(minutes=float(r.get("minutes") or 0))
                spans.setdefault(d, []).append((started, end))
        if outcome == "shipped":
            day["shipped"] += 1
            # Who finished it (collect_loop_measurements.py `owner_helped`, 2026-11-09):
            # the owner pushes and merges loop PRs routinely, and a "shipped" count
            # that credited all of it to the loop overstated what the loop did alone.
            helped = r.get("owner_helped")
            key = ("shipped_helped" if helped is True else
                   "shipped_loop" if helped is False else "shipped_unread")
            day[key] += 1
        elif outcome == "pr open":
            day["pr_open"] += 1
        elif outcome == "nothing":
            day["nothing"] += 1
        elif outcome in ("failed", "unknown"):
            day["failed"] += 1
    out = []
    for d in sorted(days, reverse=True)[:limit]:
        start = datetime.strptime(d, "%Y-%m-%d").replace(tzinfo=IST)
        stop = start + timedelta(days=1)
        if now_ist is not None and start <= now_ist < stop:
            stop = now_ist
        busy, cur = 0.0, None
        for a, b in sorted((max(a, start), min(b, stop)) for a, b in spans.get(d, [])):
            if b <= a:
                continue
            if cur is None or a > cur[1]:
                if cur is not None:
                    busy += (cur[1] - cur[0]).total_seconds()
                cur = [a, b]
            else:
                cur[1] = max(cur[1], b)
        if cur is not None:
            busy += (cur[1] - cur[0]).total_seconds()
        span = max((stop - start).total_seconds(), 0)
        out.append({**days[d], "busy_h": round(busy / 3600, 1),
                    "idle_h": round(max(span - busy, 0) / 3600, 1)})
    return out



#: Stack order, bottom up: results first, waste on top.
_CHART_SEGS = (("shipped_loop", "loop", "shipped, loop alone"),
               ("shipped_helped", "helped", "shipped, you helped"),
               ("shipped_unread", "unread", "shipped, not read yet"),
               ("pr_open", "open", "PR open"),
               ("nothing", "nothing", "nothing"),
               ("failed", "failed", "failed"))


def _by_day_chart(by_day: list[dict], *, width: int = 700, plot_h: int = 110,
                  strip_h: int = 18, gap: int = 2) -> dict | None:
    """SVG geometry for the per-day chart (2026-11-09: the owner asked for a graph
    instead of the table, to take less room). Computed here so the template holds
    no arithmetic, the rule `_loop_view` already follows.

    One column per day, oldest left. A column stacks the day's outcomes bottom up
    in `_CHART_SEGS` order -- one count per BUILD cycle except `failed`, which also
    counts failed QA rounds, as the table does. Under it a thin strip shows the
    build lane's busy hours out of 24: a different measure, so it gets its own
    track rather than a second axis. A 2px surface gap separates stacked segments.
    """
    if not by_day:
        return None
    days = list(reversed(by_day))
    ymax = max(4, max(sum(d.get(k, 0) for k, _, _ in _CHART_SEGS) for d in days))
    left, right = 26, 4
    slot = (width - left - right) / len(days)
    bar_w = max(min(slot * 0.62, 34), 6)
    strip_top = plot_h + 32
    cols = []
    for i, d in enumerate(days):
        x = left + i * slot + (slot - bar_w) / 2
        y = plot_h
        segs = []
        for key, cls, name in _CHART_SEGS:
            n = d.get(key, 0)
            if not n:
                continue
            h = n / ymax * plot_h
            y -= h
            segs.append({"cls": cls, "name": name, "n": n, "x": round(x, 2),
                         "y": round(y + gap / 2, 2), "w": round(bar_w, 2),
                         "h": round(max(h - gap, 1), 2)})
        busy = min(max(float(d.get("busy_h") or 0), 0), 24)
        bh = busy / 24 * strip_h
        unread = f", {d['shipped_unread']} not read yet" if d.get("shipped_unread") else ""
        tip = (f"{d['date']}: {d.get('build_cycles', 0)} build cycles, "
               f"{d.get('shipped', 0)} shipped ({d.get('shipped_helped', 0)} with your help{unread}), "
               f"{d.get('pr_open', 0)} PR open, {d.get('nothing', 0)} nothing, "
               f"{d.get('failed', 0)} failed, {d.get('qa_rounds', 0)} QA rounds; "
               f"busy {d.get('busy_h', 0)} h, idle {d.get('idle_h', 0)} h")
        cols.append({"date": d["date"], "label": d["date"][5:],
                     "show_label": i % 2 == (len(days) - 1) % 2,
                     "x": round(left + i * slot, 2), "slot": round(slot, 2),
                     "cx": round(x + bar_w / 2, 2), "bar_x": round(x, 2), "bar_w": round(bar_w, 2),
                     "segs": segs, "tip": tip,
                     "busy_y": round(strip_top + strip_h - bh, 2), "busy_h": round(bh, 2)})
    return {"w": width, "h": strip_top + strip_h + 4, "plot_h": plot_h, "left": left,
            "ymax": ymax, "mid": ymax // 2, "mid_y": round(plot_h - (ymax // 2) / ymax * plot_h, 2),
            "strip_top": strip_top, "strip_h": strip_h, "strip_mid": strip_top + strip_h / 2, "label_y": plot_h + 20, "cols": cols}


#: loop.json fields that only the cycle detail page reads (#1133 slice 3; the collector
#: fields land in 3b). `_loop_view` spreads `**r` into the rows the Runs tab serialises as
#: its `cycles` blob, so a new field there is paid per row on every Runs load: a 10-field
#: block on the 478 merged rows measured +197,414 B (+52%) on that blob. They are stripped
#: below, and `ops_cycle` reads them from the file itself. `ops_cycle.SECTIONS` says how
#: each is shown and `tests/test_ops_cycle.py` asserts the two agree; 3b's collector test
#: asserts its `EVIDENCE_FIELDS` equals this.
EVIDENCE_KEYS = frozenset({
    "pr_head_sha", "merge_sha", "merged_at", "merged_by", "merge_via", "chief_cleared",
    "qa_verdict_sha", "qa_verdict_id", "qa_verdict_at", "qa_verdict_by",
    "verify_run", "verify_conclusion", "verify_at",
})


def _loop_view(doc: dict | None, today_ist: str,
               live_today: dict | None = None,
               *, fell_back: bool = False,
               now_ist: datetime | None = None) -> dict:
    """Rows for the ribbon, plus the counts the tiles show.

    `started_ist_minutes` is minutes past IST midnight, which is what the
    ribbon positions a block by. Computed once here so the template holds no
    arithmetic.

    THE RIBBON AND THE TILES NOW HAVE DIFFERENT SOURCES, deliberately. The
    ribbon is 30 days of attributed cycles and can only come from the committed
    snapshot -- `collect_loop_measurements.py` spends 48 requests and 92
    seconds building it, which is not a thing to do inside a request. The three
    "today" tiles are two requests, so they are read live and `today_live` says
    which the reader is looking at.

    When `live_today` is None the tiles fall back to the snapshot, exactly as
    before. That path is still wrong in the way the module docstring of
    `ops_today` describes -- it can only ever see agent-work runs -- so the
    template labels it rather than presenting it as equivalent.
    """
    if not doc or not isinstance(doc.get("rows"), list):
        # Still surface live tiles when the snapshot is missing entirely: the
        # ribbon is what needs the file, the tiles are not.
        #
        # EVERY KEY THE OK PATH RETURNS IS PRESENT HERE, with an empty value.
        # The short version of this branch raised
        #   UndefinedError: 'dict object' has no attribute 'attribution'
        # at admin_ops.html:1161 -- a 500 on the WHOLE page, not a blank panel.
        # Reproduced 2026-10-18. The trigger is `loop.json` being unreadable,
        # which is precisely what `agent-measure` failing to commit leads to,
        # so the page was one missing file away from dying of the outage it
        # exists to report.
        return {"ok": False, "rows": [], "generated_at": None,
                "outcomes": {}, "attribution": {}, "days": [], "latest": None,
                "by_day": [], "by_day_chart": None,
                "today": [], "skipped_rows": 0,
                "today_live": live_today is not None,
                "today_shipped": (live_today or {}).get("shipped", []),
                "today_failed": (live_today or {}).get("failed", []),
                "today_truncated": bool((live_today or {}).get("truncated")),
                "shipped_truncated": bool((live_today or {}).get("shipped_truncated")),
                "failed_truncated": bool((live_today or {}).get("failed_truncated")),
                "fell_back": fell_back}
    # A row is kept only if it is a dict with a string `outcome`. This function
    # runs from `snapshot()` ("never raises") outside any try, so one truncated
    # or null row in the file was a 500 on every tab (#1492). A row with no
    # outcome is DROPPED, not tallied as "unknown": "unknown" is a measured
    # verdict and a truncated row has none. The count travels in `skipped_rows`
    # so the Overview footer can say how many were left out.
    rows = []
    skipped_rows = 0
    for r in doc["rows"]:
        if not isinstance(r, dict) or not isinstance(r.get("outcome"), str):
            skipped_rows += 1
            continue
        started = _ist(r.get("started"))
        date = r.get("date")
        rows.append({
            **{k: v for k, v in r.items() if k not in EVIDENCE_KEYS},
            "date_ist": (started.strftime("%Y-%m-%d") if started
                         else date if isinstance(date, str) else None),
            "time_ist": started.strftime("%H:%M") if started else "—",
            "started_ist_minutes": started.hour * 60 + started.minute if started else None,
        })
    today = [r for r in rows if r["date_ist"] == today_ist]
    return {
        "ok": True,
        "generated_at": doc.get("generated_at"),
        "rows": rows,
        "outcomes": dict(Counter(r["outcome"] for r in rows).most_common()),
        "attribution": dict(Counter(r.get("attribution") for r in rows).most_common()),
        "today": today,
        "skipped_rows": skipped_rows,
        # Live first, snapshot second. The snapshot numerators are kept as the
        # fallback and are NOT merged with the live ones -- two sources counting
        # different units into one tile is how a number stops meaning anything.
        "today_live": live_today is not None,
        # `.get` on this path too, finishing the job the `today_truncated`
        # comment below started. These two read `live_today["shipped"]` while
        # the no-snapshot branch above read `.get(..., [])` off the same dict,
        # so the two branches disagreed about how much they trusted it — and
        # the branch that trusted was the one that runs on every ordinary
        # render. `_loop_view` is called from `snapshot()`, whose docstring is
        # "Never raises", OUTSIDE any try: a KeyError here is not a blank tile,
        # it is a 500 on the whole control room. Blanking one tile is the
        # failure mode this module already chose everywhere else.
        # The fallback rows come from measurements/loop.json, which holds
        # agent-work CYCLES and nothing else -- so every one of them is loop
        # work by definition and is tagged as such. Without this the split
        # silently sums to less than the total on exactly the days the live
        # path is unavailable, which is when a reader is least able to tell.
        "today_shipped": (live_today.get("shipped", []) if live_today is not None
                          else [dict(r, by=r.get("by", "loop"))
                                for r in today if r["outcome"] == "shipped"]),
        "today_failed": (live_today.get("failed", []) if live_today is not None
                         else [r for r in today if r["outcome"] in ("failed", "unknown")]),
        # A FLOOR, NOT A COUNT, when this is True. `fetch_today` spent MAX_PAGES
        # on at least one endpoint and stopped while rows inside the day were
        # still unread, so both live tiles are "at least N".
        #
        # QA round 2 found this flag computed in `ops_today` and read NOWHERE --
        # not here, not in `routes/admin.py`, not in the template -- while THREE
        # places said the page showed it, including the ARCHITECTURE decision
        # row. Rendered against a permanently-full runs page the tile printed a
        # flat `300` with a `live` badge and no caveat anywhere, in the one
        # situation (a run storm during an incident) where the tile matters
        # most. `.get` on the strict path too: `live_today` is this module's own
        # dict, but the no-snapshot branch below is lenient and the two should
        # not disagree about how trusting they are.
        "today_truncated": bool((live_today or {}).get("truncated")),
        # Per tile, so a capped runs read cannot put a floor marker on a
        # complete pulls read.
        "shipped_truncated": bool((live_today or {}).get("shipped_truncated")),
        "failed_truncated": bool((live_today or {}).get("failed_truncated")),
        # Travels WITH the numbers, the way `_issues_view` does it, so the alert
        # cannot disagree with the tile about whether this is live.
        "fell_back": fell_back,
        # Newest first in the file; the ribbon wants oldest-day at the bottom.
        "days": sorted({r["date_ist"] for r in rows if r["date_ist"]}, reverse=True),
        "by_day": (by_day := _by_day(rows, now_ist)),
        "by_day_chart": _by_day_chart(by_day),
        "latest": rows[0] if rows else None,
    }


def _age(ts: str | None, now: datetime) -> dict:
    """How old a committed snapshot is, in words.

    WHY THIS EXISTS, MEASURED
    -------------------------
    On 2026-10-14 the page showed `66 open` from a 07:22Z collection while 65
    were actually open -- #329 had closed at 16:13Z. The snapshot time WAS on
    the page, as `2026-10-14T07:22:00Z` in mono. A raw UTC timestamp does not
    read as stale, so the number read as WRONG rather than as OLD. "9h ago"
    reads as old. That is the entire difference this function makes.
    """
    at = _ist(ts)
    if at is None:
        return {"text": "age unknown", "hours": None, "stale": True,
                "at_ist": None}
    hours = (now.astimezone(IST) - at).total_seconds() / 3600.0
    hours = max(hours, 0.0)        # clock skew: never print a negative age
    if hours < 1:
        text = f"{int(hours * 60)}m ago"
    elif hours < 48:
        text = f"{int(hours)}h ago"
    else:
        text = f"{int(hours / 24)}d ago"
    # The collectors run daily, so past 26h a run has been MISSED -- an hour of
    # slack for a late start, not an opinion about how fresh is fresh enough.
    return {"text": text, "hours": round(hours, 1), "stale": hours > 26,
            "at_ist": at.strftime("%d %b %H:%M")}


def _issues_view(doc: dict | None, today_ist: str, *, live: bool = False,
                 fell_back: bool = False) -> dict:
    """Backlog rows plus the three groupings the bars offer for drill-down.

    `live` and `fell_back` travel WITH the numbers rather than being derived
    again by the template, because they are the only thing that says whether
    `open` is this minute's count or yesterday's. A panel that cannot say which
    it is showing is the failure #353 exists to fix.
    """
    if not doc or not isinstance(doc.get("rows"), list):
        # EVERY KEY THE OK PATH RETURNS IS PRESENT HERE, with an empty value —
        # the identical rule `_loop_view`'s zero-state states above, in ten
        # lines, after it 500'd the whole page. It was not carried across to
        # the sibling view, and the short version here cost the same failure:
        # `routes/admin.py:197` is `I["filed_today"]`, so an unreadable backlog
        # raised `KeyError: 'filed_today'` and /admin/ops returned 500 rather
        # than one blank panel.
        #
        # Reachable in production, 2026-10-20: the container ships no
        # `measurements/` directory, so `issues.json` arrives over HTTPS from
        # raw.githubusercontent.com and the live backlog from api.github.com —
        # BOTH GitHub. One GitHub outage takes out the fallback and the live
        # read together, `issues_doc` is None, and the control room dies of
        # exactly the event it exists to report. Found by making the behaviour
        # suite hermetic: the two tests that rendered this page had been
        # fetching the real file over the network, so the degraded branch had
        # never once run under test.
        return {"ok": False, "generated_at": None, "live": False,
                "fell_back": fell_back, "open": 0, "rows": [], "with_ask": 0,
                "by_priority": {}, "by_area": {}, "by_type": {},
                "blocked": [], "filed_today": []}
    rows = doc["rows"]
    filed_today = [r for r in rows
                   if (d := _ist(r.get("created"))) and d.strftime("%Y-%m-%d") == today_ist]
    return {
        "ok": True,
        "generated_at": doc.get("generated_at"),
        "live": live,
        "fell_back": fell_back,
        "open": len(rows),
        "rows": rows,
        # Stated, never implied. 29 of 65 issues yielded a readable ask on
        # 2026-10-14, so a column of 29 summaries over 65 rows has to say which
        # number is which or it reads as a column that silently lost 36 rows.
        "with_ask": doc.get("with_ask", sum(1 for r in rows if r.get("ask"))),
        "by_priority": doc.get("by_priority") or dict(Counter(r["priority"] for r in rows)),
        "by_area": doc.get("by_area") or dict(Counter(r["area"] for r in rows)),
        "by_type": doc.get("by_type") or dict(Counter(r["type"] for r in rows)),
        "blocked": [r for r in rows if r.get("blocked")],
        "filed_today": filed_today,
    }


def _nice_top(v: int) -> int:
    """A round number at or above `v`, so the y axis reads 20 rather than 18.

    Without this the top gridline is labelled with whatever the single busiest
    day happened to be, which makes two charts side by side impossible to
    compare and makes the axis look like data rather than a scale.
    """
    if v <= 0:
        return 1
    import math
    mag = 10 ** int(math.floor(math.log10(v)))
    # Fine enough that a peak of 540 tops out at 600, not 1000. A coarse
    # ladder leaves so much headroom the line flattens into the floor and the
    # chart stops showing the shape it exists to show.
    for step in (1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10):
        if v <= step * mag:
            return int(step * mag)
    return int(10 * mag)


def _dict_rows(x: Any) -> list[dict]:
    """The dict items of a JSON list, else []. A row that is not an object (null, a
    number, a string) has no `.get`, and these series run from `snapshot()` ("never
    raises") outside any try, so one such row was a 500 on every tab (#1554)."""
    return [r for r in x if isinstance(r, dict)] if isinstance(x, list) else []


def _num(v: Any) -> int | float:
    """`v` if it is a finite int or float, else 0. `True` is not a count, and a string,
    a null or NaN would raise in `sum`/`max` or draw a NaN into the SVG (#1554)."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return 0
    return v if math.isfinite(v) else 0


def _series(rows: list[dict], key: str, *, width: float = 100.0, height: float = 100.0) -> dict:
    """Turn a daily series into an SVG path plus the labels an axis needs.

    No charting library: the page loads nothing from a CDN but two fonts, and a
    line through 28 points is arithmetic.

    The y axis starts at ZERO and tops out at a ROUND number, always. A chart
    auto-scaled to its own minimum turns a wobble between 6 and 11 users into a
    cliff, which is the easiest way for a dashboard to mislead while containing
    no false number.

    Axis text is NOT emitted into the SVG. The path is stretched with
    `preserveAspectRatio="none"` so it fills any panel width, and anything
    drawn in the same coordinate system stretches with it -- letters included.
    The labels are returned as plain values for the template to place in HTML
    beside the plot, where they stay legible at any width.
    """
    vals = [_num(r.get(key)) for r in rows]
    if not vals:
        return {"ok": False}
    peak = max(vals)
    top = _nice_top(peak)
    n = len(vals)

    def x_at(i: int) -> float:
        return (i / (n - 1) if n > 1 else 0) * width

    pts = [(x_at(i), height - (v / top) * height) for i, v in enumerate(vals)]
    line = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)

    # One hover band per day, full height, so the pointer never has to find a
    # 2px line. Each carries its own <title>, which is how a reader gets the
    # number for a specific day without any JavaScript.
    band = width / n
    bands = [{
        "x": round(i * band, 3), "w": round(band, 3),
        "value": vals[i],
        "date": rows[i].get("date"),
        "no_data": bool(rows[i].get("no_data")),
        # The point itself, for the dot drawn on hover.
        "px": round(pts[i][0], 2), "py": round(pts[i][1], 2),
    } for i in range(n)]

    # Four x labels at most: first, last, and two inside. More than that and
    # they collide on a phone.
    idx = sorted({0, (n - 1) // 3, 2 * (n - 1) // 3, n - 1})
    return {
        "ok": True,
        "line": line,
        "area": f"{line} {width:.2f},{height:.2f} 0.00,{height:.2f}",
        "top": top,
        "peak": peak,
        "max": peak,          # kept: the template already reads `max`
        "last": vals[-1],
        "first": vals[0],
        "total": sum(vals),
        "n": n,
        # Top, middle, zero — the three the eye actually uses.
        "yticks": [top, top // 2, 0],
        # Horizontal rules at the same three heights, in SVG units.
        "ygrid": [0.0, height / 2, height],
        "xticks": [{"i": i, "pos": round(x_at(i) / width * 100, 2),
                    "date": rows[i].get("date")} for i in idx],
        "bands": bands,
        "labels": [rows[0].get("date"), rows[-1].get("date")],
        "gaps": sum(1 for r in rows if r.get("no_data")),
    }


def _traffic_view() -> dict:
    """The two daily series and the two window-over-window movers.

    Each piece degrades on its own: a missing trend file blanks that table and
    leaves the charts alone, because these are four independent fetches and one
    403 should not take the panel with it.
    """
    ga4 = _fetch("ga4-daily.json") or {}
    gsc = _fetch("gsc-daily.json") or {}
    pages = _fetch("gsc-trend-page.json") or {}
    queries = _fetch("gsc-trend-query.json") or {}

    ga4_rows = _dict_rows(ga4.get("rows"))
    gsc_rows = _dict_rows(gsc.get("rows"))
    # The non-dict entries _dict_rows just stripped. ops_trends._daily counts skipped rows
    # on the list it is handed, which is now already clean, so the count travels beside it
    # (#1560) and ops_trends adds it back to its "N row(s) skipped" footer.
    gsc_raw = gsc.get("rows")
    gsc_dropped = (len(gsc_raw) - len(gsc_rows)) if isinstance(gsc_raw, list) else 0
    # A series row is plotted only if it can be placed on the axis: the x-tick prints
    # `date[5:]`, so a dict with no string date was a 500 on the Analytics tab (#1559).
    # The raw lists stay in "ga4_rows"/"gsc_rows": ops_trends counts its own skipped rows.
    ga4_dated = [r for r in ga4_rows if isinstance(r.get("date"), str)]
    gsc_dated = [r for r in gsc_rows if isinstance(r.get("date"), str)]

    def movers(doc: dict, dim: str) -> dict:
        # A mover row is kept only if it can be shown: a dict, a numeric delta (the
        # split below compares it) and a string name (the table prints it). One
        # truncated row was a 500 on every tab (#1554).
        rows = [r for r in _dict_rows(doc.get("rows"))
                if isinstance(r.get("delta"), (int, float)) and not isinstance(r.get("delta"), bool)
                and isinstance(r.get(dim), str)]
        # Already sorted by |delta| in the fetcher; split rather than re-sort so
        # the page and the file can never disagree about what moved most.
        return {
            "ok": bool(rows),
            "dimension": dim,
            "window": doc.get("window"),
            "window_prev": doc.get("window_prev"),
            "coverage_pct": doc.get("coverage_pct"),
            "coverage_note": doc.get("coverage_note"),
            "up": [r for r in rows if r["delta"] > 0][:6],
            "down": [r for r in rows if r["delta"] < 0][:6],
        }

    return {
        "ok": bool(ga4_dated or gsc_dated),
        "window": ga4.get("window") or gsc.get("window"),
        "users": _series(ga4_dated, "active_users"),
        "sessions_total": sum(_num(r.get("sessions")) for r in ga4_dated),
        "impressions": _series(gsc_dated, "impressions"),
        "clicks_total": sum(_num(r.get("clicks")) for r in gsc_dated),
        "ga4_rows": ga4_rows,
        "gsc_rows": gsc_rows,
        "gsc_dropped": gsc_dropped,
        "pages": movers(pages, "page"),
        "queries": movers(queries, "query"),
    }


def _cost_view(doc: dict | None, shipped_30d: int) -> dict:
    """Vendor rows, the known subtotal, and the per-issue figure spelled out.

    `known_usd` sums ONLY rows whose `monthly_usd` is a number. `unknown` lists
    the rest by name, so the subtotal is never mistaken for the total — the
    page says "at least $X, plus N items with no readable figure".
    """
    if not doc or not isinstance(doc.get("rows"), list):
        # Every key the ok path returns, with an empty value — see the same
        # note on `_issues_view` and `_loop_view`. The template's `.arith`
        # block reads `C.known_usd` unguarded, so the short version raised
        # `UndefinedError: 'dict object' has no attribute 'known_usd'` and
        # 500'd the page when `cost.json` was unreadable.
        return {"ok": False, "rows": [], "known_usd": 0, "unknown": [],
                "shipped_30d": shipped_30d, "per_issue_usd": None}
    rows = doc["rows"]
    known = [r for r in rows if isinstance(r.get("monthly_usd"), (int, float))]
    unknown = [r for r in rows if not isinstance(r.get("monthly_usd"), (int, float))]
    known_usd = sum(r["monthly_usd"] for r in known)
    return {
        "ok": True,
        "rows": rows,
        "known_usd": known_usd,
        "unknown": unknown,
        "shipped_30d": shipped_30d,
        # None rather than a divide-by-zero or a flattering 0.
        "per_issue_usd": round(known_usd / shipped_30d, 2) if shipped_30d else None,
    }


def _last_run_failed(lp: dict) -> bool:
    """A scheduled loop whose last run was red but whose verdict is silent (#628).

    THE GAP, MEASURED 2026-11-04. `agents.json` held `agent-research.yml` as
    `verdict: not-due-yet` with `last_run_health: red` (`failure`, 2026-10-28)
    and `alerts: []`. The verdict grades the SCHEDULE -- a weekly loop between
    slots is `not-due-yet` whether its last run was green or red -- so the Team
    panel header read "every scheduled loop ran when due" over a loop that had
    failed and could not run again for days. The red chip in the table was the
    only trace, and the strip that leads the page said nothing.

    Read from data the page already loads, so it costs no API request: the
    budget on `ops_today` is already at its ceiling, which is why a per-loop
    live lookup was the wrong shape for this.

    `broken`, `dormant` and `missing-slots` already alert and are excluded so
    one loop is not announced twice; `on-demand` loops run on events, where
    "failed today" already covers a red run. `last_run_health` is the
    collector's own colour, so a `reporting` workflow that exits non-zero by
    contract (`loop-outcomes`) arrives amber and never trips this.
    """
    return (lp.get("verdict") in ("not-due-yet", "ok")
            and lp.get("last_run_health") == "red")


#: Workflow filename prefixes `_agents_view` leaves out of every count and list.
HIDDEN_WORKFLOW_PREFIXES = ("zz-probe-",)


def _agents_view() -> dict:
    """Loop liveness, delivery yield and per-agent activity (#345).

    Passed through almost verbatim: the collector already decided every
    verdict, and re-deriving one here would let the page and the file disagree
    about whether a loop is dormant. The only thing added is the ordering the
    table renders in — alerts first, because a page that puts a broken loop
    eleventh is a page nobody reads to row eleven — and the removal of probe
    workflows (`HIDDEN_WORKFLOW_PREFIXES`), which are not verdicts re-derived
    but rows not shown.
    """
    doc = _fetch("agents.json")
    if not doc or not isinstance(doc.get("loops"), list):
        return {"ok": False, "loops": []}
    rank = {"broken": 0, "dormant": 1, "missing-slots": 2, "reporting": 3,
            "ok": 4, "not-due-yet": 5, "on-demand": 6}
    # A row is kept only if it is an object with a string `workflow` and `verdict`:
    # the sort below, `_alerts` and the table read both on every row, and `snapshot()`
    # ("never raises") calls this outside any try, so one null row, a row with no
    # `verdict` or `verdict: []` was a 500 on all 7 tabs (the #1554 class). The text
    # fields the table slices (`last_run`) or `_alerts` slices (`last_run`,
    # `schedule_since`) are blanked when not a string rather than dropping the row,
    # which still carries a real verdict. The count travels in `skipped_rows`.
    rows = _dict_rows(doc["loops"])
    skipped_rows = len(doc["loops"]) - len(rows)
    clean = []
    for r in rows:
        if not isinstance(r.get("workflow"), str) or not isinstance(r.get("verdict"), str):
            skipped_rows += 1
            continue
        r = dict(r)
        for k in ("last_run", "last_conclusion", "last_run_health", "display",
                  "schedule_since"):
            if k in r and not isinstance(r[k], str):
                r[k] = None
        if "cadence" in r:
            r["cadence"] = ([c for c in r["cadence"] if isinstance(c, str)]
                            if isinstance(r["cadence"], list) else None)
        clean.append(r)
    # Probe workflows are scaffolding, not part of the team (owner, 2026-11-17,
    # answer 7 on #1133: hidden from every count and list; 8 of the 27 loops in
    # agents.json were `zz-probe-*`, leaving 19).
    shown = [r for r in clean
             if not str(r.get("workflow") or "").startswith(HIDDEN_WORKFLOW_PREFIXES)]
    loops = sorted(shown, key=lambda r: (rank.get(r["verdict"], 9), r["workflow"]))
    return {
        "ok": True,
        "generated_at": doc.get("generated_at"),
        "window_days": doc.get("window_days"),
        "skipped_rows": skipped_rows,
        "loops": loops,
        "alerts": doc.get("alerts") or [],
        "scheduled": [r for r in loops if r["verdict"] != "on-demand"],
        # Scheduled loops whose MOST RECENT run was red while the schedule
        # verdict says nothing is wrong. See `_last_run_failed`.
        "last_failed": [r for r in loops if _last_run_failed(r)],
        "delivery": doc.get("delivery") or {},
        "agents": doc.get("agents") or {},
    }


#: How many URLs the panel lists. Ten is the collector's own `rank_requests`
#: limit; the cap is repeated here because this reads a FILE, and a file written
#: by a newer collector must not turn a one-click panel into a wall of text.
INDEX_LIST_MAX = 10

#: The counts the panel shows, in order. Anything else the file carries stays
#: in the file.
_INDEX_COUNT_KEYS = ("total", "inspected", "indexed", "not_indexed", "stale",
                     "canonical_mismatch", "blocked", "unknown", "errors",
                     "not_inspected")


def _int_or_none(v):
    """An impressions count from a fetched file: an int, never a bool (True is an int to Python)."""
    return v if isinstance(v, int) and not isinstance(v, bool) else None


def _index_view(now: datetime | None = None) -> dict:
    """Google index status, passed through from `index-status.json` (#1065).

    `scripts/fetch_index_status.py` already ranked the pages worth asking Google
    to recrawl and wrote them as `request_indexing`; re-ranking here would let
    the panel and the file disagree about which page is first, the same reason
    `_agents_view` leaves its verdicts alone. This only bounds and sanitises what
    it was handed, because the file arrives over the network in production.

    NEVER RAISES, and every key the ok path returns is present on the not-ok
    path, for the reason `_loop_view` records: an absent or garbled file is the
    ordinary state until the first collection, and a 500 here would take the
    whole control room down with it.
    """
    empty = {"ok": False, "message": "not collected yet", "age": None,
             "partial": False, "partial_reason": None, "git_shallow": None,
             "counts": {}, "impressions_matched": None, "pages": [],
             "urls": ""}
    try:
        doc = _fetch("index-status.json")
        if not isinstance(doc, dict) or not isinstance(doc.get("counts"), dict):
            return empty
        raw = doc.get("request_indexing")
        items = []
        for r in (raw if isinstance(raw, list) else []):
            if not isinstance(r, dict) or not isinstance(r.get("url"), str):
                continue
            why = r.get("reasons")
            items.append({
                "url": r["url"],
                "reasons": [x for x in (why if isinstance(why, list) else [])
                            if isinstance(x, str)],
                "impressions": _int_or_none(r.get("impressions")),
                # The previous window (#1696): the list ranks by the larger of the two, so a
                # page at 0 now needs the window it ranked on beside it.
                "impressions_prev": _int_or_none(r.get("impressions_prev")),
            })
            if len(items) == INDEX_LIST_MAX:
                break
        matched = doc.get("impressions_matched")
        reason = doc.get("partial_reason")
        return {
            "ok": True,
            "message": "",
            "age": _age(doc.get("generated_at"), now or datetime.now(timezone.utc)),
            "partial": doc.get("partial") is True,
            "partial_reason": reason if isinstance(reason, str) else None,
            "git_shallow": doc.get("git_shallow") if isinstance(
                doc.get("git_shallow"), bool) else None,
            "counts": {k: doc["counts"][k] for k in _INDEX_COUNT_KEYS
                       if isinstance(doc["counts"].get(k), int)},
            "impressions_matched": matched if isinstance(matched, dict) else None,
            # `pages`, not `items`: Jinja resolves `X.items` to dict.items().
            "pages": items,
            # One per line, for the textarea: what the owner pastes into
            # Search Console's "Request indexing" box.
            "urls": "\n".join(i["url"] for i in items),
        }
    except Exception as exc:  # noqa: BLE001 -- a monitoring page must not 500
        log.warning("ops_data: index-status.json unusable: %s", exc, exc_info=True)
        return {**empty, "message": "unreadable"}


APP_CACHE_TTL = float(os.environ.get("OPS_APP_CACHE_TTL", "60"))

#: The windows the Token budget / App health panels offer, in days.
#:
#: 30 IS A CEILING, NOT A CHOICE. `events.EVENT_RETENTION_DAYS = 30` and
#: `events.recent()` clamps to it, so a larger window would silently return 30
#: days of data under a label saying otherwise -- a number that lies about its
#: own denominator, which is the defect class this page keeps finding.
#:
#: An explicit SET rather than a range, for the same reason: `?window=3650`
#: must be refused, not clamped-and-mislabelled.
APP_WINDOWS = (1, 7, 30)

#: Unchanged default. A filter that silently moved the default would make every
#: figure on the page incomparable with the ones recorded in ARCHITECTURE.md.
DEFAULT_APP_DAYS = 7

#: KEYED BY WINDOW. It was a single slot, which was correct while `days` was
#: hard-coded and becomes a bug the moment it is not: the first render would
#: populate it and every other window would be served that answer for 60s,
#: under its own heading. Found while adding the filter, not in production.
_app_cache: dict[tuple, tuple[float, dict]] = {}


#: How many features the trend chart names before the rest become "other".
#: Six is what fits a legend on one line at 375px without wrapping; the
#: remainder is never dropped, only grouped, so the stack still sums to the
#: day's total.
TREND_TOP_N = 6

#: HISTORICAL. There is no cap any more, and this records why, because three
#: separate attempts to make a capped read honest all failed in the same way.
#:
#: `events.recent` is newest-first and stops dead at its `limit`. Reading the
#: error panel off it meant:
#:
#:   1. the RATE divided a capped numerator by an uncapped denominator -- a
#:      steady 10% true rate rendered 10.0% at 1 day, 1.79% at 7, and under
#:      ERROR_RATE_AMBER (so: no alert at all) at 30. Widening the window made
#:      the app look healthier on identical data.
#:   2. fixing only the rate left `exhausted`, `too_large`, `kinds`, `sources`
#:      and `budget_breaks` on the sample, so a RED alert read "93 requests had
#:      every provider fail in 7d" against a true 180 -- and read the SAME at 7d
#:      and 30d, which is defect 1 again, two lines below the new alert that
#:      explained the read had stopped at 500.
#:   3. marking those with a leading U+2265 did not save it either, BECAUSE A
#:      CAP CANNOT MARK A ZERO. Measured: 1,020 errors in the window whose
#:      newest 500 were all rate-limit 429s, behind them 300
#:      AllProvidersExhausted and 120 RequestTooLarge. The sample held none of
#:      either, so the panel printed `0` and `0`, neither in red, and the alert
#:      strip -- whose rule 1 is "silence means checked-and-clear, never
#:      not-checked" -- said nothing. 300 visitors had seen "high demand".
#:
#: A floor is only honest about what it can see. `events.error_breakdown` sees
#: all of it in one uncapped pass over the same memoised blobs, so the panel now
#: has no sample, no floor markers and no disclosure sentence to get wrong.
#: DO NOT reintroduce a cap here: the page needs aggregates, never event rows.


def _token_trend(rng: dict, days: int) -> dict:
    """Per-day, per-feature token totals for the window — a stacked series.

    NO NEW INSTRUMENTATION. `call_by_route` has carried per-day input and
    output tokens since #355 and `range_summary` already reads every blob in
    the window; this only stops throwing the per-day part away.

    TOTAL, NOT INPUT, for the same reason the table beside it uses total:
    Groq's 8,000 TPM and 200,000 TPD both count input + output, so an
    input-only trend reads as headroom the budget does not have.

    The features are ranked ONCE over the whole window, not per day, so a bar
    keeps its colour from one day to the next. A legend that reorders itself
    daily is unreadable as a trend, which is the only thing this chart is for.
    """
    rows = [d for d in (rng.get("days") or []) if isinstance(d, dict)]
    # `range_summary` walks backwards from today; a chart reads left to right.
    rows = sorted(rows, key=lambda d: d.get("date") or "")
    totals: dict[str, int] = {}
    for d in rows:
        for route, tok in (d.get("route_tokens") or {}).items():
            totals[route] = (totals.get(route, 0)
                             + int(tok.get("input_tokens") or 0)
                             + int(tok.get("output_tokens") or 0))
    if not totals or not any(totals.values()):
        return {"ok": False, "days": days}

    ranked = sorted(totals, key=lambda r: -totals[r])
    named, rest = ranked[:TREND_TOP_N], set(ranked[TREND_TOP_N:])
    features = named + (["other"] if rest else [])

    series, peak = [], 0
    for d in rows:
        per = {f: 0 for f in features}
        for route, tok in (d.get("route_tokens") or {}).items():
            n = int(tok.get("input_tokens") or 0) + int(tok.get("output_tokens") or 0)
            key = "other" if route in rest else route
            per[key] = per.get(key, 0) + n
        day_total = sum(per.values())
        peak = max(peak, day_total)
        series.append({"date": (d.get("date") or "")[5:],   # MM-DD; the year
                       "full_date": d.get("date") or "",    # is in the heading
                       "total": day_total, "by_feature": per})

    top = _nice_top(peak)
    return {
        "ok": True,
        "days": days,
        "features": features,
        "series": series,
        "peak": peak,
        "top": top,
        # The reference line. NOT a ceiling for this sum: TPD is per MODEL and
        # this total is across the whole chain, which is the same caveat
        # `peak_day_pct` already carries. Drawn, and labelled as per-model, so
        # a reader can see how close one day came without being told a number
        # that is not true of the stack.
        #
        # DRAWN ONLY WHEN IT FITS INSIDE THE CHART. The first version gated on
        # `top >= TPD_PER_MODEL * 0.25` and then CLAMPED the y with
        # `min(TPD_PER_MODEL / top, 1.0)`, which pins the line to y=0 -- the
        # top edge -- for every window whose peak is under the bucket. The
        # legend still read "200,000 TPD · one model", so a 50,000-token day
        # rendered a full-height bar touching a line labelled 200,000:
        # overstating the busiest day by 4x, on the one panel whose entire job
        # is to say how much of the budget a day spent. A reference line that
        # has to be clamped to be drawn is not a reference; it is decoration
        # carrying a number. So the condition is now the honest one -- the line
        # appears when the bucket is actually inside the y-range -- and below
        # that it is simply absent. No information is lost by the absence:
        # `peak {peak}/day` sits in the legend either way and `peak_day_pct`
        # states the same day as a percentage of one bucket in the panel above.
        "tpd": TPD_PER_MODEL,
        "tpd_visible": top >= TPD_PER_MODEL,
        "tpd_y": round(100 - TPD_PER_MODEL / top * 100, 2) if top else 100,
        "grouped": sorted(rest),
    }


def _route_rows(usage: dict) -> list[dict]:
    """One row per cached feature, measured where the provider reported (#473).

    Module-level and taking `usage` alone so it can be driven from a test
    with a pinned summary. It was inline in `_app_view`, which reaches GCS
    and the GitHub API, so the arithmetic that produced the wrong numbers
    for months was the one part of this page nothing could exercise.
    """
    # Provider-route sums folded onto the feature each one serves, so the
    # row the reader sees ("rashifal") carries the tokens its twelve
    # `rashifal_single` calls actually spent.
    measured: dict[str, dict[str, int]] = {}
    for mrow in usage.get("measured_by_route") or []:
        key = PROVIDER_ROUTE_FEATURE.get(mrow.get("route") or "", mrow.get("route") or "")
        acc = measured.setdefault(key, {"calls": 0, "measured": 0,
                                        "input_tokens": 0, "output_tokens": 0})
        for k in acc:
            acc[k] += int(mrow.get(k) or 0)

    routes = []
    for r in usage.get("by_route") or []:
        c, h = int(r.get("calls") or 0), int(r.get("hits") or 0)
        m = max(c - h, 0)
        # TOTAL, not input. Groq's 8,000 TPM and 200,000 TPD both count
        # input + output, so an input-only figure reads as headroom the
        # budget does not have. ARCHITECTURE.md records a measured
        # ~7,800-token natal call against that 8,000 bucket; whether it
        # already included completion tokens was never written down, which
        # is why this now shows both and why #350's Limit/Used/Requested
        # parse is worth doing.
        #
        # Input stays broken out beside it because input is the half that
        # grows SILENTLY -- #212 measured prompt input growing 18.5%/call,
        # and #266 was a 413, a pure input-size failure. Total is the
        # ceiling; input is the regression signal. Neither replaces the
        # other.
        name = r.get("route") or "unknown"

        # #473. MEASURED FIRST, estimated only as a labelled fallback.
        #
        # What `r` carries is `cache.estimate_tokens(text) * 2` -- input
        # DEFINED as twice an estimate of the output, which is why every
        # route on this page reported a flawless 2:1 and why the owner read
        # "rashifal: 7,692 in" against a job that measures ~38,500. It is a
        # constant in the costume of a measurement.
        #
        # `measured` is what the provider's own usage block said, summed
        # over PROVIDER calls. The denominator changes with it: the
        # estimated figure divides by cache MISSES (one document), the
        # measured one by the calls that were actually sized. For rashifal
        # those differ by 12x, and dividing measured sums by misses would
        # rebuild the original error with better inputs.
        mr = measured.get(name) or {}
        m_calls = int(mr.get("measured") or 0)
        if m_calls:
            in_tok = int(mr.get("input_tokens") or 0)
            out_tok = int(mr.get("output_tokens") or 0)
            denom, source = m_calls, "measured"
        else:
            in_tok = int(r.get("input_tokens") or 0)
            out_tok = int(r.get("output_tokens") or 0)
            # Days recorded since #473 carry input_tokens=0 from the cache
            # layer, because input is not knowable there and is no longer
            # guessed. Nothing to divide, so every per-request figure stays
            # None and the template prints a dash. A route that genuinely spent
            # tokens and reported none is a GAP IN THE RECORD; printing "0
            # tokens per request" for it would be a claim, and this page has
            # already shipped one of those for months.
            denom = m if (in_tok or out_tok) else 0
            source = "estimated" if denom else "unknown"
        # TWO DENOMINATORS, because this table answers two questions that
        # differ by the fan-out -- 12x on rashifal, 1x everywhere else.
        #
        #   per CALL      what one provider request puts on the wire. This is
        #                 the figure to weigh against an 8,000 TPM bucket,
        #                 because the bucket is charged per call.
        #   per REQUEST   what one cached document costs altogether. This is
        #                 the daily-budget figure, and the one `saved by cache`
        #                 must use: a cache HIT avoids a whole document, all
        #                 twelve of its calls, not one.
        #
        # Mixing them is not academic. The first version of this change divided
        # the measured sums by CALLS and then multiplied by DOCUMENT hits, which
        # reported rashifal's cache saving as 3,210 tokens instead of ~38,520 --
        # a wrong number built out of two right ones.
        # `denom` is the KNOWN-ness gate for both: when it is 0 nothing was
        # sized, and `in_tok / m` would hand back a confident 0.0 for a route
        # that plainly spent something.
        per_call = ((in_tok + out_tok) / denom) if denom else None
        per = (in_tok / m) if (m and denom) else None
        per_out = (out_tok / m) if (m and denom) else None
        per_total = ((in_tok + out_tok) / m) if (m and denom) else None
        routes.append({
            "route": name,
            "calls": c, "hits": h, "misses": m,
            "hit_rate": int(r.get("hit_rate_pct") or 0),
            # WHICH NUMBER THIS ROW IS. A page that cannot say whether a
            # figure was measured or invented teaches people to trust the
            # invented one -- that is the whole lesson of #473, and leaving
            # it off would repeat it with better arithmetic.
            "token_source": source,
            # Provider calls behind one cached request: 12 for rashifal, 1
            # for everything else today. None when nothing was measured, so
            # the template can print a dash rather than a confident 0.
            "llm_calls": int(mr.get("calls") or 0) or None,
            "fan_out": round(int(mr.get("calls") or 0) / m, 1) if (mr and m) else None,
            "input_tokens": in_tok,
            "output_tokens": out_tok,
            "per_request": round(per) if per is not None else None,
            "per_request_out": round(per_out) if per_out is not None else None,
            "per_request_total": round(per_total) if per_total is not None else None,
            # The per-request total as a share of ONE MODEL'S per-minute
            # bucket. This is the number that makes the column actionable:
            # a route at 90% cannot run two at once without a 429, however
            # healthy its hit rate looks. ARCHITECTURE.md already records
            # "a full ~7,800-token natal call against an 8,000 TPM
            # per-model bucket" -- 97% of it -- and nothing on this page
            # said so.
            # PER CALL, not per request. The bucket is charged per provider
            # call, so a 12-call rashifal document at 5,133 tokens each is 64%
            # of a bucket twelve times over -- not 770% once, which is a
            # percentage no single request could mean and which would turn the
            # one actionable number on this page into noise.
            "per_call_total": round(per_call) if per_call is not None else None,
            "tpm_pct": round(per_call / TPM_PER_MODEL * 100) if per_call else None,
            # None, not 0: no recorded latency means UNKNOWN, and a zero
            # would read as fast. Covers only days recorded since #355.
            "avg_miss_ms": r.get("avg_miss_latency_ms"),
            # What the cache avoided: hits x the mean cost of a miss on
            # this same route. An estimate, and labelled as one on the page.
            "saved": round(h * per) if per is not None else 0,
        })
    routes.sort(key=lambda r: -(r["input_tokens"] or 0))
    return routes


# The 429 classes that mean a per-minute or per-day BUCKET refused the call.
# Narrower than BUDGET_FAIL_REASONS on purpose: a bare "429" and "413" are not
# attributable to a model's bucket, and this column is read as one.
_BUCKET_429_REASONS = ("429_tpm", "429_tpd")


def _chain_keys() -> list[str]:
    """`provider|model` for each entry of the live chain, or [] if it can't be read.

    The chain is read at render time rather than assumed: `_chain()` skips a
    provider only when its KEY is missing, so the number of rows is whatever the
    deploy is configured with, not a figure written here (#475).
    """
    try:
        from astro_ai import providers
        return [f"{p.name}|{p.model()}" for p in providers._chain()]
    except Exception:                       # noqa: BLE001 — the page never fails
        log.debug("ops model panel: could not read the provider chain", exc_info=True)
        return []


def _model_rows(usage: dict, chain: list[str], agg: dict) -> list[dict]:
    """One row per model: calls, tokens, busiest minute, share of one bucket (#475).

    Module-level and taking plain data so a test can drive it, as `_route_rows`
    is. `chain` is the list of `provider|model` keys in chain order.

    Read ONLY from the per-model store. Joining `range_summary`'s `by_model`
    call counts would put two different day sets in one row: that table counts
    every day in the window, this store only days recorded since #475, and a
    row whose calls came from one and whose tokens came from the other would
    be a ratio of unlike things.

    Three states a cell can be in, and they must not look alike:
      * a number          -- recorded
      * 0 calls           -- the model served nothing in days that WERE recorded
      * an em-dash        -- no figure exists (silence is not a zero)
    """
    observed = {r.get("key"): r for r in (usage.get("measured_by_model") or [])
                if isinstance(r, dict) and r.get("key")}
    days_rec = int(usage.get("model_days_recorded") or 0)
    window = int(usage.get("days") or 0)

    # failed_provider|reason -> per provider. Only fallbacks that FOLLOWED a 429
    # on this model: a request where the whole chain failed has no fallback and
    # so is in no figure here. Joined on the provider NAME, which is what
    # providers.py writes as `failed_provider`.
    fb429: dict[str, int] = {}
    for k, n in (agg.get("fallback_reasons") or {}).items():
        prov, _, reason = str(k).partition("|")
        if reason in _BUCKET_429_REASONS:
            fb429[prov] = fb429.get(prov, 0) + int(n or 0)

    order = list(dict.fromkeys(chain))
    extra = sorted((k for k in observed if k not in order),
                   key=lambda k: (-int(observed[k].get("calls") or 0), k))

    rows = []
    for key in order + extra:
        provider, _, model = key.partition("|")
        o = observed.get(key)
        row: dict[str, Any] = {
            "key": key, "provider": provider, "model": model,
            "in_chain": key in order,
            "calls": None, "unsized": None, "input_tokens": None, "output_tokens": None,
            "peak": None, "peak_minute": None, "pct": None,
            "fb429": fb429.get(provider, 0) if days_rec else None,
            "title": "",
        }
        if not days_rec:
            row["title"] = "not recorded"
        elif o is None:
            row["calls"] = 0
            row["title"] = f"served no calls in the {days_rec} recorded days"
        else:
            calls = int(o.get("calls") or 0)
            measured = int(o.get("measured") or 0)
            row["calls"] = calls
            row["unsized"] = max(calls - measured, 0)
            if measured:
                row["input_tokens"] = int(o.get("input_tokens") or 0)
                row["output_tokens"] = int(o.get("output_tokens") or 0)
            peak = o.get("peak_tpm")
            if peak is not None:
                row["peak"] = int(peak)
                pm = o.get("peak_minute")
                if pm:
                    try:
                        row["peak_minute"] = datetime.fromisoformat(pm).strftime(
                            "%m-%d %H:%M UTC")
                    except (TypeError, ValueError):
                        row["peak_minute"] = None
                # Groq's bucket only. Another provider's limit is not this
                # constant, and a percentage of the wrong denominator is worse
                # than a dash.
                if provider.startswith("groq"):
                    row["pct"] = round(row["peak"] / TPM_PER_MODEL * 100)
        # Phase 1. Four states, kept apart: None everywhere = pacing never
        # recorded for this model (off, not Groq, or before it shipped); a
        # number = recorded, and `reserved` is written even when nothing waited,
        # so 0 here is a measurement and not a gap.
        row.update(reserved=None, waits=None, wait_s=None, skips=None, forced=None)
        if o is not None and o.get("reserved") is not None:
            row["reserved"] = int(o.get("reserved") or 0)
            row["waits"] = int(o.get("waits") or 0)
            row["wait_s"] = round(int(o.get("wait_ms") or 0) / 1000, 1)
            row["skips"] = int(o.get("skips") or 0)
            row["forced"] = int(o.get("forced") or 0)
        row["days_recorded"] = days_rec
        row["window"] = window
        rows.append(row)
    return rows


def _rl_rules() -> dict:
    from astro_ai import ratelimit_probe as rp
    return {"min_warm": rp.MIN_WARM, "min_cold": rp.MIN_COLD,
            "noise_pct": rp.COLD_NOISE_FRACTION * 100,
            "full_max_f": rp.FULL_MAX_F, "discount_min_f": rp.DISCOUNT_MIN_F,
            "vote_max_pct": rp.VOTE_MAX * 100, "vote_min_pct": rp.VOTE_MIN * 100,
            "vote_cached_pct": rp.VOTE_CACHED_FRACTION * 100}


def _ratelimit_rows(usage: dict, chain: list[str]) -> list[dict]:
    """One row per model for the cached-token accounting panel (#475 Phase 1b).

    Reads ONLY `measured_by_model[*]["ratelimit"]`, the probe's own store, and
    turns its sums into the figures the panel prints. Taking plain data so a
    test can drive it, as `_model_rows` is. Three states that must not look
    alike: `probe is None` = the probe recorded nothing for the model in this
    window (a dash); `probe` present with `warm_n == 0` = it ran and kept no warm
    sample (a measured 0); `no_header` = every classified call arrived without
    usable x-ratelimit headers.
    """
    from astro_ai import ratelimit_probe as rp

    def n(d: dict, k: str) -> int:
        v = d.get(k)
        return v if isinstance(v, int) and not isinstance(v, bool) and v > 0 else 0

    observed = {r.get("key"): r for r in (usage.get("measured_by_model") or [])
                if isinstance(r, dict) and r.get("key")}
    order = list(dict.fromkeys(chain))
    extra = sorted(k for k, r in observed.items()
                   if k not in order and isinstance(r.get("ratelimit"), dict))
    rows = []
    for key in order + extra:
        provider, _, model = key.partition("|")
        probe = (observed.get(key) or {}).get("ratelimit")
        probe = probe if isinstance(probe, dict) else None
        row: dict[str, Any] = {"key": key, "provider": provider, "model": model,
                               "in_chain": key in order, "probe": probe}
        if probe is not None:
            warm_n, cold_n = n(probe, "warm_n"), n(probe, "cold_n")
            seen = n(probe, "warm_seen") + n(probe, "cold_seen")
            v = rp.verdict(probe)
            row.update(
                warm_seen=n(probe, "warm_seen"), warm_n=warm_n,
                cold_seen=n(probe, "cold_seen"), cold_n=cold_n,
                skips={"noanchor": n(probe, "skip_noanchor"),
                       "overlap": n(probe, "skip_overlap"),
                       "nohdr": n(probe, "skip_nohdr"),
                       "clamp": n(probe, "skip_clamp"),
                       # Counted apart from `clamp` because it means something
                       # different to the reader: a ceiling has two causes the
                       # counters cannot tell apart (calls spaced far enough
                       # apart that the bucket refilled, or a request about the
                       # size of the bucket), so `full` rising while `warm_n`
                       # stays 0 says only "no usable samples", not why.
                       "full": n(probe, "skip_full")},
                mean_rem=round(n(probe, "warm_rem") / warm_n) if warm_n else None,
                mean_exp=round(n(probe, "warm_exp") / warm_n) if warm_n else None,
                mean_cached=round(v["mean_cached"]) if v["mean_cached"] is not None else None,
                f=v["f"], disc=n(probe, "warm_disc"),
                # "+ 0.0" turns -0.0 into 0.0: a fraction of -0.004 must print as
                # 0.00, not as a signed zero that reads like a measured sign.
                f_text=(f"{round(v['f'], 2) + 0.0:.2f}" if v["f"] is not None else None),
                cold_mean_abs=(round(v["cold_mean_abs"], 1)
                               if v["cold_mean_abs"] is not None else None),
                verdict=v["verdict"],
                last_limit=n(probe, "last_limit") or None,
                no_header=seen > 0 and n(probe, "skip_nohdr") == seen,
                no_header_calls=seen)
        rows.append(row)
    return rows


#: How far back the day picker reaches: both stores keep 30 days of blobs
#: (events.EVENT_RETENTION_DAYS, llm_stats.STATS_RETENTION_DAYS).
PICK_DAYS = 30


def pick_day(value: str, today=None):
    """A valid picked day as a date, else None. Never raises."""
    from datetime import date as _date
    import re as _re
    v = (value or "").strip()
    if not _re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
        return None
    try:
        d = _date.fromisoformat(v)
    except ValueError:
        return None
    t = today or _date.today()
    if not (t - timedelta(days=PICK_DAYS - 1) <= d <= t):
        return None
    return d


def window_range(days: int, today=None) -> dict:
    """The calendar days a Token budget / App health window covers, as dates.

    The owner, 2026-11-10: the tables "not showing for which duration is this
    aggregated data for". The header said "last 7 d" and nothing under it said
    anything, and "last 7 d" is not even what it is: `llm_stats` and `events`
    both build `[today - timedelta(days=i) for i in range(days)]` from the
    server's `date.today()` (UTC on Cloud Run), so the window is N CALENDAR
    days with today still filling. Saying the dates is the honest form.
    """
    from datetime import date as _date
    real_today = _date.today()
    end = today or real_today
    start = end - timedelta(days=days - 1)
    filling = end >= real_today
    if days == 1:
        label = f"{end.isoformat()} UTC" + (", so far" if filling else ", the whole day")
    else:
        label = (f"{start.isoformat()} → {end.isoformat()} UTC"
                 + (", today still filling" if filling else ""))
    return {"start": start.isoformat(), "end": end.isoformat(), "days": days,
            "short": f"{start:%m-%d} → {end:%m-%d}" if days > 1 else f"{end:%m-%d}",
            "label": label}


def _app_view(days: int = 7, end=None) -> dict:
    """App health, read from the app's OWN stores, in-process.

    THE ONE LIVE PANEL, AND WHY IT CAN BE
    -------------------------------------
    Every other panel reads a committed snapshot, because its source is the
    GitHub API and /admin/ops runs on Cloud Run where an unauthenticated call
    is rate-limited per egress IP, shared with every other tenant on it.

    This source is different: `events` and `llm_stats` are THIS app's own GCS
    data, already read in-process by /admin/activity and /admin/usage. Nothing
    to collect, nothing to commit, no external quota. So it is read live on a
    60 s cache rather than once a day.

    NOTHING HERE IS NEW INSTRUMENTATION. Every figure below was already being
    written; none of it had ever been displayed as a rate or a trend.

    A ZERO DENOMINATOR IS NOT HEALTH
    --------------------------------
    With no GCS configured (dev, preview) every counter reads 0, and "0 errors"
    would render as a clean bill of health for an app that recorded nothing at
    all. `measured` is False in that case and the panel says so instead.
    """
    now = time.time()
    key = (days, end)          # a picked day is its own cache entry
    hit = _app_cache.get(key)
    if hit and now - hit[0] < APP_CACHE_TTL:
        return hit[1]

    # Said on the page, because "0 errors" from a developer's /tmp and from
    # production's bucket looked identical (#355).
    from astro_ai import events, llm_stats, storage
    store = storage.describe_store()
    # `describe_store` names only llm_stats' dir; events keeps its own, so a
    # local tooltip that named one directory would misdescribe the other half.
    store_detail = (f"local: llm_stats in {llm_stats._LOCAL_FALLBACK_DIR}, "
                    f"events in {events._LOCAL_FALLBACK_DIR}"
                    if store.startswith("local:")
                    else f"{store} -- configured, not verified reachable")
    out: dict[str, Any] = {"ok": False, "measured": False, "days": days,
                           "range": window_range(days, today=end),
                           "day": end.isoformat() if end else "",
                           "trend": {"ok": False, "days": days},
                           "store": store, "store_is_local": store.startswith("local:"),
                           "store_detail": store_detail}
    try:
        from astro_ai import events, llm_stats

        # `end` only when a day was picked: the default call is exactly the one
        # every existing caller and stub already knows.
        at = {"end": end} if end else {}
        usage = llm_stats.usage_summary(days, **at) or {}
        rng = llm_stats.range_summary(days, **at) or {}
        agg = rng.get("aggregate") or {}
        # ONE UNCAPPED PASS. Every figure below -- the total, the rate, the
        # per-type counts, the per-source counts, `exhausted`, `too_large` and
        # the budget breaks -- comes from the same walk, so none of them is a
        # sample and none can disagree with another.
        #
        # This replaced a capped `recent(limit=...)` after three rounds of
        # trying to make a capped list tell the truth; `events.error_breakdown`
        # carries the measurements. The short version: a cap cannot mark a
        # ZERO, so a window whose newest 500 errors were all 429s printed
        # `0 every provider failed` against a true 300 and the alert strip said
        # nothing.
        brk = events.error_breakdown(days=days, **at) or {}
        errors_total = int(brk.get("total") or 0)

        calls = int(usage.get("total_calls") or 0)
        hits = int(usage.get("cache_hits") or 0)
        misses = max(int(usage.get("cache_misses") or 0), 0)
        fallbacks = int(agg.get("fallbacks") or 0)

        # Per feature. `input_tokens` is only accumulated on a MISS -- a cache
        # hit spends none -- so tokens per request divides by misses, not calls.
        # Dividing by calls would quietly understate every prompt as the cache
        # warms, which is the opposite of what a budget reader needs.
        routes = _route_rows(usage)

        # A 413 is a size failure and a 429 is a rate failure; they need
        # opposite fixes. providers.py separates the exception types for
        # exactly this reason, and #266 cost real time to the conflation.
        kinds = Counter(brk.get("by_error_type") or {})
        sources = Counter(brk.get("by_source") or {})
        too_large = kinds.get("RequestTooLarge", 0)
        exhausted = kinds.get("AllProvidersExhausted", 0)

        # WHICH FEATURE BROKE, AND HOW OFTEN, BECAUSE OF THE TOKEN BUDGET.
        #
        # A fallback is not a break: the chain recovered and the visitor saw a
        # reading. These two exception types are the cases where it did NOT --
        # the visitor got the "high demand" page instead. That is the number
        # worth counting, and until now the page showed only its total.
        #
        # The comment on `error_rate` below says a per-route breakdown cannot
        # be done honestly, and that is still true OF THAT RATE: it divides
        # error events by llm_stats calls, and the two use different
        # vocabularies (`chart:matching` vs `matching`), so there is no
        # denominator to divide by per route. This is a COUNT, not a rate. It
        # groups error events by their own `source` field and never crosses
        # into llm_stats, so no mapping is needed and nothing is implied about
        # how often the feature succeeded.
        # Per source, over the two budget error types only -- which is why
        # `error_breakdown` returns the cross-tab and not just the marginals.
        budget_breaks = Counter()
        for (kind, src), n in (brk.get("pairs") or {}).items():
            if kind in BUDGET_ERROR_TYPES:
                budget_breaks[src] += n

        out = {
            "ok": True,
            "range": window_range(days, today=end),
            "day": end.isoformat() if end else "",
            # The denominator, not a judgement: 0 calls means nothing was
            # recorded, which must never render as "no errors".
            "measured": calls > 0,
            "store": store, "store_is_local": store.startswith("local:"),
            "store_detail": store_detail,
            "days": days,
            "calls": calls, "hits": hits, "misses": misses,
            "hit_rate": int(usage.get("hit_rate_pct") or 0),
            "avg_miss_ms": int(usage.get("avg_miss_latency_ms") or 0),
            # EXACT, from the uncapped `counts_by_type`. Never `len(errors)`,
            # which is the sample size and reads as the count.
            "errors": errors_total,
            # Per 100 CALLS. Error sources and llm_stats routes are different
            # vocabularies (`chart:matching` vs `matching`), so this is an
            # overall rate; it is deliberately NOT broken down per route,
            # because no mapping between the two exists to do it honestly.
            #
            # ALWAYS COMPUTABLE NOW, because both sides are uncapped. The
            # previous version returned None on saturation, which withheld the
            # figure from exactly the windows that needed it and made a 0.05%
            # rate on a busy site render as a red alert with no number.
            "error_rate": (round(errors_total / calls * 100, 2) if calls else None),
            "fallbacks": fallbacks,
            # [(provider, reason, n)], most common first. Sums to LESS than
            # `fallbacks` over a window that includes pre-#355 days.
            "fallback_reasons": [
                (k.split("|", 1)[0], k.split("|", 1)[-1], n)
                for k, n in (agg.get("fallback_reasons") or {}).items()
            ],
            # HOW MANY FAILURES WERE THE TOKEN BUDGET, specifically. The
            # fallback count alone cannot answer it: `timeout` and `unknown`
            # are the provider having a bad minute, and no prompt change fixes
            # them, while `413` and `429_*` are OUR size and OUR pacing and a
            # prompt change fixes both. Separating them is the difference
            # between "shrink rashifal" and "nothing to do".
            #
            # 413  the request alone exceeded the model's limit -- #266
            # 429_tpm  per-minute bucket; concurrency or size
            # 429_tpd  per-day bucket; total volume -- 2026-10-08
            "budget_failures": sum(
                n for k, n in (agg.get("fallback_reasons") or {}).items()
                if k.split("|", 1)[-1] in BUDGET_FAIL_REASONS
            ),
            "fallback_rate": round(fallbacks / calls * 100, 2) if calls else None,
            # The leading indicator, by day, oldest first.
            "fallback_trend": [int(d.get("fallbacks") or 0)
                               for d in reversed(rng.get("days") or [])],
            "too_large": too_large, "exhausted": exhausted,
            # [(feature, n)] worst first, and the total. A COUNT of
            # user-visible breaks caused by the budget -- never a rate; see
            # where it is built for why a rate would not be honest here.
            "budget_breaks": budget_breaks.most_common(8),
            "budget_breaks_total": sum(budget_breaks.values()),
            "kinds": kinds.most_common(6),
            "sources": sources.most_common(8),
            "routes": routes,
            # #475. Per MODEL, because that is the grain Groq's bucket is
            # enforced at; `routes` cannot see two models both filling up.
            # `.get` with a default: older summaries (and test stubs) have no key.
            "models": _model_rows(usage, _chain_keys(), agg),
            "models_days_recorded": int(usage.get("model_days_recorded") or 0),
            "models_paced_days": int(usage.get("paced_days") or 0),
            # Phase 1b. The cached-token accounting probe, per model.
            "ratelimit": _ratelimit_rows(usage, _chain_keys()),
            "ratelimit_days": int(usage.get("ratelimit_days") or 0),
            "input_tokens": int(usage.get("total_input_tokens") or 0),
            "output_tokens": int(usage.get("total_output_tokens") or 0),
            # The WORST day in the window, against a ceiling. An average over
            # the window cannot say how close the daily cap came: 2026-10-08
            # reached `TPD: Limit 200000, Used 198888` and took every rashifal
            # page down, and it averages away to nothing beside seven quiet
            # days. None when nothing was recorded -- never 0, which would read
            # as a quiet day rather than as no data.
            "peak_day_tokens": usage.get("peak_day_tokens"),
            "peak_day": usage.get("peak_day"),
            # HONEST LIMIT: TPD is per MODEL, and this total is across the
            # whole chain (groq120 + groq20), so the chain's real ceiling is
            # higher than one bucket. It is still the right alarm, because
            # traffic is not split evenly and 2026-10-08 was ONE model
            # exhausting, not the pair. Read it as "how close the busiest day
            # came to a single model's cap if it had all landed on one", which
            # is the case the rashifal blast actually produces.
            "peak_day_pct": (round(int(usage["peak_day_tokens"]) / TPD_PER_MODEL * 100)
                             if usage.get("peak_day_tokens") else None),
            "by_provider": sorted((agg.get("by_provider") or {}).items(),
                                  key=lambda kv: -kv[1]),
            "trend": _token_trend(rng, days),
        }
    except Exception:                       # noqa: BLE001 — the page never fails
        log.debug("ops app view failed", exc_info=True)

    _app_cache[key] = (now, out)
    return out


# Thresholds are NAMED, not inlined, because an alert that fires on a magic
# number is an alert nobody can argue with. Each is a judgement and should be
# edited here when it proves wrong.
ERROR_RATE_RED = 5.0      # % of LLM calls producing an error event
ERROR_RATE_AMBER = 1.0
# Groq's free tier, PER MODEL, not per key (CLAUDE.md "Token budget"). Both
# limits count input + output, which is why the table's headline figure is the
# total and not the input alone. A constant rather than a literal in the view:
# the chain is groq120,groq20, so the bucket a route competes for is one of
# these, not their sum.
# The fallback reasons that are OUR token budget rather than the provider
# having a bad minute. providers.py emits exactly five: these three, plus
# `timeout` and `unknown`. Keeping the set here rather than inline is what lets
# a test assert that every reason providers.py can emit is classified one way
# or the other -- an unclassified new reason would otherwise silently count as
# "not a budget failure" and the red metric would under-report.
BUDGET_FAIL_REASONS = ("413", "429", "429_tpm", "429_tpd")

# The exception types that mean a request DIED on the token budget, as opposed
# to recovering on a second provider. providers.py raises AllProvidersExhausted
# when the whole chain is spent and RequestTooLarge (a subclass) when one
# request alone exceeds the model limit; `error_type` records the concrete
# class, so both names appear and both belong here. A visitor saw the "high
# demand" page for every one of these.
BUDGET_ERROR_TYPES = ("AllProvidersExhausted", "RequestTooLarge")
TPM_PER_MODEL = 8000
# Observed, not documented by Groq for this tier: CLAUDE.md records "the daily
# rashifal path has been observed against a 200,000 TPD limit", and the
# 2026-10-08 body read `TPD: Limit 200000, Used 198888`. Also per model.
TPD_PER_MODEL = 200000
FALLBACK_RATE_AMBER = 2.0  # calls that only succeeded on a second provider
# The busiest DAY against the per-model daily cap. Red at 100 rather than at
# the cap itself: the figure is the whole chain's spend measured against ONE
# model's bucket, so 100% does not mean an outage happened -- it means the day
# only survived by landing on more than one model, which is luck, not design.
PEAK_DAY_AMBER = 60
PEAK_DAY_RED = 100


def _app_alerts(app: dict) -> list[dict]:
    """The PRODUCT half of `_alerts`, each tagged with a stable `kind`.

    Split out 2026-11-14 so `scripts/watch_app_health.py` files exactly what
    the dashboard shows -- same thresholds, same wording -- as issues the loop
    works, from the steward's run after every build cycle, instead of no agent
    seeing it at all (the detector's NOT_COVERED list). One definition, two
    readers: a copy would drift, which is how the strip and the tile disagreed
    on the error threshold once already.
    """
    out: list[dict] = []

    def add_kind(kind, level, title, detail, where=""):
        out.append({"kind": kind, "level": level, "title": title, "detail": detail,
                    "where": where})

    if not app.get("ok"):
        add_kind("app-unreadable", "amber", "App health unreadable",
            "events and llm_stats could not be read, so nothing below covers the product.")
    elif not app.get("measured"):
        add_kind("app-idle", "amber", "No LLM calls recorded",
            f"Nothing in the last {app.get('days')} days. Either the app is idle or "
            "stats are not reaching GCS — a zero here is not a clean bill of health.")
    else:
        # EVERY COUNT HERE IS EXACT. `exhausted`, `too_large` and the budget
        # breaks come from the same uncapped walk as the total and the rate, so
        # there is no floor to mark and no disclosure to word. The previous
        # version marked them "at least" off a capped sample -- which could not
        # mark a zero, so a window holding 300 provider failures behind 500
        # newer 429s printed `0` and raised nothing. See ERROR_EVENT_LIMIT.
        rate = app.get("error_rate") or 0.0
        if rate >= ERROR_RATE_RED:
            add_kind("app-errors", "red", f"{rate}% of LLM calls are erroring",
                f"{app['errors']} error events against {app['calls']} calls in "
                f"{app['days']} days.", "/admin/activity")
        elif rate >= ERROR_RATE_AMBER:
            add_kind("app-errors", "amber", f"Error rate {rate}%",
                f"{app['errors']} of {app['calls']} calls in {app['days']}d.",
                "/admin/activity")
        if app.get("exhausted"):
            add_kind("app-exhausted", "red", f"{app['exhausted']} requests had every provider fail "
                       f"in {app['days']}d",
                "AllProvidersExhausted — the user saw the \u201chigh demand\u201d page, "
                "not a reading.", "/admin/activity")
        if app.get("too_large"):
            add_kind("app-too-large", "red", f"{app['too_large']} requests exceeded the provider's "
                       f"size limit in {app['days']}d",
                "RequestTooLarge (413) is a prompt-size failure, not a rate limit. "
                "Shrinking the prompt is the fix; waiting is not.", "/admin/activity")
        fr = app.get("fallback_rate") or 0.0
        if fr >= FALLBACK_RATE_AMBER:
            # Name the CAUSE, rather than adding a second alert beside this one
            # saying the same thing in other words. The distinction is the only
            # actionable part: a budget failure is our prompt size or our
            # pacing and a change fixes it; a timeout is the provider having a
            # bad minute and no change we make does anything.
            bf = app.get("budget_failures") or 0
            why = (f"{bf} of them hit the token budget (413 or 429) — that is prompt size or "
                   "pacing, and a change fixes it. "
                   if bf else
                   "None of them hit the token budget, so this is provider instability, "
                   "not prompt size — shrinking a prompt would do nothing. ")
            add_kind("app-fallbacks", "amber", f"{fr}% of calls needed a second provider",
                why + "Rising fallbacks arrive BEFORE user-visible failure.", "/admin/usage")
        # THE DAILY CEILING, which no panel showed before #355. 2026-10-08 read
        # `TPD: Limit 200000, Used 198888` and took every rashifal page down for
        # the day; an average over the window hides that completely, so the
        # alarm is on the WORST day, not the mean.
        pk = app.get("peak_day_pct")
        if pk is not None and pk >= PEAK_DAY_RED:
            add_kind("app-token-peak", "red", f"the busiest day used {pk}% of a model's daily token cap",
                f"{app.get('peak_day_tokens'):,} tokens on {app.get('peak_day')}, against "
                f"{TPD_PER_MODEL:,} TPD per model. Over 100% means it only survived by "
                "spreading across the chain; one more page on the wrong model is an outage.",
                "/admin/usage")
        elif pk is not None and pk >= PEAK_DAY_AMBER:
            add_kind("app-token-peak", "amber", f"the busiest day used {pk}% of a model's daily token cap",
                f"{app.get('peak_day_tokens'):,} tokens on {app.get('peak_day')}. The cap is "
                "per model and per day; headroom is smaller than the window average suggests.",
                "/admin/usage")

    return out


def _alerts(loop: dict, issues: dict, agents: dict, app: dict,
            ages: dict) -> list[dict]:
    """Everything currently wrong, worst first, or an empty list.

    WHY THIS LEADS THE PAGE
    -----------------------
    A dashboard that shows every number equally makes the reader do the
    triage. The panels below answer "how is it going"; this answers the only
    question worth putting first — "is something broken right now".

    TWO RULES THIS MUST NOT BREAK
    -----------------------------
    1. Silence means checked-and-clear, never not-checked. A source that could
       not be read emits its own alert rather than contributing nothing, so an
       empty strip can be trusted.
    2. No green badges. A row of reassurance for every passing check is noise
       that teaches the reader to skip the strip, and the one day it turns red
       they will skip it too.
    """
    out: list[dict] = []

    def add(level, title, detail, where=""):
        out.append({"level": level, "title": title, "detail": detail, "where": where})

    # --- the product ----------------------------------------------------
    for x in _app_alerts(app):
        add(x["level"], x["title"], x["detail"], x["where"])

    # --- the agent team -------------------------------------------------
    for lp in (agents.get("loops") or []):
        # Keys are the collector's own: runs_scheduled / slots_due / last_run.
        # Guessing `ran`/`due` printed "0 of 0 scheduled runs succeeded" next to
        # the word BROKEN -- a line that argues against its own headline, which
        # is worse than no detail at all.
        ran, due = lp.get("runs_scheduled", 0), lp.get("slots_due", 0)
        last = (lp.get("last_run") or "")[:10]
        if lp.get("verdict") == "broken":
            add("red", f"{lp.get('workflow')} is broken",
                f"Last run {last or 'unknown'} ended "
                f"{lp.get('last_conclusion') or 'badly'}"
                + (f"; {ran} of {due} scheduled slots ran." if due else "."),
                lp.get("display") or "")
        elif lp.get("verdict") == "missing-slots":
            add("amber", f"{lp.get('workflow')} missed scheduled runs",
                f"{ran} of {due} slots since {(lp.get('schedule_since') or '')[:10]}.",
                lp.get("display") or "")
        elif _last_run_failed(lp):
            # Amber, not red: the verdict says the schedule is fine, and the
            # failure may already be fixed -- this page has no git history to
            # tell. But it must not be silent: nothing re-runs a weekly loop
            # before its next slot, so a red last run stays the loop's state
            # for days. #628 defect 2.
            #
            # The "not due again yet" clause is true ONLY for `not-due-yet`.
            # Under `ok` the schedule is on track and a later slot may already
            # have run, so the same sentence was false there (#738 item 2).
            why = ("; the schedule is not due again yet, so nothing has re-run it. "
                   if lp.get("verdict") == "not-due-yet" else
                   "; the schedule itself is on track, but this is the most recent "
                   "run the collector saw. ")
            add("amber", f"{lp.get('workflow')}'s last run failed",
                f"Ended {lp.get('last_conclusion') or 'badly'} on {last or 'an unknown date'}"
                f"{why}Check whether a fix has landed since.",
                lp.get("display") or "")

    # NOT gated on `loop["ok"]`: the tiles are live and the ribbon is not, so
    # a missing `loop.json` must not silence a real failure. That gate was the
    # second half of the 2026-10-18 defect -- the snapshot that would have
    # unlocked this alert was itself unwritable because `agent-measure` was
    # failing, which is the very thing the alert exists to announce.
    if loop.get("today_failed"):
        n = len(loop["today_failed"])
        if loop.get("today_live"):
            # Live rows are WORKFLOW RUNS and carry `workflow`.
            which = ", ".join(sorted({f.get("workflow") or "an unnamed workflow"
                                      for f in loop["today_failed"]}))
            # "At least" when the read was capped, for the same reason the tile
            # says it: MAX_PAGES was spent with rows inside the day still
            # unread, so n is a floor. An admitted floor beats a confident
            # wrong number, and a run storm is exactly when both happen.
            #
            # KEYED ON `failed_truncated`, NOT `today_truncated`. These rows are
            # workflow RUNS; `today_truncated` is the OR of both endpoints
            # (`pr_more or runs_more`), so with the PULLS read capped and the
            # runs read complete it says this exact count is a floor when it is
            # not -- while the tile, which already reads the per-endpoint flag,
            # renders the same number flat. Two statements about one number
            # disagreeing on one screen, and the alert was the false one.
            # `_loop_view`'s own comment is why the per-endpoint flags exist:
            # "PER ENDPOINT, not one flag for both."
            at_least = "At least " if loop.get("failed_truncated") else ""
            add("amber", f"{at_least}{n} loop run(s) failed today",
                f"{which}. A leg that did not finish leaves its work untouched."
                + (" The run list was capped before the day was fully read, so "
                   "this is a floor, not a total." if loop.get("failed_truncated")
                   else ""))
        else:
            # Fallback rows are agent-work CYCLES from loop.json and have no
            # `workflow` key at all, so the live wording rendered a literal
            # "?" to the reader -- on the one path that is taken whenever the
            # API is unreachable, i.e. exactly when someone is reading this
            # page to find out what broke. Say what the rows actually are.
            add("amber", f"{n} agent-work cycle(s) failed today",
                "From the committed snapshot, not live, so this counts "
                "agent-work only and may be out of date. A cycle that did not "
                "deliver leaves its issue untouched.")

    # --- the data under the page ----------------------------------------
    # Rule 1 above: a source that could not be read says so. The backlog is
    # normally live, so falling back to the committed file is a FAILED API
    # call, not a quiet downgrade -- and the figure it fell back to may be a
    # day old while the strip above it stays silent.
    # The SAME alert for the delivery tiles, which did not have one. QA round 2
    # drove `fetch_today` into a plain `TypeError` -- a programming error, not a
    # network one -- and the page degraded to three tiles reading `0 ... as of
    # 4d ago` with a WARNING in Cloud Run as the only signal. That is within an
    # "as of" footer of the 2026-10-18 screen this panel was built to prevent,
    # and it would stay that way forever. The bare `except Exception` on
    # `_live_today` is deliberate and correct -- one tile must not 500 the page
    # -- but "the page survives" and "nobody is told" are different properties,
    # and only the first was implemented. The plumbing already existed one panel
    # over and was not mirrored.
    if loop.get("fell_back"):
        add("amber", "Today's delivery tiles fell back to the committed snapshot",
            "The live GitHub call failed, so Shipped/Filed/Failed today are as "
            "of the last collection and count agent-work cycles only. If this "
            "persists it is not the 60/hour budget — check the logs for a "
            "stack trace.")

    if issues.get("fell_back"):
        add("amber", "Backlog fell back to the committed snapshot",
            "The live GitHub call failed, most likely the 60/hour unauthenticated "
            "budget on a shared egress IP. The count below is as of the last "
            "collection, not now.")

    for name, a in (ages or {}).items():
        # A live panel has no age to be stale. Reporting "Backlog data is 0m
        # ago" as an alert would be a row that fires every single render.
        if name == "Backlog" and issues.get("live"):
            continue
        if a.get("stale"):
            add("amber", f"{name} data is {a.get('text')}",
                "A daily collection has been missed, so the figures below are older "
                "than one run.")

    order = {"red": 0, "amber": 1}
    out.sort(key=lambda a: order.get(a["level"], 9))
    return out


# --- Nightly rashifal generation (#515) -------------------------------------
#
# 12 rashis x 2 languages = 24 readings a day. The owner asked to see it as
# "24/24" or "23/24", so the unit here is the READING, not the job.
#
# Read through hot_cache, NEVER straight off GCS per render. The bucket is in
# the US and Cloud Run is in asia-south1, and a per-request bucket round-trip
# on a page is what made the homepage take ~13 seconds (#144). One blob, 120 s
# TTL, stale-while-revalidate: the page never blocks on the bucket.
RASHIFAL_READINGS_PER_DAY = 24
_RASHIFAL_TTL_S = 120.0


def _rashifal_runs() -> dict | None:
    """The publisher's run record; {} if unreachable; None if not read YET.

    None is the stale-while-revalidate cold start: an instance's first render
    returns before the background read lands. It used to be `initial={}`, which
    the panel could not tell from "no record exists" and so printed "no run
    recorded" beside a run that had published (#852).
    """
    def fetch() -> dict:
        from astro_ai import storage
        doc = storage.get_json("rashifal_runs.json")
        return doc if isinstance(doc, dict) else {}
    try:
        return hot_cache.get_or_refresh("ops:rashifal_runs", _RASHIFAL_TTL_S,
                                        fetch, initial=None)
    except Exception:  # noqa: BLE001 - a panel must never take the page down
        log.warning("ops: rashifal run record unavailable", exc_info=True)
        return {}


def _rashifal_view(today_ist: str, days: int = 7) -> dict:
    """Nightly-generation health: how many of the day's 24 readings Claude wrote.

    An ABSENT language is not an error and the panel must not read as one. The
    job is designed to write nothing when it cannot write everything, because
    /admin/warm-rashifal then generates the day on Groq at 01:00 UTC -- the
    fallback is the absence of a blob, not a code path (#515). So 0/24 means
    "Groq generated today", which is a working day, and only a day where
    neither produced a reading is an outage.

    Counts come from what the publisher recorded AFTER a successful upload, so
    a row here means bytes reached the bucket -- not that a job reported
    success about itself.
    """
    runs = _rashifal_runs()
    loading = runs is None
    runs = runs or {}
    rows = []
    for day in sorted(runs, reverse=True)[:days]:
        entry = runs.get(day) or {}
        got = sum(int((entry.get(l) or {}).get("sections") or 0) for l in ("en", "hi"))
        rows.append({
            "date": day,
            "published": got,
            "expected": RASHIFAL_READINGS_PER_DAY,
            "label": f"{got}/{RASHIFAL_READINGS_PER_DAY}",
            "complete": got == RASHIFAL_READINGS_PER_DAY,
            "langs": {l: int((entry.get(l) or {}).get("sections") or 0)
                      for l in ("en", "hi")},
            "at": (entry.get("en") or entry.get("hi") or {}).get("at") or "",
        })
    today = next((r for r in rows if r["date"] == today_ist), None)
    today_got = today["published"] if today else 0
    complete = sum(1 for r in rows if r["complete"])
    return {
        "rows": rows,
        "today": today,
        "today_label": f"{today_got}/{RASHIFAL_READINGS_PER_DAY}",
        "today_complete": today_got == RASHIFAL_READINGS_PER_DAY,
        # No record at all: either the job has never run, or every run so far
        # declined to publish. Both mean Groq is carrying the route, and the
        # panel says so rather than showing a bare zero.
        "loading": loading,
        "never_ran": not rows and not loading,
        "window_days": days,
        "complete_days": complete,
        "source": "Claude Code, the day before (06:17 UTC / 11:47 IST writes the next "
                  "IST day, #852); anything it does not publish is generated by Groq "
                  "at 01:00 UTC",
    }


#: Weekly Claude quota at or above this is an alert: past it, the loop can run
#: out before the window resets. Shared with scripts/detect_ops_regressions.py's
#: `claude-quota` finding (a test pins the two equal).
CLAUDE_QUOTA_ALERT = 0.85


def _claude_view(doc: dict | None, now: datetime) -> dict | None:
    """The subscription's headroom for the strip at the top of the page.

    Every agent runs on ONE Claude Max subscription (measurements/cost.json),
    and `scripts/collect_claude_usage.py` records both windows it enforces from
    the rate-limit blocks claude-code-action logs. Measured when this landed
    (2026-11-03): five-hour ~4%, SEVEN-DAY 69% -- the weekly window binds, so it
    leads. None when the file cannot be read; the strip then says so.
    """
    latest = (doc or {}).get("latest") or {}
    seven, five = latest.get("seven_day"), latest.get("five_hour")
    if not isinstance(seven, (int, float)):
        return None

    def until(epoch):
        if not isinstance(epoch, (int, float)):
            return None, None
        at = datetime.fromtimestamp(epoch, tz=timezone.utc)
        secs = max((at - now).total_seconds(), 0)
        d, h = int(secs // 86400), int(secs % 86400 // 3600)
        text = f"{d}d {h}h" if d else f"{h}h {int(secs % 3600 // 60)}m"
        return text, at.astimezone(IST).strftime("%a %d %b %H:%M")

    resets = latest.get("resets") or {}
    in7, at7 = until(resets.get("seven_day"))
    in5, at5 = until(resets.get("five_hour"))
    return {
        "seven_used_pct": round(seven * 100),
        "seven_left_pct": max(0, 100 - round(seven * 100)),
        "seven_resets_in": in7, "seven_resets_at": at7,
        "five_used_pct": round(five * 100) if isinstance(five, (int, float)) else None,
        "five_resets_in": in5, "five_resets_at": at5,
        "status": latest.get("status") or "unknown",
        "peak_seven_pct": round((doc.get("peak_seven_day") or seven) * 100),
        "rejected_runs": len(doc.get("rejected_runs") or []),
        "alert": seven >= CLAUDE_QUOTA_ALERT,
        "age": _age(doc.get("generated_at"), now),
    }


def _waste_view(loop_doc: dict | None) -> dict | None:
    """`loop.json`'s `waste` block, passed through with the shares as percents.

    Written by scripts/collect_loop_measurements.py `waste()`: minutes by
    outcome over the last 7 days, the share spent WITHOUT a result (a merged PR,
    an open PR or a QA verdict), and how long the build lane sat idle."""
    w = (loop_doc or {}).get("waste")
    if not isinstance(w, dict) or not w.get("minutes_by_outcome"):
        return None
    share = w.get("share_without_result")
    return {**w,
            "no_result_pct": round(share * 100) if isinstance(share, (int, float)) else None,
            "idle_pct": round((w.get("build_idle_share") or 0) * 100)}


def _mtok(n) -> str | None:
    """13174859 -> '13.2M', 542749 -> '543k'. None stays None: unmeasured is not 0."""
    if not isinstance(n, (int, float)) or isinstance(n, bool):
        return None
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{round(n / 1_000)}k"
    return str(int(n))


def _tokens_view(loop_doc: dict | None) -> dict | None:
    """`loop.json`'s `tokens` block (2026-11-17) with the counts made readable.

    Written by scripts/collect_loop_measurements.py `token_summary()`: Claude
    tokens per merged PR (every measured run in the window over the PRs that
    merged in it), medians per cycle and per QA round, and the window total.
    None when the block is absent -- an older snapshot -- so the panel says so
    instead of rendering zeros."""
    t = (loop_doc or {}).get("tokens")
    if not isinstance(t, dict) or not isinstance(t.get("measured"), int):
        return None
    prev = t.get("previous") or {}
    per, before = t.get("per_merged_pr"), prev.get("per_merged_pr")
    return {**t,
            "total": t.get("total") or {},
            "median_by_outcome": t.get("median_by_outcome") or {},
            "per_pr_text": _mtok(per),
            "prev_per_pr_text": _mtok(before),
            "change_pct": (round((per - before) / before * 100)
                           if isinstance(per, (int, float)) and isinstance(before, (int, float)) and before
                           else None),
            "cycle_text": _mtok(t.get("median_cycle")),
            "qa_text": _mtok(t.get("median_qa_round")),
            "total_text": _mtok((t.get("total") or {}).get("tokens")),
            "by_outcome_text": {o: _mtok(v.get("tokens"))
                                for o, v in (t.get("median_by_outcome") or {}).items()}}


#: Open issues a merged PR claimed more than a day ago, at or above which the
#: fixes are not closing (2026-11-18). One definition: the "Issue flow" panel
#: words its reading on it and scripts/detect_ops_regressions.py raises
#: `fixes-not-closing` on it, so the page and the finding cannot disagree.
FIXES_NOT_CLOSING_MIN = 3

#: Display names for the trend's buckets (scripts/issue_flow.py SOURCES and
#: CLOSERS), in the order the tables list them.
FLOW_SOURCES = (("audit", "audit / session (owner)"), ("loop", "loop bots"),
                ("ops", "[OPS] findings"), ("outsider", "outsiders"))
FLOW_CLOSERS = (("close-on-evidence", "close-on-evidence"), ("prioritise", "/prioritise"),
                ("cannot-reproduce", "CANNOT-REPRODUCE"),
                ("main-red-report", "red-main sentinel cleared"),
                ("owner", "owner, by hand"), ("other", "other"), ("unread", "not read"))


def _flow_chart(days: list[dict], *, width: int = 700, plot_h: int = 120) -> dict:
    """SVG geometry for opened-vs-closed bars with an open-count line. Computed
    here so the template holds no arithmetic (the `_by_day_chart` rule). The
    line has its own scale, labelled on the right: it counts hundreds where the
    bars count tens, and one axis would flatten one of them."""
    left, right = 26, 34
    slot = (width - left - right) / len(days)
    bar_w = max(min(slot * 0.34, 14), 2)
    ymax = max(4, max(max(d["opened"], d["closed"]) for d in days))
    opens = [d["open_end"] for d in days]
    lo, hi = min(opens), max(opens)
    if hi - lo < 4:
        lo, hi = lo - 2, hi + 2
    cols, pts = [], []
    for i, d in enumerate(days):
        x0 = left + i * slot + slot / 2 - bar_w
        oh = d["opened"] / ymax * plot_h
        ch = d["closed"] / ymax * plot_h
        ly = plot_h - (d["open_end"] - lo) / (hi - lo) * plot_h
        pts.append(f"{round(left + i * slot + slot / 2, 2)},{round(ly, 2)}")
        cols.append({"date": d["date"], "label": d["date"][5:],
                     "show_label": i % 4 == (len(days) - 1) % 4,
                     "cx": round(left + i * slot + slot / 2, 2),
                     "ox": round(x0, 2), "oy": round(plot_h - oh, 2), "oh": round(oh, 2),
                     "cxb": round(x0 + bar_w, 2), "cy": round(plot_h - ch, 2), "ch": round(ch, 2),
                     "w": round(bar_w, 2),
                     "tip": (f"{d['date']}: {d['opened']} opened, {d['closed']} closed, "
                             f"net {'+' if d['net'] > 0 else ''}{d['net']}, {d['open_end']} open at end of day")})
    return {"w": width, "h": plot_h + 26, "plot_h": plot_h, "left": left, "right_x": width - right + 6,
            "ymax": ymax, "lo": lo, "hi": hi, "label_y": plot_h + 18,
            "points": " ".join(pts), "cols": cols}


def _pr_merge_chart(days: list[dict], *, width: int = 700, plot_h: int = 110) -> dict:
    """SVG geometry: one bar per UTC day for the slowest PR merged that day, a dot for the
    median. Square-root scale, so a 46-hour outlier does not flatten every 1-hour day."""
    left, right = 34, 8
    slot = (width - left - right) / max(len(days), 1)
    bar_w = max(min(slot * 0.55, 14), 2)
    top = max([d.get("max_h") or 0 for d in days] + [1.0])
    scale = lambda h: (h / top) ** 0.5 * plot_h
    cols = []
    for i, d in enumerate(days):
        cx = left + i * slot + slot / 2
        mx, md = d.get("max_h"), d.get("median_h")
        bh = scale(mx) if mx else 0
        cols.append({"cx": round(cx, 2), "x": round(cx - bar_w / 2, 2), "w": round(bar_w, 2),
                     "y": round(plot_h - bh, 2), "h": round(bh, 2),
                     "my": round(plot_h - scale(md), 2) if md is not None else None,
                     "label": d["date"][5:], "show_label": i % 4 == (len(days) - 1) % 4,
                     "tip": (f"{d['date']}: {d['merged']} merged" + (f", slowest {mx}h, median {md}h" if mx else ""))})
    return {"w": width, "h": plot_h + 24, "plot_h": plot_h, "left": left, "right_x": width - right,
            "top": round(top, 1), "label_y": plot_h + 17, "cols": cols}


def _pr_flow_view(t: dict | None) -> dict | None:
    """The `pr_flow` block of issues.json's trend (scripts/issue_flow.py, 2026-11-19): how long
    PRs took from open to merge, the slowest ones, and the open ones by age. Never raises."""
    try:
        pf = (t or {}).get("pr_flow")
        if not isinstance(pf, dict) or not isinstance(pf.get("windows"), dict):
            return None
        return {"windows": pf["windows"], "open": pf.get("open") or [],
                "chart": _pr_merge_chart(pf.get("days") or []) if pf.get("days") else None}
    except (TypeError, ValueError, KeyError, AttributeError) as exc:
        log.warning("pr_flow unreadable for the ops panel: %s", exc)
        return None


def _is_int(v: Any) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def _clean_flow_days(days: list) -> tuple[list[dict], int]:
    """The trend days that can be drawn and summed, and how many were left out (#1554).

    A day is kept only if it is a dict with a string `date` and integer `opened`, `closed`,
    `open_end` and `net` (`_flow_chart` and the week sums do arithmetic on all four). This
    runs from `snapshot()` ("never raises") outside any try, so one null day or a
    `closed: "x"` was a 500 on every tab. A day that fails is DROPPED, not zeroed: a zero
    is a measured count and a truncated row has none. The breakdowns are cosmetic, so a
    bad one is emptied rather than costing the day. The count travels in `skipped_days`,
    the `_loop_view` `skipped_rows` pattern (#1492)."""
    kept, skipped = [], 0
    for d in days:
        # A float count (`closed: 2.5`) is dropped on purpose: the generator writes integers.
        # ops_trends._int accepts a whole float and _is_int does not, deliberately (#1560).
        if (not isinstance(d, dict) or not isinstance(d.get("date"), str)
                or not all(_is_int(d.get(k)) for k in ("opened", "closed", "open_end", "net"))):
            skipped += 1
            continue
        clean = dict(d)
        for k in ("opened_by", "closed_by"):
            if k in d:   # a file that never had the key keeps not having it
                by = d[k]
                clean[k] = ({n: c for n, c in by.items() if _is_int(c)} if isinstance(by, dict) else {})
        kept.append(clean)
    return kept, skipped


def _issue_flow_view(doc: dict | None, now: datetime) -> dict | None:
    """issues.json `trend` (scripts/issue_flow.py, 2026-11-18): opened against
    closed, who did each, and the fixes that shipped without closing their issue.

    Read from the COMMITTED snapshot even when the backlog itself is live: the
    trend reads ~250 timelines on its first run, which is a collector's job and
    never a request's. None when the block is absent (not collected yet);
    {"error"} when the collector recorded a failure; `empty` when the window
    holds no activity at all."""
    t = (doc or {}).get("trend") if isinstance(doc, dict) else None
    if not isinstance(t, dict):
        return None
    if t.get("error") or not isinstance(t.get("days"), list) or not t["days"]:
        return {"error": t.get("error") or "the trend block has no days",
                "age": _age(t.get("generated_at") or (doc or {}).get("generated_at"), now)}
    # Cleaned BEFORE the week/before slicing: `days[-8]["open_end"]` and `week[0]["net"]`
    # below are only safe on days that passed `_clean_flow_days`.
    days, skipped = _clean_flow_days(t["days"])
    if not days:
        return {"error": "the trend block has no readable days",
                "age": _age(t.get("generated_at") or (doc or {}).get("generated_at"), now)}
    week, before = days[-7:], days[-8] if len(days) >= 8 else None
    opened = sum(d.get("opened", 0) for d in week)
    closed = sum(d.get("closed", 0) for d in week)
    src, by = Counter(), Counter()
    for d in week:
        src.update(d.get("opened_by") or {})
        by.update(d.get("closed_by") or {})
    # Open at the end of the day before the week, so "rose N" is the week's own change.
    start_open = before["open_end"] if before else week[0]["open_end"] - week[0]["net"]
    delta = week[-1]["open_end"] - start_open
    mo = t.get("merged_open") if isinstance(t.get("merged_open"), list) else []

    def top(counter, names):
        # Largest bucket; a tie goes to the first in the table's own order, so
        # the sentence does not change with the order days were summed in.
        k, label = max(names, key=lambda kv: (counter.get(kv[0], 0), -names.index(kv)))
        return f"{counter.get(k, 0)} {label}"

    move = (f"rose {delta}" if delta > 0 else f"fell {-delta}" if delta < 0 else "held level")
    reading = (f"Open count {move} in the last 7 days: {opened} opened"
               + (f" ({top(src, FLOW_SOURCES)})" if src else "")
               + f", {closed} closed" + (f" ({top(by, FLOW_CLOSERS)})" if by else "") + ". ")
    if len(mo) >= FIXES_NOT_CLOSING_MIN:
        reading += (f"{len(mo)} issues are still open more than {t.get('merged_open_hours', 24)}h "
                    "after a merged PR claimed them: fixes are not all closing.")
    elif opened > closed:
        reading += "Fixes are closing; findings are being added faster."
    elif closed or opened:
        reading += "Issues are closing at least as fast as they are being added."
    return {
        "age": _age(t.get("generated_at"), now),
        "days": days, "skipped_days": skipped, "window_days": t.get("window_days") or len(days),
        "empty": not any(d.get("opened") or d.get("closed") for d in days),
        "chart": _flow_chart(days),
        "opened": opened, "closed": closed, "delta": delta,
        "sources": [(label, src.get(k, 0)) for k, label in FLOW_SOURCES],
        "closers": [(label, by.get(k, 0)) for k, label in FLOW_CLOSERS if by.get(k) or k != "unread"],
        "merged_open": mo, "merged_open_hours": t.get("merged_open_hours", 24),
        "alarm": len(mo) >= FIXES_NOT_CLOSING_MIN,
        "truncated": t.get("truncated") or [],
        "reading": reading,
    }


def _outbox_view(doc: dict | None, now: datetime) -> dict | None:
    """measurements/outbox.json (scripts/collect_outbox.py, #1188): how noisy the
    loop's own comments are, current window against the one before.

    None when the file is absent or not the expected shape -- not collected yet --
    so the panel says so instead of rendering zeros. `empty` when it was collected
    and the loop posted nothing in the window: a real state, said as such."""
    if not isinstance(doc, dict) or not isinstance(doc.get("current"), dict):
        return None
    cur, prev = doc["current"], doc.get("previous") or {}

    def change(a, b):
        return (round((a - b) / b * 100)
                if isinstance(a, (int, float)) and isinstance(b, (int, float)) and b else None)

    sup = cur.get("suppressed") or {}
    owner = cur.get("owner_touched") or {}
    return {
        "days": doc.get("window_days") or 7,
        "age": _age(doc.get("generated_at"), now),
        "empty": not cur.get("loop_comments"),
        "loop_comments": cur.get("loop_comments") or 0,
        "prev_loop_comments": prev.get("loop_comments"),
        "per_pr": cur.get("comments_per_pr"),
        "prs": cur.get("prs") or 0,
        "per_pr_change": change(cur.get("comments_per_pr"), prev.get("comments_per_pr")),
        "per_issue": cur.get("comments_per_issue"),
        "issues": cur.get("issues") or 0,
        "dup_pct": cur.get("duplicate_rate_pct"),
        "dup_prev_pct": prev.get("duplicate_rate_pct"),
        "duplicates": cur.get("duplicates") or 0,
        "via_outbox": cur.get("via_outbox") or 0,
        "sent_by_kind": cur.get("sent_by_kind") or {},
        "deduped": sup.get("deduped"),
        "capped": sup.get("capped"),
        "failed": sup.get("failed"),
        "owner_pct": owner.get("pct"),
        "owner_prs": owner.get("prs") or 0,
        "owner_commented": owner.get("owner_commented") or 0,
        "top": cur.get("top_threads") or [],
    }


#: The meters, in the order the panel draws them (owner, 2026-11-19).
METER_ORDER = ("daily", "weekly", "monthly", "quarterly", "overall")
GROWTH_DECISIONS_SHOWN = 15


def _split_chart(days: list[dict], *, width: int = 700, plot_h: int = 110, target: float = 0.6) -> dict:
    """SVG geometry for one 100%-stacked bar per IST day (growth / other / exempt) with the
    60% target as a line, so a day under target reads at a glance. Computed here so the
    template holds no arithmetic (the `_by_day_chart` rule)."""
    left, right = 30, 8
    slot = (width - left - right) / max(len(days), 1)
    bar_w = max(min(slot * 0.62, 26), 3)
    cols = []
    for i, d in enumerate(days):
        n = d["growth"] + d["other"] + d["exempt"]
        x = left + i * slot + (slot - bar_w) / 2
        segs, y = [], plot_h
        for cls in ("growth", "other", "exempt"):
            h = (d[cls] / n * plot_h) if n else 0
            if h:
                y -= h
                segs.append({"cls": cls, "y": round(y, 2), "h": round(h, 2)})
        share = "–" if d.get("share") is None else f"{round(d['share'] * 100)}%"
        cols.append({"x": round(x, 2), "w": round(bar_w, 2), "segs": segs, "empty": n == 0,
                     "cx": round(x + bar_w / 2, 2), "label": d["date"][5:],
                     "show_label": i % 2 == (len(days) - 1) % 2,
                     "tip": (f"{d['date']}: {d['growth']} growth, {d['other']} other, {d['exempt']} exempt"
                             f" — growth share {share}")})
    return {"w": width, "h": plot_h + 24, "plot_h": plot_h, "left": left, "right_x": width - right,
            "target_y": round(plot_h * (1 - target), 2), "label_y": plot_h + 17, "cols": cols}


def _agent_calls_table(loop_doc: dict | None, today_ist: str, days: int = 7) -> dict | None:
    """Agent x IST day: how many build runs called each subagent (loop.json `agents_called`,
    #1238). None until any row carries the field."""
    rows = [r for r in (loop_doc or {}).get("rows") or [] if isinstance(r.get("agents_called"), dict)]
    if not rows:
        return None
    today = datetime.strptime(today_ist, "%Y-%m-%d").date()
    cols = [(today - timedelta(days=i)).isoformat() for i in range(days - 1, -1, -1)]
    counts: dict[str, Counter] = {}
    runs_read = Counter()
    for r in rows:
        at = _ist(r.get("started"))
        if at is None:
            continue
        d = at.strftime("%Y-%m-%d")
        if d not in cols:
            continue
        runs_read[d] += 1
        for name in r["agents_called"]:
            counts.setdefault(name, Counter())[d] += 1
    peak = max([c for cnt in counts.values() for c in cnt.values()] or [1])
    return {"days": [c[5:] for c in cols], "runs": [runs_read.get(c, 0) for c in cols],
            "rows": [{"agent": name, "total": sum(cnt.values()),
                      "cells": [{"n": cnt.get(c, 0), "heat": round(cnt.get(c, 0) / peak, 2)} for c in cols]}
                     for name, cnt in sorted(counts.items(), key=lambda kv: -sum(kv[1].values()))]}


def _growth_view(doc: dict | None, loop_doc: dict | None, today_ist: str, now: datetime) -> dict | None:
    """growth.json -> the panel, or None. Never raises: snapshot() promises the page never 500s,
    and QA on #1241 measured a malformed file (a meter as a string, agents as a list) raising."""
    try:
        return _growth_view_unsafe(doc, loop_doc, today_ist, now)
    except (TypeError, ValueError, KeyError, AttributeError) as exc:
        log.warning("growth.json unreadable for the ops panel: %s", exc)
        return None


def _growth_view_unsafe(doc: dict | None, loop_doc: dict | None, today_ist: str, now: datetime) -> dict | None:
    """Goals, their meters, the 60/40 split and what the loop decided (growth.json, written by
    scripts/growth_split.py in agent-measure; owner, 2026-11-19). None until the file exists."""
    if not isinstance(doc, dict) or not isinstance(doc.get("meters"), dict):
        return None
    meters = []
    for name in METER_ORDER:
        m = doc["meters"].get(name) or {}
        p = m.get("progress")
        meters.append({"name": name, "label": m.get("label") or name, "period": m.get("period"),
                       "pct": None if p is None else max(0, min(100, round(float(p) * 100))),
                       "tone": None if p is None else ("good" if p >= 0.8 else "warn" if p >= 0.4 else "low"),
                       "detail": m.get("detail") or "", "goals": m.get("goals") or [],
                       "queries": m.get("queries") or []})
    cycles = []
    for c in (doc.get("cycles") or [])[:GROWTH_DECISIONS_SHOWN]:
        at = _ist(c.get("started"))
        agents = c.get("agents")
        cycles.append({**c, "when": at.strftime("%d %b %H:%M") if at else "–",
                       "agents_text": ("–" if agents is None else
                                       ", ".join(f"{k}{'×' + str(v) if v > 1 else ''}" for k, v in agents.items())
                                       or "none")})
    t, w = doc.get("today") or {}, doc.get("this_week") or {}
    pct = lambda s: "–" if s is None else f"{round(s * 100)}%"
    weekly = ((doc.get("goals") or {}).get("levels") or {}).get("weekly") or {}
    reading = (f"Growth share: today {pct(t.get('share'))}, this week {pct(w.get('share'))}, "
               f"against the {round((doc.get('target') or 0.6) * 100)}% target. "
               f"{len(doc.get('open_growth') or [])} open growth issues. "
               + ("The next ranked pick must be a growth issue." if doc.get("must_pick_growth")
                  else "The split is on target for today."))
    return {
        "age": _age(doc.get("generated_at"), now),
        "reading": reading,
        "meters": meters,
        "chart": _split_chart(doc.get("days") or [], target=doc.get("target") or 0.6),
        "days": doc.get("days") or [],
        "cycles": cycles,
        "calls": _agent_calls_table(loop_doc, today_ist),
        "history": weekly.get("history") or [],
        "previous_score": weekly.get("previous_score"),
        "direction": ((weekly.get("current") or {}).get("direction")
                      or (weekly.get("previous_score") or {}).get("direction")),
        "goals_issue": (doc.get("goals") or {}).get("issue"),
        "open_growth": doc.get("open_growth") or [],
    }


def snapshot(now: datetime | None = None,
             app_days: int = DEFAULT_APP_DAYS, app_day: str = "") -> dict:
    """Everything /admin/ops renders, in one dict. Never raises.

    `app_days` is the Token budget / App health window. It drives the alert
    strip too, deliberately: an error rate is a rate OVER a window, and showing
    a 30-day alert above a 1-day table would be two different claims stacked on
    each other. Every alert built from it names the window for that reason.
    """
    if app_days not in APP_WINDOWS:
        app_days = DEFAULT_APP_DAYS
    # THE DAY PICKER (owner, 2026-11-10). One past UTC day, read from the
    # per-day blobs that already exist -- no new storage, no write. Refused,
    # not clamped, when it is not a date or falls outside what is still stored:
    # an out-of-range day would read blobs retention has deleted and render
    # zeros under that date.
    end_day = pick_day(app_day)
    if end_day is not None:
        app_days = 1
    now = now or datetime.now(timezone.utc)
    now_ist = now.astimezone(IST)
    today_ist = now_ist.strftime("%Y-%m-%d")

    loop_doc = _fetch("loop.json")
    # Live first, committed file second. The snapshot is read either way: it
    # carries the objective, which is not in the container, and it is what the
    # page falls back to when the API call fails.
    snap_doc = _fetch("issues.json")
    live_doc = _live_issues((snap_doc or {}).get("objective") or "") if LIVE_ISSUES else None
    issues_doc = live_doc or snap_doc
    # Midnight IST today, as UTC: the cut the API query uses. Computed from
    # `now` rather than from `today_ist` so a test can drive the whole page
    # from one injected clock.
    day_start = now_ist.replace(hour=0, minute=0, second=0, microsecond=0)
    live_today = _live_today(day_start.astimezone(timezone.utc)) if LIVE_TODAY else None
    loop = _loop_view(loop_doc, today_ist, live_today, now_ist=now_ist,
                      fell_back=LIVE_TODAY and live_today is None)
    issues = _issues_view(issues_doc, today_ist, live=live_doc is not None,
                          fell_back=LIVE_ISSUES and live_doc is None)

    cutoff = (now - timedelta(days=30)).strftime("%Y-%m-%d")
    shipped_30d = sum(1 for r in loop["rows"]
                      if r["outcome"] == "shipped" and (r["date_ist"] or "") >= cutoff)
    cost = _cost_view(_fetch("cost.json"), shipped_30d)
    traffic = _traffic_view()
    agents = _agents_view()
    index = _index_view(now)
    app = _app_view(app_days, end_day)
    # Every return path of _app_view, cached or not, carries the dates it covers.
    app = {**app, "range": app.get("range") or window_range(app_days, today=end_day),
           "day": end_day.isoformat() if end_day else ""}
    rashifal = _rashifal_view(today_ist)
    ages = {
        "Delivery": _age((loop_doc or {}).get("generated_at"), now),
        "Backlog": _age((issues_doc or {}).get("generated_at"), now),  # "live" when fetched
        "Team": _age((_fetch("agents.json") or {}).get("generated_at"), now),
    }

    alerts = _alerts(loop, issues, agents, app, ages)
    claude = _claude_view(_fetch("claude_usage.json"), now)
    if claude and claude["alert"]:
        alerts.insert(0, {
            "level": "red" if claude["rejected_runs"] else "amber",
            "title": f"Claude weekly quota {claude['seven_used_pct']}% used",
            "detail": (f"{claude['seven_left_pct']}% left, resets in {claude['seven_resets_in']}. "
                       "Every agent shares this one subscription; hold off adding parallel "
                       "cycles until it resets."
                       + (f" {claude['rejected_runs']} run(s) already hit a limit." if claude["rejected_runs"] else "")),
            "where": "",
        })

    return {
        "alerts": alerts,
        "reds": sum(1 for a in alerts if a["level"] == "red"),
        "now_ist": now_ist,
        "today_ist": today_ist,
        # The window in force, and the ones on offer. Both travel with the
        # data so the template holds no list of its own to drift from this one.
        "app_days": app_days,
        "pick_min": (now.date() - timedelta(days=PICK_DAYS - 1)).isoformat(),
        "pick_max": now.date().isoformat(),
        "app_windows": APP_WINDOWS,
        "next_cycle_ist": next_cycle_ist(now),
        "loop": loop,
        "claude": claude,
        "waste": _waste_view(loop_doc),
        "tokens": _tokens_view(loop_doc),
        "outbox": _outbox_view(_fetch("outbox.json"), now),
        # The committed snapshot, never the live backlog: see _issue_flow_view.
        "issue_flow": _issue_flow_view(snap_doc, now),
        "pr_flow": _pr_flow_view(((snap_doc or {}).get("trend") if isinstance(snap_doc, dict) else None)),
        "growth": _growth_view(_fetch("growth.json"), loop_doc, today_ist, now),
        "issues": issues,
        "cost": cost,
        "traffic": traffic,
        "agents": agents,
        "index": index,
        "app": app,
        "rashifal": rashifal,
        "source": "disk" if measurements_dir() else "github",
        # Where the backlog specifically came from, which is no longer the same
        # answer as `source` now that one panel is fetched per request.
        "issues_source": ("the GitHub API, live" if live_doc is not None
                          else "measurements/issues.json"),
        # The free-tier ceilings, passed through rather than written into the
        # template: the Token budget panel states them as numbers the reader is
        # meant to compare against, and a literal in HTML is a number nothing
        # can keep in step with `TPM_PER_MODEL` when the tier changes.
        "tpm_per_model": TPM_PER_MODEL,
        # Phase 1b. The verdict thresholds, from their one definition, so the
        # sentence on the page cannot drift from the rule the code applies.
        "rl_rules": _rl_rules(),
        "budget_fail_reasons": BUDGET_FAIL_REASONS,
        "tpd_per_model": TPD_PER_MODEL,
        # Same reason, for the same template: the error cell coloured itself
        # on a hardcoded `>= 5` while the alert strip used ERROR_RATE_RED, so
        # editing the constant would have desynced the panel from the alert
        # beside it with nothing to say so.
        "error_rate_red": ERROR_RATE_RED,
        # The one line every loop ranks against, carried in issues.json because
        # the Docker image copies only `src/` -- OBJECTIVE.md is not in the
        # container. "" when chief has not written one, which is a real state.
        "objective": (snap_doc or {}).get("objective") or "",
        # Per-source age, so a count can be read as of a time rather than as
        # now. Keyed by the panel that shows it, not by filename.
        "ages": ages,
        # Named so the footer can say which panel is missing rather than
        # rendering an empty one with no explanation.
        "missing": [n for n, v in (("loop.json", loop["ok"]),
                                   ("cost.json", cost["ok"]),
                                   ("issues.json", issues["ok"]),
                                   ("traffic", traffic["ok"]),
                                   ("agents.json", agents["ok"]),
                                   ("app health", app["ok"])) if not v],
    }
