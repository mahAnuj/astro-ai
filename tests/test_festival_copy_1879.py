"""#1879 (follow-up to #1764 / #1749 slice 14): the gita-jayanti and dattatreya-jayanti rows stop asserting what no
held source carries.

gita-jayanti told users on /festivals, and the rashifal prompt and daily email through `note_en` / `note_hi`, that the
Gita was spoken at Kurukshetra, that the Ekadashi fast is kept "with no grains or beans, and parana the next
morning", the Gita recital and ISKCON centres. dattatreya-jayanti carried a three-faced deity, "teacher of teachers",
four states, a Purnima "that holds at dusk", Ganagapur and Narasobawadi, kirtan, a fast, the Guru Charitra and
Avadhuta Gita and a river bath. None of it is in knowledge/*.md (0 hits for gita, mokshada, kurukshetra, pradosh;
Dattatreya appears only as a Jupiter-remedy deity name). The astro-auditor's replacement wording is applied: the
date and the tithi as Drik Panchang (New Delhi) prints them, the 11th / 15th tithi (vedic_reference.md Rao Table 3),
and a one-line no-source statement for the observance.

A phrase test: it catches only the wordings it names, not every possible rewording. The Hindi is the auditor's
plain-language draft and is UNREVIEWED by a Hindi speaker; no gate checks Hindi grammar, so only its script and
the absence of the old claims are asserted here. `observance_window="pradosh, Purnima prevailing"` is Drik's
reckoning label, pinned by scripts/verify_lunar_observances.py, and is deliberately left alone.
"""
from __future__ import annotations

import html
import re
from datetime import date

import pytest

from astro_ai import festivals
from astro_ai.festival_registry import FESTIVALS

_SLUGS = ("gita-jayanti", "dattatreya-jayanti")

# Lowercase. Scanned over every user-facing text field of the row.
_BANNED_EN = {
    "gita-jayanti": (
        "kurukshetra", "arjuna", "krishna", "iskcon", "grains", "beans", "parana", "recital",
        "held to have been", "annual festival", "fast", "discourse",
    ),
    "dattatreya-jayanti": (
        "three-faced", "three faces", "teacher of teachers", "maharashtra", "karnataka", "gujarat", "andhra",
        "ganagapur", "narasobawadi", "guru charitra", "avadhuta", "kirtan", "river", "dusk", "pradosh",
        "kshaya", "birth day", "fast", "jupiter", "recital",
    ),
}
_BANNED_HI = {
    "gita-jayanti": ("कुरुक्षेत्र", "व्रत", "गीता पाठ"),
    "dattatreya-jayanti": ("त्रिमुखी", "अवधूत", "गुरुचरित्र", "जन्मदिवस"),
}
_FIELDS = ("note_en", "note_hi", "significance", "observance")

# What each row must still say, so emptying it cannot pass the banned list.
_KEPT = {
    "gita-jayanti": {
        "note_en": ("11th tithi", "drik panchang"),
        "significance": ("mokshada ekadashi", "drik panchang", "margashirsha", "11th tithi", "12 degrees"),
    },
    "dattatreya-jayanti": {
        "note_en": ("15th tithi", "drik panchang"),
        "significance": (
            "drik panchang", "margashirsha purnima", "15th tithi", "23 december", "24 december",
            "before sunrise", "neither day's sunrise", "no source for the rule",
        ),
    },
}
# #1794: the notes no longer open with the festival's name, so the Ekadashi / Purnima qualifier lives in the NAME
# (llm.py prints "Today is {name} — {note}"). Checked there so the words cannot silently vanish from the row.
_NAME_QUALIFIER = {
    "gita-jayanti": ("mokshada ekadashi", "मोक्षदा एकादशी"),
    "dattatreya-jayanti": ("margashirsha purnima", "मार्गशीर्ष पूर्णिमा"),
}
_KEPT_HI = {
    "gita-jayanti": ("11वीं तिथि", "दृक पंचांग"),
    "dattatreya-jayanti": ("15वीं तिथि", "दृक पंचांग"),
}


def _row(slug):
    return next(f for f in FESTIVALS if f.slug == slug)


