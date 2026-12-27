"""#528 -- a visitor's `/ask` question must not reach GA4 as the page URL.

POST /ask answers with a 303 to `/ask?q=<the whole question>&c=<category>` (a
deliberate, shareable URL), and `analytics.js` used to run
`gtag('config', id, {anonymize_ip: true})` with no `page_location`, so GA4 stored
the full URL. The 28-day export held `/ask?q=But+you+said+i+am+very+unlikely+to+get+
stable+relstionship.&c=general` as a landing page.

Nothing in the Python suite executes JavaScript, so these tests RUN the real
`static/analytics.js` under Node against a stub DOM and assert what reaches `gtag`:

  * on a URL carrying `q`, `config` carries a `page_location` with `q` removed;
  * the question text appears nowhere in anything sent to `gtag`;
  * on every other URL `config` carries NO `page_location` (a config parameter
    sticks to later events, so a blanket override would mis-attribute them);
  * after an hx-boost navigation the override is reset to the real URL, once;
  * QA round 1: a boosted submit lands on /ask?q=... WITHOUT re-running the script
    (the form is plain POST inside <body hx-boost>), so the event that follows
    (`ask_answered`) must still carry a `q`-free page_location;
  * a full reload from /ask?q=... sends `page_referrer` without `q`.

Node: under CI a missing `node` FAILS; locally it skips (same stance as
test_cta_click_event.py).
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
ANALYTICS_JS = ROOT / "src" / "astro_ai" / "static" / "analytics.js"
ORIGIN = "https://shubhagya.com"
QUESTION = "But+you+said+i+am+very+unlikely+to+get+stable+relstionship."

_DRIVER = r"""
const fs = require('fs'), vm = require('vm');
const src = fs.readFileSync(process.argv[2], 'utf8');
const spec = JSON.parse(fs.readFileSync(0, 'utf8'));
const calls = [], listeners = [], winListeners = [], histCalls = [], autoHits = [];
const ctx = { URL, console };
ctx.window = ctx;
ctx.BHAGYA_ANALYTICS_CONFIG = { ga4: spec.ga4 === undefined ? 'G-TEST' : spec.ga4, clarity: '' };
const loc = { origin: spec.origin, href: spec.origin + spec.path };
Object.defineProperty(loc, 'pathname', { get: () => new URL(loc.href).pathname });
ctx.location = loc;
ctx.document = {
  referrer: spec.referrer || '', title: spec.title || '',
  addEventListener: (t, f) => listeners.push([t, f]),
  createElement: () => ({}), head: { appendChild() {} },
  getElementsByTagName: () => [], getElementById: () => null,
};
// #1771: a stub History. Like the real one it moves `location` when a URL is given
// (same origin only), and it records every call so a test can see that the page's own
// navigation still ran with the arguments, `this` and return value it was given.
ctx.history = {};
const origHist = {};
for (const name of ['pushState', 'replaceState']) {
  origHist[name] = ctx.history[name] = function (state, title, url) {
    histCalls.push({ name, thisIsHistory: this === ctx.history, argc: arguments.length,
                     url: url === undefined ? '<undefined>' : url === null ? '<null>' : String(url) });
    if (url !== undefined && url !== null) {
      const next = new URL(url, loc.href);
      if (next.origin === loc.origin) loc.href = next.href;
    }
    return 'ret-' + name;
  };
}
// #2228: fake timers, so the deferred page_view's fallback can be run (or not) by a test.
const timers = [];
if (!spec.noTimers) ctx.setTimeout = (fn, ms) => { timers.push({ fn, ms, live: true }); return timers.length; };
if (!spec.noTimers) ctx.clearTimeout = (id) => { if (timers[id - 1]) timers[id - 1].live = false; };
ctx.addEventListener = (t, f) => winListeners.push([t, f]);
ctx.removeEventListener = (t, f) => {
  const i = winListeners.findIndex(l => l[0] === t && l[1] === f);
  if (i >= 0) winListeners.splice(i, 1);
};
const seen = () => (ctx.dataLayer || []).map(a => Array.prototype.slice.call(a));
// What GA4 would send as page_location for a hit raised right now: the last
// page_location in a `config` or `set` command, else the real URL.
const effective = () => {
  let v = loc.href;
  for (const c of seen()) {
    if (c[0] === 'config' && c[2] && c[2].page_location) v = c[2].page_location;
    if (c[0] === 'set' && c[1] && c[1].page_location) v = c[1].page_location;
  }
  return v;
};
// A GA4 mimic: gtag.js hooks history.pushState/replaceState and popstate and raises
// its automatic history-change page_view, reading the URL SYNCHRONOUSLY (the worst
// case). It loads async, so by default it is installed AFTER analytics.js has run;
// `gaFirst` installs the history hooks before it. Its popstate listener is always
// registered after ours (we append the gtag <script>, so it cannot run before us).
function installGa4History() {
  for (const name of ['pushState', 'replaceState']) {
    const orig = ctx.history[name];
    ctx.history[name] = function () {
      const r = orig.apply(this, arguments);
      autoHits.push({ kind: name, href: loc.href, effective: effective() });
      return r;
    };
  }
}
function installGa4Popstate() {
  ctx.addEventListener('popstate', () =>
    autoHits.push({ kind: 'popstate', href: loc.href, effective: effective() }));
}
if (spec.gaFirst) installGa4History();
vm.createContext(ctx);
vm.runInContext(src, ctx);
// Taken before the GA4 mimic hooks history, so it is analytics.js's doing alone.
const unwrapped = ['pushState', 'replaceState'].map(n => ctx.history[n] === origHist[n]);
if (!spec.gaFirst) installGa4History();
installGa4Popstate();
if (spec.gtagThrowsOnSet) {
  const real = ctx.gtag;
  ctx.gtag = function (cmd) { if (cmd === 'set') throw new Error('gtag exploded'); return real.apply(this, arguments); };
}
const out = { thrown: [], listenerErrors: [] };
// A DOM dispatches to every listener and swallows a throw in one; mirror that.
const fire = (list, type) => {
  for (const [t, f] of list.slice())
    if (t === type) { try { f({}); } catch (e) { out.listenerErrors.push(String(e)); } }
};
try {
  out.initial = seen();
  out.unwrapped = unwrapped;
  if (spec.navigateTo) {
    loc.href = spec.origin + spec.navigateTo;
    if (!spec.noHistoryEvent) fire(listeners, 'htmx:pushedIntoHistory');
    out.afterNav = seen();
    if (!spec.noHistoryEvent) fire(listeners, 'htmx:pushedIntoHistory');
    out.afterSecondNav = seen();
  }
  // #1771: navigations done the way a browser and htmx do them, in htmx's order:
  // beforeHistoryUpdate, history.pushState, pushedIntoHistory. `popstate` moves
  // location first, then fires the window listeners.
  out.afterNavs = [];
  for (const nav of (spec.navs || [])) {
    const to = nav.to;
    // #2228: the page_view is sent when htmx settles; document.title changes only
    // AFTER the history event, like the real one. settle: 'none' leaves it to a timer.
    const settle = (type) => {
      if (nav.title !== undefined) ctx.document.title = nav.title;
      if (nav.settle !== 'none') fire(listeners, type);
    };
    if (nav.via === 'popstate') {
      loc.href = new URL(to, loc.href).href;
      fire(winListeners, 'popstate');
      settle('htmx:historyRestore');
    } else {
      const name = nav.via === 'replace' ? 'replaceState' : 'pushState';
      let arg = to;
      if (nav.urlKind === 'omit') arg = undefined;
      else if (nav.urlKind === 'null') arg = null;
      else if (nav.urlKind === 'URL') arg = new URL(to, loc.href);
      else if (nav.urlKind === 'about') arg = 'about:blank';
      if (nav.via === 'push') fire(listeners, 'htmx:beforeHistoryUpdate');
      const args = nav.urlKind === 'omit' ? [{}, ''] : [{}, '', arg];
      out.ret = ctx.history[name].apply(ctx.history, args);
      if (nav.via === 'push') fire(listeners, 'htmx:pushedIntoHistory');
      settle('htmx:afterSettle');
    }
    out.afterNavs.push(seen());
  }
  out.timersLive = timers.filter(t => t.live).map(t => t.ms);
  if (spec.runTimers) timers.forEach(t => { if (t.live) { t.live = false; t.fn(); } });
  if (spec.lateSettle) fire(listeners, 'htmx:afterSettle');
  out.autoHits = autoHits;
  out.histCalls = histCalls;
  out.finalHref = loc.href;
  if (spec.trackAfterNav) {
    ctx.Analytics.track('ask_answered', { category: 'love', lang: 'en' });
    out.afterTrack = seen();
  }
  if (spec.pageView) { ctx.Analytics.pageView(); out.afterPageView = seen(); }
  out.final = seen();
} catch (e) { out.thrown.push(String(e)); }
process.stdout.write(JSON.stringify(out));
"""

NODE = shutil.which("node")


@pytest.fixture(scope="module", autouse=True)
def _node_present():
    if NODE is None:
        if os.environ.get("CI"):
            pytest.fail("node is missing under CI: pr-gates installs Node 22, so a "
                        "missing binary means this gate is not running at all")
        pytest.skip("no node on this box; CI installs it and fails if it is absent")


def _run(tmp_path, path, **extra):
    drv = tmp_path / "driver.js"
    drv.write_text(_DRIVER)
    spec = {"origin": ORIGIN, "path": path, **extra}
    r = subprocess.run([NODE, str(drv), str(ANALYTICS_JS)], input=json.dumps(spec),
                       capture_output=True, text=True, timeout=30)
    assert r.returncode == 0, r.stderr
    out = json.loads(r.stdout)
    assert out["thrown"] == [], out["thrown"]
    return out


def _config(calls):
    cfgs = [c for c in calls if c[0] == "config"]
    assert len(cfgs) == 1, calls
    return cfgs[0][2]


def test_ask_question_never_reaches_gtag_config(tmp_path):
    out = _run(tmp_path, f"/ask?q={QUESTION}&c=general")
    cfg = _config(out["initial"])
    assert cfg["anonymize_ip"] is True
    assert cfg["page_location"] == f"{ORIGIN}/ask?c=general"
    blob = json.dumps(out["initial"])
    assert "relstionship" not in blob and "unlikely" not in blob and "q=" not in blob


def test_hindi_prefixed_ask_is_stripped_too(tmp_path):
    out = _run(tmp_path, f"/hi/ask?q={QUESTION}")
    assert _config(out["initial"])["page_location"] == f"{ORIGIN}/hi/ask"


def test_percent_encoded_and_repeated_q_are_both_removed(tmp_path):
    out = _run(tmp_path, "/ask?q=a%20private%20thing&q=second&c=love&utm_source=x")
    loc = _config(out["initial"])["page_location"]
    assert "private" not in loc and "second" not in loc
    assert "c=love" in loc and "utm_source=x" in loc


@pytest.mark.parametrize("path", ["/", "/ask", "/ask?c=general", "/learn/sade-sati/",
                                  "/rashifal/aries?utm_source=x"])
def test_urls_without_q_get_no_override(tmp_path, path):
    """A config parameter sticks to later events: override only when needed."""
    out = _run(tmp_path, path)
    assert "page_location" not in _config(out["initial"])


def test_override_is_reset_once_after_a_boosted_navigation(tmp_path):
    out = _run(tmp_path, f"/ask?q={QUESTION}", navigateTo="/kundli")
    sets = lambda calls: [c for c in calls if c[0] == "set"]
    assert sets(out["initial"]) == []
    after = sets(out["afterNav"])
    assert [c[1] for c in after] == [{"page_location": f"{ORIGIN}/kundli"}]
    # Once reset, further navigations send nothing more.
    assert sets(out["afterSecondNav"]) == after


def test_navigation_on_a_page_never_overridden_sends_no_set(tmp_path):
    out = _run(tmp_path, "/learn/sade-sati/", navigateTo="/kundli")
    assert [c for c in out["afterNav"] if c[0] == "set"] == []


def test_manual_page_view_carries_the_sanitised_location(tmp_path):
    out = _run(tmp_path, f"/ask?q={QUESTION}&c=general", pageView=True)
    # Since #2228 the load itself sends a page_view; this is the one the call adds.
    ev = [c for c in out["afterPageView"][len(out["initial"]):]
          if c[0] == "event" and c[1] == "page_view"]
    assert len(ev) == 1
    assert ev[0][2]["page_location"] == f"{ORIGIN}/ask?c=general"
    assert "relstionship" not in json.dumps(ev)


def _loc_before_event(calls, name):
    """The page_location in force when `name` fires: the last `set`/`config` before it."""
    loc = None
    for c in calls:
        if c[0] == "config" and "page_location" in c[2]:
            loc = c[2]["page_location"]
        if c[0] == "set" and "page_location" in c[1]:
            loc = c[1]["page_location"]
        if c[0] == "event" and c[1] == name:
            return loc
    raise AssertionError(f"no {name} event in {calls}")


def test_boosted_entry_into_ask_q_keeps_the_question_out_of_the_event(tmp_path):
    """QA round 1 on #528: the visitor starts on /ask (no q, so no override at
    load), submits the boosted form, htmx pushes /ask?q=<question>, the script is
    NOT re-run, and `ask_answered` fires. It must not carry the raw URL."""
    out = _run(tmp_path, "/ask", navigateTo=f"/ask?q={QUESTION}&c=love",
               trackAfterNav=True)
    assert "page_location" not in _config(out["initial"])
    assert _loc_before_event(out["afterTrack"], "ask_answered") == f"{ORIGIN}/ask?c=love"
    assert "relstionship" not in json.dumps(out["afterTrack"])


def test_track_alone_sanitises_even_if_the_history_event_never_fires(tmp_path):
    """htmx's event order is not something to lean on: track() syncs too."""
    out = _run(tmp_path, "/ask", navigateTo=f"/ask?q={QUESTION}", trackAfterNav=True,
               noHistoryEvent=True)
    assert _loc_before_event(out["afterTrack"], "ask_answered") == f"{ORIGIN}/ask"


