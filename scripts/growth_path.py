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

EVERY STAGE HAS SOMEBODY'S NAME ON IT
-------------------------------------
Measuring was never the gap: the numbers were in the report and nobody had to answer for them. So
the discovery run (agent-discover.yml) answers each stage in its report, in a line this file reads:

    <!-- growth-path: return #2400 -->                  an issue that would move it
    <!-- growth-path: found not-now 2027-01-25 -->      why is in the report; asked again on that day

An issue owns its stage while it is open, and for SCORING_DAYS after it closed as completed, so two
changes are never scored as one. It has to be a `growth` issue by a loop author and not `parked`:
pointing at something nobody will build is not an answer. A not-now holds for MAX_DAYS at most. The
newest valid line for a stage wins. A stage nobody owns is asked about in every run (`ask`), and the
run is red when it does not answer (`check`). `measurements/growth.json` carries `unowned_since`, and
detect_ops_regressions.py raises `growth-gap` when that is more than a week and a day old.

    growth_path.py ask --out /tmp/growth-path.json
    growth_path.py check --path /tmp/growth-path.json --report /tmp/report.md [--add]

THE STEPS INSIDE A TOOL OR A SIGN-UP
------------------------------------
`measurements/ga4-funnels.json` counts the sessions that reached each step of a tool or a sign-up:
box shown, opened, sent. Every pair of steps next to each other is a row with a rate and a target,
named `<funnel>/<from>-<to>`. One of them is asked about per run (`pick`): the one that loses the
most sessions, in a funnel nobody is already changing. It is answered, checked, alarmed on and
scored exactly like a stage. A pair has to have MIN_SESSIONS at its first step, MIN_FUNNEL_DAYS of
figures and a target within MAX_RISE, or it is not asked about: a field created last week is not
measured yet, and never a zero.

No model. EXIT CODES: 0 done; 1 `check` found a stage without an answer; 2 a file it cannot read.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Callable

sys.path.insert(0, str(Path(__file__).resolve().parent))

STAGES = {"found": "of the 10 most-seen searches, how many rank in the top 5",
          "kundli": "kundlis made, per 100 engaged sessions",
          "signup": "daily-email sign-ups, per 100 engaged sessions",
          "return": "readers of a day who had been here before, % (automated visits left out)"}
#: stage -> the metric_key a goal on it names (growth_split.METRIC_KEYS)
KEYS = {"found": "objective_top5", "kundli": "kundlis_28d", "signup": "email_signups_28d",
        "return": "returning_share_28d"}
Z = 1.645 + 0.842            # one-sided 5%, 80% power, as leave_check.py
SCORING_DAYS = 35            # 28 days after the deploy, the 3 GA4 lags, and slack, as leave_check.py
MAX_DAYS = 35                # the longest a stage may be put off
MIN_SESSIONS, MAX_RISE = 40, 20.0       # a funnel step, as leave_check.py picks a page
MAX_SPLITS = 8                          # where a step loses the most, the rest is a long tail
MIN_FUNNEL_DAYS = 14                    # two whole weeks, so weekends weigh the same
HEADING = "## The path to a regular reader"
GONE = re.compile(r"HTTP 4(?:04|10)\b")
LINE = re.compile(r"<!--\s*growth-path:\s*(\w+(?:/[\w-]+)?)\s+(?:#(\d+)|not-now\s+(\d{4}-\d{2}-\d{2}))\s*-->")
REPORT_NAME = re.compile(r"^\d{4}-\d{2}-\d{2}$")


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


# ------------------------------------------------------------ whose stage it is

def answers(text: str, on: date) -> dict[str, dict]:
    """{stage: {"issue": n} or {"until": date}} from one report written `on` that day."""
    out = {}
    for stage, issue, until in LINE.findall(text):
        if stage not in STAGES and "/" not in stage:
            continue
        if issue:
            out[stage] = {"issue": int(issue), "said": on.isoformat()}
            continue
        try:
            day = date.fromisoformat(until)
        except ValueError:
            continue
        if on < day <= on + timedelta(days=MAX_DAYS):
            out[stage] = {"until": until, "said": on.isoformat()}
    return out


def said_so_far(reports: Path) -> dict[str, list[dict]]:
    """{stage: answers, newest first} over the dated discover reports."""
    out: dict[str, list[dict]] = {s: [] for s in STAGES}
    for p in sorted((q for q in Path(reports).glob("*.md") if REPORT_NAME.match(q.stem)), reverse=True):
        for stage, a in answers(p.read_text(encoding="utf-8", errors="replace"), date.fromisoformat(p.stem)).items():
            out.setdefault(stage, []).append(a)
    return out


