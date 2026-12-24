"""#2048 slice 35: the devuthani-ekadashi registry row stops asserting what no held source carries.

The row told users on /panchang/2026-11-20, /panchang/2027-11-10 and /panchang/2028-10-28 (and /festivals, the daily email and the
rashifal prompt through `note_en` / `note_hi`) that Vishnu wakes and Chaturmas ends, that the wedding season reopens, that regional
almanac custom calls the day abujha and that Panchak must be checked; its card named Prabodhini, yoganidra, Tulsi Vivah as the
season's first wedding, a fast with parana, a sugarcane mandap, singhada, ber, amla and the new radish, and a released Chaturmas
vow. None of it is in knowledge/*.md (0 hits for Devuthani, Devutthana, Prabodhini, Tulsi, yoganidra, parana, singhada and
Bhishma; abujha and Panchak are named only in audit rows that mark them UNSOURCED). data/ was absent, so every absence is against
the 11 knowledge/*.md files only.

The row now says what Drik Panchang (New Delhi) lists, one sentence about the tithi's place in the numbering of the lunar month and
the sunrise convention, and says outright that no observance source is cited. The slug is RETIRED from the abujha set of
tests/test_festival_abujha_copy.py: a sentence naming abujha and Panchak would have named an unsourced rule. Rule, window, name,
dates and priority are unchanged. This site's sunrise rule gives the same day in 2026, 2027 and 2028.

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

_SLUG = "devuthani-ekadashi"
_EXPECTED_JSON = Path(__file__).parent / "festival_dates_expected.json"

_NEW = {
    "name_en": "Devuthani Ekadashi (Prabodhini)",
    "name_hi": "देवउठनी एकादशी",
    "note_en": "Listed by Drik Panchang (New Delhi): the Ekadashi (11th) tithi of the Shukla paksha.",
    "note_hi": "दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की एकादशी तिथि।",
    "rule": "Kartika Shukla Ekadashi",
    "observance_window": "sunrise",
    "significance": (
        "Ekadashi is the eleventh tithi of the waxing Shukla paksha, the 11th of the 30 tithis when a lunar month is numbered "
        "from the waxing fortnight, and the tithi after Dashami. A tithi can begin partway through one civil day and end partway "
        "through the next, so the day listed here and the day on which the tithi is running at sunrise need not be the same. We "
        "cite no source for the customs of this day, so this card gives none."
    ),
    "observance": "We cite no source for how this day is observed, so this card does not say.",
    "dates": {2026: "2026-11-20", 2027: "2027-11-10", 2028: "2028-10-28"},
    "priority": 100,
}
_OLD = {
    "note_en": "Vishnu wakes and Chaturmas ends: the wedding season reopens. Regional almanac custom calls the day abujha; confirm the tithi, star and Panchak for any wedding or griha pravesh.",
    "note_hi": "विष्णु का जागरण, चातुर्मास समाप्त: विवाह ऋतु पुनः आरम्भ। क्षेत्रीय पंचांग-प्रथा इसे अबूझ कहती है; विवाह या गृहप्रवेश के लिए तिथि, नक्षत्र और पंचक जाँचें।",
    "significance_head": "the day Vishnu is held to wake from the four months of yoganidra that began at Devshayani",
    "observance_head": "Keep the Ekadashi fast — no grains or beans, phalahar through the day, and parana the next morning",
    "page_banned": ("wedding season", "abujha", "Panchak", "yoganidra"),
}
_TEXT_FIELDS = ("note_en", "note_hi", "rule", "observance_window", "significance", "observance")

# Lowercase English. name_en is exempt (it keeps "(Prabodhini)" as the frozen name). Short tokens are word-bounded.
_BANNED_EN_SUBSTR = (
    "prabodhini", "devutthana", "yoganidra", "shesha", "wake", "awaken", "sleep", "chaturmas", "wedding", "griha", "samskara",
    "abujha", "panchak", "almanac custom", "vishnu", "tulsi", "shaligram", "sugarcane", "singhada", "amla", "radish", "rangoli",
    "mandap", "conch", "parana", "phalahar", "vrat", "shayana", "auspicious", "favourable", "muhurat", "kartika snan",
    "yogeshwara", "guru pradosh", "bhishma", "benefit", "merit", "classical", "traditionally", "by custom", "clock",
)
_BANNED_EN_WORD = ("fast", "fasting", "ber", "closes", "forbidden", "vow", "priest", "lamp", "lamps")
_BANNED_HI = ("अबूझ", "विष्णु", "चातुर्मास", "पंचक", "विवाह", "शुभ", "व्रत", "उपवास", "तुलसी", "जागरण")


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


def test_the_row_carries_the_exact_new_english_copy():
    f = _row()
    for field in ("note_en", "rule", "observance_window", "significance", "observance"):
        assert getattr(f, field) == _NEW[field], field


def test_the_hindi_note_is_exact_devanagari_attributed_and_ends_in_a_danda():
    hi = _row().note_hi
    assert hi == _NEW["note_hi"]
    assert re.search(r"[ऀ-ॿ]", hi), hi
    assert hi.endswith("।"), hi
    assert not re.search(r"[A-Za-z]", hi), hi
    assert "दृक पंचांग (नई दिल्ली)" in hi, hi
    assert hi == hi.strip() and "  " not in hi


def test_no_banned_phrase_survives_in_any_user_facing_field():
    f = _row()
    assert _banned_en_hits(_en_fields(f)) == []
    for needle in _BANNED_HI:
        assert needle not in f.note_hi, needle


def test_the_ban_list_is_not_vacuous_it_catches_the_old_copy():
    assert {"wake", "chaturmas", "wedding", "abujha", "panchak", "almanac custom", "vishnu", "griha"} <= set(
        _banned_en_hits(_OLD["note_en"]))
    assert {"yoganidra", "vishnu", "wake"} <= set(_banned_en_hits(_OLD["significance_head"]))
    assert {"fast", "parana", "phalahar"} <= set(_banned_en_hits(_OLD["observance_head"]))
    assert [n for n in _BANNED_HI if n in _OLD["note_hi"]] == ["अबूझ", "विष्णु", "चातुर्मास", "पंचक", "विवाह", "जागरण"]
    assert {"clock time"} <= set(_banned_en_hits("begins at 7:35 and ends at 9 am"))
    # Controls: the new copy trips none, and the word-bounded tokens do not fire inside innocent words.
    assert _banned_en_hits(_NEW["note_en"] + " " + _NEW["significance"] + " " + _NEW["observance"]) == []
    assert _banned_en_hits(_NEW["rule"] + " " + _NEW["observance_window"]) == []
    assert _banned_en_hits("a breakfast, a steadfast rule, a number, a member and a lamppost") == []


def test_the_slug_is_retired_from_the_abujha_set_and_no_field_names_abujha_or_panchak():
    """DECISION 1 (#2048 slice 35): the abujha sentence is gone, not reworded; the Panchak rule is unsourced (only Raman's numeric
    Panchaka is in the corpus). Control: the old copy trips the check."""
    f = _row()
    for field in _TEXT_FIELDS + ("name_hi",):
        low = getattr(f, field).lower()
        assert "abujha" not in low and "panchak" not in low, field
    assert "अबूझ" not in f.note_hi and "पंचक" not in f.note_hi
    assert "abujha" in _OLD["note_en"].lower() and "panchak" in _OLD["note_en"].lower()
    # Read as text, not imported: the abujha test file is not a package member. Four slugs remain, so its markers test stays live.
    src = (Path(__file__).parent / "test_festival_abujha_copy.py").read_text(encoding="utf-8")
    line = next(ln for ln in src.splitlines() if ln.startswith("_ABUJHA_SLUGS = "))
    assert _SLUG not in line and len(re.findall(r'"[a-z-]+"', line)) == 4, line


def test_no_field_of_the_row_calls_the_tithi_auspicious_or_inauspicious():
    f = _row()
    for field in ("note_en", "rule", "observance_window", "significance", "observance"):
        low = getattr(f, field).lower()
        assert "auspicious" not in low and "inauspicious" not in low, field
    for needle in ("शुभ", "अशुभ", "मंगल"):
        assert needle not in f.note_hi, needle


def test_the_rule_names_neither_purnima_nor_amavasya_and_the_window_is_unchanged():
    """verify_lunar_observances Gate B reads only rows whose rule has either word; the row must stay out of it."""
    f = _row()
    assert "Purnima" not in f.rule and "Amavasya" not in f.rule
    assert f.observance_window == "sunrise"


def test_the_name_dates_and_priority_are_unchanged():
    f = _row()
    assert f.name_en == _NEW["name_en"]
    assert f.name_hi == _NEW["name_hi"]
    assert f.dates == _NEW["dates"]
    assert f.priority == _NEW["priority"]


def test_the_json_fixture_agrees_with_the_registry():
    data = json.loads(_EXPECTED_JSON.read_text(encoding="utf-8"))
    row = data["festivals"][_SLUG]
    assert row["rule"] == _NEW["rule"] == _row().rule
    assert row["observance_window"] == _NEW["observance_window"] == _row().observance_window
    assert {int(y): d for y, d in row["dates"].items()} == _NEW["dates"]
    assert row["tithi_based"] is True
    assert "2026-12-24" in row["note"] and "no kshaya" in row["note"] and "Ekadashi upto 09:11 AM" in row["note"]
    rel = next(r for r in data["tithi_interval_invariants"] if r["a"] == _SLUG and r["b"] == "tulsi-vivah")
    assert rel["tithis"] == 1 and "wakes" not in rel["why"] and "wedding" not in rel["why"]


def test_the_prompt_and_email_table_carries_the_new_notes_on_all_three_dates():
    f = _row()
    seen = 0
    for year, iso in f.dates.items():
        entries = [e for e in festivals.FESTIVALS_BY_DATE[year][iso] if e["slug"] == _SLUG]
        assert len(entries) == 1, iso
        assert entries[0]["note_en"] == _NEW["note_en"] and entries[0]["note_hi"] == _NEW["note_hi"], iso
        seen += 1
    assert seen == 3


@pytest.mark.parametrize("iso", ["2026-11-20", "2027-11-10", "2028-10-28"])
def test_acceptance_the_panchang_date_page_shows_the_new_note_and_none_of_the_old(client, iso):
    r = client.get(f"/panchang/{iso}?city=New Delhi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _NEW["note_en"] in page, iso
    assert _NEW["name_en"] in page
    for phrase in _OLD["page_banned"]:
        assert phrase not in page, (iso, phrase)
    assert _OLD["note_en"] not in page
    assert [p for p in _OLD["page_banned"] if p in _OLD["note_en"]]  # control: the old note trips the predicate


def test_the_festivals_card_renders_the_new_text_and_not_the_old(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 5, 15))
    r = client.get("/festivals")
    assert r.status_code == 200
    page = html.unescape(r.text)
    f = _row()
    assert f.significance in page and f.observance in page
    assert _OLD["observance_head"] not in page and _OLD["note_en"] not in page and _OLD["significance_head"] not in page


def test_the_hindi_festivals_card_renders_the_new_note_and_not_the_old(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 5, 15))
    r = client.get("/festivals?lang=hi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _row().note_hi in page
    assert _OLD["note_hi"] not in page
