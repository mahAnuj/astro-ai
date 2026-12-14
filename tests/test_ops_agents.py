"""The Agents tab's roster and per-loop scorecards (#1133 slice 5, `ops_agents.py`).

Pure unit tests. Every expected number is worked out by hand in the comment beside the fixture,
never computed by `build`, and the module's constants are tied to the collector's by test rather
than by import (the Docker image copies only `src/`). The real-file test recomputes its
expectation from the committed `measurements/loop.json` independently of the module.
"""
from __future__ import annotations

import copy
import importlib.util
import json
import math
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from astro_ai import ops_agents as A
from astro_ai import ops_kpis

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "collect_loop_measurements_agents", ROOT / "scripts" / "collect_loop_measurements.py")
cm = importlib.util.module_from_spec(_spec)
sys.modules["collect_loop_measurements_agents"] = cm
_spec.loader.exec_module(cm)

GEN = "2026-12-12T04:38:17Z"
CUTOFF = "2026-12-05T04:38:17Z"          # GEN minus exactly 7 days
INSIDE = "2026-12-10T10:00:00Z"
OLD = "2026-11-01T10:00:00Z"
KEYS = {"state", "reason", "window", "roster", "loops", "unclassified", "skipped",
        "regression_repo", "billing_note", "sources"}
METRIC_KEYS = {"key", "label", "state", "value_text", "n_text", "window_text", "definition",
               "per_agent"}
_run = iter(range(1, 10 ** 6))


def row(kind, outcome, started=INSIDE, **kw):
    r = {"run": next(_run), "workflow": "agent-work", "started": started, "conclusion": "success",
         "minutes": 10.0, "pr": None, "outcome": outcome, "kind": kind, "owner_helped": None}
    r.update(kw)
    return r


def measured(cost, **kw):
    return {"tokens_input": 1, "tokens_output": 2, "tokens_cache_read": 3, "tokens_cache_write": 4,
            "cost_list_usd": cost, **kw}


def ranked_rows():
    """20 ranked rows. By hand:
    shipped 12 = PRs 101..112 (row 12 has conclusion cancelled); nothing 4 (one cancelled);
    failed 2 (one conclusion failure, one conclusion success); pr open 2.
      success  = 12/20                     = 60.0%
      failure  = 2/20                      = 10.0%, 2 cancelled shown beside
      minutes  = 5,10,...,100 -> (50+55)/2 = 52.5
      human    : shipped owner_helped 3 True, 7 False, 2 None -> 3 of 10 = 30.0%, 2 not read
      regression: shipped verify 8 success, 2 failure, 1 cancelled, 1 None -> 2 of 10 = 20.0%,
                  2 not judged
      cost     : rows 1-15 measured at $2.00 each = $30.00; rows 16-20 unmeasured (row 16 has the
                 tokens and a null cost) over 12 distinct shipped PRs = $2.50, 15 of 20 measured
    """
    rows = []
    for i in range(1, 21):
        kw = {"minutes": 5.0 * i}
        if i <= 12:
            kw.update(pr=100 + i)
            kw["owner_helped"] = True if i <= 3 else (False if i <= 10 else None)
            kw["verify_conclusion"] = ("success" if i <= 8 else "failure" if i <= 10
                                       else "cancelled" if i == 11 else None)
        outcome = ("shipped" if i <= 12 else "nothing" if i <= 16 else "failed" if i <= 18
                   else "pr open")
        if i == 12 or i == 16:
            kw["conclusion"] = "cancelled"
        if i == 17:
            kw["conclusion"] = "failure"
        if i <= 15:
            kw.update(measured(2.0))
        if i == 16:
            kw.update(measured(None))
        if i <= 5:
            kw["agents_called"] = {"qa": 1, "architect": 2, "not-an-agent": 4}
        rows.append(row("ranked", outcome, **kw))
    return rows


