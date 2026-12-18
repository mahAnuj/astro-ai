"""`scripts/detect_ops_regressions.py`: the ops page's numbers, read by something.

WHY THIS MATTERS MORE THAN A USUAL DETECTOR TEST. Asked whether any workflow
reads the ops dashboard and acts on it, the answer measured 2026-11-01 was NO:
`/admin/ops` and `ops_today` appear in `.github/workflows/` only inside
comments. Every number on that page was computed for a human who had to open
it. This script is the first reader, so a finding it gets wrong is a finding
nobody else is checking.

THE TWO FAILURE DIRECTIONS ARE NOT SYMMETRIC, and the cases below are weighted
accordingly:

  a MISSED finding   is the dashboard's existing failure mode, continued
  a FALSE finding    is worse here than there, because this detector FILES
                     ISSUES. A watcher that cries weekly gets muted, and then
                     the real one is muted too -- which is exactly why #628's
                     `loop-outcomes` miscount had to be fixed before anything
                     started reading these numbers.

So every threshold has a case on both sides of it, and every trend finding has
a case proving a one-day blip does NOT fire it.

UNREADABLE IS A FINDING, NOT A PASS. `test_an_unreadable_source_exits_1_and_says_which`
is the load-bearing case. `ops_data._alerts()` states the rule this carries
across: "Silence means checked-and-clear, never not-checked." A detector that
returns 0 because it could not look is the defect this repo keeps finding one
layer up, and it is invisible precisely when it matters.

THE HISTORY CASES USE A REAL TEMPORARY GIT REPOSITORY, because the trend is
read with `git log` and `git show` over `measurements/issues.json`. A fixture of
loose files would exercise only the "too few revisions" branch.

NOTHING HERE SKIPS. `scripts/verify_behaviour.py` fails the suite on any skip or
xfail, by design, so a case that cannot assert must not exist.
"""
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "detect_ops_regressions.py"

_spec = importlib.util.spec_from_file_location("detect_ops_regressions", SCRIPT)
det = importlib.util.module_from_spec(_spec)
sys.modules["detect_ops_regressions"] = det
_spec.loader.exec_module(det)

NOW = datetime(2026, 11, 1, 3, 0, tzinfo=timezone.utc)


def _agents(*, generated=None, alerts=(), loops=(), yield_pct=51, cycles=96,
            shipped=49, ok=True) -> dict:
    return {
        "generated_at": (generated or NOW).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "alerts": list(alerts),
        "loops": list(loops),
        "delivery": {"ok": ok, "cycles": cycles, "yield_pct": yield_pct,
                     "outcomes": {"shipped": shipped}},
    }


def _issues(*, open_=128, unset=40, high=18, stamp=None) -> dict:
    """A snapshot. `stamp` differs per revision ON PURPOSE.

    The real collector rewrites `generated_at` every run, so the file changes
    on every measurement even when no count moved. The first version of this
    fixture reused one timestamp, which made two same-count snapshots
    byte-identical -- and `git log -- <path>` SKIPS a commit that did not touch
    the path, so the history came back one revision long and every
    unchanged-counts case reported "a trend needs two" instead of asserting.
    """
    return {"generated_at": (stamp or NOW).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "open": open_,
            "by_priority": {"unset": unset, "high": high, "medium": 20, "low": 1}}


def _usage(seven=0.40, rejected=()):
    return {"generated_at": "2026-11-01T02:00:00Z",
            "latest": {"seven_day": seven, "five_hour": 0.02, "status": "allowed"},
            "rejected_runs": list(rejected)}


def _waste(share=0.20, idle=0.30, cycles=20):
    return {"days": 7, "cycles": cycles, "minutes_total": 600.0,
            "minutes_without_result": 600.0 * share, "share_without_result": share,
            "minutes_by_outcome": {"shipped": 400.0, "pr open": 0.0, "judged": 80.0,
                                   "nothing": 100.0, "failed": 20.0, "unknown": 0.0},
            "build_idle_hours": round(168 * idle, 1), "build_idle_share": idle}


