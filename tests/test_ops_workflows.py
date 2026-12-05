"""The Workflows tab's donut, table and Deployments (#1133 slice 4b, `ops_workflows.py`).

Pure unit tests. Fixture documents are built so they pass the collector's OWN validator
(`collect_agent_performance.validate_runs`), so a fixture cannot drift from the schema, and the
module's constants are tied to the collector's by test rather than by import (the Docker image
copies only `src/`). Every expected word and number is written out by hand. The real-file tests
read the committed `measurements/` and recompute their expectation from the file, never from
the module under test.
"""
from __future__ import annotations

import copy
import importlib.util
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

from astro_ai import ops_cycle, ops_data
from astro_ai import ops_workflows as W

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "collect_agent_performance", ROOT / "scripts" / "collect_agent_performance.py")
cap = importlib.util.module_from_spec(_spec)
sys.modules["collect_agent_performance"] = cap
_spec.loader.exec_module(cap)

NOW = datetime(2026, 12, 5, 14, 0, 0, tzinfo=timezone.utc)
GEN = "2026-12-05T12:53:37Z"
REPO = "https://github.com/mahAnuj/astro-ai"
SHA_A = "a" * 40
SHA_B = "b" * 40
SHA_C = "c" * 40
KEYS = {"state", "reason", "as_of", "as_of_iso", "stale", "window", "donut", "table", "deployments"}


def _c(total=0, **b):
    c = {"total": total, "success": 0, "failure": 0, "cancelled": 0, "skipped": 0, "other": 0, "reran": 0}
    c.update(b)
    c["total"] = sum(c[k] for k in W.BUCKETS)
    return c


def _wf(c1=None, c7=None, c30=None, *, pausable=True, triggers=("schedule",), why=None, counts=True):
    c7 = c7 or _c()
    c1 = c1 or _c()
    c30 = c30 or _c(**{k: max(c7[k], c1[k]) for k in W.BUCKETS})
    return {"triggers": list(triggers) if triggers is not None else None, "pausable": pausable,
            "counts": {"1": c1, "7": c7, "30": c30} if counts else None, "why": why}


def _dep(i, sha, created, event="push", status="completed", conclusion="success"):
    return {"id": i, "head_sha": sha, "event": event, "status": status, "conclusion": conclusion,
            "created_at": created, "updated_at": created}


def _doc(workflows=None, *, paused=None, deployments="default"):
    wfs = workflows if workflows is not None else {
        "agent-work.yml": _wf(c7=_c(success=10, failure=2, reran=1)),
        "pr-gates.yml": _wf(c7=_c(success=5, skipped=3, cancelled=1, other=1)),
        "loop-outcomes.yml": _wf(c7=_c(), pausable=False, triggers=("schedule", "workflow_dispatch")),
    }
    if deployments == "default":
        deployments = {"workflow": "verify-production.yml", "dropped": 0, "runs": [
            _dep(3003, SHA_A, "2026-12-05T10:00:00Z"),
            _dep(2002, SHA_B, "2026-12-05T09:00:00Z", event="workflow_dispatch", conclusion="failure"),
            _dep(1001, SHA_C, "2026-12-05T08:00:00Z", conclusion=None, status="in_progress")]}
    lp = {"value": None, "read_at": GEN, "why": "not passed to the collector"} if paused is None \
        else {"value": paused, "read_at": GEN, "why": None}
    return {"generated_at": GEN, "ok": True, "why": None, "windows": [1, 7, 30], "requests": 5,
            "workflows": wfs, "loop_paused": lp, "deployments": deployments}


def _agents(names):
    return {"ok": True, "loops": [
        {"workflow": n, "verdict": "ok", "last_run": "2026-12-05T10:00:00Z",
         "last_conclusion": "success", "last_run_health": "green", "cadence": []} for n in names]}


def _ops(names=("agent-work.yml", "pr-gates.yml", "loop-outcomes.yml"), *, days=7, day=""):
    return {"now_ist": NOW.astimezone(ops_data.IST), "app_days": days, "app": {"day": day},
            "agents": _agents(names)}


