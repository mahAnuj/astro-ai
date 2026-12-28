"""#2048 slice 38: the kalabhairav-jayanti registry row stops asserting what no held source carries.

The row told users on /panchang/2026-12-01, /panchang/2027-11-20 and /panchang/2028-11-09 (and /festivals, the daily email and the
rashifal prompt through `note_en` / `note_hi`) that the deity is worshipped at night with a lamp and a vigil, and its card named the
Kal Bhairav temples at Ujjain and Varanasi, a day-long fast, a lamp and flowers and the Bhairava Ashtakam. None of it is in
knowledge/*.md. data/ was absent, so every absence is against the 11 knowledge/*.md files only.

Date, rule, window and priority are unchanged. chart._tithi_at (New Delhi, IST, Lahiri) has Ashtami from about 19:18 on Sat 20 Nov
2027 to about 17:21 on Sun 21 Nov, so it is running after sunset on the 20th, the day Drik Panchang (New Delhi) prints, recorded
2026-11-21 (Drik was not re-fetched 2026-12-27). It is also running at Sunday's sunrise, so the copy says a sunrise-tithi almanac may
list the next day and does not say which a temple follows. A phrase test: it catches only the wordings it names. The Hindi note is
UNREVIEWED by a Hindi speaker; only its script, closing danda and attribution words are asserted. Self-contained on purpose.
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

_SLUG = "kalabhairav-jayanti"
_EXPECTED_JSON = Path(__file__).parent / "festival_dates_expected.json"

_NEW = {
    "name_en": "Kalabhairav Jayanti",
    "name_hi": "कालभैरव जयन्ती",
    "note_en": "The date is the Krishna Ashtami (eighth tithi) running after sunset, listed by Drik Panchang (New Delhi).",
    "note_hi": "दृक पंचांग (नई दिल्ली) के अनुसार सूर्यास्त के बाद चल रही कृष्ण पक्ष की अष्टमी तिथि।",
    "rule": "Margashirsha Krishna Ashtami (purnimanta) = Kartika Krishna Ashtami (amanta)",
    "observance_window": "evening, Ashtami running after sunset",
    "significance": (
        "Kalabhairav Jayanti falls on the eighth tithi (Ashtami) of "
        "the waning fortnight that North Indian (purnimanta) almanacs call Margashirsha and amanta almanacs call Kartika: the same "
        "night under two month names. The date given here is the day on which Ashtami is running in the evening, after sunset, as "
        "the Drik Panchang for New Delhi lists it. That is not always the day Ashtami is current at sunrise, so an almanac that "
        "reckons the day by the sunrise tithi may list the next day. We cite no source for the customs of this day, so this card "
        "gives none."
    ),
    "observance": "We cite no source for how this day is observed, so this card does not say.",
    "dates": {2026: "2026-12-01", 2027: "2027-11-20", 2028: "2028-11-09"},
    "priority": 100,
}
_OLD = {
    "note_en": "Bhairava's appearance day — the deity is worshipped at night, with a lamp and a vigil.",
    "note_hi": "भैरव प्राकट्य दिवस — रात्रि में भैरव की पूजा, दीप और जागरण के साथ।",
    "significance_head": "Kalabhairav Jayanti marks the day Bhairava, the fierce form of Shiva, is held to have appeared",
    "observance_head": "Bhairava temples, among them the Kal Bhairav temple at Ujjain and the Kal Bhairav shrine at Varanasi, hold a night-time puja",
    "page_banned": ("Ujjain", "Varanasi", "vigil", "Ashtakam", "with a lamp"),
}
# #2294: the wording this slice's own first version shipped; it names a deity no held source names. Used only as a control.
_PRE_2294 = {
    "note_en": "Observed as the day of Bhairava, a fierce form of Shiva; the date is the Krishna Ashtami (eighth tithi) running after sunset, listed by Drik Panchang (New Delhi).",
    "note_hi": "भैरव का दिन माना जाता है, शिव का एक उग्र रूप — दृक पंचांग (नई दिल्ली) के अनुसार सूर्यास्त के बाद चल रही कृष्ण पक्ष की अष्टमी तिथि।",
    "significance": "Kalabhairav Jayanti is observed as the day of Bhairava, a fierce form of Shiva. It falls on the eighth tithi (Ashtami)",
}
_DEITY_EN = re.compile(r"\bbhairava\b|\bshiva\b|\bdeity\b|\bfierce\b|\bgod\b", re.I)
_DEITY_HI = ("भैरव", "शिव", "उग्र", "देवता")
_TEXT_FIELDS = ("note_en", "note_hi", "rule", "observance_window", "significance", "observance")

# Lowercase English. name_en is exempt. Short tokens are word-bounded. "midnight" and "nishita" are banned: the old copy tied the
# day to them and no held source says which tithi a temple counts.
_BANNED_EN_SUBSTR = (
    "ujjain", "varanasi", "vigil", "ashtakam", "flower", "temple", "shrine", "puja", "worship", "devotee", "recit", "appear",
    "appeared", "almanac custom", "auspicious", "favourable", "muhurat", "sacred", "holy", "merit", "benefit", "classical",
    "traditionally", "by custom", "clock", "pradosh", "nishita", "midnight", "abujha", "panchak", "protect", "new work", "begin",
)
_BANNED_EN_WORD = ("lamp", "lamps", "fast", "fasting", "vow", "priest", "forbidden", "tradition", "bath", "river")
_BANNED_HI = ("दीप", "जागरण", "पूजा", "रात्रि", "व्रत", "उपवास", "शुभ", "अशुभ", "मंदिर", "उज्जैन", "वाराणसी", "पवित्र", "निशीथ")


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


def test_the_row_carries_the_exact_new_english_copy_kalabhairav_jayanti():
    f = _row()
    for field in ("note_en", "rule", "observance_window", "significance", "observance"):
        assert getattr(f, field) == _NEW[field], field


def test_the_hindi_note_is_exact_devanagari_attributed_and_ends_in_a_danda_kalabhairav_jayanti():
    hi = _row().note_hi
    assert hi == _NEW["note_hi"]
    assert re.search(r"[ऀ-ॿ]", hi), hi
    assert hi.endswith("।"), hi
    assert not re.search(r"[A-Za-z]", hi), hi
    assert "दृक पंचांग (नई दिल्ली)" in hi, hi
    assert hi == hi.strip() and "  " not in hi


def test_no_banned_phrase_survives_in_any_user_facing_field_kalabhairav_jayanti():
    f = _row()
    assert _banned_en_hits(_en_fields(f)) == []
    for needle in _BANNED_HI:
        assert needle not in f.note_hi, needle


def test_the_ban_list_is_not_vacuous_it_catches_the_old_copy_kalabhairav_jayanti():
    assert {"vigil", "lamp", "worship"} <= set(_banned_en_hits(_OLD["note_en"]))
    assert {"appear"} <= set(_banned_en_hits(_OLD["significance_head"]))
    assert {"temple", "ujjain", "varanasi", "puja", "shrine"} <= set(_banned_en_hits(_OLD["observance_head"]))
    assert {"दीप", "जागरण", "पूजा", "रात्रि"} <= {n for n in _BANNED_HI if n in _OLD["note_hi"]}
    assert {"clock time"} <= set(_banned_en_hits("begins at 09:55 and ends at 9 am"))
    # Controls: the new copy trips none, and the word-bounded tokens do not fire inside innocent words.
    assert _banned_en_hits(_NEW["note_en"] + " " + _NEW["significance"] + " " + _NEW["observance"]) == []
    assert _banned_en_hits(_NEW["rule"] + " " + _NEW["observance_window"]) == []
    assert _banned_en_hits("a breakfast, a steadfast rule, a lamppost and a vowel") == []


def test_the_slug_is_not_in_the_abujha_set_and_no_field_names_abujha_or_panchak_kalabhairav_jayanti():
    """The abujha status of Kalabhairav Jayanti is UNSOURCED (0 hits) and out of scope; no field of the card names it. Control: a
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