def issue_rows():
    """10 issue rows: shipped 3 (PRs 201..203), nothing 7. success 3/10 = 30.0% (ranked is
    60.0%), failure 0.0%, minutes all 20.0. human: T,F,F -> 1 of 3. regression: 3 success -> 0 of
    3. first-pass: 201 PASS, 202 FAIL first, 203 no verdict -> 1 of 2, 1 had no verdict. No
    token data -> cost not measurable."""
    rows = []
    for i in range(1, 11):
        kw = {"minutes": 20.0}
        if i <= 3:
            kw.update(pr=200 + i, owner_helped=(i == 1), verify_conclusion="success")
        rows.append(row("issue", "shipped" if i <= 3 else "nothing", **kw))
    return rows


def qa_rows():
    """12 QA rounds: judged 10, failed 1 (conclusion failure), nothing 1. success 10/12 = 83.3%;
    all measured at $0.50 = $6.00 over 10 judged rounds = $0.60."""
    out = []
    for i in range(12):
        outcome = "judged" if i < 10 else "failed" if i == 10 else "nothing"
        kw = measured(0.5)
        if i == 10:
            kw["conclusion"] = "failure"
        out.append(row("qa-round", outcome, **kw))
    return out


def fix_rows():
    return [row("fix-pr", "nothing"), row("fix-pr", "nothing")]


def rpi():
    d = {str(p): ["PASS"] for p in range(101, 109)}      # 101..108 first-pass PASS: 8
    d["109"], d["110"] = ["FAIL", "PASS"], ["FAIL", "FAIL", "PASS"]   # 109, 110 FAIL first: 2
    d["201"], d["202"] = ["PASS"], ["FAIL", "PASS"]
    d["999"] = ["FAIL"]                                  # shipped by nobody in the window
    return d


def loop_doc(extra=()):
    junk = [row("unknown", "shipped"), row(None, "nothing"), row(["x"], "nothing"),
            5, row("ranked", "shipped", started="garbage"), row("ranked", "shipped", started=123)]
    old = [row(k, "shipped", started=OLD, pr=900) for k in A.KINDS]
    return {"generated_at": GEN, "agents": {"by_agent": {}},
            "rows": ranked_rows() + issue_rows() + qa_rows() + fix_rows() + junk + old + list(extra)}


def ops_doc(days=7, day="", first=True):
    return {"app_days": days, "app": {"day": day},
            "agents": {"ok": True, "agents": {"qa": {"rounds_per_issue": rpi() if first else None}}},
            "cost": {"rows": [{"basis": "flat monthly subscription", "monthly_usd": 100}]}}


def cards(doc=None, ops=None, **kw):
    d = A.build(ops or ops_doc(), kw.pop("now_cards", None) or {"agents": []},
                doc or loop_doc(), kw.pop("lessons", None), **kw)
    return d, {c["key"]: {m["key"]: m for m in c["metrics"]} for c in d["loops"]}


# ---------------------------------------------------------------- the shape

def test_every_key_is_present_in_every_state():
    states = {"ok": loop_doc(), "none": None, "list": [1], "empty": {}, "no-rows": {"generated_at": GEN},
              "bad-gen": {"generated_at": "x", "rows": []}, "no-gen": {"rows": []}}
    for name, doc in states.items():
        d = A.build(ops_doc(), {"agents": []}, doc, None)
        assert set(d) == KEYS, name
        assert d["state"] == ("ok" if name == "ok" else d["state"])
    assert A.build(ops_doc(), {}, None, None)["state"] == "unavailable"
    assert A.build(ops_doc(), {}, {"generated_at": GEN, "rows": "x"}, None)["state"] == "invalid"
    assert A.build(ops_doc(), {}, {"generated_at": "x", "rows": []}, None)["state"] == "unavailable"


def test_build_never_raises_on_hostile_inputs():
    hostile = [None, 5, "x", [1], {"agents": 5}, {"agents": [None, 5, {"id": []}]}]
    for ops in hostile:
        for now in hostile:
            for loop in (None, [1], {"generated_at": GEN, "rows": [None, 1, "x", {"started": GEN}]},
                         {"generated_at": GEN, "rows": [{"started": GEN, "kind": "ranked",
                                                         "agents_called": [1], "minutes": "x"}]}):
                assert set(A.build(ops, now, loop, 5)) == KEYS