def _loop(*rows):
    return {"ok": True, "rows": list(rows)}


def _cycle(run, pr, sha, started="2026-12-05T08:00:00Z"):
    return {"run": run, "workflow": "agent-work", "started": started, "pr": pr, "issue": 1,
            "kind": "ranked", "merge_sha": sha, "outcome": "shipped", "conclusion": "success"}


def _build(doc=None, ops=None, loop=None, **kw):
    return W.build(ops or _ops(), doc if doc is not None else _doc(), loop, now=NOW, **kw)


def _hrefs(x):
    """Every string under an "href"/"url"/"sha_url" key anywhere in `x`."""
    if isinstance(x, dict):
        for k, v in x.items():
            if k in ("href", "url", "sha_url") and isinstance(v, str):
                yield v
            else:
                yield from _hrefs(v)
    elif isinstance(x, list):
        for v in x:
            yield from _hrefs(v)


def _real():
    return (json.loads((ROOT / "measurements" / "workflow-runs.json").read_text()),
            json.loads((ROOT / "measurements" / "loop.json").read_text()),
            json.loads((ROOT / "measurements" / "agents.json").read_text()))


def _real_ops(agents, days=7):
    loops = [r for r in agents["loops"] if not r["workflow"].startswith("zz-probe-")]
    return {"now_ist": NOW.astimezone(ops_data.IST), "app_days": days, "app": {"day": ""},
            "agents": {"ok": True, "loops": loops}}


# ---------------------------------------------------------------- constants

def test_constants_are_the_collectors():
    assert W.BUCKETS == cap.BUCKETS
    assert set(W.WHY_TEXT) == set(cap.WHY)
    assert W.HIDDEN_WORKFLOW_PREFIXES is ops_data.HIDDEN_WORKFLOW_PREFIXES


def test_fixtures_pass_the_collectors_validator():
    assert cap.validate_runs(_doc()) == []
    assert cap.validate_runs(_doc(paused=True)) == []
    assert cap.validate_runs(_doc(deployments=None)) == []
    assert cap.validate_runs(_doc({"x.yml": _wf(counts=False, why="budget")})) == []


def test_the_module_imports_no_llm_network_or_scripts_code():
    import ast
    tree = ast.parse((ROOT / "src" / "astro_ai" / "ops_workflows.py").read_text())
    mods = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            mods |= {a.name for a in n.names}
        elif isinstance(n, ast.ImportFrom):
            mods.add(n.module or "")
    assert mods, "no imports found"
    for m in mods:
        assert not re.search(r"llm|openai|groq|urllib\.request|subprocess|requests|scripts", m), m


# ------------------------------------------------------- the donut: the real files

@pytest.mark.parametrize("win", [1, 7, 30])
def test_real_files_segments_sum_to_total_and_table_sums_to_total(win):
    runs, loop, agents = _real()
    d = W.build(_real_ops(agents, win), runs, loop, now=NOW)
    seg = d["donut"]["segments"]
    expect = sum(w["counts"][str(win)]["total"] for n, w in runs["workflows"].items()
                 if not n.startswith("zz-probe-") and w["counts"] is not None)
    assert d["window"]["days"] == win
    assert sum(s["count"] for s in seg) == d["donut"]["total"] == expect
    assert d["donut"]["total"] == sum(r["runs"]["n"] for r in d["table"]["rows"]
                                      if r["runs"]["n"] is not None)


def test_real_files_have_19_rows_and_no_probe_workflow():
    runs, loop, agents = _real()
    d = W.build(_real_ops(agents), runs, loop, now=NOW)
    names = {r["workflow"] for r in d["table"]["rows"]}
    assert len(runs["workflows"]) == 27
    assert len(d["table"]["rows"]) == 19 == d["table"]["n_all"]
    assert not any(n.startswith("zz-probe-") for n in names)


