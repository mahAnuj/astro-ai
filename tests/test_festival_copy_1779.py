"""#1764 slice 4 (#1779): Kaal Sarp, menstruation and pitru claims leave four /festivals rows, and six
`observance_window` values stop reading as times of worship.

nag-panchami said the day is "the one usually prescribed for Kaal Sarp yoga and for Rahu-Ketu remedies" (against
knowledge/vedic_reference.md L651-659 and L1299) and a "classical offering"; rishi-panchami attributed a
menstruation prayaschitta to "older codes"; pitru-paksha and mahalaya-amavasya said "the pitrs are near ... what
is offered reaches them", gave "the kutup muhurat ... the classical window", and counted the fortnight as sixteen
days (the registry's own dates are 14 or 15 civil days). The pitru-paksha NOTES also said "No new beginnings", and
`note_en` / `note_hi` are the one registry text the rashifal prompt reads. None of it is in knowledge/*.md.
Six `observance_window` values ("aparahna (kutup muhurat)", "sandhya arghya at sunset ...", "Lakshmi Puja", ...)
named a worship time on a card whose label says the field only picks the civil day; they are now plain selectors.

A phrase test: it catches only the wordings it names, not every possible rewording. Unlike the slice-2 test it
scans the notes AND the bodies of the four rows. "classical" is banned on those four rows only: diwali, narak
and chhath bodies carry slice 3 (#1778) text. The Hindi is a plain-language draft that wants a Hindi reader; no
gate checks Hindi grammar, so only its script is asserted.
"""
from __future__ import annotations

import html
import json
import re
from datetime import date
from pathlib import Path

import pytest

from astro_ai import festivals
from astro_ai.festival_registry import FESTIVALS

# Lowercase; Devanagari as is. Scanned over note_en + note_hi + significance + observance + observance_window.
_NEEDLES = {
    "nag-panchami": (
        "kaal sarp", "rahu-ketu", "head and tail", "chhaya", "classical", "named in the puranas",
        "never poured", "कालसर्प",
    ),
    "rishi-panchami": (
        "prayaschitta", "menstru", "older codes", "read plainly", "classically", "only what the plough",
        "arundhati sahita", "saptarishi mantra", "distinguishing rule", "हल से",
    ),
    "pitru-paksha": (
        "kutup", "pitrs are near", "reaches them", "classical", "sixteen", "no new beginnings",
        "offer tarpan", "सोलह", "नया शुभ कार्य नहीं",
    ),
    "mahalaya-amavasya": ("kutup", "classical", "auspicious", "the day that covers"),
}

# Kept customs: without these the absence test would pass on an emptied row. (EN, HI) keywords per slug.
_KEPT = {
    "nag-panchami": (("anthill", "live snake", "milk"), ()),
    "rishi-panchami": (
        ("sapta rishi", "kept largely by women as a vrat", "gratitude to the rishis", "madhyahna",
         "sama ke chawal", "restricted diet"),
        (),
    ),
    "pitru-paksha": (
        ("tarpan", "kusha", "aparahna", "by common practice", "many also keep restraints", "remembering"),
        ("श्राद्ध", "तर्पण"),
    ),
    # #2087: the row was stripped to what Drik prints and a no-source line, so the kept customs are now the attribution
    # (the stronger bans are in test_festival_copy_2087).
    "mahalaya-amavasya": (("drik panchang", "new moon", "no source"), ()),
}
assert set(_NEEDLES) == set(_KEPT)

_WINDOWS = {
    "narak-chaturdashi": "Chaturdashi tithi, as listed by Drik Panchang (New Delhi)",
    "diwali": "pradosh (dusk), Amavasya prevailing",
    "chhath-puja": "Shashthi tithi, as listed by Drik Panchang (New Delhi)",
    "pitru-paksha": "aparahna, Pratipada prevailing",
    "mahalaya-amavasya": "Amavasya tithi, as listed by Drik Panchang (New Delhi)",
    "raksha-bandhan": "sunrise, Purnima prevailing",
}

_EXPECTED_JSON = Path(__file__).parent / "festival_dates_expected.json"


def _row(slug):
    return next(f for f in FESTIVALS if f.slug == slug)


def _all_text(f):
    return " ".join((f.note_en, f.note_hi, f.significance, f.observance, f.observance_window)).lower()


@pytest.mark.parametrize("slug", sorted(_NEEDLES))
def test_banned_phrases_are_absent_from_the_four_rows(slug):
    text = _all_text(_row(slug))
    for needle in _NEEDLES[slug]:
        assert needle not in text, (slug, needle)


