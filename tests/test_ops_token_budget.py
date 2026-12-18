"""The Token budget panel must separate "large" from "breaking" (#355).

WHY THIS IS HERE, given the charter in conftest.py.

Four of these pin defects that shipped; the rest pin the arithmetic that
decides what the page says is red, because getting it wrong is silent in the
direction that matters.

  1. The panel reported `in / request` only. Groq's 8,000 TPM and 200,000 TPD
     both count input + output, so an input-only figure reads as headroom the
     budget does not have.
  2. There was no daily figure at all. 2026-10-08 read `TPD: Limit 200000,
     Used 198888` and took every rashifal page down; averaged across its
     window that day is invisible.
  3. `BUDGET_FAIL_REASONS` was first written `("413", "429_tpm", "429_tpd")`
     and `providers.py:_failure_reason` also returns a BARE `429` when the
     error text names neither window -- so a real rate limit counted as "not a
     budget failure" and the red metric under-reported. Caught by writing the
     test the constant's own comment promised. That is what
     `test_every_reason_providers_can_emit_is_classified` exists for.
  4. The breaks count was a total with no feature attached, so "something broke
     97 times" could not be turned into an instruction.
"""
from __future__ import annotations

import inspect

import pytest

from astro_ai import events, llm_stats, ops_data, providers


# --- 1. total, not input ----------------------------------------------------

def _route(**kw):
    base = {"route": "r", "calls": 10, "hits": 8, "hit_rate_pct": 80,
            "input_tokens": 0, "output_tokens": 0, "avg_miss_latency_ms": None}
    base.update(kw)
    return base


def _reset_app_cache():
    """`_app_view` memoises for APP_CACHE_TTL (60 s), so a second call in the
    same second returns the first test's data. Isolation, not a workaround:
    every test here builds its own store.

    `.clear()`, not `= None`: the cache is keyed by WINDOW since the Token
    budget filter landed, so the sentinel is an empty dict. Assigning None
    gave `AttributeError: 'NoneType' object has no attribute 'clear'` in every
    test that ran after this one."""
    ops_data._app_cache.clear()


def _routes_from(rows, monkeypatch):
    _reset_app_cache()
    monkeypatch.setattr(llm_stats, "usage_summary",
                        lambda days: {"days": days, "total_calls": sum(r["calls"] for r in rows),
                                      "cache_hits": 0, "cache_misses": 0, "hit_rate_pct": 0,
                                      "total_input_tokens": 0, "total_output_tokens": 0,
                                      "by_route": rows})
    monkeypatch.setattr(llm_stats, "range_summary", lambda days: {"days": []})
    monkeypatch.setattr(events, "recent", lambda **kw: [])
    return {r["route"]: r for r in ops_data._app_view(7)["routes"]}


def test_per_request_total_is_input_plus_output_over_misses(monkeypatch):
    # 10 calls, 8 hits -> 2 misses. 1,000 in + 500 out = 1,500 / 2 = 750.
    r = _routes_from([_route(input_tokens=1000, output_tokens=500)], monkeypatch)["r"]
    assert r["per_request"] == 500          # input alone, kept as the regression signal
    assert r["per_request_out"] == 250
    assert r["per_request_total"] == 750    # what the limit actually counts


def test_the_headline_figure_is_never_the_input_alone(monkeypatch):
    # The defect: output was recorded and never shown, so a route at 60% of the
    # bucket read as 40%.
    r = _routes_from([_route(input_tokens=4000, output_tokens=2000)], monkeypatch)["r"]
    assert r["per_request_total"] > r["per_request"]


def test_tpm_pct_is_the_total_against_one_models_bucket(monkeypatch):
    # 2 misses, 7,800 total -> 3,900/request -> 49% of 8,000.
    r = _routes_from([_route(input_tokens=5200, output_tokens=2600)], monkeypatch)["r"]
    assert r["tpm_pct"] == round(3900 / ops_data.TPM_PER_MODEL * 100)


def test_a_route_with_no_misses_reports_none_not_zero(monkeypatch):
    # Zero would read as "free". It means "never generated".
    r = _routes_from([_route(calls=5, hits=5, input_tokens=0, output_tokens=0)],
                     monkeypatch)["r"]
    assert r["per_request_total"] is None and r["tpm_pct"] is None


