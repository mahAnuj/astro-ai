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
# `app_days` is what the route passes: the failure categories read their window from it.
OPS30 = {"app": APP30, "app_days": 30}
PREFIX = f"https://github.com/{ops_data.GH_REPO}/"
WF_HREF = "?tab=workflows&window=30"      # the 30-day Workflows view the count was read at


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
    assert set(d["window"]) == {"days", "label", "as_of", "note"}
    assert [c["key"] for c in d["categories"]] == ["qa", "regression", "workflow", "app"]
    assert d["window"]["days"] == 30 and d["state"] == "ok"


def test_the_qa_total_is_the_row_count_and_each_theme_equals_error_themes():
    c = _cats(F.build(OPS30, LESSONS, GATE, RUNS))["qa"]
    rows = LESSONS["errors"]["qa_fail"]
    assert c["total"] == len(rows) and len(rows) > 0   # live file: the count moves daily, never pin it
    by = {cl["key"]: cl["n"] for cl in c["clusters"]}
    for theme, n in LESSONS["error_themes"].items():
        assert by[theme] == n, theme
    assert by.get("untagged", 0) == sum(1 for r in rows if not r["themes"])
    # the clusters overlap, so they do NOT sum to the category: the total is never the theme sum
    assert sum(cl["n"] for cl in c["clusters"]) > c["total"]
    assert "do not sum" in c["caption"]


def test_recurring_is_exactly_repeated_themes():
    c = _cats(F.build(OPS30, LESSONS, GATE, RUNS))["qa"]
    got = {cl["key"] for cl in c["clusters"] if cl["recurring"]}
    assert got == set(LESSONS["repeated_themes"])         # the live file's own list, never a pinned theme


def test_a_count_of_one_is_not_recurring_and_untagged_never_is():
    # constructed rows, not the live lessons.json: which themes repeat there moves with every
    # regeneration (#2030: "performance" went 1 -> 2 and a pinned `not in` turned main red)
    rows = [{"number": 1, "themes": ["twice"]}, {"number": 2, "themes": ["twice", "once"]},
            {"number": 3, "themes": []}, {"number": 4}]
    doc = {"errors": {"qa_fail": rows, "verify_production_failed": [], "reverts": []}}
    c = _cats(F.build(OPS30, doc, GATE, RUNS))["qa"]
    by = {cl["key"]: cl for cl in c["clusters"]}
    assert {k for k, cl in by.items() if cl["recurring"]} == {"twice"}
    assert by["once"]["n"] == 1 and not by["once"]["recurring"]       # a count of 1 is not recurring
    assert by["untagged"]["n"] == 2 and not by["untagged"]["recurring"]   # untagged never is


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
    assert all(m["url"] == WF_HREF for m in c["clusters"][0]["members"])


def test_workflow_members_link_to_the_30_day_workflows_view():
    # `wf=` on that tab is the pause-state filter, not a workflow name, so it is never added.
    c = _cats(F.build(OPS30, LESSONS, GATE, RUNS))["workflow"]
    assert c["link"] == WF_HREF
    assert c["clusters"][0]["members"] and all(
        m["url"] == WF_HREF for m in c["clusters"][0]["members"])
    assert "wf=" not in c["link"]


def test_workflow_members_link_to_the_selected_window_workflows_view():
    for days in (1, 7, 30):
        href = f"?tab=workflows&window={days}"
        c = _cats(F.build(dict(OPS30, app_days=days), LESSONS, GATE, RUNS))["workflow"]
        assert c["link"] == href
        assert c["clusters"][0]["members"] and all(
            m["url"] == href for m in c["clusters"][0]["members"])
        assert "wf=" not in c["link"]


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
    window = "the last 1 day" if days == 1 else f"the last {days} days"
    # a reason, with no instruction tail: the page prints its link beside it (#2012)
    assert c["reason"] == f"counted over {window} in App health; not charted at this window."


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
    assert all(h.startswith(PREFIX) or h == WF_HREF for h in hrefs), \
        [h for h in hrefs if not (h.startswith(PREFIX) or h == WF_HREF)]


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
    assert all(h.startswith(PREFIX) or h == WF_HREF for h in _all_hrefs(d))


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
    assert set(d["window"]) == {"days", "label", "as_of", "note"}
    assert len(d["categories"]) == 4
    assert set(d["gate"]) == {"state", "text", "summary", "open_prs", "red_prs", "rows", "as_of",
                              "caption"}
    assert all(c["state"] in ("ok", "unavailable", "not_charted_at_this_window")
               for c in d["categories"])


