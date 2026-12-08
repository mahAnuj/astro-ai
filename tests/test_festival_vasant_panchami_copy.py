"""#1758: the /festivals Vasant Panchami card stops asserting what the learn page was ruled not to.

#1749 shipped /learn/vasant-panchami-2027/ with the astro-auditor's rulings (no time window, no fast rule,
no season claim, abujha only as an unsourced almanac custom). The registry row that feeds the /festivals
card still said the day "opens the spring season in the Hindu reckoning", that the puja is "classically"
placed "in the forenoon", that "No fast is required", and that "New learning ... is begun today". None of
those is in knowledge/*.md (the festival itself is UNSOURCED, vedic_reference.md L3117). The abujha
sentence stays only as the labelled almanac custom the #1359 sibling rows use.

The row's mustard-fields clause, offerings and "left unused for the day" were not on the issue's list and
are deliberately left for a ruling; this file does not pin them either way.

A phrase test: it catches the wordings it names, not every possible rewording.
"""
from __future__ import annotations

import re
from datetime import date
from pathlib import Path

from astro_ai.festival_registry import FESTIVALS

_TEMPLATE = (
    Path(__file__).resolve().parent.parent
    / "src" / "astro_ai" / "templates" / "learn" / "vasant-panchami-2027.html"
)

# Lowercase. The first four are the issue's sentences; the rest are their unsourced siblings.
_RULED_OUT = (
    "classically",
    "opens the spring",
    "spring season",
    "no fast is required",
    "forenoon",
    "is begun today",
    "by long custom",
    "satvik",
)
_ISSUE_PHRASES = ("classically placed", "opens the spring season", "No fast is required")


def _row():
    return next(f for f in FESTIVALS if f.slug == "vasant-panchami")


def test_the_ruled_out_phrases_are_absent_from_the_registry_row():
    f = _row()
    text = " ".join([f.significance, f.observance_window, f.observance, f.note_en, f.note_hi]).lower()
    for needle in _RULED_OUT:
        assert needle not in text, needle


def test_the_abujha_sentence_is_a_labelled_almanac_custom():
    f = _row()
    hits = [s for s in re.split(r"(?<=\.) ", f.significance) if "abujha" in s.lower()]
    assert len(hits) == 1, hits
    s = hits[0]
    assert "Regional almanac custom" in s
    assert "no book this site holds names it" in s
    assert "Panchak" in s
    assert "abujha" not in f.observance.lower()
    assert "abujha" not in f.note_en.lower()


def test_the_festivals_card_renders_without_the_phrases(client, monkeypatch):
    """Non-vacuous: the card must still be on the page, or an absent phrase proves nothing."""
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 2, 1))
    r = client.get("/festivals")
    assert r.status_code == 200
    assert "fifth tithi of Magha" in r.text
    assert "Regional almanac custom lists it as an abujha muhurat" in r.text
    for phrase in _ISSUE_PHRASES:
        assert phrase not in r.text, phrase


def test_the_row_keeps_to_customs_the_learn_page_also_names():
    """A phrase test, not a proof: it fails only for the keywords below, which are the customs the page
    carries. It ties the card to the page so a custom cannot be dropped from one and kept on the other."""
    f = _row()
    copy = (f.significance + " " + f.observance).lower()
    page = re.sub(r"\{#.*?#\}", "", _TEMPLATE.read_text(encoding="utf-8"), flags=re.S).lower()
    for keyword in ("saraswati", "first writing", "yellow"):
        assert keyword in copy, keyword
        assert keyword in page, keyword
