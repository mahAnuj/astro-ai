"""#2106 + #2122 (follow-up to #2048 / #2087): the dhanteras and narak-chaturdashi registry rows stop asserting what no held
source carries.

The two rows told users on /panchang/2027-10-27 and /panchang/2027-10-28 (and /festivals, the daily email and the rashifal prompt
through `note_en` / `note_hi`) that Dhanteras is "Dhanvantari's day" with a pradosh Kubera-Lakshmi puja, a yama deepam, metal to
buy and a churning-of-the-ocean legend, and that Narak Chaturdashi is a pre-dawn oil bath, a Yama lamp facing south, Narakasura and
Satyabhama, Kali Chaudas and Roop Chaudas, "fixed by the Chaturdashi prevailing before dawn rather than at sunrise". None of that
is in knowledge/*.md (0 hits for pradosh, arunodaya, Dhanvantari, yama deepam, abhyanga and the rest; the only sourced rule is the
sunrise rule, vedic_reference.md L2374-2386); data/ was absent, so the astro-auditor ruled on knowledge/*.md alone. Each row now
says what Drik Panchang (New Delhi) lists, one sentence about the tithi and the sunrise convention, and says outright that no
observance source is cited.

The registry dates are unchanged (Drik's). Dhanteras 2026 and 2028 sit one day before this site's sunrise reckoning; Narak
Chaturdashi agrees on all three years. Which reckoning the site follows is a product call, not made here
(docs/decisions/2026-12-23-2106-2122-dhanteras-narak-registry-copy-drik-convention.md).

A phrase test: it catches only the wordings it names, not every possible rewording. The Hindi notes are the auditor's
plain-language draft and are UNREVIEWED by a Hindi speaker; no gate checks Hindi grammar, so only their script, closing danda and
attribution words are asserted.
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

_EXPECTED_JSON = Path(__file__).parent / "festival_dates_expected.json"
_TEMPLATE = Path(__file__).parent.parent / "src" / "astro_ai" / "templates" / "panchang.html"

_OBSERVANCE = "We cite no source for how this day is observed, so this card does not say."
_CONVENTION = (
    "A tithi can begin partway through one civil day and end partway through the next, so the day listed here and the day "
    "the tithi is at sunrise can differ by one."
)
_NO_SOURCE = "We cite no source for the customs of this day, so this card gives none."

_ROWS = {
    "dhanteras": {
        "name_en": "Dhanteras (Dhantrayodashi)",
        "name_hi": "धनतेरस (धनत्रयोदशी)",
        "note_en": "Listed by Drik Panchang (New Delhi): the Trayodashi (13th) tithi of the Krishna paksha, the first of the five "
                   "Diwali days.",
        "note_hi": "दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कृष्ण पक्ष की त्रयोदशी तिथि।",
        "rule": "Kartika Krishna Trayodashi (purnimanta), as listed by Drik Panchang (New Delhi)",
        "observance_window": "Trayodashi tithi, as listed by Drik Panchang (New Delhi)",
        "significance": (
            "Trayodashi is the thirteenth tithi, the 28th of the lunar month, in the waning Krishna paksha. " + _CONVENTION
            + " " + _NO_SOURCE
        ),
        "observance": _OBSERVANCE,
        "dates": {2026: "2026-11-06", 2027: "2027-10-27", 2028: "2028-10-15"},
        "priority": 100,
    },
    "narak-chaturdashi": {
        "name_en": "Narak Chaturdashi (Choti Diwali)",
        "name_hi": "नरक चतुर्दशी (छोटी दीवाली)",
        "note_en": "Listed by Drik Panchang (New Delhi): the Chaturdashi (14th) tithi of the Krishna paksha, the day before "
                   "Amavasya.",
        "note_hi": "दृक पंचांग (नई दिल्ली) में सूचीबद्ध — कृष्ण पक्ष की चतुर्दशी तिथि, अमावस्या से एक दिन पहले।",
        "rule": "Kartika Krishna Chaturdashi (purnimanta), as listed by Drik Panchang (New Delhi)",
        "observance_window": "Chaturdashi tithi, as listed by Drik Panchang (New Delhi)",
        "significance": (
            "Chaturdashi is the fourteenth tithi, the 29th of the lunar month, in the waning Krishna paksha, the day before "
            "Amavasya. " + _CONVENTION + " " + _NO_SOURCE
        ),
        "observance": _OBSERVANCE,
        "dates": {2026: "2026-11-08", 2027: "2027-10-28", 2028: "2028-10-17"},
        "priority": 20,
    },
}
_SLUGS = sorted(_ROWS)
_TEXT_FIELDS = ("note_en", "note_hi", "rule", "observance_window", "significance", "observance")

# Lowercase English. name_en is exempt ('Diwali', 'Choti Diwali' are the festival's names). Short tokens that sit inside longer
# innocent words are word-bounded; the rest are substrings.
_BANNED_EN_SUBSTR = (
    "pradosh", "dusk", "pre-dawn", "before dawn", "before sunrise", "arunodaya", "deepam", "deepak", "facing south", "kubera",
    "lakshmi", "puja", "metal", "silver", "brass", "vessel", "dhanvantari", "jayanti", "amrita", "churning", "ayurveda",
    "abhyanga", "ubtan", "snan", "ganga", "apamarga", "narakasura", "satyabhama", "sixteen thousand", "kali chaudas",
    "roop chaudas", "texts rate", "fixed by", "almanac working correctly", "drik uses", "drik follows",
)
_BANNED_EN_WORD = ("yama", "diya", "lamp", "oil", "bath", "buy", "gold", "ocean", "central")
_BANNED_HI = (
    "यम", "दीपक", "दीया", "धातु", "खरीद", "धन्वन्तरि", "प्रदोष", "कुबेर", "लक्ष्मी", "स्नान", "अभ्यंग", "नरकासुर",
    "सत्यभामा", "अपामार्ग", "गंगा", "दक्षिण",
)

_OLD = {
    "dhanteras": {
        "note_en": "First day of the Diwali sequence — Dhanvantari's day. Buy metal, light the yama deepam, and do Kubera-Lakshmi "
                   "puja at pradosh.",
        "note_hi": "दीपावली पर्व का प्रथम दिन — धन्वन्तरि जयन्ती। धातु खरीदें, यम दीपक जलाएँ, प्रदोष काल में कुबेर-लक्ष्मी पूजन करें।",
        "observance_head": "Buying metal is the day's best-known custom",
        "page_banned": ("Dhanvantari", "yama deepam", "Kubera", "Buy metal", "Buying metal", "pradosh"),
    },
    "narak-chaturdashi": {
        "note_en": "The pre-dawn oil bath, and one lamp facing south for Yama. Some years it falls on Diwali itself.",
        "note_hi": "प्रातःकाल अभ्यंग स्नान और द्वार पर दक्षिणमुखी यम दीपक। कुछ वर्षों में यह दीपावली के दिन ही पड़ती है।",
        "observance_head": "The abhyanga snan is the central act",
        "page_banned": ("oil bath", "Yama deepak", "facing south", "Narakasura", "Satyabhama", "Kali Chaudas", "abhyanga"),
    },
}


def _row(slug):
    return next(f for f in FESTIVALS if f.slug == slug)


def _en_text(f):
    return " ".join((f.note_en, f.rule, f.observance_window, f.significance, f.observance)).lower()


def _banned_en_hits(text):
    low = text.lower()
    hits = [w for w in _BANNED_EN_SUBSTR if w in low]
    hits += [w for w in _BANNED_EN_WORD if re.search(rf"\b{w}\b", low)]
    return hits


@pytest.mark.parametrize("slug", _SLUGS)
def test_the_row_carries_the_exact_new_english_copy(slug):
    f, want = _row(slug), _ROWS[slug]
    for field in ("note_en", "rule", "observance_window", "significance", "observance"):
        assert getattr(f, field) == want[field], (slug, field)


@pytest.mark.parametrize("slug", _SLUGS)
def test_the_hindi_note_is_exact_devanagari_attributed_and_ends_in_a_danda(slug):
    hi = _row(slug).note_hi
    assert hi == _ROWS[slug]["note_hi"], slug
    assert re.search(r"[ऀ-ॿ]", hi), hi
    assert hi.endswith("।"), hi
    assert not re.search(r"[A-Za-z]", hi), hi
    assert "दृक पंचांग (नई दिल्ली)" in hi, hi
    assert hi == hi.strip() and "  " not in hi


@pytest.mark.parametrize("slug", _SLUGS)
def test_no_banned_phrase_survives_in_any_user_facing_field(slug):
    """Every English field and the Hindi note; name_en / name_hi are exempt (they carry 'Diwali' and 'Choti Diwali')."""
    f = _row(slug)
    assert _banned_en_hits(" ".join(getattr(f, x) for x in _TEXT_FIELDS if x != "note_hi")) == [], slug
    for needle in _BANNED_HI:
        assert needle not in f.note_hi, (slug, needle)


@pytest.mark.parametrize("slug", _SLUGS)
def test_the_ban_list_is_not_vacuous_it_catches_the_old_copy(slug):
    old = _OLD[slug]
    assert _banned_en_hits(old["note_en"] + " " + old["observance_head"]), slug
    assert [n for n in _BANNED_HI if n in old["note_hi"]], slug
    # Control: the new copy trips none, and the word-bounded tokens do not fire inside innocent words.
    assert _banned_en_hits(_ROWS[slug]["note_en"] + " " + _ROWS[slug]["significance"]) == []
    assert _banned_en_hits("a boiling kettle, a doily and a lampoon") == []
    assert _banned_en_hits("an oil bath") == ["oil", "bath"]


@pytest.mark.parametrize("slug", _SLUGS)
def test_the_name_dates_and_priority_are_unchanged(slug):
    f, want = _row(slug), _ROWS[slug]
    assert f.name_en == want["name_en"]
    assert f.name_hi == want["name_hi"]
    assert f.dates == want["dates"]
    assert f.priority == want["priority"]


@pytest.mark.parametrize("slug", _SLUGS)
def test_the_json_fixture_agrees_with_the_registry(slug):
    row = json.loads(_EXPECTED_JSON.read_text(encoding="utf-8"))["festivals"][slug]
    assert row["rule"] == _ROWS[slug]["rule"] == _row(slug).rule
    assert row["observance_window"] == _ROWS[slug]["observance_window"] == _row(slug).observance_window
    assert {int(y): d for y, d in row["dates"].items()} == _ROWS[slug]["dates"]
    assert row["tithi_based"] is True
    # The table's own note is a verification record (not user-facing) but must not restate the retired rules as fact.
    assert "Fixed by the Chaturdashi prevailing before dawn" not in row["note"], slug
    assert "The pradosh window, not sunrise, is what places it" not in row["note"], slug


@pytest.mark.parametrize("slug", _SLUGS)
def test_the_window_is_not_a_date_selector_and_not_a_worship_time(slug):
    """Gate B tightens any window starting 'sunrise' to offset 0; Drik's Dhanteras 2026 and 2028 are not the sunrise day."""
    w = _row(slug).observance_window.lower()
    assert not w.startswith("sunrise")
    for word in ("puja", "arghya", "snan", "abhyanga", "muhurat", "chandrodaya", "bhadra", "kutup", "pradosh", "dusk", "dawn"):
        assert word not in w, word