def test_every_metric_has_a_definition_n_window_and_the_per_agent_sentence():
    d, by = cards()
    assert [c["key"] for c in d["loops"]] == ["ranked", "issue", "qa-round", "fix-pr"]
    for c in d["loops"]:
        assert [m["key"] for m in c["metrics"]] == list(A.LABELS)
        for m in c["metrics"]:
            assert set(m) == METRIC_KEYS
            assert m["definition"] and m["n_text"] and m["window_text"].startswith("last 7 days to ")
            assert m["per_agent"] == "not measurable per agent"
            assert m["state"] in ("ok", "few", "nm", "na", "unavail")


# ------------------------------------------------------------- the numbers

def test_ranked_card_values_match_the_hand_worked_fixture():
    _, by = cards()
    r = by["ranked"]
    assert (r["success"]["state"], r["success"]["value_text"]) == ("ok", "60.0%")
    assert r["success"]["n_text"] == "12 of 20 cycles"
    assert r["failure"]["value_text"] == "10.0%"
    assert "2 cancelled, not in the rate" in r["failure"]["n_text"]
    assert r["minutes"]["value_text"] == "52.5 min"
    assert r["human"]["value_text"] == "30.0%" and "2 not read" in r["human"]["n_text"]
    assert r["regression"]["value_text"] == "20.0%" and "2 not judged" in r["regression"]["n_text"]
    assert r["first_pass"]["value_text"] == "80.0%" and "2 had no verdict" in r["first_pass"]["n_text"]
    assert r["cost"]["value_text"] == "$2.50"
    assert "15 of 20 runs measured" in r["cost"]["n_text"] and "a floor" in r["cost"]["n_text"]
    assert r["retry"]["state"] == "nm" and "per loop" in r["retry"]["n_text"]


def test_calls_are_summed_per_card_and_only_known_agent_ids_are_named():
    d, _ = cards()
    # rows 1-5 each call qa once, architect twice and "not-an-agent" four times: 5, 10, 20
    assert d["loops"][0]["calls_text"] == "calls, not outcomes: architect 10, qa 5, other agents 20"
    assert d["loops"][2]["calls_text"] == "no agent calls recorded"


def test_minutes_is_the_median_not_the_mean():
    mins = [1.0] * 9 + [91.0]                    # median 1.0, mean 10.0
    rows = [row("ranked", "nothing", minutes=m) for m in mins]
    _, by = cards({"generated_at": GEN, "rows": rows})
    assert by["ranked"]["minutes"]["value_text"] == "1.0 min"


def test_two_kinds_never_merge_ranked_and_issue_differ():
    _, by = cards()
    assert by["ranked"]["success"]["value_text"] == "60.0%"
    assert by["issue"]["success"]["value_text"] == "30.0%"
    assert by["ranked"]["minutes"]["value_text"] != by["issue"]["minutes"]["value_text"]
    assert by["issue"]["minutes"]["value_text"] == "20.0 min"


def test_issue_card_small_denominators_read_as_counts_not_rates():
    _, by = cards()
    i = by["issue"]
    assert i["human"]["state"] == "few" and i["human"]["value_text"] == "1 of 3"
    assert "n < 10: a count, not a rate" in i["human"]["n_text"]
    assert i["regression"]["value_text"] == "0 of 3"
    assert i["first_pass"]["value_text"] == "1 of 2" and "1 had no verdict" in i["first_pass"]["n_text"]
    assert i["success"]["state"] == "ok"                     # exactly MIN_N rows is a rate
    assert i["failure"]["value_text"] == "0.0%"


def test_a_loop_with_no_token_data_is_not_costed_at_zero():
    _, by = cards()
    c = by["issue"]["cost"]
    assert c["state"] == "nm" and c["value_text"] == "not measurable"
    assert "$0" not in c["value_text"] and "0 of 10 runs measured" in c["n_text"]


def test_qa_round_card_success_is_judged_and_the_build_only_metrics_do_not_apply():
    _, by = cards()
    q = by["qa-round"]
    assert q["success"]["value_text"] == "83.3%" and q["success"]["n_text"] == "10 of 12 rounds"
    assert q["cost"]["value_text"] == "$0.60"
    for k in ("first_pass", "human", "regression"):
        assert q[k]["state"] == "na" and q[k]["value_text"] == "does not apply"


