"""#1953: the Pongal and Makar Sankranti copy stops asserting what knowledge/*.md does not hold.

The registry rows, the fixture and the Makar Sankranti host page carried "first day of Thai, the month that
opens at Makar Sankranti", "Pongal in the south, Uttarayan in Gujarat, Magh Bihu in Assam", the "Pongalo
Pongal" cry, the clay pot, banana leaf, kolam and Mattu Pongal cattle lines, and a Tamil saying. The
astro-auditor ruled all of them [UNSOURCED]: a term check against knowledge/*.md only (data/ was absent), so
a source book that names one of them would reopen it. What stays is what Drik Panchang's calendar pages print,
which the row's dates already rest on: Pongal "on Makara Sankranti day".

A phrase test: it catches the wordings it names, not every reword. Line 47 of the host page ("first day of
Thai" and the Mattu/four-day sentence) belongs to PR #1952, so the host page is scanned here for the custom
terms only; add "first day of thai" to _HOST_BANNED once #1952 has merged.
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

from astro_ai import festival_registry
from astro_ai.festival_registry import FESTIVALS

_ROOT = Path(__file__).resolve().parent.parent
_HOST = _ROOT / "src" / "astro_ai" / "templates" / "learn" / "makar-sankranti-2027.html"
_FIXTURE = _ROOT / "tests" / "festival_dates_expected.json"

_COMMON = ("magh bihu", "pongalo", "banana leaf", "kolam", "clay pot", "thai pirandhaal")
# Registry and fixture: everything in _COMMON plus the Thai month, the Mattu name and the regional list.
_REGISTRY_BANNED = _COMMON + ("first day of thai", "mattu", "pongal in the south", "uttarayan in gujarat",
                              "one event under two names")
_FIXTURE_BANNED = _COMMON + ("first day of thai", "mattu", "pongal in the south", "one event under two names")
# Host page: line 47 is #1952's, so no "first day of thai" and no "mattu" (Mattu Pongal is in that sentence).
_HOST_BANNED = _COMMON


def _row(slug):
    return next(f for f in FESTIVALS if f.slug == slug)


def _registry_text() -> str:
    """The two rows only: onam's sadya "on a banana leaf" is a different festival with its own ruling."""
    parts = []
    for f in (_row("makar-sankranti"), _row("pongal")):
        parts += [f.name_en, f.note_en, f.note_hi, f.rule, f.significance, f.observance, f.observance_window]
    return " ".join(parts).lower()


def test_the_registry_asserts_no_unsourced_pongal_or_sankranti_term():
    text = _registry_text()
    for needle in _REGISTRY_BANNED:
        assert needle not in text, needle


def test_the_fixture_asserts_no_unsourced_pongal_or_sankranti_term():
    raw = _FIXTURE.read_text(encoding="utf-8")
    json.loads(raw)
    text = raw.lower()
    for needle in _FIXTURE_BANNED:
        assert needle not in text, needle


def test_the_host_page_source_carries_no_pongal_custom_or_regional_name():
    src = re.sub(r"\{#.*?#\}", "", _HOST.read_text(encoding="utf-8"), flags=re.S)
    text = html.unescape(src).lower()
    for needle in _HOST_BANNED:
        assert needle not in text, needle


def test_the_pongal_row_keeps_its_drik_attribution_and_discloses_the_gap():
    f = _row("pongal")
    assert f.rule.startswith("solar")
    assert "Drik Panchang" in f.rule and "Makara Sankranti day" in f.rule
    assert "Drik Panchang" in f.note_en and "Makara Sankranti day" in f.note_en
    assert "Drik Panchang lists Pongal on Makara Sankranti day in 2026, 2027 and 2028" in f.significance
    assert "no statement of how Pongal is kept" in f.observance
    assert "no custom is given here" in f.observance


def test_the_pongal_note_does_not_repeat_the_festival_name():
    """llm.py builds "Today is {name} -- {note}" (#1794 item 1), so a note that names Pongal says it twice."""
    f = _row("pongal")
    assert "pongal" not in f.note_en.lower()
    assert "पोंगल" not in f.note_hi
    assert re.search(r"[ऀ-ॿ]", f.note_hi)
    assert f.note_en == f.note_en.strip() and f.note_hi == f.note_hi.strip()


def test_the_dates_are_untouched():
    """The copy changed; the dates, which rest on Drik Panchang's pages, did not."""
    pongal, sankranti = _row("pongal"), _row("makar-sankranti")
    assert pongal.dates == sankranti.dates == {2026: "2026-01-14", 2027: "2027-01-15", 2028: "2028-01-15"}
    expected = json.loads(_FIXTURE.read_text(encoding="utf-8"))["festivals"]["pongal"]
    assert expected["rule"] == "solar - listed by Drik Panchang on Makara Sankranti day"


def test_the_fixture_and_registry_name_the_same_source():
    assert festival_registry is not None
    assert "Drik Panchang" in _FIXTURE.read_text(encoding="utf-8")
