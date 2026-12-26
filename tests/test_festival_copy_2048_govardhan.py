"""#2048 slice 32: the govardhan-puja registry row stops asserting what no held source carries.

The row told users on /panchang/2026-11-10, /panchang/2027-10-30 and /panchang/2028-10-18 (and /festivals, the daily email and the
rashifal prompt through `note_en` / `note_hi`) that Govardhan Puja is "the day Krishna lifted Mt Govardhan", with cows honoured and an
annakut prepared, and its card said it falls "the day after Diwali", that Krishna held the hill up on one finger for seven days to
shelter Braj from Indra's rain, that "in Braj and Gujarat it is also Annakut" and "in Gujarat it begins the new year", and that a
cowdung hill is worshipped with parikrama, fifty-six dishes are offered and the Govardhan stone is given abhishek. None of that is in
knowledge/*.md: 0 hits for Govardhan, Annakut, Bali, Gujarat and Kartik; Pratipada appears once (vedic_reference.md L2129, the table
of tithi names). "The day after Diwali" was also false in 2026: Drik lists Diwali on 2026-11-08 and Govardhan Puja on 2026-11-10.
data/ was absent, so every absence is against the 11 knowledge/*.md files only.

The row now says what Drik Panchang (New Delhi) lists, one sentence about the tithi's place in the numbering of the lunar month and the sunrise
convention, and says outright that no observance source is cited. The registry dates are unchanged (Drik's). This site's sunrise rule
gives the same day in 2026 and 2027 and a DIFFERENT one in 2028 (Pratipada has no sunrise that year); #2132: chief ruled 2026-12-26 to
keep Drik's date and disclose the difference in the significance, computed facts only
(docs/decisions/2026-12-26-2132-govardhan-2028-drik-date-disclosed.md, docs/decisions/2026-12-23-2048-govardhan-puja-2027.md).

A phrase test: it catches only the wordings it names, not every possible rewording. The Hindi note is the auditor's plain-language
draft and is UNREVIEWED by a Hindi speaker; no gate checks Hindi grammar, so only its script, closing danda and attribution words are
asserted. Self-contained on purpose (it does not extend tests/test_festival_copy_2122.py's _ROWS).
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

_SLUG = "govardhan-puja"
_EXPECTED_JSON = Path(__file__).parent / "festival_dates_expected.json"
_TEMPLATE = Path(__file__).parent.parent / "src" / "astro_ai" / "templates" / "panchang.html"

_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)

_NEW = {
    "name_en": "Govardhan Puja",
    "name_hi": "गोवर्धन पूजा",
    "note_en": "Listed by Drik Panchang (New Delhi): the Pratipada (1st) tithi of the Shukla paksha, the tithi after Amavasya.",
    "note_hi": "दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की प्रतिपदा तिथि, अमावस्या के बाद की तिथि।",
    "rule": "Kartika Shukla Pratipada, as listed by Drik Panchang (New Delhi)",
    "observance_window": "Pratipada tithi, as listed by Drik Panchang (New Delhi)",
    "significance": (
        "Pratipada is the first tithi of the waxing Shukla paksha, the 1st of the 30 tithis when a lunar month is numbered "
        "from the waxing fortnight, and the tithi after Amavasya. A tithi can begin partway through one civil day and end partway through the next, so the "
        "day listed here and the day on which the tithi is running at sunrise need not be the same: Drik Panchang (New Delhi) lists "
        "this day on 18 October 2028, while this site's New Delhi sunrise count finds Amavasya running at sunrise on 18 October 2028 "
        "and Dwitiya on 19 October, with no sunrise inside the Pratipada between them. We cite no source for the "
        "customs of this day, so this card gives none."
    ),
    "observance": "We cite no source for how this day is observed, so this card does not say.",
    "dates": {2026: "2026-11-10", 2027: "2027-10-30", 2028: "2028-10-18"},
    "priority": 100,
}
_OLD = {
    "note_en": "The day Krishna lifted Mt Govardhan — honour cows, prepare annakut (mountain of food).",
    "note_hi": "जिस दिन कृष्ण ने गोवर्धन पर्वत उठाया — गायों का सम्मान, अन्नकूट तैयार करें।",
    "rule": "Kartika Shukla Pratipada",
    "observance_window": "sunrise",
    "significance_head": "Govardhan Puja falls on the first tithi of Kartika's bright fortnight, the day after Diwali.",
    "observance_head": "A small hill of cowdung or earth is shaped in the courtyard",
    "page_banned": ("Mt Govardhan", "annakut", "honour cows", "Krishna lifted"),
}
_TEXT_FIELDS = ("note_en", "note_hi", "rule", "observance_window", "significance", "observance")

# The standing rule of tests/test_festival_copy_1778.py is that NO registry row says "classical". The numbering sentence was first
# drafted "the classical table's numbering" and reworded to "numbered from the waxing fortnight" so that rule is not narrowed; the PAGE
# (templates/learn/govardhan-puja-2027.html) keeps its auditor-approved "classical table" sentences, this registry row does not.

# Lowercase English. name_en is exempt ('Govardhan Puja' is the festival's name). Short tokens that sit inside longer innocent words
# are word-bounded; the rest are substrings.
_BANNED_EN_SUBSTR = (
    "annakut", "govardhan", "krishna", "indra", "braj", "cattle", "parikrama", "shila", "abhishek", "gujarat", "new year",
    "after diwali", "day after", "sustenance", "lesson", "miracle", "diwali", "dhanteras", "narak", "bhai dooj",
    "pradosh", "midday", "dusk", "pre-dawn", "before dawn", "before sunrise", "arunodaya", "muhurat", "auspicious", "lakshmi", "puja",
    "fifty-six", "cowdung", "dishes", "fixed by", "drik uses", "drik follows", "almanac working correctly", "texts rate",
    "bali", "vamana", "dyuta", "gambling", "samvat", "kshaya", "skipped", "every year", "classically", "prescribed",
)
_BANNED_EN_WORD = ("cow", "cows", "bull", "bullock", "bullocks", "hill", "mount", "mountain", "finger", "rain", "seven", "feed", "feeding")
_BANNED_HI = ("गोवर्धन", "अन्नकूट", "कृष्ण", "गाय", "इंद्र", "इन्द्र", "ब्रज", "पर्वत", "गुजरात", "दिवाली", "दीपावली", "लक्ष्मी")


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
    """The standing rule (tests/test_festival_copy_1778.py scans every row, with no exemption) is that no registry row claims a
    classical authority. That test does not read `rule`, so the row's own test reads every field, rule and window included, and the
    numbering sentence is pinned to its reworded form."""
    f = _row()
    for field in ("name_en", "name_hi", "note_en", "note_hi", "rule", "observance_window", "significance", "observance"):
        assert "classical" not in getattr(f, field).lower(), field
    assert "numbered from the waxing fortnight" in f.significance


def test_the_ban_list_is_not_vacuous_it_catches_the_old_copy():
    assert _banned_en_hits(_OLD["note_en"] + " " + _OLD["significance_head"] + " " + _OLD["observance_head"])
    assert {"annakut", "krishna", "govardhan"} <= set(_banned_en_hits(_OLD["note_en"]))
    assert {"diwali", "day after", "after diwali"} <= set(_banned_en_hits(_OLD["significance_head"]))
    assert {"cowdung", "hill"} <= set(_banned_en_hits(_OLD["observance_head"]))
    assert [n for n in _BANNED_HI if n in _OLD["note_hi"]] == ["गोवर्धन", "अन्नकूट", "कृष्ण", "गाय", "पर्वत"]
    # Controls: the new copy trips none; the word-bounded tokens do not fire inside innocent words; "classical" in any form does.
    assert _banned_en_hits(_NEW["note_en"] + " " + _NEW["significance"]) == []
    assert _banned_en_hits("a boiling kettle, a cowled monk and a chilly amount") == []
    assert _banned_en_hits("the classical instruction is") == ["classical"]
    assert _banned_en_hits("the classical table's numbering") == ["classical"]
    assert _banned_en_hits("a hill of cattle") == ["cattle", "hill"]


def test_dwitiya_is_named_once_and_only_in_the_significance():
    """#2132 lets the significance name Dwitiya (the 19 October 2028 sunrise tithi) and nothing else may: the narrower pin that
    replaces the blanket ban, so Bhai Dooj's tithi cannot drift into the note, rule, window or observance."""
    f = _row()
    for field in ("note_en", "rule", "observance_window", "observance"):
        assert "dwitiya" not in getattr(f, field).lower(), field
    assert f.significance.count("Dwitiya") == 1
    assert len(re.findall("dwitiya", _en_fields(f).lower())) == 1