@pytest.mark.parametrize("slug", _SLUGS)
def test_the_prompt_and_email_table_carries_the_new_notes_on_all_three_dates(slug):
    f = _row(slug)
    seen = 0
    for year, iso in f.dates.items():
        entries = [e for e in festivals.FESTIVALS_BY_DATE[year][iso] if e["slug"] == slug]
        assert len(entries) == 1, iso
        assert entries[0]["note_en"] == _ROWS[slug]["note_en"] and entries[0]["note_hi"] == f.note_hi, iso
        seen += 1
    assert seen == 3


@pytest.mark.parametrize("slug,iso", [
    ("dhanteras", "2027-10-27"), ("dhanteras", "2026-11-06"), ("dhanteras", "2028-10-15"),
    ("narak-chaturdashi", "2027-10-28"), ("narak-chaturdashi", "2026-11-08"), ("narak-chaturdashi", "2028-10-17"),
])
def test_acceptance_the_panchang_date_page_shows_the_new_note_and_none_of_the_old(client, slug, iso):
    r = client.get(f"/panchang/{iso}")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _ROWS[slug]["note_en"] in page, (slug, iso)
    assert _ROWS[slug]["name_en"] in page
    for phrase in _OLD[slug]["page_banned"]:
        assert phrase not in page, (iso, phrase)
    assert _OLD[slug]["note_en"] not in page
    # Control: the predicate is not vacuous; the old note would have tripped it.
    assert [p for p in _OLD[slug]["page_banned"] if p in _OLD[slug]["note_en"]]


def test_the_panchang_template_still_prints_the_note():
    """The acceptance tests above read `{{ festival.note_en }}`; if the template stopped printing it they would go red
    for the wrong reason, so the dependency is pinned here."""
    assert "{{ festival.note_en }}" in _TEMPLATE.read_text(encoding="utf-8")


@pytest.mark.parametrize("slug", _SLUGS)
def test_the_festivals_card_renders_the_new_text_and_not_the_old(client, monkeypatch, slug):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2026, 10, 1))
    r = client.get("/festivals")
    assert r.status_code == 200
    page = html.unescape(r.text)
    f = _row(slug)
    # The whole page is scanned because the card's own name also appears in the timeline strip above it.
    assert f.significance in page
    assert f.observance in page
    assert f"almanac reckoning: {f.observance_window}" in page
    assert _OLD[slug]["observance_head"] not in page
    assert _OLD[slug]["note_en"] not in page


@pytest.mark.parametrize("slug", _SLUGS)
def test_the_hindi_festivals_card_renders_the_new_note_and_not_the_old(client, monkeypatch, slug):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2026, 10, 1))
    r = client.get("/festivals?lang=hi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _row(slug).note_hi in page
    assert _OLD[slug]["note_hi"] not in page
