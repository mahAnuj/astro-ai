"""The Analytics tab's sub-tabs (#1133 slice 7a, step 1): `ops_analytics.build`.

Pure, so these call it directly. The verdict counts and the 7-day click total are recomputed here
from the raw committed files with their own code, never from `build`'s output, so a change in the
module cannot make the check agree with itself. Hostile and degraded inputs use small hand-written
fixtures. The route half is `tests/test_ops_analytics_route.py`.
"""
from __future__ import annotations

import json
import time
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

import pytest

from astro_ai import ops_analytics as A, ops_data, ops_trends

ROOT = Path(__file__).resolve().parent.parent
M = ROOT / "measurements"
LESSONS = json.loads((M / "lessons.json").read_text())
GSC = json.loads((M / "gsc-daily.json").read_text())
PREFIX = f"https://github.com/{ops_data.GH_REPO}/issues/"
LINKS = [{"key": "analytics", "label": "Analytics", "href": "?tab=analytics&window=7",
          "current": True}]
KEYS = ["sub", "sub_links", "organic", "impact", "cost"]
CAUSAL = ("caused", "because of", "due to", "drove", "boosted", "lifted", "result of")


def _ops(rows=None, dropped=0, days=7, day=""):
    return {"traffic": {"gsc_rows": rows if rows is not None else GSC["rows"],
                        "gsc_dropped": dropped},
            "app": {"day": day}, "app_days": days}


def _clicks(start="2026-12-01", n=20, v=10):
    d0 = date.fromisoformat(start)
    return [{"date": (d0 + timedelta(days=i)).isoformat(), "clicks": v} for i in range(n)]


def _row(n, verdict="HIT", at="2026-12-10T04:39:30Z", url="", headline="h"):
    return {"number": n, "verdict": verdict, "headline": headline, "at": at,
            "url": url or f"{PREFIX}{n}#issuecomment-{n}"}


def _doc(rows, **kw):
    return {"generated_at": "2026-12-20T00:19:33Z", "window_days": 30, "outcomes": rows, **kw}


def _strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            yield from _strings(k)
            yield from _strings(v)
    elif isinstance(x, (list, tuple)):
        for v in x:
            yield from _strings(v)


# ------------------------------------------------------------------ sub-tab keys

@pytest.mark.parametrize("raw,want", [
    ("impact", "impact"), ("cost", "cost"), ("overview", "overview"),
    ("zzz", "overview"), ("", "overview"), ("IMPACT", "overview"), ("Impact", "overview"),
    (" impact", "overview"), (None, "overview"), (3, "overview"), (["impact"], "overview"),
    (b"impact", "overview"), ("impact\n", "overview")])
def test_pick_sub_is_membership_only_and_never_raises(raw, want):
    assert A.pick_sub(raw) == want


def test_subs_are_the_single_source_of_keys_labels_and_order():
    assert [k for k, _ in A.SUBS] == ["overview", "impact", "cost"]
    assert [lab for _, lab in A.SUBS] == ["Overview", "Impact", "Cost & Usage"]
    assert A.DEFAULT_SUB == "overview"


def test_sub_links_carry_the_window_and_mark_exactly_one_current():
    ls = A.sub_links("impact", 30, "")
    assert [l["key"] for l in ls] == ["overview", "impact", "cost"]
    assert [l["current"] for l in ls] == [False, True, False]
    assert ls[1]["href"] == "?tab=analytics&sub=impact&window=30"


def test_sub_links_carry_a_picked_day_instead_of_the_window():
    ls = A.sub_links("cost", 7, "2026-12-16")
    assert ls[2]["href"] == "?tab=analytics&sub=cost&day=2026-12-16"
    assert sum(l["current"] for l in ls) == 1


@pytest.mark.parametrize("days,day", [(True, ""), (9, ""), ("30", ""), (None, ""), (7, "<script>"),
                                      (7, "2026-13-45"), (7, 5)])
def test_sub_links_never_carry_an_unvalidated_value(days, day):
    for l in A.sub_links("impact", days, day):
        assert "<" not in l["href"] and "script" not in l["href"]
        assert l["href"].endswith("window=7")


def test_an_unknown_sub_in_build_is_the_default_and_is_never_echoed():
    d = A.build(_ops(), LINKS, "<img src=x>", LESSONS)
    assert d["sub"] == "overview"
    assert "<img" not in json.dumps(d)


