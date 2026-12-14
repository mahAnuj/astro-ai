"""The Monitoring tab's failure intelligence (#1133 slice 6, step 1): `ops_failures.build`.

Pure, so these call it directly. The qa, regression and workflow totals are checked against
the REAL committed measurements, recomputed here from the raw files and never from `build`'s
own output; the gate state and the degraded and hostile cases use small hand-written fixtures.
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from astro_ai import ops_data, ops_failures as F

ROOT = Path(__file__).resolve().parent.parent
M = ROOT / "measurements"
LESSONS = json.loads((M / "lessons.json").read_text())
# The gate file is a snapshot of whichever PRs were open when a measurement run fired, so
# its state (fetch_failed, red_prs) changes between runs and turned main red (#1867). Tests
# that choose a gate state take this fixture, never the live file. fetch_failed is 0
# deliberately: with it above 0 the gate reports logs_not_fetched, not none_red.
GATE = {"generated_at": "2026-12-01T00:00:00Z", "open_prs": 2, "red_prs": [],
        "logs_fetched": 2, "fetch_failed": 0, "by_test": []}
RUNS = json.loads((M / "workflow-runs.json").read_text())
APP30 = {"ok": True, "measured": True, "days": 30, "day": "", "errors": 12,
         "sources": [("ask", 7), ("chart:matching", 3), ("numerology:compute", 2)]}
OPS30 = {"app": APP30}
PREFIX = f"https://github.com/{ops_data.GH_REPO}/"


def _cats(d):
    return {c["key"]: c for c in d["categories"]}


def _all_hrefs(d):
    for c in d["categories"]:
        for cl in c["clusters"]:
            for m in cl["members"]:
                if m["url"]:
                    yield m["url"]
    for r in d["gate"]["rows"]:
        for p in r["prs"]:
            if p["url"]:
                yield p["url"]


def test_top_level_keys_and_the_four_categories_in_order():
    d = F.build(OPS30, LESSONS, GATE, RUNS)
    assert set(d) == {"state", "reason", "window", "categories", "unclassified", "gate", "sources"}
    assert [c["key"] for c in d["categories"]] == ["qa", "regression", "workflow", "app"]
    assert d["window"]["days"] == 30 and d["state"] == "ok"


def test_the_qa_total_is_the_row_count_and_each_theme_equals_error_themes():
    c = _cats(F.build(OPS30, LESSONS, GATE, RUNS))["qa"]
    rows = LESSONS["errors"]["qa_fail"]
    assert c["total"] == len(rows) and len(rows) > 0   # live file: the count moves daily, never pin it
    by = {cl["key"]: cl["n"] for cl in c["clusters"]}
    for theme, n in LESSONS["error_themes"].items():
        assert by[theme] == n, theme
    assert by["untagged"] == sum(1 for r in rows if not r["themes"])
    # the clusters overlap, so they do NOT sum to the category: the total is never the theme sum
    assert sum(cl["n"] for cl in c["clusters"]) > c["total"]
    assert "do not sum" in c["caption"]


def test_recurring_is_exactly_repeated_themes():
    c = _cats(F.build(OPS30, LESSONS, GATE, RUNS))["qa"]
    got = {cl["key"] for cl in c["clusters"] if cl["recurring"]}
    assert got == set(LESSONS["repeated_themes"])
    assert "performance" not in got                       # a count of 1 is not recurring
    assert not {cl["key"]: cl for cl in c["clusters"]}["untagged"]["recurring"]


def test_members_equal_the_count_unless_capped_and_the_cap_says_so():
    c = _cats(F.build(OPS30, LESSONS, GATE, RUNS))["qa"]
    for cl in c["clusters"]:
        assert cl["shown"] == len(cl["members"]) == min(cl["n"], F.MAX_MEMBERS)
        assert bool(cl["note"]) == (cl["n"] > F.MAX_MEMBERS)
        if cl["note"]:
            assert f"of {cl['n']}" in cl["note"]


def test_production_regression_is_verify_production_plus_reverts():
    e = LESSONS["errors"]
    vp, rv = e["verify_production_failed"], e["reverts"]
    c = _cats(F.build(OPS30, LESSONS, GATE, RUNS))["regression"]
    assert c["total"] == len(vp) + len(rv)                # live file: the count moves daily, never pin it
    assert {cl["key"]: cl["n"] for cl in c["clusters"]} == {"verify-production": len(vp),
                                                            "reverts": len(rv)}
    assert c["clusters"][0]["key"] == "verify-production"
    want = {f"{PREFIX}actions/runs/{r['run']}" for r in vp}
    members = c["clusters"][0]["members"]
    got = {m["url"] for m in members}
    # members are capped at F.MAX_MEMBERS, newest first, so never assert equality past the cap
    assert len(members) == min(len(vp), F.MAX_MEMBERS) and got <= want
    if len(vp) <= F.MAX_MEMBERS:
        assert got == want


def test_workflow_total_equals_an_independent_recompute():
    want = sum(w["counts"]["30"]["failure"] for n, w in RUNS["workflows"].items()
               if not n.startswith("zz-probe-"))
    c = _cats(F.build(OPS30, LESSONS, GATE, RUNS))["workflow"]
    assert c["total"] == want and want > 0
    assert sum(m["n"] for m in c["clusters"][0]["members"]) == want
    assert all(m["url"] == "?tab=workflows" for m in c["clusters"][0]["members"])


def test_a_probe_workflow_is_not_counted():
    runs = {"ok": True, "workflows": {
        "a.yml": {"counts": {"30": {"failure": 2}}},
        "zz-probe-x.yml": {"counts": {"30": {"failure": 99}}}}}
    assert _cats(F.build(OPS30, LESSONS, GATE, runs))["workflow"]["total"] == 2


def test_a_workflow_whose_count_is_not_an_int_is_listed_not_read_never_zero():
    runs = {"ok": True, "workflows": {
        "a.yml": {"counts": {"30": {"failure": 2}}},
        "b.yml": {"counts": None, "why": "unreadable"},
        "c.yml": {"counts": {"30": {"failure": "3"}}},
        "d.yml": {"counts": {"30": {"failure": True}}},
        "e.yml": {"counts": {"7": {"failure": 1}}}}}
    c = _cats(F.build(OPS30, LESSONS, GATE, runs))["workflow"]
    assert c["total"] == 2 and c["state"] == "ok"
    assert c["not_read"] == ["b.yml", "c.yml", "d.yml", "e.yml"]
    assert "not counted as 0" in c["reason"]


def test_unclassified_categories_carry_no_number():
    u = F.build(OPS30, LESSONS, GATE, RUNS)["unclassified"]
    assert u["items"] == ["Tool / API failure", "Duplicate execution", "Timeout"]
    assert "no source records it" in u["text"]
    assert not any(ch.isdigit() for ch in u["text"] + "".join(u["items"]))


@pytest.mark.parametrize("bad", [None, [1], {}, {"errors": []}, {"errors": {"qa_fail": 5}},
                                 {"errors": {"qa_fail": "x"}}, {"errors": {"qa_fail": None}}])
def test_a_missing_or_non_list_qa_source_is_unavailable_never_zero(bad):
    c = _cats(F.build(OPS30, bad, GATE, RUNS))["qa"]
    assert c["state"] == "unavailable" and c["total"] is None and c["clusters"] == []


def test_one_unreadable_regression_list_makes_the_category_unavailable():
    doc = {"errors": {"verify_production_failed": [{"run": 1}], "reverts": "x"}}
    c = _cats(F.build(OPS30, doc, GATE, RUNS))["regression"]
    assert c["state"] == "unavailable" and c["total"] is None


@pytest.mark.parametrize("bad", [None, [1], {}, {"workflows": []}, {"ok": False, "workflows": {}},
                                 {"workflows": {"a.yml": {"counts": None}}}])
def test_a_bad_workflow_runs_file_is_unavailable(bad):
    c = _cats(F.build(OPS30, LESSONS, GATE, bad))["workflow"]
    assert c["state"] == "unavailable" and c["total"] is None


# ----------------------------------------------------------------- the window rule

@pytest.mark.parametrize("days", [1, 7])
def test_app_errors_are_not_charted_at_a_short_window(days):
    ops = {"app": dict(APP30, days=days)}
    c = _cats(F.build(ops, LESSONS, GATE, RUNS))["app"]
    assert c["state"] == "not_charted_at_this_window"
    assert c["total"] is None and c["clusters"] == []          # not drawn, and not drawn as 0
    assert f"counted over {days} days in App health; open window=30 to chart it" in c["reason"]


def test_app_errors_are_not_charted_when_a_day_is_picked():
    ops = {"app": dict(APP30, day="2026-12-10")}
    c = _cats(F.build(ops, LESSONS, GATE, RUNS))["app"]
    assert c["state"] == "not_charted_at_this_window" and c["total"] is None


def test_app_errors_at_30_days_are_charted_top_8_of_n():
    app = dict(APP30, errors=100, sources=[(f"s{i}", 10 - i) for i in range(8)])
    c = _cats(F.build({"app": app}, LESSONS, GATE, RUNS))["app"]
    assert c["state"] == "ok" and c["total"] == 100
    cl = c["clusters"][0]
    assert cl["label"] == "top 8 of 100 events, by source" and cl["shown"] == 8 == len(cl["members"])


@pytest.mark.parametrize("app", [None, [], {}, {"ok": False}, dict(APP30, ok=False),
                                 dict(APP30, measured=False), dict(APP30, errors="3"),
                                 dict(APP30, errors=True), dict(APP30, errors=None)])
def test_nothing_recorded_is_unavailable_never_no_errors(app):
    c = _cats(F.build({"app": app}, LESSONS, GATE, RUNS))["app"]
    assert c["state"] == "unavailable" and c["total"] is None


def test_the_app_label_does_not_claim_provider_errors_only():
    c = _cats(F.build(OPS30, LESSONS, GATE, RUNS))["app"]
    assert "provider" not in c["label"].lower()


# ------------------------------------------------------------------------ the gate

def test_gate_none_red_only_when_logs_were_fetched_without_failure():
    g = F.build(OPS30, LESSONS, GATE, RUNS)["gate"]
    assert g["state"] == "none_red" and g["red_prs"] == 0 and g["open_prs"] == GATE["open_prs"]


def test_gate_fetch_failures_are_never_none_red():
    g = F.build(OPS30, LESSONS, dict(GATE, fetch_failed=2), RUNS)["gate"]
    assert g["state"] == "logs_not_fetched" and "not none red" in g["text"]


def test_gate_red_prs_without_a_test_name_are_not_none_red():
    g = F.build(OPS30, LESSONS, dict(GATE, red_prs=[7, 9]), RUNS)["gate"]
    assert g["state"] == "red_unnamed" and g["red_prs"] == 2


def test_gate_rows_link_to_the_pull_requests():
    doc = dict(GATE, red_prs=[3, 4], by_test=[{"test": "tests/test_a.py::t", "prs": [4, 3, 3]},
                                              {"test": "x", "prs": [True, -1, "5", 4.5]}])
    g = F.build(OPS30, LESSONS, doc, RUNS)["gate"]
    assert g["state"] == "red"
    assert g["rows"][0]["prs"] == [{"n": 3, "url": f"{PREFIX}pull/3"}, {"n": 4, "url": f"{PREFIX}pull/4"}]
    assert g["rows"][1]["prs"] == []


@pytest.mark.parametrize("bad", [None, [1], {}, {"red_prs": 3, "by_test": [], "fetch_failed": 0},
                                 {"red_prs": [], "by_test": {}, "fetch_failed": 0},
                                 {"red_prs": [], "by_test": [], "fetch_failed": "0"}])
def test_gate_unreadable_is_unavailable(bad):
    assert F.build(OPS30, LESSONS, bad, RUNS)["gate"]["state"] == "unavailable"


# -------------------------------------------------------------------------- hostile

def test_every_href_is_on_the_repo_or_a_tab_link():
    d = F.build(OPS30, LESSONS, dict(GATE, red_prs=[3], by_test=[{"test": "t", "prs": [3]}]), RUNS)
    hrefs = list(_all_hrefs(d))
    assert hrefs
    assert all(h.startswith(PREFIX) or h == "?tab=workflows" for h in hrefs), \
        [h for h in hrefs if not (h.startswith(PREFIX) or h == "?tab=workflows")]


HOSTILE_ROWS = [None, 5, "x", [1],
                {"number": True, "summary": "<script>alert(1)</script>", "themes": "x",
                 "url": "javascript:alert(1)", "at": "2026-12-01T00:00:00Z"},
                {"number": 9, "summary": 7, "themes": [None, 3, ["a"], "<b>", "ok"],
                 "url": "https://evil.example/mahAnuj/astro-ai/pull/9"},
                {"number": 10, "url": f"{PREFIX}pull/10#issuecomment-1", "themes": ["ok"],
                 "summary": "x" * 5000},
                {"number": 11, "url": f"{PREFIX}pull/11\"onmouseover=\"x", "themes": ["ok"]}]


def test_hostile_qa_rows_do_not_raise_and_drop_unsafe_urls():
    doc = {"errors": {"qa_fail": HOSTILE_ROWS, "verify_production_failed": [], "reverts": []},
           "repeated_themes": "ok", "error_themes": []}
    d = F.build(OPS30, doc, GATE, RUNS)
    c = _cats(d)["qa"]
    assert c["state"] == "ok" and c["total"] == 4          # only the four dict rows count
    assert "4 row(s)" in c["reason"]
    urls = {m["url"] for cl in c["clusters"] for m in cl["members"]}
    assert not any(u and (u.startswith("javascript") or "evil" in u or '"' in u) for u in urls)
    assert f"{PREFIX}pull/10#issuecomment-1" in urls
    assert all(len(m["label"]) <= 200 for cl in c["clusters"] for m in cl["members"])
    # a theme that is not a plain word is not a cluster; the row falls to untagged
    assert {cl["key"] for cl in c["clusters"]} == {"ok", "untagged"}
    # the markup is returned as text for the template's autoescape, never as a link target
    assert all(h.startswith(PREFIX) or h == "?tab=workflows" for h in _all_hrefs(d))


def test_hostile_run_ids_and_shas_never_reach_an_href():
    doc = {"errors": {"qa_fail": [], "reverts": [{"sha": "../../x", "message": "<i>m</i>"}, 4],
                      "verify_production_failed": [{"run": True, "sha": "zz"},
                                                   {"run": "12", "sha": "abcdef1"},
                                                   {"run": 77, "sha": "abcdef1"}, "x"]}}
    c = _cats(F.build(OPS30, doc, GATE, RUNS))["regression"]
    assert c["total"] == 4
    urls = [m["url"] for cl in c["clusters"] for m in cl["members"]]
    assert urls.count(None) == 3 and f"{PREFIX}actions/runs/77" in urls


@pytest.mark.parametrize("args", [(None, None, None, None), ([1], [1], [1], [1]),
                                  ({}, {}, {}, {}), ("x", 5, True, 1.5),
                                  ({"app": "x"}, {"errors": [1]}, {"by_test": [None]},
                                   {"workflows": {"a.yml": 5, 3: {}}})])
def test_build_never_raises_and_is_always_fully_keyed(args):
    d = F.build(*args)
    assert set(d) == {"state", "reason", "window", "categories", "unclassified", "gate", "sources"}
    assert len(d["categories"]) == 4
    assert set(d["gate"]) == {"state", "text", "open_prs", "red_prs", "rows", "as_of", "caption"}
    assert all(c["state"] in ("ok", "unavailable", "not_charted_at_this_window")
               for c in d["categories"])


def test_a_category_that_raises_is_unavailable_and_the_others_survive(monkeypatch):
    monkeypatch.setattr(F, "_qa", lambda doc: 1 / 0)
    d = F.build(OPS30, LESSONS, GATE, RUNS)
    assert _cats(d)["qa"]["state"] == "unavailable"
    assert _cats(d)["regression"]["state"] == "ok"


def test_the_last_resort_returns_a_blank_dict(monkeypatch):
    monkeypatch.setattr(F, "_ist", lambda v: 1 / 0)
    d = F.build(OPS30, LESSONS, GATE, RUNS)
    assert d["state"] == "unavailable" and len(d["categories"]) == 4
    assert all(c["state"] == "unavailable" for c in d["categories"])
