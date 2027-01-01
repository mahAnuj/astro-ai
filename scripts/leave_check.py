#!/usr/bin/env python3
"""Pick the busiest page where readers leave, and say what a fix would have to show (2026-12-28).

WHY
---
The owner, 2026-12-28, on readers dropping out: is the loop "not working like we are working now to
find where the user are dropping from funnel and how to recover it". It read the numbers every day
and filed nothing about `/hi/rashifal`, the second busiest landing, whose readers left after 24
seconds. `seo-growth` was told to find "the step that loses the most people" and had no figure that
says so. This is that figure turned into one pick a week, by rule, so it does not depend on an agent
noticing.

    fetch_ga4.py --days 14 --leaving > /tmp/ga4-leaving.json
    leave_check.py pick --leaving /tmp/ga4-leaving.json --out /tmp/leave-check.json
    leave_check.py report --pick /tmp/leave-check.json --report /tmp/report.md

THE RULE
--------
1. LOST is the sessions that never reached a second page. On a page people open for a quick answer
   (a daily rashifal, the Panchang, a tool) someone who read and left got what they came for, so
   only those who left quickly count. On an article both count: it exists to lead somewhere.
2. ENOUGH DATA. A pick is only useful if its fix can be scored. `smallest_rise` is the smallest rise
   in the share that goes on which this page's traffic can tell from chance (this window against
   the 28 days after the fix, one-sided 5%, 80% power). Above MAX_RISE no single change is that
   good, so the page has too little data and is not picked, nor is one under MIN_SESSIONS. The target is that rise, and never under
   MIN_RISE. If no page passes, the check says so and picks nothing.
3. ONE A WEEK, ONCE A PAGE. Nothing is picked within QUIET_DAYS of the last pick, and a page picked
   is left alone while its issue is open and for SCORING_DAYS after it closes, so two changes are
   never scored as one. Read from the issues' own hidden marker, trusted authors only.

The fix is written by `seo-growth` (.claude/commands/discover.md, "The leave check"): this file never
says what to change. No model, one GitHub read. EXIT CODES: 0 written, including "nothing to pick";
2 the figures are missing or unreadable.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from growth_split import TRUSTED, run_gh  # noqa: E402

MIN_RISE, MAX_RISE = 0.10, 0.20
MIN_SESSIONS = 40            # under this the arithmetic below is not to be trusted
Z = 1.645 + 0.842            # one-sided 5%, 80% power
SCORE_WINDOW_DAYS = 28
SCORING_DAYS = 35            # 28 days after the deploy, the 3 GA4 lags, and slack
QUIET_DAYS = 6
MAX_CANDIDATES = 4
MARK = re.compile(r"<!--\s*leave-check:\s*(/\S*)\s*-->")
HEADING = "## Where readers leave"
#: Opened for a quick answer: the daily rashifal and the tools. `/` is the birth form, whose answer
#: is another page, and `/learn/` and the year's rashifal are for reading on.
ANSWER_PAGE = re.compile(
    r"^(/hi)?/(rashifal(/[a-z]+)?|panchang|muhurat(/.*)?|ask|matching|numerology(/.*)?"
    r"|manglik-check|sade-sati-check|moon-sign|kaal-sarp-check|today|festivals)$")


def smallest_rise(went_on: int, sessions: int, days: int) -> float:
    """The smallest rise in the share that goes on that this traffic can tell from chance."""
    p = (went_on + 2) / (sessions + 4)     # never 0, where the spread would read as none
    after = sessions * SCORE_WINDOW_DAYS / days
    return Z * math.sqrt(p * (1 - p) * (1 / sessions + 1 / after))


def candidate(row: dict, days: int, window: list[str]) -> dict:
    answer = bool(ANSWER_PAGE.match(row["path"]))
    lost = row["left_quickly"] if answer else row["left"]
    rise = smallest_rise(row["went_on"], row["sessions"], days)
    rate = row["went_on"] / row["sessions"]
    target = min(rate + max(rise, MIN_RISE), 1.0)
    floor = round(0.75 * row["sessions"] * SCORE_WINDOW_DAYS / days)
    return {
        "path": row["path"], "lost": lost, "answer_page": answer,
        "sessions": row["sessions"], "went_on": row["went_on"], "went_on_rate": round(rate, 3),
        "left_after_reading": row["left_after_reading"], "left_quickly": row["left_quickly"],
        "avg_engagement_seconds": row["avg_engagement_seconds"],
        "direct_sessions": row["direct_sessions"],
        "smallest_rise": round(rise, 3), "enough_data": row["sessions"] >= MIN_SESSIONS and rise <= MAX_RISE and lost > 0,
        "target_rate": round(target, 3),
        "ga4_line": (f"ga4: {row['went_on']} of {row['sessions']} sessions that began on `{row['path']}` reached "
                     f"a second page ({rate:.0%}), {window[0]} to {window[1]}, Direct left out "
                     f"(`fetch_ga4.py --leaving`)"),
        "metric_line": (f"metric: `went_on_rate` for `{row['path']}` in `measurements/ga4-leaving.json` is at least "
                        f"{target:.0%} (from {rate:.0%}) on at least {floor} sessions, in the 28 days after deploy"),
    }


def earlier_picks(issues: list[dict], now: datetime) -> tuple[dict[str, int], dict | None]:
    """({page: issue} still being worked or scored, the pick already made this week or None)."""
    busy, recent = {}, None
    for i in issues:
        m = MARK.search(i.get("body") or "")
        if not m or "pull_request" in i or (i.get("user") or {}).get("login") not in TRUSTED:
            continue
        created = datetime.fromisoformat(i["created_at"].replace("Z", "+00:00"))
        closed = i.get("closed_at") and datetime.fromisoformat(i["closed_at"].replace("Z", "+00:00"))
        if not closed or now - closed < timedelta(days=SCORING_DAYS):
            busy.setdefault(m.group(1), i["number"])
        if now - created < timedelta(days=QUIET_DAYS) and (recent is None or i["number"] > recent["issue"]):
            recent = {"issue": i["number"], "path": m.group(1)}
    return busy, recent


def build(doc: dict, issues: list[dict] | None, now: datetime) -> dict:
    days, window = int(doc["days"]), doc["window"]
    rows = sorted((candidate(r, days, window) for r in doc["rows"]), key=lambda c: (-c["lost"], c["path"]))
    enough = [c for c in rows if c["enough_data"]]
    out = {"source": "leave_check.py", "window": window, "days": days, "pick": None, "why_none": None,
           "next": [], "being_scored": {}, "pages": rows}
    if issues is None:
        out["why_none"] = "the earlier picks could not be read from GitHub, so a page could be picked twice"
        return out
    busy, recent = earlier_picks(issues, now)
    out["being_scored"] = busy
    free = [c for c in enough if c["path"] not in busy]
    if recent:
        out["why_none"] = f"this week's pick is already filed: #{recent['issue']} on {recent['path']}"
    elif not enough:
        out["why_none"] = ("too little data: no page has enough visits for a fix to be told from chance "
                           f"(a rise of {MAX_RISE:.0%} or less in the share that goes on)")
    elif not free:
        out["why_none"] = "every page with enough visits already has a fix being built or scored"
    else:
        out["pick"], out["next"] = free[0], free[1:MAX_CANDIDATES]
    return out


def markdown(d: dict) -> str:
    lines = [HEADING, "", f"Sessions that began on the page, {d['window'][0]} to {d['window'][1]}, Direct left out.", ""]
    if d["pick"]:
        p = d["pick"]
        lines += [f"**Pick: `{p['path']}`.** {p['lost']} of {p['sessions']} readers lost; {p['went_on']} "
                  f"({p['went_on_rate']:.0%}) reached a second page. Target {p['target_rate']:.0%}.", ""]
    else:
        lines += [f"**No pick:** {d['why_none']}.", ""]
    lines += ["| page | sessions | reached a second page | left after reading | left quickly | lost | enough data |",
              "|---|---:|---:|---:|---:|---:|---|"]
    for c in d["pages"][:8]:
        lines.append(f"| `{c['path']}` | {c['sessions']} | {c['went_on']} ({c['went_on_rate']:.0%}) | "
                     f"{c['left_after_reading']} | {c['left_quickly']} | {c['lost']} | "
                     f"{'yes' if c['enough_data'] else 'no'} |")
    return "\n".join(lines) + "\n"


def read_issues(gh=run_gh) -> list[dict] | None:
    repo = os.environ.get("GH_REPO", "mahAnuj/astro-ai")
    try:
        out: list[dict] = []
        for page in range(1, 6):
            got = json.loads(gh(["api", f"repos/{repo}/issues?labels=growth&state=all&sort=created"
                                        f"&direction=desc&per_page=100&page={page}"]))
            out += got
            if len(got) < 100:
                break
        return out
    except (RuntimeError, OSError, ValueError) as exc:
        print(f"::warning::leave_check.py could not read the earlier picks: {exc}")
        return None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("pick")
    p.add_argument("--leaving", required=True)
    p.add_argument("--out", required=True)
    r = sub.add_parser("report", help="add the block to a report that lacks it")
    r.add_argument("--pick", required=True)
    r.add_argument("--report", required=True)
    a = ap.parse_args(argv)
    src = Path(a.leaving if a.cmd == "pick" else a.pick)
    try:
        doc = json.loads(src.read_text(encoding="utf-8"))
        if a.cmd == "pick":
            doc = build(doc, read_issues(), datetime.now(timezone.utc))
        text = markdown(doc)
    except (OSError, ValueError, KeyError, TypeError, ZeroDivisionError) as exc:
        print(f"::warning::leave_check.py could not read {src}: {exc!r}")
        return 2
    if a.cmd == "pick":
        Path(a.out).write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
        print(text)
        return 0
    report = Path(a.report)
    have = report.read_text(encoding="utf-8") if report.exists() else ""
    if have and HEADING not in have:
        report.write_text(have.rstrip() + "\n\n" + text + "\nAdded by the workflow: the run did not "
                          "say what it did with this pick.\n", encoding="utf-8")
        print("::warning::the discover report did not mention the leave check; its table was added")
    return 0


if __name__ == "__main__":
    sys.exit(main())
