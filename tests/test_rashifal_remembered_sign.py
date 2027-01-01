"""The rashifal hub offers the sign this browser last read (#2430).

Page half: the line is in the hub's HTML hidden, for every visitor, in both languages, and a sign's page stores its
slug. Script half: the hub's real script under Node with a fake DOM and storage.
"""
from __future__ import annotations

import json
import os
import re
import subprocess

import pytest

from test_rashifal_grid_readings import HINDI, _HI_FILLER, _combined, exhausted, gcs, seed  # noqa: F401  (fixtures)
from test_subscribe_modal_defers_on_result import _NODE


@pytest.mark.parametrize("path", ["/rashifal", "/hi/rashifal"])
def test_hub_line_is_hidden_and_tagged(client, exhausted, seed, path):  # noqa: F811
    if path.startswith("/hi"):  # a reading stored under hi must be Hindi, or the page refuses it (#2440)
        seed(_combined(headings=HINDI, filler=_HI_FILLER), "hi")
    else:
        seed(_combined(), "en")
    html = client.get(path).text
    m = re.search(r'<p id="rashifal-mine"[^>]*>', html)
    assert m and " hidden" in m.group(0) and "no-print" in m.group(0)
    assert 'data-cta="rashifal-mine"' in html and 'data-cta="rashifal-mine-change"' in html
    assert "bhagya_rashifal_sign" in html
    assert "speakable-body" not in html[m.start():m.start() + 1500]


@pytest.mark.parametrize("path", ["/rashifal/aries", "/hi/rashifal/aries"])
def test_sign_page_stores_its_slug_outside_the_spoken_reading(client, exhausted, seed, path):  # noqa: F811
    if path.startswith("/hi"):  # a reading stored under hi must be Hindi, or the page refuses it (#2440)
        seed(_combined(headings=HINDI, filler=_HI_FILLER), "hi")
    else:
        seed(_combined(), "en")
    html = client.get(path).text
    i = html.index("localStorage.setItem('bhagya_rashifal_sign', \"aries\")")
    spoken = html.index('<div class="speakable-body')
    assert i < spoken or i > html.index("</div>", spoken)


_HARNESS = r"""
const html = require('fs').readFileSync(0, 'utf8');
const c = JSON.parse(process.argv[1]);
const m = html.match(/<script>\s*\(function \(\) \{\s*var line = document\.getElementById\('rashifal-mine'\)[\s\S]*?<\/script>/);
const src = m[0].replace(/^<script>/, '').replace(/<\/script>$/, '');
const store = c.key === null ? {} : {bhagya_rashifal_sign: c.key};
const name = {textContent: ''}, link = {attrs: {}, setAttribute(k, v) { this.attrs[k] = v; }};
let click = null;
const line = {hidden: true, querySelector: s => s === '[data-mine-name]' ? name : s === '[data-mine-link]' ? link
  : {addEventListener: (e, f) => { click = f; }}};
const card = {querySelector: () => ({textContent: 'Leo'}), getAttribute: () => '/hi/rashifal/leo'};
const ctx = {
  document: {getElementById: () => line, querySelector: s => (s === '[data-rashi="leo"] a' ? card : null)},
  localStorage: c.throws ? {getItem() { throw new Error('denied'); }, removeItem() { throw new Error('denied'); }}
    : {getItem: k => (k in store ? store[k] : null), removeItem: k => { delete store[k]; }},
};
new Function(...Object.keys(ctx), src)(...Object.values(ctx));
const shown = !line.hidden;
if (click) click();
console.log(JSON.stringify({shown, href: link.attrs.href || null, name: name.textContent, hiddenAfter: line.hidden, left: store.bhagya_rashifal_sign || null}));
"""


def _run(key, throws=False):
    if _NODE is None:
        if os.environ.get("CI"):
            pytest.fail("node is missing under CI, so the remembered-sign script is not checked at all")
        pytest.skip("no node on this box; CI installs it")
    page = _HUB.read_text(encoding="utf-8")
    r = subprocess.run([_NODE, "-e", _HARNESS, json.dumps({"key": key, "throws": throws})], input=page,
                       capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


from pathlib import Path  # noqa: E402

_HUB = Path(__file__).resolve().parent.parent / "src/astro_ai/templates/rashifal_grid.html"


def test_a_known_sign_shows_the_line_with_the_cards_own_link():
    out = _run("leo")
    assert out["shown"] and out["href"] == "/hi/rashifal/leo" and out["name"] == "Leo"


def test_an_unknown_or_missing_sign_keeps_the_line_hidden():
    assert not _run("nonsense")["shown"]
    assert not _run(None)["shown"]
    assert not _run('leo"]a,[x')["shown"]


def test_change_clears_the_key_and_hides_the_line():
    out = _run("leo")
    assert out["hiddenAfter"] and out["left"] is None


def test_a_throwing_storage_does_not_break_the_page():
    assert not _run("leo", throws=True)["shown"]