def test_qa_round_success_is_not_keyed_on_shipped():
    assert A.SUCCESS_OUTCOME == {"ranked": "shipped", "issue": "shipped", "qa-round": "judged"}


def test_fix_pr_success_is_not_measurable_and_its_small_counts_stay_counts():
    _, by = cards()
    f = by["fix-pr"]
    assert f["success"]["state"] == "nm" and "nothing" in f["success"]["n_text"]
    assert f["cost"]["state"] == "nm"
    assert f["failure"]["value_text"] == "0 of 2"


def test_a_stand_down_is_not_a_failure_and_cancelled_is_not_a_failure():
    doc = {"generated_at": GEN, "rows": [row("ranked", "nothing") for _ in range(10)]}
    _, by = cards(doc)
    assert by["ranked"]["failure"]["value_text"] == "0.0%"
    assert by["ranked"]["success"]["value_text"] == "0.0%"
    doc = {"generated_at": GEN, "rows": [row("ranked", "failed", conclusion="cancelled")] * 10}
    _, by = cards(doc)
    assert by["ranked"]["failure"]["value_text"] == "0.0%"
    assert "10 cancelled" in by["ranked"]["failure"]["n_text"]


def test_owner_helped_none_is_not_false_and_is_left_out_of_n():
    rows = [row("ranked", "shipped", pr=300 + i, owner_helped=v)
            for i, v in enumerate([True] * 5 + [False] * 5 + [None] * 5)]
    _, by = cards({"generated_at": GEN, "rows": rows})
    h = by["ranked"]["human"]
    assert h["value_text"] == "50.0%" and h["n_text"].startswith("5 of 10 shipped cycles")
    assert "5 not read" in h["n_text"]


def test_regression_leaves_cancelled_and_unread_verify_runs_out_of_n():
    rows = [row("ranked", "shipped", pr=400 + i, verify_conclusion=v)
            for i, v in enumerate(["success"] * 9 + ["failure"] + ["cancelled"] * 3 + [None, 7])]
    _, by = cards({"generated_at": GEN, "rows": rows})
    g = by["ranked"]["regression"]
    assert g["value_text"] == "10.0%" and "5 not judged" in g["n_text"]


def test_a_pr_with_no_verdict_is_not_a_pass():
    rows = [row("ranked", "shipped", pr=500 + i) for i in range(12)]
    ops = ops_doc()
    ops["agents"]["agents"]["qa"]["rounds_per_issue"] = {"500": ["PASS"], "501": ["FAIL", "PASS"]}
    _, by = cards({"generated_at": GEN, "rows": rows}, ops)
    f = by["ranked"]["first_pass"]
    assert f["value_text"] == "1 of 2" and "10 had no verdict" in f["n_text"]


def test_first_pass_is_unavailable_when_the_verdict_list_is_unreadable():
    _, by = cards(ops=ops_doc(first=False))
    assert by["ranked"]["first_pass"]["state"] == "unavail"
    assert by["ranked"]["success"]["state"] == "ok"           # only that metric degrades


def test_the_first_pass_window_caveat_is_printed():
    _, by = cards()
    assert "30 days and undated" in by["ranked"]["first_pass"]["window_text"]


def test_zero_denominators_are_not_measurable_never_zero():
    d, by = cards({"generated_at": GEN, "rows": []})
    for k in A.KINDS:
        for m in by[k].values():
            assert m["state"] in ("nm", "na"), (k, m["key"])
            assert "0%" not in m["value_text"]
    assert d["state"] == "ok"


def test_the_cost_card_excludes_hostile_cost_values_and_counts_them():
    rows = [row("ranked", "shipped", pr=600 + i, **measured(1.0)) for i in range(10)]
    for bad in (float("nan"), -5.0, "x", True, float("inf")):
        rows.append(row("ranked", "nothing", **measured(bad)))
    _, by = cards({"generated_at": GEN, "rows": rows})
    c = by["ranked"]["cost"]
    assert c["value_text"] == "$1.00" and "10 of 15 runs measured" in c["n_text"]


