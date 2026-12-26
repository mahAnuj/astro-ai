"""#2048 slice 37: the kartika-purnima registry row stops asserting what no held source carries.

The row told users on /panchang/2026-11-24, /panchang/2027-11-14 and /panchang/2028-11-02 (and /festivals, the daily email and the
rashifal prompt through `note_en` / `note_hi`) that the day is for a holy river dip, deepdaan and lamps at the water's edge, that
the month's bathing vow is completed today, that it is kept at ghats from Varanasi to Pushkar, that Sikh communities mark Guru
Nanak's birth on it, and its card gave a dawn bath, floated lamps and charity. None of it is in knowledge/*.md (0 word-bounded
hits for Kartika Purnima, Dev Diwali, Dev Deepawali, Guru Nanak, deepdaan, snan, river, Pushkar, Varanasi, ghat). data/ was
absent, so every absence is against the 11 knowledge/*.md files only.

The window "sunrise, Purnima prevailing" is unchanged and does not contradict the date: chart._tithi_at (New Delhi, IST) has the
Purnima running from Sat 13 Nov 2027 09:55:47 to Sun 14 Nov 08:55:55, so it is running at Sunday's sunrise, the day Drik Panchang
(New Delhi) prints "Kartika Purnima" (read 2026-12-26). Rule, name, dates and priority are unchanged. Dev Diwali and Guru Nanak
Jayanti are Drik labels shown on the learn page only, never in this row.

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

_SLUG = "kartika-purnima"
_EXPECTED_JSON = Path(__file__).parent / "festival_dates_expected.json"

_NEW = {
    "name_en": "Kartika Purnima",
    "name_hi": "कार्तिक पूर्णिमा",
    "note_en": "Listed by Drik Panchang (New Delhi): the Purnima (full-moon, 15th) tithi of the Shukla paksha of Kartika.",
    "note_hi": "दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कार्तिक के शुक्ल पक्ष की पूर्णिमा (पंद्रहवीं) तिथि।",
    "rule": "Kartika Shukla Purnima",
    "observance_window": "sunrise, Purnima prevailing",
    "significance": (
        "Purnima is the fifteenth tithi of the waxing Shukla paksha, the day the Moon is opposite the Sun (the Full Moon), when "
        "the Moon-Sun longitude gap reaches 180 degrees; a tithi is each 12 degrees of that gap. A tithi can begin partway "
        "through one civil day and end partway through the next, so the day listed here and the day on which the tithi is "
        "running at sunrise need not be the same. The date here is the day Purnima is running at sunrise, as Drik Panchang "
        "(New Delhi) lists it. We cite no source for the customs of this day, so this card gives none."
    ),
    "observance": "We cite no source for how this day is observed, so this card does not say.",
    "dates": {2026: "2026-11-24", 2027: "2027-11-14", 2028: "2028-11-02"},
    "priority": 100,
}
_OLD = {
    "note_en": "Full moon of Kartika — a day for a holy river dip, deepdaan and lamps at the water's edge.",
    "note_hi": "कार्तिक की पूर्णिमा — पवित्र नदी में स्नान, दीपदान और जल के किनारे दीप जलाने का दिन।",
    "significance_head": "Kartika Purnima is the full moon that closes the month of Kartika, the month of lamps and river-bathing",
    "observance_head": "A dawn bath in a river or sacred tank is the day's central custom, with the Ganga at Varanasi",
    "page_banned": ("deepdaan", "Varanasi", "Pushkar", "river-bathing", "bathing vow"),
}
_TEXT_FIELDS = ("note_en", "note_hi", "rule", "observance_window", "significance", "observance")

# Lowercase English. name_en is exempt (it keeps "(Prabodhini)" as the frozen name). Short tokens are word-bounded.
_BANNED_EN_SUBSTR = (
    "river", "deepdaan", "bath", "varanasi", "pushkar", "ghat", "guru nanak", "sikh", "dev diwali", "dev deepawali", "deepawali",
    "charity", "vishnu", "tulsi", "devuthani", "chaturmas", "wedding", "almanac custom", "auspicious", "favourable", "muhurat",
    "sacred", "holy", "dip", "tank", "float", "threshold", "ganga", "grain", "clothing", "merit", "benefit", "classical",
    "traditionally", "by custom", "clock", "pradosh", "kartika snan", "abujha", "panchak",
)
_BANNED_EN_WORD = ("lamp", "lamps", "vow", "closes", "fast", "fasting", "priest", "forbidden", "tradition", "birth")
_BANNED_HI = ("स्नान", "दीपदान", "दीप", "नदी", "पवित्र", "गंगा", "शुभ", "व्रत", "उपवास", "विष्णु", "तुलसी", "दान", "सिख", "गुरु नानक")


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


def test_the_row_carries_the_exact_new_english_copy_kartika_purnima():
    f = _row()
    for field in ("note_en", "rule", "observance_window", "significance", "observance"):
        assert getattr(f, field) == _NEW[field], field


def test_the_hindi_note_is_exact_devanagari_attributed_and_ends_in_a_danda_kartika_purnima():
    hi = _row().note_hi
    assert hi == _NEW["note_hi"]
    assert re.search(r"[ऀ-ॿ]", hi), hi
    assert hi.endswith("।"), hi
    assert not re.search(r"[A-Za-z]", hi), hi
    assert "दृक पंचांग (नई दिल्ली)" in hi, hi
    assert hi == hi.strip() and "  " not in hi


def test_no_banned_phrase_survives_in_any_user_facing_field_kartika_purnima():
    f = _row()
    assert _banned_en_hits(_en_fields(f)) == []
    for needle in _BANNED_HI:
        assert needle not in f.note_hi, needle


def test_the_ban_list_is_not_vacuous_it_catches_the_old_copy_kartika_purnima():
    assert {"river", "deepdaan", "lamps"} <= set(_banned_en_hits(_OLD["note_en"]))
    assert {"river", "lamps"} <= set(_banned_en_hits(_OLD["significance_head"]))
    assert {"bath", "river", "varanasi", "ganga"} <= set(_banned_en_hits(_OLD["observance_head"]))
    assert {"स्नान", "दीपदान", "दीप", "नदी", "पवित्र"} <= {n for n in _BANNED_HI if n in _OLD["note_hi"]}
    assert {"clock time"} <= set(_banned_en_hits("begins at 09:55 and ends at 9 am"))
    # Controls: the new copy trips none, and the word-bounded tokens do not fire inside innocent words.
    assert _banned_en_hits(_NEW["note_en"] + " " + _NEW["significance"] + " " + _NEW["observance"]) == []
    assert _banned_en_hits(_NEW["rule"] + " " + _NEW["observance_window"]) == []
    assert _banned_en_hits("a breakfast, a steadfast rule, a lamppost and a vowel") == []


def test_the_slug_is_not_in_the_abujha_set_and_no_field_names_abujha_or_panchak_kartika_purnima():
    """The abujha status of Kartika Purnima is UNSOURCED (0 hits) and out of scope; no field of the card names it. Control: a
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