def _repo(tmp_path: Path, agents: dict, snapshots: list[tuple[int, dict]]) -> Path:
    """A repo whose `measurements/issues.json` history is `snapshots`.

    `snapshots` is [(days_ago, doc), ...] applied oldest first, each committed
    with `--date` so `%cI` gives the age the trend logic reads. Identity is
    passed with `-c` so the fixture never depends on the machine's git config.
    """
    root = tmp_path / "repo"
    (root / "measurements").mkdir(parents=True)
    (root / "measurements" / "agents.json").write_text(json.dumps(agents))
    # 2026-11-03: the Claude quota and loop waste the detector now also reads.
    # Healthy by default; tests below override them.
    (root / "measurements" / "claude_usage.json").write_text(json.dumps(_usage()))
    (root / "measurements" / "loop.json").write_text(json.dumps({"rows": [], "waste": _waste()}))

    def run(*a, env_date=None):
        env = {"PATH": "/usr/bin:/bin", "HOME": str(tmp_path)}
        if env_date:
            env |= {"GIT_AUTHOR_DATE": env_date, "GIT_COMMITTER_DATE": env_date}
        subprocess.run(("git", "-C", str(root), "-c", "user.name=t",
                        "-c", "user.email=t@t", "-c", "commit.gpgsign=false", *a),
                       check=True, timeout=60, capture_output=True, env=env)

    subprocess.run(("git", "init", "-q", str(root)), check=True, timeout=60)
    for days_ago, doc in sorted(snapshots, key=lambda s: -s[0]):
        doc = {**doc,
               "generated_at": (NOW - timedelta(days=days_ago)).strftime("%Y-%m-%dT%H:%M:%SZ")}
        (root / "measurements" / "issues.json").write_text(json.dumps(doc))
        when = (NOW - timedelta(days=days_ago)).strftime("%Y-%m-%dT%H:%M:%S+0000")
        run("add", "-A")
        # `--allow-empty`, because two snapshots with identical counts is a
        # REAL state -- a quiet day commits the same numbers -- and the trend
        # logic has to handle it. Without this the fixture died on
        # "nothing to commit" and every unchanged-counts case errored instead
        # of asserting.
        run("commit", "-q", "--allow-empty", "-m", f"snapshot -{days_ago}d",
            env_date=when)
    return root


def _find(tmp_path, monkeypatch, agents: dict, snapshots: list[tuple[int, dict]]):
    root = _repo(tmp_path, agents, snapshots)
    monkeypatch.setattr(det, "ROOT", root)
    monkeypatch.setattr(det, "MEASUREMENTS", root / "measurements")
    return det.find(now=NOW)


def _kinds(findings) -> set[str]:
    return {f["kind"] for f in findings}


# ------------------------------------------------------- backlog trend

def test_a_rising_backlog_over_the_window_is_reported(tmp_path, monkeypatch):
    f, _ = _find(tmp_path, monkeypatch, _agents(),
                 [(8, _issues(open_=123)), (0, _issues(open_=128))])
    hit = next(x for x in f if x["kind"] == "backlog-growing")
    assert "123 -> 128" in hit["title"]
    # Amber, not red, and the detail says why: discovery filing real work looks
    # identical to the loop falling behind.
    assert hit["level"] == "amber"
    assert "not automatically wrong" in hit["detail"]


def test_a_FALLING_backlog_reports_nothing(tmp_path, monkeypatch):
    f, _ = _find(tmp_path, monkeypatch, _agents(),
                 [(8, _issues(open_=140)), (0, _issues(open_=128))])
    assert "backlog-growing" not in _kinds(f)