# -------------------------------------------------------------------- the dict

def test_top_level_keys_and_only_the_selected_sub_is_computed():
    o = A.build(_ops(), LINKS, "overview", LESSONS)
    i = A.build(_ops(), LINKS, "impact", LESSONS)
    c = A.build(_ops(), LINKS, "cost", LESSONS)
    for d in (o, i, c):
        assert list(d) == KEYS
    assert o["organic"] is not None and o["impact"] is None
    assert i["impact"] is not None and i["organic"] is None
    assert c["organic"] is None and c["impact"] is None and c["cost"] is not None
    assert o["cost"] is None and i["cost"] is None


def test_the_overview_does_not_read_the_lessons_doc():
    class Boom(dict):
        def get(self, *a, **k):
            raise AssertionError("lessons.json read on the Overview sub-tab")
    assert A.build(_ops(), LINKS, "overview", Boom())["organic"]["state"] == "ok"


# ---------------------------------------------------------------------- organic

def test_the_headline_is_ops_trends_organic_so_the_two_screens_cannot_disagree():
    d = A.build(_ops(), LINKS, "overview", None)["organic"]
    want = ops_trends._organic(_ops(), LINKS)
    got = {k: v for k, v in d["headline"].items() if k != "as_of"}
    assert got == want
    assert d["headline"]["as_of"] == f"newest row {GSC['rows'][-1]['date']}"


def test_the_seven_day_total_equals_an_independent_sum_of_the_last_seven_rows():
    rows = sorted(GSC["rows"], key=lambda r: r["date"])
    last7 = rows[-7:]
    dates = [date.fromisoformat(r["date"]) for r in last7]
    assert dates[-1] - dates[0] == timedelta(days=6), "the committed file has a gap in its last week"
    want = sum(r["clicks"] for r in last7)
    h = A.build(_ops(), LINKS, "overview", None)["organic"]["headline"]
    assert h["state"] == "ok" and h["display"] == f"{want:,}"


def test_the_chart_series_is_the_file_rows_and_the_table_equals_it():
    d = A.build(_ops(), LINKS, "overview", None)["organic"]
    rows = sorted(GSC["rows"], key=lambda r: r["date"])
    assert [b["value"] for b in d["series"]["bands"]] == [r["clicks"] for r in rows]
    assert d["table"] == [{"date": r["date"], "clicks": r["clicks"]} for r in rows]
    assert d["gap_days"] == 0
    assert d["series_text"].startswith(f"{len(rows)} daily rows, {rows[0]['date']} to "
                                       f"{rows[-1]['date']}, 0 calendar days without a row")


def test_a_missing_day_is_a_gap_not_a_zero():
    rows = [r for r in _clicks(n=20) if r["date"] != "2026-12-10"]
    d = A.build(_ops(rows), LINKS, "overview", None)["organic"]
    assert d["gap_days"] == 1
    assert 0 not in [b["value"] for b in d["series"]["bands"]]
    assert len(d["series"]["bands"]) == 19
    assert "joins across 1 calendar day with no row" in d["series_text"]


def test_a_gap_in_the_seven_day_window_blanks_the_number_but_not_the_chart():
    rows = [r for r in _clicks(n=20) if r["date"] != "2026-12-19"]    # inside the newest 7
    d = A.build(_ops(rows), LINKS, "overview", None)["organic"]
    assert d["headline"]["state"] == "unavailable" and d["headline"]["display"] == "unavailable"
    assert d["series"]["ok"] is True and d["state"] == "ok"


def test_the_series_is_capped_at_the_newest_ninety_rows_and_says_so():
    d = A.build(_ops(_clicks(start="2026-01-01", n=200)), LINKS, "overview", None)["organic"]
    assert d["series"]["n"] == A.MAX_SERIES_DAYS == 90 and len(d["table"]) == 90
    assert d["table"][-1]["date"] == "2026-07-19"
    assert "newest 90 of 200 rows shown" in d["series_text"]