def test_hidden_probes_are_dropped_from_the_runs_file_side_too():
    # the agents side is already screened by _agents_view; this is the other file alone
    doc = _doc({"zz-probe-1.yml": _wf(c7=_c(success=4)), "agent-work.yml": _wf(c7=_c(success=1))})
    d = _build(doc, _ops(names=()))
    assert [r["workflow"] for r in d["table"]["rows"]] == ["agent-work.yml"]
    assert d["donut"]["total"] == 1


# ------------------------------------------------------- the donut: fixtures

def test_segments_sum_to_total_with_a_null_workflow():
    wfs = {"a.yml": _wf(c7=_c(success=3, failure=1, other=2)),
           "b.yml": _wf(counts=False, why="budget")}
    d = _build(_doc(wfs), _ops(("a.yml", "b.yml")))
    seg = d["donut"]["segments"]
    assert [s["key"] for s in seg] == ["success", "failure", "cancelled", "skipped", "other"]
    assert [s["count"] for s in seg] == [3, 1, 0, 0, 2]
    assert sum(s["count"] for s in seg) == d["donut"]["total"] == 6


def test_a_null_count_is_not_zero_it_is_named_and_left_out():
    wfs = {"a.yml": _wf(c7=_c(success=3)), "b.yml": _wf(counts=False, why="budget")}
    d = _build(_doc(wfs), _ops(("a.yml", "b.yml")))
    assert d["donut"]["read"] == d["donut"]["of"] - 1 == 1
    assert d["donut"]["read_text"] == "1 of 2 workflows read"
    assert d["donut"]["not_read"] == [{"workflow": "b.yml", "name": "b",
                                       "why_text": "the collector ran out of time"}]
    row = next(r for r in d["table"]["rows"] if r["workflow"] == "b.yml")
    assert row["runs"]["n"] is None
    assert row["runs"]["text"] == "not read: the collector ran out of time"
    assert row["runs"]["text"] != "0" and row["runs"]["state"] == "not_read"


def test_a_real_zero_prints_zero():
    wfs = {"a.yml": _wf(c7=_c(success=2)), "b.yml": _wf(c1=_c(), c7=_c(), c30=_c(success=9))}
    d = _build(_doc(wfs), _ops(("a.yml", "b.yml")))
    row = next(r for r in d["table"]["rows"] if r["workflow"] == "b.yml")
    assert row["runs"]["n"] == 0 and row["runs"]["text"] == "0" and row["runs"]["state"] == "read"
    assert d["donut"]["not_read"] == []


def test_an_empty_ring_over_a_read_workflow_is_zero_not_a_division():
    d = _build(_doc({"a.yml": _wf()}), _ops(("a.yml",)))
    assert d["donut"]["state"] == "ok" and d["donut"]["total"] == 0
    assert d["donut"]["ring"]["empty"] is True
    assert all(s["count"] == 0 and s["arc"] is False and s["pct_text"] == "0%" for s in d["donut"]["segments"])


def test_no_workflow_read_means_no_ring():
    d = _build(_doc({"a.yml": _wf(counts=False, why="rate")}), _ops(("a.yml",)))
    assert d["donut"]["state"] == "unavailable" and d["donut"]["total"] is None
    assert d["donut"]["total_text"] == "unavailable"


def test_reran_is_not_a_segment_and_does_not_change_the_total():
    base = _doc({"a.yml": _wf(c7=_c(success=5, failure=1, reran=0))})
    reran = _doc({"a.yml": _wf(c7=_c(success=5, failure=1, reran=4))})
    a, b = _build(base, _ops(("a.yml",))), _build(reran, _ops(("a.yml",)))
    assert "reran" not in [s["key"] for s in b["donut"]["segments"]]
    assert a["donut"]["total"] == b["donut"]["total"] == 6
    assert b["donut"]["reran"] == 4
    assert b["donut"]["reran_text"].startswith("of which re-run 4")


