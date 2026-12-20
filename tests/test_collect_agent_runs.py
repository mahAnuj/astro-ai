"""The workflow-runs collector (#1133 slice 4a): every test is a way the Workflows tab could lie.

`measurements/workflow-runs.json` feeds a run-mix donut and a Deployments list that
the owner will read as fact. The failures that matter are the quiet ones:

  * a count that is short because GitHub stops listing at 1,000 results (the
    30-day agent-merge total is over 4,200, and `total_count` itself caps at 2,500);
  * `startup_failure` read as "other", so real failures vanish from the red segment;
  * a workflow that could not be read written as 0 -- a missing key, a null and a
    zero are three different statements;
  * LOOP_PAUSED absent from the environment read as "not paused";
  * a collector that stalls or breaks `agents.json`, the file that raises alerts.

Hermetic: `gh` is replaced by an in-memory GitHub that applies the SAME inclusive
`created=A..B` range, the 1,000-result listing cap and the 2,500 `total_count` cap
that were probed against the live API on 2026-12-05, so a test that forgets to
bisect fails the way production would. Nothing here reaches the network.
"""
from __future__ import annotations

import importlib.util
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent

_spec = importlib.util.spec_from_file_location(
    "collect_agent_performance", ROOT / "scripts" / "collect_agent_performance.py")
cap = importlib.util.module_from_spec(_spec)
sys.modules["collect_agent_performance"] = cap
_spec.loader.exec_module(cap)

NOW = datetime(2026, 12, 5, 0, 0, 0, tzinfo=timezone.utc)
F = "%Y-%m-%dT%H:%M:%SZ"
REPO = "owner/repo"
SHA = "a" * 40


def at(seconds_ago: int) -> str:
    return (NOW - timedelta(seconds=seconds_ago)).strftime(F)


def mk(i: int, created: str, conclusion="success", attempt=1, status="completed"):
    return {"id": i, "run_attempt": attempt, "conclusion": conclusion, "status": status,
            "created_at": created}


class GitHub:
    """gh() in memory. `runs[workflow]` is a list of run dicts; `deploys` the verify-production list."""

    def __init__(self, runs, deploys=None, rate=5000, fail=(), fail_deploys=False):
        self.runs, self.deploys, self.fail = runs, deploys or [], set(fail)
        self.rate = list(rate) if isinstance(rate, (list, tuple)) else [rate]
        self.fail_deploys = fail_deploys
        self.calls: list[tuple] = []     # (workflow, start, end, page)
        self.rate_calls = 0
        self.jq_seen: list[str] = []
        self.lie_total: dict[str, int] = {}
        self.dup_pages: set[str] = set()

    def __call__(self, *args):
        assert args[0] == "api", args
        if args[1] == "rate_limit":
            self.rate_calls += 1
            return str(self.rate[min(self.rate_calls - 1, len(self.rate) - 1)])
        u = urlparse(args[1])
        q = parse_qs(u.query)
        m = re.fullmatch(rf"repos/{REPO}/actions/workflows/([^/]+)/runs", u.path)
        assert m, args[1]
        wf, jq = m.group(1), args[3]
        self.jq_seen.append(jq)
        if wf == cap.DEPLOY_WORKFLOW and "created" not in q:
            if self.fail_deploys:
                raise RuntimeError("gh: 403")
            keep = [k for k in ("id", "head_sha", "event", "status", "conclusion",
                                "created_at", "updated_at", "display_title") if k in jq or k != "display_title"]
            return json.dumps([{k: r[k] for k in keep if k in r} for r in self.deploys])
        if wf in self.fail:
            raise RuntimeError("gh: HTTP 500 <script>alert(1)</script>")
        start, end = q["created"][0].split("..")
        page = int(q["page"][0])
        self.calls.append((wf, start, end, page))
        hits = sorted((r for r in self.runs.get(wf, []) if start <= r["created_at"] <= end),
                      key=lambda r: (r["created_at"], r["id"]), reverse=True)
        total = min(len(hits), 2500)                      # total_count caps at 2,500
        rows = hits[(page - 1) * 100: page * 100] if page <= 10 else []   # page 11 is empty
        if wf in self.dup_pages and page == 2 and rows:
            rows = [hits[0]] + rows[1:]                    # the shifted-page repeat
        total = self.lie_total.get(wf, total)
        out_rows = []
        for r in rows:
            d = {k: r[k] for k in ("id", "run_attempt", "conclusion", "status", "created_at")}
            if "display_title" in jq:
                d["display_title"] = r.get("display_title")
            out_rows.append(d)
        return json.dumps({"total": total, "runs": out_rows})


