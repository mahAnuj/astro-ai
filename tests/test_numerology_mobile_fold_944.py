"""#944: /numerology's first input must clear the mobile tab bar at 375x667.

Measured 2026-11-13 (headless Chromium, b0e3cd8): the 7-line lede put `#name` at y 611-661,
entirely under the fixed tab bar (y 591-667). Below `sm` one short line stands under the button now; from `sm` up the full
list is unchanged. These pin the structure, not the pixels.
"""
from __future__ import annotations

import re
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "src/astro_ai/templates/numerology.html"
TEXT = TEMPLATE.read_text(encoding="utf-8")


def _ledes() -> list[str]:
    header = re.search(r"{% if not reading %}\s*<header>(.*?)</header>", TEXT, re.S)
    assert header, "the form-state <header> is gone"
    return re.findall(r'<p class="([^"]*)">', header.group(1))


def test_long_lede_is_hidden_below_sm():
    classes = _ledes()
    long_ones = [c for c in classes if "hidden" in c.split() and "sm:block" in c.split()]
    assert len(long_ones) == 1, classes


def test_a_short_lede_shows_only_below_sm(client):
    html = client.get("/numerology").text
    short = re.search(r'<p class="([^"]*)">Life Path, Soul Urge, Karmic Debt', html)
    assert short and "sm:hidden" in short.group(1).split() and "hidden" not in short.group(1).split()
    assert short.start() > html.index("Calculate my numbers"), "under the button, so it takes nothing from the first screen"


def test_the_tradition_note_stands_between_the_title_and_the_form(client):
    """Below sm the title and this note are all that stands above the form (owner, 2026-12-29: "Make sure form remains above
    the fold"). scripts/verify_form_fold.py measures the button in a browser."""
    html = client.get("/numerology").text
    title, note, form = (html.index(x) for x in ("<h1", "<strong>Note:</strong> Numerology is", 'data-tool="numerology"'))
    assert title < note < form
    assert html.count("<strong>Note:</strong>") == 1


def test_full_lede_text_survives_for_sm_and_up():
    assert "Chaldean and Lo Shu grid calculators" in TEXT
    assert "per-number remedies (gemstone, colour, deity, mantra)" in TEXT


def test_tradition_note_is_untouched_and_stays_visible():
    # The issue's one hard constraint: the grounding line is not trimmed or hidden.
    m = re.search(r"<details class=\"([^\"]*)\">.*?<strong>Note:</strong> (.*?) <span", TEXT, re.S)
    assert m
    assert "hidden" not in m.group(1).split()
    assert m.group(2) == "Numerology is a modern Western tradition, not classical Vedic Jyotish."