def test_ring_geometry_adds_to_the_circumference():
    d = _build(_doc({"a.yml": _wf(c7=_c(success=3, failure=1))}), _ops(("a.yml",)))
    arcs = [s for s in d["donut"]["segments"] if s["arc"]]
    assert [s["key"] for s in arcs] == ["success", "failure"]
    # 75% and 25%, each trimmed by the 0.5 visual gap; the first starts at 12 o'clock (25)
    assert [s["dash"] for s in arcs] == ["74.50", "24.50"]
    assert [s["offset"] for s in arcs] == ["25.00", "-50.00"]
    assert d["donut"]["ring"]["r"] == 15.9155


def test_aria_names_window_unit_total_and_every_count():
    d = _build(_doc({"a.yml": _wf(c7=_c(success=3, failure=1, other=2))}), _ops(("a.yml",)))
    aria = d["donut"]["aria"]
    assert "last 7 days" in aria and "in runs" in aria and "total 6" in aria
    for frag in ("Success 3", "Failed 1", "Cancelled 0", "Skipped 0", "Other 2", "1 of 1 workflows"):
        assert frag in aria
    assert "2026-12-05 18:23 IST" in aria


def test_the_donut_and_table_text_never_says_cycle():
    d = _build()
    blob = json.dumps([d["donut"], d["table"]]).lower()
    assert "cycle" not in blob


def test_a_bucket_sum_that_does_not_add_up_is_invalid_not_repaired():
    bad = _wf(c7=_c(success=3))
    bad["counts"]["7"]["total"] = 99
    d = _build(_doc({"a.yml": bad, "b.yml": _wf(c7=_c(success=1))}), _ops(("a.yml", "b.yml")))
    assert d["donut"]["invalid"] == [{"workflow": "a.yml", "name": "a"}]
    assert d["donut"]["total"] == 1
    row = next(r for r in d["table"]["rows"] if r["workflow"] == "a.yml")
    assert row["runs"]["state"] == "invalid" and row["runs"]["n"] is None


@pytest.mark.parametrize("junk", [True, -1, 1.5, "3", None])
def test_a_non_int_in_a_bucket_is_invalid(junk):
    bad = _wf(c7=_c(success=3))
    bad["counts"]["7"]["failure"] = junk
    d = _build(_doc({"a.yml": bad}), _ops(("a.yml",)))
    assert [i["workflow"] for i in d["donut"]["invalid"]] == ["a.yml"]
    assert d["donut"]["state"] == "unavailable"


def test_reran_above_total_is_invalid():
    bad = _wf(c7=_c(success=2))
    bad["counts"]["7"]["reran"] = 3
    d = _build(_doc({"a.yml": bad}), _ops(("a.yml",)))
    assert [i["workflow"] for i in d["donut"]["invalid"]] == ["a.yml"]


def test_a_why_outside_the_vocabulary_is_unreadable_and_never_printed():
    d = _build(_doc({"a.yml": _wf(counts=False, why="<b>EVIL</b>")}), _ops(("a.yml",)))
    assert d["donut"]["not_read"][0]["why_text"] == "unreadable"
    assert "EVIL" not in json.dumps(d)


# --------------------------------------------------------------- the window

def test_a_picked_day_falls_back_to_seven_with_a_note():
    d = _build(ops=_ops(days=1, day="2026-12-01"))
    assert d["window"]["days"] == 7
    assert "picked day does not apply" in d["window"]["note"]


def test_no_picked_day_means_no_note_and_the_page_window_wins():
    d = _build(ops=_ops(days=30))
    assert d["window"]["days"] == 30 and d["window"]["note"] == ""
    assert [(w["days"], w["current"]) for w in d["window"]["links"]] == [(1, False), (7, False), (30, True)]
    assert [w["href"] for w in d["window"]["links"]] == [
        "?tab=workflows&window=1", "?tab=workflows&window=7", "?tab=workflows&window=30"]


def test_a_window_the_file_does_not_hold_is_seven():
    doc = _doc()
    doc["windows"] = [7, 30]
    assert _build(doc, _ops(days=1))["window"]["days"] == 7


