"""#2048 slice 34: the chhath-puja registry row stops asserting what no held source carries.

The row told users on /panchang/2026-11-15, /panchang/2027-11-04 and /panchang/2028-10-23 (and /festivals, the daily email and the
rashifal prompt through `note_en` / `note_hi`) that Chhath is "the hardest vrat in the calendar", that arghya goes to the setting
Sun and then the rising one, and its card named Surya and Chhathi Maiya (his sister, the protector of children), the regions
(Bihar, Jharkhand, eastern UP, the Nepal Terai), a lay observance with no priest and no idol, and a rite (four days: nahay-khay,
kharna, a nirjala fast of thirty-six hours, a bamboo soop with thekua, sugarcane, coconut, turmeric and fruit, a mud stove, no salt
or onion). Its window read "sunset, Shashthi prevailing" and its comment said the Shashthi is "day three of four". None of that is
in knowledge/*.md: 0 hits for Chhath, Chhathi, arghya, nahay, kharna, nirjala and thekua, and Surya is not a festival deity there.
data/ was absent, so every absence is against the 11 knowledge/*.md files only.

The row now says what Drik Panchang (New Delhi) lists, one sentence about the tithi's place in the numbering of the lunar month and
the sunrise convention, and says outright that no observance source is cited. The registry dates are unchanged (Drik's). This
site's sunrise rule gives the same day in 2026, 2027 and 2028 (docs/decisions/2026-12-23-2048-chhath-puja-2027.md).

A phrase test: it catches only the wordings it names, not every possible rewording. The Hindi note is the auditor's plain-language
draft and is UNREVIEWED by a Hindi speaker; no gate checks Hindi grammar, so only its script, closing danda and attribution words are
asserted. Self-contained on purpose (it does not extend tests/test_festival_copy_2122.py's _ROWS).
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

_SLUG = "chhath-puja"
_EXPECTED_JSON = Path(__file__).parent / "festival_dates_expected.json"
_TEMPLATE = Path(__file__).parent.parent / "src" / "astro_ai" / "templates" / "panchang.html"

_NEW = {
    "name_en": "Chhath Puja",
    "name_hi": "छठ पूजा",
    "note_en": "Listed by Drik Panchang (New Delhi): the Shashthi (6th) tithi of the Shukla paksha.",
    "note_hi": "दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की षष्ठी तिथि।",
    "rule": "Kartika Shukla Shashthi, as listed by Drik Panchang (New Delhi)",
    "observance_window": "Shashthi tithi, as listed by Drik Panchang (New Delhi)",
    "significance": (
        "Shashthi is the sixth tithi of the waxing Shukla paksha, the 6th of the 30 tithis when a lunar month is numbered "
        "from the waxing fortnight, and the tithi after Panchami. A tithi can begin partway through one civil day and end partway through the next, so the "
        "day listed here and the day on which the tithi is running at sunrise need not be the same. We cite no source for the "
        "customs of this day, so this card gives none."
    ),
    "observance": "We cite no source for how this day is observed, so this card does not say.",
    "dates": {2026: "2026-11-15", 2027: "2027-11-04", 2028: "2028-10-23"},
    "priority": 100,
}
_OLD = {
    "note_en": "Arghya to the setting Sun, then to the rising one, standing in water — the hardest vrat in the calendar.",
    "note_hi": "जल में खड़े होकर पहले अस्ताचल और फिर उदयाचल सूर्य को अर्घ्य — पञ्चाङ्ग का कठिनतम व्रत।",
    "rule": "Kartika Shukla Shashthi",
    "observance_window": "sunset, Shashthi prevailing",
    "significance_head": (
        "Chhath is kept on the sixth tithi of Kartika's bright fortnight for Surya and for Chhathi Maiya, whom the tradition names "
        "as his sister and the protector of children, chiefly in Bihar, Jharkhand, eastern UP and the Nepal Terai."
    ),
    "observance_head": "Four days: nahay-khay, then kharna with a single evening meal, then a nirjala fast of roughly thirty-six hours.",
    "page_banned": ("setting Sun", "hardest vrat", "Chhathi Maiya", "nahay-khay"),
}
_TEXT_FIELDS = ("note_en", "note_hi", "rule", "observance_window", "significance", "observance")
_PRIORITY = 100

# The standing rule of tests/test_festival_copy_1778.py is that NO registry row says "classical"; this row's numbering sentence is
# worded "numbered from the waxing fortnight" for that reason, and the row's own test below reads every field, rule and window included.

# Lowercase English. name_en is exempt ('Chhath Puja' is the festival's name). Short tokens that sit inside longer innocent words
# are word-bounded; the rest are substrings.
_BANNED_EN_SUBSTR = (
    "chhath", "surya", "maiya", "sister", "protector", "bihar", "jharkhand", "eastern up", "nepal", "terai", "priest", "intermediary",
    "arghya", "sandhya", "nahay", "kharna", "nirjala", "thirty-six", "four days", "vrat", "soop", "thekua", "sugarcane", "coconut",
    "turmeric", "mud stove", "prasad", "hardest", "auspicious", "best time", "venus", "sunset", "prevailing", "muhurat", "evening",
    "dusk", "day three", "skanda", "yamuna", "parv", "dala", "diwali", "karva", "tulsi", "devuthani", "ekadashi", "five days",
    "kshaya", "skipped", "every year", "fixed by", "drik uses", "drik follows", "classically", "prescribed", "traditionally",
    "by custom", "custom of", "kartika's", "bright fortnight", "fasting",
)
_BANNED_EN_WORD = ("sun", "moon", "usha", "lay", "idol", "river", "pond", "milk", "salt", "onion", "fruit", "fast", "devi", "puja")
_BANNED_HI = ("अर्घ्य", "सूर्य", "व्रत", "कठिनतम", "छठी", "नदी", "तालाब", "प्रसाद", "उपवास", "शुभ", "दिवाली", "दीपावली", "बिहार")


def _row():
    return next(f for f in FESTIVALS if f.slug == _SLUG)


def _en_fields(f):
    return " ".join(getattr(f, x) for x in _TEXT_FIELDS if x != "note_hi")


def _banned_en_hits(text):
    low = text.lower()
    hits = [w for w in _BANNED_EN_SUBSTR if w in low]
    hits += [w for w in _BANNED_EN_WORD if re.search(rf"\b{w}\b", low)]
    if "classical" in low:
        hits.append("classical")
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
    """Every English field and the Hindi note; name_en / name_hi are exempt (they carry the festival's own name)."""
    f = _row()
    assert _banned_en_hits(_en_fields(f)) == []
    for needle in _BANNED_HI:
        assert needle not in f.note_hi, needle


def test_no_field_of_the_row_says_classical():
    """tests/test_festival_copy_1778.py scans every row for 'classical' but does not read `rule` or `observance_window`, so this
    row's own test reads every field, and the numbering sentence is pinned to its reworded form."""
    f = _row()
    for field in ("name_en", "name_hi", "note_en", "note_hi", "rule", "observance_window", "significance", "observance"):
        assert "classical" not in getattr(f, field).lower(), field
    assert "numbered from the waxing fortnight" in f.significance


def test_no_field_of_the_row_calls_the_tithi_auspicious_or_inauspicious():
    """Raman (vedic_reference.md L2982) calls the Shashthi "highly auspicious" for education and Rao (L3016) omits it, so the
    sources disagree and the row says nothing either way."""
    f = _row()
    for field in ("note_en", "rule", "observance_window", "significance", "observance"):
        low = getattr(f, field).lower()
        assert "auspicious" not in low and "inauspicious" not in low, field
    for needle in ("शुभ", "अशुभ", "मंगल"):
        assert needle not in f.note_hi, needle


def test_the_ban_list_is_not_vacuous_it_catches_the_old_copy():
    assert _banned_en_hits(_OLD["note_en"] + " " + _OLD["significance_head"] + " " + _OLD["observance_head"])
    assert {"arghya", "sun", "hardest", "vrat"} <= set(_banned_en_hits(_OLD["note_en"]))
    assert {"chhath", "surya", "maiya", "sister", "protector", "bihar", "jharkhand", "nepal", "terai"} <= set(
        _banned_en_hits(_OLD["significance_head"]))
    assert {"four days", "nahay", "kharna", "nirjala", "thirty-six"} <= set(_banned_en_hits(_OLD["observance_head"]))
    assert {"sunset", "prevailing"} <= set(_banned_en_hits(_OLD["observance_window"]))
    assert {"priest", "idol", "intermediary"} <= set(_banned_en_hits("no priest, no idol and no intermediary"))
    assert {"soop", "thekua", "sugarcane", "coconut", "turmeric", "fruit"} <= set(
        _banned_en_hits("a bamboo soop carrying thekua, sugarcane, coconut, turmeric root and the season's fruit"))
    assert {"river", "pond", "milk", "usha", "mud stove", "salt", "onion", "prasad"} <= set(
        _banned_en_hits("a river or pond, water and milk, the usha arghya, a mud stove without salt or onion; the prasad"))
    assert {"skanda", "yamuna", "dala", "parv"} <= set(_banned_en_hits("Skanda Sashti, Yamuna Chhath, Dala Chhath, Chhath Parv"))
    assert [n for n in _BANNED_HI if n in _OLD["note_hi"]] == ["अर्घ्य", "सूर्य", "व्रत", "कठिनतम"]
    # Controls: the new copy trips none; the word-bounded tokens do not fire inside innocent words; "classical" in any form does.
    assert _banned_en_hits(_NEW["note_en"] + " " + _NEW["significance"] + " " + _NEW["observance"]) == []
    assert _banned_en_hits(_NEW["rule"] + " " + _NEW["observance_window"]) == []
    assert _banned_en_hits("a breakfast, a steadfast rule, a pricey price, a delayed plan and a feedback form") == []
    assert _banned_en_hits("the classical instruction is") == ["classical"]
    assert _banned_en_hits("the classical table's numbering") == ["classical"]


def test_the_rule_names_neither_purnima_nor_amavasya():
    """verify_lunar_observances Gate B reads only rows whose rule has either word (case-sensitive substrings); the row must stay
    out of it, and the window must not start 'sunrise' (Gate B would tighten it to offset 0) or name an observance time."""
    f = _row()
    assert "Purnima" not in f.rule and "Amavasya" not in f.rule
    assert not f.observance_window.lower().startswith("sunrise")
    for word in ("aparahna", "puja", "arghya", "snan", "muhurat", "chandrodaya", "bhadra", "pradosh", "dusk", "dawn", "sunrise",
                 "sunset", "sandhya", "prevailing"):
        assert word not in f.observance_window.lower(), word


def test_the_note_does_not_open_with_the_festival_name():
    f = _row()
    assert not f.note_en.lower().startswith("chhath")
    assert not f.note_hi.startswith("छठ")


def test_the_name_dates_and_priority_are_unchanged():
    f = _row()
    assert f.name_en == _NEW["name_en"]
    assert f.name_hi == _NEW["name_hi"]
    assert f.dates == _NEW["dates"]
    assert f.priority == _NEW["priority"] == _PRIORITY


def test_the_json_fixture_agrees_with_the_registry():
    row = json.loads(_EXPECTED_JSON.read_text(encoding="utf-8"))["festivals"][_SLUG]
    assert row["rule"] == _NEW["rule"] == _row().rule
    assert row["observance_window"] == _NEW["observance_window"] == _row().observance_window
    assert {int(y): d for y, d in row["dates"].items()} == _NEW["dates"]
    assert row["tithi_based"] is True
    # The table's own note is a verification record (not user-facing): it records the Drik pages read and the sunrise agreement.
    assert "Drik" in row["note"] and "no kshaya" in row["note"] and "2027" in row["note"]
    assert "Skanda Sashti" in row["note"] and "Yamuna Chhath" in row["note"] and "none is used" in row["note"]
    # The relation row that ties Diwali to this festival no longer carries the retired day-three claim.
    rel = next(r for r in json.loads(_EXPECTED_JSON.read_text(encoding="utf-8"))["tithi_interval_invariants"]
               if r["a"] == "diwali" and r["b"] == _SLUG)
    assert rel["tithis"] == 6 and "arghya" not in rel["why"] and "day three" not in rel["why"]


def test_the_prompt_and_email_table_carries_the_new_notes_on_all_three_dates():
    f = _row()
    seen = 0
    for year, iso in f.dates.items():
        entries = [e for e in festivals.FESTIVALS_BY_DATE[year][iso] if e["slug"] == _SLUG]
        assert len(entries) == 1, iso
        assert entries[0]["note_en"] == _NEW["note_en"] and entries[0]["note_hi"] == _NEW["note_hi"], iso
        seen += 1
    assert seen == 3


@pytest.mark.parametrize("iso", ["2026-11-15", "2027-11-04", "2028-10-23"])
def test_acceptance_the_panchang_date_page_shows_the_new_note_and_none_of_the_old(client, iso):
    r = client.get(f"/panchang/{iso}?city=New Delhi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _NEW["note_en"] in page, iso
    assert _NEW["name_en"] in page
    for phrase in _OLD["page_banned"]:
        assert phrase not in page, (iso, phrase)
    assert _OLD["note_en"] not in page
    # Control: the predicate is not vacuous; the old note would have tripped it.
    assert [p for p in _OLD["page_banned"] if p in _OLD["note_en"]]


def test_the_panchang_template_still_prints_the_note():
    """The acceptance tests above read `{{ festival.note_en }}`; if the template stopped printing it they would go red for the wrong
    reason, so the dependency is pinned here."""
    assert "{{ festival.note_en }}" in _TEMPLATE.read_text(encoding="utf-8")


def test_the_festivals_card_renders_the_new_text_and_not_the_old(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2026, 10, 1))
    r = client.get("/festivals")
    assert r.status_code == 200
    page = html.unescape(r.text)
    f = _row()
    # The whole page is scanned because the card's own name also appears in the timeline strip above it.
    assert f.significance in page
    assert f.observance in page
    assert f"almanac reckoning: {f.observance_window}" in page
    assert _OLD["observance_head"] not in page
    assert _OLD["note_en"] not in page
    assert _OLD["significance_head"] not in page


def test_the_hindi_festivals_card_renders_the_new_note_and_not_the_old(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2026, 10, 1))
    r = client.get("/festivals?lang=hi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _row().note_hi in page
    assert _OLD["note_hi"] not in page
