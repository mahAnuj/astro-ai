#!/usr/bin/env python3
"""Findings from the committed ops measurements — the half a loop can act on.

WHY THIS EXISTS

Asked whether any workflow reads the ops dashboard and acts on what it finds —
"the error rate, agent health, low cache hit ratio, app health, increasing
backlog and not fixing high priority issues" — the answer measured 2026-11-01
was NO. `/admin/ops` and `ops_today` appear in `.github/workflows/` only inside
comments. `grep -rn "admin/ops\\|ops_today" .github/workflows/ scripts/ .claude/`
found no caller. Every number on that page is computed for a human who has to
open it.

This is the detector half of closing that: deterministic, no model, no
credentials, exit 1 when it finds something. A carrier workflow turns findings
into issues; the judgment lives here where a test can drive it.

WHAT IT DELIBERATELY CANNOT SEE, AND WHY THAT IS STATED RATHER THAN IMPLIED

`ops_data._alerts()` builds sixteen alert types, and the ones covering the
PRODUCT — error rate, provider exhaustion, 413s, fallback rate, the daily token
ceiling — are computed at render time from GCS event and usage data. A plain
checkout cannot read any of it, and a runner would need the service-account
credentials `agent-measure.yml` holds.

So this script reports its own blind spots in `--coverage` and never implies a
clean bill of health. That is `ops_data._alerts()`'s own first rule, carried
across rather than restated: "Silence means checked-and-clear, never
not-checked. A source that could not be read emits its own alert rather than
contributing nothing, so an empty strip can be trusted."

WHAT IS NOT WATCHED HERE, AND THE CORRECTION THAT PRODUCED THIS LIST

The first draft of this script carried two more findings, `triage-debt` and
`high-priority-stalled`, both derived from `issues.json`'s `by_priority`. The
owner asked whether `agent-prioritise` already writes those labels. Checking
properly showed the first draft's reasoning was wrong, so both are gone:

  * `/prioritise` dispatches `project-manager`, whose declared tools are
    `Read, Grep, Glob, Bash, WebFetch` -- no write path at all. It produces a
    RANKED REPORT at `measurements/prioritise/latest.md`, not labels, and that
    report IS consumed: `project-manager.md:26` reads it first on every later
    run, and `/agent-cycle` Step 2 re-dispatches that agent. RANKING HAPPENS.
    It just does not happen through a label.
  * `project-manager` reads every open issue and is told "do not rank from
    issue titles". It does not filter on `priority:` either. So the claim the
    first draft shipped -- 89 of 128 unlabelled means ranking sees only 39 --
    was false.
  * The ONLY consumer of a `priority:` label is
    `issue_backlog.derive_priority()`, which exists to produce the dashboard's
    `by_priority` counter. Nothing routes, ranks or gates on it.

So the label is vestigial: written by nobody, read by one counter. A weekly
finding about it would have been a false alarm every week -- the precise
failure this file's test module argues against, shipped inside the detector
itself. It is worth one issue, once, not a recurring alert, and it is filed
that way.

Watching "a high-priority issue is not getting fixed" needs a signal the loop
actually uses, which means the ranked queue rather than the label. That is not
machine-readable today -- `latest.md` is an agent's prose -- and inventing a
parser for it here would be guessing.

CACHE HIT RATIO AND THE DAILY TOKEN CEILING were gaps in `NOT_COVERED` until
2026-11-06: `ops_data` computed them and raised nothing. They are judged now from
measurements/llm-usage.json (`cache-low`, `token-ceiling`), which
scripts/collect_llm_usage.py writes from the GCS usage doc in agent-measure.

EXIT CODES
  0  nothing found
  1  at least one finding
  2  could not read a required measurement — NOT a pass

USAGE
  uv run python scripts/detect_ops_regressions.py [--json] [--coverage]
"""
from __future__ import annotations

import argparse
import json
import pathlib
import statistics
import subprocess
import sys
from datetime import datetime, timedelta, timezone

ROOT = pathlib.Path(__file__).resolve().parent.parent
MEASUREMENTS = ROOT / "measurements"

sys.path.insert(0, str(ROOT / "src"))

from astro_ai.ops_data import FIXES_NOT_CLOSING_MIN, _last_run_failed  # noqa: E402

#: A week. Both trend findings compare the newest committed snapshot against
#: the oldest one at least this old, so a single bad day cannot fire either.
TREND_DAYS = 7

#: Delivery yield below this is the loop running and shipping nothing.
#: Measured 2026-11-01: 51% over 96 cycles. A floor well under that, because a
#: floor set near the current value fires on noise and gets ignored.
YIELD_FLOOR_PCT = 35