def test_the_series_drops_bool_nan_bad_date_and_duplicated_rows():
    rows = _clicks(n=10) + [
        {"date": "2026-12-11", "clicks": True}, {"date": "2026-12-12", "clicks": float("nan")},
        {"date": "not-a-date", "clicks": 5}, {"date": "2026-12-01", "clicks": 99}, "junk", None,
        {"clicks": 4}]
    d = A.build(_ops([r for r in rows if isinstance(r, dict)], dropped=2), LINKS, "overview", None)
    o = d["organic"]
    dates = [r["date"] for r in o["table"]]
    assert "2026-12-01" not in dates                  # appeared twice: dropped whole
    assert "not-a-date" not in dates and "2026-12-11" not in dates and "2026-12-12" not in dates
    assert "row(s) skipped" in o["series_text"]


@pytest.mark.parametrize("ops", [None, {}, {"traffic": None}, {"traffic": {"gsc_rows": None}},
                                 {"traffic": {"gsc_rows": []}}, {"traffic": "x"}, 5, "x", []])
def test_no_gsc_rows_is_unavailable_and_never_zero(ops):
    d = A.build(ops, LINKS, "overview", None)["organic"]
    assert d["state"] == "unavailable" and d["reason"]
    assert d["headline"]["display"] == "unavailable" and d["series"] == {"ok": False}
    assert d["table"] == [] and d["gap_days"] == 0


# ----------------------------------------------------------------------- impact

def test_the_counts_equal_an_independent_recount_of_the_committed_rows():
    want = Counter(o["verdict"] if o["verdict"] in dict(A.VERDICTS) else "OTHER"
                   for o in LESSONS["outcomes"])
    d = A.build(_ops(), LINKS, "impact", LESSONS)["impact"]
    assert d["state"] == "ok" and d["n"] == len(LESSONS["outcomes"]) > 0
    assert {c["key"]: c["n"] for c in d["counts"]} == {k: want.get(k, 0) for k, _ in A.VERDICTS}
    assert sum(c["n"] for c in d["counts"]) == d["n"]
    # the file's own second copy of the same figures agrees with the rows. The file keeps the
    # collector's raw words (MET, MET_QUALIFIED ...), so fold them by the page's vocabulary rule
    # before comparing; the fold SUMS into OTHER (a dict comprehension would overwrite).
    folded = Counter()
    for k, v in LESSONS["outcome_counts"].items():
        folded[k if k in dict(A.VERDICTS) else "OTHER"] += v
    assert dict(folded) == dict(want)


def test_the_counts_come_from_the_rows_not_the_files_second_copy():
    doc = _doc([_row(1, "HIT"), _row(2, "MISS")], outcome_counts={"HIT": 99, "OTHER": 7})
    d = A.build(_ops(), LINKS, "impact", doc)["impact"]
    assert {c["key"]: c["n"] for c in d["counts"]}["HIT"] == 1
    assert {c["key"]: c["n"] for c in d["counts"]}["OTHER"] == 0 and d["n"] == 2


def test_the_chip_order_is_fixed_and_includes_every_word():
    d = A.build(_ops(), LINKS, "impact", _doc([]))["impact"]
    assert [c["key"] for c in d["counts"]] == [
        "HIT", "PARTIAL", "MISS", "INCONCLUSIVE", "PENDING", "UNSCOREABLE", "PROVISIONAL", "OTHER"]
    assert all(c["label"] and c["n"] == 0 for c in d["counts"])


def test_an_unknown_verdict_counts_as_other_and_is_never_shown_as_typed():
    d = A.build(_ops(), LINKS, "impact", _doc([_row(1, "MET"), _row(2, "<b>x</b>"), _row(3, "HIT")]))["impact"]
    by = {c["key"]: c["n"] for c in d["counts"]}
    assert by["OTHER"] == 2 and by["HIT"] == 1
    assert {r["verdict"] for r in d["rows"]} == {"OTHER", "HIT"}
    assert "<b>" not in json.dumps(d) and "MET" not in {r["verdict"] for r in d["rows"]}


def test_there_is_no_percentage_and_no_rate():
    d = A.build(_ops(), LINKS, "impact", LESSONS)["impact"]
    for s in _strings(d):
        assert "%" not in s and "rate" not in s.lower().split(), s


@pytest.mark.parametrize("doc", [None, {}, [], "x", 5, {"outcomes": None}, {"outcomes": "x"},
                                 {"outcomes": {"a": 1}}, {"outcomes": 0}])
