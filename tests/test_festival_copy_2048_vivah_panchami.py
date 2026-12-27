"""#2048 slice 39: the vivah-panchami registry row stops asserting what no held source carries.

The row told users on /panchang/2026-12-14, /panchang/2027-12-03 and /panchang/2028-11-21 (and /festivals, the daily email and the
rashifal prompt through `note_en` / `note_hi`) that the day is kept with a Ramcharitmanas recital at Janakpur and Ayodhya, that
temples stage the wedding with the images dressed as bride and groom and a procession, and that bhajan, kirtan and prasad fill the
day. None of it is in knowledge/*.md (0 hits for Sita, Janakpur, Ayodhya, Ramcharitmanas, Ramayana, Margashirsha, Tulsidas). data/
was absent, so every absence is against the 11 knowledge/*.md files only.

Date, rule, window and priority are unchanged. chart._tithi_at (New Delhi, IST, Lahiri) has Panchami from about 13:45 on Thu 2 Dec
2027 to about 16:14 on Fri 3 Dec, so it is running at midday on the 3rd only, the day Drik Panchang (New Delhi) prints, recorded
2026-11-21 (Drik was not re-read as a primary page on 2026-12-27). The copy states only "Panchami running at midday". The Hindi note
is UNREVIEWED by a Hindi speaker; only its script, closing danda and attribution words are asserted. Self-contained on purpose.
"""
from __future__ import annotations

import html
import json
import re
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

from astro_ai import festivals
from astro_ai.festival_registry import FESTIVALS

_SLUG = "vivah-panchami"
_EXPECTED_JSON = Path(__file__).parent / "festival_dates_expected.json"

_NEW = {
    "name_en": "Vivah Panchami",
    "name_hi": "विवाह पञ्चमी",
    "note_en": "Observed as the day of the wedding of Rama and Sita; the date is the Margashirsha Shukla Panchami (fifth tithi) running at midday, listed by Drik Panchang (New Delhi).",
    "note_hi": "राम और सीता के विवाह का दिन माना जाता है — दृक पंचांग (नई दिल्ली) के अनुसार मध्याह्न में चल रही मार्गशीर्ष शुक्ल पक्ष की पञ्चमी तिथि।",
    "rule": "Margashirsha Shukla Panchami",
    "observance_window": "madhyahna",
    "significance": (
        "Vivah Panchami is observed as the day of the wedding of Rama and Sita, on the fifth tithi (Panchami) of the bright "
        "fortnight of Margashirsha. The date given here is the day on which Panchami is running at midday, as the Drik Panchang "
        "for New Delhi lists it. Panchami begins on the afternoon of 2 December (about 13:45 IST) and ends on the afternoon of 3 "
        "December (about 16:14 IST), so it is current at sunrise and at midday on the 3rd; on the 2nd it begins only after midday. "
        "North Indian (purnimanta) and amanta almanacs name this bright fortnight the same way. We cite no source for the customs "
        "of this day, so this card gives none."
    ),
    "observance": "We cite no source for how this day is observed, so this card does not say.",
    "dates": {2026: "2026-12-14", 2027: "2027-12-03", 2028: "2028-11-21"},
    "priority": 100,
}
_OLD = {
    "note_en": "Commemorates the marriage of Rama and Sita — observed with Ramcharitmanas recital, especially at Janakpur and Ayodhya.",
    "note_hi": "राम-सीता विवाह की स्मृति — रामचरितमानस पाठ के साथ, विशेषकर जनकपुर और अयोध्या में।",
    "significance_head": "Vivah Panchami commemorates the wedding of Rama and Sita, which tradition places on the fifth tithi",
    "observance_head": "Temples of Rama and Sita stage the wedding ritual, with the images dressed as bride and groom and a procession in the day",
    "page_banned": ("Janakpur", "Ayodhya", "Ramcharitmanas", "kirtan", "Prasad"),
}
_TEXT_FIELDS = ("note_en", "note_hi", "rule", "observance_window", "significance", "observance")