def test_a_ONE_DAY_rise_does_not_fire_the_trend(tmp_path, monkeypatch):
    """The comparison needs a revision at least TREND_DAYS old.

    Without that, a single measurement taken mid-triage -- issues filed in the
    morning, closed by evening -- files an issue every day, and the watcher is
    muted within a week.
    """
    f, u = _find(tmp_path, monkeypatch, _agents(),
                 [(1, _issues(open_=123)), (0, _issues(open_=128))])
    assert "backlog-growing" not in _kinds(f)
    assert any("needs" in x and "trend" in x for x in u), u


def test_a_history_with_one_revision_is_UNREADABLE_not_clean(tmp_path, monkeypatch):
    f, u = _find(tmp_path, monkeypatch, _agents(), [(0, _issues())])
    assert any("a trend needs two" in x for x in u), u


# ------------------------------------------------------- loop liveness

def test_a_flagged_loop_is_reported_with_the_COLLECTORS_verdict(tmp_path, monkeypatch):
    """The verdict is looked up, never re-derived.

    `collect_agent_performance.py` already decides `broken`/`dormant`/
    `missing-slots`. A second opinion computed here could disagree with the
    page, which is #628 exactly: one fact, two surfaces, two answers.
    """
    agents = _agents(alerts=["agent-research.yml"],
                     loops=[{"workflow": "agent-research.yml", "verdict": "broken"},
                            {"workflow": "agent-work.yml", "verdict": "green"}])
    f, _ = _find(tmp_path, monkeypatch, agents,
                 [(8, _issues()), (0, _issues())])
    hit = next(x for x in f if x["kind"] == "loop-broken")
    assert hit["title"] == "agent-research.yml is broken"
    assert hit["level"] == "red"


def test_no_flagged_loops_reports_no_loop_finding(tmp_path, monkeypatch):
    f, _ = _find(tmp_path, monkeypatch, _agents(alerts=[]),
                 [(8, _issues()), (0, _issues())])
    assert "loop-broken" not in _kinds(f)


def _wf(workflow, verdict="not-due-yet", health="red"):
    return {"workflow": workflow, "verdict": verdict, "last_run_health": health}


def test_a_red_last_run_under_a_quiet_verdict_is_a_finding(tmp_path, monkeypatch):
    """#738 item 1. `alerts` is empty because the verdict grades the schedule;
    the page shows the loop amber and this carrier used to file nothing."""
    agents = _agents(alerts=[], loops=[_wf("agent-research.yml"),
                                       _wf("agent-design.yml", verdict="ok")])
    f, _ = _find(tmp_path, monkeypatch, agents, [(8, _issues()), (0, _issues())])
    hit = [x for x in f if x["kind"] == "loop-last-run-failed"]
    assert len(hit) == 1, f
    assert hit[0]["level"] == "amber"
    # one finding names BOTH: the carrier files one issue per kind
    assert "agent-research.yml" in hit[0]["title"] and "agent-design.yml" in hit[0]["title"]


@pytest.mark.parametrize("verdict,health", [
    ("not-due-yet", "green"),
    ("not-due-yet", "amber"),     # a `reporting` loop that exits non-zero by contract
    ("not-due-yet", "unknown"),   # never ran
    ("on-demand", "red"),         # event-driven; "failed today" covers it
    ("broken", "red"),            # announced as loop-broken already
])
def test_every_other_state_files_no_last_run_finding(verdict, health, tmp_path, monkeypatch):
    agents = _agents(alerts=[], loops=[_wf("agent-research.yml", verdict, health)])
    f, _ = _find(tmp_path, monkeypatch, agents, [(8, _issues()), (0, _issues())])
    assert "loop-last-run-failed" not in _kinds(f), f


def test_a_loop_already_in_alerts_is_not_announced_twice(tmp_path, monkeypatch):
    agents = _agents(alerts=["agent-research.yml"],
                     loops=[_wf("agent-research.yml", verdict="ok")])
    f, _ = _find(tmp_path, monkeypatch, agents, [(8, _issues()), (0, _issues())])
    assert "loop-last-run-failed" not in _kinds(f), f