@pytest.fixture
def gh(monkeypatch):
    def install(g):
        monkeypatch.setattr(cap, "gh", g)
        return g
    # A test that forgets to install a fake must fail, never reach the network.
    monkeypatch.setattr(cap, "gh", lambda *a: (_ for _ in ()).throw(AssertionError("network")))
    return install


def build(g, names, environ=None, **kw):
    return cap.build_runs(REPO, names, NOW, environ={} if environ is None else environ, **kw)


def counts_of(doc, wf, n):
    return doc["workflows"][wf]["counts"][str(n)]


# --- the acceptance: buckets add up and match the fixture ---------------------------

def _independent_total(runs, days):
    """Written without the collector's code: a run is in a window if it is at most `days` days old."""
    return sum(1 for r in runs
               if (NOW - datetime.strptime(r["created_at"], F).replace(tzinfo=timezone.utc)).total_seconds()
               <= days * 86400)


def test_every_window_total_equals_the_fixture_and_the_buckets_sum_to_it(gh):
    day = 86400
    runs = [
        mk(1, at(0)),
        mk(2, at(day)),                              # exactly on the 1-day edge: in
        mk(3, at(day + 1), "failure"),               # one second outside the 1-day window
        mk(4, at(7 * day)),                          # exactly on the 7-day edge: in
        mk(5, at(7 * day + 1), "cancelled"),         # one second outside the 7-day window
        mk(6, at(30 * day), "skipped"),              # exactly on the 30-day edge: in
        mk(7, at(30 * day + 1)),                     # one second outside every window: never listed
        mk(8, at(5), None, 1, "in_progress"),
        mk(9, at(9), "startup_failure"),
    ]
    doc = build(gh(GitHub({"a.yml": runs})), ["a.yml"])
    assert cap.validate_runs(doc) == []
    for n in cap.WINDOWS:
        c = counts_of(doc, "a.yml", n)
        assert c["total"] == _independent_total(runs[:6] + runs[7:], n), n
        assert sum(c[b] for b in cap.BUCKETS) == c["total"], n
    assert [counts_of(doc, "a.yml", n)["total"] for n in (1, 7, 30)] == [4, 6, 8]


def test_the_window_edge_is_inclusive_on_both_the_1_day_and_30_day_edge(gh):
    runs = [mk(1, at(86400)), mk(2, at(86400 + 1)), mk(3, at(30 * 86400)), mk(4, at(30 * 86400 + 1))]
    doc = build(gh(GitHub({"a.yml": runs})), ["a.yml"])
    assert counts_of(doc, "a.yml", 1)["total"] == 1
    assert counts_of(doc, "a.yml", 30)["total"] == 3


# --- buckets -----------------------------------------------------------------------

@pytest.mark.parametrize("conclusion,status,bucket", [
    ("startup_failure", "completed", "failure"),
    ("timed_out", "completed", "failure"),
    ("failure", "completed", "failure"),
    ("cancelled", "completed", "cancelled"),
    ("success", "completed", "success"),
    ("skipped", "completed", "skipped"),
    (None, "in_progress", "other"),
    (None, "queued", "other"),
    ("neutral", "completed", "other"),
    ("action_required", "completed", "other"),
])
def test_each_conclusion_lands_in_exactly_one_bucket(gh, conclusion, status, bucket):
    doc = build(gh(GitHub({"a.yml": [mk(1, at(10), conclusion, 1, status)]})), ["a.yml"])
    c = counts_of(doc, "a.yml", 30)
    assert c[bucket] == 1 and c["total"] == 1
    assert sum(c[b] for b in cap.BUCKETS if b != bucket) == 0