def test_no_set_is_repeated_while_the_value_is_unchanged(tmp_path):
    out = _run(tmp_path, "/ask", navigateTo=f"/ask?q={QUESTION}", trackAfterNav=True)
    sets = [c for c in out["afterTrack"] if c[0] == "set" and "page_location" in c[1]]
    assert len(sets) == 1, sets


def test_referrer_carrying_q_is_sent_without_it(tmp_path):
    out = _run(tmp_path, "/kundli", referrer=f"{ORIGIN}/ask?q={QUESTION}&c=love")
    cfg = _config(out["initial"])
    assert cfg["page_referrer"] == f"{ORIGIN}/ask?c=love"
    assert "relstionship" not in json.dumps(out["initial"])


@pytest.mark.parametrize("ref", ["", "https://www.google.com/", f"{ORIGIN}/learn/sade-sati/"])
def test_referrer_without_q_is_left_alone(tmp_path, ref):
    out = _run(tmp_path, "/kundli", referrer=ref)
    assert "page_referrer" not in _config(out["initial"])


# ─── #1066: the saved birth place, via /panchang?city= ───────────────────────
# /panchang pre-fills its GET place box with `saved.birth_place`, so pressing
# Update (even untouched) navigates to /panchang?city=<birth place>. The same
# sanitiser as `q` must apply, and nothing else may be dropped with it.

