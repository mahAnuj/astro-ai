"""#1764 slice 2 (#1777): eight festival notes stop asserting astrology no held source carries.

`note_en` / `note_hi` are the only registry text the rashifal prompt and the daily email read (llm.py
`Today is {name} -- {note}`, festivals.py copies both), so a claim there reaches users beyond the /festivals
card. Eight notes still said "Kaal Sarp and Rahu-Ketu remedies" (against knowledge/vedic_reference.md L651-659
and L1299), "Jupiter's energy is strongest", "sixteen kalas", "arrival of spring", "especially powerful",
"start anything new today", "eat only what the plough has not touched", and Chaturmas as a hard wedding
blocker. None is in knowledge/*.md. The astro-auditor's replacement wording is applied.

A phrase test: it catches only the wordings it names, not every possible rewording. The scan covers the two
note fields only, because the bodies (significance, observance) still carry text that slices 3 (#1778) and 4
(#1779) own. The Hindi is a plain-language draft that wants a Hindi reader; no gate checks Hindi grammar, so
only its script is asserted here.
"""
from __future__ import annotations

import html
import re
from datetime import date

import pytest

from astro_ai import festivals
from astro_ai.festival_registry import FESTIVALS

# Lowercase; Devanagari as is. devshayani-ekadashi has no banned phrase: its claim is kept, now labelled.
_NEEDLES = {
    "nag-panchami": ("kaal sarp", "rahu-ketu", "कालसर्प", "राहु-केतु", "remed"),
    "guru-purnima": ("jupiter", "energy", "strongest", "गुरु ग्रह", "ऊर्जा"),
    "sharad-purnima": ("sixteen kalas", "fullest", "सोलह कलाओं"),
    "holi": ("spring", "वसन्त", "victory of good"),
    "hanuman-jayanti": ("especially powerful", "फलदायी", "पाठ करें"),
    "dussehra": ("start anything new", "blessing of dharma", "आशीर्वाद"),
    "rishi-panchami": ("plough", "हल से"),
    "devshayani-ekadashi": (),
}

# Kept customs: without these the absence test would pass on an emptied note. (EN, HI) keywords per slug.
_KEPT = {
    "nag-panchami": (("naga", "milk"), ()),
    "guru-purnima": (("gurus",), ()),
    "sharad-purnima": (("kojagari", "kheer", "lakshmi"), ()),
    "holi": (("holika dahan",), ()),
    "hanuman-jayanti": (("chalisa",), ()),
    "dussehra": (("effigies",), ()),
    "rishi-panchami": (("sapta rishi", "restricted diet"), ()),
    "devshayani-ekadashi": (
        ("chaturmas", "by regional custom", "confirm with your priest"),
        ("क्षेत्रीय प्रथा", "पुरोहित"),
    ),
}
assert set(_NEEDLES) == set(_KEPT)


def _row(slug):
    return next(f for f in FESTIVALS if f.slug == slug)


@pytest.mark.parametrize("slug", sorted(_NEEDLES))
def test_banned_phrases_are_absent_from_the_notes(slug):
    f = _row(slug)
    text = (f.note_en + " " + f.note_hi).lower()
    for needle in _NEEDLES[slug]:
        assert needle not in text, (slug, needle)


@pytest.mark.parametrize("slug", sorted(_KEPT))
def test_the_custom_each_note_states_is_kept(slug):
    """A phrase test, not a proof: it fails only for the keywords named here."""
    f = _row(slug)
    en_keywords, hi_keywords = _KEPT[slug]
    for keyword in en_keywords:
        assert keyword in f.note_en.lower(), (slug, keyword)
    for keyword in hi_keywords:
        assert keyword in f.note_hi, (slug, keyword)


@pytest.mark.parametrize("slug", sorted(_NEEDLES))
def test_changed_notes_are_populated_and_hindi_is_devanagari(slug):
    """An emptied or spliced note would feed a broken festival line to the rashifal prompt."""
    f = _row(slug)
    assert len(f.note_en.strip()) > 20, f.note_en
    assert f.note_en == f.note_en.strip() and "  " not in f.note_en
    assert re.search(r"[ऀ-ॿ]", f.note_hi), f.note_hi
    assert len(f.note_hi.strip()) > 10, f.note_hi
    assert f.note_hi == f.note_hi.strip() and "  " not in f.note_hi


@pytest.mark.parametrize("slug", sorted(_NEEDLES))
def test_the_prompt_and_email_table_carries_the_new_notes(slug):
    """festivals.py flattens the registry for llm.py and the emails; each dated entry must carry the row's note."""
    f = _row(slug)
    seen = 0
    for year, iso in f.dates.items():
        entries = [e for e in festivals.FESTIVALS_BY_DATE[year][iso] if e["slug"] == slug]
        assert len(entries) == 1, (slug, iso)
        assert entries[0]["note_en"] == f.note_en and entries[0]["note_hi"] == f.note_hi, (slug, iso)
        seen += 1
    assert seen, slug


_READING_DATES = (date(2026, 12, 9), date(2027, 1, 1), date(2027, 7, 1), date(2027, 12, 1))


def test_the_hindi_festivals_card_renders_the_new_notes(client, monkeypatch):
    from astro_ai import festival_registry as _fest_reg
    from astro_ai.routes import festivals as festivals_route

    rendered: set[str] = set()
    for d in _READING_DATES:
        monkeypatch.setattr(festivals_route, "reading_today", lambda d=d: d)
        r = client.get("/festivals?lang=hi")
        assert r.status_code == 200, d
        page = html.unescape(r.text)
        for _fest_date, f in _fest_reg.upcoming(d):
            if f.slug in _NEEDLES:
                assert f.note_hi in page, (d, f.slug)
                rendered.add(f.slug)
    assert rendered == set(_NEEDLES), sorted(set(_NEEDLES) - rendered)