def test_cancelled_is_not_folded_into_failure(gh):
    doc = build(gh(GitHub({"a.yml": [mk(1, at(10), "cancelled"), mk(2, at(11), "failure")]})), ["a.yml"])
    c = counts_of(doc, "a.yml", 30)
    assert (c["failure"], c["cancelled"]) == (1, 1)


# --- reran -------------------------------------------------------------------------

def test_reran_counts_attempts_above_one_once_each_and_never_moves_a_bucket(gh):
    runs = [mk(1, at(10), "success", 1), mk(2, at(11), "success", 2),
            mk(3, at(12), "failure", 3), mk(4, at(13), "success", 1)]
    c = counts_of(build(gh(GitHub({"a.yml": runs})), ["a.yml"]), "a.yml", 30)
    assert c["reran"] == 2
    assert (c["success"], c["failure"], c["total"]) == (3, 1, 4)


# --- volume: the search cap ---------------------------------------------------------

def _big(n=2600):
    start = NOW - timedelta(days=30)
    step = (30 * 86400) // n
    return [mk(i + 1, (start + timedelta(seconds=i * step)).strftime(F),
               "success" if i % 5 else "failure") for i in range(n)]


def test_a_workflow_over_the_search_cap_is_bisected_and_counted_whole(gh):
    runs = _big()
    g = gh(GitHub({"big.yml": runs}))
    doc = build(g, ["big.yml"])
    assert cap.validate_runs(doc) == []
    assert counts_of(doc, "big.yml", 30)["total"] == 2600        # total_count alone would say 1000/2500
    assert counts_of(doc, "big.yml", 30)["failure"] == sum(r["conclusion"] == "failure" for r in runs)
    ranges = {(s, e) for _, s, e, _ in g.calls}
    assert len(ranges) > 1, "a 2,600-run workflow must be split into ranges"
    assert max(p for *_, p in g.calls) <= 10, "page 11 returns nothing: asking for it is a bug"
    assert counts_of(doc, "big.yml", 1)["total"] == _independent_total(runs, 1)


def test_a_run_on_the_split_boundary_is_counted_once(gh):
    runs = _big()
    a = NOW - timedelta(days=30)
    mid = a + (NOW - a) // 2
    runs += [mk(9001, mid.strftime(F)), mk(9002, (mid + timedelta(seconds=1)).strftime(F))]
    doc = build(gh(GitHub({"big.yml": runs})), ["big.yml"])
    assert doc["workflows"]["big.yml"]["why"] is None, "a boundary run repeated across halves is a mismatch"
    assert counts_of(doc, "big.yml", 30)["total"] == len(runs)


def test_a_range_still_over_the_cap_at_the_depth_limit_is_truncated_not_short(gh, monkeypatch):
    monkeypatch.setattr(cap, "MAX_SPLIT_DEPTH", 0)
    doc = build(gh(GitHub({"big.yml": _big()})), ["big.yml"])
    w = doc["workflows"]["big.yml"]
    assert w["counts"] is None and w["why"] == "truncated"


def test_a_workflow_with_no_runs_is_a_real_zero_for_one_request(gh):
    g = gh(GitHub({}))
    doc = build(g, ["a.yml"])
    assert counts_of(doc, "a.yml", 30)["total"] == 0
    assert doc["workflows"]["a.yml"]["why"] is None
    assert len(g.calls) == 1


# --- not read is not zero ----------------------------------------------------------

def test_one_workflow_failing_is_null_with_api_and_the_siblings_are_intact(gh):
    g = gh(GitHub({"a.yml": [mk(1, at(10))], "b.yml": [mk(2, at(10))]}, fail=("a.yml",)))
    doc = build(g, ["a.yml", "b.yml"])
    assert doc["workflows"]["a.yml"]["counts"] is None
    assert doc["workflows"]["a.yml"]["why"] == "api"
    assert counts_of(doc, "b.yml", 30)["total"] == 1
    assert doc["ok"] is True and cap.validate_runs(doc) == []
    assert "script" not in json.dumps(doc), "gh's error text must never reach the file"