def test_hostile_rows_do_not_move_or_break_a_card():
    rows = ranked_rows() + [
        row("ranked", "nothing", minutes=True), row("ranked", "nothing", minutes=float("nan")),
        row("ranked", "nothing", minutes="12"), row("ranked", "nothing", minutes=-3.0),
        row("ranked", "nothing", pr="7", agents_called=["x"]),
        row("ranked", "nothing", agents_called={"qa": True, "architect": -1, 5: 3})]
    d, by = cards({"generated_at": GEN, "rows": rows})
    assert [c["n"] for c in d["loops"]][0] == 26
    assert by["ranked"]["minutes"]["n_text"].startswith("n = 22 of 26 cycles")


# ------------------------------------------------- the window, the counts

def test_a_card_total_plus_unclassified_equals_the_window_rows():
    d, _ = cards()
    # in-window rows by hand: 20 + 10 + 12 + 2 = 44 carded, 3 unclassified (unknown, none, list)
    assert [c["n"] for c in d["loops"]] == [20, 10, 12, 2]
    assert d["unclassified"]["n"] == 3
    assert d["unclassified"]["text"] == "3 cycles carry no recorded kind and are in none of the cards."
    # not a row of the window: one non-dict, two unreadable start times (old rows are out, not skipped)
    assert d["skipped"]["n"] == 3 and "3 rows" in d["skipped"]["text"]
    assert sum(c["n"] for c in d["loops"]) + d["unclassified"]["n"] == 47


def test_one_unclassified_cycle_reads_in_the_singular():
    doc = {"generated_at": GEN, "rows": [row("unknown", "nothing")]}
    d, _ = cards(doc)
    assert d["unclassified"]["text"] == "1 cycle carries no recorded kind and is in none of the cards."


def test_a_row_exactly_n_days_before_generated_at_is_in_the_window_one_second_older_is_out():
    rows = [row("ranked", "nothing", started=CUTOFF), row("ranked", "nothing", started="2026-12-05T04:38:16Z")]
    d, _ = cards({"generated_at": GEN, "rows": rows})
    assert d["loops"][0]["n"] == 1


def test_the_window_ends_at_generated_at_not_at_now():
    far = datetime(2027, 6, 1, tzinfo=timezone.utc)
    d, _ = cards(now=far)
    assert [c["n"] for c in d["loops"]] == [20, 10, 12, 2]
    assert d["window"]["ends_iso"] == GEN and d["window"]["ends_text"] == "2026-12-12 10:08 IST"


def test_the_window_follows_the_pages_days_and_a_picked_day_falls_back_with_a_note():
    rows = [row("ranked", "nothing", started="2026-12-12T01:00:00Z"),
            row("ranked", "nothing", started="2026-12-10T01:00:00Z"),
            row("ranked", "nothing", started="2026-11-20T01:00:00Z")]
    doc = {"generated_at": GEN, "rows": rows}
    n = lambda days, **k: A.build(ops_doc(days, **k), {}, doc, None)["loops"][0]["n"]  # noqa: E731
    assert (n(1), n(7), n(30)) == (1, 2, 3)
    d = A.build(ops_doc(30, day="2026-12-01"), {}, doc, None)
    assert d["window"]["days"] == 7 and d["window"]["note"] and d["loops"][0]["n"] == 2
    assert [(w["days"], w["current"]) for w in d["window"]["links"]] == [(1, False), (7, True), (30, False)]
    bad = A.build({"app_days": 3650}, {}, doc, None)
    assert bad["window"]["days"] == 7


# ----------------------------------------------------------- repo-wide line

def test_lessons_reverts_absent_is_unavailable_not_zero():
    d = A.build(ops_doc(), {}, loop_doc(), {"window_days": 30, "errors": {"verify_production_failed": [1, 2]}})
    r = d["regression_repo"]
    assert r["reverts"] is None and r["reverts_text"] == "reverts: unavailable"
    assert r["vp_failed"] == 2 and r["state"] == "ok"
    assert "repo-wide" in r["text"].lower() and "not attributable to a loop" in r["text"]
    none = A.build(ops_doc(), {}, loop_doc(), None)["regression_repo"]
    assert none["state"] == "unavailable" and none["reverts"] is None and none["vp_failed"] is None


