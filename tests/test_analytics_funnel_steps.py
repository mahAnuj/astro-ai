"""The steps between arriving and finishing (owner, 2026-12-29: "we need to make sure we have proper events getting fired
from the code and corresponding variables created in analytics").

Before this, the email sign-up box sent an event only when someone signed up, a tool's form only when it was submitted,
and a refused kundli nothing at all: a reader who saw the box and closed it looked the same as one who never saw it.

Three layers. The real analytics.js under Node (params are rebuilt from fixed lists, an id or a query never leaves); the
sign-up box's real script under Node, with a stubbed page and the Analytics calls recorded; and the rendered pages for
the two events a template declares. Rows: scripts/mutations/2026_12_29_analytics_funnel_steps.py.

Not seen here: that GA4 receives them. That was checked on the live site after the deploy.
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

import pytest

from test_analytics_share_login_lang import ANALYTICS_JS, NODE, TEMPLATES, _events, _node_present, _run  # noqa: F401

BOX = (TEMPLATES / "_subscribe_modal.html").read_text(encoding="utf-8")
BASE = (TEMPLATES / "base.html").read_text(encoding="utf-8")


def _input(tool, *, form=True, trusted=None):
    chain = [{"tag": "body"}]
    if form:
        chain.append({"tag": "form", "attrs": {} if tool is None else {"data-tool": tool}})
    chain.append({"tag": "input", "attrs": {"name": "birth_place"}, "value": "Varanasi"})
    return {"type": "input", "chain": chain}


# ── analytics.js ────────────────────────────────────────────────────────────
@pytest.mark.parametrize("method,name", [("subscribeShown", "subscribe_shown"),
                                         ("subscribeDismissed", "subscribe_dismissed"),
                                         ("subscribeCompleted", "subscribe_completed")])
@pytest.mark.parametrize("trigger", ["auto", "story", "button"])
def test_each_step_of_the_sign_up_box_names_what_opened_it(tmp_path, _node_present, method, name, trigger):
    out = _run(tmp_path, direct=[[method, {"trigger": trigger, "from_path": "/hi/rashifal?x=1#leo", "email": "a@b.co",
                                           "error": "a@b.co is not valid"}]])
    assert out["thrown"] == []
    assert [e[2:] for e in _events(out)] == [[name, {"trigger": trigger, "from_path": "/hi/rashifal"}]]


def test_a_failure_needs_a_known_kind_and_carries_no_message(tmp_path, _node_present):
    out = _run(tmp_path, direct=[
        ["subscribeFailed", {"trigger": "auto", "from_path": "/", "kind": "refused", "email": "a@b.co"}],
        ["subscribeFailed", {"trigger": "auto", "from_path": "/", "kind": "a@b.co is not valid"}],
        ["subscribeFailed"],
        ["signinFailed", {"kind": "network", "email": "a@b.co"}],
        ["signinFailed", {"kind": "Token used too late"}],
        ["signinFailed"],
    ])
    assert out["thrown"] == []
    assert [e[2:] for e in _events(out)] == [
        ["subscribe_failed", {"trigger": "auto", "from_path": "/", "kind": "refused"}],
        ["signin_failed", {"kind": "network"}]]


def test_an_unlisted_trigger_is_left_out_and_the_event_still_counts(tmp_path, _node_present):
    out = _run(tmp_path, direct=[["subscribeShown", {"trigger": "Priya", "from_path": 7}], ["subscribeShown"],
                                 ["signinShown", {"from_path": "/kundli?name=Priya", "email": "a@b.co"}], ["signinShown"]])
    assert out["thrown"] == []
    assert [e[2:] for e in _events(out)] == [["subscribe_shown", {}], ["subscribe_shown", {}],
                                             ["signin_shown", {"from_path": "/kundli"}], ["signin_shown", {}]]


def test_a_shared_charts_id_is_in_no_path_we_send(tmp_path, _node_present):
    out = _run(tmp_path, pathname="/r/Ab12Cd", direct=[
        ["subscribeShown", {"trigger": "button", "from_path": "/r/Ab12Cd"}],
        ["signinShown", {"from_path": "/r/Ab12Cd"}],
        ["ctaClick", {"from_path": "/r/Ab12Cd", "to_path": "/r/Zz99Yy"}],
        ["pageView", "/r/Ab12Cd"], ["pageView"],
    ])
    assert out["thrown"] == [] and len(_events(out)) == 5
    sent = json.dumps(out["calls"])
    assert "Ab12Cd" not in sent and "Zz99Yy" not in sent, sent
    assert [e[3].get("page_location") for e in _events(out)][-1] == "https://shubhagya.com/r/"


_STEPS = r"""
const fs = require('fs'), vm = require('vm');
const sent = [], on = {};
const ctx = { URL, console, location: { origin: 'https://x.com', pathname: '/', href: 'https://x.com/' } };
ctx.window = ctx;
ctx.document = { addEventListener: (t, f) => { (on[t] = on[t] || []).push(f); }, querySelectorAll: () => [], readyState: 'complete' };
ctx.gtag = (...a) => { if (a[0] === 'event') sent.push([a[1], a[2]]); };
vm.createContext(ctx); vm.runInContext(fs.readFileSync(process.argv[2], 'utf8'), ctx);
for (const [t, detail] of JSON.parse(process.argv[3])) (on[t] || []).forEach(f => f({ type: t, detail }));
console.log(JSON.stringify(sent));
"""


def test_a_step_a_box_announces_becomes_its_event_and_anything_else_is_dropped(tmp_path, _node_present):
    at = {"trigger": "auto", "from_path": "/rashifal"}
    steps = [["bhagya:subscribe", {"step": "shown", **at}], ["bhagya:subscribe", {"step": "dismissed", **at}],
             ["bhagya:subscribe", {"step": "failed", "kind": "network", **at}],
             ["bhagya:signin", {"step": "shown", "from_path": "/account"}], ["bhagya:signin", {"step": "failed", "kind": "refused"}],
             ["bhagya:subscribe", {"step": "constructor", **at}], ["bhagya:signin", {"step": "dismissed"}],
             ["bhagya:subscribe", None]]
    (tmp_path / "s.js").write_text(_STEPS)
    r = subprocess.run([NODE, str(tmp_path / "s.js"), str(ANALYTICS_JS), json.dumps(steps)], capture_output=True, text=True, timeout=30)
    assert r.returncode == 0, r.stderr
    assert json.loads(r.stdout) == [
        ["subscribe_shown", at], ["subscribe_dismissed", at], ["subscribe_failed", {**at, "kind": "network"}],
        ["signin_shown", {"from_path": "/account"}], ["signin_failed", {"kind": "refused"}]]


def test_other_paths_are_not_masked(tmp_path, _node_present):
    paths = ["/rashifal/aries", "/r", "/r/", "/reading/x", "/learn/r/x"]
    out = _run(tmp_path, direct=[["signinShown", {"from_path": p}] for p in paths])
    assert [e[3]["from_path"] for e in _events(out)] == paths


def test_the_first_edit_of_a_tool_form_sends_one_start_with_the_tool_only(tmp_path, _node_present):
    out = _run(tmp_path, [_input("kundli")])
    assert out["thrown"] == [] and out["prevented"] == 0 and out["stopped"] == 0
    assert [e[2:] for e in _events(out)] == [["tool_started", {"tool": "kundli"}]]
    assert "Varanasi" not in json.dumps(out["calls"])


@pytest.mark.parametrize("step", [_input("lottery"), _input(""), _input(None), _input("kundli", form=False)])
def test_typing_anywhere_else_sends_nothing(tmp_path, _node_present, step):
    out = _run(tmp_path, [step])
    assert out["thrown"] == [] and _events(out) == []


_REPEAT = r"""
const fs = require('fs'), vm = require('vm');
const sent = [], on = {};
const ctx = { URL, console, location: { origin: 'https://x.com', pathname: '/', href: 'https://x.com/' } };
ctx.window = ctx;
ctx.document = { addEventListener: (t, f) => { (on[t] = on[t] || []).push(f); }, querySelectorAll: () => [], readyState: 'complete' };
ctx.gtag = (...a) => { if (a[0] === 'event') sent.push([a[1], a[2]]); };
vm.createContext(ctx); vm.runInContext(fs.readFileSync(process.argv[2], 'utf8'), ctx);
const form = () => ({ getAttribute: () => 'matching' });
const edit = (f, more) => on.input.forEach(h => h(Object.assign({ target: { closest: () => f } }, more)));
const a = form(), b = form();
edit(a, { isTrusted: false }); const script = sent.length;
edit(a, { isTrusted: true }); edit(a, { isTrusted: true }); const one = sent.length;
edit(b, { isTrusted: true });
console.log(JSON.stringify({ script, one, all: sent.length, listeners: on.input.length }));
"""


def test_a_form_starts_once_a_fresh_one_starts_again_and_a_script_never_does(tmp_path, _node_present):
    (tmp_path / "r.js").write_text(_REPEAT)
    r = subprocess.run([NODE, str(tmp_path / "r.js"), str(ANALYTICS_JS)], capture_output=True, text=True, timeout=30)
    assert r.returncode == 0, r.stderr
    assert json.loads(r.stdout) == {"script": 0, "one": 1, "all": 2, "listeners": 1}


# ── the sign-up box ─────────────────────────────────────────────────────────
_BOX_DRIVER = r"""
const { src, storage, steps, reply } = JSON.parse(require('fs').readFileSync(0, 'utf8'));
const sent = [], ticks = [], store = Object.assign({}, storage);
let attached = true;
function el(id) {
  const c = new Set(), on = {};
  return { id, on, value: '', disabled: false, addEventListener: (t, f) => { on[t] = f; },
    querySelector: s => (s.includes(':checked') ? { value: 'hi' } : el()), querySelectorAll: () => [],
    classList: { add: x => c.add(x), remove: x => c.delete(x), contains: x => c.has(x) } };
}
const els = {};
const byId = id => els[id] || (els[id] = el(id));
byId('subscribe-modal-backdrop').classList.add('hidden');
byId('subscribe-modal-success').classList.add('hidden');
const Analytics = { subscribeCompleted: p => sent.push(['completed', p]) };
const listening = steps[0] !== 'no-analytics';
const window = { location: { pathname: '/about', hash: '' }, innerHeight: 700 };
const env = { window, Analytics: listening ? Analytics : undefined, location: window.location, FormData: function () {},
  document: { getElementById: byId, querySelector: () => null, querySelectorAll: () => [], contains: () => attached,
              dispatchEvent: e => { if (!listening) throw new Error('nobody listens');
                                    const { step, ...rest } = JSON.parse(JSON.stringify(e.detail)); sent.push([e.type, step, rest]); },
              addEventListener() {}, removeEventListener() {} },
  localStorage: { getItem: k => (k in store ? store[k] : null), setItem: (k, v) => { store[k] = String(v); } },
  setTimeout: f => { ticks.push(f); }, clearTimeout() {}, setInterval() {}, clearInterval() {},
  fetch: () => (reply === 'down' ? Promise.reject(new Error('x')) : Promise.resolve({ json: () => reply })) };