def _idx(t):
    from astro_ai import chart

    return chart._tithi_at(chart.julian_day_utc(t))[0]


def _sunrise_idx(d):
    from astro_ai import chart

    return _idx(chart._sunrise_sunset(d, *_DELHI, _IST)[0])


def _clause_holds(d_listed):
    """The 'Amavasya running at sunrise on <the listed day>' predicate, from the site's own count (index 29 is Amavasya)."""
    return _sunrise_idx(d_listed) == 29


def test_the_2028_clause_matches_the_sites_own_sunrise_count():
    """#2132: the sentence the significance carries about 2028 is pinned against chart._tithi_at and chart._sunrise_sunset (the
    issue's repro), not against prose. The date in the clause is built from the registry's own 2028 date, so moving it goes red."""
    f = _row()
    listed = date.fromisoformat(f.dates[2028])
    nxt = date.fromordinal(listed.toordinal() + 1)
    prev = date.fromordinal(listed.toordinal() - 1)
    listed_txt = f"{listed.day} October {listed.year}"
    clause = (
        f"Drik Panchang (New Delhi) lists this day on {listed_txt}, while this site's New Delhi sunrise count finds Amavasya "
        f"running at sunrise on {listed_txt} and Dwitiya on {nxt.day} October, with no sunrise inside the Pratipada between them."
    )
    assert clause in f.significance
    # Amavasya (index 29) at sunrise on the listed day, Dwitiya (index 1) at the next sunrise.
    assert _sunrise_idx(listed) == 29
    assert _sunrise_idx(nxt) == 1
    # Pratipada (index 0) is running at noon IST on the listed day, so it lies strictly between the two sunrises and holds none.
    assert _idx(datetime(listed.year, listed.month, listed.day, 12, 0, tzinfo=_IST)) == 0
    # The day before is not Pratipada at sunrise either, so no day in the run has Pratipada at sunrise.
    assert _sunrise_idx(prev) != 0
    # Controls: the predicate is not vacuous; it is false for the 17th and for the 19th.
    assert _clause_holds(listed)
    assert not _clause_holds(prev)
    assert not _clause_holds(nxt)