@pytest.mark.parametrize("pct,fires", [(51, False), (35, False), (34, True), (9, True)])
def test_delivery_yield_fires_only_BELOW_the_floor(pct, fires, tmp_path, monkeypatch):
    f, _ = _find(tmp_path, monkeypatch, _agents(yield_pct=pct),
                 [(8, _issues()), (0, _issues())])
    assert ("delivery-yield" in _kinds(f)) is fires, f


def test_yield_is_not_judged_when_the_collector_says_it_could_not_measure(
        tmp_path, monkeypatch):
    """`delivery.ok == False` means the number is absent, not zero.

    Reading it anyway would file a 0% yield alert every time `loop.json` was
    unreadable -- a false red on a missing input, which is the shape of defect
    this whole session has been cataloguing.
    """
    f, _ = _find(tmp_path, monkeypatch, _agents(yield_pct=0, ok=False),
                 [(8, _issues()), (0, _issues())])
    assert "delivery-yield" not in _kinds(f)


# ----------------------------------------------------------- staleness

def test_a_stale_snapshot_is_reported_before_anything_derived_from_it(tmp_path, monkeypatch):
    old = NOW - timedelta(hours=det.STALE_HOURS + 2)
    f, _ = _find(tmp_path, monkeypatch, _agents(generated=old),
                 [(8, _issues()), (0, _issues())])
    hit = next(x for x in f if x["kind"] == "measurement-stale")
    assert hit["level"] == "red"
    assert "not about now" in hit["detail"]


def test_a_NORMALLY_LATE_scheduled_run_does_not_read_as_stale(tmp_path, monkeypatch):
    """GitHub delivers a cron late, always. Measured over 30 `agent-work` fires
    2026-10-17..11-01: min +1h42m, median +3h19m, max +6h21m, and not one
    inside 100 minutes. A 24h threshold would fire on a normal day, and a
    watcher that is wrong daily is a watcher nobody reads.
    """
    # Asserted as a RELATIONSHIP, not a number: 24h for the missed day plus
    # the 6h21m worst skew is 30.35h, so a threshold of 30 was wrong and a
    # test pinned to `== 30` would have agreed with it.
    assert det.STALE_HOURS >= 24 + 7, (
        'a day plus the worst measured skew (6h21m) is 30.35h')
    f, _ = _find(tmp_path, monkeypatch, _agents(generated=NOW - timedelta(hours=29)),
                 [(8, _issues()), (0, _issues())])
    assert "measurement-stale" not in _kinds(f)


# -------------------------------------------- unreadable is not a pass

def test_an_unreadable_source_exits_1_and_says_which(tmp_path, monkeypatch, capsys):
    """THE LOAD-BEARING CASE. A detector that exits 0 because it could not look
    is invisible exactly when it matters."""
    root = _repo(tmp_path, _agents(), [(8, _issues()), (0, _issues())])
    (root / "measurements" / "agents.json").write_text("{ not json")
    monkeypatch.setattr(det, "ROOT", root)
    monkeypatch.setattr(det, "MEASUREMENTS", root / "measurements")
    monkeypatch.chdir(root)
    rc = det.main(["detect_ops_regressions.py"], now=NOW)
    out = capsys.readouterr().out
    assert rc == 1, out
    assert "UNREAD" in out and "agents.json" in out


def test_a_missing_issues_file_does_not_silently_drop_the_backlog_checks(
        tmp_path, monkeypatch):
    root = _repo(tmp_path, _agents(), [(0, _issues())])
    (root / "measurements" / "issues.json").unlink()
    monkeypatch.setattr(det, "ROOT", root)
    monkeypatch.setattr(det, "MEASUREMENTS", root / "measurements")
    f, u = det.find(now=NOW)
    assert any("issues.json" in x for x in u), u


