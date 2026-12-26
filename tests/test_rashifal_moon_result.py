"""The Rashifal is told WHAT the Moon does today, not only that she is favourable.

WHY THIS IS A TEST, given the charter in conftest.py.

`_gochara_block` told the model a verdict and nothing else: "Moon in your 1st:
favourable". Everything else in that block moves a few times a year, so twelve
readings came out of facts that barely changed — measured for Aries over
15-21 Dec 2026, the area counts, the tone and the remedy were identical seven
days running (the finding behind #2090). The Moon crosses a house in about 2¼
days and Raman gives her a result per house, so she is the classical ingredient
that is actually daily.

The failure mode is silent and expensive: a reading that still goes out, still
reads fluently, and says the same thing it said yesterday. Nothing raises. So
these drive the real `_gochara_block` on real dates and pin that the Moon's
house selects the right text, and that a knowledge file this cannot parse drops
the line instead of failing the reading or shipping a stale one.

The quotes asserted here are Raman's, via `vedic_reference.md` §2A-quinquies.
They are NOT duplicated into this file as data — each assertion names the house
and the phrase together, so a test that passes while the table says something
else is not possible.
"""
from __future__ import annotations

from datetime import date

import pytest

from astro_ai import knowledge_lookup, llm
from astro_ai.chart import compute_chart, compute_transit_snapshot, rashifal_day_moment


def _tr(d: date):
    # Gochara counts from the rashi, never the lagna, so any natal chart serves;
    # Delhi is the place the suite already resolves offline. Same helper as
    # tests/test_rashifal_day_change.py.
    natal = compute_chart("1990-01-01", "06:00", "Delhi, India")
    return compute_transit_snapshot(natal, when=rashifal_day_moment(d))


# TWO DATES, DIFFERENT HOUSES, DIFFERENT TEXT. This is the whole point: the two
# readings must not be able to say the same thing.
def test_the_moons_own_house_selects_the_text_on_two_different_days():
    first = llm._gochara_block(0, _tr(date(2026, 12, 20)))   # Moon 1st for Aries
    second = llm._gochara_block(0, _tr(date(2026, 12, 22)))  # Moon 2nd for Aries

    assert "in the 1st from this rashi (favourable)" in first
    assert '"Good disposition and food"' in first

    assert "in the 2nd from this rashi (challenging)" in second
    assert '"expenditure"' in second

    assert '"expenditure"' not in first
    assert '"Good disposition and food"' not in second


def test_a_third_house_day_gets_the_third_houses_text():
    """A second flip, so the pair above cannot pass by coincidence of ordering."""
    block = llm._gochara_block(0, _tr(date(2026, 12, 24)))  # Moon 3rd for Aries
    assert "in the 3rd from this rashi (favourable)" in block
    assert '"gain of money"' in block


def test_the_line_tells_the_model_to_lead_with_it_and_not_to_quote_it():
    """The instruction half. The result is classical text; a reading that quoted
    it would read as a fortune-cookie and would name a planet, which the system
    prompt forbids."""
    block = llm._gochara_block(0, _tr(date(2026, 12, 20)))
    assert ("Lead with the day's quality, drawn from this, unless WHAT CHANGED "
            "says otherwise") in block
    assert "never quote it and never name the planet or the house" in block


def test_the_line_is_a_tendency_and_yields_to_the_shape_and_tone_rules():
    """QA FAIL at 3db5373 (#2108): the lead instruction pulled against
    rashifal_single.txt's 'no warning of harm' and 'no money arriving', and
    against the shape that says not to mention money. Six of the Moon's twelve
    results are harm and four are gain, so without this clause nearly every day
    of the year hits one of those rules. Checked on a harm day (4th), a gain day
    (3rd) and a day with neither."""
    for day in (date(2026, 12, 20), date(2026, 12, 24), date(2026, 12, 26)):
        block = llm._gochara_block(0, _tr(day))
        assert "THE MOON TODAY" in block
        assert ("It is a tendency, never a promise or a warning: forecast no "
                "accident, illness, payment or gain") in block
        assert "where the SHAPE or the tone rules say otherwise, they win" in block


