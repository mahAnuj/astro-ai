#!/usr/bin/env python3
"""Is each loop alive, is it producing, and which agent is failing? (#345)

THE DOMINANT FAILURE IN THIS SYSTEM IS SILENCE, NOT BAD WORK
------------------------------------------------------------
Measured 2026-10-14 across the fourteen active workflows: two had a red most-
recent run and one had never executed at all, and none of that was visible
anywhere. So this reports in three layers, in this order:

  LIVENESS   did the loop run when it was due?
  YIELD      when it ran, did anything come out?
  AGENTS     when nothing came out, which agent stopped?

Liveness first because a loop that never runs cannot produce bad work to grade,
and a yield metric over zero runs reads as a flawless 0/0.

"NEVER RUN" IS TWO DIFFERENT FACTS
----------------------------------
`agent-research.yml` has never run. It is not broken: it landed on `main` on a
Thursday and its cron is Wednesday, so its first slot had not arrived. A naive
"0 runs = dead" check would have filed a bug against a healthy loop, and the
near-miss is the reason this script computes SLOTS DUE SINCE THE FILE LANDED
rather than counting runs. `0 of 0` is `not-due-yet`; `0 of 3` is `dormant`.

A RED RUN IS NOT AUTOMATICALLY A FAILING AGENT
-----------------------------------------------
`loop-outcomes.yml` is red because its script exits 1 when it finds something
broken -- the redness is the report working. `agent-design.yml` is red because
`claude-code-action` itself failed. Both are `conclusion: failure` and they
mean opposite things, so a loop may declare `red_means_finding: true` in
SELF_REPORTING below and is then classified `reporting` rather than `broken`.
Colouring both red teaches a reader to ignore red.

WHAT THIS DOES NOT CATCH, STATED PLAINLY
-----------------------------------------
Every per-agent figure here is parsed from the agents' OWN comments. That
catches an agent that stops, crashes or regresses. It cannot catch one that
writes a confident comment and does nothing -- the failure this repo has
actually suffered ("it wrote USER AUTHORISED PUSH, then cited its own line").
The defence against that is the gates, which judge the artifact rather than the
story about it, and no metric here substitutes for them.

Comments no pattern claims are COUNTED and reported as `unmatched`, never
dropped. A parser that silently matches 40% of its input looks identical to one
that matches all of it.

WORKFLOW RUNS (#1133 slice 4a)
------------------------------
A second, separate file, `measurements/workflow-runs.json`, holds per-workflow
run counts over 1, 7 and 30 days, the declared triggers, whether LOOP_PAUSED
gates the workflow, the LOOP_PAUSED value the collector was handed, and the
latest `verify-production` runs. It is written AFTER agents.json and can never
fail or delay it. The design and the probes behind it are in
docs/decisions/2026-12-05-ops-workflow-runs-collector.md.

Stdlib plus the `gh` CLI. Zero LLM calls.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import subprocess
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKFLOWS = ROOT / ".github" / "workflows"

#: Loops whose non-zero exit is a FINDING, not a fault. See the module header.
SELF_REPORTING = {"loop-outcomes.yml"}

#: Which agent a comment belongs to. Checked IN ORDER, first match wins, so a
#: narrow pattern must precede a broad one. Every pattern is anchored at the
#: start of the body (after optional markdown emphasis or heading marks),
#: because an agent NAMED in the middle of a sentence is being discussed, not
#: speaking -- "escalated to chief" is written by the cycle, not by chief.
_LEAD = r"^[\s>*#_]{0,8}"
AGENT_PATTERNS: tuple[tuple[str, str], ...] = (
    ("qa",              _LEAD + r"QA[\s:(]|" + _LEAD + r"QA round \d"),
    ("chief",           _LEAD + r"chief ruling"),
    ("steward",         _LEAD + r"steward[\s,:(]"),
    ("analyst",         _LEAD + r"(Analyst score|Post-ship score)"),
    # Renamed 2026-11-19; the old names still match, so 30 days of history does not split.
    ("infra-reviewer",  _LEAD + r"infra-(reviewer|lead)"),
    ("seo-growth",      _LEAD + r"(seo-growth|conversion-lead)"),
    ("architect",       _LEAD + r"architect\b"),
    ("frontend-engineer", _LEAD + r"frontend-engineer\b"),
    ("backend-engineer", _LEAD + r"(backend-)?engineer\b"),
    ("project-manager", _LEAD + r"project-manager\b"),
    ("product-manager", _LEAD + r"product-manager\b"),
    # Broadest, so it sits last: the cycle narrating its own steps.
    ("agent-cycle",     _LEAD + r"(agent-cycle|Autonomous cycle)"),
)
_COMPILED = tuple((name, re.compile(pat, re.I)) for name, pat in AGENT_PATTERNS)

#: A QA verdict line. `qa.md` says "PASS is a report, not an action", and the
#: wording has drifted across runs ("QA: PASS", "QA round 1: FAIL",
#: "QA: PASS — independent"), so the verdict is read as the first PASS/FAIL
#: token after a leading `QA`, not from a fixed sentence.
QA_VERDICT = re.compile(r"^[\s>*#_]{0,8}QA\b[^\n]{0,80}?\b(PASS|FAIL)\b", re.I)

#: `- cron: "0 23 * * *"` inside a workflow. Deliberately a line regex and not
#: a YAML parse: this script runs in the `commit` job, which has no `uv sync`
#: and therefore no PyYAML. Every schedule in this repo is a flat list of
#: quoted crons directly under `on: schedule:`, and a file whose cron this
#: cannot read is reported as `cadence: null` rather than assumed daily.
CRON_LINE = re.compile(r"^\s*-\s*cron:\s*['\"]?([^'\"#\n]+?)['\"]?\s*(?:#.*)?$", re.M)


def gh(*args: str) -> str:
    """`gh` with its stderr surfaced. A 403 here must not read as empty data."""
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args)} failed: {r.stderr.strip()[:300]}")
    return r.stdout


def gh_json(*args: str):
    return json.loads(gh(*args) or "null")


def gh_json_pages(*args: str) -> list:
    """`gh api --paginate --jq` emits ONE JSON VALUE PER PAGE, concatenated.

    `json.loads` on that raises "Extra data: line 2 column 1" the moment a
    result spills past the first page -- which is to say, as soon as there is
    enough data to be worth reading. Decoded incrementally instead, so this
    does not depend on a `gh` new enough for `--slurp`.
    """
    text = gh(*args)
    dec, out, i, n = json.JSONDecoder(), [], 0, len(text)
    while i < n:
        while i < n and text[i] in " \t\r\n":
            i += 1
        if i >= n:
            break
        val, i = dec.raw_decode(text, i)
        out.extend(val if isinstance(val, list) else [val])
    return out


# ── liveness ────────────────────────────────────────────────────────────────

def parse_crons(text: str) -> list[tuple[int, int, set[int] | None]]:
    """Every cron in a workflow as (minute, hour, weekdays-or-None-for-daily).

    Supports the shapes this repo uses: numeric minute and hour, `*` for day of
    month and month, and `*` or a comma list for day of week. Anything else
    raises, because a cron silently misread as daily would report a weekly loop
    as missing six slots a week -- a false alarm is as corrosive here as a miss.
    """
    out = []
    for raw in CRON_LINE.findall(text):
        parts = raw.split()
        if len(parts) != 5:
            raise ValueError(f"not a 5-field cron: {raw!r}")
        minute, hour, dom, month, dow = parts
        if dom != "*" or month != "*":
            raise ValueError(f"day-of-month/month crons are not supported: {raw!r}")
        if not minute.isdigit() or not hour.isdigit():
            raise ValueError(f"only a fixed minute and hour are supported: {raw!r}")
        days = None if dow == "*" else {int(d) % 7 for d in dow.split(",")}
        out.append((int(minute), int(hour), days))
    return out


def slots_due(crons, since: datetime, until: datetime) -> int:
    """How many times these crons came due in (since, until].

    Walks days rather than solving it in closed form: the windows here are
    weeks, the loop is a few hundred iterations, and a closed form would need a
    test this does not have.
    """
    n = 0
    day = since.replace(hour=0, minute=0, second=0, microsecond=0)
    while day <= until:
        for minute, hour, days in crons:
            # cron day-of-week is 0=Sunday; Python's weekday() is 0=Monday.
            if days is not None and ((day.weekday() + 1) % 7) not in days:
                continue
            at = day.replace(hour=hour, minute=minute)
            if since < at <= until:
                n += 1
        day += timedelta(days=1)
    return n


def schedule_since(path: Path, repo: str) -> str | None:
    """When this workflow was LAST edited on `main`, ISO-8601, or None.

    Last edited, not first created, and the difference is a false alarm this
    script produced on its first run. `agent-work.yml` has carried a 23:00 cron
    since 2026-10-08 and gained a second at 11:00 on 2026-10-13 (#337). Counting
    the CURRENT crons from the file's CREATION credits six days of 11:00 slots
    that no schedule ever declared, and the loop was reported as missing eight
    slots it was never due for.

    A schedule is only knowable from the moment it was last written, so that is
    where the window starts. The cost is honest and worth naming: a workflow
    edited every few days never accumulates enough slots to be judged, and
    reports `not-due-yet` rather than a verdict built on a cadence that was not
    in force.

    `git log` first: free and exact. The `commit` job checks out shallow, so
    this normally returns nothing and the API answers instead -- one request per
    workflow, twice a day.
    """
    rel = path.relative_to(ROOT).as_posix()
    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%aI", "--", rel],
            capture_output=True, text=True, cwd=ROOT, check=True).stdout.strip()
        if out:
            return out.splitlines()[0]
    except (subprocess.CalledProcessError, OSError):
        pass
    try:
        commits = gh_json("api", f"repos/{repo}/commits?path={rel}&per_page=1")
        if commits:
            return commits[0]["commit"]["author"]["date"]
    except (RuntimeError, ValueError, KeyError, IndexError):
        pass
    return None


def liveness(repo: str, now: datetime, days: int) -> list[dict]:
    """One row per active workflow: due, observed, and a verdict."""
    runs = gh_json("api", f"repos/{repo}/actions/workflows", "--jq",
                   '[.workflows[] | select(.state=="active") | {name,path,id}]') or []
    window_start = now - timedelta(days=days)
    rows = []
    for wf in runs:
        name = wf["path"].split("/")[-1]
        path = WORKFLOWS / name
        cadence, err, crons = None, None, []
        if path.is_file():
            try:
                crons = parse_crons(path.read_text())
                cadence = [f"{m:02d} {h:02d} * * {'*' if d is None else ','.join(map(str, sorted(d)))}"
                           for m, h, d in crons]
            except ValueError as exc:
                err = str(exc)

        recent = gh_json("api", f"repos/{repo}/actions/workflows/{wf['id']}/runs"
                                f"?per_page=100&created=>{window_start:%Y-%m-%d}",
                         "--jq", '[.workflow_runs[] | {created_at, conclusion, status, event}]') or []
        scheduled = [r for r in recent if r["event"] == "schedule"]
        last = gh_json("api", f"repos/{repo}/actions/workflows/{wf['id']}/runs?per_page=1",
                       "--jq", '.workflow_runs[0] | {created_at, conclusion, status} // null')

        born = schedule_since(path, repo) if crons else None
        start = window_start
        if born:
            born_dt = datetime.fromisoformat(born.replace("Z", "+00:00")).astimezone(timezone.utc)
            start = max(start, born_dt)
        due = slots_due(crons, start, now) if crons else None

        if not crons:
            verdict = "on-demand"            # no schedule: triggered by an event
        elif due == 0:
            verdict = "not-due-yet"          # the agent-research case
        elif not scheduled:
            verdict = "dormant"              # due and never came
        elif last and last.get("conclusion") == "failure":
            verdict = "reporting" if name in SELF_REPORTING else "broken"
        elif len(scheduled) < due:
            verdict = "missing-slots"
        else:
            verdict = "ok"

        rows.append({
            "workflow": name, "display": wf["name"],
            "cadence": cadence, "cadence_error": err,
            "schedule_since": born,
            "slots_due": due,
            "runs_scheduled": len(scheduled),
            "runs_total": len(recent),
            "last_run": (last or {}).get("created_at"),
            "last_conclusion": (last or {}).get("conclusion") or (last or {}).get("status"),
            # Is the LAST RUN red, amber or green, independent of the verdict?
            #
            # The two answer different questions and /admin/ops needs both. The
            # verdict grades the SCHEDULE -- a loop between slots is
            # `not-due-yet` whether its last run was green or red -- and for six
            # days `agent-measure` read healthy on that page while every run was
            # failing to push (#393). `agent-design` sits at `not-due-yet` right
            # now with a `failure` as its most recent run.
            #
            # Computed here rather than in the template because SELF_REPORTING
            # lives here: `loop-outcomes` exits non-zero when it FINDS
            # something, so painting its red the same red as a crash is the
            # thing this file's own header warns teaches a reader to ignore red.
            # A template deriving the colour from the conclusion string alone
            # could not know that, and would have got it wrong.
            "last_run_health": _health((last or {}).get("conclusion"),
                                       (last or {}).get("status"),
                                       name in SELF_REPORTING),
            "verdict": verdict,
        })
    rows.sort(key=lambda r: (r["verdict"] != "broken", r["verdict"] != "dormant", r["workflow"]))
    return rows


def _health(conclusion: str | None, status: str | None, self_reporting: bool) -> str:
    """"green" | "red" | "amber" | "running" | "unknown" for the most recent run.

    `unknown`, never a default of green: a loop that has never run has no health
    and saying otherwise is the silence this whole file exists to break. A run
    still in flight is `running` for the same reason -- `in_progress` carries no
    conclusion, and the first version of the column painted it green.
    """
    if conclusion in (None, ""):
        if status in ("in_progress", "queued", "requested", "waiting", "pending"):
            return "running"
        return "unknown"
    if conclusion == "success":
        return "green"
    if conclusion in ("cancelled", "skipped", "neutral", "stale", "action_required"):
        return "amber"
    # failure, timed_out, startup_failure
    return "amber" if self_reporting else "red"


# ── agents ──────────────────────────────────────────────────────────────────

def classify(body: str) -> str | None:
    for name, rx in _COMPILED:
        if rx.search(body):
            return name
    return None


def agents(repo: str, now: datetime, days: int) -> dict:
    """Per-agent activity and QA rounds, parsed from issue comments.

    One endpoint for the whole repo (`issues/comments?since=`), not one request
    per issue: the per-issue shape would be ~66 requests against a 1,000/hour
    budget, twice a day, to read the same rows.
    """
    since = (now - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    raw = gh_json_pages("api", "--paginate",
                        f"repos/{repo}/issues/comments?since={since}&per_page=100",
                        "--jq", '[.[] | {user: .user.login, body, created_at, '
                                'issue: (.issue_url | split("/") | last)}]')

    # `claude[bot]` is the agents speaking. `github-actions[bot]` is the
    # workflows' own notices -- merge receipts, close-on-evidence messages --
    # which no agent wrote, so counting them as unmatched would make the parser
    # look 40% blind when the misses are mostly not agent comments at all.
    bots = [c for c in raw if c["user"] == "claude[bot]"]
    automation = [c for c in raw if c["user"] == "github-actions[bot]"]
    by_agent: Counter[str] = Counter()
    unmatched = []
    qa_by_issue: dict[str, list[str]] = defaultdict(list)

    for c in bots:
        who = classify(c["body"])
        if who is None:
            unmatched.append({"issue": c["issue"], "at": c["created_at"],
                              "head": " ".join(c["body"][:90].split())})
            continue
        by_agent[who] += 1
        if who == "qa":
            m = QA_VERDICT.search(c["body"])
            if m:
                qa_by_issue[c["issue"]].append(m.group(1).upper())

    # Rounds per issue, and how often the FIRST submission failed. /bug records
    # fifteen QA passes with every one failing its first submission; this is
    # the number that says whether that is still true.
    rounds = {k: v for k, v in qa_by_issue.items() if v}
    first_fail = sum(1 for v in rounds.values() if v[0] == "FAIL")
    reached_pass = sum(1 for v in rounds.values() if "PASS" in v)
    return {
        "window_days": days,
        "comments_total": len(raw),
        "comments_by_agents": len(bots),
        "comments_by_automation": len(automation),
        "by_agent": dict(by_agent.most_common()),
        "unmatched_count": len(unmatched),
        "unmatched_pct": round(len(unmatched) / len(bots) * 100) if bots else None,
        "unmatched_sample": unmatched[:8],
        "qa": {
            "issues_with_a_verdict": len(rounds),
            "issues_reaching_pass": reached_pass,
            "first_submission_failed": first_fail,
            "first_submission_fail_pct": round(first_fail / len(rounds) * 100) if rounds else None,
            "rounds_per_issue": {k: v for k, v in sorted(rounds.items(), key=lambda kv: -len(kv[1]))},
            "max_rounds": max((len(v) for v in rounds.values()), default=0),
        },
    }


# ── yield ───────────────────────────────────────────────────────────────────

def yield_view(loop_path: Path) -> dict:
    """Delivery yield, read from measurements/loop.json rather than recomputed.

    Two files disagreeing about how many cycles shipped is worse than one file
    saying nothing, so this never queries the API for something loop.json
    already records.
    """
    if not loop_path.is_file():
        return {"ok": False, "why": f"{loop_path.name} not present"}
    doc = json.loads(loop_path.read_text())
    rows = doc.get("rows") or []
    work = [r for r in rows if r.get("workflow") == "agent-work"]
    outcomes = Counter(r["outcome"] for r in work)
    mins = sorted(r["minutes"] for r in work if isinstance(r.get("minutes"), (int, float)))
    shipped = outcomes.get("shipped", 0)
    return {
        "ok": True,
        "cycles": len(work),
        "outcomes": dict(outcomes.most_common()),
        "yield_pct": round(shipped / len(work) * 100) if work else None,
        "median_minutes": mins[len(mins) // 2] if mins else None,
        "minutes_total": round(sum(mins), 1),
        # Runner minutes spent per issue that actually shipped. The only cost
        # signal available per loop: the Claude subscription is flat and cannot
        # be attributed per run.
        "minutes_per_shipped": round(sum(mins) / shipped, 1) if shipped else None,
    }


# ── workflow runs (#1133 slice 4a) ──────────────────────────────────────────

#: Trailing windows in days, each ending at the collector's one `now`. The file
#: carries them and the validator checks them, so cutting this to (1, 7) -- the
#: documented fallback if the crawl costs too much -- needs no other change.
WINDOWS = (1, 7, 30)
DEPLOY_ROWS = 20
DEPLOY_WORKFLOW = "verify-production.yml"
#: agent-merge merges with GITHUB_TOKEN and dispatches verify-production itself;
#: the weekly `schedule` run is a drift check, not a deploy.
DEPLOY_EVENTS = ("push", "workflow_dispatch")
#: gh requests that spend quota, per collection. The rate_limit read is free and
#: not counted. GITHUB_TOKEN is 1,000/h per repository and shared with pr-gates,
#: agent-merge and the queue, so a crawl that cannot finish inside this stops.
#: RUNS_SECONDS is the wall-clock ceiling: the crawl measured 381 s (PR #1711
#: author) and 408.5 s (QA on PR #1711), so the ceiling is at least 1.4x the
#: slower figure; 420 left 11.5 s of margin and could null the largest workflow.
RUNS_BUDGET = 260
RATE_FLOOR = 250
RUNS_SECONDS = 600
#: Listing stops returning rows after 1,000 results per search (page 10 holds
#: the last 100); `total_count` itself caps at 2,500. Probed 2026-12-05.
SEARCH_CAP = 1000
PAGE = 100
MAX_SPLIT_DEPTH = 6

#: The closed vocabulary for "not read". No gh stderr ever reaches the file.
WHY = frozenset({"budget", "rate", "api", "truncated", "mismatch", "invalid"})
#: The one fixed sentence a missing LOOP_PAUSED is reported with.
PAUSED_ABSENT = "not passed to the collector"

#: Every run lands in exactly one bucket, so the five sum to `total` by
#: construction. `startup_failure` is a real, frequent conclusion here
#: (agent-merge) and `status=` cannot filter on it, so it is bucketed by hand.
#: `cancelled` stays out of `failure`: most are concurrency supersedes.
BUCKETS = ("success", "failure", "cancelled", "skipped", "other")
CONCLUSION_BUCKET = {
    "success": "success",
    "failure": "failure", "timed_out": "failure", "startup_failure": "failure",
    "cancelled": "cancelled",
    "skipped": "skipped",
}

#: One table for what well-formed means, used by the producer and the validator.
WF_KEY = re.compile(r"[A-Za-z0-9._-]{1,80}\.yml")
TRIGGER = re.compile(r"[a-z_]{1,32}")
WORD = re.compile(r"[a-z_]{1,24}")
SHA40 = re.compile(r"[0-9a-f]{40}")
ISO_Z = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ")
#: ops_activity.RUN_ID_DIGITS; the Cycle Detail route accepts no longer id.
RUN_ID_DIGITS = 18

#: Only ints, words and ids are requested. No run name, title, branch or actor,
#: so text a pull-request author controls cannot reach the file.
RUNS_JQ = ('{total: .total_count, runs: [.workflow_runs[] | '
           '{id, run_attempt, conclusion, status, created_at}]}')
DEPLOY_JQ = ('[.workflow_runs[] | '
             '{id, head_sha, event, status, conclusion, created_at, updated_at}]')


class RunsStop(Exception):
    """A workflow could not be counted. `.why` is a word from WHY, never gh's text."""

    def __init__(self, why: str):
        super().__init__(why)
        self.why = why


def _fmt(dt: datetime) -> str:
    return dt.strftime("%Y-%m-%dT%H:%M:%SZ")


def _ts(s) -> datetime | None:
    if not isinstance(s, str) or not ISO_Z.fullmatch(s):
        return None
    try:
        return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def _int(v, lo: int = 0) -> bool:
    return type(v) is int and v >= lo       # a bool is not a count


def _run_id(v) -> bool:
    return type(v) is int and 0 < v < 10 ** RUN_ID_DIGITS


class Crawl:
    """The request meter. Every quota-spending call goes through `page`/`spend`."""

    def __init__(self, repo: str, clock=time.monotonic):
        self.repo, self.clock = repo, clock
        self.requests = 0
        self.started = clock()

    def spend(self) -> None:
        if self.requests >= RUNS_BUDGET or self.clock() - self.started > RUNS_SECONDS:
            raise RunsStop("budget")
        self.requests += 1

    def rate_low(self) -> bool:
        """Is the shared token under RATE_FLOOR? An unreadable meter says no."""
        try:
            left = int(gh("api", "rate_limit", "--jq", ".resources.core.remaining").strip())
        except (RuntimeError, ValueError, OSError):
            return False
        return left < RATE_FLOOR

    def page(self, workflow: str, start: str, end: str, n: int) -> tuple[int, list]:
        self.spend()
        try:
            doc = gh_json("api", f"repos/{self.repo}/actions/workflows/{workflow}/runs"
                                 f"?per_page={PAGE}&page={n}&created={start}..{end}",
                          "--jq", RUNS_JQ)
        except (RuntimeError, ValueError, OSError):
            raise RunsStop("api")
        if (not isinstance(doc, dict) or not _int(doc.get("total"))
                or not isinstance(doc.get("runs"), list)):
            raise RunsStop("invalid")
        return doc["total"], doc["runs"]


def list_range(crawl: Crawl, workflow: str, start: str, end: str,
               first: tuple[int, list] | None = None, depth: int = 0) -> tuple[list, int]:
    """(runs, total_count) for runs created in [start, end], both inclusive.

    `created=A..B` with full timestamps is exact to the second at both ends
    (probed 2026-12-05), so two disjoint halves [a, mid] and [mid+1s, b] lose and
    repeat nothing. A range over the 1,000-result search cap is bisected rather
    than truncated; past MAX_SPLIT_DEPTH it is `truncated`, never a short count.
    """
    total, runs = first if first is not None else crawl.page(workflow, start, end, 1)
    if total > SEARCH_CAP:
        a, b = _ts(start), _ts(end)
        if depth >= MAX_SPLIT_DEPTH or a is None or b is None or b <= a:
            raise RunsStop("truncated")
        mid = a + (b - a) // 2
        lo_runs, lo_total = list_range(crawl, workflow, start, _fmt(mid), None, depth + 1)
        hi_runs, hi_total = list_range(crawl, workflow, _fmt(mid + timedelta(seconds=1)),
                                       end, None, depth + 1)
        return lo_runs + hi_runs, lo_total + hi_total
    out = list(runs)
    for n in range(2, math.ceil(total / PAGE) + 1):
        out += crawl.page(workflow, start, end, n)[1]
    return out, total


def count_windows(runs: list, now: datetime) -> dict:
    """Counts per window from the listed runs. A malformed run is `invalid`, not skipped."""
    counts = {str(n): {"total": 0, **{b: 0 for b in BUCKETS}, "reran": 0} for n in WINDOWS}
    for r in runs:
        if not isinstance(r, dict) or not _run_id(r.get("id")) or not _int(r.get("run_attempt"), 1):
            raise RunsStop("invalid")
        created = _ts(r.get("created_at"))
        conclusion = r.get("conclusion")
        if created is None or not (conclusion is None or isinstance(conclusion, str)):
            raise RunsStop("invalid")
        bucket = CONCLUSION_BUCKET.get(conclusion, "other")
        for n in WINDOWS:
            if created >= now - timedelta(days=n):
                c = counts[str(n)]
                c["total"] += 1
                c[bucket] += 1
                if r["run_attempt"] > 1:
                    c["reran"] += 1
    return counts


def workflow_counts(crawl: Crawl, workflow: str, now: datetime,
                    first: tuple[int, list]) -> dict:
    start = _fmt(now - timedelta(days=max(WINDOWS)))
    runs, total = list_range(crawl, workflow, start, _fmt(now), first)
    by_id = {}
    for r in runs:
        if isinstance(r, dict):
            by_id[r.get("id")] = r
    # Distinct ids must equal what the API says the ranges hold: a short or a
    # repeated page is a wrong count, and `null` is the honest answer to it.
    if len(by_id) != total:
        raise RunsStop("mismatch")
    return count_windows(list(by_id.values()), now)


def _top_level_block(text: str, key: str) -> list[str] | None:
    """The indented lines under a top-level `key:` (comments and blanks dropped)."""
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        if re.match(rf"^[\"']?{key}[\"']?:", ln):
            out = []
            for nxt in lines[i + 1:]:
                if nxt.strip() == "" or nxt.lstrip().startswith("#"):
                    continue
                if not nxt[0].isspace():
                    break
                out.append(nxt)
            return out
    return None


def read_triggers(text: str | None) -> list[str] | None:
    """Declared triggers in file order, or None when they cannot be read.

    A line regex, not a YAML parse, for the reason `CRON_LINE` gives: the `commit`
    job has no PyYAML. `None` and `[]` are different statements, so an unreadable
    `on:` is never reported as "no triggers". tests/test_collect_agent_runs.py
    compares this with yaml.safe_load over every workflow in the tree.
    """
    if text is None:
        return None
    head = re.search(r"^[\"']?on[\"']?:[ \t]*([^#\n]*?)[ \t]*(?:#.*)?$", text, re.M)
    if head is None:
        return None
    inline = head.group(1)
    if inline:
        names = ([x.strip() for x in inline[1:-1].split(",")]
                 if inline.startswith("[") and inline.endswith("]") else [inline])
    else:
        block = _top_level_block(text, "on")
        if not block:
            return None
        base = len(block[0]) - len(block[0].lstrip())
        names = [m.group(1) for ln in block
                 if (m := re.match(rf"^ {{{base}}}([A-Za-z_]+):", ln))]
    return names if names and all(TRIGGER.fullmatch(n) for n in names) else None


def read_pausable(text: str | None) -> bool | None:
    """Does some job carry a job-level `if:` naming vars.LOOP_PAUSED? None: unreadable."""
    if text is None:
        return None
    block = _top_level_block(text, "jobs")
    if block is None:
        return None
    i = 0
    while i < len(block):
        m = re.match(r"^ {4}if:\s*(.*)$", block[i])
        i += 1
        if not m:
            continue
        body = m.group(1)
        if re.fullmatch(r"[>|][+-]?", body.strip()):    # a folded or literal block
            while i < len(block) and (len(block[i]) - len(block[i].lstrip())) > 4:
                body += "\n" + block[i]
                i += 1
        if "vars.LOOP_PAUSED" in body:
            return True
    return False


def read_loop_paused(environ, read_at: str) -> dict:
    """LOOP_PAUSED as the collector was handed it: true, false, or unknown (null).

    The job token cannot read repository variables (403), so the only no-secret
    path is the workflow passing `${{ vars.LOOP_PAUSED }}` in. Absent is NOT
    "not paused". An empty string is what an unset variable expands to. No
    trimming, matching dispatch_cycle.sh and the expressions (#1289).
    """
    if "LOOP_PAUSED" not in environ:
        return {"value": None, "read_at": read_at, "why": PAUSED_ABSENT}
    return {"value": environ["LOOP_PAUSED"].lower() == "true", "read_at": read_at, "why": None}


def _deploy_row(r) -> dict | None:
    """The cleaned row, or None. The validator re-uses this: well-formed means unchanged
    (so an extra key in a written row is a problem there, and dropped here)."""
    if not isinstance(r, dict):
        return None
    row = {k: r.get(k) for k in ("id", "head_sha", "event", "status", "conclusion",
                                 "created_at", "updated_at")}
    ok = (_run_id(row["id"])
          and isinstance(row["head_sha"], str) and SHA40.fullmatch(row["head_sha"])
          and row["event"] in DEPLOY_EVENTS
          and isinstance(row["status"], str) and WORD.fullmatch(row["status"])
          and (row["conclusion"] is None
               or (isinstance(row["conclusion"], str) and WORD.fullmatch(row["conclusion"])))
          and _ts(row["created_at"]) and _ts(row["updated_at"]))
    return row if ok else None


def read_deployments(crawl: Crawl) -> dict | None:
    """The latest verify-production runs on a push or a dispatch, newest first.

    None, never [], when the read fails: an empty list would say "nothing was
    deployed". A malformed row is dropped and counted, never repaired.
    """
    try:
        crawl.spend()
        rows = gh_json("api", f"repos/{crawl.repo}/actions/workflows/{DEPLOY_WORKFLOW}/runs"
                              f"?per_page=50", "--jq", DEPLOY_JQ)
    except (RunsStop, RuntimeError, ValueError, OSError):
        return None
    if not isinstance(rows, list):
        return None
    keep, dropped = [], 0
    for r in rows:
        if not isinstance(r, dict) or r.get("event") not in DEPLOY_EVENTS:
            continue
        row = _deploy_row(r)
        if row is None:
            dropped += 1
        else:
            keep.append(row)
    keep.sort(key=lambda x: x["created_at"], reverse=True)
    return {"workflow": DEPLOY_WORKFLOW, "runs": keep[:DEPLOY_ROWS], "dropped": dropped}


def _workflow_text(name: str) -> str | None:
    try:
        return (WORKFLOWS / name).read_text()
    except OSError:
        return None


def build_runs(repo: str, names: list[str], now: datetime, environ=None,
               clock=time.monotonic) -> dict:
    """The whole workflow-runs document. One `now`; every window ends at it."""
    environ = os.environ if environ is None else environ
    now = now.replace(microsecond=0)
    stamp = _fmt(now)
    crawl = Crawl(repo, clock)
    deployments = read_deployments(crawl)         # one request, first: the budget cannot starve it
    names = [n for n in dict.fromkeys(names) if WF_KEY.fullmatch(n)]
    workflows = {}
    for n in names:
        text = _workflow_text(n)
        workflows[n] = {"triggers": read_triggers(text), "pausable": read_pausable(text),
                        "counts": None, "why": None}

    # Pass 1: page 1 of the 30-day range for each, so pass 2 can go cheapest-first
    # and a budget cut drops the largest workflows rather than an arbitrary few.
    start, firsts = _fmt(now - timedelta(days=max(WINDOWS))), {}
    low = crawl.rate_low()
    for n in names:
        if low:
            workflows[n]["why"] = "rate"
            continue
        try:
            firsts[n] = crawl.page(n, start, stamp, 1)
        except RunsStop as stop:
            workflows[n]["why"] = stop.why
    # Pass 2.
    ordered = sorted(firsts, key=lambda n: (firsts[n][0], n))
    for i, n in enumerate(ordered):
        if crawl.rate_low():
            for rest in ordered[i:]:
                workflows[rest]["why"] = "rate"
            break
        try:
            workflows[n]["counts"] = workflow_counts(crawl, n, now, firsts[n])
        except RunsStop as stop:
            workflows[n]["why"] = stop.why

    why = next((w["why"] for w in workflows.values() if w["why"]), "api")
    read = any(w["counts"] is not None for w in workflows.values())
    return {
        "generated_at": stamp,
        "ok": read,
        "why": None if read else why,
        "windows": list(WINDOWS),
        "requests": crawl.requests,
        "workflows": workflows,
        "loop_paused": read_loop_paused(environ, stamp),
        "deployments": deployments,
    }


def failed_runs(stamp: str, why: str, requests: int = 0, environ=None) -> dict:
    """The document for a collection that produced nothing usable.

    Written instead of nothing: a silently missing file reads as "the collector
    never ran", which is a different fact from "it ran and could not read".
    """
    environ = os.environ if environ is None else environ
    return {"generated_at": stamp, "ok": False, "why": why, "windows": list(WINDOWS),
            "requests": requests, "workflows": {},
            "loop_paused": read_loop_paused(environ, stamp), "deployments": None}


def validate_runs(doc) -> list[str]:
    """Problems with a workflow-runs document; empty means well-formed."""
    if not isinstance(doc, dict):
        return ["document is not an object"]
    errs = []
    if _ts(doc.get("generated_at")) is None:
        errs.append("generated_at is not a timestamp")
    if doc.get("windows") != list(WINDOWS):
        errs.append("windows is not the collector's WINDOWS")
    if not _int(doc.get("requests")):
        errs.append("requests is not a non-negative int")
    if type(doc.get("ok")) is not bool:
        errs.append("ok is not a bool")
    elif doc["ok"] != (doc.get("why") is None):
        errs.append("ok and why disagree")
    if doc.get("why") is not None and doc.get("why") not in WHY:
        errs.append("why is outside the vocabulary")
    wfs = doc.get("workflows")
    if not isinstance(wfs, dict):
        errs.append("workflows is not an object")
        wfs = {}
    for name, w in wfs.items():
        where = f"workflows[{name!r}]"
        if not isinstance(name, str) or not WF_KEY.fullmatch(name):
            errs.append(f"{where} key is not a workflow file name")
        if not isinstance(w, dict):
            errs.append(f"{where} is not an object")
            continue
        t = w.get("triggers")
        if t is not None and (not isinstance(t, list)
                              or any(not isinstance(x, str) or not TRIGGER.fullmatch(x) for x in t)):
            errs.append(f"{where} triggers malformed")
        if w.get("pausable") is not None and type(w.get("pausable")) is not bool:
            errs.append(f"{where} pausable is not a bool or null")
        counts = w.get("counts")
        if counts is None:
            if w.get("why") not in WHY:
                errs.append(f"{where} has no counts and no why from the vocabulary")
            continue
        if w.get("why") is not None:
            errs.append(f"{where} has counts and a why")
        errs.extend(_count_errors(where, counts))
    lp = doc.get("loop_paused")
    if (not isinstance(lp, dict) or lp.get("value") not in (None, True, False)
            or (lp.get("value") is not None and type(lp.get("value")) is not bool)
            or _ts(lp.get("read_at")) is None
            or (lp.get("why") is None) != (lp.get("value") is not None)
            or lp.get("why") not in (None, PAUSED_ABSENT)):
        errs.append("loop_paused malformed")
    errs.extend(_deploy_errors(doc.get("deployments")))
    return errs


def _count_errors(where: str, counts) -> list[str]:
    if not isinstance(counts, dict) or list(counts) != [str(n) for n in WINDOWS]:
        return [f"{where} counts do not have exactly the WINDOWS keys"]
    errs, totals = [], []
    for n, c in counts.items():
        w = f"{where}.counts[{n}]"
        keys = ("total", *BUCKETS, "reran")
        if not isinstance(c, dict) or set(c) != set(keys) or not all(_int(c[k]) for k in keys):
            errs.append(f"{w} is not non-negative ints under {keys}")
            continue
        if sum(c[b] for b in BUCKETS) != c["total"]:
            errs.append(f"{w} buckets do not sum to total")
        if c["reran"] > c["total"]:
            errs.append(f"{w} reran exceeds total")
        totals.append(c["total"])
    if totals != sorted(totals):
        errs.append(f"{where} windows are not nested (totals must not fall as the window grows)")
    return errs


def _deploy_errors(dep) -> list[str]:
    if dep is None:
        return []
    if not isinstance(dep, dict) or dep.get("workflow") != DEPLOY_WORKFLOW:
        return ["deployments malformed"]
    rows = dep.get("runs")
    if not isinstance(rows, list) or len(rows) > DEPLOY_ROWS or not _int(dep.get("dropped")):
        return ["deployments.runs malformed or over DEPLOY_ROWS"]
    errs = [f"deployments.runs[{i}] malformed" for i, r in enumerate(rows) if _deploy_row(r) != r]
    stamps = [r.get("created_at") for r in rows if isinstance(r, dict)]
    if not errs and stamps != sorted(stamps, reverse=True):
        errs.append("deployments.runs is not newest first")
    return errs


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", default="mahAnuj/astro-ai")
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--out", default="measurements/agents.json")
    # The existing workflow step passes only --repo and --out, so the default is
    # what runs in production; no workflow edit is needed to collect this.
    ap.add_argument("--runs-out", default="measurements/workflow-runs.json")
    args = ap.parse_args(argv)

    now = datetime.now(timezone.utc)
    doc = {
        "generated_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "repo": args.repo,
        "window_days": args.days,
        "loops": liveness(args.repo, now, args.days),
        "delivery": yield_view(ROOT / "measurements" / "loop.json"),
        "agents": agents(args.repo, now, args.days),
    }
    doc["alerts"] = [r["workflow"] for r in doc["loops"]
                     if r["verdict"] in ("broken", "dormant", "missing-slots")]

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")
    v = Counter(r["verdict"] for r in doc["loops"])
    print(f"{out}: {len(doc['loops'])} loops {dict(v)}; "
          f"delivery {doc['delivery'].get('yield_pct')}% yield; "
          f"{doc['agents']['unmatched_count']} of "
          f"{doc['agents']['comments_by_agents']} agent comments unmatched")

    # AFTER agents.json, and walled off: nothing below can fail or delay it.
    try:
        runs = build_runs(args.repo, [r["workflow"] for r in doc["loops"]], now)
    except Exception as exc:  # noqa: BLE001 -- the one place a bad crawl must not escape
        print(f"::warning::workflow runs not collected: {type(exc).__name__}", file=sys.stderr)
        runs = failed_runs(doc["generated_at"], "api")
    problems = validate_runs(runs)
    if problems:
        for p in problems[:10]:
            print(f"::warning::workflow-runs invalid: {p}", file=sys.stderr)
        runs = failed_runs(doc["generated_at"], "invalid", runs.get("requests", 0))
    try:
        runs_out = Path(args.runs_out)
        runs_out.parent.mkdir(parents=True, exist_ok=True)
        runs_out.write_text(json.dumps(runs, indent=2, ensure_ascii=False) + "\n")
    except OSError as exc:
        print(f"::warning::workflow-runs not written: {type(exc).__name__}", file=sys.stderr)
        return 0
    wfs = runs["workflows"]
    nulls = Counter(w["why"] for w in wfs.values() if w["counts"] is None)
    print(f"{runs_out}: {runs['requests']} requests; "
          f"{sum(w['counts'] is not None for w in wfs.values())} of {len(wfs)} workflows read"
          f"{'; not read ' + str(dict(nulls)) if nulls else ''}; ok={runs['ok']}"
          f"{'' if runs['ok'] else ' why=' + str(runs['why'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