def test_a_clean_state_exits_0_and_says_the_sources_were_READABLE(
        tmp_path, monkeypatch, capsys):
    """"No findings" has to be distinguishable from "did not look"."""
    root = _repo(tmp_path, _agents(),
                 [(8, _issues(open_=140, unset=10, high=22)),
                  (0, _issues(open_=128, unset=10, high=18))])
    monkeypatch.setattr(det, "ROOT", root)
    monkeypatch.setattr(det, "MEASUREMENTS", root / "measurements")
    monkeypatch.chdir(root)
    rc = det.main(["detect_ops_regressions.py"], now=NOW)
    out = capsys.readouterr().out
    assert rc == 0, out
    assert "every source was readable" in out


# ------------------------------------- the correction, guarded both ways

def test_NO_finding_is_derived_from_the_priority_LABEL(tmp_path, monkeypatch):
    """The first draft shipped two findings built on `by_priority`. Both were wrong.

    Asked whether `agent-prioritise` already writes those labels, the answer is
    that it ranks but does not label: `/prioritise` dispatches
    `project-manager`, whose tools are `Read, Grep, Glob, Bash, WebFetch`, and
    it writes `measurements/prioritise/latest.md` -- a ranked report, which
    `project-manager.md:26` then reads first on every later run. Ranking
    happens; it does not happen through a label.

    And `project-manager` reads every open issue without filtering on
    `priority:`, so "89 of 128 unlabelled means ranking sees 39" was false. The
    only consumer of the label is `issue_backlog.derive_priority()`, feeding one
    dashboard counter.

    A threshold on a number nothing writes and nothing reads fires forever.
    This asserts the removal rather than trusting it: a backlog that is 100%
    unlabelled with a steady high count must produce NO finding.
    """
    f, _ = _find(tmp_path, monkeypatch, _agents(),
                 [(8, _issues(open_=128, unset=128, high=40)),
                  (0, _issues(open_=128, unset=128, high=40))])
    assert f == [], f"a by_priority finding came back: {f}"


def test_the_label_being_unread_is_recorded_as_a_BLIND_SPOT_not_a_finding(tmp_path, monkeypatch):
    """It is worth one issue, once -- not an alert every run.

    Keeping it in `NOT_COVERED` is what stops the next reader rebuilding the
    finding this test exists to prevent.
    """
    concerns = {c for c, _, _ in det.NOT_COVERED}
    assert any("high-priority issue is getting fixed" in c for c in concerns)
    entry = next(e for e in det.NOT_COVERED if "high-priority" in e[0])
    assert "cannot answer it" in entry[1]
    assert "prioritise/latest.md" in entry[2], (
        "the blind spot does not name the signal that WOULD answer it")


# ------------------------------------------------- the declared blind spots

def test_coverage_names_the_product_checks_this_script_cannot_see():
    """Silence is not health, and the script has to say so itself.

    `ops_data._alerts()`'s own first rule: "Silence means checked-and-clear,
    never not-checked."
    """
    concerns = {c for c, _, _ in det.NOT_COVERED}
    assert "LLM error rate" in concerns


def test_the_cache_hit_ratio_and_token_ceiling_are_no_longer_declared_uncovered():
    """Replaced test_the_cache_hit_ratio_is_declared_as_alerted_on_by_NOTHING
    on 2026-11-06. That test asserted a GAP, and this PR closes the gap:
    `cache-low` and `token-ceiling` now judge measurements/llm-usage.json. So the
    entry leaves NOT_COVERED, and this asserts it stays out, so the header
    cannot claim a blind spot the detector no longer has. The findings
    themselves are tested at the end of this file.
    """
    concerns = " ".join(c for c, _, _ in det.NOT_COVERED)
    assert "cache hit ratio" not in concerns and "daily token ceiling" not in concerns