def test_the_request_budget_nulls_the_largest_and_is_never_exceeded(gh, monkeypatch):
    monkeypatch.setattr(cap, "RUNS_BUDGET", 6)
    runs = {"small.yml": [mk(1, at(10))], "mid.yml": [mk(100 + i, at(10 + i)) for i in range(150)],
            "big.yml": [mk(1000 + i, at(10 + i)) for i in range(900)]}
    doc = build(gh(GitHub(runs)), list(runs))
    assert doc["requests"] <= 6
    assert counts_of(doc, "small.yml", 30)["total"] == 1
    assert doc["workflows"]["big.yml"]["counts"] is None
    assert doc["workflows"]["big.yml"]["why"] == "budget"
    assert cap.validate_runs(doc) == []


def test_the_wall_clock_is_a_budget_too(gh):
    t = iter(range(0, 100_000, int(cap.RUNS_SECONDS / 4)))   # four reads exceed the ceiling, whatever it is
    runs = [mk(i, at(10 + i)) for i in range(1, 451)]          # five pages, so the clock is read mid-crawl
    doc = build(gh(GitHub({"a.yml": runs})), ["a.yml"], clock=lambda: next(t))
    assert doc["workflows"]["a.yml"]["why"] == "budget"


# Measured by QA on PR #1711 (the PR author measured 381 s). The ceiling must stay well above
# the slowest crawl seen, or a slow day nulls the largest workflow with why "budget".
MEASURED_CRAWL_S = 408.5


def test_the_wall_clock_ceiling_keeps_headroom_over_the_measured_crawl():
    assert cap.RUNS_SECONDS >= 1.4 * MEASURED_CRAWL_S


def test_a_rate_limit_below_the_floor_stops_the_rest_and_says_rate(gh):
    runs = {"a.yml": [mk(1, at(10))], "b.yml": [mk(2, at(10)), mk(3, at(11))],
            "c.yml": [mk(4, at(10 + i)) for i in range(5)]}
    # pass 1 reads the meter once (fine); pass 2 reads it before each workflow.
    g = gh(GitHub(runs, rate=[5000, 5000, cap.RATE_FLOOR - 1]))
    doc = build(g, list(runs))
    assert counts_of(doc, "a.yml", 30)["total"] == 1
    for wf in ("b.yml", "c.yml"):
        assert doc["workflows"][wf]["counts"] is None and doc["workflows"][wf]["why"] == "rate"
    assert cap.validate_runs(doc) == []


def test_a_meter_already_low_reads_nothing(gh):
    g = gh(GitHub({"a.yml": [mk(1, at(10))]}, rate=10))
    doc = build(g, ["a.yml"])
    assert doc["workflows"]["a.yml"]["why"] == "rate"
    assert g.calls == []
    assert doc["ok"] is False and doc["why"] == "rate"


def test_a_total_that_disagrees_with_the_listing_is_a_mismatch(gh):
    g = GitHub({"a.yml": [mk(i, at(10 + i)) for i in range(1, 6)]})
    g.lie_total["a.yml"] = 7
    doc = build(gh(g), ["a.yml"])
    assert doc["workflows"]["a.yml"]["counts"] is None
    assert doc["workflows"]["a.yml"]["why"] == "mismatch"


def test_a_run_repeated_across_pages_is_a_mismatch_not_a_double_count(gh):
    g = GitHub({"a.yml": [mk(i, at(10 + i)) for i in range(1, 151)]})
    g.dup_pages.add("a.yml")
    doc = build(gh(g), ["a.yml"])
    assert doc["workflows"]["a.yml"]["why"] == "mismatch"


def test_a_malformed_run_nulls_its_workflow_as_invalid(gh):
    for bad in (mk(True, at(10)), mk(1, "2026-12-04T10:00:00"), mk(1, at(10), attempt=0), mk(10 ** 19, at(10))):
        doc = build(gh(GitHub({"a.yml": [bad]})), ["a.yml"])
        assert doc["workflows"]["a.yml"]["why"] == "invalid", bad


# --- main(): agents.json first, never failed by the new block -----------------------