def test_a_category_that_raises_is_unavailable_and_the_others_survive(monkeypatch):
    monkeypatch.setattr(F, "_qa", lambda *a, **k: 1 / 0)
    d = F.build(OPS30, LESSONS, GATE, RUNS)
    assert _cats(d)["qa"]["state"] == "unavailable"
    assert _cats(d)["regression"]["state"] == "ok"


def test_the_last_resort_returns_a_blank_dict(monkeypatch):
    monkeypatch.setattr(F, "_ist", lambda v: 1 / 0)
    d = F.build(OPS30, LESSONS, GATE, RUNS)
    assert d["state"] == "unavailable" and len(d["categories"]) == 4
    assert all(c["state"] == "unavailable" for c in d["categories"])


# ------------------------------------------------- follow-ups to #1841 (#1843)

def _wf_runs(n, failures=lambda i: i + 1):
    return {"ok": True, "workflows": {f"wf{i:03d}.yml": {"counts": {"30": {"failure": failures(i)}}}
                                      for i in range(n)}}


def test_overlapping_categories_say_so_in_their_captions():
    cats = _cats(F.build(OPS30, LESSONS, GATE, RUNS))
    for k in ("workflow", "regression"):
        assert "do not add the two" in cats[k]["caption"], k
    assert "not distinct PRs" in cats["qa"]["caption"]
    # QA's caption is about verdicts vs PRs, a different thing: only two name the overlap
    assert sum("do not add the two" in c["caption"] for c in cats.values()) == 2


def test_an_unavailable_app_row_names_the_selected_window():
    def text(ops):
        c = _cats(F.build(ops, LESSONS, GATE, RUNS))["app"]
        assert c["state"] == "unavailable"
        return c["window_text"]
    assert text({"app": {"ok": False, "day": "2026-12-10", "days": 1}}) == "the picked day"
    assert text({"app": {"ok": False, "day": "", "days": 7}}) == "last 7 days"
    assert text({"app": None, "app_days": 7}) == "last 7 days"
    assert text({"app": {"ok": False, "day": "", "days": 1}}) == "last 1 day"
    assert text({"app": None, "app_days": 1}) == "last 1 day"
    assert text({"app": None}) == "the selected window"
    assert text({"app": {"ok": False, "days": True}, "app_days": 0}) == "the selected window"
    assert all("30" not in w for w in (text({"app": None}),
                                       text({"app": {"ok": False, "day": "2026-12-10"}})))


def test_the_charted_and_the_not_charted_app_rows_keep_their_window_text():
    ok = _cats(F.build(OPS30, LESSONS, GATE, RUNS))["app"]
    assert ok["window_text"] == "last 30 days"
    short = _cats(F.build({"app": dict(APP30, days=7)}, LESSONS, GATE, RUNS))["app"]
    assert short["window_text"] == "last 7 days"
    one = _cats(F.build({"app": dict(APP30, days=1)}, LESSONS, GATE, RUNS))["app"]
    assert one["window_text"] == "last 1 day"
    day = _cats(F.build({"app": dict(APP30, day="2026-12-10", days=1)}, LESSONS, GATE, RUNS))["app"]
    assert day["window_text"] == "the picked day"


def test_workflow_members_are_capped_and_the_total_still_counts_all():
    runs = _wf_runs(30)
    c = _cats(F.build(OPS30, LESSONS, GATE, runs))["workflow"]
    assert c["total"] == sum(range(1, 31))                    # every workflow, not the 25 shown
    cl = c["clusters"][0]
    assert len(cl["members"]) == F.MAX_MEMBERS == cl["shown"] and cl["n"] == 30
    assert cl["note"] == "top 25 of 30 workflows shown, most failed runs first"
    assert cl["members"][0]["n"] == 30                        # most failed runs first
    assert sum(m["n"] for m in cl["members"]) < c["total"]