# -------------------------------------------------------------- the table

def test_trigger_and_last_run_columns():
    d = _build()
    r = {x["workflow"]: x for x in d["table"]["rows"]}
    assert r["loop-outcomes.yml"]["triggers"] == "schedule, workflow dispatch"
    assert r["agent-work.yml"]["last"]["state"] == "ok"
    assert r["agent-work.yml"]["last"]["word"] == "success"
    assert r["agent-work.yml"]["name"] == "agent-work"
    assert r["agent-work.yml"]["url"] == f"{REPO}/actions/workflows/agent-work.yml"


def test_null_triggers_read_unavailable_never_none():
    d = _build(_doc({"a.yml": _wf(triggers=None)}), _ops(("a.yml",)))
    assert d["table"]["rows"][0]["triggers"] == "unavailable"


def test_a_hostile_trigger_is_dropped():
    d = _build(_doc({"a.yml": _wf(triggers=("schedule", "<img src=x>"))}), _ops(("a.yml",)))
    assert d["table"]["rows"][0]["triggers"] == "schedule"
    d = _build(_doc({"a.yml": _wf(triggers=("<img>",))}), _ops(("a.yml",)))
    assert d["table"]["rows"][0]["triggers"] == "unavailable"


def _status(d):
    return {r["workflow"]: r["status"]["key"] for r in d["table"]["rows"]}


def test_pause_value_null_is_unavailable_and_non_pausable_is_active():
    d = _build(_doc(paused=None))
    assert _status(d) == {"agent-work.yml": "unavailable", "pr-gates.yml": "unavailable",
                          "loop-outcomes.yml": "active"}
    pf = next(f for f in d["table"]["filters"] if f["key"] == "paused")
    assert "unavailable" in pf["label"] and pf["count"] is None
    assert d["table"]["paused"]["why_text"] == "not passed to the collector"
    assert d["table"]["paused"]["read_text"].startswith("read ")
    assert "read" in d["table"]["paused"]["note"]
    assert next(r for r in d["table"]["rows"] if r["workflow"] == "loop-outcomes.yml")["status"]["sub"] \
        == "ignores LOOP_PAUSED"


def test_pause_value_true_and_false():
    assert _status(_build(_doc(paused=True))) == {
        "agent-work.yml": "paused", "pr-gates.yml": "paused", "loop-outcomes.yml": "active"}
    assert _status(_build(_doc(paused=False))) == {
        "agent-work.yml": "active", "pr-gates.yml": "active", "loop-outcomes.yml": "active"}


@pytest.mark.parametrize("junk", ["false", "true", 1, 0, "", [], {}])
def test_a_non_bool_pause_value_is_unavailable_not_a_pause(junk):
    doc = _doc()
    doc["loop_paused"] = {"value": junk, "read_at": GEN, "why": None}
    st = _status(_build(doc))
    assert st["agent-work.yml"] == "unavailable" and st["pr-gates.yml"] == "unavailable"
    assert "paused" not in st.values()


def test_a_pausable_that_is_not_a_bool_is_unavailable():
    d = _build(_doc({"a.yml": _wf(pausable=None), "b.yml": _wf(pausable="yes")}, paused=True),
               _ops(("a.yml", "b.yml")))
    assert _status(d) == {"a.yml": "unavailable", "b.yml": "unavailable"}


def test_filter_chips_count_rows_and_one_is_current():
    d = _build(_doc(paused=True), flt="paused")
    f = {x["key"]: x for x in d["table"]["filters"]}
    assert (f["all"]["count"], f["active"]["count"], f["paused"]["count"]) == (3, 1, 2)
    assert [x["key"] for x in d["table"]["filters"] if x["current"]] == ["paused"]
    assert f["paused"]["href"] == "?tab=workflows&window=7&wf=paused"
    assert [r["workflow"] for r in d["table"]["rows"]] == ["agent-work.yml", "pr-gates.yml"]