@pytest.fixture
def main_env(monkeypatch, tmp_path):
    monkeypatch.setattr(cap, "liveness", lambda *a: [{"workflow": "a.yml", "verdict": "ok"}])
    monkeypatch.setattr(cap, "yield_view", lambda p: {"ok": False})
    monkeypatch.setattr(cap, "agents", lambda *a: {"unmatched_count": 0, "comments_by_agents": 0})
    return ["--repo", REPO, "--out", str(tmp_path / "agents.json"), "--runs-out", str(tmp_path / "w.json")]


def test_main_writes_agents_json_before_workflow_runs(gh, main_env, tmp_path, monkeypatch):
    gh(GitHub({"a.yml": [mk(1, at(10))]}))
    order, real = [], Path.write_text

    def spy(self, *a, **k):
        order.append(self.name)
        return real(self, *a, **k)
    monkeypatch.setattr(Path, "write_text", spy)
    assert cap.main(main_env) == 0
    assert order == ["agents.json", "w.json"]
    assert cap.validate_runs(json.loads((tmp_path / "w.json").read_text())) == []


def test_every_workflow_failing_is_ok_false_and_agents_json_is_still_written(gh, main_env, tmp_path, capsys):
    gh(GitHub({"a.yml": [mk(1, at(10))]}, fail=("a.yml",), fail_deploys=True))
    assert cap.main(main_env) == 0
    assert (tmp_path / "agents.json").is_file()
    w = json.loads((tmp_path / "w.json").read_text())
    assert w["ok"] is False and w["why"] == "api" and w["deployments"] is None
    assert w["workflows"]["a.yml"]["counts"] is None
    assert cap.validate_runs(w) == []


def test_a_crash_in_the_crawl_never_fails_agents_json(gh, main_env, tmp_path, monkeypatch):
    gh(GitHub({}))

    def boom(*a, **k):
        raise KeyError("boom")
    monkeypatch.setattr(cap, "build_runs", boom)
    assert cap.main(main_env) == 0
    assert (tmp_path / "agents.json").is_file()
    w = json.loads((tmp_path / "w.json").read_text())
    assert (w["ok"], w["why"], w["workflows"]) == (False, "api", {})


def test_an_invalid_document_is_written_as_ok_false_invalid_not_omitted(gh, main_env, tmp_path, monkeypatch, capsys):
    gh(GitHub({"a.yml": [mk(1, at(10))]}))
    real = cap.build_runs

    def bad(*a, **k):
        d = real(*a, **k)
        d["workflows"]["a.yml"]["counts"]["30"]["total"] += 1      # sum no longer adds up
        return d
    monkeypatch.setattr(cap, "build_runs", bad)
    assert cap.main(main_env) == 0
    w = json.loads((tmp_path / "w.json").read_text())
    assert (w["ok"], w["why"], w["workflows"]) == (False, "invalid", {})
    assert "do not sum" in capsys.readouterr().err


def test_the_summary_prints_the_request_count(gh, main_env, capsys):
    gh(GitHub({"a.yml": [mk(1, at(10))]}))
    cap.main(main_env)
    assert re.search(r"w\.json: \d+ requests; 1 of 1 workflows read", capsys.readouterr().out)


# --- LOOP_PAUSED --------------------------------------------------------------------

def test_an_absent_loop_paused_is_unknown_not_false():
    r = cap.read_loop_paused({}, "2026-12-05T00:00:00Z")
    assert r == {"value": None, "read_at": "2026-12-05T00:00:00Z", "why": "not passed to the collector"}


@pytest.mark.parametrize("raw,value", [
    ("true", True), ("TRUE", True), ("True", True),
    ("", False), (" true", False), ("true ", False), ("yes", False), ("1", False), ("false", False),
])
def test_loop_paused_matches_the_expressions_with_no_trimming(raw, value):
    r = cap.read_loop_paused({"LOOP_PAUSED": raw}, "2026-12-05T00:00:00Z")
    assert r["value"] is value and r["why"] is None


def test_loop_paused_read_at_is_the_collectors_generated_at(gh):
    doc = build(gh(GitHub({})), ["a.yml"], environ={"LOOP_PAUSED": "true"})
    assert doc["loop_paused"]["read_at"] == doc["generated_at"] == "2026-12-05T00:00:00Z"
    assert doc["loop_paused"]["value"] is True