def test_the_rule_names_neither_purnima_nor_amavasya():
    """verify_lunar_observances Gate B reads only rows whose rule has either word (case-sensitive substrings). Drik's 2028 date is
    not the sunrise day, so the row must stay out of that gate; the window must not start 'sunrise' for the same reason (Gate B
    would tighten it to offset 0)."""
    f = _row()
    assert "Purnima" not in f.rule and "Amavasya" not in f.rule
    assert not f.observance_window.lower().startswith("sunrise")
    for word in ("puja", "arghya", "snan", "muhurat", "chandrodaya", "bhadra", "pradosh", "dusk", "dawn", "sunrise"):
        assert word not in f.observance_window.lower(), word


def test_the_note_does_not_open_with_the_festival_name():
    f = _row()
    assert not f.note_en.lower().startswith("govardhan")
    assert not f.note_hi.startswith("गोवर्धन")


def test_the_name_dates_and_priority_are_unchanged():
    f = _row()
    assert f.name_en == _NEW["name_en"]
    assert f.name_hi == _NEW["name_hi"]
    assert f.dates == _NEW["dates"]
    assert f.priority == _NEW["priority"]


def test_the_json_fixture_agrees_with_the_registry():
    row = json.loads(_EXPECTED_JSON.read_text(encoding="utf-8"))["festivals"][_SLUG]
    assert row["rule"] == _NEW["rule"] == _row().rule
    assert row["observance_window"] == _NEW["observance_window"] == _row().observance_window
    assert {int(y): d for y, d in row["dates"].items()} == _NEW["dates"]
    assert row["tithi_based"] is True
    # The table's own note is a verification record (not user-facing): it records the 2028 disagreement as data.
    assert "2028" in row["note"] and "kshaya" in row["note"] and "Drik" in row["note"]
    assert "the day after Diwali" not in row["note"]



def test_the_expected_table_records_the_2132_ruling_as_a_closed_disagreement():
    """The ruling is recorded where the disagreement is, so the note cannot go back to calling it a pending product call."""
    note = json.loads(_EXPECTED_JSON.read_text(encoding="utf-8"))["festivals"][_SLUG]["note"]
    assert "#2132" in note and "disagreement is closed" in note
    assert "is a product call (" not in note


def test_the_2028_clause_gives_no_account_of_drik_rule_or_a_custom():
    """#2132 (chief): the clause says only what is computed. Drik's own rule is recorded as could-not-verify and knowledge/*.md has no
    kshaya or pradosh, so none of those words, nor a verdict on which day is right, may enter the significance."""
    low = _row().significance.lower()
    for word in ("midday", "pradosh", "kshaya", "drik uses", "drik follows", "should", "correct", "skipped", "every year", "diwali"):
        assert word not in low, word
    assert low.count("we cite no source") == 1


def test_the_prompt_and_email_table_carries_the_new_notes_on_all_three_dates():
    f = _row()
    seen = 0
    for year, iso in f.dates.items():
        entries = [e for e in festivals.FESTIVALS_BY_DATE[year][iso] if e["slug"] == _SLUG]
        assert len(entries) == 1, iso
        assert entries[0]["note_en"] == _NEW["note_en"] and entries[0]["note_hi"] == _NEW["note_hi"], iso
        seen += 1
    assert seen == 3


@pytest.mark.parametrize("iso", ["2026-11-10", "2027-10-30", "2028-10-18"])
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