# --- 2. the peak day, not the mean -----------------------------------------

def test_peak_day_reports_the_worst_day_and_names_it():
    from datetime import date, timedelta
    from astro_ai import llm_stats
    today = date.today()
    quiet = {"calls": {"total": 1, "hits": 0, "misses": 1,
                       "input_tokens": 100, "output_tokens": 50}}
    spike = {"calls": {"total": 1, "hits": 0, "misses": 1,
                       "input_tokens": 150000, "output_tokens": 48888}}
    peak_on = (today - timedelta(days=2)).isoformat()

    def fake_read(d):
        return spike if d.isoformat() == peak_on else quiet

    orig = llm_stats._read_day
    llm_stats._read_day = fake_read
    try:
        out = llm_stats.usage_summary(7)
    finally:
        llm_stats._read_day = orig
    # The mean over 7 days would be ~28k and hide it entirely.
    assert out["peak_day_tokens"] == 198888
    assert out["peak_day"] == peak_on


def test_peak_day_is_none_when_nothing_was_recorded():
    from astro_ai import llm_stats
    orig = llm_stats._read_day
    llm_stats._read_day = lambda d: None
    try:
        out = llm_stats.usage_summary(7)
    finally:
        llm_stats._read_day = orig
    # None, never 0: a zero peak reads as a quiet day, not as no data.
    assert out["peak_day_tokens"] is None and out["peak_day"] is None


# --- 3. which failures are the budget's fault -------------------------------

def test_every_reason_providers_can_emit_is_classified():
    """The test the constant's comment promised -- and it found the defect.

    `_failure_reason` returns a BARE `429` when the error text names neither
    "per day" nor "per minute". The first version of BUDGET_FAIL_REASONS listed
    only 413/429_tpm/429_tpd, so that case counted as "not a budget failure"
    and the red metric under-reported a real rate limit.
    """
    src = inspect.getsource(providers._failure_reason)
    emitted = set(__import__("re").findall(r'return "([^"]+)"', src))
    assert emitted, "could not read the reasons out of _failure_reason"
    # Every emitted reason is either a budget failure or explicitly not one.
    not_budget = {"timeout", "empty", "error"}
    unclassified = emitted - set(ops_data.BUDGET_FAIL_REASONS) - not_budget
    assert not unclassified, (
        f"{sorted(unclassified)} is emitted by providers.py but classified neither as a "
        "budget failure nor as provider instability, so it silently counts as 'not the "
        "budget' and the red metric under-reports")


@pytest.mark.parametrize("reason", ["413", "429", "429_tpm", "429_tpd"])
def test_a_budget_reason_counts_as_a_budget_failure(reason):
    assert reason in ops_data.BUDGET_FAIL_REASONS


@pytest.mark.parametrize("reason", ["timeout", "empty", "error"])
def test_provider_instability_does_not_count_as_a_budget_failure(reason):
    # Counting these would point at the prompt, which no change to the prompt
    # would fix.
    assert reason not in ops_data.BUDGET_FAIL_REASONS


# --- 4. which FEATURE broke -------------------------------------------------

def _app_with_errors(errs, monkeypatch):
    _reset_app_cache()
    monkeypatch.setattr(llm_stats, "usage_summary",
                        lambda days: {"days": days, "total_calls": 10, "cache_hits": 0,
                                      "cache_misses": 10, "hit_rate_pct": 0,
                                      "total_input_tokens": 0, "total_output_tokens": 0,
                                      "by_route": []})
    monkeypatch.setattr(llm_stats, "range_summary", lambda days: {"days": []})
    # `error_breakdown`, not `recent`: the error panel reads one uncapped
    # aggregation pass now. `days` is honoured here as the real one does -- a
    # stub that ignored it would make the window untestable, which is a defect
    # QA round 3 found in this suite's sibling file.
    def breakdown(*, days):
        pairs = {}
        for e in errs:
            d = e.get("data") or {}
            key = (d.get("error_type") or "?", d.get("source") or "?")
            pairs[key] = pairs.get(key, 0) + 1
        by_k, by_s = {}, {}
        for (k, src), n in pairs.items():
            by_k[k] = by_k.get(k, 0) + n
            by_s[src] = by_s.get(src, 0) + n
        return {"total": sum(pairs.values()), "pairs": pairs,
                "by_error_type": by_k, "by_source": by_s}

    monkeypatch.setattr(events, "error_breakdown", breakdown)
    return ops_data._app_view(7)