def test_an_unreadable_file_is_unavailable_with_no_count_at_all(doc):
    d = A.build(_ops(), LINKS, "impact", doc)["impact"]
    assert d["state"] == "unavailable" and "lessons.json" in d["reason"]
    assert d["n"] is None and d["counts"] == [] and d["rows"] == []
    assert d["n_text"] == "unavailable"


def test_an_empty_list_is_a_real_empty_not_unavailable():
    d = A.build(_ops(), LINKS, "impact", _doc([]))["impact"]
    assert d["state"] == "ok" and d["n"] == 0 and d["rows"] == [] and d["more"] == 0
    assert d["n_text"] == "no analyst verdicts in the last 30 days"


def test_rows_are_newest_first_and_linked_to_their_own_comment():
    rows = [_row(1, at="2026-12-01T00:00:00Z"), _row(2, at="2026-12-09T00:00:00Z"),
            _row(3, at="2026-12-05T00:00:00Z", headline="x" * 500)]
    d = A.build(_ops(), LINKS, "impact", _doc(rows))["impact"]
    assert [r["number"] for r in d["rows"]] == [2, 3, 1]
    r = d["rows"][0]
    assert r["issue_url"] == f"{PREFIX}2" and r["href"] == f"{PREFIX}2#issuecomment-2"
    assert r["at_ist"] == "2026-12-09 05:30 IST"
    assert len(d["rows"][1]["headline"]) <= 160


@pytest.mark.parametrize("url", [
    f"{PREFIX}999#issuecomment-1",                  # another issue's comment
    "javascript:alert(1)", "https://evil.example/x#issuecomment-1",
    f"{PREFIX}1#issuecomment-", f"{PREFIX}1", "", None, 5])
def test_a_comment_url_for_another_issue_or_off_site_gets_no_link(url):
    r = _row(1)
    r["url"] = url
    d = A.build(_ops(), LINKS, "impact", _doc([r]))["impact"]
    assert d["rows"][0]["href"] == "" and d["rows"][0]["number"] == 1


def test_the_row_cap_applies_after_the_sort_and_the_total_stays_the_full_count():
    rows = [_row(i, at=f"2026-12-{(i % 28) + 1:02d}T00:00:00Z") for i in range(1, 61)]
    d = A.build(_ops(), LINKS, "impact", _doc(rows))["impact"]
    assert d["n"] == 60 and d["shown"] == len(d["rows"]) == A.MAX_ROWS == 25 and d["more"] == 35
    ats = [r["at_ist"] for r in d["rows"]]
    assert ats == sorted(ats, reverse=True)
    assert sum(c["n"] for c in d["counts"]) == 60


@pytest.mark.parametrize("wd,label,want_days", [
    (30, "last 30 days", 30), (7, "last 7 days", 7), (1, "last 1 day", 1),
    (None, "window unreadable", None), (0, "window unreadable", None),
    (-3, "window unreadable", None), (True, "window unreadable", None),
    ("30", "window unreadable", None), (2.5, "window unreadable", None)])
def test_the_window_is_the_files_own_and_never_a_hard_coded_30(wd, label, want_days):
    d = A.build(_ops(), LINKS, "impact", _doc([_row(1)], window_days=wd))["impact"]
    assert d["window"]["label"] == label and d["window"]["days"] == want_days
    if want_days != 30:
        assert "30" not in d["n_text"]


def test_as_of_is_the_files_generation_time_in_ist_or_unavailable():
    assert A.build(_ops(), LINKS, "impact", _doc([]))["impact"]["window"]["as_of"] == "2026-12-20 05:49 IST"
    d = A.build(_ops(), LINKS, "impact", _doc([], generated_at="nope"))["impact"]
    assert d["window"]["as_of"] == "unavailable"


def test_duplicate_numbers_bad_numbers_and_non_rows_are_skipped_and_counted():
    rows = [_row(1), _row(1, "MISS"), _row(2), _row(0), _row(-4), _row(True), _row("7"),
            {"verdict": "HIT"}, {"number": 9, "verdict": 5}, "junk", None, 3]
    d = A.build(_ops(), LINKS, "impact", _doc(rows))["impact"]
    assert d["n"] == 1 and d["rows"][0]["number"] == 2
    assert "skipped" in d["n_text"]