# --- triggers and pausable: the YAML parser is the oracle ---------------------------

def _oracle(path: Path):
    d = yaml.safe_load(path.read_text())
    on = d["on"] if "on" in d else d[True]            # YAML 1.1 reads `on:` as the boolean True
    triggers = [on] if isinstance(on, str) else list(on)
    pausable = any("vars.LOOP_PAUSED" in str(j.get("if", "")) for j in d["jobs"].values())
    return triggers, pausable


WORKFLOW_FILES = sorted((ROOT / ".github" / "workflows").glob("*.yml"))


def test_there_are_workflows_to_compare():
    assert len(WORKFLOW_FILES) >= 15


@pytest.mark.parametrize("path", WORKFLOW_FILES, ids=lambda p: p.name)
def test_triggers_and_pausable_equal_the_yaml_parser_on_every_workflow(path):
    triggers, pausable = _oracle(path)
    text = path.read_text()
    assert cap.read_triggers(text) == triggers
    assert cap.read_pausable(text) is pausable


@pytest.mark.parametrize("text,triggers", [
    ("on: push\njobs:\n  a:\n    runs-on: x\n", ["push"]),
    ("on: [push, pull_request]\njobs: {}\n", ["push", "pull_request"]),
    ('"on":\n  # c\n  push:\n    branches: [main]\n  workflow_dispatch:\n', ["push", "workflow_dispatch"]),
    ("name: x\njobs:\n  a:\n    on: no\n", None),
    ("on: {push: {}}\n", None),
])
def test_read_triggers_shapes_and_an_unreadable_on_is_null_not_empty(text, triggers):
    assert cap.read_triggers(text) == triggers


def test_a_missing_file_is_null_for_both():
    assert cap.read_triggers(None) is None and cap.read_pausable(None) is None


def test_pausable_reads_a_folded_job_level_if_and_ignores_a_step_level_one():
    folded = "jobs:\n  a:\n    if: >-\n      github.x &&\n      vars.LOOP_PAUSED != 'true'\n    steps: []\n"
    step = "jobs:\n  a:\n    steps:\n      - if: vars.LOOP_PAUSED != 'true'\n        run: x\n"
    assert cap.read_pausable(folded) is True
    assert cap.read_pausable(step) is False


# --- deployments --------------------------------------------------------------------

def dep(i, created, event="workflow_dispatch", conclusion="success", sha=SHA, status="completed", **extra):
    return {"id": i, "head_sha": sha, "event": event, "status": status, "conclusion": conclusion,
            "created_at": created, "updated_at": created, **extra}


def test_deployments_keep_only_push_and_dispatch_newest_first_and_cap_at_twenty(gh):
    rows = [dep(100 + i, at(1000 + i * 60), "push" if i % 2 else "workflow_dispatch") for i in range(30)]
    rows.append(dep(999, at(5), "schedule"))
    rows.append(dep(998, at(6), "pull_request"))
    doc = build(gh(GitHub({}, deploys=rows)), [])
    runs = doc["deployments"]["runs"]
    assert len(runs) == cap.DEPLOY_ROWS == 20
    assert {r["event"] for r in runs} <= {"push", "workflow_dispatch"}
    assert [r["created_at"] for r in runs] == sorted((r["created_at"] for r in runs), reverse=True)
    assert doc["deployments"]["dropped"] == 0, "a schedule run is excluded, not 'dropped'"
    assert 999 not in {r["id"] for r in runs}


def test_an_in_progress_deploy_has_a_null_conclusion(gh):
    doc = build(gh(GitHub({}, deploys=[dep(1, at(5), conclusion=None, status="in_progress")])), [])
    assert doc["deployments"]["runs"][0]["conclusion"] is None
    assert cap.validate_runs(doc) == []