def test_the_paused_filter_with_a_null_value_never_presents_none_paused():
    d = _build(_doc(paused=None), flt="paused")
    t = d["table"]
    assert t["rows"] == []
    assert t["hidden_note"] == "2 workflows' state is unavailable and are not listed."
    assert "unavailable" in t["empty_text"] and "no workflow" in t["empty_text"].lower()


def test_active_filter_says_how_many_are_not_listed():
    d = _build(_doc(paused=None), flt="active")
    assert [r["workflow"] for r in d["table"]["rows"]] == ["loop-outcomes.yml"]
    assert d["table"]["hidden_note"].startswith("2 workflows'")


def test_pick_filter_never_echoes_and_never_raises():
    assert W.pick_filter("paused") == "paused" and W.pick_filter(" ACTIVE ") == "active"
    for junk in ("zzz", "", None, "paused;x", "<b>", 5, ["paused"]):
        assert W.pick_filter(junk) == "all"


# ------------------------------------------------------------ deployments

def test_the_deployments_label_and_rows_never_say_deployed():
    d = _build(loop=_loop(_cycle(900, 11, SHA_A)))["deployments"]
    assert "verify-production" in d["label"] and "not a deploy record" in d["label"]
    assert "deployed" not in json.dumps(d).lower()
    assert [r["id"] for r in d["rows"]] == [3003, 2002, 1001]
    assert [r["event"] for r in d["rows"]] == ["push", "dispatch", "push"]
    assert [(r["conclusion"]["word"], r["conclusion"]["state"]) for r in d["rows"]] == [
        ("success", "ok"), ("failure", "bad"), ("in progress", "running")]
    assert d["rows"][0]["url"] == f"{REPO}/actions/runs/3003"
    assert d["rows"][0]["sha_url"] == f"{REPO}/commit/{SHA_A}" and d["rows"][0]["sha"] == "a" * 12


def test_a_deployment_links_its_cycle_only_when_one_pr_and_a_real_cycle():
    loop = _loop(_cycle(900, 11, SHA_A),
                 _cycle(901, 12, SHA_B))          # SHA_C has no row: no matching cycle
    rows = {r["id"]: r["cycle"] for r in _build(loop=loop)["deployments"]["rows"]}
    assert rows[3003] == {"state": "linked", "text": "PR #11 · cycle 900", "href": "/admin/ops/cycle/900"}
    assert rows[2002]["href"] == "/admin/ops/cycle/901"
    assert rows[1001] == {"state": "none", "text": "no matching cycle", "href": ""}


def test_a_sha_that_maps_to_two_prs_gets_no_link():
    loop = _loop(_cycle(900, 11, SHA_A), _cycle(901, 12, SHA_A))
    cell = {r["id"]: r["cycle"] for r in _build(loop=loop)["deployments"]["rows"]}[3003]
    assert cell["state"] == "none" and cell["href"] == ""


def test_the_same_pr_in_two_rows_is_one_pr_and_the_earliest_cycle():
    loop = _loop(_cycle(901, 11, SHA_A, started="2026-12-05T09:00:00Z"),
                 _cycle(900, 11, SHA_A, started="2026-12-05T08:00:00Z"))
    cell = {r["id"]: r["cycle"] for r in _build(loop=loop)["deployments"]["rows"]}[3003]
    assert cell["href"] == "/admin/ops/cycle/900"


def test_a_merge_sha_of_a_non_cycle_row_gets_no_link():
    loop = _loop({"run": 5, "workflow": "agent-measure", "started": "2026-12-05T08:00:00Z", "pr": 11,
                  "merge_sha": SHA_A})
    assert {r["id"]: r["cycle"] for r in _build(loop=loop)["deployments"]["rows"]}[3003]["state"] == "none"


