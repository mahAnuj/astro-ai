"""#2048 slice 36: the tulsi-vivah registry row stops asserting what no held source carries, and its window stops contradicting its date.

The row told users on /panchang/2026-11-21, /panchang/2027-11-11 and /panchang/2028-10-29 (and /festivals, the daily email and the
rashifal prompt through `note_en` / `note_hi`) that Tulsi is married to Vishnu in shaligram form, that the day marks the start of
the wedding season and reopens the marriage calendar, that households without a daughter take on the merit of kanyadaan, and its
card gave a sugarcane mandap, a red chunri with bangles, a wedding sequence with mangalashtak at pradosh, amla and tamarind and an
Ekadashi fast. None of it is in knowledge/*.md (0 hits, word-bounded, for Tulsi, Tulasi, shaligram, kanyadaan, sugarcane,
mangalashtak and pradosh). data/ was absent, so every absence is against the 11 knowledge/*.md files only.

The window was "pradosh", which contradicts the date: chart._tithi_at (New Delhi, IST) has the Dwadashi running from Wed 10 Nov 2027
09:11:46 to Thu 11 Nov 10:07:44, so at Thursday's sunset (17:29:57) the tithi is already Trayodashi, while the sunrise rule gives
Thursday 11 November, the day Drik Panchang (New Delhi) prints "Tulasi Vivah, November 11, 2027 (Thursday), Kartika, Shukla
Dwadashi". The window is now "sunrise". Rule, name, dates and priority are unchanged; the slug was never in the abujha set.

A phrase test: it catches only the wordings it names. The Hindi note is the auditor's plain-language draft and is UNREVIEWED by a
Hindi speaker; only its script, closing danda and attribution words are asserted. Self-contained on purpose.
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

_SLUG = "tulsi-vivah"
_EXPECTED_JSON = Path(__file__).parent / "festival_dates_expected.json"

_NEW = {
    "name_en": "Tulsi Vivah",
    "name_hi": "तुलसी विवाह",
    "note_en": "Listed by Drik Panchang (New Delhi): the Dwadashi (12th) tithi of the Shukla paksha.",
    "note_hi": "दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की द्वादशी तिथि।",
    "rule": "Kartika Shukla Ekadashi/Dwadashi",
    "observance_window": "sunrise",
    "significance": (
        "Dwadashi is the twelfth tithi of the waxing Shukla paksha, the 12th of the 30 tithis when a lunar month is numbered "
        "from the waxing fortnight, and the tithi after Ekadashi. A tithi can begin partway through one civil day and end partway "
        "through the next, so the day listed here and the day on which the tithi is running at sunrise need not be the same. We "
        "cite no source for the customs of this day, so this card gives none."
    ),
    "observance": "We cite no source for how this day is observed, so this card does not say.",
    "dates": {2026: "2026-11-21", 2027: "2027-11-11", 2028: "2028-10-29"},
    "priority": 100,
}
_OLD = {
    "note_en": "Ceremonial marriage of Tulsi to Vishnu — marks the start of the Hindu wedding season.",
    "note_hi": "तुलसी का विष्णु से प्रतीकात्मक विवाह — हिन्दू विवाह ऋतु का शुभारम्भ।",
    "significance_head": "Tulsi Vivah is the ceremonial marriage of the tulsi plant to Vishnu in his shaligram form",
    "observance_head": "The tulsi pot is cleaned, given a small mandap of sugarcane, draped in a red chunri",
    "page_banned": ("wedding season", "shaligram", "kanyadaan", "mangalashtak"),
}
_TEXT_FIELDS = ("note_en", "note_hi", "rule", "observance_window", "significance", "observance")

# Lowercase English. name_en is exempt (it keeps "(Prabodhini)" as the frozen name). Short tokens are word-bounded.
_BANNED_EN_SUBSTR = (
    "prabodhini", "devutthana", "yoganidra", "shesha", "wake", "awaken", "sleep", "chaturmas", "wedding", "griha", "samskara",
    "abujha", "panchak", "almanac custom", "vishnu", "tulsi", "shaligram", "sugarcane", "singhada", "amla", "radish", "rangoli",
    "mandap", "conch", "parana", "phalahar", "vrat", "shayana", "auspicious", "favourable", "muhurat", "kartika snan",
    "yogeshwara", "guru pradosh", "bhishma", "benefit", "merit", "classical", "traditionally", "by custom", "clock",
    "pradosh", "marriage", "kanyadaan", "chunri", "bangles", "mangalashtak", "tamarind", "daughter", "devuthani", "krishna",
)
_BANNED_EN_WORD = ("fast", "fasting", "ber", "closes", "forbidden", "vow", "priest", "lamp", "lamps")
_BANNED_HI = ("अबूझ", "विष्णु", "चातुर्मास", "पंचक", "विवाह", "शुभ", "व्रत", "उपवास", "तुलसी", "जागरण", "कन्यादान", "शालिग्राम", "प्रदोष")


def _row():
    return next(f for f in FESTIVALS if f.slug == _SLUG)


def _en_fields(f):
    return " ".join(getattr(f, x) for x in _TEXT_FIELDS if x != "note_hi")


def _banned_en_hits(text):
    low = text.lower()
    hits = [w for w in _BANNED_EN_SUBSTR if w in low]
    hits += [w for w in _BANNED_EN_WORD if re.search(rf"\b{w}\b", low)]
    if re.search(r"\d:\d\d|\b\d{1,2}\s*(am|pm)\b", low):
        hits.append("clock time")
    return hits


def test_the_row_carries_the_exact_new_english_copy_tulsi_vivah():
    f = _row()
    for field in ("note_en", "rule", "observance_window", "significance", "observance"):
        assert getattr(f, field) == _NEW[field], field


def test_the_hindi_note_is_exact_devanagari_attributed_and_ends_in_a_danda_tulsi_vivah():
    hi = _row().note_hi
    assert hi == _NEW["note_hi"]
    assert re.search(r"[ऀ-ॿ]", hi), hi
    assert hi.endswith("।"), hi
    assert not re.search(r"[A-Za-z]", hi), hi
    assert "दृक पंचांग (नई दिल्ली)" in hi, hi
    assert hi == hi.strip() and "  " not in hi


def test_no_banned_phrase_survives_in_any_user_facing_field_tulsi_vivah():
    f = _row()
    assert _banned_en_hits(_en_fields(f)) == []
    for needle in _BANNED_HI:
        assert needle not in f.note_hi, needle


def test_the_ban_list_is_not_vacuous_it_catches_the_old_copy_tulsi_vivah():
    assert {"vishnu", "tulsi", "wedding"} <= set(_banned_en_hits(_OLD["note_en"]))
    assert {"tulsi", "vishnu", "shaligram", "marriage"} <= set(_banned_en_hits(_OLD["significance_head"]))
    assert {"tulsi", "mandap", "sugarcane", "chunri"} <= set(_banned_en_hits(_OLD["observance_head"]))
    assert [n for n in _BANNED_HI if n in _OLD["note_hi"]] == ["विष्णु", "विवाह", "शुभ", "तुलसी"]
    assert {"clock time"} <= set(_banned_en_hits("begins at 10:07 and ends at 9 am"))
    # Controls: the new copy trips none, and the word-bounded tokens do not fire inside innocent words.
    assert _banned_en_hits(_NEW["note_en"] + " " + _NEW["significance"] + " " + _NEW["observance"]) == []
    assert _banned_en_hits(_NEW["rule"] + " " + _NEW["observance_window"]) == []
    assert _banned_en_hits("a breakfast, a steadfast rule, a number, a member and a lamppost") == []


def test_the_slug_is_not_in_the_abujha_set_and_no_field_names_abujha_or_panchak_tulsi_vivah():
    """The abujha status of Tulsi Vivah is UNSOURCED (0 hits) and out of scope; no field of the card names it. Control: a
    sentence that did would trip the check."""
    f = _row()
    for field in _TEXT_FIELDS + ("name_hi",):
        low = getattr(f, field).lower()
        assert "abujha" not in low and "panchak" not in low, field
    assert "अबूझ" not in f.note_hi and "पंचक" not in f.note_hi
    assert "abujha" in "Regional almanac custom calls the day abujha".lower()
    # Read as text, not imported: the abujha test file is not a package member.
    src = (Path(__file__).parent / "test_festival_abujha_copy.py").read_text(encoding="utf-8")
    line = next(ln for ln in src.splitlines() if ln.startswith("_ABUJHA_SLUGS = "))
    assert _SLUG not in line and len(re.findall(r'"[a-z-]+"', line)) == 4, line


def test_no_field_of_the_row_calls_the_tithi_auspicious_or_inauspicious_tulsi_vivah():
    f = _row()
    for field in ("note_en", "rule", "observance_window", "significance", "observance"):
        low = getattr(f, field).lower()
        assert "auspicious" not in low and "inauspicious" not in low, field
    for needle in ("शुभ", "अशुभ", "मंगल"):
        assert needle not in f.note_hi, needle


def test_the_rule_names_neither_purnima_nor_amavasya_and_the_window_is_unchanged_tulsi_vivah():
    """verify_lunar_observances Gate B reads only rows whose rule has either word; the row must stay out of it."""
    f = _row()
    assert "Purnima" not in f.rule and "Amavasya" not in f.rule
    assert f.observance_window == "sunrise" and f.observance_window != "pradosh"


def test_the_name_dates_and_priority_are_unchanged_tulsi_vivah():
    f = _row()
    assert f.name_en == _NEW["name_en"]
    assert f.name_hi == _NEW["name_hi"]
    assert f.dates == _NEW["dates"]
    assert f.priority == _NEW["priority"]


def test_the_json_fixture_agrees_with_the_registry_tulsi_vivah():
    data = json.loads(_EXPECTED_JSON.read_text(encoding="utf-8"))
    row = data["festivals"][_SLUG]
    assert row["rule"] == _NEW["rule"] == _row().rule
    assert row["observance_window"] == _NEW["observance_window"] == _row().observance_window
    assert {int(y): d for y, d in row["dates"].items()} == _NEW["dates"]
    assert row["tithi_based"] is True
    assert "2026-12-25" in row["note"] and "Shukla Dwadashi" in row["note"] and "ending 10:07 AM" in row["note"]
    assert "Tulasi Vivah, November 11, 2027 (Thursday)" in row["note"] and "already Trayodashi" in row["note"]
    rel = next(r for r in data["tithi_interval_invariants"] if r["a"] == "devuthani-ekadashi" and r["b"] == _SLUG)
    assert rel["tithis"] == 1 and rel["min_days"] == 1 and rel["max_days"] == 2


def test_the_prompt_and_email_table_carries_the_new_notes_on_all_three_dates_tulsi_vivah():
    f = _row()
    seen = 0
    for year, iso in f.dates.items():
        entries = [e for e in festivals.FESTIVALS_BY_DATE[year][iso] if e["slug"] == _SLUG]
        assert len(entries) == 1, iso
        assert entries[0]["note_en"] == _NEW["note_en"] and entries[0]["note_hi"] == _NEW["note_hi"], iso
        seen += 1
    assert seen == 3


@pytest.mark.parametrize("iso", ["2026-11-21", "2027-11-11", "2028-10-29"])
def test_acceptance_the_panchang_date_page_shows_the_new_note_and_none_of_the_old_tulsi_vivah(client, iso):
    r = client.get(f"/panchang/{iso}?city=New Delhi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _NEW["note_en"] in page, iso
    assert _NEW["name_en"] in page
    for phrase in _OLD["page_banned"]:
        assert phrase.lower() not in page.lower(), (iso, phrase)
    assert _OLD["note_en"] not in page
    assert "wedding season" in _OLD["note_en"]  # control: the old note trips the predicate


def test_the_festivals_card_renders_the_new_text_and_not_the_old_tulsi_vivah(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 5, 15))
    r = client.get("/festivals")
    assert r.status_code == 200
    page = html.unescape(r.text)
    f = _row()
    assert f.significance in page and f.observance in page
    assert _OLD["observance_head"] not in page and _OLD["note_en"] not in page and _OLD["significance_head"] not in page


def test_the_hindi_festivals_card_renders_the_new_note_and_not_the_old_tulsi_vivah(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 5, 15))
    r = client.get("/festivals?lang=hi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _row().note_hi in page
    assert _OLD["note_hi"] not in page