def test_a_workflow_list_within_the_cap_has_no_cap_note():
    cl = _cats(F.build(OPS30, LESSONS, GATE, _wf_runs(F.MAX_MEMBERS)))["workflow"]["clusters"][0]
    assert cl["note"] == "" and cl["shown"] == cl["n"] == F.MAX_MEMBERS


def test_unread_workflows_are_capped_but_the_reason_names_the_full_count():
    runs = _wf_runs(2)
    for i in range(40):
        runs["workflows"][f"bad{i:02d}.yml"] = {"counts": None}
    c = _cats(F.build(OPS30, LESSONS, GATE, runs))["workflow"]
    assert len(c["not_read"]) == F.MAX_MEMBERS and "40 workflow(s) not read" in c["reason"]
    assert c["total"] == 3


def test_qa_theme_clusters_are_capped():
    rows = [{"number": i + 1, "themes": [f"theme{i:02d}"], "at": f"2026-12-{i + 1:02d}"}
            for i in range(20)] + [{"number": 99, "themes": []}]
    doc = {"errors": {"qa_fail": rows, "verify_production_failed": [], "reverts": []}}
    c = _cats(F.build(OPS30, doc, GATE, RUNS))["qa"]
    keys = [cl["key"] for cl in c["clusters"]]
    assert len(keys) == F.MAX_CLUSTERS + 1 and keys[-1] == "untagged"   # 12 themes plus untagged
    assert c["total"] == 21                                   # the row count, never the shown clusters
    assert f"top {F.MAX_CLUSTERS} of 20 themes shown" in c["caption"]


def test_a_qa_list_within_the_cluster_cap_does_not_claim_a_cap():
    c = _cats(F.build(OPS30, LESSONS, GATE, RUNS))["qa"]
    assert "themes shown" not in c["caption"]


def test_a_revert_member_links_to_its_commit():
    # The row shape {sha, message, at} is ASSUMED from scripts/collect_lessons.py: the committed
    # lessons.json holds no revert row, so this pins the assumption, not an observed file.
    def member(row):
        doc = {"errors": {"qa_fail": [], "verify_production_failed": [], "reverts": [row]}}
        cl = _cats(F.build(OPS30, doc, GATE, RUNS))["regression"]["clusters"][1]
        assert cl["key"] == "reverts"
        return cl["members"][0]
    m = member({"sha": "abcdef1", "message": "revert x", "at": "2026-12-01T00:00:00Z"})
    assert m["url"] == f"{PREFIX}commit/abcdef1" and m["label"] == "abcdef1 revert x"
    assert member({"sha": "../../x", "message": "revert x"})["url"] is None


def test_reverts_are_newest_first_and_capped_before_they_are_built():
    rv = [{"sha": f"{i:07x}", "message": f"m{i}", "at": f"2026-11-{i % 28 + 1:02d}T00:00:00Z"}
          for i in range(40)]
    doc = {"errors": {"qa_fail": [], "verify_production_failed": [], "reverts": rv}}
    c = _cats(F.build(OPS30, doc, GATE, RUNS))["regression"]
    cl = c["clusters"][1]
    assert c["total"] == 40 and cl["n"] == 40 and len(cl["members"]) == F.MAX_MEMBERS
    ats = [m["at"] for m in cl["members"]]
    assert ats == sorted(ats, reverse=True)
    assert cl["note"] == f"newest {F.MAX_MEMBERS} of 40 shown"


