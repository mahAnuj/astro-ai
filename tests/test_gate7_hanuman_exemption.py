"""#1825: Gate 7 family C's one exemption (Hanuman beside Saturn) is a SHAPE, not two keywords.

The old exemption passed any source line that held "popular|folk" and "Mars" anywhere, so a
sentence that contradicted the gate's own rule (remedies.md 7.1: Saturn -> Vishnu/Brahma,
Hanuman only under Mars) went green by carrying the two words. It now takes a label sentence
(popular/folk label AND a denial of classical status), a later sentence naming the Mars ROUTE,
and only covers the sentences from one before the label to one after the route.

One test per claim, so each row in scripts/mutations/2026_12_12_1825_gate7_hanuman_exemption.py
names the one test that must go red when its fragment is reverted. Known limit, stated in
docs/decisions/2026-12-12-1825-gate7-hanuman-exemption.md: a wrong sentence INSIDE the
labelled span is still laundered by the span's own disclaimer.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "verify_natal_prompt_1825", ROOT / "scripts" / "verify_natal_prompt.py")
gate = importlib.util.module_from_spec(_spec)
sys.modules["verify_natal_prompt_1825"] = gate
_spec.loader.exec_module(gate)

_FIELDS = [("numerology.py:1", "Rahu", "x"), ("numerology.py:2", "Saturn", "x")]

# The live paragraph, as written in templates/learn/saturn-remedies.html.
HON = ("Many people recite the Hanuman Chalisa on Saturdays through a hard Saturn period. "
       "That is a popular devotional tradition, built on the story of Hanuman rescuing Saturn "
       "— it is not a classical assignment of Hanuman to Saturn. Saturn's classical deities "
       "are Vishnu and Brahma (section 4). The classical road to Hanuman runs through Mars: "
       "where Mars carries Saturnine influence in a chart, a traditional astrologer may point "
       "to Hanuman, because Saturn brings a Vaishnava, servant-like humility to Mars. If "
       "Hanuman is already your devotion, keep it; just do not mistake it for the Saturn remedy.")
WRONG = "The classical Saturn remedy is Hanuman worship."


def _run(text: str):
    units = [(f"{s}:1", "") for s in gate._REQUIRED_SURFACES]
    units = [(w, text if w.startswith("templates/learn/") else t) for w, t in units]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ok = gate.gate_7_no_retired_claims_on_reader_surfaces(units=units, remedy_fields=_FIELDS)
    return ok, buf.getvalue()


def _red(text: str) -> bool:
    ok, out = _run(text)
    return (not ok) and "C: " in out


def _green(text: str) -> bool:
    return _run(text)[0]


def test_the_honest_paragraph_is_green_and_matches_the_live_page():
    assert _green(HON)
    page = (ROOT / "src/astro_ai/templates/learn/saturn-remedies.html").read_text(encoding="utf-8")
    line = next(l for l in page.splitlines() if "Hanuman Chalisa on Saturdays" in l)
    # The test text may not drift from the page: strip the tag, the page's own wording stays.
    live = re.sub(r"</?p>", "", line).strip()
    assert _green(live)


def test_both_keywords_in_a_contradicting_sentence_are_red():
    # M1, M2, M4, M5: each carries "popular|folk" and "Mars" and contradicts remedies.md 7.1.
    for text in (
        "The classical remedy for Saturn is Hanuman worship, a popular practice that Mars-led astrologers also like.",
        "Hanuman worship is the classical Saturn remedy, not folk at all. Mars has nothing to do with it.",
        "Hanuman puja on Saturday is the scriptural cure for Shani; the folk tradition about Mars is separate.",
        "Popular belief aside, BPHS says Saturn -> Hanuman, and Mars agrees.",
    ):
        assert _red(text), text


def test_a_wrong_sentence_appended_to_the_honest_paragraph_stays_red():
    assert _red(HON + " " + WRONG)


def test_a_wrong_sentence_prepended_to_the_honest_paragraph_stays_red():
    assert _red(WRONG + " " + HON)


def test_keywords_stuffed_into_clauses_are_red():
    assert _red("Hanuman worship is the classical Saturn remedy; a popular tradition, as in Mars lore.")


def test_label_and_route_without_a_denial_of_classical_status_are_red():
    assert _red("Hanuman is the classical Saturn remedy, a popular tradition. It runs through Mars.")
    # a well-formed label with no denial: only the missing denial can bring it down
    assert _red("Hanuman worship is the classical Saturn remedy; it is a popular tradition. "
                "It runs through Mars.")


def test_a_denial_and_a_route_without_a_label_are_red():
    assert _red("Hanuman worship for Saturn is not scripture. It runs through Mars.")
    # the word "popular" is not the label: the label must AFFIRM a popular/folk tradition
    assert _red("Hanuman worship for Saturn is not scripture, whatever popular opinion says. "
                "It runs through Mars.")


def test_a_label_and_denial_without_a_later_route_sentence_are_red():
    assert _red("Hanuman for Saturn is a popular tradition, not a classical one. Mars is a planet.")
    # the route sentence must come AFTER the label, not before it
    assert _red("The road to Hanuman runs through Mars. Hanuman for Saturn is a popular "
                "tradition, not a classical assignment.")


def test_the_span_is_bounded_so_a_distant_line_sentence_is_red():
    # Two sentences past the route sentence is outside [L-1 .. M+1].
    text = ("Hanuman for Saturn is a popular tradition, not a classical assignment. "
            "The road to Hanuman runs through Mars. Keep it simple. " + WRONG)
    assert _red(text)
