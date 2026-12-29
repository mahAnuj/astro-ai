"""Someone who made a kundli is offered the daily rashifal email on a later page (owner, 2026-12-29: "yes").

The list of pages that show interest named /reading, which only redirects: the kundli opens at /kundli, the address of
the empty form too. So people who only made a kundli were never asked. The result now marks itself, and the empty form
does not. When the box opens is unchanged: never on /kundli, and on the second and fifth counted visit elsewhere.

The page's real script runs under Node, as in test_subscribe_modal_defers_on_result.py, whose harness this uses.
"""
from __future__ import annotations

import json
import os
import re
import subprocess

import pytest

from test_subscribe_modal_defers_on_result import _HARNESS, _MODAL, _NODE

MARK = "<span data-subscribe-interest hidden></span>"

_STUB = "(sel === '[data-subscribe-defer]' && c.marker ? stub() : null)"
_OUT = "visits: store['bhagya_visit_count'] || null}"


def _run(**case):
    """Run one page load: was the box scheduled, how many visits are counted, is interest on record?"""
    if _NODE is None:
        if os.environ.get("CI"):
            pytest.fail("node is missing under CI, so the sign-up box's gate is not checked at all")
        pytest.skip("no node on this box; CI installs it")
    assert _HARNESS.count(_STUB) == 1 and _HARNESS.count(_OUT) == 1, "the shared harness changed; fix the two lines above"
    harness = _HARNESS.replace(_STUB, "(sel === '[data-subscribe-interest]' && c.kundli ? stub() : null)").replace(
        _OUT, "visits: store['bhagya_visit_count'] || null, interest: store['bhagya_rashifal_intent'] || null}")
    page = re.sub(r"\{\{ 'true' if .*?\}\}", "false", re.sub(r"\{\{.*?tojson\s*\}\}", '""', _MODAL.read_text(encoding="utf-8")))
    r = subprocess.run([_NODE, "-e", harness, json.dumps([{"name": "x", "storage": {}, **case}])], input=page,
                       capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    out = json.loads(r.stdout)
    assert "error" not in out, out
    return out["x"]


def test_a_made_kundli_shows_interest_and_is_never_covered():
    seen = _run(path="/kundli", kundli=True, storage={"bhagya_visit_count": "1"})
    assert seen == {"shown": False, "visits": "1", "interest": "1"}


def test_the_empty_kundli_form_shows_no_interest():
    assert _run(path="/kundli", storage={"bhagya_visit_count": "1"}) == {"shown": False, "visits": "1", "interest": None}


def test_the_box_opens_on_the_second_page_after_the_kundli():
    store = {"bhagya_rashifal_intent": "1"}
    assert _run(path="/learn/sade-sati/", storage=store) == {"shown": False, "visits": "1", "interest": "1"}
    store["bhagya_visit_count"] = "1"
    assert _run(path="/learn/sade-sati/", storage=store) == {"shown": True, "visits": "2", "interest": "1"}


def test_the_kundli_page_marks_the_result_and_not_the_empty_form(client, saved_chart, monkeypatch):
    from astro_ai.routes import kundli as K

    monkeypatch.setattr(K, "generate_reading", lambda *a, **k: "## Personality\n" + "Body. " * 60)
    assert MARK not in client.get("/kundli").text
    saved_chart()
    assert MARK in client.get("/kundli").text


def test_a_shared_reading_is_not_the_readers_own_kundli():
    """/r/<id> renders the same template for whoever opens the link."""
    src = (_MODAL.parent / "result.html").read_text(encoding="utf-8")
    assert src.count(MARK) == 1
    assert "{% if not is_snapshot %}" + MARK + "{% endif %}" in src