def test_gate_rows_are_built_only_up_to_the_cap_but_counted_in_full():
    by_test = [{"test": f"tests/t.py::t{i}", "prs": [i + 1]} for i in range(60)]
    g = F.build(OPS30, LESSONS, dict(GATE, red_prs=[1], by_test=by_test), RUNS)["gate"]
    assert len(g["rows"]) == F.MAX_GATE_ROWS == 10
    assert g["text"] == "60 failing tests across 1 red PR; 50 more not shown"
    # a nameless row is not a failing test and is not counted
    by_test.insert(0, {"test": "", "prs": [1]})
    g = F.build(OPS30, LESSONS, dict(GATE, red_prs=[1], by_test=by_test), RUNS)["gate"]
    assert g["text"].startswith("60 failing tests") and g["rows"][0]["test"] == "tests/t.py::t0"


def test_the_failing_test_line_is_singular_for_one_and_plural_otherwise():
    one = dict(GATE, red_prs=[1], by_test=[{"test": "tests/t.py::t0", "prs": [1]}])
    assert F.build(OPS30, LESSONS, one, RUNS)["gate"]["text"] == "1 failing test across 1 red PR"
    two = dict(GATE, red_prs=[1, 2], by_test=[{"test": "tests/t.py::t0", "prs": [1, 2]},
                                              {"test": "tests/t.py::t1", "prs": [2]}])
    assert F.build(OPS30, LESSONS, two, RUNS)["gate"]["text"] == "2 failing tests across 2 red PRs"


def test_the_red_unnamed_line_is_singular_for_one_open_pr():
    tail = "red; no failing test name was read from the logs"
    for red, want in (([7], f"1 open PR {tail}"), ([7, 9], f"2 open PRs {tail}")):
        g = F.build(OPS30, LESSONS, dict(GATE, red_prs=red), RUNS)["gate"]
        assert g["state"] == "red_unnamed" and g["text"] == want


# ------------------------------------------------ the gate's summary and caps (#2012)

@pytest.mark.parametrize("red,opened,want", [
    ([1], 1, "1 red of 1 open PR"), ([], 1, "0 red of 1 open PR"),
    ([1, 2, 3], 59, "3 red of 59 open PRs"), ([], 0, "0 red of 0 open PRs"),
    ([], 2, "0 red of 2 open PRs"), ([1], None, ""), ([1], True, ""), ([1], -1, ""),
    ([1], "5", "")])
def test_the_gate_summary_is_one_sentence_with_the_right_plural_or_empty(red, opened, want):
    doc = dict(GATE, red_prs=red, open_prs=opened)
    assert F.build(OPS30, LESSONS, doc, RUNS)["gate"]["summary"] == want


@pytest.mark.parametrize("doc", [None, "x", [], {}, {"red_prs": 1}, dict(GATE, fetch_failed=None)])
def test_an_unreadable_gate_has_an_empty_summary_never_a_zero(doc):
    g = F.build(OPS30, LESSONS, doc, RUNS)["gate"]
    assert g["state"] == "unavailable" and g["summary"] == ""


def test_the_gate_caption_says_a_snapshot_and_names_no_window_length():
    for doc in (GATE, None, dict(GATE, fetch_failed=3)):
        cap = F.build(OPS30, LESSONS, doc, RUNS)["gate"]["caption"]
        assert cap == "open PRs now, a snapshot and not a window" and "30" not in cap


def test_a_gate_rows_pr_links_are_capped_and_the_rest_counted():
    prs = list(range(1, 60))          # 59 open PRs red on one test
    doc = dict(GATE, open_prs=59, red_prs=prs, by_test=[
        {"test": "tests/t.py::big", "prs": prs[::-1] + prs},
        {"test": "tests/t.py::few", "prs": [3, 4]},
        {"test": "tests/t.py::exact", "prs": prs[:F.MAX_GATE_PRS]}])
    rows = F.build(OPS30, LESSONS, doc, RUNS)["gate"]["rows"]
    assert F.MAX_GATE_PRS == 25
    big, few, exact = rows
    assert [p["n"] for p in big["prs"]] == list(range(1, 26)) and big["more"] == 59 - 25
    assert few["more"] == 0 and len(few["prs"]) == 2
    assert exact["more"] == 0 and len(exact["prs"]) == 25
    assert all(p["url"] == f"{PREFIX}pull/{p['n']}" for r in rows for p in r["prs"])