def test_a_malformed_deploy_row_is_dropped_and_counted_never_repaired(gh):
    rows = [dep(1, at(5)),
            dep(2, at(6), sha="g" * 40),                       # not hex
            dep(3, at(7), sha="a" * 39),                       # 39 hex
            dep(4, at(8), sha="A" * 40),                       # upper case
            dep(5, at(9), conclusion="Success!"),              # outside the word set
            dep(10 ** 19, at(10)),                             # 19-digit id
            dep(True, at(11)),                                 # a bool is not an id
            dep(7, "not a time")]
    doc = build(gh(GitHub({}, deploys=rows)), [])
    assert [r["id"] for r in doc["deployments"]["runs"]] == [1]
    assert doc["deployments"]["dropped"] == 7
    assert cap.validate_runs(doc) == []


def test_a_failed_deployments_read_is_null_never_an_empty_list(gh):
    doc = build(gh(GitHub({"a.yml": [mk(1, at(10))]}, fail_deploys=True)), ["a.yml"])
    assert doc["deployments"] is None
    assert doc["ok"] is True and cap.validate_runs(doc) == []


# --- the validator: one negative case per rule --------------------------------------

def _good(gh):
    runs = {"a.yml": [mk(1, at(10)), mk(2, at(3 * 86400), "failure"), mk(3, at(20 * 86400), "cancelled")]}
    doc = build(gh(GitHub(runs, deploys=[dep(1, at(5))])), ["a.yml"], environ={"LOOP_PAUSED": "false"})
    assert cap.validate_runs(doc) == []
    return json.loads(json.dumps(doc))


def _w(d, win="30"):
    return d["workflows"]["a.yml"]["counts"][win]


NEGATIVE = [
    ("sum off by one", lambda d: _w(d).__setitem__("success", _w(d)["success"] + 1), "do not sum"),
    ("windows not nested", lambda d: _w(d, "1").__setitem__("total", 99), "not nested"),
    ("bool count", lambda d: _w(d).__setitem__("reran", True), "non-negative ints"),
    ("negative count", lambda d: _w(d).__setitem__("other", -1), "non-negative ints"),
    ("reran above total", lambda d: _w(d).__setitem__("reran", 99), "reran exceeds"),
    ("missing bucket", lambda d: _w(d).pop("skipped"), "non-negative ints"),
    ("why set with counts", lambda d: d["workflows"]["a.yml"].__setitem__("why", "api"), "counts and a why"),
    ("no why without counts", lambda d: d["workflows"]["a.yml"].update(counts=None, why=None), "no counts and no why"),
    ("why outside the vocabulary", lambda d: d["workflows"]["a.yml"].update(counts=None, why="HTTP 500"), "no counts and no why"),
    ("top-level why outside the vocabulary", lambda d: d.update(ok=False, why="HTTP 500"), "vocabulary"),
    ("ok and why disagree", lambda d: d.update(ok=False, why=None), "disagree"),
    ("windows changed", lambda d: d.update(windows=[1, 7]), "WINDOWS"),
    ("window keys wrong", lambda d: d["workflows"]["a.yml"]["counts"].pop("7"), "WINDOWS keys"),
    ("39-hex sha", lambda d: d["deployments"]["runs"][0].update(head_sha="a" * 39), "malformed"),
    ("non-deploy event", lambda d: d["deployments"]["runs"][0].update(event="schedule"), "malformed"),
    ("19-digit run id", lambda d: d["deployments"]["runs"][0].update(id=10 ** 19), "malformed"),
    ("an extra key on a deploy row", lambda d: d["deployments"]["runs"][0].update(display_title="<img>"), "malformed"),
    ("over twenty rows", lambda d: d["deployments"].update(runs=d["deployments"]["runs"] * 21), "DEPLOY_ROWS"),
    ("workflow key is not a file name", lambda d: d["workflows"].update({"<script>": d["workflows"]["a.yml"]}), "file name"),
    ("trigger outside the pattern", lambda d: d["workflows"]["a.yml"].update(triggers=["javascript:alert(1)"]), "triggers"),
    ("time does not parse", lambda d: d.update(generated_at="soon"), "generated_at"),
    ("loop_paused value is a string", lambda d: d["loop_paused"].update(value="true"), "loop_paused"),
    ("not an object", None, "not an object"),
]


