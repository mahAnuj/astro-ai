"""#1764 slice 1: four /festivals rows and the card label stop asserting what the learn pages were ruled not to.

#1749 shipped /learn pages for Vasant Panchami, Maha Shivratri and Makar Sankranti with the astro-auditor's
rulings: a rite is described as a custom, never as an instruction, an efficacy or a classical authority, and
no puja time is given. The registry rows behind the /festivals cards still carried those sentences ("No fast
is prescribed", "Auspicious for new starts", "the four prahar", "nirjala to a phalahar diet", "Wear yellow ...
kesari sweets"). None is in knowledge/*.md, which holds no festival-ritual material at all. `note_en` and
`note_hi` also feed the rashifal prompt (llm.py `Today is {name} -- {note}`), so they are held to the same line.

The card label "observance window: madhyahna" read as a puja time. The values are Drik Panchang's rules for
choosing the civil day, so the label is now "almanac reckoning" (the field stays: it is the date's audit trail).

A phrase test: it catches the wordings it names, not every possible rewording. The Hindi is a plain-language
draft and wants a Hindi reader; no gate checks Hindi grammar, so only its script is asserted here.
"""
from __future__ import annotations

import html
import re
from datetime import date
from pathlib import Path

import pytest

from astro_ai.festival_registry import FESTIVALS

_LEARN = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates" / "learn"

# Lowercase; Devanagari as is. Bare "nishita" and bare "music" are deliberately NOT banned: the first is the
# pinned observance_window value, the second is a word of the ruled observance line ("musical instruments").
_NEEDLES = {
    "vasant-panchami": (
        "belongs to saraswati", "speech", "mustard", "saffron", "kesari", "wear yellow", "tools of one",
        "left unused", "music, and arts", "संगीत", "धारण करें",
    ),
    "maha-shivratri": (
        "greatest of the twelve", "dark night just before", "classical", "puranas", "parvati", "jyotirlinga",
        "stillness", "nirjala", "phalahar", "abhishek", "bel patra", "prahar", "nishita kala", "held most",
        "mahamrityunjaya", "final puja", "stay awake", "महानिशा", "प्रहर",
    ),
    "makar-sankranti": (
        "no fast is prescribed", "feast day", "held to carry", "शुभ",
    ),
    "pongal": (
        "no fast is kept", "it is a feast",
    ),
}
# The sibling page's own banned set (tests/test_makar_sankranti_2027_claims.py BANNED), copied locally: the row
# is held to the page's standard, and one test file must not import another.
_MAKAR_PAGE_BANNED = re.compile(r"punya|auspicious|remed|phala|classically")

# Kept customs: without these the absence test above would pass on an emptied row. `page` is the learn page
# that must also carry the keyword, so a custom cannot be dropped from one surface and kept on the other.
_KEPT = {
    "vasant-panchami": (
        "vasant-panchami-2027.html",
        ("saraswati", "first writing", "yellow", "regional almanac custom", "no book this site holds names it",
         "panchak"),
        ("saraswati", "first writing", "yellow"),
    ),
    "maha-shivratri": (
        "maha-shivratri-2027.html",
        ("krishna chaturdashi", "night of shiva", "om namah shivaya", "vigil"),
        ("krishna chaturdashi", "night of shiva", "om namah shivaya", "vigil"),
    ),
    "makar-sankranti": (
        "makar-sankranti-2027.html",
        ("capricorn", "uttarayan", "kite", "til"),
        ("capricorn", "uttarayan", "kite", "til"),
    ),
    # No "pongal" entry since #1953: its custom lines (Pongalo, Surya) were unsourced and are gone, so there is
    # no kept custom to require. tests/test_festival_copy_1953.py asserts the disclosure sentence instead.
}


def _row(slug):
    return next(f for f in FESTIVALS if f.slug == slug)


def _text(f):
    return " ".join([f.note_en, f.note_hi, f.significance, f.observance_window, f.observance]).lower()


