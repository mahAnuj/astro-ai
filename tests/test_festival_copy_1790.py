"""#1790: the Ram Navami /festivals card stops asserting unsourced scripture timing and a wrong Navratri count.

The `significance` line said the Valmiki Ramayana and the Ramcharitmanas "place the birth in the madhyahna hours",
that the day "closes the Chaitra Navratri that begins nine days earlier", and read it as "dharma taking human
form". The `observance` line prescribed phalahar, panakam, kosambari, the Balkand or Sundarkand and "Grains,
onion and garlic ... set aside". None is in knowledge/*.md. The Navratri count is also wrong for 2027: Ugadi is
Chaitra Shukla Pratipada and Ram Navami is Navami, eight tithis on, not nine days.

Only `significance` and `observance` are scanned. `note_en` and `note_hi` also reach the rashifal prompt and are
a separate scope, so this test deliberately does not read them.

A phrase test: it catches only the wordings it names, not every possible rewording.
"""
from __future__ import annotations

import html
import re
from datetime import date

import pytest

from astro_ai.festival_registry import FESTIVALS

_BANNED = (
    "closes the chaitra navratri", "nine days earlier", "valmiki", "ramcharitmanas", "madhyahna hours",
    "fixed by midday", "janmashtami", "dharma taking human form", "conquest", "phalahar", "panakam",
    "kosambari", "balkand", "sundarkand", "grains, onion", "at midday", "at noon",
)
_KEPT = (
    "ninth tithi of chaitra's bright fortnight", "birthday of rama", "fast", "cradle", "temple",
    "these are customs",
)


def _row():
    return next(f for f in FESTIVALS if f.slug == "ram-navami")


def _copy():
    f = _row()
    return (f.significance + " " + f.observance).lower()


@pytest.mark.parametrize("needle", _BANNED)
def test_banned_phrases_are_absent_from_the_ram_navami_copy(needle):
    assert needle not in _copy(), needle


@pytest.mark.parametrize("keyword", _KEPT)
def test_kept_customs_are_present(keyword):
    """Without these the absence test would pass on an emptied row."""
    assert keyword in _copy(), keyword


def test_no_sentence_splice_in_the_ram_navami_copy():
    """Dropping a sentence from an implicitly concatenated literal can glue words or double a space."""
    f = _row()
    for field in (f.significance, f.observance):
        assert "  " not in field, field
        assert not re.search(r"[a-z][.;]\w", field), field
        assert field == field.strip() and field.endswith("."), field


# Inside Ram Navami 2027 (2027-04-15) so upcoming() still lists the card.
_READING_DATE = date(2027, 4, 10)


def test_the_festivals_page_renders_the_new_significance(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: _READING_DATE)
    r = client.get("/festivals")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _row().significance in page
    assert _row().observance in page