def test_coverage_is_printed_on_request_and_not_by_default(tmp_path, monkeypatch, capsys):
    """An issue filed by the carrier should carry the blind spots; a terminal
    run checking one thing should not reprint six lines of them."""
    root = _repo(tmp_path, _agents(), [(8, _issues()), (0, _issues())])
    monkeypatch.setattr(det, "ROOT", root)
    monkeypatch.setattr(det, "MEASUREMENTS", root / "measurements")
    monkeypatch.chdir(root)
    det.main(["detect_ops_regressions.py"], now=NOW)
    assert "NOT COVERED" not in capsys.readouterr().out
    det.main(["detect_ops_regressions.py", "--coverage"], now=NOW)
    assert "NOT COVERED" in capsys.readouterr().out


def test_json_output_carries_findings_unreadable_AND_the_blind_spots(
        tmp_path, monkeypatch, capsys):
    """The carrier reads this, so all three have to survive the serialisation.

    Dropping `not_covered` would make a filed issue imply the product checks
    were green.
    """
    root = _repo(tmp_path, _agents(),
                 [(8, _issues(open_=123)), (0, _issues(open_=128))])
    monkeypatch.setattr(det, "ROOT", root)
    monkeypatch.setattr(det, "MEASUREMENTS", root / "measurements")
    monkeypatch.chdir(root)
    det.main(["detect_ops_regressions.py", "--json"], now=NOW)
    doc = json.loads(capsys.readouterr().out)
    assert {"findings", "unreadable", "not_covered"} <= set(doc)
    assert "backlog-growing" in {f["kind"] for f in doc["findings"]}
    assert len(doc["not_covered"]) == len(det.NOT_COVERED)


# ------------------------------- the Claude quota and the loop's time (2026-11-03)

def _with(tmp_path, monkeypatch, usage=None, waste=None):
    root = _repo(tmp_path, _agents(), [(8, _issues()), (0, _issues())])
    if usage is not None:
        (root / "measurements" / "claude_usage.json").write_text(json.dumps(usage))
    if waste is not None:
        (root / "measurements" / "loop.json").write_text(json.dumps({"rows": [], "waste": waste}))
    monkeypatch.setattr(det, "ROOT", root)
    monkeypatch.setattr(det, "MEASUREMENTS", root / "measurements")
    return det.find(now=NOW)


def test_a_high_weekly_quota_is_a_finding_that_names_the_levers(tmp_path, monkeypatch):
    f, _ = _with(tmp_path, monkeypatch, usage=_usage(seven=0.90))
    hit = next(x for x in f if x["kind"] == "claude-quota")
    assert hit["level"] == "amber" and "90%" in hit["title"]
    assert "parallel build lane" in hit["detail"]


def test_a_run_that_HIT_the_limit_is_red_whatever_the_percentage(tmp_path, monkeypatch):
    f, _ = _with(tmp_path, monkeypatch, usage=_usage(seven=0.50, rejected=[123]))
    assert next(x for x in f if x["kind"] == "claude-quota")["level"] == "red"


def test_quota_below_the_threshold_is_no_finding(tmp_path, monkeypatch):
    f, _ = _with(tmp_path, monkeypatch, usage=_usage(seven=0.84))
    assert "claude-quota" not in _kinds(f)


def test_the_page_and_the_detector_alarm_at_the_same_quota():
    from astro_ai import ops_data
    assert det.CLAUDE_QUOTA_ALERT == ops_data.CLAUDE_QUOTA_ALERT


def test_an_unreadable_usage_file_is_UNREAD_not_healthy(tmp_path, monkeypatch):
    root = _repo(tmp_path, _agents(), [(8, _issues()), (0, _issues())])
    (root / "measurements" / "claude_usage.json").unlink()
    monkeypatch.setattr(det, "ROOT", root)
    monkeypatch.setattr(det, "MEASUREMENTS", root / "measurements")
    _, u = det.find(now=NOW)
    assert any("claude_usage.json" in x for x in u)