def test_an_unreadable_table_drops_the_line_and_the_reading_survives(monkeypatch):
    """THE DEGRADATION. A knowledge file this cannot parse must cost the line,
    never the reading."""
    monkeypatch.setattr(knowledge_lookup, "_read_reference", lambda: "# nothing here\n")
    knowledge_lookup._moon_gochara_results.cache_clear()
    try:
        block = llm._gochara_block(0, _tr(date(2026, 12, 20)))
        assert "THE MOON TODAY" not in block
        assert "TODAY'S GOCHARA" in block  # the rest of the block is intact
    finally:
        knowledge_lookup._moon_gochara_results.cache_clear()


def test_a_lookup_that_raises_drops_the_line(monkeypatch):
    """`_moon_result_line`'s OWN guard, exercised through the only path that
    reaches it.

    An earlier version of this test raised `OSError` from `_read_reference` and
    asserted the same thing — and passed for the wrong reason. `_moon_gochara_results`
    catches `(OSError, ValueError)` itself and returns `{}`, so nothing ever
    propagated as far as the caller's `except`. The mutation sweep caught it:
    narrowing that `except Exception` to `except ZeroDivisionError` left all
    sixteen tests here green and was reported MIS-POINTED.

    So the raise is injected at the boundary the caller actually crosses.
    """
    def _boom(_house):
        raise RuntimeError("the lookup blew up in a way nobody predicted")
    monkeypatch.setattr(knowledge_lookup, "moon_gochara_result", _boom)
    assert llm._moon_result_line(
        [{"planet": "Moon", "house": 1, "verdict": "favourable"}]) == ""


def test_an_unreadable_file_is_swallowed_by_the_lookup_not_the_caller(monkeypatch):
    """The other half, and the distinction the test above was missing: an
    unreadable file is handled INSIDE the lookup, which returns {}."""
    def _boom():
        raise OSError("knowledge file gone")
    monkeypatch.setattr(knowledge_lookup, "_read_reference", _boom)
    knowledge_lookup._moon_gochara_results.cache_clear()
    try:
        assert knowledge_lookup._moon_gochara_results() == {}
        assert llm._moon_result_line(
            [{"planet": "Moon", "house": 1, "verdict": "favourable"}]) == ""
    finally:
        knowledge_lookup._moon_gochara_results.cache_clear()


def test_the_moon_being_absent_drops_the_line():
    assert llm._moon_result_line([{"planet": "Sun", "house": 3,
                                   "verdict": "favourable"}]) == ""
    assert llm._moon_result_line([]) == ""


# ------------------------------------------------------------ the lookup itself

def test_all_twelve_houses_are_read_from_the_knowledge_file():
    rows = knowledge_lookup._moon_gochara_results()
    assert set(rows) == set(range(1, 13)), (
        "§2A-quinquies's Moon table did not yield houses 1-12; a partial parse "
        "would stop varying the reading for some rashis and not others"
    )


def test_a_partial_table_is_treated_as_unreadable(monkeypatch):
    """ALL TWELVE OR NOTHING. Eleven houses is the dangerous outcome: the line
    would silently vanish for one house in twelve and look like model mood."""
    full = knowledge_lookup._read_reference()
    cut = full.replace('| 12 | "misery and loss" | malefic | yes |', "")
    monkeypatch.setattr(knowledge_lookup, "_read_reference", lambda: cut)
    knowledge_lookup._moon_gochara_results.cache_clear()
    try:
        assert knowledge_lookup._moon_gochara_results() == {}
    finally:
        knowledge_lookup._moon_gochara_results.cache_clear()


@pytest.mark.parametrize("house", [0, 13, -1, "1", 1.0, True, None])
def test_a_house_outside_one_to_twelve_is_refused(house):
    assert knowledge_lookup.moon_gochara_result(house) is None


def test_no_book_author_or_chapter_reaches_the_model():
    """The citation ban `remedies.md` already carries (#399). natal.txt forbids
    naming a classical text in prose, and this line is prose the model reads."""
    for house in range(1, 13):
        result = knowledge_lookup.moon_gochara_result(house)
        assert result, house
        for banned in ("Raman", "Gochara", "Ch.", "§", "p.", "Astrology for Beginners"):
            assert banned not in result, (house, banned, result)