def test_a_runaway_pr_list_returns_a_bounded_row():
    doc = dict(GATE, red_prs=[1], by_test=[{"test": "t", "prs": list(range(1, 200_001))}])
    g = F.build(OPS30, LESSONS, doc, RUNS)["gate"]
    assert len(g["rows"][0]["prs"]) == F.MAX_GATE_PRS and g["rows"][0]["more"] == 200_000 - 25


# ------------------------------------------- the window follows ?window= (#1889)

from datetime import datetime, timedelta, timezone  # noqa: E402

END = datetime(2026, 12, 16, 0, 0, tzinfo=timezone.utc)
STAMP = "2026-12-16T00:00:00Z"


def _at(hours_before):
    return (END - timedelta(hours=hours_before)).strftime("%Y-%m-%dT%H:%M:%SZ")


def _doc(qa=(), vp=(), rv=(), stamp=STAMP, **extra):
    d = {"window_days": 30, "errors": {"qa_fail": list(qa), "verify_production_failed": list(vp),
                                       "reverts": list(rv)}}
    if stamp is not None:
        d["generated_at"] = stamp
    d.update(extra)
    return d


def _qa_row(n, hours, themes=("regression",)):
    return {"number": n, "at": _at(hours), "themes": list(themes), "summary": f"s{n}"}


def _ops(days):
    return {"app": dict(APP30, days=days), "app_days": days}


def _at_window(days, doc=None, runs=RUNS):
    return _cats(F.build(_ops(days), doc if doc is not None else _doc(), GATE, runs))


# One pinned fixture, rows at known offsets from generated_at: 6 h and 168 h (exactly 7 days)
# and 200 h are inside the 30 days; 24 h is exactly the 1-day cutoff.
PINNED_QA = [_qa_row(1, 6), _qa_row(2, 24), _qa_row(3, 168), _qa_row(4, 168.01 * 1),
             _qa_row(5, 200), _qa_row(6, 700)]


def test_qa_follows_the_window_and_a_row_exactly_at_the_cutoff_counts():
    doc = _doc(qa=PINNED_QA)
    assert _at_window(1, doc)["qa"]["total"] == 2           # 6 h and exactly 24 h
    assert _at_window(7, doc)["qa"]["total"] == 3           # + exactly 168 h; 168.01 h is out
    assert _at_window(30, doc)["qa"]["total"] == 6          # every row, even 700 h (> 28 days)
    assert [_at_window(d, doc)["qa"]["window_text"] for d in (1, 7, 30)] == [
        "last 1 day", "last 7 days", "last 30 days"]


def test_a_row_newer_than_the_stamp_is_kept():
    doc = _doc(qa=[_qa_row(1, -5)])                          # 5 h AFTER generated_at: no upper bound
    assert _at_window(1, doc)["qa"]["total"] == 1


def test_regression_filters_each_list_and_totals_their_sum():
    vp = [{"run": 1, "at": _at(5), "sha": "abcdef1"}, {"run": 2, "at": _at(168), "sha": "abcdef2"},
          {"run": 3, "at": _at(400), "sha": "abcdef3"}]
    rv = [{"sha": "abcdef4", "message": "r", "at": _at(30)}, {"sha": "abcdef5", "message": "r",
                                                                "at": _at(900)}]
    doc = _doc(vp=vp, rv=rv)
    for days, want_vp, want_rv in ((1, 1, 0), (7, 2, 1), (30, 3, 2)):
        c = _at_window(days, doc)["regression"]
        assert {cl["key"]: cl["n"] for cl in c["clusters"]} == {"verify-production": want_vp,
                                                                "reverts": want_rv}, days
        assert c["total"] == want_vp + want_rv and c["window_text"] == F._window_label(days)


def test_workflow_total_follows_the_window_against_an_independent_recompute():
    for days in (1, 7):
        want = sum(w["counts"][str(days)]["failure"] for n, w in RUNS["workflows"].items()
                   if not n.startswith("zz-probe-"))
        c = _at_window(days)["workflow"]
        assert c["total"] == want and c["window_text"] == F._window_label(days)
        assert sum(m["n"] for m in c["clusters"][0]["members"]) == want
        assert c["link"] == f"?tab=workflows&window={days}"
    assert _at_window(1)["workflow"]["total"] != _at_window(7)["workflow"]["total"]


