"""#1764 slice 3 (#1778): "classically", "No fast is ..." and "prescribed" leave the body copy of ten
/festivals rows.

holi, akshaya-tritiya, ganga-dussehra, guru-purnima, onam, ganesh-chaturthi, navratri, dussehra,
sharad-purnima and diwali said "classically", "the classical texts say", "the classical
instruction", "No fast is prescribed/kept", "the prescribed window" or "the observance window is aparahna". None
of it is in knowledge/*.md: the only sourced festival selector is tithi-at-sunrise (vedic_reference.md section
29.6). Each sentence is now a labelled custom ("by custom", "commonly", "the almanac gives") or gone.

A phrase test: it catches only the wordings it names, not every possible rewording. `significance` and
`observance` have no Hindi twin, and every `note_hi` was already clean after slices 1-2, so no Hindi text
changed here; only its script is asserted. `observance_window`, `rule` and the dates are not touched and are
not scanned for "classical" (the `rule` text is date reckoning).

govardhan-puja left the per-row tables in #2048 slice 32: its whole copy was replaced by the Drik attribution and a
no-source line (tests/test_festival_copy_2048_govardhan.py pins it field by field), so the pins for the old wording
("a lesson often drawn", "annakut", "sustenance comes from") have nothing left to find (same move as #2087).
"""
from __future__ import annotations

import html
import re
from datetime import date

import pytest

from astro_ai.festival_registry import FESTIVALS

_SLUGS = (
    "holi", "akshaya-tritiya", "ganga-dussehra", "guru-purnima", "onam", "ganesh-chaturthi",
    "navratri", "dussehra", "sharad-purnima", "diwali",
)

# Standing rule: no row, any text field, claims a classical authority or a negative prescription.
_GLOBAL_BANNED = ("classical", "no fast is", "prescribed")

# Lowercase. The one allowed use of a banned word, keyed by slug (see the test below).
_ALLOWED_CLASSICAL = {"govardhan-puja": "the classical table's numbering"}

# Lowercase. Each is a pre-fix wording; scanned over note_en + note_hi + significance + observance + window.
_NEEDLES = {
    "holi": ("closes the winter", "harvest season", "avoiding bhadra", "prescribed window"),
    "akshaya-tritiya": ("commercial custom", "daan is the prescribed", "classical instruction"),
    "ganga-dussehra": (
        "ten faults", "texts say", "carries where the river", "giving rather than abstaining",
        "tradition is explicit",
    ),
    "guru-purnima": ("classical sense",),
    "onam": ("no fast is kept",),
    "ganesh-chaturthi": ("classical recitation",),
    "navratri": ("prescribed pratipada", "classically it is"),
    "dussehra": ("observance window is aparahna", "late afternoon"),
    "sharad-purnima": ("sixteen of its kalas", "classical texts", "most transparent", "one night of the year"),
    "diwali": ("classical instruction", "sthir lagna preferred", "performed in the pradosh window"),
}

# Kept customs: without these the absence test would pass on an emptied row.
_KEPT = {
    "holi": ("holika dahan", "gujiya", "levelling of age", "by custom, the pyre", "clear of bhadra"),
    "akshaya-tritiya": ("customary act", "buying gold", "daan is the customary act"),
    "ganga-dussehra": ("giving is the day's custom", "ten is the number", "arghya"),
    "guru-purnima": ("understood widely", "vyasa"),
    "onam": ("pookalam", "pulikali", "onasadya"),
    "ganesh-chaturthi": ("commonly recited", "visarjan", "modak"),
    "navratri": ("kept as a stretch of discipline", "pratipada window the almanac gives", "ghatasthapana"),
    "dussehra": ("shami puja", "effigies", "regional almanac custom"),
    "sharad-purnima": ("kojagari", "ko jagarti", "kheer"),
    "diwali": ("almanac gives a pradosh window", "tidy home", "diyas"),
}
assert set(_NEEDLES) == set(_KEPT) == set(_SLUGS)

# upcoming() lists a six-month window; the two dates together cover all ten rows (asserted below).
_READING_DATES = (date(2027, 3, 1), date(2027, 5, 1))


def _row(slug):
    return next(f for f in FESTIVALS if f.slug == slug)


def _all_text(f):
    return " ".join((f.note_en, f.note_hi, f.significance, f.observance, f.observance_window)).lower()


def test_no_festival_row_says_classical_or_prescribed():
    """Every row, not only the ten: the standing rule is that no card body or note borrows an authority."""
    for f in FESTIVALS:
        text = _all_text(f)
        # #2048 slice 32: ONE phrase, in ONE row, is allowed. govardhan-puja's significance names "the classical table's
        # numbering" because that is where Pratipada is the 1st of 30 tithis (vedic_reference.md Table 3, L2129); it
        # borrows no authority for a custom. Exactly this phrase, nowhere else: tests/test_festival_copy_2048_govardhan.py
        # pins that it is the row's only "classical".
        text = text.replace(_ALLOWED_CLASSICAL.get(f.slug, "\0"), "")
        for needle in _GLOBAL_BANNED:
            assert needle not in text, (f.slug, needle)


@pytest.mark.parametrize("slug", _SLUGS)
def test_row_specific_phrases_are_absent(slug):
    text = _all_text(_row(slug))
    for needle in _NEEDLES[slug]:
        assert needle not in text, (slug, needle)


@pytest.mark.parametrize("slug", _SLUGS)
def test_the_custom_each_row_states_is_kept(slug):
    """A phrase test, not a proof: it fails only for the keywords named here."""
    f = _row(slug)
    en = (f.note_en + " " + f.significance + " " + f.observance).lower()
    for keyword in _KEPT[slug]:
        assert keyword in en, (slug, keyword)


@pytest.mark.parametrize("slug", _SLUGS)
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


def test_the_festivals_page_renders_the_new_copy(client, monkeypatch):
    from astro_ai import festival_registry as _fest_reg
    from astro_ai.routes import festivals as festivals_route

    rendered: set[str] = set()
    for d in _READING_DATES:
        monkeypatch.setattr(festivals_route, "reading_today", lambda d=d: d)
        r = client.get("/festivals")
        assert r.status_code == 200, d
        page = html.unescape(r.text)
        assert not re.search(r"classically|no fast is|prescribed", page, re.IGNORECASE), d
        for _fest_date, f in _fest_reg.upcoming(d):
            if f.slug in _SLUGS:
                assert f.significance in page, (d, f.slug)
                assert f.observance in page, (d, f.slug)
                rendered.add(f.slug)
    assert rendered == set(_SLUGS), sorted(set(_SLUGS) - rendered)
