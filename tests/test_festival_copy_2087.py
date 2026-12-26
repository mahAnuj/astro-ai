"""#2087 (follow-up to #2048 / #1764 / #1879): the mahalaya-amavasya row stops asserting what no held source carries.

The row told users on /panchang/2027-09-29 (and /festivals, the daily email and the rashifal prompt through `note_en` /
`note_hi`) that the day is the "Last day of Pitru Paksha", that shraddha is offered for every ancestor, that tarpan is
offered with sesame and kusha facing south in the aparahna hours, that pind, a crow's portion and a brahmana's meal
follow, and that in Bengal the same dawn is Mahalaya and the Devi is invoked. None of that is in knowledge/*.md
(vedic_reference.md L2782 says Amavasya-as-ancestral-rites is "widely held but not in these books"); data/ was absent,
so the astro-auditor ruled on knowledge/*.md alone. The row now says what Drik Panchang (New Delhi) prints and one
sentence about the tithi and the sunrise convention, and says outright that no observance source is cited.

The registry date (Drik's 2027-09-29) is unchanged: this site's own sunrise reckoning puts the Amavasya on 2027-09-30,
and which one the site follows is a product call, not made here (docs/decisions/2026-12-22-2087-...).

A phrase test: it catches only the wordings it names, not every possible rewording. The Hindi note is the auditor's
plain-language draft and is UNREVIEWED by a Hindi speaker; no gate checks Hindi grammar, so only its script, its
closing danda and the attribution words are asserted.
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

_SLUG = "mahalaya-amavasya"
_EXPECTED_JSON = Path(__file__).parent / "festival_dates_expected.json"
_TEMPLATE = Path(__file__).parent.parent / "src" / "astro_ai" / "templates" / "panchang.html"

# #2093: the note also says the listed day and the sunrise-tithi day can differ by one, because /panchang/<date> prints
# this note in the box beside the date and the registry date is Drik's (Wednesday), not the sunrise tithi's (Thursday).
_NOTE_EN = (
    "Listed by Drik Panchang (New Delhi): the Amavasya (New Moon) tithi of the Krishna paksha. A tithi can begin "
    "partway through one civil day and end partway through the next; the day Drik Panchang lists and the day the "
    "tithi is running at sunrise can differ by one day."
)
_NOTE_HI_GAP = "एक दिन का अन्तर हो सकता है"
_RULE = "Ashwina Krishna Amavasya (purnimanta), as listed by Drik Panchang (New Delhi)"
_WINDOW = "Amavasya tithi, as listed by Drik Panchang (New Delhi)"
_SIGNIFICANCE = (
    "Amavasya is the thirtieth and last tithi of the waning Krishna paksha, the New Moon. A tithi can begin partway "
    "through one civil day and end partway through the next, so the day listed here and the day the tithi is at "
    "sunrise can differ by one. Amavasya is widely kept as a day for ancestral rites; we cite no source that "
    "describes them, so this card gives none."
)
_OBSERVANCE = "We cite no source for how this day is observed, so this card does not say."
_DATES = {2026: "2026-10-10", 2027: "2027-09-29", 2028: "2028-09-18"}

# Lowercase. Scanned over every user-facing text field of the row.
_BANNED = (
    "last day of pitru paksha", "closing pitru paksha", "shraddha", "tarpan", "pind", "sesame", "kusha", "crow",
    "brahman", "facing south", "aparahna", "bengal", "durga", "obligation", "mourning", "drik uses", "drik follows",
)
_OLD_NOTE = "Last day of Pitru Paksha — shraddha for every ancestor, including those whose tithi is not known."
_OLD_NOTE_HI = "पितृ पक्ष का अन्तिम दिन — सभी पितरों का श्राद्ध, उनका भी जिनकी तिथि ज्ञात नहीं।"
_OLD_OBSERVANCE_HEAD = "By common practice, tarpan is offered with water, black sesame and kusha"
# The page must carry none of these for the three dates (a page about the day, not an unsourced claim about it).
_PAGE_BANNED = ("Last day of Pitru Paksha", "shraddha", "Pitru Paksha", "ancestor")


def _row():
    return next(f for f in FESTIVALS if f.slug == _SLUG)


def _text(f):
    return " ".join((f.note_en, f.note_hi, f.rule, f.observance_window, f.significance, f.observance))


def test_the_row_carries_the_exact_new_english_copy():
    f = _row()
    assert f.note_en == _NOTE_EN
    assert f.rule == _RULE
    assert f.observance_window == _WINDOW
    assert f.significance == _SIGNIFICANCE
    assert f.observance == _OBSERVANCE


def test_the_hindi_note_is_devanagari_attributed_and_ends_in_a_danda():
    hi = _row().note_hi
    assert re.search(r"[ऀ-ॿ]", hi), hi
    assert hi.endswith("।"), hi
    assert not re.search(r"[A-Za-z]", hi), hi
    assert "दृक पंचांग" in hi, hi
    assert _NOTE_HI_GAP in hi and hi.count("।") == 2, hi
    assert hi == hi.strip() and "  " not in hi


def test_no_banned_phrase_survives_in_any_text_field():
    low = _text(_row()).lower()
    for needle in _BANNED:
        assert needle not in low, needle
    # Control: the predicate fails on the old copy, so it is not vacuous.
    old = (_OLD_NOTE + " " + _OLD_OBSERVANCE_HEAD).lower()
    assert [n for n in _BANNED if n in old], "the banned list must catch the old text"


def test_the_name_dates_and_priority_are_unchanged():
    f = _row()
    assert f.name_en == "Mahalaya Amavasya (Sarva Pitru)"
    assert f.name_hi == "महालया अमावस्या (सर्वपितृ)"
    assert f.dates == _DATES
    assert f.priority == 100 and f.tier == "major"


def test_the_json_fixture_agrees_with_the_registry():
    row = json.loads(_EXPECTED_JSON.read_text(encoding="utf-8"))["festivals"][_SLUG]
    assert row["rule"] == _RULE == _row().rule
    assert row["observance_window"] == _WINDOW == _row().observance_window
    assert {int(y): d for y, d in row["dates"].items()} == _DATES


def test_the_window_is_not_a_date_selector_and_not_a_worship_time():
    """Gate B tightens any window starting 'sunrise' to offset 0; Amavasya at sunrise is Thursday in 2027, not Drik's day."""
    w = _row().observance_window.lower()
    assert not w.startswith("sunrise")
    for word in ("puja", "arghya", "snan", "abhyanga", "muhurat", "chandrodaya", "bhadra", "kutup"):
        assert word not in w, word