CITY = "Varanasi%2C+Uttar+Pradesh%2C+India"


def test_panchang_city_never_reaches_gtag_config(tmp_path):
    out = _run(tmp_path, f"/panchang?city={CITY}")
    cfg = _config(out["initial"])
    assert cfg["page_location"] == f"{ORIGIN}/panchang"
    blob = json.dumps(out["initial"])
    assert "Varanasi" not in blob and "city=" not in blob


def test_city_is_stripped_but_other_params_survive(tmp_path):
    out = _run(tmp_path, f"/panchang?city={CITY}&c=love&utm_source=x")
    loc = _config(out["initial"])["page_location"]
    assert "city" not in loc and "Varanasi" not in loc
    assert "c=love" in loc and "utm_source=x" in loc


def test_city_and_q_are_both_removed_from_one_url(tmp_path):
    out = _run(tmp_path, "/x?city=Pune&q=a+private+thing&c=love")
    assert _config(out["initial"])["page_location"] == f"{ORIGIN}/x?c=love"


def test_a_boosted_panchang_update_keeps_the_city_out_of_the_event(tmp_path):
    """Update is an hx-boost GET: the script is NOT re-run, htmx pushes
    /panchang?city=..., and the next event must not carry the raw URL."""
    out = _run(tmp_path, "/panchang", navigateTo=f"/panchang?city={CITY}",
               trackAfterNav=True)
    assert "page_location" not in _config(out["initial"])
    assert _loc_before_event(out["afterTrack"], "ask_answered") == f"{ORIGIN}/panchang"
    assert "Varanasi" not in json.dumps(out["afterTrack"])