(async () => {
  new Function(...Object.keys(env), src)(...Object.values(env));
  for (const s of steps) {
    if (s === 'button') window.bhagyaShowSubscribeModal();
    if (s === 'timer') ticks.splice(0).forEach(f => f());
    if (s === 'left') attached = false;
    if (s === 'close') byId('subscribe-modal-close').on.click();
    if (s === 'send') { byId('subscribe-modal-form').on.submit({ preventDefault() {} }); for (let i = 0; i < 9; i++) await null; }
  }
  console.log(JSON.stringify({ sent, open: !byId('subscribe-modal-backdrop').classList.contains('hidden') }));
})();
"""
SECOND_VISIT = {"bhagya_visit_count": "1", "bhagya_rashifal_intent": "1"}


def _box(tmp_path, steps, *, storage=None, reply=None):
    script = re.search(r"<script>(\s*// Subscribe modal: visit-counter.*?)</script>", BOX, re.S).group(1)
    script = re.sub(r"\{\{.*?tojson\s*\}\}", '""', script)
    script = re.sub(r"\{\{ 'true' if .*?\}\}", "false", script)
    assert "{{" not in script and "{%" not in script, "a new template expression in the script: teach this test about it"
    (tmp_path / "box.js").write_text(_BOX_DRIVER)
    r = subprocess.run([NODE, str(tmp_path / "box.js")], capture_output=True, text=True, timeout=30, input=json.dumps(
        {"src": script, "storage": storage or {}, "steps": steps, "reply": reply or {"ok": True}}))
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


def _step(step, trigger, **more):
    return ["bhagya:subscribe", step, {"trigger": trigger, "from_path": "/about", **more}]


def test_opened_by_a_button_then_closed(tmp_path, _node_present):
    out = _box(tmp_path, ["button", "button", "close"])
    assert out["sent"] == [_step("shown", "button"), _step("dismissed", "button")], "an open box is not shown twice"


def test_opened_by_the_visit_counter(tmp_path, _node_present):
    assert _box(tmp_path, ["timer"], storage=SECOND_VISIT)["sent"] == [_step("shown", "auto")]


def test_a_box_whose_page_was_left_before_the_timer_was_not_seen(tmp_path, _node_present):
    assert _box(tmp_path, ["left", "timer"], storage=SECOND_VISIT)["sent"] == []


def test_signing_up_then_closing_the_thank_you_is_not_a_dismissal(tmp_path, _node_present):
    out = _box(tmp_path, ["button", "send", "close"])
    assert out["sent"] == [_step("shown", "button"), ["completed", {"trigger": "button", "from_path": "/about", "lang": "hi"}]]


@pytest.mark.parametrize("reply,kind", [({"ok": False, "error": "a@b is not valid"}, "refused"), ("down", "network")])
def test_a_failed_sign_up_says_which_way_it_failed(tmp_path, _node_present, reply, kind):
    out = _box(tmp_path, ["button", "send"], reply=reply)
    assert out["sent"] == [_step("shown", "button"), _step("failed", "button", kind=kind)]


def test_the_box_works_when_analytics_is_missing(tmp_path, _node_present):
    assert _box(tmp_path, ["no-analytics", "button"])["open"] is True
    assert _box(tmp_path, ["no-analytics", "button", "close"])["open"] is False


def test_the_end_of_a_story_says_story():
    assert BOX.count("show('story');") == 1 and BOX.count("show('auto');") == 1 and BOX.count("show('button');") == 1
    assert not re.search(r"\bshow\(\)", BOX.split("<script>", 1)[1].split("</script>")[0].replace("Expose show()", "")), \
        "every opening names what opened it"


# ── the sign-in box ─────────────────────────────────────────────────────────
def test_the_sign_in_box_reports_opening_and_both_failures_and_never_blocks():
    opened = BASE.split("function showModal() {", 1)[1].split("function hideModal", 1)[0]
    assert "announce('shown');" in opened
    handler = BASE.split("window.handleGoogleSignIn = ", 1)[1].split("</script>", 1)[0]
    refused, network = handler.split(".catch(function () {", 1)
    assert "announce('failed', 'refused');" in refused.split("} else {", 1)[1]
    assert "announce('failed', 'network');" in network
    said = BASE.split("function announce(step, kind) {", 1)[1].split("function showModal", 1)[0]
    assert "'bhagya:signin'" in said and "from_path: location.pathname" in said and "try {" in said


# ── what the pages declare ──────────────────────────────────────────────────
def _markers(r, name="tool_error"):
    from test_analytics_tool_completion_events import markers

    return [p for _n, p in markers(r, name)]


BIRTH = {"name": "Zorvathi", "birth_date": "1990-08-15", "birth_time": "23:55", "birth_place": "Varanasi, India"}


def test_a_refused_kundli_form_counts_as_a_kundli_error(client):
    r = client.post("/reading", data={**BIRTH, "birth_date": "not-a-date"}, follow_redirects=False)
    assert r.status_code == 400
    assert _markers(r) == [{"tool": "kundli", "kind": "validation"}]


def test_a_full_chart_list_counts_as_its_own_kind(client, monkeypatch):
    from astro_ai import session

    monkeypatch.setattr(session, "MAX_CHARTS", 0)
    r = client.post("/reading", data=BIRTH, follow_redirects=False)
    assert r.status_code == 400
    assert _markers(r) == [{"tool": "kundli", "kind": "limit"}]


def test_a_kundli_whose_reading_failed_counts_once_as_both(client, saved_chart, monkeypatch):
    from astro_ai import providers
    from astro_ai.routes import kundli as K

    def down(*a, **k):
        raise providers.AllProvidersExhausted("x")

    monkeypatch.setattr(K, "generate_reading", down)
    saved_chart(**BIRTH)
    first = client.get("/kundli")
    assert "data-reading-unavailable" in first.text
    assert _markers(first, "kundli_generated") == [{"lang": "en"}]
    assert _markers(first) == [{"tool": "kundli", "kind": "reading"}]
    again = client.get("/kundli")
    assert _markers(again) == [], "a reload is not a second failure"


def test_coming_back_with_no_free_question_left_counts_and_a_normal_visit_does_not(client, saved_chart, monkeypatch):
    from astro_ai.routes import ask as ask_route

    saved_chart()
    assert _markers(client.get("/ask")) == []
    monkeypatch.setattr(ask_route, "_ask_quota_remaining", lambda request: 0)
    assert _markers(client.get("/ask")) == [{"tool": "ask", "kind": "quota"}]
    monkeypatch.setattr(ask_route, "_ask_lookup", lambda *a, **k: "The answer body. " * 20)
    r = client.get("/ask", params={"q": "When will I find work?", "c": "career"})
    assert "The answer body." in r.text and _markers(r) == [], "the third answer itself is not a refusal"
