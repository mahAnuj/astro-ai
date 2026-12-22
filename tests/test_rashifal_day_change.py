"""The Rashifal is told what changed since yesterday (owner, 2026-12-22).

A subscriber reported near-identical Aries readings daily. Measured: for Aries
on 15-21 Dec 2026 the per-area counts, tone and remedy were the same seven days
running; only the Moon's verdict moved. llm._day_change_block hands the model
the overnight change so it leads with it.
"""
from __future__ import annotations

from datetime import date

from astro_ai import llm
from astro_ai.chart import compute_chart, compute_transit_snapshot, rashifal_day_moment


def _tr(d: date):
    # Gochara counts from the rashi, never the lagna, so any natal chart serves;
    # Delhi is the place the suite already resolves offline.
    natal = compute_chart("1990-01-01", "06:00", "Delhi, India")
    return compute_transit_snapshot(natal, when=rashifal_day_moment(d))


def test_a_moon_verdict_flip_is_the_lead():
    # 2026-12-20: the Moon entered Aries -- 12th (challenging) -> 1st (favourable) for Aries.
    block = llm._day_change_block(0, _tr(date(2026, 12, 20)))
    assert "LEAD with this change" in block
    assert "Moon: 12th (challenging) yesterday, 1st (favourable) today" in block


def test_moved_area_counts_are_listed():
    # 2026-12-22: Mercury and the Moon both turned against Aries overnight.
    block = llm._day_change_block(0, _tr(date(2026, 12, 22)))
    assert "Work 2/4 -> 1/4" in block and "Health 1/4 -> 0/4" in block


def test_a_house_change_with_the_same_verdict_is_not_a_lead():
    # 2026-12-16: the Sun moved 8th -> 9th for Aries, challenging in both.
    block = llm._day_change_block(0, _tr(date(2026, 12, 16)))
    assert "Sun:" not in block
    assert "Do NOT re-tell it" in block


def test_the_change_reaches_the_gochara_block_the_model_receives():
    block = llm._gochara_block(0, _tr(date(2026, 12, 20)))
    assert "WHAT CHANGED SINCE YESTERDAY" in block


def test_a_failed_comparison_drops_the_block_and_never_fails_the_reading(monkeypatch):
    monkeypatch.setattr(llm, "_previous_day_transit", lambda *a: None)
    tr = _tr(date(2026, 12, 20))
    assert llm._day_change_block(0, tr) == ""
    assert "TODAY'S GOCHARA" in llm._gochara_block(0, tr)