def test_loop_json_unreadable_keeps_the_rows_and_drops_every_link():
    for lp in (None, {}, {"rows": "x"}):
        d = _build(loop=lp)["deployments"]
        assert len(d["rows"]) == 3
        assert {r["cycle"]["state"] for r in d["rows"]} == {"unavailable"}
        assert any("cycle links unavailable" in n for n in d["notes"])
        assert not any("/admin/ops/cycle/" in h for h in _hrefs(d))


def test_deployments_null_is_not_collected_and_other_panels_are_unaffected():
    d = _build(_doc(deployments=None))
    assert d["deployments"]["state"] == "not_collected" and d["deployments"]["rows"] == []
    assert "not collected" in d["deployments"]["reason"]
    assert d["donut"]["total"] == 22 and d["table"]["n_all"] == 3


def test_unreadable_deployment_rows_are_counted_and_not_shown():
    dep = {"workflow": "verify-production.yml", "dropped": 2, "runs": [
        _dep(3003, SHA_A, "2026-12-05T10:00:00Z"), "junk", None, {"id": 5}]}
    d = _build(_doc(deployments=dep))["deployments"]
    assert [r["id"] for r in d["rows"]] == [3003]
    assert "5 rows unreadable, not shown." in d["notes"]


def test_hostile_deployment_values_never_reach_a_row_or_an_href():
    runs = [_dep(-1, SHA_A, "2026-12-05T10:00:00Z"),
            _dep(True, SHA_A, "2026-12-05T10:00:00Z"),
            _dep(10 ** 19, SHA_A, "2026-12-05T10:00:00Z"),
            _dep(7, "zz", "2026-12-05T10:00:00Z"),
            _dep(8, "A" * 40, "2026-12-05T10:00:00Z"),
            _dep(9, SHA_A, "not a time"),
            _dep(10, SHA_A, "2026-12-05T10:00:00Z", event="<b>", conclusion="<i>x</i>")]
    d = _build(_doc(deployments={"workflow": "verify-production.yml", "dropped": 0, "runs": runs}))
    rows = d["deployments"]["rows"]
    assert [r["id"] for r in rows] == [10]
    assert rows[0]["event"] == "unavailable" and rows[0]["conclusion"]["word"] == "unknown"
    blob = json.dumps(d)
    for bad in ("zz", "<b>", "<i>", "10000000000000000000", "not a time"):
        assert bad not in blob, bad


def test_every_href_is_github_a_cycle_page_or_a_workflows_tab_link():
    runs, loop, agents = _real()
    d = W.build(_real_ops(agents), runs, loop, now=NOW)
    ok = re.compile(rf"(https://github\.com/mahAnuj/astro-ai/.+|/admin/ops/cycle/[1-9]\d{{0,17}}|\?tab=workflows&.+)")
    hrefs = [h for h in _hrefs(d) if h]      # "" is "no link", which the template must not render
    assert hrefs and all(ok.fullmatch(h) for h in hrefs), [h for h in hrefs if not ok.fullmatch(h)]


def test_hostile_workflow_names_never_become_rows_or_links():
    wfs = {"../x.yml": _wf(c7=_c(success=1)), "a b.yml": _wf(c7=_c(success=1)),
           "ok.yml": _wf(c7=_c(success=2))}
    d = _build(_doc(wfs), _ops(names=("../evil.yml", "ok.yml")))
    assert [r["workflow"] for r in d["table"]["rows"]] == ["ok.yml"]
    assert d["donut"]["total"] == 2
    assert not any(".." in h or " " in h for h in _hrefs(d))


# --------------------------------------------------- real deployments join