def test_no_field_of_the_row_calls_the_tithi_auspicious_or_inauspicious_kartika_purnima():
    f = _row()
    for field in ("note_en", "rule", "observance_window", "significance", "observance"):
        low = getattr(f, field).lower()
        assert "auspicious" not in low and "inauspicious" not in low, field
    for needle in ("शुभ", "अशुभ", "मंगल"):
        assert needle not in f.note_hi, needle


def test_the_rule_and_the_window_are_unchanged_kartika_purnima():
    """verify_lunar_observances Gate B reads rows whose rule names Purnima; the rule stays as the gate reads it."""
    f = _row()
    assert f.rule == "Kartika Shukla Purnima"
    assert f.observance_window == "sunrise, Purnima prevailing"


def test_the_name_dates_and_priority_are_unchanged_kartika_purnima():
    f = _row()
    assert f.name_en == _NEW["name_en"]
    assert f.name_hi == _NEW["name_hi"]
    assert f.dates == _NEW["dates"]
    assert f.priority == _NEW["priority"]


def test_the_json_fixture_agrees_with_the_registry_kartika_purnima():
    data = json.loads(_EXPECTED_JSON.read_text(encoding="utf-8"))
    row = data["festivals"][_SLUG]
    assert row["rule"] == _NEW["rule"] == _row().rule
    assert row["observance_window"] == _NEW["observance_window"] == _row().observance_window
    assert {int(y): d for y, d in row["dates"].items()} == _NEW["dates"]
    assert row["tithi_based"] is True
    assert "2026-12-26" in row["note"] and "13/11/2027" in row["note"] and 'prints "Dev Diwali" on Saturday 13 Nov' in row["note"]
    assert "Guru Nanak Jayanti" in row["note"] and "not a row" in row["note"]
    rel = next(r for r in data["tithi_interval_invariants"] if r["a"] == "tulsi-vivah" and r["b"] == _SLUG)
    assert rel["tithis"] == 3 and rel["min_days"] == 2 and rel["max_days"] == 5


def test_the_prompt_and_email_table_carries_the_new_notes_on_all_three_dates_kartika_purnima():
    f = _row()
    seen = 0
    for year, iso in f.dates.items():
        entries = [e for e in festivals.FESTIVALS_BY_DATE[year][iso] if e["slug"] == _SLUG]
        assert len(entries) == 1, iso
        assert entries[0]["note_en"] == _NEW["note_en"] and entries[0]["note_hi"] == _NEW["note_hi"], iso
        seen += 1
    assert seen == 3


@pytest.mark.parametrize("iso", ["2026-11-24", "2027-11-14", "2028-11-02"])
def test_acceptance_the_panchang_date_page_shows_the_new_note_and_none_of_the_old_kartika_purnima(client, iso):
    r = client.get(f"/panchang/{iso}?city=New Delhi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _NEW["note_en"] in page, iso
    assert _NEW["name_en"] in page
    for phrase in _OLD["page_banned"]:
        assert phrase.lower() not in page.lower(), (iso, phrase)
    assert _OLD["note_en"] not in page
    assert "river" in _OLD["note_en"]  # control: the old note trips the predicate


def test_the_festivals_card_renders_the_new_text_and_not_the_old_kartika_purnima(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 5, 15))
    r = client.get("/festivals")
    assert r.status_code == 200
    page = html.unescape(r.text)
    f = _row()
    assert f.significance in page and f.observance in page
    assert _OLD["observance_head"] not in page and _OLD["note_en"] not in page and _OLD["significance_head"] not in page


def test_the_hindi_festivals_card_renders_the_new_note_and_not_the_old_kartika_purnima(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 5, 15))
    r = client.get("/festivals?lang=hi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _row().note_hi in page
    assert _OLD["note_hi"] not in page