def test_manual_page_view_carries_no_city(tmp_path):
    out = _run(tmp_path, f"/panchang?city={CITY}", pageView=True)
    ev = [c for c in out["afterPageView"][len(out["initial"]):]
          if c[0] == "event" and c[1] == "page_view"]
    assert len(ev) == 1 and ev[0][2]["page_location"] == f"{ORIGIN}/panchang"
    assert "Varanasi" not in json.dumps(ev)


def test_referrer_carrying_city_is_sent_without_it(tmp_path):
    out = _run(tmp_path, "/kundli", referrer=f"{ORIGIN}/panchang?city={CITY}")
    assert _config(out["initial"])["page_referrer"] == f"{ORIGIN}/panchang"
    assert "Varanasi" not in json.dumps(out["initial"])


@pytest.mark.parametrize("path", ["/panchang", "/panchang?c=love", "/panchang/2026-11-20"])
def test_panchang_urls_without_city_get_no_override(tmp_path, path):
    assert "page_location" not in _config(_run(tmp_path, path)["initial"])


# ─── #1093: the unsubscribe link, /unsubscribe?email=<address>&token=<hmac> ───
# Every email footer links there (routes/subscribe.py), and /unsubscribe renders
# through base.html, so opening the link would record the subscriber's address and
# a token that unsubscribes it as GA4's page_location.