def test_no_field_of_the_row_calls_the_tithi_auspicious_or_inauspicious_kalabhairav_jayanti():
    f = _row()
    for field in ("note_en", "rule", "observance_window", "significance", "observance"):
        low = getattr(f, field).lower()
        assert "auspicious" not in low and "inauspicious" not in low, field
    for needle in ("शुभ", "अशुभ", "मंगल"):
        assert needle not in f.note_hi, needle


def test_the_rule_and_the_window_are_unchanged_kalabhairav_jayanti():
    """verify_lunar_observances Gate B reads rows whose rule names a tithi; the rule stays as the gate reads it."""
    f = _row()
    assert f.rule == _NEW["rule"]
    assert f.observance_window == "evening, Ashtami running after sunset"


def test_the_name_dates_and_priority_are_unchanged_kalabhairav_jayanti():
    f = _row()
    assert f.name_en == _NEW["name_en"]
    assert f.name_hi == _NEW["name_hi"]
    assert f.dates == _NEW["dates"]
    assert f.priority == _NEW["priority"]


def test_the_json_fixture_agrees_with_the_registry_kalabhairav_jayanti():
    data = json.loads(_EXPECTED_JSON.read_text(encoding="utf-8"))
    row = data["festivals"][_SLUG]
    assert row["rule"] == _NEW["rule"] == _row().rule
    assert row["observance_window"] == _NEW["observance_window"] == _row().observance_window
    assert {int(y): d for y, d in row["dates"].items()} == _NEW["dates"]
    assert row["tithi_based"] is True
    assert "2026-12-27" in row["note"] and "slice 38" in row["note"] and "recorded 2026-11-21" in row["note"]
    assert "not re-fetched on 2026-12-27" in row["note"] and "sunrise-tithi reckoning would pick the 21st" in row["note"]
    rel = next(r for r in data["tithi_interval_invariants"] if r["a"] == _SLUG and r["b"] == "vivah-panchami")
    assert rel["tithis"] == 12 and rel["min_days"] == 11 and rel["max_days"] == 14