def _err(kind, source):
    return {"data": {"error_type": kind, "source": source}}


def test_breaks_are_counted_per_feature(monkeypatch):
    app = _app_with_errors([
        _err("AllProvidersExhausted", "rashifal_single:aries"),
        _err("AllProvidersExhausted", "rashifal_single:aries"),
        _err("RequestTooLarge", "chart:natal"),
    ], monkeypatch)
    assert app["budget_breaks_total"] == 3
    assert dict(app["budget_breaks"]) == {"rashifal_single:aries": 2, "chart:natal": 1}


def test_a_fallback_is_not_a_break(monkeypatch):
    # Recovering on a second provider means the visitor got their reading.
    # Only the two exception types are user-visible failures.
    app = _app_with_errors([_err("APITimeoutError", "chart:natal")], monkeypatch)
    assert app["budget_breaks_total"] == 0


def test_request_too_large_is_a_break_although_it_subclasses_exhausted(monkeypatch):
    # providers.py: RequestTooLarge(AllProvidersExhausted). `error_type` stores
    # the CONCRETE class, so the subclass name must be listed in its own right
    # or every 413 would be missed here.
    app = _app_with_errors([_err("RequestTooLarge", "chart:natal")], monkeypatch)
    assert app["budget_breaks_total"] == 1
    assert "RequestTooLarge" in ops_data.BUDGET_ERROR_TYPES


# --- the alert thresholds ---------------------------------------------------

def test_the_daily_cap_alert_is_red_over_the_whole_bucket_and_amber_below():
    def alerts_for(pct):
        app = {"ok": True, "measured": True, "calls": 1, "errors": 0, "error_rate": 0,
               "exhausted": 0, "too_large": 0, "fallback_rate": 0, "budget_failures": 0,
               "peak_day_pct": pct, "peak_day_tokens": 1, "peak_day": "2026-10-08"}
        return ops_data._alerts({}, {}, {}, app, {})

    assert any(a["level"] == "red" for a in alerts_for(ops_data.PEAK_DAY_RED))
    assert any(a["level"] == "amber" for a in alerts_for(ops_data.PEAK_DAY_AMBER))
    assert not alerts_for(ops_data.PEAK_DAY_AMBER - 1)


def test_measured_peak_day_counts_provider_reported_input_and_is_none_when_absent():
    """#868: `calls.input_tokens` is 0 since #473, so `peak_day_tokens` is output-only.
    The measured peak sums the provider's own input + output per day."""
    from datetime import date, timedelta
    from astro_ai import llm_stats
    today = date.today()
    peak_on = (today - timedelta(days=1)).isoformat()
    spike = {"calls": {"total": 1, "hits": 0, "misses": 1, "input_tokens": 0, "output_tokens": 900},
             "measured_by_route": {"rashifal_single": {"calls": 3, "measured": 3, "input_tokens": 150000,
                                                       "output_tokens": 20000},
                                   "ask": {"calls": 1, "measured": 1, "input_tokens": 4000,
                                           "output_tokens": 600}}}
    quiet = {"calls": {"total": 1, "hits": 0, "misses": 1, "input_tokens": 0, "output_tokens": 50},
             "measured_by_route": {"ask": {"calls": 1, "measured": 1, "input_tokens": 3000, "output_tokens": 100}}}
    legacy = {"calls": {"total": 1, "hits": 0, "misses": 1, "input_tokens": 0, "output_tokens": 50}}
    orig = llm_stats._read_day
    try:
        llm_stats._read_day = lambda d: spike if d.isoformat() == peak_on else quiet
        out = llm_stats.usage_summary(5)
        assert out["peak_day_measured_tokens"] == 150000 + 20000 + 4000 + 600
        assert out["peak_day_measured"] == peak_on
        assert out["peak_day_tokens"] < 1000          # the output-only figure this replaces
        llm_stats._read_day = lambda d: legacy
        out = llm_stats.usage_summary(5)
        assert out["peak_day_measured_tokens"] is None and out["peak_day_measured"] is None
    finally:
        llm_stats._read_day = orig