def test_lessons_empty_list_is_a_measured_zero():
    r = A.build(ops_doc(), {}, loop_doc(), {"window_days": 30, "errors": {"reverts": [], "verify_production_failed": []}})["regression_repo"]
    assert r["reverts"] == 0 and r["reverts_text"] == "0 reverts" and r["window"] == 30
    assert A.build(ops_doc(), {}, loop_doc(), {"errors": {"reverts": "x"}})["regression_repo"]["reverts"] is None


def test_the_billing_note_comes_from_cost_json_and_degrades():
    assert A.build(ops_doc(), {}, loop_doc(), None)["billing_note"].startswith("billed: flat $100/month")
    assert A.build({}, {}, loop_doc(), None)["billing_note"] == "billing basis unavailable (cost.json not read)"
    ops = ops_doc()
    ops["cost"] = {"rows": [{"basis": "free tier", "monthly_usd": 0}, 7]}
    assert "unavailable" in A.build(ops, {}, loop_doc(), None)["billing_note"]


# ------------------------------------------------------------------ roster

NOW_CARDS = {"agents": [
    {"id": "qa", "name": "QA", "group": "build", "state": "idle", "at": "2026-12-11T10:00:00Z",
     "url": "https://github.com/mahAnuj/astro-ai/pull/1"},
    {"id": "architect", "name": "architect", "group": "build", "state": "standby", "at": None, "url": None},
    {"id": "chief", "name": "chief", "group": "decide", "state": "idle", "at": None, "url": "https://evil.example/x"},
    {"id": "steward", "name": "steward", "group": "operate", "state": "done", "at": "2026-12-01T00:00:00Z"},
    {"id": "weird", "name": "weird", "group": "<script>", "state": "<b>", "at": 5},
    {"id": 5, "name": "x"}, None]}


def roster(grp="all", loop=None):
    return A.build(ops_doc(), NOW_CARDS, loop or {"generated_at": GEN, "rows": [], "agents": {"by_agent": {
        "qa": {"last_started": "2026-12-12T03:58:51Z", "last_issue": 1560},
        "steward": {"last_started": "2026-11-01T00:00:00Z", "last_issue": 7},
        "chief": {"last_started": "garbage"}, "weird": {"last_issue": 1}}}}, None, grp=grp)["roster"]


def test_the_roster_lists_every_card_and_the_chips_add_up():
    r = roster()
    assert r["state"] == "ok" and r["n_all"] == 5 and len(r["rows"]) == 5
    chips = {f["key"]: f["count"] for f in r["filters"]}
    assert chips == {"all": 5, "build": 2, "decide": 1, "operate": 1, "other": 1}
    assert sum(v for k, v in chips.items() if k != "all") == chips["all"]
    assert "measure" not in chips                       # a group with no row gets no chip


def test_the_roster_filter_is_membership_only_and_never_echoed():
    assert roster("build")["filter"] == "build" and len(roster("build")["rows"]) == 2
    for raw in ("<script>alert(1)</script>", "measure", "%00", "x" * 5000, None, 5, "ALL", ""):
        r = roster(raw)
        assert r["filter"] == "all" and r["n_all"] == len(r["rows"]) == 5, raw
    assert A.pick_group("BUILD", ["build"]) == "build" and A.pick_group("nope", ["build"]) == "all"


def test_last_activity_is_the_later_of_two_sources_and_never_never():
    rows = {r["id"]: r for r in roster()["rows"]}
    assert rows["qa"]["last"] == {"text": "2026-12-12 09:28 IST for #1560",
                                  "iso": "2026-12-12T03:58:51Z", "source": "agent-work cycle"}
    assert rows["steward"]["last"]["source"] == "status snapshot"       # 12-01 beats 11-01
    assert rows["steward"]["last"]["text"] == "2026-12-01 05:30 IST"
    assert rows["architect"]["last"] == {"text": "now", "iso": "", "source": "status snapshot"}
    assert rows["chief"]["last"]["text"] == "no recorded activity"       # unparseable time is none
    assert rows["weird"]["last"]["text"] == "no recorded activity"   # an issue with no start time