#: The analyst leg of `agent-measure` runs daily on a `0 21 * * *` cron. GitHub
#: delivers a scheduled run LATE, always: measured over 30 `agent-work` fires
#: 2026-10-17..11-01, min +1h42m, median +3h19m, max +6h21m, and not one inside
#: 100 minutes. So "a day old" is not a usable threshold -- 24h would fire on a
#: normal late run.
#:
#: 32h, and the arithmetic matters because the first draft got it wrong: 30h
#: was written as "a missed day plus the worst observed skew", but 24 + 6h21m
#: is 30.35h, so a run delayed by the worst skew two days running would have
#: read as stale. `test_a_NORMALLY_LATE_scheduled_run_does_not_read_as_stale`
#: asserts the relationship rather than the number, which is what caught it.
STALE_HOURS = 32

#: Weekly Claude quota at or above this is a finding (2026-11-03). Every agent
#: shares ONE Claude Max subscription, and the seven-day window is the one that
#: binds (measured that day: 69%). Kept equal to ops_data.CLAUDE_QUOTA_ALERT so
#: the page and the loop alarm at the same number; a test pins it.
CLAUDE_QUOTA_ALERT = 0.85
#: The loop spending this share of its cycle time WITHOUT a result (a merged or
#: open PR, or a QA verdict) over loop.json's waste window is a finding. Measured
#: 2026-11-03 across 138 cycles: ~47% (1,303 + 440 of ~4,600 minutes).
WASTE_SHARE_ALERT = 0.40
#: ...and only once there are enough cycles for a share to mean anything.
WASTE_MIN_CYCLES = 5
#: The build lane idle this share of the window, with work open, is a finding.
IDLE_SHARE_ALERT = 0.75
#: Claude tokens per merged PR rising by more than this over the previous window
#: is a finding (2026-11-17, from loop.json `tokens`). Both windows need
#: TOKENS_MIN_PRS merged PRs and TOKENS_MIN_COVERAGE of their runs measured, or a
#: quiet week or a half-read one would fire on noise. Measured when it landed:
#: 9.6M tokens per merged PR (101 PRs) against 11.7M the week before (49 PRs).
TOKENS_RISE_ALERT = 0.50
TOKENS_MIN_PRS = 3
TOKENS_MIN_COVERAGE = 0.8
#: Of the last STARVED_WINDOW build cycles, how many ending "nothing" means the
#: lane is starved rather than unlucky. 2026-11-10 ran 01:53 pr open, 02:06
#: nothing, 04:30 pr open, 05:02 nothing: the empties ALTERNATED with the one
#: item every cycle circled, so a "two in a row" rule never fires on it.
STARVED_WINDOW = 4
STARVED_EMPTY = 2
#: The app's own Groq budget and cache (owner, 2026-11-06: "monitor the cache usage
#: and see if it can increase the caching to reduce the token usage"). From
#: measurements/llm-usage.json, written by scripts/collect_llm_usage.py in
#: agent-measure's analyst job, the only job with GCS credentials. Absent file =
#: not collected yet = no finding; these are judged only once a reading exists.
CACHE_HIT_ALERT_PCT = 50       # overall, over the file's window (7 days)
CACHE_MIN_CALLS = 200
ROUTE_HIT_ALERT_PCT = 30       # any one route
ROUTE_MIN_CALLS = 50
GROQ_TPD = 200_000             # CLAUDE.md, "Token budget": the daily rashifal path's ceiling
TOKEN_DAY_ALERT = 0.80
#: `main-red-suspected` (2026-11-09): one test failing on this many open PRs at
#: once. Two is enough -- two unrelated diffs failing the same test is the
#: defect living on `main`, which is what #797 left for seven PRs overnight.
SHARED_FAILURE_MIN_PRS = 2
#: `outbox-noise` (2026-11-17, #1188): the loop's comment volume, from
#: measurements/outbox.json (scripts/collect_outbox.py), against the window before.
#: Fires when the duplicate rate or comments per PR rise by more than this...
OUTBOX_RISE_ALERT = 0.50
#: ...and only on a sample that can carry a rate: both windows need this many loop
#: comments, and comments-per-PR needs this many PRs in each. A quiet week of 4
#: comments going to 7 is not noise.
OUTBOX_MIN_COMMENTS = 30
OUTBOX_MIN_PRS = 5
#: A duplicate rate rising from 0 has no ratio, so it fires only once it reaches this.
OUTBOX_DUP_FLOOR_PCT = 3.0

#: `traffic-drop` (2026-12-28): the day before yesterday against the middle one of the 14 days
#: before it, from measurements/ga4-provisional.json. Not yesterday: GA4 can take 48 hours to
#: finish a day. Sessions ran from 31 to 101 a day over the 28 settled days to 12-25, and on the
#: 14 of those with a full base the lowest was 0.75 of its usual, so half is unlike any of them.
DROP_DAYS_AGO = 2
DROP_BELOW = 0.5
DROP_BASE_DAYS = 14
DROP_MIN_USUAL = 20            # sessions; under this, half of usual is a handful of people

#: `figures-stale` (2027-01-02): a nightly GA4, Search Console or report file that was not saved
#: for STALE_HOURS, from measurements/figures.json (scripts/save_figures.py). Three nights were
#: lost before a person noticed, and `traffic-drop` cannot fire on old figures.

