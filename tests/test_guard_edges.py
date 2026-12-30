"""The edges of the reading guard: where a sentence ends, which stones it takes out, what an emptied reading does (2026-12-30, #2392)."""
from __future__ import annotations

from datetime import datetime, timezone

import pytest

from astro_ai import reading_guard

NOW = datetime(2026, 12, 30, 6, 0, tzinfo=timezone.utc)


@pytest.fixture
def births():
    """{Saturn's house from the Moon on NOW: a birth date}; 4 is outside Sade Sati. Pinned, as in test_readings_match_the_chart."""
    from astro_ai import chart

    found: dict[int, str] = {}
    for day in range(1, 29):
        date = f"1990-01-{day:02d}"
        flags = chart.compute_vedic_flags(chart.compute_chart(date, "10:00", "Mumbai"), NOW)
        found.setdefault(flags.saturn_house_from_natal_moon, date)
    assert 4 in found
    return found


@pytest.fixture
def pinned(monkeypatch):
    from astro_ai import chart
    from astro_ai.routes import ask, kundli, outlook, today

    flags = chart.compute_vedic_flags
    for module in (today, outlook, kundli, ask):
        monkeypatch.setattr(module, "compute_vedic_flags", lambda c, when=None: flags(c, when or NOW), raising=False)
    monkeypatch.setattr(outlook, "reading_today", NOW.date)


def test_an_abbreviation_does_not_end_a_sentence_in_a_removed_line():
    assert reading_guard.without_sade_sati("Dr. Rao says sade sati is soft. Be kind.", "t") == "Be kind."
    assert reading_guard.without_sade_sati("डॉ. राव says sade sati is soft. Be kind.", "t") == "Be kind."
    # A real full stop after a name still ends the sentence, and the title is not what carries it.
    assert reading_guard.without_sade_sati("Mr. Rao. Sade Sati is hard. Fine.", "t") == "Mr. Rao. Fine."
    assert reading_guard.without_sade_sati("Talk to Dr. Rao. Fine.", "t") == "Talk to Dr. Rao. Fine."


def test_a_gem_or_pearl_idiom_is_kept_and_a_stone_to_wear_is_not():
    kept = "A gem of a day. A pearl of wisdom."
    assert reading_guard.without_mantras_or_gems(kept, "t") == kept
    for stone in ("Wear a pearl for the Moon.", "Wear a gem.", "Buy a gemstone.", "Two gems help."):
        assert reading_guard.without_mantras_or_gems(f"{stone} Fine.", "t") == "Fine."


def test_a_reading_of_only_banned_sentences_is_empty_and_the_page_still_renders(client, saved_chart, stub_llm, births, pinned):
    from astro_ai.llm import parse_intro_and_sections

    assert reading_guard.without_sade_sati("Sade Sati.", "t") == ""
    assert parse_intro_and_sections("") is not None
    stub_llm("Sade Sati.")
    saved_chart(birth_date=births[4], birth_time="10:00")
    for path in ("/today", "/monthly", "/yearly"):
        assert client.get(path).status_code < 500, path


def test_the_matching_page_gives_no_ashtama_figure_and_says_the_term_is_not_in_our_books(client):
    page = client.get("/matching").text
    assert "Ashtama Shani" in page
    assert "about 2.5 years" not in page
    assert "a modern name, not found in the books we hold" in page