def test_a_workflow_without_the_selected_window_is_not_read_never_zero():
    runs = {"ok": True, "workflows": {"a.yml": {"counts": {"7": {"failure": 4}, "30": {"failure": 9}}},
                                      "b.yml": {"counts": {"30": {"failure": 9}}}}}
    c = _at_window(7, runs=runs)["workflow"]
    assert c["total"] == 4 and c["not_read"] == ["b.yml"] and "not counted as 0" in c["reason"]
    only30 = {"ok": True, "workflows": {"b.yml": {"counts": {"30": {"failure": 9}}}}}
    c = _at_window(7, runs=only30)["workflow"]
    assert c["state"] == "unavailable" and c["total"] is None
    assert "7-day count" in c["reason"] and c["window_text"] == "last 7 days"


def test_recurring_is_two_rows_inside_the_selected_window():
    rows = [_qa_row(1, 10, ["tests"]), _qa_row(2, 20, ["tests"]),       # twice inside 7 days
            _qa_row(3, 10, ["security"]), _qa_row(4, 400, ["security"])]  # twice over 30, once in 7
    doc = _doc(qa=rows)
    rec7 = {cl["key"] for cl in _at_window(7, doc)["qa"]["clusters"] if cl["recurring"]}
    rec30 = {cl["key"] for cl in _at_window(30, doc)["qa"]["clusters"] if cl["recurring"]}
    assert rec7 == {"tests"} and rec30 == {"tests", "security"}
    assert F.REPEAT_AT == 2


def test_at_30_days_recurring_equals_the_collectors_repeated_themes():
    # Drift guard on the LIVE file: REPEAT_AT here mirrors scripts/collect_lessons.py.
    c = _cats(F.build(OPS30, LESSONS, GATE, RUNS))["qa"]
    assert {cl["key"] for cl in c["clusters"] if cl["recurring"]} == set(LESSONS["repeated_themes"])


def test_the_repeat_threshold_matches_the_collector():
    import re
    src = (ROOT / "scripts" / "collect_lessons.py").read_text()
    assert int(re.search(r"^REPEAT_AT = (\d+)", src, re.M).group(1)) == F.REPEAT_AT


@pytest.mark.parametrize("ops", [
    {"app": dict(APP30, day="2026-12-10", days=1), "app_days": 1},
    {"app": dict(APP30, day="2026-12-10", days=30), "app_days": 30}])
def test_a_picked_day_falls_back_to_seven_days_with_a_note(ops):
    d = F.build(ops, _doc(qa=PINNED_QA), GATE, RUNS)
    cats = _cats(d)
    assert d["window"]["days"] == 7 and d["window"]["label"] == "last 7 days"
    assert "picked day does not apply" in d["window"]["note"]
    assert [cats[k]["window_text"] for k in ("qa", "regression", "workflow")] == ["last 7 days"] * 3
    assert cats["qa"]["total"] == 3 and cats["workflow"]["link"] == "?tab=workflows&window=7"


def test_no_note_without_a_picked_day():
    assert F.build(_ops(7), _doc(), GATE, RUNS)["window"]["note"] == ""


@pytest.mark.parametrize("stamp", [None, "", "x", "2026-12-16", 12345, "9" * 5000])
def test_an_unreadable_stamp_at_a_short_window_is_unavailable_never_zero(stamp):
    doc = _doc(qa=PINNED_QA, vp=[{"run": 1, "at": _at(1), "sha": "abcdef1"}], stamp=stamp)
    for days in (1, 7):
        cats = _at_window(days, doc)
        for k in ("qa", "regression"):
            assert cats[k]["state"] == "unavailable" and cats[k]["total"] is None, (k, days)
            assert "generated_at" in cats[k]["reason"] and cats[k]["window_text"].startswith("last")
        assert cats["workflow"]["state"] == "ok"           # the workflow file carries its own counts
    # at 30 days no stamp is needed: every row counts
    cats = _at_window(30, doc)
    assert cats["qa"]["total"] == 6 and cats["regression"]["total"] == 1