# Lowercase English. name_en is exempt. Short tokens are word-bounded. The significance prints two Panchami clock times on purpose
# (pinned exactly below and against the ephemeris), so clock times are checked on the OTHER fields only.
_BANNED_EN_SUBSTR = (
    "janakpur", "ayodhya", "ramcharit", "ramayan", "tulsidas", "bhajan", "kirtan", "prasad", "procession", "temple", "shrine", "puja",
    "worship", "devotee", "recit", "dressed", "stage", "re-enact", "tradition places", "scripture", "auspicious", "favourable",
    "muhurat", "sacred", "holy", "merit", "benefit", "classical", "traditionally", "by custom", "abujha", "panchak", "protect",
    "new work", "same night", "commemorat",
)
_BANNED_EN_WORD = ("fast", "fasting", "vow", "priest", "forbidden", "tradition", "bride", "groom", "images")
_BANNED_HI = ("जनकपुर", "अयोध्या", "रामचरितमानस", "भजन", "कीर्तन", "प्रसाद", "जुलूस", "पूजा", "मंदिर", "शुभ", "अशुभ", "मुहूर्त", "पवित्र", "स्मृति")
_IST = ZoneInfo("Asia/Kolkata")


def _row():
    return next(f for f in FESTIVALS if f.slug == _SLUG)


def _en_fields(f):
    return " ".join(getattr(f, x) for x in _TEXT_FIELDS if x != "note_hi")


def _banned_en_hits(text):
    low = text.lower()
    hits = [w for w in _BANNED_EN_SUBSTR if w in low]
    hits += [w for w in _BANNED_EN_WORD if re.search(rf"\b{w}\b", low)]
    return hits


def _clock(text):
    return re.findall(r"\d{1,2}:\d\d|\b\d{1,2}\s*(?:am|pm)\b", text.lower())


def test_the_row_carries_the_exact_new_english_copy_vivah_panchami():
    f = _row()
    for field in ("note_en", "rule", "observance_window", "significance", "observance"):
        assert getattr(f, field) == _NEW[field], field


def test_the_hindi_note_is_exact_devanagari_attributed_and_ends_in_a_danda_vivah_panchami():
    hi = _row().note_hi
    assert hi == _NEW["note_hi"]
    assert re.search(r"[ऀ-ॿ]", hi), hi
    assert hi.endswith("।"), hi
    assert not re.search(r"[A-Za-z]", hi), hi
    assert "दृक पंचांग (नई दिल्ली)" in hi, hi
    assert hi == hi.strip() and "  " not in hi


def test_no_banned_phrase_survives_in_any_user_facing_field_vivah_panchami():
    f = _row()
    assert _banned_en_hits(_en_fields(f)) == []
    for field in ("note_en", "rule", "observance_window", "observance"):
        assert _clock(getattr(f, field)) == [], field
    for needle in _BANNED_HI:
        assert needle not in f.note_hi, needle


def test_the_ban_list_is_not_vacuous_it_catches_the_old_copy_vivah_panchami():
    assert {"ramcharit", "janakpur", "ayodhya", "recit"} <= set(_banned_en_hits(_OLD["note_en"]))
    assert {"tradition places", "commemorat"} <= set(_banned_en_hits(_OLD["significance_head"]))
    assert {"temple", "procession", "stage", "dressed"} <= set(_banned_en_hits(_OLD["observance_head"]))
    assert {"जनकपुर", "अयोध्या", "रामचरितमानस", "स्मृति"} <= {n for n in _BANNED_HI if n in _OLD["note_hi"]}
    assert len(_clock("begins at 09:55 and ends at 9 am")) == 2
    # Controls: the new copy trips none, and the word-bounded tokens do not fire inside innocent words.
    assert _banned_en_hits(_NEW["note_en"] + " " + _NEW["significance"] + " " + _NEW["observance"]) == []
    assert _banned_en_hits(_NEW["rule"] + " " + _NEW["observance_window"]) == []
    assert _banned_en_hits("a breakfast, a steadfast rule, a vowel and a traditional word") == []


def test_no_field_of_the_row_calls_the_tithi_auspicious_or_names_a_muhurat_vivah_panchami():
    f = _row()
    for field in _TEXT_FIELDS:
        low = getattr(f, field).lower()
        assert "auspicious" not in low and "muhurat" not in low and "abujha" not in low and "panchak" not in low, field
    for needle in ("शुभ", "अशुभ", "मंगल", "मुहूर्त", "अबूझ", "पंचक"):
        assert needle not in f.note_hi, needle