def test_cycle_time_without_a_result_is_a_finding_above_the_share(tmp_path, monkeypatch):
    f, _ = _with(tmp_path, monkeypatch, waste=_waste(share=0.47))
    hit = next(x for x in f if x["kind"] == "cycle-waste")
    assert "47%" in hit["title"] and "kind" in hit["detail"]


def test_too_few_cycles_is_no_waste_finding(tmp_path, monkeypatch):
    f, _ = _with(tmp_path, monkeypatch, waste=_waste(share=0.9, cycles=3))
    assert "cycle-waste" not in _kinds(f)


def test_an_idle_build_lane_is_a_finding_that_points_at_the_quota_first(tmp_path, monkeypatch):
    f, _ = _with(tmp_path, monkeypatch, waste=_waste(idle=0.80))
    hit = next(x for x in f if x["kind"] == "loop-idle")
    assert "Claude weekly quota first" in hit["detail"]



# ------------------------------------------- the app's Groq budget and cache

def _with_llm(tmp_path, monkeypatch, llm: dict | None):
    root = _repo(tmp_path, _agents(), [(8, _issues()), (0, _issues())])
    if llm is not None:
        (root / "measurements" / "llm-usage.json").write_text(json.dumps(llm))
    monkeypatch.setattr(det, "ROOT", root)
    monkeypatch.setattr(det, "MEASUREMENTS", root / "measurements")
    return det.find(now=NOW)


def _llm(rate=80, calls=1000, routes=(), peak=50_000):
    return {"days": 7, "total_calls": calls, "cache_misses": calls * (100 - rate) // 100,
            "hit_rate_pct": rate, "peak_day_tokens": peak, "peak_day": "2026-11-05",
            "by_route": list(routes)}


def test_a_low_overall_cache_hit_rate_is_a_finding_that_names_its_levers(tmp_path, monkeypatch):
    """Owner, 2026-11-06: watch the cache and raise it to cut tokens."""
    findings, _ = _with_llm(tmp_path, monkeypatch, _llm(rate=30))
    f = next(f for f in findings if f["kind"] == "cache-low")
    assert "Claude Code job" in f["detail"] and "cache key" in f["detail"]


def test_one_cold_route_is_named_even_when_the_overall_rate_is_fine(tmp_path, monkeypatch):
    cold = {"route": "ask", "calls": 120, "hit_rate_pct": 10, "tokens_per_miss": 1900}
    findings, _ = _with_llm(tmp_path, monkeypatch, _llm(rate=85, routes=[cold]))
    f = next(f for f in findings if f["kind"] == "cache-low")
    assert "ask 10% of 120 calls" in f["detail"]


def test_token_ceiling_reads_the_measured_peak_not_the_output_only_one(tmp_path, monkeypatch):
    """#868: `peak_day_tokens` has a 0 input side since #473 (14k here), so it can
    never reach 80% of 200k; the measured peak (input + output) can."""
    doc = _llm(peak=14_050)
    doc.update(peak_day_measured_tokens=170_000, peak_day_measured="2026-11-07")
    findings, _ = _with_llm(tmp_path, monkeypatch, doc)
    f = next(f for f in findings if f["kind"] == "token-ceiling")
    assert "170000 tokens on 2026-11-07" in f["detail"]


def _llm_models(all_models, per_model, model="openai/gpt-oss-120b"):
    doc = _llm(peak=14_050)
    doc.update(peak_day_measured_tokens=all_models, peak_day_measured="2026-11-07",
               peak_day_model_tokens=per_model, peak_day_model=model, peak_day_model_date="2026-11-07")
    return doc


def test_token_ceiling_stays_quiet_when_the_total_is_split_across_models(tmp_path, monkeypatch):
    """#925: 172k over two models (the larger at 90k) is 45% of one model's 200k, not 86%."""
    findings, _ = _with_llm(tmp_path, monkeypatch, _llm_models(172_000, 90_000))
    assert "token-ceiling" not in _kinds(findings)