def test_a_row_with_no_readable_time_is_left_out_and_counted_at_a_short_window():
    rows = PINNED_QA[:1] + [{"number": 90, "themes": []}, {"number": 91, "at": 5, "themes": []},
                            {"number": 92, "at": "yesterday"}, {"number": 93, "at": None}]
    doc = _doc(qa=rows, rv=[{"sha": "abcdef4", "message": "r"}])
    c = _at_window(7, doc)["qa"]
    assert c["total"] == 1 and "4 row(s) with no readable time left out" in c["reason"]
    r = _at_window(7, doc)["regression"]
    assert r["total"] == 0 and "1 row(s) with no readable time left out" in r["reason"]
    c30 = _at_window(30, doc)["qa"]
    assert c30["total"] == 5 and "no readable time" not in c30["reason"]


def test_window_text_reads_one_day_seven_days_thirty_days():
    for days, text in ((1, "last 1 day"), (7, "last 7 days"), (30, "last 30 days")):
        d = F.build(_ops(days), LESSONS, GATE, RUNS)
        cats = _cats(d)
        assert [cats[k]["window_text"] for k in ("qa", "regression", "workflow")] == [text] * 3
        assert d["window"]["days"] == days and d["window"]["label"] == text


def test_the_lessons_own_window_days_no_longer_changes_the_label():
    assert _at_window(30, _doc(window_days=14))["qa"]["window_text"] == "last 30 days"


def test_the_window_dict_is_keyed_in_the_normal_and_the_blank_path(monkeypatch):
    assert set(F.build(OPS30, LESSONS, GATE, RUNS)["window"]) == {"days", "label", "as_of", "note"}
    monkeypatch.setattr(F, "_ist", lambda v: 1 / 0)
    d = F.build(OPS30, LESSONS, GATE, RUNS)
    assert set(d["window"]) == {"days", "label", "as_of", "note"}
    assert d["window"]["days"] == 7 and d["window"]["label"] == "last 7 days"


@pytest.mark.parametrize("at", [5, None, "x", "9" * 100000, [1], {"a": 1}, True, 1.5, "",
                                "2026-13-45T99:99:99Z"])
def test_a_hostile_at_never_raises_at_any_window(at):
    row = {"number": 1, "at": at, "themes": ["ok"], "sha": "abcdef1", "run": 3, "message": "m"}
    doc = _doc(qa=[row], vp=[row], rv=[row])
    for days in (1, 7, 30):
        cats = _at_window(days, doc)
        assert cats["qa"]["state"] == "ok" and cats["regression"]["state"] == "ok"


# ------------------------------------------------- bar widths (#1133 slice 6b, step 1)

def _runs_with(*totals):
    return {"ok": True, "workflows": {f"w{i}.yml": {"counts": {"30": {"failure": n}}}
                                      for i, n in enumerate(totals)}}


def _bars(d):
    return {c["key"]: c["bar_w"] for c in d["categories"]}


def test_bar_widths_share_one_scale_and_the_largest_is_100():
    # qa 0 rows -> 0; regression 5 (5 verify-production, no reverts); workflow 395 -> 100
    doc = {"errors": {"qa_fail": [], "reverts": [],
                      "verify_production_failed": [{"run": i + 1, "at": "2026-12-01T00:00:00Z"}
                                                   for i in range(5)]}}
    d = F.build(OPS30, doc, GATE, _runs_with(395))
    b = _bars(d)
    assert b["workflow"] == 100 and b["regression"] == 1 and b["qa"] == 0
    assert b["app"] == round(100 * 12 / 395)
    assert b["regression"] == max(1, round(100 * 5 / 395))
    assert 0 <= min(b.values()) and max(b.values()) <= 100
    assert all(type(v) is int for v in b.values())


def test_the_largest_ok_category_is_always_100_whichever_it_is():
    d = F.build(OPS30, LESSONS, GATE, _runs_with(1))
    tops = [c for c in d["categories"] if c["state"] == "ok"
            and c["total"] == max(x["total"] for x in d["categories"] if x["state"] == "ok")]
    assert tops and all(c["bar_w"] == 100 for c in tops)