EMAIL = "reader%40example.com"
TOKEN = "3f9a1c0de5b84a77"


def _unsub(extra=""):
    return f"/unsubscribe?email={EMAIL}&token={TOKEN}{extra}"


def test_unsubscribe_email_and_token_never_reach_gtag_config(tmp_path):
    out = _run(tmp_path, _unsub())
    assert _config(out["initial"])["page_location"] == f"{ORIGIN}/unsubscribe"
    blob = json.dumps(out["initial"])
    assert "example.com" not in blob and "email=" not in blob
    assert TOKEN not in blob and "token=" not in blob


def test_email_and_token_are_stripped_but_other_params_survive(tmp_path):
    out = _run(tmp_path, _unsub("&c=x&utm_source=mail"))
    loc = _config(out["initial"])["page_location"]
    assert loc == f"{ORIGIN}/unsubscribe?c=x&utm_source=mail"


def test_email_token_city_and_q_are_all_removed_from_one_url(tmp_path):
    out = _run(tmp_path, f"/x?city=Pune&q=a+thing&email={EMAIL}&token={TOKEN}&c=love")
    assert _config(out["initial"])["page_location"] == f"{ORIGIN}/x?c=love"


def test_a_boosted_unsubscribe_navigation_keeps_the_address_out_of_the_event(tmp_path):
    out = _run(tmp_path, "/", navigateTo=_unsub(), trackAfterNav=True)
    assert _loc_before_event(out["afterTrack"], "ask_answered") == f"{ORIGIN}/unsubscribe"
    blob = json.dumps(out["afterTrack"])
    assert "example.com" not in blob and TOKEN not in blob


def test_referrer_carrying_the_unsubscribe_link_is_sent_without_it(tmp_path):
    out = _run(tmp_path, "/", referrer=f"{ORIGIN}{_unsub()}")
    assert _config(out["initial"])["page_referrer"] == f"{ORIGIN}/unsubscribe"
    blob = json.dumps(out["initial"])
    assert "example.com" not in blob and TOKEN not in blob


@pytest.mark.parametrize("path", ["/unsubscribe", "/unsubscribe?c=x"])
def test_unsubscribe_urls_without_pii_get_no_override(tmp_path, path):
    assert "page_location" not in _config(_run(tmp_path, path)["initial"])