def test_real_deployment_links_equal_a_recomputation_and_each_is_a_real_cycle_page():
    runs, loop, agents = _real()
    d = W.build(_real_ops(agents), runs, loop, now=NOW)
    sha_prs: dict[str, set] = {}
    for r in loop["rows"]:
        s, pr = r.get("merge_sha"), r.get("pr")
        if isinstance(s, str) and len(s) == 40 and isinstance(pr, int) and pr > 0:
            sha_prs.setdefault(s, set()).add(pr)
    by_pr = ops_cycle.cycle_for_pr(loop["rows"])
    want = sum(1 for r in runs["deployments"]["runs"]
               if len(sha_prs.get(r["head_sha"], ())) == 1 and next(iter(sha_prs[r["head_sha"]])) in by_pr)
    rows = d["deployments"]["rows"]
    linked = [r for r in rows if r["cycle"]["state"] == "linked"]
    assert len(rows) == len(runs["deployments"]["runs"]) <= W.MAX_DEPLOYMENTS
    assert len(linked) == want > 0
    for r in linked:
        run = int(r["cycle"]["href"].rsplit("/", 1)[1])
        assert ops_cycle.build(run, loop, None)["state"] == "ok"
    assert all(r["cycle"]["text"] == "no matching cycle" for r in rows if r not in linked)


# ------------------------------------------------------- failure matrix

@pytest.mark.parametrize("doc", [None, {}, [], {"workflows": []}, {"workflows": {"x.yml": 5}},
                                 {"ok": True, "workflows": {"x.yml": 5}},
                                 {"ok": True, "workflows": {"x.yml": {"counts": 5}}},
                                 {"ok": True, "windows": 5, "workflows": {}, "deployments": 5}])
def test_build_never_raises_and_returns_every_key(doc):
    d = W.build(_ops(), doc, None, now=NOW)
    assert set(d) == KEYS
    assert set(d["donut"]) >= {"state", "total", "segments", "aria", "caption", "not_read"}
    assert set(d["table"]) >= {"rows", "filters", "paused", "n_all"}
    assert set(d["deployments"]) >= {"state", "rows", "notes", "label"}


@pytest.mark.parametrize("ops", [None, {}, {"agents": 5}, {"agents": {"ok": True, "loops": 5}},
                                 {"agents": {"ok": True, "loops": [None, 5, {"workflow": 3}]}}])
def test_build_survives_a_bad_ops(ops):
    assert set(W.build(ops, _doc(), None, now=NOW)) == KEYS


def test_the_file_absent_lists_the_agents_rows_with_unavailable_columns():
    d = _build(doc=None) if False else W.build(_ops(), None, None, now=NOW)
    assert d["state"] == "unavailable" and "could not be read" in d["reason"]
    assert d["table"]["n_all"] == 3
    r = d["table"]["rows"][0]
    assert (r["triggers"], r["runs"]["text"], r["status"]["key"]) == ("unavailable", "unavailable", "unavailable")
    assert r["last"]["text"] != "unavailable"          # agents.json still speaks for itself
    assert d["donut"]["state"] == "unavailable" and d["donut"]["total"] is None
    assert d["donut"]["not_read"] == []
    assert d["deployments"]["state"] == "unavailable"
    assert "unavailable" in d["donut"]["aria"]


def test_an_invalid_document_says_so_and_shows_no_counts():
    d = W.build(_ops(), {"ok": False, "why": "invalid"}, None, now=NOW)
    assert d["state"] == "invalid" and "invalid document" in d["reason"]
    assert d["donut"]["total"] is None and d["deployments"]["rows"] == []
    assert all(r["runs"]["n"] is None for r in d["table"]["rows"])


def test_both_files_failing_still_has_every_key_and_no_rows():
    d = W.build(_ops(names=()), None, None, now=NOW)
    assert set(d) == KEYS and d["table"]["rows"] == [] and d["table"]["state"] == "unavailable"


def test_build_does_not_mutate_its_inputs():
    runs, loop, agents = _real()
    ops = _real_ops(agents)
    before = copy.deepcopy((runs, loop, ops))
    W.build(ops, runs, loop, flt="paused", now=NOW)
    assert (runs, loop, ops) == before


def test_the_stale_flag_follows_the_files_age():
    old = NOW.replace(day=7)
    d = W.build(_ops(), _doc(), None, now=old)
    assert d["stale"] is True and d["donut"]["stale"] is True
    assert _build()["stale"] is False
    assert _build()["as_of"] == "as of 1h ago"
