"""The daily rashifal email is offered to Hindi rashifal readers too (owner, 2026-12-29: "Fix it now").

The sign-up box opens by itself only for a visitor who has shown interest, and the list of pages that show it named
/rashifal but not /hi/rashifal. So someone who read only the Hindi pages, the second busiest landing on the site, was never
asked. The rule itself is unchanged: the box still waits for the second and fifth counted visit.

The page's real script runs under Node, as in test_subscribe_modal_defers_on_result.py, whose harness this uses.
"""
from __future__ import annotations

import json
import os
import re
import subprocess

import pytest

from test_subscribe_modal_defers_on_result import _HARNESS, _MODAL, _NODE

ONE_VISIT = {"bhagya_visit_count": "1"}      # been once, and never on a page that shows interest


def _gate(paths, storage=ONE_VISIT):
    if _NODE is None:
        if os.environ.get("CI"):
            pytest.fail("node is missing under CI, so the sign-up box's gate is not checked at all")
        pytest.skip("no node on this box; CI installs it")
    page = re.sub(r"\{\{ 'true' if .*?\}\}", "false", re.sub(r"\{\{.*?tojson\s*\}\}", '""', _MODAL.read_text(encoding="utf-8")))
    cases = [{"name": p, "path": p, "storage": storage} for p in paths]
    r = subprocess.run([_NODE, "-e", _HARNESS, json.dumps(cases)], input=page, capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    out = json.loads(r.stdout)
    assert "error" not in out, out
    return {p: out[p]["shown"] for p in paths}


def _published() -> list[str]:
    from astro_ai.hindi_pages import HINDI_PUBLISHED

    return sorted(HINDI_PUBLISHED)


@pytest.mark.parametrize("en,hi", [("/rashifal", "/hi/rashifal"), ("/rashifal/aries", "/hi/rashifal/aries"),
                                   ("/rashifal/2027", "/hi/rashifal/2027")])
def test_a_hindi_rashifal_page_shows_interest_as_its_english_twin_does(en, hi):
    assert _gate([en, hi]) == {en: True, hi: True}


def test_a_page_that_is_not_about_the_rashifal_still_shows_no_interest():
    paths = ["/", "/learn/sade-sati/", "/about", "/hi", "/hindi/rashifal", "/rashifalx", "/hi/rashifalx"]
    assert _gate(paths) == dict.fromkeys(paths, False)


def test_the_box_still_waits_for_the_second_visit():
    assert _gate(["/hi/rashifal"], storage={}) == {"/hi/rashifal": False}


def test_every_published_hindi_page_whose_english_twin_shows_interest_shows_it_too():
    """A page added under /hi later must join the list, or its readers are left out the same way."""
    pages = [p if p.startswith("/") else "/" + p for p in _published()]
    assert pages, "no Hindi page is published; the test proves nothing"
    english = _gate(pages)
    hindi = _gate(["/hi" + p for p in pages])
    assert any(english.values()), "no English twin shows interest; the test proves nothing"
    assert {p: hindi["/hi" + p] for p in pages} == english


@pytest.mark.parametrize("tool", ["/kundli", "/matching", "/panchang", "/ask", "/numerology", "/muhurat"])
def test_the_box_never_covers_a_tools_form_at_its_hindi_address(tool):
    """Interest is already shown and the second visit is due, so only the page itself keeps the box closed."""
    ready = {"bhagya_visit_count": "1", "bhagya_rashifal_intent": "1"}
    assert _gate([tool, "/hi" + tool, "/hi"], storage=ready) == {tool: False, "/hi" + tool: False, "/hi": True}