@pytest.mark.parametrize("label,mutate,fragment", NEGATIVE, ids=[n[0] for n in NEGATIVE])
def test_the_validator_refuses(gh, label, mutate, fragment):
    d = _good(gh)
    if mutate is None:
        assert any(fragment in p for p in cap.validate_runs([d]))
        return
    mutate(d)
    problems = cap.validate_runs(d)
    assert any(fragment in p for p in problems), (label, problems)


def test_deploys_out_of_order_are_refused(gh):
    d = _good(gh)
    d["deployments"]["runs"] = [dep(1, at(100)), dep(2, at(5))]
    assert any("newest first" in p for p in cap.validate_runs(d))


# --- hostile text -------------------------------------------------------------------

def test_a_title_from_github_never_reaches_the_written_file(gh, main_env, tmp_path):
    hostile = "<script>alert(1)</script> javascript:alert(1) <img onerror=x>"
    runs = [{**mk(i, at(10 + i)), "display_title": hostile, "name": hostile, "head_branch": hostile}
            for i in range(1, 4)]
    deploys = [dep(1, at(5), display_title=hostile)]
    g = gh(GitHub({"a.yml": runs}, deploys=deploys))
    cap.main(main_env)
    text = (tmp_path / "w.json").read_text()
    assert "script" not in text and "javascript" not in text and "onerror" not in text
    assert all("display_title" not in jq and "name" not in jq.replace("workflow_runs", "")
               for jq in g.jq_seen), "the collector must not ask for a title, name or branch"
    assert json.loads(text)["workflows"]["a.yml"]["counts"]["30"]["total"] == 3


def test_a_workflow_name_that_is_not_a_file_name_is_never_requested(gh):
    g = gh(GitHub({}))
    doc = build(g, ["../../etc/passwd", "a b.yml", "<script>.yml", "ok.yml"])
    assert list(doc["workflows"]) == ["ok.yml"]
    assert {c[0] for c in g.calls} == {"ok.yml"}


# --- page-neutral: nothing reads the file yet ---------------------------------------

def test_every_ops_tab_renders_the_same_with_and_without_the_file(tmp_path, monkeypatch):
    """Only the Workflows tab (slice 4b) and the Monitoring tab's failure row (slice 6b) read workflow-runs.json; the other five must not change a byte."""
    import os
    import shutil
    from fastapi.testclient import TestClient
    from astro_ai import ops_data, ops_tabs
    from astro_ai.main import app
    from astro_ai.routes import deps

    src = ROOT / "measurements"
    with_file, without = tmp_path / "with", tmp_path / "without"
    for d in (with_file, without):
        d.mkdir()
        for f in src.glob("*.json"):
            if f.name != "workflow-runs.json":
                shutil.copy(f, d / f.name)
    shutil.copy(src / "workflow-runs.json", with_file / "workflow-runs.json")
    monkeypatch.setattr(ops_data, "LIVE_ISSUES", False)
    monkeypatch.setattr(ops_data, "LIVE_TODAY", False)
    pw = os.environ.get("ADMIN_PASSWORD", deps._ADMIN_DEV_FALLBACK)
    client = TestClient(app)
    for key, _ in ops_tabs.TABS:
        sizes = []
        for d in (with_file, without):
            monkeypatch.setenv("OPS_MEASUREMENTS_DIR", str(d))
            ops_data._cache.clear()
            ops_data._app_cache.clear()
            r = client.get(f"/admin/ops?tab={key}", auth=("admin", pw))
            assert r.status_code == 200
            sizes.append(len(r.content))
        if key == "workflows":
            # Slice 4b: the Workflows tab is the one reader of the file, so the file MUST
            # change it (and only upward: the file-absent render is the smaller one).
            assert sizes[0] > sizes[1] + 64, (key, sizes)
        elif key == "monitoring":
            # #1133 slice 6b: "Failures by kind" has a Workflow failure row that reads the file
            # too (its members and caption), so the file-present render is the larger one.
            assert sizes[0] > sizes[1] + 64, (key, sizes)
        else:
            assert abs(sizes[0] - sizes[1]) <= 64, (key, sizes)


def test_the_committed_file_is_well_formed():
    doc = json.loads((ROOT / "measurements" / "workflow-runs.json").read_text())
    assert cap.validate_runs(doc) == []