def test_a_nonzero_total_is_never_a_zero_width_bar():
    # 1 failed run against 5000: 100 * 1 / 5000 rounds to 0, and must still be seen
    d = F.build(OPS30, {"errors": {"qa_fail": [], "reverts": [{"sha": "abcdef1", "message": "r"}],
                                   "verify_production_failed": []}}, GATE, _runs_with(5000))
    assert _cats(d)["regression"]["total"] == 1
    assert _bars(d)["regression"] == 1


def test_395_20_5_scale_to_100_5_1():
    d = F.build({"app": dict(APP30, errors=20), "app_days": 30},
                {"errors": {"qa_fail": [], "reverts": [],
                            "verify_production_failed": [{"run": i + 1} for i in range(5)]}},
                GATE, _runs_with(395))
    b = _bars(d)
    assert (b["workflow"], b["app"], b["regression"]) == (100, 5, 1)


def test_a_zero_total_is_an_empty_bar_not_a_missing_one():
    d = F.build(OPS30, {"errors": {"qa_fail": [], "reverts": [], "verify_production_failed": []}},
                GATE, {"ok": True, "workflows": {"a.yml": {"counts": {"30": {"failure": 0}}}}})
    assert _cats(d)["qa"]["total"] == 0 and _cats(d)["workflow"]["total"] == 0
    assert _bars(d)["qa"] == 0 and _bars(d)["workflow"] == 0
    # every ok total 0 (top is 0): no division by zero, still a 0 and never None
    d = F.build({"app": dict(APP30, errors=0, sources=[]), "app_days": 30},
                {"errors": {"qa_fail": [], "reverts": [], "verify_production_failed": []}},
                GATE, {"ok": True, "workflows": {"a.yml": {"counts": {"30": {"failure": 0}}}}})
    assert set(_bars(d).values()) == {0}


def test_only_ok_categories_carry_a_bar():
    # default 7-day window: the app row is not charted, and an unreadable file is unavailable
    d = F.build({"app": dict(APP30, days=7), "app_days": 7}, None, GATE, RUNS)
    cats = _cats(d)
    assert cats["app"]["state"] == "not_charted_at_this_window" and cats["app"]["bar_w"] is None
    assert cats["qa"]["state"] == "unavailable" and cats["qa"]["bar_w"] is None
    assert cats["regression"]["bar_w"] is None
    assert cats["workflow"]["state"] == "ok" and cats["workflow"]["bar_w"] == 100


@pytest.mark.parametrize("args", [(None, None, None, None), ([1], [1], [1], [1]),
                                  ({}, {}, {}, {}), ("x", 5, True, 1.5)])
def test_bar_w_is_present_in_every_state_and_none_when_nothing_is_read(args):
    d = F.build(*args)
    assert all("bar_w" in c and c["bar_w"] is None for c in d["categories"])


def test_bar_w_is_keyed_in_the_raised_category_and_last_resort_paths(monkeypatch):
    monkeypatch.setattr(F, "_qa", lambda *a, **k: 1 / 0)
    d = F.build(OPS30, LESSONS, GATE, RUNS)
    assert _cats(d)["qa"]["bar_w"] is None and _cats(d)["workflow"]["bar_w"] == 100
    monkeypatch.setattr(F, "_ist", lambda v: 1 / 0)
    d = F.build(OPS30, LESSONS, GATE, RUNS)
    assert all("bar_w" in c and c["bar_w"] is None for c in d["categories"])


def test_a_bool_or_non_int_total_never_sets_the_scale_or_gets_a_bar():
    cats = [F._cat("a", "A", "ok", total=True), F._cat("b", "B", "ok", total=4),
            F._cat("c", "C", "ok", total="9"), F._cat("d", "D", "ok", total=None),
            F._cat("e", "E", "unavailable", total=7)]
    F._set_bar_widths(cats)
    assert [c["bar_w"] for c in cats] == [None, 100, None, None, None]