#: `growth-gap` (2026-12-29): a stage of the path from a search to a regular reader that no issue
#: and no date owns. The Monday discovery run must answer each one, so a week and a day means a run
#: came and went and the gap is still nobody's.
GAP_DAYS = 8

#: What this script cannot see, named so silence is never read as health. Each
#: entry is (concern, where it is computed, why a checkout cannot reach it).
NOT_COVERED = (
    ("LLM error rate", "ops_data._alerts", "GCS event log, read at render time"),
    ("provider exhaustion (the 'high demand' page)", "ops_data._alerts", "GCS event log"),
    ("RequestTooLarge / 413s", "ops_data._alerts", "GCS event log"),
    ("fallback rate", "ops_data._alerts", "GCS usage doc"),
    ("whether a high-priority issue is getting fixed",
     "NOTHING — and the `priority:` label cannot answer it",
     "the loop ranks from measurements/prioritise/latest.md, which is prose"),
)


def _read(name: str) -> dict:
    return json.loads((MEASUREMENTS / name).read_text(encoding="utf-8"))


def _git(*a: str) -> str:
    r = subprocess.run(("git", "-C", str(ROOT), *a),
                       capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(a)}: {r.stderr.strip()[:200]}")
    return r.stdout


def _instant(text: str) -> datetime | None:
    try:
        return datetime.fromisoformat((text or "").replace("Z", "+00:00"))
    except ValueError:
        return None


def issue_history(days: int, now: datetime | None = None) -> list[tuple[datetime, dict]]:
    """(commit date, parsed issues.json) for each revision, newest first.

    Read from git rather than from the dated `measurements/*.md` files because
    the counts this compares are in the JSON and nothing guarantees a `.md`
    exists for a given day -- 2026-10-15..20 and 10-26 have none.

    A revision that cannot be parsed is SKIPPED rather than fatal: the file is
    machine-written, but a history long enough to be useful will eventually
    contain a format older than the current reader.
    """
    out: list[tuple[datetime, dict]] = []
    try:
        log = _git("log", "--format=%H %cI", "--", "measurements/issues.json")
    except RuntimeError:
        return out
    # ONE clock per run: `find()` passes its `now` down. A second
    # `datetime.now()` here made the window drift away from the fixture's
    # clock and the test suite a time bomb (the agents.json leg went red
    # ~31h after #639 landed, on every PR at once).
    cut = (now or datetime.now(timezone.utc)) - timedelta(days=days * 3)
    for line in log.splitlines():
        sha, _, iso = line.partition(" ")
        when = _instant(iso)
        if when is None or when < cut:
            continue
        try:
            doc = json.loads(_git("show", f"{sha}:measurements/issues.json"))
        except (RuntimeError, json.JSONDecodeError):
            continue
        if isinstance(doc, dict) and isinstance(doc.get("open"), int):
            out.append((when, doc))
    return out