def test_roster_links_only_inside_the_repo_and_states_come_from_a_closed_set():
    rows = {r["id"]: r for r in roster()["rows"]}
    assert rows["qa"]["url"] == "https://github.com/mahAnuj/astro-ai/pull/1"
    assert rows["chief"]["url"] == "" and rows["architect"]["url"] == ""
    assert rows["weird"]["state"] == "unavailable" and rows["weird"]["group"] == "other"
    assert all(r["state"] in A.agent_status.STATES or r["state"] == "unavailable" for r in rows.values())


def test_the_roster_survives_loop_json_failing_and_the_scorecards_survive_an_empty_roster():
    d = A.build(ops_doc(), NOW_CARDS, None, None)
    assert d["state"] == "unavailable" and d["roster"]["state"] == "ok"
    assert d["roster"]["rows"][0]["last"]["text"] == "2026-12-11 15:30 IST"
    e = A.build(ops_doc(), {"agents": []}, loop_doc(), None)
    assert e["roster"]["state"] == "unavailable" and e["roster"]["rows"] == [] and e["state"] == "ok"
    assert e["roster"]["empty_text"]


def test_the_roster_chip_links_keep_the_window():
    d = A.build(ops_doc(30), NOW_CARDS, loop_doc(), None, grp="build")
    assert {f["href"] for f in d["roster"]["filters"] if f["key"] == "build"} == {"?tab=agents&window=30&grp=build"}
    assert [w["href"] for w in d["window"]["links"]][1] == "?tab=agents&window=7&grp=build"


# ---------------------------------------------------------- ties to others

def test_kinds_are_tied_to_the_collectors():
    assert set(A.KINDS) | {"unknown"} == set(cm.KINDS)
    assert set(A.SUCCESS_OUTCOME.values()) <= set(cm.OUTCOMES)
    assert set(A.LOOPS) == set(A.KINDS)
    assert ops_kpis._TOKEN_FIELDS == cm.TOKEN_FIELDS


def test_the_shared_definitions_keep_the_kpi_cards_wording():
    assert "first verdict was PASS" in ops_kpis.DEFINITIONS["qa"]["definition"]
    assert "first verdict was PASS" in A.DEFINITIONS["first_pass"]
    tail = "List price, not spend: the loop runs on a flat subscription."
    assert tail in ops_kpis.DEFINITIONS["cost"]["definition"] and tail in A.DEFINITIONS["cost"]
    assert set(A.DEFINITIONS) == set(A.LABELS)


def test_no_metric_text_judges_a_figure_good_or_bad():
    d, _ = cards()
    text = json.dumps([d["loops"], d["regression_repo"]]).lower()
    for word in ("healthy", "good", "bad", "excellent", "poor", "target", "benchmark"):
        assert word not in text, word


# ---------------------------------------------------- the real committed file

def test_the_real_committed_loop_json_gives_the_numbers_recomputed_from_the_file():
    doc = json.loads((ROOT / "measurements" / "loop.json").read_text())
    end = datetime.strptime(doc["generated_at"], "%Y-%m-%dT%H:%M:%SZ")
    cut = end - timedelta(days=7)
    win = [r for r in doc["rows"] if datetime.strptime(r["started"], "%Y-%m-%dT%H:%M:%SZ") >= cut]
    d = A.build({"app_days": 7, "app": {"day": ""}}, {"agents": []}, doc, None)
    assert d["state"] == "ok"
    for c in d["loops"]:
        mine = [r for r in win if r["kind"] == c["key"]]
        assert c["n"] == len(mine)
        want = A.SUCCESS_OUTCOME.get(c["key"])
        m = {x["key"]: x for x in c["metrics"]}
        if want and len(mine) >= 10:
            got = sum(1 for r in mine if r["outcome"] == want) * 100 / len(mine)
            assert m["success"]["value_text"] == f"{got:.1f}%"
    assert d["unclassified"]["n"] == len([r for r in win if r["kind"] not in A.KINDS])
    assert sum(c["n"] for c in d["loops"]) + d["unclassified"]["n"] == len(win)