def test_confidence_is_stated_as_not_collected_and_no_causal_word_is_in_the_dict():
    for sub, key, doc in (("impact", "impact", LESSONS), ("overview", "organic", None)):
        d = A.build(_ops(), LINKS, sub, doc)
        for s in _strings(d):
            low = s.lower()
            assert not any(w in low for w in CAUSAL), s
    imp = A.build(_ops(), LINKS, "impact", LESSONS)["impact"]
    assert imp["confidence"] == {"state": "unavailable", "text": "Confidence level: not collected "
                                 "(lessons.json carries none)"}
    assert "not a measured effect" in imp["caption"] and "other wording" in imp["other_note"]
    assert imp["source"] == "measurements/lessons.json (outcomes)"


def test_a_hundred_thousand_rows_build_quickly_and_return_a_bounded_dict():
    rows = [_row(i, ["HIT", "MISS", "WEIRD"][i % 3], at=f"2026-12-{(i % 28) + 1:02d}T00:00:00Z")
            for i in range(1, 100_001)]
    t = time.perf_counter()
    d = A.build(_ops(), LINKS, "impact", _doc(rows))["impact"]
    assert time.perf_counter() - t < 1.0
    assert d["n"] == 100_000 and len(d["rows"]) == 25 and d["more"] == 99_975


def test_hostile_strings_stay_text():
    r = _row(1, headline="<script>alert(1)</script>\x00\n x")
    d = A.build(_ops(), LINKS, "impact", _doc([r]))["impact"]
    h = d["rows"][0]["headline"]
    assert "\x00" not in h and "\n" not in h          # trimmed single-line text, autoescaped by Jinja


GARBAGE = [None, 0, "", "x", [], {}, [1], [None], {"outcomes": 1}, {"traffic": 1},
           {"traffic": {"gsc_rows": [None, 1, "x", {"date": 5}]}, "app": 3, "app_days": "x"},
           {"traffic": {"gsc_rows": [{"date": "2026-12-01", "clicks": 1e999}]}},
           {"app": {"day": ["x"]}}, {"app_days": True}, {"outcomes": [{}, {"number": 1}]},
           {"outcomes": [{"number": 1, "verdict": "HIT", "at": 5, "url": []}], "window_days": []},
           {"outcomes": [{"number": 10**30, "verdict": "HIT", "headline": 7}]},
           {"outcomes": [[]], "generated_at": 5}, {"outcomes": [{"number": 1, "verdict": "HIT",
            "at": "2026-12-01T00:00:00Z", "url": "‮"}]}, 3.5, True, b"x", ("a",),
           {"traffic": {"gsc_rows": [{"date": "2026-12-01", "clicks": -5}]}},
           {"traffic": {"gsc_rows": [], "gsc_dropped": "x"}}, {"traffic": {"gsc_dropped": 10**9}}]


@pytest.mark.parametrize("sub", ["overview", "impact", "cost", "zzz", None])
@pytest.mark.parametrize("g", range(len(GARBAGE)))
def test_garbage_in_every_slot_never_raises_and_is_fully_keyed(g, sub):
    v = GARBAGE[g]
    for ops, doc in ((v, v), (_ops(), v), (v, LESSONS)):
        d = A.build(ops, v if isinstance(v, list) else LINKS, sub, doc)
        assert list(d) == KEYS and len(d["sub_links"]) == 3
        json.dumps(d)       # the dict is plain data


def test_the_last_resort_returns_the_fully_keyed_blank():
    class Hostile(dict):
        def get(self, *a, **k):
            raise RuntimeError("x")
    for sub, key in (("impact", "impact"), ("overview", "organic"), ("cost", None)):
        d = A.build(Hostile(), LINKS, sub, LESSONS)
        assert list(d) == KEYS and d["sub"] == sub and len(d["sub_links"]) == 3
        assert d[key]["state"] == "unavailable" if key else d["organic"] is None


def test_each_view_fails_on_its_own(monkeypatch):
    def boom(*a, **k):
        raise RuntimeError("x")
    monkeypatch.setattr(A, "_organic_view", boom)
    d = A.build(_ops(), LINKS, "overview", None)
    assert d["organic"]["state"] == "unavailable" and len(d["sub_links"]) == 3
    monkeypatch.setattr(A, "_impact_view", boom)
    assert A.build(_ops(), LINKS, "impact", LESSONS)["impact"]["state"] == "unavailable"
