"""#1783 (#1764 slice 5) + #1794 item 1: makar-sankranti and pongal stop prescribing a time and a
rite, two notes stop repeating the festival's name, and one /learn sentence stops calling a
reckoning a window.

The auditor's ruling: the bath is "traditionally" kept, with no "at sunrise" and no "arghya" (the
page itself says it gives no time window); Pongal's first serving to Surya is labelled "By household
custom ... practice varies" and "boiling over is the point" goes; the significance thanks the
harvest, "in which Surya and the cattle are honoured", not "the rain"; the Tamil saying is quoted
and glossed. nag-panchami and sharad-purnima notes lead with the festival's own name, and llm.py
builds "Today is {name} -- {note}", so the line said it twice (#1794 item 1).

#1953 later removed the Pongal household-custom lines this docstring describes (no source in knowledge/*.md);
test_pongal_first_serving_is_labelled_a_household_custom now guards the label and the disclosure
sentence that replaced them.

A phrase test: it catches only the wordings it names. The Hindi is a plain-language draft that wants
a Hindi reader; no gate checks Hindi grammar, so only its script and the labels are asserted.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

import pytest

from astro_ai import festival_registry
from astro_ai.festival_registry import FESTIVALS

_TEMPLATES = Path(festival_registry.__file__).parent / "templates" / "learn"


def _row(slug):
    return next(f for f in FESTIVALS if f.slug == slug)


def _body(f):
    return " ".join((f.note_en, f.note_hi, f.significance, f.observance, f.observance_window)).lower()


# Lowercase, scanned over the row's note, significance, observance and window.
_BANNED = {
    "makar-sankranti": ("bathe early", "arghya", "at sunrise"),
    "pongal": ("thanksgiving to surya, to the rain", "boiling over is the point", "set outdoors at sunrise"),
}


@pytest.mark.parametrize("slug", sorted(_BANNED))
def test_banned_phrases_are_absent(slug):
    text = _body(_row(slug))
    for needle in _BANNED[slug]:
        assert needle not in text, (slug, needle)


def test_makar_sankranti_bath_is_labelled_a_tradition():
    f = _row("makar-sankranti")
    assert f.observance.startswith("Traditionally the day begins with an early bath, at a river where one can be reached, and an offering of water to the Sun. ")


def test_pongal_first_serving_is_labelled_a_household_custom():
    """#1953: the household-custom lines (first serving to Surya, Pongalo, the Tamil saying) had no source in
    knowledge/*.md and were removed, so this now guards the label rather than the custom: if the row ever
    mentions the first serving again it must carry the #1783 label, and the disclosure sentence stays."""
    f = _row("pongal")
    if "first serving" in f.observance:
        assert "By household custom" in f.observance and "practice varies" in f.observance
    assert f.observance == ("This site's corpus has no statement of how Pongal is kept, so no custom is given "
                            "here; a Tamil almanac or temple is the place to read one.")
    for gone in ("Surya", "thanksgiving", "Thai pirandhaal"):
        assert gone not in f.observance + " " + f.significance, gone


# The auditor's four note strings, exact: a reword needs a new ruling, not a quiet edit.
_NOTES = {
    "nag-panchami": (
        "Kept as the worship of the Nagas; by custom, milk is offered at a Naga image or an anthill.",
        "नागों की पूजा का दिन; प्रथा के अनुसार नाग प्रतिमा या बाँबी पर दूध अर्पित किया जाता है।",
    ),
    "sharad-purnima": (
        "The Ashwina full moon night; by custom kheer is left in the moonlight, and many keep the "
        "Kojagari night vigil (jagaran) for Lakshmi.",
        "आश्विन पूर्णिमा की रात; प्रथा के अनुसार खीर चाँदनी में रखी जाती है और कई लोग लक्ष्मी हेतु "
        "कोजागरी जागरण करते हैं।",
    ),
}


@pytest.mark.parametrize("slug", sorted(_NOTES))
def test_the_two_notes_are_the_rulings_exact_copy_and_labelled(slug):
    f = _row(slug)
    assert (f.note_en, f.note_hi) == _NOTES[slug]
    assert "by custom" in f.note_en
    assert "प्रथा के अनुसार" in f.note_hi
    assert re.search(r"[ऀ-ॿ]", f.note_hi)
    assert "  " not in f.note_en and "  " not in f.note_hi


# #1794 item 1. Stems, not first words: "nag" is inside "Nagas", which the note rightly keeps.
_NAME_STEMS = {"nag-panchami": ("panchami", ("पञ्चमी", "पंचमी")),
               "sharad-purnima": ("sharad", ("शरद",))}


def _signal_line(slug, lang):
    """The festival line exactly as llm.py builds it, from the dated entry festivals.py serves."""
    from types import SimpleNamespace

    from astro_ai import festivals, llm

    f = _row(slug)
    year, iso = next(iter(f.dates.items()))
    entry = next(e for e in festivals.FESTIVALS_BY_DATE[year][iso] if e["slug"] == slug)
    signals = llm._build_rashifal_day_signals(SimpleNamespace(planets=[]), iso, lang, None, entry)
    line = next(s for s in signals if s.startswith("Today is "))
    return f, entry, line


@pytest.mark.parametrize("slug", sorted(_NAME_STEMS))
def test_the_note_does_not_repeat_the_festival_name(slug):
    en_stem, hi_stems = _NAME_STEMS[slug]
    f, entry, line = _signal_line(slug, "en")
    assert f.note_en == entry["note_en"]
    assert line.lower().count(en_stem) == 1, line
    assert en_stem in f.name_en.lower() and en_stem not in f.note_en.lower()
    _, _, hi_line = _signal_line(slug, "hi")
    for stem in hi_stems:
        assert stem not in f.note_hi, (slug, stem)
    assert f.note_hi in hi_line and f.name_hi in hi_line


# /learn page parity: the page and the registry row say the same thing about the day.
def test_the_makar_sankranti_page_matches_the_registry(client):
    r = client.get("/learn/makar-sankranti-2027/")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert "an early bath, at a river where one can be reached, and an offering of water to the Sun." in page
    assert "offering of water to the Sun at sunrise" not in page
    # #1953: the Pongal household-custom bullet and the Magh Bihu paragraph left the page with the registry lines.
    for gone in ("By household custom", "Pongalo", "Magh Bihu"):
        assert gone not in page, gone


def test_the_makar_sankranti_template_has_no_sunrise_bath():
    src = (_TEMPLATES / "makar-sankranti-2027.html").read_text(encoding="utf-8")
    assert "Sun at sunrise" not in src
    assert "an offering of water to the Sun." in src


def test_maha_shivratri_page_calls_the_window_a_reckoning_in_one_sentence(client):
    r = client.get("/learn/maha-shivratri-2027/")
    assert r.status_code == 200
    start = r.text.index("<article")
    text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", r.text[start: r.text.index("</article>", start)])))
    assert "names the observance window" not in text
    assert text.lower().count("nishita") == 1
    sentence = next(s for s in text.split(". ") if "nishita" in s.lower())
    assert "festival table gives the almanac reckoning for the night as nishita" in sentence
    assert "00:32" in sentence
    assert "an approximation made on this site, not a sourced hour" in sentence
