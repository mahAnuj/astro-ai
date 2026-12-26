"""The email sign-up box on the Rashifal year pages, and Escape on every page (owner, 2026-12-26: "Yes, make both").

On the 2027 pages the box opened over the sign picker on a visitor's third page. There it now waits until the reader has
reached the end of an open story. Everywhere else its timing is unchanged (test_subscribe_modal_defers_on_result.py), and
Escape closes it. The page's real script runs under Node with a stubbed page and a clock the test moves.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess

import pytest

_DRIVER = r"""
const {html, path, storage, steps} = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const src = html.match(/<script>(\s*\/\/ Subscribe modal: visit-counter[\s\S]*?)<\/script>/)[1];
const store = Object.assign({}, storage);
let now = 1e12, ticks = [], keys = [], endTop = 5000, attached = true;
const el = extra => Object.assign({
  _c: new Set(), addEventListener() {}, querySelector: () => el(), querySelectorAll: () => [], value: '',
  get classList() { const c = this._c; return {add: x => c.add(x), remove: x => c.delete(x), contains: x => c.has(x)}; },
}, extra);
let box = el(); box._c.add('hidden');
const story = id => { const s = {id, closest: () => s, querySelector: () => ({getBoundingClientRect: () => ({top: endTop})})}; return s; };
const signs = {leo: story('leo'), aries: story('aries')};
const stories = {contains: t => Object.values(signs).includes(t)};
const hasStories = html.includes('<div class="rashi-year" data-subscribe-after-story>');
const other = el();
const window = {location: {pathname: path, hash: ''}, innerHeight: 700};
const document = {
  getElementById: id => id === 'subscribe-modal-backdrop' ? box : signs[id] || (id.startsWith('subscribe') ? other : null),
  querySelector: sel => (sel === '[data-subscribe-after-story]' && hasStories ? stories : null),
  querySelectorAll: () => [], contains: () => attached,
  addEventListener: (k, f) => { if (k === 'keydown') keys.push(f); },
  removeEventListener: (k, f) => { keys = keys.filter(g => g !== f); },
};
let id = 0;
const env = {window, document, Analytics: {}, FormData: function () {}, fetch: () => Promise.resolve(),
  localStorage: {getItem: k => k in store ? store[k] : null, setItem: (k, v) => { store[k] = String(v); }},
  Date: {now: () => now}, clearTimeout() {},
  setTimeout: (f, ms) => { ticks.push({f, at: now + ms, id: ++id}); return id; },
  setInterval: (f, ms) => { ticks.push({f, at: now + ms, every: ms, id: ++id}); return id; },
  clearInterval: i => { ticks = ticks.filter(t => t.id !== i); }};
const run = () => new Function(...Object.keys(env), src)(...Object.values(env));
const wait = s => { for (let i = 0; i < s * 2; i++) { now += 500;
  for (const t of [...ticks]) if (ticks.includes(t) && t.at <= now) { if (t.every) t.at += t.every; else ticks = ticks.filter(u => u !== t); t.f(); } } };
run();
const seen = [];
for (const [what, v] of steps) {
  if (what === 'open') window.location.hash = '#' + v;
  if (what === 'end') endTop = v ? 600 : 5000;
  if (what === 'wait') wait(v);
  if (what === 'boost') { box = el(); box._c.add('hidden'); run(); }   // htmx put a new page in; the old box may have been open
  if (what === 'show') window.bhagyaShowSubscribeModal();
  if (what === 'key') [...keys].forEach(f => f({key: v}));
  seen.push(!box._c.has('hidden'));
}
console.log(JSON.stringify({seen, visits: store.bhagya_visit_count || null, dismissed: store.bhagya_subscribe_dismissed || null}));
"""
YEAR = ["/rashifal/2027", "/hi/rashifal/2027"]
THIRD_PAGE = {"bhagya_visit_count": "1", "bhagya_rashifal_intent": "1"}   # the state in which the next page showed the box


def _drive(client, tmp_path, path: str, steps: list, storage: dict | None = None) -> dict:
    node = shutil.which("node")
    if node is None:
        if os.environ.get("CI"):
            pytest.fail("node is missing under CI, so the sign-up box's behaviour is not checked at all")
        pytest.skip("no node on this box; CI installs it")
    r = client.get(path)
    assert r.status_code == 200
    (tmp_path / "modal.js").write_text(_DRIVER)
    done = subprocess.run([node, str(tmp_path / "modal.js")], text=True, capture_output=True, timeout=30,
                          input=json.dumps({"html": r.text, "path": path, "storage": storage or {}, "steps": steps}))
    assert done.returncode == 0, done.stderr[-2000:]
    return json.loads(done.stdout)


@pytest.mark.parametrize("path", YEAR)
def test_on_a_year_page_it_waits_for_the_end_of_an_open_story(client, tmp_path, path):
    out = _drive(client, tmp_path, path, [["wait", 60], ["open", "leo"], ["wait", 60], ["end", True], ["wait", 2]], THIRD_PAGE)
    assert out["seen"] == [False, False, False, False, True], "not over the picker, not mid story, only at its end"
    assert out["visits"] == "1", "the load is not counted, so the other pages keep their timing"


@pytest.mark.parametrize("path", YEAR)
def test_scrolling_past_a_story_is_not_reading_it(client, tmp_path, path):
    out = _drive(client, tmp_path, path, [["open", "leo"], ["end", True], ["wait", 15], ["open", "aries"], ["wait", 15], ["wait", 10]])
    assert out["seen"] == [False, False, False, False, False, True], "each story starts its own clock"


@pytest.mark.parametrize("storage", [{"bhagya_subscribe_dismissed": "1"}, {"bhagya_subscribe_done": "1"}])
def test_a_reader_who_closed_it_or_signed_up_is_not_asked_there(client, tmp_path, storage):
    out = _drive(client, tmp_path, YEAR[0], [["open", "leo"], ["end", True], ["wait", 90]], storage)
    assert out["seen"][-1] is False


def test_on_other_pages_it_still_opens_on_the_second_counted_visit(client, tmp_path):
    out = _drive(client, tmp_path, "/about", [["wait", 1], ["wait", 1]], THIRD_PAGE)
    assert out["seen"] == [False, True] and out["visits"] == "2"


def test_escape_closes_it_once_and_only_while_it_is_open(client, tmp_path):
    steps = [["key", "Escape"], ["show", 0], ["key", "a"], ["boost", 0], ["show", 0], ["key", "Escape"], ["key", "Escape"]]
    out = _drive(client, tmp_path, "/about", steps)
    assert out["seen"] == [False, True, True, False, True, False, False]
    assert out["dismissed"] == "1", "one close is one dismissal: the box of the page before does not count again"