@pytest.mark.parametrize("slug", sorted(_KEPT))
def test_the_custom_each_row_states_is_kept(slug):
    """A phrase test, not a proof: it fails only for the keywords named here."""
    f = _row(slug)
    en_keywords, hi_keywords = _KEPT[slug]
    en = (f.note_en + " " + f.significance + " " + f.observance + " " + f.observance_window).lower()
    for keyword in en_keywords:
        assert keyword in en, (slug, keyword)
    for keyword in hi_keywords:
        assert keyword in f.note_hi, (slug, keyword)


@pytest.mark.parametrize("slug", sorted(_NEEDLES))
def test_no_sentence_splice_in_the_changed_copy(slug):
    """Dropping a sentence from an implicitly concatenated literal can glue words or double a space."""
    f = _row(slug)
    for field in (f.significance, f.observance):
        assert "  " not in field, (slug, field)
        assert not re.search(r"[a-z][.;]\w", field), (slug, field)
        assert field == field.strip() and field.endswith("."), (slug, field)
    for note in (f.note_en, f.note_hi):
        assert "  " not in note, (slug, note)
        assert note == note.strip() and len(note) > 10, (slug, note)
    assert re.search(r"[ऀ-ॿ]", f.note_hi), f.note_hi


@pytest.mark.parametrize("slug", sorted(_WINDOWS))
def test_the_six_windows_are_the_date_selectors(slug):
    """The registry value and the JSON table the kalabhairav test also reads must both be the pure selector."""
    assert _row(slug).observance_window == _WINDOWS[slug], slug
    table = json.loads(_EXPECTED_JSON.read_text(encoding="utf-8"))["festivals"]
    assert table[slug]["observance_window"] == _WINDOWS[slug], slug


def test_no_observance_window_reads_as_a_worship_time():
    """The card labels the window 'almanac reckoning ... not a puja time'; no value may contradict that."""
    banned = ("puja", "arghya", "snan", "abhyanga", "muhurat", "chandrodaya", "bhadra", "kutup")
    for f in FESTIVALS:
        window = f.observance_window.lower()
        for word in banned:
            assert word not in window, (f.slug, word, f.observance_window)


@pytest.mark.parametrize("slug", sorted(_WINDOWS))
def test_gate_b_window_prefix_unchanged(slug):
    """verify_lunar_observances.py Gate B tightens any window starting 'sunrise' to offset (0,).

    Only raksha-bandhan may start with it (#1807: Purnima prevails at sunrise on all three dates, checked 3 of
    3 against Drik and by recompute, so Gate B demanding offset 0 is true); the other five must not."""
    starts = _row(slug).observance_window.startswith("sunrise")
    assert starts == (slug == "raksha-bandhan"), slug


@pytest.mark.parametrize("slug", sorted(_NEEDLES))
def test_the_prompt_and_email_table_carries_the_notes(slug):
    """festivals.py flattens the registry for llm.py and the emails; each dated entry must carry the row's note."""
    f = _row(slug)
    seen = 0
    for year, iso in f.dates.items():
        entries = [e for e in festivals.FESTIVALS_BY_DATE[year][iso] if e["slug"] == slug]
        assert len(entries) == 1, (slug, iso)
        assert entries[0]["note_en"] == f.note_en and entries[0]["note_hi"] == f.note_hi, (slug, iso)
        assert re.search(r"[ऀ-ॿ]", entries[0]["note_hi"]), (slug, iso)
        seen += 1
    assert seen, slug


# Each a few days before the row's 2027 date, so upcoming() still lists the card.
_READING_DATES = (date(2027, 8, 1), date(2027, 8, 30), date(2027, 9, 10), date(2027, 9, 25))


def test_the_festivals_page_renders_the_new_copy_and_windows(client, monkeypatch):
    from astro_ai import festival_registry as _fest_reg
    from astro_ai.routes import festivals as festivals_route

    rendered: set[str] = set()
    for d in _READING_DATES:
        monkeypatch.setattr(festivals_route, "reading_today", lambda d=d: d)
        r = client.get("/festivals")
        assert r.status_code == 200, d
        page = html.unescape(r.text)
        for _fest_date, f in _fest_reg.upcoming(d):
            if f.slug in _NEEDLES:
                assert f.significance in page, (d, f.slug)
                assert f.observance in page, (d, f.slug)
                assert f"almanac reckoning: {f.observance_window}" in page, (d, f.slug)
                rendered.add(f.slug)
    assert rendered == set(_NEEDLES), sorted(set(_NEEDLES) - rendered)


def test_the_hindi_festivals_card_renders_the_pitru_paksha_note(client, monkeypatch):
    from astro_ai import festival_registry as _fest_reg
    from astro_ai.routes import festivals as festivals_route

    d = date(2027, 9, 10)
    monkeypatch.setattr(festivals_route, "reading_today", lambda: d)
    r = client.get("/festivals?lang=hi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    f = _row("pitru-paksha")
    assert any(x.slug == "pitru-paksha" for _d, x in _fest_reg.upcoming(d))
    assert f.note_hi in page