def test_token_ceiling_names_the_model_when_one_model_carries_the_day(tmp_path, monkeypatch):
    findings, _ = _with_llm(tmp_path, monkeypatch, _llm_models(172_000, 172_000))
    f = next(f for f in findings if f["kind"] == "token-ceiling")
    assert f["level"] == "amber"
    assert f["title"] == "Peak day used 86% of one Groq model's daily budget"
    assert "worst model openai/gpt-oss-120b" in f["detail"] and "172000 tokens on 2026-11-07" in f["detail"]


def test_token_ceiling_gives_the_all_models_figure_as_context(tmp_path, monkeypatch):
    findings, _ = _with_llm(tmp_path, monkeypatch, _llm_models(250_000, 190_000))
    f = next(f for f in findings if f["kind"] == "token-ceiling")
    assert "all models combined peaked at 250000 tokens" in f["detail"]


def test_token_ceiling_says_so_when_the_peak_day_has_no_per_model_split(tmp_path, monkeypatch):
    findings, _ = _with_llm(tmp_path, monkeypatch, _llm_models(172_000, 172_000, model=None))
    f = next(f for f in findings if f["kind"] == "token-ceiling")
    assert "all models combined, per-model split not recorded" in f["detail"]


def test_token_ceiling_labels_the_fallback_as_all_models_combined(tmp_path, monkeypatch):
    """A file written before the per-model keys: the figure is still judged, and labelled."""
    doc = _llm(peak=14_050)
    doc.update(peak_day_measured_tokens=170_000, peak_day_measured="2026-11-07")
    findings, _ = _with_llm(tmp_path, monkeypatch, doc)
    f = next(f for f in findings if f["kind"] == "token-ceiling")
    assert "all models combined (no per-model figure recorded)" in f["detail"]


def test_token_ceiling_falls_back_to_the_old_peak_for_a_file_without_the_measured_one(tmp_path, monkeypatch):
    findings, _ = _with_llm(tmp_path, monkeypatch, _llm(peak=190_000))
    assert "token-ceiling" in _kinds(findings)


def test_a_cold_route_with_unmeasured_tokens_says_unknown_not_zero(tmp_path, monkeypatch):
    cold = {"route": "ask", "calls": 120, "hit_rate_pct": 10, "tokens_per_call": None}
    findings, _ = _with_llm(tmp_path, monkeypatch, _llm(rate=85, routes=[cold]))
    f = next(f for f in findings if f["kind"] == "cache-low")
    assert "input tokens unknown" in f["detail"] and "tok/miss" not in f["detail"]


def test_a_healthy_cache_and_a_quiet_route_raise_nothing(tmp_path, monkeypatch):
    quiet = {"route": "rare", "calls": 5, "hit_rate_pct": 0}
    findings, _ = _with_llm(tmp_path, monkeypatch, _llm(rate=85, routes=[quiet]))
    assert "cache-low" not in _kinds(findings) and "token-ceiling" not in _kinds(findings)


def test_the_daily_token_ceiling_goes_amber_at_80pc_and_red_at_100pc(tmp_path, monkeypatch):
    findings, _ = _with_llm(tmp_path, monkeypatch, _llm(peak=170_000))
    assert next(f for f in findings if f["kind"] == "token-ceiling")["level"] == "amber"
    findings, _ = _with_llm(tmp_path / "red", monkeypatch, _llm(peak=210_000))
    assert next(f for f in findings if f["kind"] == "token-ceiling")["level"] == "red"


def test_no_usage_file_yet_is_neither_a_finding_nor_unreadable(tmp_path, monkeypatch):
    """Judged only once a reading exists; an absent file is not zero."""
    findings, unreadable = _with_llm(tmp_path, monkeypatch, None)
    assert not ({"cache-low", "token-ceiling"} & _kinds(findings))
    assert not any("llm-usage" in u for u in unreadable)