def why_not(answer: dict, now: datetime, issue: Callable[[int], dict]) -> str | None:
    """None when the answer still holds, else what is wrong with it. A number GitHub does not know is a
    wrong answer. Any other failed read says nothing about the answer, so it is taken at its word:
    raising here once left every figure in growth.json unwritten over one mistyped number."""
    from growth_split import TRUSTED, classify  # noqa: PLC0415
    if "until" in answer:
        return None if now.date() < date.fromisoformat(answer["until"]) else f"put off until {answer['until']}, which is past"
    n = answer["issue"]
    try:
        i = issue(n)
    except (RuntimeError, OSError, ValueError) as exc:
        if GONE.search(str(exc)):
            return f"#{n} does not exist"
        print(f"::warning::growth_path.py could not check #{n}, so its answer stands for now: {exc}", file=sys.stderr)
        return None
    labels = {(l.get("name") if isinstance(l, dict) else l) for l in i.get("labels") or []}
    if "pull_request" in i or (i.get("user") or {}).get("login") not in TRUSTED or classify(i, set()) != "growth":
        return f"#{n} is not a growth issue filed by the loop or the owner"
    if i.get("state") == "open":
        return f"#{n} is parked, so nobody will build it" if "parked" in labels else None
    closed = i.get("closed_at") and datetime.fromisoformat(i["closed_at"].replace("Z", "+00:00"))
    if i.get("state_reason") == "completed" and closed and now - closed < timedelta(days=SCORING_DAYS):
        return None
    return f"#{n} closed and its result is in, or it was closed without being built"


def owned(mdir: Path, issue: Callable[[int], dict], now: datetime, previous: list[dict] = ()) -> list[dict]:
    """`stages`, each with `owner` (the newest answer that holds, or None) and `unowned_since`.
    Only the newest answer counts: an older one that still held was replaced on purpose."""
    return _name_owners(stages(mdir), mdir, issue, now, previous)


def _name_owners(rows: list[dict], mdir: Path, issue, now: datetime, previous) -> list[dict]:
    since = {r.get("stage"): r.get("unowned_since") for r in previous or [] if isinstance(r, dict)}
    said = said_so_far(Path(mdir) / "discover")
    for r in rows:
        last = (said.get(r["stage"]) or [None])[0]
        wrong = why_not(last, now, issue) if last else "never answered"
        r["owner"] = None if wrong else last
        r["why_unowned"] = wrong
        r["unowned_since"] = (since.get(r["stage"]) or now.date().isoformat()) if wrong else None
    return rows


# ------------------------------------------------------------ the steps inside a tool

def _days(window) -> int:
    try:
        a, b = (date.fromisoformat(d) for d in window)
    except (TypeError, ValueError):
        return 0
    return (b - a).days + 1


def _pairs(funnel: dict) -> list[tuple[dict, dict]]:
    steps = [s for s in funnel.get("steps") or [] if isinstance(s, dict)]
    return list(zip(steps, steps[1:]))


def funnel_steps(mdir: Path) -> list[dict]:
    """A row for each pair of neighbouring steps both of which were counted. A later step above an
    earlier one is a miscount, so it is left out."""
    doc, rows, by = _load(mdir, "ga4-funnels.json"), {}, {}
    for f in doc.get("funnels") or []:
        if not isinstance(f, dict):
            continue
        start = max(filter(None, [(doc.get("window") or [None])[0], f.get("since")]), default=None)
        window = [start, (doc.get("window") or [None, None])[1]]
        for a, b in _pairs(f):
            n, of = b.get("sessions"), a.get("sessions")
            if not (_num(n) and _num(of) and 0 <= n <= of and of > 0):
                continue
            stage = f"{f.get('funnel')}/{a.get('step')}-{b.get('step')}"
            if f.get("split"):
                by.setdefault(stage, []).append({"split": f["split"], "count": n, "of": of, "lost": of - n})
                continue
            target = round(_target(n, of), 1)
            value = round(100 * n / of, 1)
            rows[stage] = {"stage": stage, "what": f"sessions in `{f.get('funnel')}` that went from `{a.get('step')}` "
                                                   f"to `{b.get('step')}`, %",
                           "funnel": f.get("funnel"), "value": value, "previous": None, "target": target, "count": n,
                           "of": of, "lost": of - n, "window": window, "exits": f.get("exits"),
                           "enough_data": of >= MIN_SESSIONS and target - value <= MAX_RISE and n < of
                           and _days(window) >= MIN_FUNNEL_DAYS}
    return [r | {"by": sorted(by.get(s, []), key=lambda x: -x["lost"])[:MAX_SPLITS]} for s, r in rows.items()]


def funnels(mdir: Path, issue: Callable[[int], dict], now: datetime, previous: list[dict] = ()) -> list[dict]:
    """`funnel_steps` with owners. `asked` is True on at most one: the unowned step that loses the most
    sessions, outside any funnel being changed. The others are not overdue, so they carry no
    `unowned_since`. A funnel asked about last time stays asked until it is answered."""
    rows = _name_owners(funnel_steps(mdir), mdir, issue, now, previous)
    busy = {r["funnel"] for r in rows if r["owner"]}
    free = [r for r in rows if r["enough_data"] and not r["owner"] and r["funnel"] not in busy]
    before = {r.get("stage") for r in previous or [] if isinstance(r, dict) and r.get("asked")}
    pick = max(free, key=lambda r: (r["stage"] in before, r["lost"], r["stage"]), default=None)
    for r in rows:
        r["asked"] = r is pick
        if not r["asked"]:
            r["unowned_since"] = None
    return rows