# ─── #1771: GA4's own history-change page_view fires on history.pushState ─────
# Every earlier test sets `location.href` by hand and THEN calls our listener, i.e. it
# models a world where our `gtag('set', {page_location})` always precedes any read by
# GA4. A boosted submit does not: htmx calls history.pushState (location is now
# /ask?q=...) and only afterwards raises htmx:pushedIntoHistory, and GA4's enhanced-
# measurement history-change page_view is hooked on that same pushState. So the
# question could be read by GA4 before syncLocation ran. These tests run a GA4 mimic
# that reads the URL synchronously in its pushState/popstate hook (the worst case) and
# assert the page_location it WOULD send. They show ordering only: what real GA4 does
# with `set page_location` for its automatic hit is not something Node can show.

ASK_DIRTY = f"/ask?q={QUESTION}&c=love"
SENTINELS = ("relstionship", "unlikely", "Varanasi", "q=", "city=")


def _clean_blob(out):
    blob = json.dumps({"initial": out["initial"], "final": out["final"],
                       "hits": [h["effective"] for h in out["autoHits"]]})
    for s in SENTINELS:
        assert s not in blob, (s, blob)


def _sets(calls):
    return [c for c in calls if c[0] == "set" and "page_location" in c[1]]


@pytest.mark.parametrize("gafirst", [False, True])
def test_boosted_ask_push_never_shows_the_question_to_ga4_history_hit(tmp_path, gafirst):
    out = _run(tmp_path, "/ask", gaFirst=gafirst,
               navs=[{"via": "push", "to": ASK_DIRTY}])
    assert out["autoHits"][0]["href"] == f"{ORIGIN}{ASK_DIRTY}"   # the real URL is dirty
    assert out["autoHits"][0]["effective"] == f"{ORIGIN}/ask?c=love"
    _clean_blob(out)


@pytest.mark.parametrize("gafirst", [False, True])
def test_boosted_panchang_push_never_shows_the_city_to_ga4_history_hit(tmp_path, gafirst):
    out = _run(tmp_path, "/panchang", gaFirst=gafirst,
               navs=[{"via": "push", "to": f"/panchang?city={CITY}"}])
    assert out["autoHits"][0]["effective"] == f"{ORIGIN}/panchang"
    _clean_blob(out)


def test_popstate_restore_of_an_ask_answer_is_clean(tmp_path):
    """Back to /ask?q=... runs no htmx and no analytics.js code of ours except the
    popstate listener. Then forward away again resets once."""
    out = _run(tmp_path, "/kundli", navs=[{"via": "popstate", "to": ASK_DIRTY},
                                          {"via": "popstate", "to": "/kundli"}])
    assert out["autoHits"][0]["href"] == f"{ORIGIN}{ASK_DIRTY}"
    assert out["autoHits"][0]["effective"] == f"{ORIGIN}/ask?c=love"
    assert out["autoHits"][1]["effective"] == f"{ORIGIN}/kundli"
    assert [c[1] for c in _sets(out["final"])] == [
        {"page_location": f"{ORIGIN}/ask?c=love"}, {"page_location": f"{ORIGIN}/kundli"}]
    _clean_blob(out)


def test_replace_state_with_a_dirty_url_is_clean(tmp_path):
    out = _run(tmp_path, "/ask", navs=[{"via": "replace", "to": ASK_DIRTY}])
    assert out["autoHits"][0]["kind"] == "replaceState"
    assert out["autoHits"][0]["effective"] == f"{ORIGIN}/ask?c=love"
    _clean_blob(out)


def test_leaving_a_dirty_page_resets_for_the_target_not_the_old_url(tmp_path):
    out = _run(tmp_path, ASK_DIRTY, navs=[{"via": "push", "to": "/kundli"}])
    assert out["autoHits"][0]["effective"] == f"{ORIGIN}/kundli"
    _clean_blob(out)


def test_a_plain_navigation_sends_no_set_at_all(tmp_path):
    out = _run(tmp_path, "/kundli", navs=[{"via": "push", "to": "/learn/sade-sati/"}])
    assert _sets(out["final"]) == []
    assert out["autoHits"][0]["effective"] == f"{ORIGIN}/learn/sade-sati/"


