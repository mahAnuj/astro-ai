"""A button on the rashifal pages opens the daily-email box, with the reader's sign chosen (#2429).

Sign-ups were 1 in 28 days while the rashifal pages, the one place a daily-reading offer is on topic, offered the
email only through the automatic box on a later visit. The button is the reader's own ask (`trigger=button`).

Page half: one button per page, in both languages, outside the text Google reads aloud, hidden from print, and
naming the sign only on a sign's own page. Script half: the real modal script under Node, as in
test_subscribe_box_kundli_makers.py, checks what the click does to the sign selector.
`exhausted`, `gcs`, `seed` are reused from test_rashifal_grid_readings.py (tests/ is not a package, so imported).
"""
from __future__ import annotations

import json
import os
import re
import subprocess

import pytest

from test_rashifal_grid_readings import HINDI, _HI_FILLER, _combined, exhausted, gcs, seed  # noqa: F401  (fixtures)
from test_subscribe_modal_defers_on_result import _MODAL, _NODE

EN = "Get this in your inbox every morning"
HI = "यह राशिफल हर सुबह अपने इनबॉक्स में पाएँ"
PAGES = [("/rashifal/aries", EN, "aries"), ("/hi/rashifal/aries", HI, "aries"),
         ("/rashifal", EN, None), ("/hi/rashifal", HI, None)]


@pytest.mark.parametrize("path,text,slug", PAGES)
def test_one_button_in_the_right_language(client, exhausted, seed, path, text, slug):  # noqa: F811
    if path.startswith("/hi"):  # a reading stored under hi must be Hindi, or the page refuses it (#2440)
        seed(_combined(headings=HINDI, filler=_HI_FILLER), "hi")
    else:
        seed(_combined(), "en")
    html = client.get(path).text
    assert html.count(f">{text}</button>") == 1
    button = re.search(r"<p class=\"([^\"]*)\"><button[^>]*data-subscribe-trigger[^>]*>" + re.escape(text), html)
    assert button, "the button is not in its own paragraph"
    assert "no-print" in button.group(1)
    if slug:
        assert f'data-subscribe-rashi="{slug}"' in button.group(0)
    else:
        assert 'data-subscribe-rashi="' not in html


def test_the_button_sits_after_the_spoken_reading(client, exhausted, seed):  # noqa: F811
    seed(_combined())
    html = client.get("/rashifal/aries").text
    spoken = html.index('<div class="speakable-body')
    assert html.index(f">{EN}</button>") > html.index("</div>", spoken)


_HARNESS = r"""
const html = require('fs').readFileSync(0, 'utf8');
const c = JSON.parse(process.argv[1]);
const m = html.match(/<script>\s*\/\/ Subscribe modal: visit-counter[\s\S]*?<\/script>/);
const src = m[0].replace(/^<script>/, '').replace(/<\/script>$/, '');
function stub() {
  const f = function () { return stub(); };
  return new Proxy(f, {
    get: (t, p) => p === Symbol.toPrimitive ? () => '' : (p === 'length' ? 0 : stub()),
    set: () => true,
    apply: () => stub(),
  });
}
const select = {value: c.preset, options: ['all', 'aries', 'leo'].map(v => ({value: v}))};
let click = null;
const trigger = {
  getAttribute: n => (n === 'data-subscribe-rashi' && c.slug !== null ? c.slug : null),
  addEventListener: (ev, fn) => { if (ev === 'click') click = fn; },
};
const form = stub();
const formProxy = new Proxy(form, {get: (t, p) => p === 'querySelector'
  ? (sel => sel === 'select[name="rashi"]' ? select : stub()) : t[p]});
const ctx = {
  window: {location: {pathname: '/rashifal/leo'}},
  localStorage: {getItem: () => null, setItem: () => {}, removeItem: () => {}},
  document: {
    getElementById: id => (id === 'subscribe-modal-form' ? formProxy : stub()),
    querySelector: () => null,
    querySelectorAll: sel => (sel === '[data-subscribe-trigger]' ? [trigger] : []),
    addEventListener: () => {}, removeEventListener: () => {}, contains: () => true,
    body: stub(),
  },
  setTimeout: () => 0, clearTimeout: () => {}, setInterval: () => 0, clearInterval: () => {},
  fetch: () => Promise.resolve(), Analytics: stub(), FormData: function () {},
};
new Function(...Object.keys(ctx), src)(...Object.values(ctx));
click({preventDefault: () => {}});
console.log(JSON.stringify({value: select.value}));
"""


def _click(slug, preset="all"):
    if _NODE is None:
        if os.environ.get("CI"):
            pytest.fail("node is missing under CI, so the button's prefill is not checked at all")
        pytest.skip("no node on this box; CI installs it")
    page = re.sub(r"\{\{ 'true' if .*?\}\}", "false", re.sub(r"\{\{.*?tojson\s*\}\}", '""', _MODAL.read_text(encoding="utf-8")))
    r = subprocess.run([_NODE, "-e", _HARNESS, json.dumps({"slug": slug, "preset": preset})], input=page,
                       capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)["value"]


def test_the_click_chooses_the_sign_the_button_names():
    assert _click("leo") == "leo"


def test_an_unknown_sign_leaves_the_selector_on_all():
    assert _click("nonsense") == "all"


def test_a_button_without_a_sign_leaves_it_on_all():
    assert _click(None) == "all"


def test_a_sign_already_chosen_is_not_overwritten():
    assert _click("leo", preset="aries") == "aries"