def reader(gh, repo: str) -> Callable[[int], dict]:
    return lambda n: json.loads(gh(["api", f"repos/{repo}/issues/{n}"]))


def lines_for(r: dict) -> dict[str, str]:
    """The two Evidence Block lines an issue on this stage copies as they stand. None when the stage
    was not measured: the broken export is the finding then, not the stage. A row missing any figure or
    its window is the same: "reads None" and "? to ?" would be copied into an issue as they stand."""
    window = r.get("window")
    if (any(r.get(k) is None for k in ("value", "count", "of", "target"))
            or not (isinstance(window, (list, tuple)) and len(window) == 2 and all(isinstance(d, str) for d in window))):
        return {"ga4_line": None, "metric_line": None}
    window = " to ".join(window)
    return {"ga4_line": f"ga4: stage `{r['stage']}` ({r['what']}) reads {r['value']}, {r['count']} of {r['of']}, "
                        f"{window} (`scripts/growth_path.py`)",
            "metric_line": f"metric: stage `{r['stage']}` under `{'funnels' if '/' in r['stage'] else 'path'}` in `measurements/growth.json` has `value` at "
                           f"least {r['target']} (from {r['value']}) in the 28 days after deploy"}


def table(rows: list[dict]) -> str:
    lines = ["| stage | what | now | before | target | counted |", "|---|---|---:|---:|---:|---|"]
    for r in rows:
        show = [("not read" if r["value"] is None else r["value"]),
                "" if r["previous"] is None else r["previous"], "" if r["target"] is None else r["target"]]
        counted = "" if r["value"] is None else f"{r['count']} of {r['of']}"
        lines.append(f"| `{r['stage']}` | {r['what']} | " + " | ".join(map(str, show)) + f" | {counted} |")
    return "\n".join(lines)


def whose(r: dict) -> str:
    o = r.get("owner")
    if not o:
        return f"**nobody** ({r.get('why_unowned')})"
    return f"#{o['issue']}" if "issue" in o else f"not now, asked again {o['until']}"


def markdown(rows: list[dict]) -> str:
    return "\n".join([HEADING, "", table(rows), "", *(f"- `{r['stage']}`: {whose(r)}" for r in rows)]) + "\n"


def unanswered(rows: list[dict], report: str, now: datetime, issue: Callable[[int], dict]) -> list[str]:
    """What is still wrong, one line a stage."""
    said, out = answers(report, now.date()), []
    # The persist job stamps the report with `date -u` after this runs; a run crossing 00:00 UTC is stamped
    # the next day, and an answer dated that day then fails the re-read in said_so_far() with the stage
    # unowned after a green check. So a date must also hold for a report written tomorrow.
    later = answers(report, now.date() + timedelta(days=1))
    for r in rows:
        if r.get("owner"):
            continue
        a = said.get(r["stage"])
        wrong = why_not(a, now, issue) if a else "no answer in the report"
        if a and "until" in a and r["stage"] not in later:
            wrong = (f"put off until {a['until']}, which a report written after midnight UTC would drop; "
                     "give a later date")
        if wrong:
            out.append(f"{r['stage']}: {wrong}")
    return out


def main(argv: list[str] | None = None, gh=None, now: datetime | None = None) -> int:
    from growth_split import run_gh  # noqa: PLC0415
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("ask")
    p.add_argument("--measurements", default="measurements")
    p.add_argument("--out", required=True)
    c = sub.add_parser("check")
    c.add_argument("--path", required=True)
    c.add_argument("--report", required=True)
    c.add_argument("--add", action="store_true", help="also add the table to a report that lacks it")
    a = ap.parse_args(argv)
    now = now or datetime.now(timezone.utc)
    issue = reader(gh or run_gh, os.environ.get("GH_REPO", "mahAnuj/astro-ai"))
    try:
        if a.cmd == "ask":
            before = _load(Path(a.measurements), "growth.json")
            rows = owned(Path(a.measurements), issue, now, before.get("path"))
            steps = funnels(Path(a.measurements), issue, now, before.get("funnels"))
            rows += [r for r in steps if r["asked"]]
            if not rows[-1].get("asked"):
                print("No step inside a tool or a sign-up is asked about: " + (
                    "each is being changed, or has too few sessions or days to judge." if steps else "none is measured yet."))
            Path(a.out).write_text(json.dumps([r | lines_for(r) for r in rows], indent=1) + "\n", encoding="utf-8")
            print(markdown(rows))
            return 0
        rows = json.loads(Path(a.path).read_text(encoding="utf-8"))
        report = Path(a.report).read_text(encoding="utf-8")
        left = unanswered(rows, report, now, issue)
    except (RuntimeError, OSError, ValueError, KeyError, TypeError) as exc:
        print(f"::warning::growth_path.py {a.cmd} could not run: {exc!r}")
        return 2
    if a.add and HEADING not in report:
        Path(a.report).write_text(report.rstrip() + "\n\n" + markdown(rows) + "\nAdded by the workflow: the run did "
                                  "not say who owns each stage.\n", encoding="utf-8")
    if left:
        print("::error::nobody owns " + "; ".join(left))
        return 1
    print("every stage of the path has an owner or a date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