def test_a_dirty_push_sends_one_set_not_two(tmp_path):
    """syncLocation(target) already `set` it, so the later pushedIntoHistory and
    the next track() are no-ops: no extra traffic on the wire."""
    out = _run(tmp_path, "/ask", navs=[{"via": "push", "to": ASK_DIRTY}],
               trackAfterNav=True)
    assert len(_sets(out["afterTrack"])) == 1, _sets(out["afterTrack"])


@pytest.mark.parametrize("kind", ["omit", "null", "URL", "relative", "about"])
def test_the_pages_own_history_call_is_passed_through_untouched(tmp_path, kind):
    out = _run(tmp_path, "/kundli", navs=[{"via": "push", "to": "/learn/x/", "urlKind": kind}])
    h = [c for c in out["histCalls"]]
    assert len(h) == 1 and h[0]["name"] == "pushState" and h[0]["thisIsHistory"] is True
    assert h[0]["argc"] == (2 if kind == "omit" else 3)
    assert out["ret"] == "ret-pushState"
    assert _sets(out["final"]) == []          # nothing was `set` for a non-page target


def test_analytics_off_leaves_history_unwrapped(tmp_path):
    out = _run(tmp_path, "/ask", ga4="", navs=[{"via": "push", "to": ASK_DIRTY}])
    assert out["unwrapped"] == [True, True]
    assert _sets(out["final"]) == []


def test_a_gtag_that_throws_never_breaks_navigation(tmp_path):
    out = _run(tmp_path, "/ask", gtagThrowsOnSet=True,
               navs=[{"via": "push", "to": ASK_DIRTY}, {"via": "replace", "to": "/kundli"}])
    assert [h["name"] for h in out["histCalls"]] == ["pushState", "replaceState"]
    assert out["finalHref"] == f"{ORIGIN}/kundli"
    assert out["ret"] == "ret-replaceState"


# ─── #2228: GA4's history-change page_view ignores `set page_location` ────────
# Reproduced in the real gtag.js: a boosted POST /ask -> /ask?q=<question> and a boosted
# click to /panchang?city=<place> each sent a page_view whose `dl` was the raw URL, so the
# `set` the wrappers do is no defence for THAT hit. We now disable the automatic
# page_view (`send_page_view: false`) and send our own, with the location as a parameter.
# Node cannot show GA4's own behaviour: scripts/repro_ga4_history_pageview.py does.


def _page_views(calls):
    return [c for c in calls if c[0] == "event" and c[1] == "page_view"]


def test_history_page_view_is_sent_with_clean_location_and_native_is_disabled(tmp_path):
    out = _run(tmp_path, "/ask", navs=[{"via": "push", "to": ASK_DIRTY},
                                       {"via": "push", "to": f"/panchang?city={CITY}"}])
    assert _config(out["initial"])["send_page_view"] is False
    loads = _page_views(out["initial"])
    assert [e[2]["page_location"] for e in loads] == [f"{ORIGIN}/ask"]
    first, second = (_page_views(out["afterNavs"][i]) for i in (0, 1))
    # exactly one page_view per boosted navigation, location and referrer both clean
    assert [e[2]["page_location"] for e in first] == [f"{ORIGIN}/ask", f"{ORIGIN}/ask?c=love"]
    assert first[1][2]["page_referrer"] == f"{ORIGIN}/ask"
    assert len(second) == 3                              # cumulative: load + two pushes
    assert second[2][2]["page_location"] == f"{ORIGIN}/panchang"
    assert second[2][2]["page_referrer"] == f"{ORIGIN}/ask?c=love"
    _clean_blob(out)
    views = json.dumps(_page_views(out["final"]))
    assert "q=" not in views and "city=" not in views


def test_a_dirty_page_referrer_on_first_load_is_cleaned(tmp_path):
    out = _run(tmp_path, "/kundli", referrer=f"{ORIGIN}/ask?q={QUESTION}&c=love")
    (ev,) = _page_views(out["initial"])
    assert ev[2]["page_referrer"] == f"{ORIGIN}/ask?c=love"
    assert "relstionship" not in json.dumps(ev)


def test_popstate_sends_one_clean_page_view(tmp_path):
    out = _run(tmp_path, "/kundli", navs=[{"via": "popstate", "to": ASK_DIRTY}])
    views = _page_views(out["final"])
    assert len(views) == 2                                  # the load, then the restore
    assert views[1][2]["page_location"] == f"{ORIGIN}/ask?c=love"
    assert views[1][2]["page_referrer"] == f"{ORIGIN}/kundli"
    assert "relstionship" not in json.dumps(views)