def find(now: datetime | None = None) -> tuple[list[dict], list[str]]:
    """(findings, unreadable sources). Both matter; see the module header."""
    now = now or datetime.now(timezone.utc)
    findings: list[dict] = []
    unreadable: list[str] = []

    def add(kind, level, title, detail, where=""):
        findings.append({"kind": kind, "level": level, "title": title,
                         "detail": detail, "where": where})

    # --- loop liveness, straight from the collector's own verdict ----------
    try:
        agents = _read("agents.json")
    except (OSError, json.JSONDecodeError) as exc:
        unreadable.append(f"agents.json ({exc.__class__.__name__})")
        agents = {}
    else:
        gen = _instant(agents.get("generated_at", ""))
        if gen is None:
            unreadable.append("agents.json (no readable generated_at)")
        elif (now - gen) > timedelta(hours=STALE_HOURS):
            hrs = (now - gen).total_seconds() / 3600
            add("measurement-stale", "red",
                f"agents.json is {hrs:.0f}h old",
                f"The analyst leg of `agent-measure` has not committed in over "
                f"{STALE_HOURS}h, so every loop finding below is about that "
                f"snapshot and not about now.", "/admin/ops")
        # The collector already decides this; re-deriving it here would be a
        # second opinion that can disagree, which is #628 all over again.
        for wf in agents.get("alerts") or []:
            verdict = next((r.get("verdict") for r in agents.get("loops") or []
                            if r.get("workflow") == wf), "?")
            add("loop-broken", "red", f"{wf} is {verdict}",
                "`collect_agent_performance.py` flagged this loop. A loop that "
                "does not run produces nothing, and nothing is indistinguishable "
                "from a quiet day on every other tile.", "/admin/ops")
        # #738 item 1. `alerts` grades the SCHEDULE, so a weekly loop whose
        # last run was red between slots (`not-due-yet` / `ok` + `last_run_health:
        # red`) is in no alert and this carrier filed nothing, while /admin/ops
        # showed it amber. The predicate is ops_data's own -- one fact, one
        # definition, so the page and the issue cannot disagree (#628).
        #
        # ONE finding naming every such loop: the carrier files one issue per
        # `kind` and drops repeats, so a finding per loop would announce only
        # the first and hide the rest.
        flagged = set(agents.get("alerts") or [])
        failed = sorted(r.get("workflow") or "?" for r in agents.get("loops") or []
                        if _last_run_failed(r) and r.get("workflow") not in flagged)
        if failed:
            add("loop-last-run-failed", "amber",
                f"{', '.join(failed)}: last run failed",
                "The schedule verdict is fine, so `agents.json` raised no alert, but the "
                "most recent run of each loop named here was red. A weekly loop is not "
                "re-run before its next slot, so nothing else will notice. Check whether "
                "a fix has landed since; if one has, dispatch the workflow.", "/admin/ops")
        d = agents.get("delivery") or {}
        y = d.get("yield_pct")
        if isinstance(y, (int, float)) and d.get("ok") and y < YIELD_FLOOR_PCT:
            add("delivery-yield", "amber", f"Delivery yield is {y}%",
                f"{d.get('cycles')} cycles, {(d.get('outcomes') or {}).get('shipped')} "
                f"shipped. Below {YIELD_FLOOR_PCT}% the loop is spending the "
                f"Claude cap without moving the backlog.", "/admin/ops")

    # --- the Claude subscription and the loop's time (2026-11-03) -----------
    # Owner: "the agent monitoring the ops dashboard should look at these data
    # to take action and finetune". Each finding names the lever, so the issue
    # the carrier files from it is workable rather than a status report.
    try:
        usage = _read("claude_usage.json")
    except (OSError, json.JSONDecodeError) as exc:
        unreadable.append(f"claude_usage.json ({exc.__class__.__name__})")
    else:
        latest = usage.get("latest") or {}
        seven = latest.get("seven_day")
        rejected = usage.get("rejected_runs") or []
        if isinstance(seven, (int, float)) and (seven >= CLAUDE_QUOTA_ALERT or rejected):
            add("claude-quota", "red" if rejected else "amber",
                f"Claude weekly quota {round(seven * 100)}% used",
                f"Every agent shares one Claude Max subscription. "
                f"{len(rejected)} run(s) in the sample hit a limit. Levers, cheapest "
                f"first: stop dispatching ranked (`/agent-cycle`) cycles that end in "
                f"nothing; space out the weekly agent loops; keep QA rounds to one "
                f"per head. Do not add a parallel build lane until it resets.", "/admin/ops")
    # --- the app's Groq budget and cache (2026-11-06) ------------------------
    try:
        llm = _read("llm-usage.json")
    except FileNotFoundError:
        llm = None                        # not collected yet: judge nothing
    except (OSError, json.JSONDecodeError) as exc:
        llm = None
        unreadable.append(f"llm-usage.json ({exc.__class__.__name__})")
    if llm:
        calls, rate = int(llm.get("total_calls") or 0), int(llm.get("hit_rate_pct") or 0)
        cold = [r for r in llm.get("by_route") or []
                if int(r.get("calls") or 0) >= ROUTE_MIN_CALLS
                and int(r.get("hit_rate_pct") or 0) < ROUTE_HIT_ALERT_PCT]
        if (calls >= CACHE_MIN_CALLS and rate < CACHE_HIT_ALERT_PCT) or cold:
            # #868: tokens are provider-measured per call, or UNKNOWN. A file
            # written before that carries tokens_per_miss, which was 0 for every route.
            def _tok(r: dict) -> str:
                t = r.get("tokens_per_call")
                return f"~{t} input tok/call" if isinstance(t, (int, float)) else "input tokens unknown"
            worst = ", ".join(f"{r['route']} {r['hit_rate_pct']}% of {r['calls']} calls "
                              f"({_tok(r)})" for r in cold[:4])
            add("cache-low", "amber",
                f"LLM cache hit rate {rate}% over {llm.get('days')}d"
                + (f"; cold routes: {len(cold)}" if cold else ""),
                f"{calls} calls, {llm.get('cache_misses')} misses. Every miss spends Groq "
                f"free-tier tokens. Cold routes: {worst or 'none below the route floor'}. "
                f"Levers, cheapest first: normalise the cache key (date, rashi, language) so "
                f"equivalent requests share an entry; lengthen the TTL where the output is "
                f"date-stable; precompute the shared part in a scheduled Claude Code job (the "
                f"#515 nightly-rashifal pattern) and serve it from cache; keep the shared "
                f"prompt prefix ahead of the per-request part. Measure tokens before and "
                f"after with scripts/verify_token_budget.py.", "/admin/ops")
        # #868: the measured peak (input + output as the provider reported them)
        # first. `peak_day_tokens` is the cache layer's, whose input side is 0 on
        # every day since #473 -- an output-only figure that cannot reach the ceiling.
        # #925: the limit is 200k PER MODEL, but the two figures above sum every
        # model and the paid openai route, so two models at 90k each read as 90%
        # of a budget neither is near. The per-model peak comes first; a file
        # written before it existed falls back, and SAYS the figure is combined.
        peak, peak_day = llm.get("peak_day_model_tokens"), llm.get("peak_day_model_date")
        if isinstance(peak, (int, float)):
            model = llm.get("peak_day_model")
            scope = (f"worst model {model}" if model else
                     "all models combined, per-model split not recorded")
        else:
            peak, peak_day = llm.get("peak_day_measured_tokens"), llm.get("peak_day_measured")
            scope = "all models combined (no per-model figure recorded)"
            if not isinstance(peak, (int, float)):
                peak, peak_day = llm.get("peak_day_tokens"), llm.get("peak_day")
                scope = "output tokens only, all models combined (legacy figure)"
        if isinstance(peak, (int, float)) and peak >= GROQ_TPD * TOKEN_DAY_ALERT:
            combined = llm.get("peak_day_measured_tokens")
            context = (f" For context, all models combined peaked at {int(combined)} tokens "
                       f"on {llm.get('peak_day_measured')}." if isinstance(combined, (int, float))
                       and not scope.startswith("all models combined") else "")
            add("token-ceiling", "red" if peak >= GROQ_TPD else "amber",
                f"Peak day used {round(peak / GROQ_TPD * 100)}% of one Groq model's daily budget",
                f"{int(peak)} tokens on {peak_day}, {scope}, against ~{GROQ_TPD} TPD per "
                f"model (CLAUDE.md, \"Token budget\").{context} Overshooting it is an outage, not "
                f"slowness. Raise the cache hit rate first (see cache-low); move bulk generation "
                f"to a scheduled Claude Code job; never widen a prompt to fill the gap. Adding "
                f"a model is the owner's decision.", "/admin/ops")
    try:
        loop = _read("loop.json")
    except (OSError, json.JSONDecodeError) as exc:
        unreadable.append(f"loop.json ({exc.__class__.__name__})")
        loop = {}
    w = loop.get("waste") or {}
    share = w.get("share_without_result")
    if isinstance(share, (int, float)) and (w.get("cycles") or 0) >= WASTE_MIN_CYCLES \
            and share >= WASTE_SHARE_ALERT:
        m = w.get("minutes_by_outcome") or {}
        add("cycle-waste", "amber",
            f"{round(share * 100)}% of cycle time produced no result in {w.get('days')}d",
            f"{round(w.get('minutes_without_result') or 0)} of {round(w.get('minutes_total') or 0)} "
            f"minutes: nothing {round(m.get('nothing') or 0)}, failed {round(m.get('failed') or 0)}, "
            f"unknown {round(m.get('unknown') or 0)}. Read the `nothing` rows in loop.json by "
            f"`kind` -- a ranked cycle that keeps standing down is a ranking problem, an issue "
            f"cycle that does is an issue that is not workable as written.", "/admin/ops")
    idle = w.get("build_idle_share")
    if isinstance(idle, (int, float)) and idle >= IDLE_SHARE_ALERT:
        add("loop-idle", "amber",
            f"Build lane idle {round(idle * 100)}% of the last {w.get('days')}d",
            f"{w.get('build_idle_hours')}h with no build cycle running. With a backlog open "
            f"that is unused capacity: the schedule, not the work, is the limit. Check the "
            f"Claude weekly quota first -- if it has headroom, more cron slots in "
            f"agent-work.yml are the lever; if not, idle is the right answer.", "/admin/ops")

    # --- what a shipped fix costs in Claude tokens (2026-11-17) ---------------
    tk = loop.get("tokens") or {}
    pv = tk.get("previous") or {}
    per, before = tk.get("per_merged_pr"), pv.get("per_merged_pr")

    def _covered(d: dict) -> bool:
        return (d.get("merged_prs") or 0) >= TOKENS_MIN_PRS and (d.get("runs") or 0) > 0 \
            and (d.get("measured") or 0) / d["runs"] >= TOKENS_MIN_COVERAGE

    if isinstance(per, (int, float)) and isinstance(before, (int, float)) and before > 0 \
            and _covered(tk) and _covered(pv) and per > before * (1 + TOKENS_RISE_ALERT):
        add("cycle-tokens", "amber",
            f"Claude tokens per merged PR rose {round((per / before - 1) * 100)}% in {tk.get('days')}d",
            f"{per:,} tokens per merged PR ({tk.get('merged_prs')} PRs) against {before:,} the "
            f"window before ({pv.get('merged_prs')} PRs). Every measured run counts, QA rounds and "
            f"empty cycles included, so a rise is either costlier cycles or more cycles per fix: "
            f"compare `median_cycle` and `median_qa_round` in loop.json `tokens`, then the rows' "
            f"`turns`. The weekly Claude quota is what this spends.", "/admin/ops")

    # --- the build lane is starved (2026-11-10) ------------------------------
    # Build cycles that build nothing are not idle capacity (that is loop-idle)
    # but an empty workable queue. Measured that day: 63 of 112
    # open issues failed the Evidence Block gate, so the ranker had nothing it
    # was allowed to hand over. chain_cycle.py dispatches the retrofit itself;
    # this makes the state visible on /admin/ops and in the ops issue.
    builds = sorted((r for r in loop.get("rows") or []
                     if r.get("kind") != "qa-round" and r.get("started")),
                    key=lambda r: r["started"])[-STARVED_WINDOW:]
    empty = [r for r in builds if r.get("outcome") == "nothing"]
    if len(builds) == STARVED_WINDOW and len(empty) >= STARVED_EMPTY:
        add("loop-starved", "amber",
            f"{len(empty)} of the last {STARVED_WINDOW} build cycles built nothing",
            f"Empty cycles started {', '.join(r['started'][:16] for r in empty)}. Usually the "
            f"ranker has only one or two items it may hand over because the rest fail "
            f"scripts/verify_issue_evidence.py, which the cycle may not fix for itself. Lever: "
            f"agent-prioritise.yml with mode=evidence (chain_cycle.py dispatches it once 3+ "
            f"open issues fail the gate, at most once per 6h); check its last run, then "
            f"scripts/evidence_backlog.py for what is left.", "/admin/ops")

    # --- one test red on several PRs = `main` is red (2026-11-09) -----------
    # `collect_gate_failures.py` tallies the pytest failures on every open PR's
    # gates. A test failing on two PRs with unrelated diffs is on `main`; each
    # PR alone reads it as its own defect, and a red PR gets no QA round. #797
    # left seven PRs red on one date-dependent test overnight while nothing
    # connected them -- this is the connection.
    try:
        gates = _read("gate_failures.json")
    except FileNotFoundError:
        gates = None                      # not collected yet: judge nothing
    except (OSError, json.JSONDecodeError) as exc:
        gates = None
        unreadable.append(f"gate_failures.json ({exc.__class__.__name__})")
    if gates:
        gen = _instant(gates.get("generated_at", ""))
        if gen is None or (now - gen) > timedelta(hours=STALE_HOURS):
            unreadable.append("gate_failures.json (stale or no generated_at)")
        else:
            if gates.get("fetch_failed") and not gates.get("logs_fetched"):
                unreadable.append(f"gate_failures.json (all {gates['fetch_failed']} "
                                  f"job-log fetches failed)")
            shared = [r for r in gates.get("by_test") or []
                      if len(r.get("prs") or []) >= SHARED_FAILURE_MIN_PRS]
            if shared:
                names = "; ".join(f"`{r['test']}` on " + ", ".join(f"#{n}" for n in r["prs"])
                                  for r in shared[:5])
                add("main-red-suspected", "red",
                    f"{len(shared)} test(s) fail on {SHARED_FAILURE_MIN_PRS}+ open PRs at once",
                    f"{names}. The same test failing on PRs with unrelated diffs is a defect "
                    f"on `main`, not in any of them -- do not fix it per PR. Reproduce on "
                    f"`origin/main` with `uv run pytest <test>`; if it passes, suspect the "
                    f"clock (a date or timezone the test and the code disagree on, as with "
                    f"#797's IST fixture against a UTC-keyed cache) and re-run it with the "
                    f"date skewed. Fix once, on one branch; the PRs go green on their next "
                    f"gates run.", "measurements/gate_failures.json")

    # --- figures nobody saved (2027-01-02) -----------------------------------
    try:
        saved = _read("figures.json").get("files") or {}
    except FileNotFoundError:
        saved = {}                        # not collected yet: judge nothing
    except (OSError, json.JSONDecodeError, AttributeError) as exc:
        saved = {}
        unreadable.append(f"figures.json ({exc.__class__.__name__})")
    at = {name: _instant(s) for name, s in saved.items()}
    late = sorted(n for n, t in at.items() if t is None or (now - t) > timedelta(hours=STALE_HOURS))
    if late:
        oldest = min((at[n] for n in late if at[n]), default=None)
        add("figures-stale", "red" if len(late) == len(at) else "amber",
            f"{len(late)} of {len(at)} nightly measurement files were not saved in over {STALE_HOURS}h",
            f"Oldest {f'{oldest:%Y-%m-%d %H:%M} UTC' if oldest else 'unknown'}: {', '.join(late)}. Open the last "
            f"scheduled `agent-measure` run that ran its `measure` job. Only latest.md late: the analyst wrote "
            f"no report (a Claude or turn limit). GA4 or Search Console files late: read \"Pull the numbers\", "
            f"then \"Save the figures\". Until it is fixed, score nothing and set no goal from a file "
            f"named here.", "measurements/figures.json")

    # --- a sudden drop in visits (2026-12-28) --------------------------------
    # verify-production sees the site go down. Nothing saw visits stop while it was up: a lost
    # analytics tag, or search sending nobody. ga4-daily.json is three days behind by design.
    try:
        pv = _read("ga4-provisional.json")
    except FileNotFoundError:
        pv = None                         # not collected yet: judge nothing
    except (OSError, json.JSONDecodeError) as exc:
        pv = None
        unreadable.append(f"ga4-provisional.json ({exc.__class__.__name__})")
    if pv:
        gen = _instant(pv.get("generated_at", ""))
        n = {r.get("days_ago"): r.get("sessions") for r in pv.get("rows") or []}
        base = [n.get(DROP_DAYS_AGO + k) for k in range(1, DROP_BASE_DAYS + 1)]
        day = next((r for r in pv.get("rows") or [] if r.get("days_ago") == DROP_DAYS_AGO), None)
        if gen is None or (now - gen) > timedelta(hours=STALE_HOURS):
            unreadable.append("ga4-provisional.json (stale or no generated_at)")
        elif day is None or not all(isinstance(x, int) for x in [*base, day["sessions"]]):
            unreadable.append("ga4-provisional.json (a day is missing)")
        else:
            usual = statistics.median(base)
            if usual >= DROP_MIN_USUAL and day["sessions"] < usual * DROP_BELOW:
                add("traffic-drop", "amber",
                    f"Visits on {day['date']} fell to {day['sessions']}, against a usual {usual:g}",
                    f"Provisional: GA4 may still add to that day, so read it again before acting. Check in this "
                    f"order: the site and its analytics tag (`/health`, and whether a page still loads "
                    f"static/analytics.js), what merged on {day['date']} or the day before, then gsc-daily.json "
                    f"for search. If all three are fine, say so on this issue; do not change a page for one low "
                    f"day, and never score a change from this file.", "measurements/ga4-provisional.json")

    # --- a growth gap nobody owns (2026-12-29) --------------------------------
    try:
        gr = _read("growth.json")
    except FileNotFoundError:
        gr = {}                           # not collected yet: judge nothing
    except (OSError, json.JSONDecodeError) as exc:
        gr = {}
        unreadable.append(f"growth.json ({exc.__class__.__name__})")
    old = [(r, s) for r in [*(gr.get("path") or []), *(gr.get("funnels") or [])]
           if (s := _instant(f"{r.get('unowned_since')}T00:00:00Z")) and now - s > timedelta(days=GAP_DAYS)]
    if old:
        names = ", ".join(f"`{r['stage']}` ({r['what']}: {r['value']})" for r, _ in old)
        add("growth-gap", "amber",
            f"{len(old)} part(s) of the path to a regular reader have had no owner for over {GAP_DAYS} days",
            f"{names}. The Monday discovery run must give each one an issue or a date "
            f"(`python3 scripts/growth_path.py ask --out /tmp/p.json` says what is wrong with the last answer). "
            f"Fix why it did not: a red agent-discover run, an answer in the wrong form, or an issue that was "
            f"parked or closed unbuilt.", "measurements/growth.json")

    # --- the loop's own noise (2026-11-17, #1188) ----------------------------
    # #311, #276 and #329 each collected 20+ near-identical comments and nothing
    # said so. The rates come from every loop comment, outbox or not, so a rise
    # here is real volume, not a migrated script's.
    try:
        ob = _read("outbox.json")
    except FileNotFoundError:
        ob = None                         # not collected yet: judge nothing
    except (OSError, json.JSONDecodeError) as exc:
        ob = None
        unreadable.append(f"outbox.json ({exc.__class__.__name__})")
    if ob:
        gen = _instant(ob.get("generated_at", ""))
        cur, prev = ob.get("current") or {}, ob.get("previous") or {}
        if gen is None or (now - gen) > timedelta(hours=STALE_HOURS):
            unreadable.append("outbox.json (stale or no generated_at)")
        elif ob.get("truncated"):
            # Read newest first, so a page cap shortens the PREVIOUS window and any
            # comparison against it would read as a rise.
            unreadable.append("outbox.json (a page cap truncated the previous window)")
        elif (cur.get("loop_comments") or 0) >= OUTBOX_MIN_COMMENTS \
                and (prev.get("loop_comments") or 0) >= OUTBOX_MIN_COMMENTS:
            rises = []
            d1, d0 = cur.get("duplicate_rate_pct"), prev.get("duplicate_rate_pct")
            if isinstance(d1, (int, float)) and isinstance(d0, (int, float)) and d1 >= OUTBOX_DUP_FLOOR_PCT \
                    and d1 > d0 * (1 + OUTBOX_RISE_ALERT):
                rises.append(f"duplicate rate {d0}% -> {d1}%")
            p1, p0 = cur.get("comments_per_pr"), prev.get("comments_per_pr")
            if isinstance(p1, (int, float)) and isinstance(p0, (int, float)) and p0 > 0 \
                    and (cur.get("prs") or 0) >= OUTBOX_MIN_PRS and (prev.get("prs") or 0) >= OUTBOX_MIN_PRS \
                    and p1 > p0 * (1 + OUTBOX_RISE_ALERT):
                rises.append(f"comments per PR {p0} -> {p1}")
            if rises:
                top = ", ".join(f"#{t['number']} ({t['comments']})" for t in (cur.get("top_threads") or [])[:3])
                add("outbox-noise", "amber",
                    f"Loop comment noise rose: {'; '.join(rises)}",
                    f"{cur.get('loop_comments')} loop comments in the last {ob.get('window_days')}d "
                    f"against {prev.get('loop_comments')} the window before; busiest threads {top or 'none'}. "
                    f"{cur.get('via_outbox', 0)} went through scripts/outbox.py. Read the busiest thread "
                    f"first: a repeat there is a poster with no change rule. Lever: route that poster "
                    f"through outbox.py (dedupe + daily cap), or lower its kind's cap in KINDS. Never "
                    f"raise a cap to quiet this finding.", "/admin/ops")

    # --- the backlog, and the triage debt under it ------------------------
    try:
        issues = _read("issues.json")
    except (OSError, json.JSONDecodeError) as exc:
        unreadable.append(f"issues.json ({exc.__class__.__name__})")
        return findings, unreadable

    # --- fixes shipped, issues not closing (2026-11-18) ----------------------
    # Owner: "Many prs have been merged but I don't see issue count reducing".
    # `trend.merged_open` (scripts/issue_flow.py) lists open issues a merged PR
    # claimed more than MERGED_OPEN_HOURS ago, so every one named has already
    # been shipped-but-open for over a day; the count needs no history of its own.
    # Before the backlog trend below, which returns early on a short history.
    mo = (issues.get("trend") or {}).get("merged_open") or []
    if len(mo) >= FIXES_NOT_CLOSING_MIN:
        named = ", ".join("#%s (PR #%s, %sh)" % (r.get("number"), r.get("pr"), r.get("hours"))
                          for r in mo[:10])
        add("fixes-not-closing", "amber",
            f"{len(mo)} issues still open after a merged PR claimed them",
            f"{named}{' and more' if len(mo) > 10 else ''}. Each PR merged more than "
            f"{(issues.get('trend') or {}).get('merged_open_hours', 24)}h ago and claims its issue, "
            f"so the fix shipped and nothing closed it. Levers: check close-on-evidence.yml's runs "
            f"for those merge commits (did it fire, and did it find the live commit?) and "
            f"verify-production.yml (a red or skipped run closes nothing). A PR that only "
            f"partly fixes its issue should say `Refs #N`, not `closes #N`.", "/admin/ops")

    # NO FINDING IS DERIVED FROM `by_priority`, deliberately, and the first
    # draft of this file got that wrong. See the module header: the label is
    # written by nobody and read by one dashboard counter, so a threshold on it
    # fires forever on a number the loop never consults. `project-manager`
    # ranks from `measurements/prioritise/latest.md` and the issues themselves,
    # and is told "do not rank from issue titles" -- it does not filter on a
    # label either.
    hist = issue_history(TREND_DAYS, now)
    if len(hist) < 2:
        unreadable.append(
            f"issues.json history (only {len(hist)} usable revision(s); a trend needs two)")
        return findings, unreadable

    newest_when, newest = hist[0]
    older = [(w, d) for w, d in hist if (newest_when - w) >= timedelta(days=TREND_DAYS)]
    if not older:
        span_h = (newest_when - hist[-1][0]).total_seconds() / 3600
        unreadable.append(
            f"issues.json history (spans {span_h:.0f}h, needs {TREND_DAYS * 24}h for a trend)")
        return findings, unreadable

    base_when, base = older[0]
    days = (newest_when - base_when).days or 1

    # A rising count is not automatically bad -- discovery filing real work
    # raises it too -- so this is amber and says both numbers rather than
    # asserting a cause.
    if isinstance(base.get("open"), int) and newest["open"] > base["open"]:
        add("backlog-growing", "amber",
            f"Backlog rose {base['open']} -> {newest['open']} in {days}d",
            "Filing faster than closing. This is not automatically wrong -- "
            "discovery finding real work looks the same -- but it is the number "
            "the objective is judged on.", "/admin/ops")

    return findings, unreadable