def test_the_prompt_and_email_table_carries_the_new_notes_on_all_three_dates():
    f = _row()
    seen = 0
    for year, iso in f.dates.items():
        entries = [e for e in festivals.FESTIVALS_BY_DATE[year][iso] if e["slug"] == _SLUG]
        assert len(entries) == 1, iso
        assert entries[0]["note_en"] == _NOTE_EN and entries[0]["note_hi"] == f.note_hi, iso
        seen += 1
    assert seen == 3


@pytest.mark.parametrize("iso", ["2027-09-29", "2026-10-10", "2028-09-18"])
def test_acceptance_the_panchang_date_page_shows_the_new_note_and_none_of_the_old(client, iso):
    r = client.get(f"/panchang/{iso}")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _NOTE_EN in page
    assert "Mahalaya Amavasya (Sarva Pitru)" in page
    for phrase in _PAGE_BANNED:
        assert phrase not in page, (iso, phrase)
    # Control: the predicate is not vacuous; the old note would have tripped it.
    assert [p for p in _PAGE_BANNED if p in _OLD_NOTE]


def test_acceptance_the_day_after_2027_still_shows_navratri_and_no_mahalaya_box(client):
    page = html.unescape(client.get("/panchang/2027-09-30").text)
    assert "Navratri (begins)" in page
    assert "Mahalaya Amavasya" not in page
    assert _NOTE_EN not in page


def test_the_panchang_template_still_prints_the_note():
    """The acceptance tests above read `{{ festival.note_en }}`; if the template stopped printing it they would go red
    for the wrong reason, so the dependency is pinned here."""
    assert "{{ festival.note_en }}" in _TEMPLATE.read_text(encoding="utf-8")


def test_the_festivals_card_renders_the_new_text_and_not_the_old(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2026, 10, 1))
    r = client.get("/festivals")
    assert r.status_code == 200
    page = html.unescape(r.text)
    f = _row()
    # reading_today is pinned to 2026-10-01 so the 2026-10-10 card is the upcoming one; the whole page is scanned because
    # the card's own name also appears in the timeline strip above it.
    assert f.significance in page
    assert f.observance in page
    assert f"almanac reckoning: {f.observance_window}" in page
    assert _OLD_OBSERVANCE_HEAD not in page
    assert _OLD_NOTE not in page
    assert "Last day of Pitru Paksha" not in page


def test_the_hindi_festivals_card_renders_the_new_note_and_not_the_old(client, monkeypatch):
    from astro_ai.routes import festivals as festivals_route

    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2026, 10, 1))
    r = client.get("/festivals?lang=hi")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert _row().note_hi in page
    assert _OLD_NOTE_HI not in page


@pytest.mark.parametrize("iso", ["2026-10-10", "2027-09-29", "2028-09-18"])
def test_2093_the_panchang_box_says_the_listed_day_and_the_sunrise_day_can_differ_by_one(client, iso):
    """#2093: the box must carry the convention sentence on every one of the row's dates, not only 2027."""
    r = client.get(f"/panchang/{iso}")
    assert r.status_code == 200
    page = html.unescape(r.text)
    assert "can differ by one day" in page, iso
    assert "the day Drik Panchang lists and the day the tithi is running at sunrise" in page, iso
    # Control: the old one-sentence note lacks the phrase, so the assertion is not vacuous.
    assert "can differ by one day" not in "Listed by Drik Panchang (New Delhi): the Amavasya (New Moon) tithi of the Krishna paksha."


def test_2093_the_hindi_note_carries_the_same_sentence():
    hi = _row().note_hi
    assert _NOTE_HI_GAP in hi
    assert "सूर्योदय" in hi and "दृक पंचांग जिस दिन को सूचीबद्ध करता है" in hi
    assert not re.search(r"[A-Za-z]", hi), hi