def test_a_push_sends_exactly_one_page_view(tmp_path):
    out = _run(tmp_path, "/kundli", navs=[{"via": "push", "to": "/learn/sade-sati/"}])
    assert len(_page_views(out["final"])) == 2              # the load + the push, no more


def test_analytics_off_sends_no_page_view(tmp_path):
    out = _run(tmp_path, "/ask", ga4="", navs=[{"via": "push", "to": ASK_DIRTY}])
    assert _page_views(out["final"]) == []


# ─── #2228: the title must be the one read at SEND time ───────────────────────
# document.title still names the PREVIOUS page when htmx:pushedIntoHistory and popstate
# fire (measured in the real gtag.js), so a boosted page_view is captured then but sent
# from htmx:afterSettle / htmx:historyRestore, or a fallback timer.


def test_the_title_sent_is_the_one_read_at_send_time_not_at_the_event(tmp_path):
    out = _run(tmp_path, "/ask", title="Ask",
               navs=[{"via": "push", "to": f"/panchang?city={CITY}", "title": "Panchang"}])
    views = _page_views(out["final"])
    assert len(views) == 2
    assert views[1][2]["page_title"] == "Panchang"          # not "Ask", the title at the event
    assert views[1][2]["page_location"] == f"{ORIGIN}/panchang"
    assert views[0][2]["page_title"] == "Ask"                # the load: current at once
    assert "Varanasi" not in json.dumps(views)


def test_popstate_title_is_read_at_historyrestore(tmp_path):
    out = _run(tmp_path, "/panchang", title="Panchang",
               navs=[{"via": "popstate", "to": ASK_DIRTY, "title": "Ask"}])
    views = _page_views(out["final"])
    assert [v[2]["page_title"] for v in views] == ["Panchang", "Ask"]
    assert views[1][2]["page_location"] == f"{ORIGIN}/ask?c=love"


def test_nothing_is_sent_for_a_boosted_navigation_until_it_settles(tmp_path):
    out = _run(tmp_path, "/ask", navs=[{"via": "push", "to": "/kundli", "settle": "none"}])
    assert len(_page_views(out["final"])) == 1               # the load only
    assert out["timersLive"] == [1500]                       # a fallback is armed


def test_the_fallback_timer_sends_exactly_once_even_if_settle_comes_late(tmp_path):
    out = _run(tmp_path, "/ask", title="Ask", runTimers=True, lateSettle=True,
               navs=[{"via": "push", "to": "/kundli", "settle": "none"}])
    views = _page_views(out["final"])
    assert len(views) == 2
    assert views[1][2]["page_location"] == f"{ORIGIN}/kundli"


def test_a_settle_cancels_the_fallback_so_it_never_sends_twice(tmp_path):
    out = _run(tmp_path, "/ask", runTimers=True,
               navs=[{"via": "push", "to": "/kundli"}])
    assert len(_page_views(out["final"])) == 2


def test_a_second_navigation_flushes_the_first_with_its_own_location(tmp_path):
    out = _run(tmp_path, "/kundli",
               navs=[{"via": "push", "to": ASK_DIRTY, "settle": "none"},
                     {"via": "push", "to": f"/panchang?city={CITY}", "settle": "none"}],
               runTimers=True)
    views = _page_views(out["final"])
    assert [v[2]["page_location"] for v in views] == [
        f"{ORIGIN}/kundli", f"{ORIGIN}/ask?c=love", f"{ORIGIN}/panchang"]
    assert views[2][2]["page_referrer"] == f"{ORIGIN}/ask?c=love"
    blob = json.dumps(views)
    assert "relstionship" not in blob and "Varanasi" not in blob and "q=" not in blob


def test_without_timers_a_boosted_page_view_is_still_sent_once(tmp_path):
    """A page that has no setTimeout must not lose the hit (nor throw)."""
    out = _run(tmp_path, "/ask", noTimers=True, navs=[{"via": "push", "to": "/kundli", "settle": "none"}])
    assert len(_page_views(out["final"])) == 2