def test_the_rule_and_the_window_are_unchanged_vivah_panchami():
    """verify_lunar_observances Gate B reads rows whose rule names a tithi; the rule and the madhyahna window stay as it reads them."""
    f = _row()
    assert f.rule == "Margashirsha Shukla Panchami"
    assert f.observance_window == "madhyahna"


def test_the_name_dates_and_priority_are_unchanged_vivah_panchami():
    f = _row()
    assert f.name_en == _NEW["name_en"]
    assert f.name_hi == _NEW["name_hi"]
    assert f.dates == _NEW["dates"]
    assert f.priority == _NEW["priority"]


def test_the_clock_times_the_significance_prints_are_the_ephemeris_vivah_panchami():
    """The only clock times on the card are the Panchami start and end on 2027-12-02 / 2027-12-03; they are re-derived here."""
    from astro_ai import chart

    def idx(t):
        return chart._tithi_at(chart.julian_day_utc(t))[0]

    def edge(lo, hi, below):
        while (hi - lo).total_seconds() > 1:
            mid = lo + (hi - lo) / 2
            lo, hi = (mid, hi) if idx(mid) == below else (lo, mid)
        return hi

    def at(d, h):
        return datetime(2027, 12, d, h, tzinfo=_IST)

    start, end = edge(at(2, 6), at(2, 20), 3), edge(at(3, 6), at(3, 20), 4)
    for got, (h, m) in ((start, (13, 45)), (end, (16, 14))):
        assert abs(got - got.replace(hour=h, minute=m, second=0, microsecond=0)).total_seconds() <= 120, got
    assert _clock(_row().significance) == ["13:45", "16:14"]
    assert "13:45" in _NEW["significance"] and "16:14" in _NEW["significance"]


def test_the_json_fixture_agrees_with_the_registry_vivah_panchami():
    data = json.loads(_EXPECTED_JSON.read_text(encoding="utf-8"))
    row = data["festivals"][_SLUG]
    assert row["rule"] == _NEW["rule"] == _row().rule
    assert row["observance_window"] == _NEW["observance_window"] == _row().observance_window
    assert {int(y): d for y, d in row["dates"].items()} == _NEW["dates"]
    assert row["tithi_based"] is True
    assert "2026-12-27" in row["note"] and "slice 39" in row["note"] and "recorded 2026-11-21" in row["note"]
    assert "not re-read as a primary page on 2026-12-27" in row["note"] and "No Adhika month in 2027" in row["note"]
    rel = next(r for r in data["tithi_interval_invariants"] if r["a"] == _SLUG and r["b"] == "gita-jayanti")
    assert rel["tithis"] == 6 and rel["min_days"] == 5 and rel["max_days"] == 7


def test_the_prompt_and_email_table_carries_the_new_notes_on_all_three_dates_vivah_panchami():
    f = _row()
    seen = 0
    for year, iso in f.dates.items():
        entries = [e for e in festivals.FESTIVALS_BY_DATE[year][iso] if e["slug"] == _SLUG]
        assert len(entries) == 1, iso
        assert entries[0]["note_en"] == _NEW["note_en"] and entries[0]["note_hi"] == _NEW["note_hi"], iso
        seen += 1
    assert seen == 3


@pytest.mark.parametrize("iso", ["2026-12-14", "2027-12-03", "2028-11-21"])
def test_acceptance_the_panchang_date_page_shows_the_new_note_and_none_of_the_old_vivah_panchami(client, iso):
    r = client.get(f"/panchang/{iso}?city=New Delhi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _NEW["note_en"] in page, iso
    assert _NEW["name_en"] in page
    for phrase in _OLD["page_banned"]:
        assert phrase.lower() not in page.lower(), (iso, phrase)
    assert _OLD["note_en"] not in page
    assert "janakpur" in _OLD["note_en"].lower()  # control: the old note trips the predicate


def test_the_festivals_card_renders_the_new_text_and_not_the_old_vivah_panchami(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 11, 25))
    r = client.get("/festivals")
    assert r.status_code == 200
    page = html.unescape(r.text)
    f = _row()
    assert f.significance in page and f.observance in page
    assert _OLD["observance_head"] not in page and _OLD["note_en"] not in page and _OLD["significance_head"] not in page


def test_the_hindi_festivals_card_renders_the_new_note_and_not_the_old_vivah_panchami(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 11, 25))
    r = client.get("/festivals?lang=hi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _row().note_hi in page
    assert _OLD["note_hi"] not in page