def test_the_prompt_and_email_table_carries_the_new_notes_on_all_three_dates_kalabhairav_jayanti():
    f = _row()
    seen = 0
    for year, iso in f.dates.items():
        entries = [e for e in festivals.FESTIVALS_BY_DATE[year][iso] if e["slug"] == _SLUG]
        assert len(entries) == 1, iso
        assert entries[0]["note_en"] == _NEW["note_en"] and entries[0]["note_hi"] == _NEW["note_hi"], iso
        seen += 1
    assert seen == 3


@pytest.mark.parametrize("iso", ["2026-12-01", "2027-11-20", "2028-11-09"])
def test_acceptance_the_panchang_date_page_shows_the_new_note_and_none_of_the_old_kalabhairav_jayanti(client, iso):
    r = client.get(f"/panchang/{iso}?city=New Delhi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _NEW["note_en"] in page, iso
    assert _NEW["name_en"] in page
    for phrase in _OLD["page_banned"]:
        assert phrase.lower() not in page.lower(), (iso, phrase)
    assert _OLD["note_en"] not in page
    assert "vigil" in _OLD["note_en"]  # control: the old note trips the predicate


def test_the_festivals_card_renders_the_new_text_and_not_the_old_kalabhairav_jayanti(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 5, 15))
    r = client.get("/festivals")
    assert r.status_code == 200
    page = html.unescape(r.text)
    f = _row()
    assert f.significance in page and f.observance in page
    assert _OLD["observance_head"] not in page and _OLD["note_en"] not in page and _OLD["significance_head"] not in page


def test_the_hindi_festivals_card_renders_the_new_note_and_not_the_old_kalabhairav_jayanti(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 5, 15))
    r = client.get("/festivals?lang=hi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _row().note_hi in page
    assert _OLD["note_hi"] not in page


def test_no_deity_identification_in_the_row_kalabhairav_jayanti():
    """#2294: knowledge/*.md has 0 hits for Bhairava, so no field says who the day is for. name_en and name_hi are exempt: the name
    is the festival's name, not a claim. Controls: the pre-#2294 strings trip the same predicates, so the test is not vacuous."""
    f = _row()
    for field in ("note_en", "significance", "observance", "rule", "observance_window"):
        assert _DEITY_EN.findall(getattr(f, field)) == [], field
    for needle in _DEITY_HI:
        assert needle not in f.note_hi, needle
    assert {m.lower() for m in _DEITY_EN.findall(_PRE_2294["note_en"])} == {"bhairava", "shiva", "fierce"}
    assert {m.lower() for m in _DEITY_EN.findall(_PRE_2294["significance"])} == {"bhairava", "shiva", "fierce"}
    assert {n for n in _DEITY_HI if n in _PRE_2294["note_hi"]} == {"भैरव", "शिव", "उग्र"}
    assert {m.lower() for m in _DEITY_EN.findall(_OLD["note_en"])} == {"bhairava", "deity"}
    # The festival's own name carries "Kalabhairav" and must not trip the word-bounded pattern.
    assert _DEITY_EN.findall(_NEW["name_en"]) == []
