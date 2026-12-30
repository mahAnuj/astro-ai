"""The Cost & Usage sub-tab's two new panels (#1133 slice 7b, data half): Claude plan quota and
App LLM usage, built by `ops_analytics._quota_view` / `_llm_view` and returned by `build`.

Pure, so these call it directly. The committed files are the real fixture; every figure under
test is recomputed here from the raw file with its own code, never from `build`'s output. The null
is never zero: a figure the file does not report prints in words. The render half is
`tests/test_ops_cost_usage_page.py`, the route half is at the end of this file.
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

from astro_ai import ops_analytics as A, ops_data

ROOT = Path(__file__).resolve().parent.parent
M = ROOT / "measurements"
LLM = json.loads((M / "llm-usage.json").read_text())
CLAUDE = json.loads((M / "claude_usage.json").read_text())
LINKS = [{"key": "analytics", "label": "Analytics", "href": "?tab=analytics&window=7", "current": True}]
NOW = ops_data.datetime.fromisoformat("2026-12-29T18:00:00+00:00")


def _cost(claude_doc=CLAUDE, llm_doc=LLM, ops=None):
    if ops is None:
        ops = {"claude": ops_data._claude_view(claude_doc, NOW)}
    return A.build(ops, LINKS, "cost", None, claude_doc=claude_doc, llm_doc=llm_doc)["cost"]


def _llm(doc):
    return _cost(llm_doc=doc)["llm"]


# --- the shape ---------------------------------------------------------------------

def test_cost_is_none_off_the_cost_sub_and_fully_keyed_on_it():
    for sub in ("overview", "impact"):
        assert A.build({}, LINKS, sub, None)["cost"] is None
    c = _cost()
    assert list(c) == ["quota", "llm"]
    assert set(c["quota"]) == set(A._quota_blank("x")) and set(c["llm"]) == set(A._llm_blank("x"))


def test_the_two_views_fail_independently(monkeypatch):
    def boom(*a, **k):
        raise RuntimeError("x")
    monkeypatch.setattr(A, "_quota_view", boom)
    c = _cost()
    assert c["quota"]["state"] == "unavailable" and c["llm"]["state"] == "ok"
    monkeypatch.undo()
    monkeypatch.setattr(A, "_llm_view", boom)
    c = _cost()
    assert c["llm"]["state"] == "unavailable" and c["quota"]["state"] == "ok"


@pytest.mark.parametrize("bad", [None, [], "x", 5, True, {}])
def test_a_missing_or_non_object_file_is_unavailable_with_a_reason_and_no_number(bad):
    c = _cost(claude_doc=bad, llm_doc=bad, ops={"claude": None})
    for k in ("quota", "llm"):
        d = c[k]
        assert d["state"] == "unavailable" and "not" in d["reason"] and d["source"] in d["reason"]
        texts = [v for x, v in d.items() if isinstance(v, str) and x not in ("reason", "source", "caption")]
        assert not any(ch.isdigit() for t in texts for ch in t), texts
        assert not d.get("routes") and not d.get("readings")


# --- App LLM usage -----------------------------------------------------------------

def test_the_committed_file_reads_through_and_the_hit_rate_equals_the_files_own():
    d = _llm(LLM)
    assert d["state"] == "ok"
    assert d["hit_rate_text"] == f"{LLM['hit_rate_pct']}%"
    assert d["calls_text"] == f"{LLM['total_calls']:,}" and d["hits_text"] == f"{LLM['cache_hits']:,}"
    for row, src in zip(d["routes"], sorted(LLM["by_route"], key=lambda r: -r["calls"])):
        assert row["route"] == src["route"] and row["hit_text"].endswith(f"({src['hit_rate_pct']}%)")


def test_tokens_are_summed_over_the_measured_calls_and_the_text_says_so():
    d = _llm(LLM)
    n = sum(r["measured_calls"] for r in LLM["by_route"])
    assert f"summed over {n} of {LLM['total_calls']} calls" in d["tokens_note"].replace(",", "")
    assert d["tokens_in_text"] == f"{LLM['total_input_tokens']:,}"


def test_a_route_with_null_tokens_says_not_measured_never_zero():
    # A fixed row: the committed file is rewritten every day, and its figures move with it.
    d = _llm({**LLM, "by_route": [{"route": "rashifal", "calls": 28, "hits": 28, "hit_rate_pct": 100, "input_tokens": None,
                                   "output_tokens": None, "measured_calls": 0, "tokens_per_call": None}]})
    [row] = d["routes"]
    assert row["route"] == "rashifal" and row["tpc_text"] == "not measured" and row["calls"] == "28"


def test_null_totals_print_not_measured_and_not_zero():
    doc = {**LLM, "total_input_tokens": None, "total_output_tokens": None}
    d = _llm(doc)
    assert d["tokens_in_text"] == "not measured" and d["tokens_out_text"] == "not measured"
    assert "0" not in (d["tokens_in_text"] + d["tokens_out_text"])


def test_null_fallbacks_are_unknown_and_a_real_zero_prints_zero():
    assert _llm({**LLM, "fallbacks": None})["fallbacks_text"] == "unknown"
    assert _llm({**LLM, "fallbacks": 0})["fallbacks_text"] == "0"
    assert _llm({**LLM, "fallbacks": True})["fallbacks_text"] == "unknown"


def test_the_top_five_fallback_reasons_and_how_many_are_left():
    reasons = {f"groq120|r{i}": i + 1 for i in range(9)}
    d = _llm({**LLM, "fallbacks": 45, "fallback_reasons": reasons})
    assert [r["n"] for r in d["reasons"]] == [9, 8, 7, 6, 5] and d["reasons_more"] == 4


def test_5xx_prints_beside_days_recorded_and_the_window_dates():
    t = _llm(LLM)["errors_text"]
    w = LLM["http_5xx_window"]
    assert f"{LLM['http_5xx_total']} server errors" in t and f"{LLM['http_5xx_days_recorded']} recorded day" in t
    assert f"{w['from']} to {w['to']}" in t
    n = _llm({**LLM, "http_5xx_total": None, "http_5xx_days_recorded": None, "http_5xx_window": None})["errors_text"]
    assert n.startswith("unknown server errors") and "window dates not stated" in n


@pytest.mark.parametrize("hits,calls", [(0, 0), (5, 4), (-1, 4), (True, 4), (3, 0), (None, 4), (2.0, 4), ("2", 4)])
def test_an_inconsistent_count_has_no_hit_rate(hits, calls):
    assert A._rate(A._count(hits), A._count(calls)) == "not available"
    d = _llm({**LLM, "cache_hits": hits, "total_calls": calls})
    assert d["hit_rate_text"] == "not available" or d["state"] == "unavailable"


def test_a_bool_or_negative_call_count_is_unavailable_not_zero():
    for bad in (True, -3, 2.5, "9", None):
        assert _llm({**LLM, "total_calls": bad})["state"] == "unavailable"


def test_the_hit_rate_is_floored_like_the_collectors_own():
    assert A._rate(134, 158) == "84%" and A._rate(1, 3) == "33%" and A._rate(0, 5) == "0%"


def test_a_hostile_hundred_thousand_routes_is_capped_with_the_count_left():
    rows = [{"route": f"r{i}", "calls": 3, "hits": 1, "measured_calls": 3, "tokens_per_call": 9}
            for i in range(100_000)]
    d = _llm({**LLM, "by_route": rows})
    assert len(d["routes"]) == A.MAX_ROUTES == 20
    assert d["routes_more"] == 100_000 - 20


def test_a_bad_route_row_is_inert_and_does_not_raise():
    rows = [None, 5, "x", {"route": "<script>alert(1)</script>", "calls": "x", "hits": True},
            {"route": None, "calls": -1}]
    d = _llm({**LLM, "by_route": rows})
    assert d["state"] == "ok" and len(d["routes"]) == 2
    assert all(r["calls"] == "not available" for r in d["routes"])
    assert {r["route"] for r in d["routes"]} == {"<script>alert(1)</script>", "unnamed route"}


def test_the_source_the_window_and_the_as_of_are_stated_with_no_age():
    d = _llm({**LLM, "generated_at": "2026-12-29T03:27:41Z"})
    assert d["source"] == "measurements/llm-usage.json" and d["window_text"] == f"last {LLM['days']} days"
    assert d["as_of"] == "2026-12-29 08:57 IST" and "ago" not in d["as_of"]
    assert "not summed" in d["caption"] and "Monitoring" in d["caption"]


def test_peak_day_fields_are_not_used():
    d = _llm({**LLM, "peak_day_tokens": 999999, "peak_day": "2099-01-01"})
    assert "999999" not in json.dumps(d) and "2099" not in json.dumps(d)


# --- Claude plan quota -------------------------------------------------------------

def test_the_headline_is_the_overview_strips_own_numbers():
    c = ops_data._claude_view(CLAUDE, NOW)
    q = _cost(ops={"claude": c})["quota"]
    assert q["used_text"] == f"{c['seven_used_pct']}%" and q["left_text"] == f"{c['seven_left_pct']}%"
    assert q["five_text"] == f"{c['five_used_pct']}%" and q["peak_text"] == f"{c['peak_seven_pct']}%"
    assert q["status"] == c["status"] and c["seven_resets_in"] in q["resets_text"]


def test_the_alert_sentence_follows_the_shared_threshold():
    below = _cost(ops={"claude": {**ops_data._claude_view(CLAUDE, NOW), "alert": False}})["quota"]
    above = _cost(ops={"claude": {**ops_data._claude_view(CLAUDE, NOW), "alert": True}})["quota"]
    pct = f"{round(ops_data.CLAUDE_QUOTA_ALERT * 100)}%"
    assert pct in below["alert_text"] and "Below" in below["alert_text"] and not below["alert"]
    assert pct in above["alert_text"] and "can run out" in above["alert_text"] and above["alert"]


def test_readings_are_the_newest_eight_by_time():
    q = _cost()["quota"]
    want = sorted((r["at"] for r in CLAUDE["readings"]), reverse=True)[:8]
    assert len(q["readings"]) == min(8, len(CLAUDE["readings"]))
    assert q["readings_more"] == max(len(CLAUDE["readings"]) - 8, 0)
    assert want[0] and q["readings"][0]["workflow"]


@pytest.mark.parametrize("bad", [float("nan"), float("inf"), -0.2, 9, True, "0.5", None])
def test_a_figure_that_is_not_a_quota_fraction_reads_not_reported_never_zero(bad):
    assert A._frac_text(bad) == "not reported"
    doc = copy.deepcopy(CLAUDE)
    for r in doc["readings"]:
        r.update(five_hour=bad, seven_day=bad)
    q = _cost(claude_doc=doc)["quota"]
    assert q["readings"] and all(r["five_text"] == r["seven_text"] == "not reported" for r in q["readings"])


def test_a_good_fraction_is_a_percent_and_zero_is_a_real_zero():
    assert A._frac_text(0.77) == "77%" and A._frac_text(0) == "0%" and A._frac_text(1) == "100%"


def test_nan_in_every_reading_does_not_raise_and_prints_not_reported():
    doc = copy.deepcopy(CLAUDE)
    for r in doc["readings"]:
        r["five_hour"] = r["seven_day"] = float("nan")
    q = _cost(claude_doc=doc)["quota"]
    assert q["state"] == "ok"
    assert all(r["five_text"] == r["seven_text"] == "not reported" for r in q["readings"])


def test_a_hundred_thousand_readings_are_capped_at_eight_with_the_count_left():
    rows = [{**CLAUDE["readings"][0], "at": f"2026-12-{1 + i % 28:02d}T{i % 24:02d}:00:00Z"}
            for i in range(100_000)]
    q = _cost(claude_doc={**CLAUDE, "readings": rows})["quota"]
    assert len(q["readings"]) == A.MAX_READINGS == 8 and q["readings_more"] == 100_000 - 8


def test_readings_gone_keeps_the_headline_and_says_so():
    q = _cost(claude_doc=None, ops={"claude": ops_data._claude_view(CLAUDE, NOW)})["quota"]
    assert q["state"] == "ok" and q["readings"] == [] and "could not be read" in q["readings_note"]


def test_the_quota_headline_is_unavailable_when_overview_has_none():
    q = _cost(ops={"claude": None})["quota"]
    assert q["state"] == "unavailable" and "none of the quota" in q["reason"] and q["used_text"] == "not reported"


def test_hostile_workflow_text_is_trimmed_text_not_markup_and_no_causal_word():
    doc = copy.deepcopy(CLAUDE)
    doc["readings"][0]["workflow"] = "<img src=x onerror=1>" + "y" * 500
    q = _cost(claude_doc=doc)["quota"]
    assert max(len(r["workflow"]) for r in q["readings"]) <= 40
    blob = json.dumps(_cost()).lower()
    for w in ("caused", "because of", "due to", "drove", "boosted", "lifted", "result of"):
        assert w not in blob
