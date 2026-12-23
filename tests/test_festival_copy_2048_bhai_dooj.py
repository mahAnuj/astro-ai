"""#2048 slice 33: the bhai-dooj registry row stops asserting what no held source carries.

The row told users on /panchang/2026-11-11, /panchang/2027-10-31 and /panchang/2028-10-19 (and /festivals, the daily email and the
rashifal prompt through `note_en` / `note_hi`) that sisters apply tilak on their brothers' foreheads and pray for their long life,
that brothers give gifts in return, and its card said Bhai Dooj "closes the five days of Diwali", told the story of Yamuna feeding
her brother Yama and of the boon he gave (a brother who takes his sister's tilak "need not fear an untimely end"), compared it with
Raksha Bandhan, and gave the rite (tilak in the aparahna hours, aarti, roli and rice, a full meal, a gift in return, brothers
without a sister going to a cousin's house or a riverbank). None of that is in knowledge/*.md: 0 hits for Bhai, Dooj, Yamuna,
tilak, Raksha and aparahna; Dwitiya appears on one line only (vedic_reference.md L2130, the table of tithi names). data/ was
absent, so every absence is against the 11 knowledge/*.md files only.

The row now says what Drik Panchang (New Delhi) lists, one sentence about the tithi's place in the numbering of the lunar month and
the sunrise convention, and says outright that no observance source is cited. The registry dates are unchanged (Drik's). This
site's sunrise rule gives the same day in 2026, 2027 and 2028 (docs/decisions/2026-12-23-2048-bhai-dooj-2027.md).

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

_SLUG = "bhai-dooj"
_EXPECTED_JSON = Path(__file__).parent / "festival_dates_expected.json"
_TEMPLATE = Path(__file__).parent.parent / "src" / "astro_ai" / "templates" / "panchang.html"

_NEW = {
    "name_en": "Bhai Dooj",
    "name_hi": "भाई दूज",
    "note_en": "Listed by Drik Panchang (New Delhi): the Dwitiya (2nd) tithi of the Shukla paksha, the tithi after Pratipada.",
    "note_hi": "दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की द्वितीया तिथि, प्रतिपदा के बाद की तिथि।",
    "rule": "Kartika Shukla Dwitiya, as listed by Drik Panchang (New Delhi)",
    "observance_window": "Dwitiya tithi, as listed by Drik Panchang (New Delhi)",
    "significance": (
        "Dwitiya is the second tithi of the waxing Shukla paksha, the 2nd of the 30 tithis when a lunar month is numbered "
        "from the waxing fortnight, and the tithi after Pratipada. A tithi can begin partway through one civil day and end partway through the next, so the "
        "day listed here and the day on which the tithi is running at sunrise need not be the same. We cite no source for the "
        "customs of this day, so this card gives none."
    ),
    "observance": "We cite no source for how this day is observed, so this card does not say.",
    "dates": {2026: "2026-11-11", 2027: "2027-10-31", 2028: "2028-10-19"},
    "priority": 100,
}
_OLD = {
    "note_en": "Sisters apply tilak on brothers' foreheads, pray for their long life. Brothers gift in return.",
    "note_hi": "बहनें भाई के माथे पर तिलक लगाती हैं, उनकी दीर्घायु की प्रार्थना। भाई बदले में उपहार देते हैं।",
    "rule": "Kartika Shukla Dwitiya",
    "observance_window": "aparahna",
    "significance_head": "Bhai Dooj falls on the second tithi of Kartika's bright fortnight and closes the five days of Diwali.",
    "observance_head": "The tilak is applied in the aparahna hours, at the sister's home by custom.",
    "page_banned": ("apply tilak", "long life", "Brothers gift", "closes the five"),
}
_TEXT_FIELDS = ("note_en", "note_hi", "rule", "observance_window", "significance", "observance")

# The standing rule of tests/test_festival_copy_1778.py is that NO registry row says "classical"; this row's numbering sentence is
# worded "numbered from the waxing fortnight" for that reason, and the row's own test below reads every field, rule and window included.

# Lowercase English. name_en is exempt ('Bhai Dooj' is the festival's name). Short tokens that sit inside longer innocent words
# are word-bounded; the rest are substrings.
_BANNED_EN_SUBSTR = (
    "tilak", "yama", "yamuna", "sister", "brother", "raksha", "aarti", "roli", "gift", "five days", "diwali", "aparahna",
    "long life", "untimely", "boon", "bandhan", "protect", "blessing", "kartika's", "bright fortnight", "cousin", "riverbank",
    "meal", "custom of", "by custom", "traditionally", "bhau", "chitragupta", "dhanteras", "narak", "govardhan", "pradosh",
    "dusk", "muhurat", "auspicious", "fixed by", "drik uses", "drik follows", "kshaya", "skipped", "every year", "classically",
    "prescribed",
)
_BANNED_EN_WORD = ("fast", "fasting", "feed", "feeding", "forehead", "foreheads", "rice", "gifts")
_BANNED_HI = ("तिलक", "बहन", "भाई के", "दीर्घायु", "उपहार", "यम", "यमुना", "आरती", "रोली", "दिवाली", "दीपावली", "रक्षा")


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


def test_the_ban_list_is_not_vacuous_it_catches_the_old_copy():
    assert _banned_en_hits(_OLD["note_en"] + " " + _OLD["significance_head"] + " " + _OLD["observance_head"])
    assert {"tilak", "long life", "gift"} <= set(_banned_en_hits(_OLD["note_en"]))
    assert {"five days", "diwali"} <= set(_banned_en_hits(_OLD["significance_head"]))
    assert {"tilak", "aparahna"} <= set(_banned_en_hits(_OLD["observance_head"]))
    assert {"yama", "yamuna", "untimely"} <= set(_banned_en_hits("a story of Yamuna and Yama; an untimely end"))
    assert {"raksha", "aarti", "roli"} <= set(_banned_en_hits("Where Raksha Bandhan places her; aarti, roli and rice"))
    assert [n for n in _BANNED_HI if n in _OLD["note_hi"]] == ["तिलक", "बहन", "भाई के", "दीर्घायु", "उपहार"]
    # Controls: the new copy trips none; the word-bounded tokens do not fire inside innocent words; "classical" in any form does.
    assert _banned_en_hits(_NEW["note_en"] + " " + _NEW["significance"] + " " + _NEW["observance"]) == []
    assert _banned_en_hits("a breakfast, a steadfast rule, a pricey price and a feedback form") == []
    assert _banned_en_hits("the classical instruction is") == ["classical"]
    assert _banned_en_hits("the classical table's numbering") == ["classical"]


def test_the_rule_names_neither_purnima_nor_amavasya():
    """verify_lunar_observances Gate B reads only rows whose rule has either word (case-sensitive substrings); the row must stay
    out of it, and the window must not start 'sunrise' (Gate B would tighten it to offset 0) or name an observance time."""
    f = _row()
    assert "Purnima" not in f.rule and "Amavasya" not in f.rule
    assert not f.observance_window.lower().startswith("sunrise")
    for word in ("aparahna", "puja", "arghya", "snan", "muhurat", "chandrodaya", "bhadra", "pradosh", "dusk", "dawn", "sunrise"):
        assert word not in f.observance_window.lower(), word


def test_the_note_does_not_open_with_the_festival_name():
    f = _row()
    assert not f.note_en.lower().startswith("bhai")
    assert not f.note_hi.startswith("भाई")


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
    # The table's own note is a verification record (not user-facing): it records the Drik pages read and the sunrise agreement.
    assert "Drik" in row["note"] and "no kshaya" in row["note"] and "2027" in row["note"]
    assert "aparahna" in row["note"] and "none is used" in row["note"]


def test_the_prompt_and_email_table_carries_the_new_notes_on_all_three_dates():
    f = _row()
    seen = 0
    for year, iso in f.dates.items():
        entries = [e for e in festivals.FESTIVALS_BY_DATE[year][iso] if e["slug"] == _SLUG]
        assert len(entries) == 1, iso
        assert entries[0]["note_en"] == _NEW["note_en"] and entries[0]["note_hi"] == _NEW["note_hi"], iso
        seen += 1
    assert seen == 3


@pytest.mark.parametrize("iso", ["2026-11-11", "2027-10-31", "2028-10-19"])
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