def main(argv: list[str], now: datetime | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--coverage", action="store_true",
                    help="also print what this script cannot see")
    args = ap.parse_args(argv[1:])

    try:
        findings, unreadable = find(now)
    except Exception as exc:  # noqa: BLE001 - an unreadable detector is not a pass
        print(f"COULD NOT RUN (exit 2) — {exc.__class__.__name__}: {exc}")
        return 2

    if args.json:
        print(json.dumps({"findings": findings, "unreadable": unreadable,
                          "not_covered": [list(n) for n in NOT_COVERED]}, indent=2))
    else:
        order = {"red": 0, "amber": 1}
        for f in sorted(findings, key=lambda f: order.get(f["level"], 9)):
            print(f"{f['level'].upper():5} [{f['kind']}] {f['title']}")
            print(f"      {f['detail']}")
        for u in unreadable:
            print(f"UNREAD      {u}")
        if args.coverage:
            print("\nNOT COVERED by this script — silence here is not health:")
            for concern, where, why in NOT_COVERED:
                print(f"  - {concern}: computed by {where} ({why})")
        if not findings and not unreadable:
            print("No findings, and every source was readable.")

    # Unreadable counts as a finding. A detector that exits 0 because it could
    # not look is the failure this repo keeps finding one layer up.
    return 1 if (findings or unreadable) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