@pytest.mark.parametrize("slug", _SLUGS)
def test_banned_phrases_are_absent_from_every_text_field(slug):
    f = _row(slug)
    en = " ".join(getattr(f, k) for k in ("note_en", "significance", "observance")).lower()
    for needle in _BANNED_EN[slug]:
        assert needle not in en, (slug, needle)
    hi = f.note_hi
    for needle in _BANNED_HI[slug]:
        assert needle not in hi, (slug, needle)


@pytest.mark.parametrize("slug", _SLUGS)
def test_what_each_row_still_says_is_kept(slug):
    """A phrase test, not a proof: it fails only for the keywords named here."""
    f = _row(slug)
    for field, words in _KEPT[slug].items():
        for word in words:
            assert word in getattr(f, field).lower(), (slug, field, word)
    for word in _KEPT_HI[slug]:
        assert word in f.note_hi, (slug, word)
    en_q, hi_q = _NAME_QUALIFIER[slug]
    assert en_q in f.name_en.lower(), (slug, en_q)
    assert hi_q in f.name_hi, (slug, hi_q)
    obs = f.observance.lower()
    assert "holds no source" in obs and "ask your priest" in obs, slug


@pytest.mark.parametrize("slug", _SLUGS)
def test_the_changed_fields_have_no_splice_and_hindi_is_devanagari(slug):
    f = _row(slug)
    for k in _FIELDS:
        text = getattr(f, k)
        assert text == text.strip() and text, (slug, k)
        assert "  " not in text, (slug, k)
        assert not re.search(r"[a-z][.;]\w", text), (slug, k)
    for k in ("significance", "observance"):
        assert getattr(f, k).endswith("."), (slug, k)
    assert len(f.note_en) > 20, slug
    assert f.note_en.endswith("."), slug
    assert re.search(r"[ऀ-ॿ]", f.note_hi), f.note_hi
    assert f.note_hi.endswith("।"), f.note_hi
    # the Hindi note is Hindi, not an English line pasted in: no Latin letters at all
    assert not re.search(r"[A-Za-z]", f.note_hi), f.note_hi


@pytest.mark.parametrize("slug", _SLUGS)
def test_the_unchanged_date_rule_and_window_fields_stay_as_they_were(slug):
    """Wording-only edit: the dates, the rule and Drik's reckoning label are pinned elsewhere; this catches a slip."""
    f = _row(slug)
    if slug == "gita-jayanti":
        assert f.dates == {2026: "2026-12-20", 2027: "2027-12-09", 2028: "2028-11-27"}
        assert (f.rule, f.observance_window) == ("Margashirsha Shukla Ekadashi", "sunrise")
    else:
        assert f.dates == {2026: "2026-12-23", 2027: "2027-12-13", 2028: "2028-12-01"}
        assert (f.rule, f.observance_window) == ("Margashirsha Purnima", "pradosh, Purnima prevailing")


@pytest.mark.parametrize("slug", _SLUGS)
def test_the_prompt_and_email_table_carries_the_new_notes(slug):
    """festivals.py flattens the registry for llm.py and the emails; each dated entry must carry the row's note."""
    f = _row(slug)
    seen = 0
    for year, iso in f.dates.items():
        entries = [e for e in festivals.FESTIVALS_BY_DATE[year][iso] if e["slug"] == slug]
        assert len(entries) == 1, (slug, iso)
        assert entries[0]["note_en"] == f.note_en and entries[0]["note_hi"] == f.note_hi, (slug, iso)
        seen += 1
    assert seen == 3, slug


def test_the_festivals_card_renders_the_new_text_and_not_the_old(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2026, 12, 15))
    r = client.get("/festivals")
    assert r.status_code == 200
    page = html.unescape(r.text)
    for slug in _SLUGS:
        f = _row(slug)
        assert f.significance in page, slug
        assert f.observance in page, slug
    low = page.lower()
    # not "iskcon": the hub's own method note names ISKCON-reckoned Ekadashi, which is not this row's copy
    for old in ("kurukshetra", "guru charitra", "avadhuta", "ganagapur", "narasobawadi"):
        assert old not in low, old


def test_the_hindi_festivals_card_renders_the_new_notes(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2026, 12, 15))
    r = client.get("/festivals?lang=hi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    for slug in _SLUGS:
        assert _row(slug).note_hi in page, slug
