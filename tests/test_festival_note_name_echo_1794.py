"""#1794 (remainder): no festival note opens with its own festival's name.

llm.py builds the rashifal line "Today is {name} — {note}", and the emails and /festivals print the name as a
heading directly above the note. A note that begins with the name (or with its parenthetical / slash-separated
qualifier) says the same words twice: "Today is Gita Jayanti (Mokshada Ekadashi) — Gita Jayanti, listed on
Mokshada Ekadashi — ...". maha-shivratri, gita-jayanti, dattatreya-jayanti and narak-chaturdashi had it; the
qualifier now lives in name_en / name_hi only.

Scope: this catches an echo at the START of the note only, which is what the prompt line makes jarring. A repeat
mid-note is allowed on purpose (sharad-purnima names Kojagari inside the sentence, #1817). A segment must be a
whole word run at the start, so "Holika" is not an echo of "Holi" and "हनुमान जी का" is not an echo of "हनुमान जयन्ती".
The rule does not cover spelling variants (पञ्चमी vs पंचमी). There is deliberately no allow-list: a future note
that trips this is reworded, not excused. The Hindi notes are unreviewed drafts; only the echo is asserted here.
"""
from __future__ import annotations

import re

import pytest

from astro_ai.festival_registry import FESTIVALS

# A word character in either script: Latin/digits via \w, plus the Devanagari block (\w misses some combining marks).
_WORD = r"[\wऀ-ॿ]"


def _segments(name):
    """"A (B)" -> ["A", "B"]; "A / B" -> ["A", "B"]."""
    return [p.strip(" )").strip() for p in re.split(r"[(/]", name) if p.strip(" )").strip()]


def _echo(name, note):
    """The segments of `name` that `note` opens with, as whole words."""
    return [s for s in _segments(name) if re.match(re.escape(s) + r"(?!" + _WORD + ")", note, re.I)]


_CASES = [(f.slug, lang) for f in FESTIVALS for lang in ("en", "hi")]


@pytest.mark.parametrize("slug,lang", _CASES)
def test_no_festival_note_opens_with_its_own_name(slug, lang):
    f = next(x for x in FESTIVALS if x.slug == slug)
    name, note = getattr(f, f"name_{lang}"), getattr(f, f"note_{lang}")
    assert _echo(name, note) == [], (slug, lang, name, note)


def test_the_rule_still_has_teeth():
    """Negative controls, so the parametrised test cannot pass vacuously."""
    assert len(FESTIVALS) >= 40
    assert _echo("Holi", "Holi — x") == ["Holi"]
    assert _echo("Holi", "Holika Dahan the night before") == []
    assert _echo("Narak Chaturdashi (Choti Diwali)", "Choti Diwali — x") == ["Choti Diwali"]
    assert _echo("गीता जयन्ती / मोक्षदा एकादशी", "गीता जयन्ती, x") == ["गीता जयन्ती"]
    assert _echo("हनुमान जयन्ती", "हनुमान जी का x") == []