# --- #925: the daily limit is per MODEL ---------------------------------------

def _model_row(i, o):
    return {"calls": 1, "measured": 1, "input_tokens": i, "output_tokens": o}


def _peak_model(days_by_offset, default, window=5):
    """usage_summary over a stubbed day store: `days_by_offset` maps days-ago -> blob."""
    from datetime import date, timedelta
    today = date.today()
    by_date = {(today - timedelta(days=n)).isoformat(): b for n, b in days_by_offset.items()}
    orig = llm_stats._read_day
    try:
        llm_stats._read_day = lambda d: by_date.get(d.isoformat(), default)
        return llm_stats.usage_summary(window)
    finally:
        llm_stats._read_day = orig


def _day(by_model=None, by_route=None):
    blob = {"calls": {"total": 1, "hits": 0, "misses": 1, "input_tokens": 0, "output_tokens": 10}}
    if by_route is not None:
        blob["measured_by_route"] = by_route
    if by_model is not None:
        blob["measured_by_model"] = by_model
    return blob


def test_the_peak_is_the_largest_single_groq_model_and_leaves_openai_out():
    two = {"groq120|openai/gpt-oss-120b": _model_row(80_000, 10_000),
           "groq20|openai/gpt-oss-20b": _model_row(60_000, 5_000),
           "openai|gpt-4o-mini": _model_row(300_000, 9_000)}
    route = {"ask": _model_row(440_000, 24_000)}
    out = _peak_model({1: _day(two, route)}, default=None)
    assert out["peak_day_model_tokens"] == 90_000
    assert out["peak_day_model"] == "openai/gpt-oss-120b"
    assert out["peak_day_model_date"] == out["peak_day_measured"]
    # the all-models figure is untouched and still sums everything, openai included
    assert out["peak_day_measured_tokens"] == 464_000


def test_groq_and_groq120_on_the_same_model_share_one_bucket():
    same = {"groq|openai/gpt-oss-120b": _model_row(50_000, 5_000),
            "groq120|openai/gpt-oss-120b": _model_row(40_000, 4_000)}
    out = _peak_model({2: _day(same, {"ask": _model_row(90_000, 9_000)})}, default=None)
    assert out["peak_day_model_tokens"] == 99_000
    assert out["peak_day_model"] == "openai/gpt-oss-120b"


def test_a_day_without_a_per_model_split_is_an_unsplit_candidate_not_silence():
    old = _day(by_route={"rashifal_single": _model_row(170_000, 10_000)})
    quiet = _day({"groq120|m": _model_row(1_000, 100)}, {"ask": _model_row(1_000, 100)})
    out = _peak_model({3: old}, default=quiet)
    assert out["peak_day_model_tokens"] == 180_000 and out["peak_day_model"] is None
    assert out["peak_day_model_date"] == out["peak_day_measured"]


def test_nothing_measured_or_malformed_rows_is_none_not_zero():
    legacy = _day()
    out = _peak_model({}, default=legacy)
    assert out["peak_day_model_tokens"] is None
    assert out["peak_day_model"] is None and out["peak_day_model_date"] is None
    junk = _day({"groq120|m": "n/a", "bad": None, "groq20|m": {"input_tokens": "x"}})
    out = _peak_model({}, default=junk, window=3)
    assert out["peak_day_model_tokens"] is None
    assert _peak_model({}, default=None)["peak_day_model_tokens"] is None
    # only openai measured: nothing the Groq limit applies to
    only_paid = _day({"openai|gpt-4o-mini": _model_row(5_000, 500)}, {"ask": _model_row(5_000, 500)})
    assert _peak_model({}, default=only_paid)["peak_day_model_tokens"] is None


def test_all_tokens_on_one_model_makes_the_per_model_peak_equal_the_all_models_one():
    one = {"groq120|openai/gpt-oss-120b": _model_row(150_000, 20_000)}
    out = _peak_model({1: _day(one, {"ask": _model_row(150_000, 20_000)})}, default=None)
    assert out["peak_day_model_tokens"] == out["peak_day_measured_tokens"] == 170_000