@pytest.mark.parametrize("slug", sorted(_NEEDLES))
def test_banned_phrases_are_absent_from_the_four_rows(slug):
    text = _text(_row(slug))
    for needle in _NEEDLES[slug]:
        assert needle not in text, (slug, needle)
    if slug == "makar-sankranti":
        assert not _MAKAR_PAGE_BANNED.search(text), _MAKAR_PAGE_BANNED.search(text)


@pytest.mark.parametrize("slug", sorted(_KEPT))
def test_required_customs_are_kept_and_tied_to_the_learn_page(slug):
    """A phrase test, not a proof: it fails only for the keywords named here."""
    page_name, row_keywords, page_keywords = _KEPT[slug]
    f = _row(slug)
    copy = (f.significance + " " + f.observance).lower()
    for keyword in row_keywords:
        assert keyword in copy, (slug, keyword)
    if page_name:
        page = re.sub(r"\{#.*?#\}", "", (_LEARN / page_name).read_text(encoding="utf-8"), flags=re.S).lower()
        for keyword in page_keywords:
            assert keyword in page, (slug, keyword)


@pytest.mark.parametrize("slug", ["vasant-panchami", "maha-shivratri", "makar-sankranti"])
def test_changed_notes_are_populated_and_hindi_is_devanagari(slug):
    """An emptied note would feed an empty festival line to the rashifal prompt."""
    f = _row(slug)
    assert len(f.note_en.strip()) > 20, f.note_en
    assert f.note_en == f.note_en.strip() and "  " not in f.note_en
    assert re.search(r"[ऀ-ॿ]", f.note_hi), f.note_hi
    assert f.note_hi == f.note_hi.strip() and "  " not in f.note_hi


def test_no_sentence_splice_in_the_four_rows():
    """Dropping a sentence from an implicitly concatenated literal can glue words or double a space."""
    for slug in _NEEDLES:
        f = _row(slug)
        for field in (f.significance, f.observance):
            assert "  " not in field, (slug, field)
            assert not re.search(r"[a-z][.;]\w", field), (slug, field)
            assert field == field.strip() and field.endswith("."), (slug, field)


# The four reading dates reach all 40 registry slugs between them (measured 2026-12-09: 13, 32, 14 and 14 rows
# on the page); the test asserts the union so it cannot silently cover fewer rows.
_READING_DATES = (date(2026, 12, 9), date(2027, 1, 1), date(2027, 7, 1), date(2027, 12, 1))
_TITLE = 'title="How the almanac picks this civil day. Not a puja time."'


def test_the_festivals_card_labels_the_window_as_almanac_reckoning(client, monkeypatch):
    from markupsafe import escape

    from astro_ai import festival_registry as _fest_reg
    from astro_ai.routes import festivals as festivals_route

    rendered: set[str] = set()
    for d in _READING_DATES:
        monkeypatch.setattr(festivals_route, "reading_today", lambda d=d: d)
        r = client.get("/festivals")
        assert r.status_code == 200, d
        page = r.text
        # With the colon on purpose: the bare phrase still appears in the dussehra row's body copy ("The
        # observance window is aparahna"), which belongs to #1778 (slice 3). Tighten to the bare phrase there.
        assert "observance window:" not in page.lower(), d
        assert _TITLE in page, d
        for _fest_date, f in _fest_reg.upcoming(d):
            if f.observance_window:
                assert f"almanac reckoning: {escape(f.observance_window)}" in page, (d, f.slug)
            rendered.add(f.slug)
    assert rendered == {f.slug for f in FESTIVALS}, sorted({f.slug for f in FESTIVALS} - rendered)


def test_the_label_is_english_on_the_hindi_page_by_design(client, monkeypatch):
    """rule, significance and observance are English on purpose (routes/festivals.py), and so is this label."""
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 1, 1))
    r = client.get("/festivals?lang=hi")
    assert r.status_code == 200
    assert "almanac reckoning:" in r.text
    assert "observance window:" not in r.text.lower()
    # The card must really be the Hindi render, or the English label proves nothing about it.
    assert "सूर्य का मकर राशि में प्रवेश — उत्तरायण आरम्भ।" in r.text
    assert html.unescape(r.text).count("नदी-स्नान, दान और तिल-गुड़ इस दिन की प्रथाएँ हैं।") >= 1
