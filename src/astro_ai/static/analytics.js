/* Shubh Bhagya analytics wrapper.
 *
 * Single source of truth for all tracking. Templates never touch gtag or
 * clarity directly — they call `Analytics.kundliGenerated({lang})` etc.
 * That way:
 *   1. Templates stay readable (no SDK plumbing inline).
 *   2. We can swap providers (e.g., add Posthog, drop Clarity) by editing
 *      this one file — call sites stay unchanged.
 *   3. Disabling analytics (env unset) is automatic — Analytics methods
 *      become no-ops, no `if (window.gtag)` guards in templates.
 *
 * Config comes from window.BHAGYA_ANALYTICS_CONFIG, which base.html
 * populates server-side from env vars:
 *   { ga4: 'G-XXXXXXXXXX', clarity: 'abc123def' }
 *
 * Both fields are optional — set zero, one, or both. Empty/missing →
 * that provider just isn't loaded.
 *
 * Public API (window.Analytics):
 *   .track(name, params)           — raw event, drops to all configured providers
 *   .kundliGenerated({lang})       — core conversion: someone read their chart
 *   .subscribeCompleted({lang,from_path,trigger}) — subscribed to daily Rashifal;
 *                                    from_path is the page's path only (#1229), never a query
 *   .subscribeShown({trigger,from_path})      — the email sign-up box opened, and what
 *                                    opened it (SUBSCRIBE_TRIGGERS)
 *   .subscribeDismissed({trigger,from_path})  — closed without signing up. Shown minus
 *                                    completed minus dismissed = left with the box open
 *   .subscribeFailed({trigger,from_path,kind}) — a sign-up refused, or lost on the
 *                                    network (FAIL_KINDS)
 *   .signinShown({from_path})      — the Google sign-in box opened
 *   .signinFailed({kind})          — a sign-in refused or lost on the network
 *   .toolStarted({tool})           — first edit of a tool's form, once per form on the
 *                                    page; fired by the delegated `input` listener below
 *   .languageSwitched({to_lang})   — picked English/Hindi in the nav (#1229); fired
 *                                    by the delegated change listener below, only
 *                                    for en|hi, beacon transport
 *   .feedbackSent({type})          — submitted the feedback form
 *   .pageView(path)                — manual pageview (use for SPA nav)
 *   .ctaClick({from_path,to_path}) — a /learn reader followed an in-article link
 *                                    to a tool, or a reader of a rashifal page, the
 *                                    home page or a finished kundli followed any
 *                                    link to another of our pages; the site menu
 *                                    and footer never count (fired by the delegated
 *                                    listener below, not by templates — see
 *                                    TOOL_ROOTS, RASHIFAL_PAGES and ONWARD_PAGES)
 *   .toolSubmitted({tool})         — a visitor submitted a tool form (#1226); fired
 *                                    by the delegated submit listener below from
 *                                    `form[data-tool]`, never by a template
 *   .login({method})               — signed in; method 'google' only, beacon
 *                                    transport. Called by base.html's
 *                                    handleGoogleSignIn at event time, before the
 *                                    reload (#1229)
 *   .share({method,content_type})  — clicked a share control (#1229); fired by the
 *                                    delegated click listener below from
 *                                    `[data-share-method]` (+ data-share-content),
 *                                    both values from a fixed list
 *
 * There is deliberately NO feature_view, user_identified or pwa_installed method
 * (#1069). body is hx-boost, so a call made on page load runs
 * once per FULL load and never on a boosted navigation: `feature_view` counted
 * full loads, not feature views, and `user_identified` was ~700 events/28d that
 * carried no behaviour. page_view (below) covers every page; user properties are set once, below, by the
 * bootstrap from window.BHAGYA_USER_PROPS (base.html), never as an event.
 * We send page_view OURSELVES (#2228): the bootstrap configures GA4 with
 * `send_page_view: false` and emits one page_view per navigation, on first load,
 * on htmx:pushedIntoHistory and on popstate (those two deferred to the htmx settle
 * so page_title is the new page's), each carrying page_location /
 * page_referrer through the one sanitiser (gaLocation / stripQ). GA4's own
 * history-change page_view reads document.location itself and IGNORES
 * `gtag('set', {page_location})`: reproduced in the real gtag.js, a boosted POST
 * /ask -> /ask?q=<question> and a boosted click to /panchang?city=<place> each
 * sent the raw URL (production held 141 such `q` page_views). The pushState/
 * replaceState wrappers below still `set` the clean location for every OTHER event.
 * RESIDUAL: GA4's native popstate (back/forward) page_view still fires despite
 * `send_page_view: false` and carries the real URL; no code lever exists, so the
 * guaranteed fix is GA4's Redact data -> URL query parameter keys (ARCHITECTURE.md).
 *
 * Add a new event by adding a method here — keep templates dumb.
 *
 * Firing an event from a TEMPLATE (#1067) -- declare it, never call it:
 *   {% from "_analytics_event.html" import analytics_event %}
 *   {{ analytics_event('kundli_generated', {'lang': lang}) }}
 * renders `<div hidden data-analytics-event="kundli_generated"
 * data-analytics-params='{"lang":"en"}'>`, and this file fires it. Never put
 * `Analytics.*(` in an inline top-level <script>: this file loads with `defer`,
 * so the inline call runs first and throws "Analytics is not defined" on every
 * full page load (that is how kundli_generated, ask_answered and
 * dasha_deep_dive_viewed were lost). tests/test_analytics_declared_events.py
 * fails on such a call. Declared events are fired once each, on DOMContentLoaded
 * and after every htmx swap, then stamped `data-analytics-fired`. Params: only
 * fixed-vocabulary scalars (a language code, a planet name, a category), never
 * free text or anything a visitor typed -- see PII_PARAMS below.
 */
(function () {
  var cfg = window.BHAGYA_ANALYTICS_CONFIG || {};
  // The last page_location this file `set` on GA4, or null while GA4's own
  // default (the real URL) is in force.
  var gaSet = null;

  // Query parameters that carry personal text and so must never reach GA4 in a
  // URL: `q` is the visitor's whole /ask question (#528); `city` is the Panchang
  // place box, which /panchang pre-fills with the SAVED BIRTH PLACE, so pressing
  // Update navigates to /panchang?city=<birth place> (#1066); `email` and `token`
  // are the unsubscribe link every email footer carries, /unsubscribe?email=<address>
  // &token=<hmac> (#1093) -- the address, and a token that unsubscribes it. Add a
  // name here when a new GET form or shareable URL carries free text.
  var PII_PARAMS = ['q', 'city', 'email', 'token'];

  // A chart page at /r/<id>: whoever holds the id can open it, so the id is personal
  // the way a query value is. Every path or URL that leaves this file says /r/ only.
  var CHART_PATH = /^\/r\/.+$/;
  function maskPath(path) { return CHART_PATH.test(path) ? '/r/' : path; }

  // `url` with every PII_PARAMS parameter removed and a chart id masked. Everything
  // else -- path, `c`, utm_* -- is kept, so reports still split by them. Returns
  // `url` unchanged when there is nothing to clean.
  function stripQ(url) {
    try {
      var u = new URL(url, location.href);
      var found = false;
      if (maskPath(u.pathname) !== u.pathname) { u.pathname = maskPath(u.pathname); found = true; }
      PII_PARAMS.forEach(function (k) {
        if (u.searchParams.has(k)) { u.searchParams.delete(k); found = true; }
      });
      return found ? u.toString() : url;
    } catch (err) { return url; }
  }
  // `url` defaults to the page's current URL; the history wrappers pass the URL
  // the page is ABOUT to be on. The one sanitiser either way -- never a second.
  function gaLocation(url) { return stripQ(typeof url === 'string' ? url : location.href); }

  // Keep GA4's page_location `q`-free, and put it back when we leave. Called
  // before EVERY event and after every hx-boost history push, because a boosted
  // submit of the /ask form lands on /ask?q=<question> without re-running this
  // file: the config call below never sees that URL, and an event such as
  // `ask_answered` would carry GA4's default, document.location.href, i.e. the
  // question (QA round 1 on #528). Sends nothing unless the value changes.
  // `url` is the (absolute) URL to keep GA4's page_location right FOR; anything
  // that is not a string -- notably the Event object a listener is handed -- means
  // the current location.href (#1771).
  function syncLocation(url) {
    if (!window.gtag) return;
    var cur = typeof url === 'string' ? url : location.href;
    var loc = gaLocation(cur), dirty = loc !== cur;
    if (dirty && loc !== gaSet) {
      window.gtag('set', { page_location: loc });
      gaSet = loc;
    } else if (!dirty && gaSet !== null) {
      window.gtag('set', { page_location: cur });
      gaSet = null;
    }
  }

  // The single way a page_view leaves this file (#2228): sync the clean
  // page_location, then send it explicitly as a parameter too, so the hit carries
  // it whatever GA4 would otherwise read. `extra` adds page_path / page_title /
  // page_referrer; it cannot override page_location. `loc` is a location already
  // passed through gaLocation (a deferred page_view captured it at the navigation
  // moment); without one, the current location is sanitised now.
  function emitPageView(extra, loc) {
    if (!window.gtag) return;
    try { syncLocation(); } catch (err) { /* the event below still carries the clean value */ }
    var p = {};
    Object.keys(extra || {}).forEach(function (k) { p[k] = extra[k]; });
    p.page_location = typeof loc === 'string' ? loc : gaLocation();
    window.gtag('event', 'page_view', p);
  }

  // ── GA4 bootstrap ────────────────────────────────────────────────────
  if (cfg.ga4) {
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + cfg.ga4;
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    // anonymize_ip — required for GDPR/DPDP compliance in IN/EU markets.
    // send_page_view:false -- we send page_view ourselves, below (#2228).
    var gaCfg = { anonymize_ip: true, send_page_view: false };
    // #528: POST /ask answers with a 303 to /ask?q=<the visitor's whole question>
    // (a deliberate, shareable URL -- routes/ask.py), and GA4 records the full
    // URL as the page. `anonymize_ip` covers the address, not the page, so a
    // sentence about someone's marriage prospects sat in the property as a
    // landing page. Override `page_location` ONLY when the URL carries `q`: on
    // every other page the default is left alone, because a config parameter
    // sticks to later events and a blanket override would mis-attribute them.
    var cleanLoc = gaLocation();
    if (cleanLoc !== location.href) {
      gaCfg.page_location = cleanLoc;
      gaSet = cleanLoc;
    }
    // A full reload FROM /ask?q=... (a non-boosted link, the language switch)
    // makes document.referrer the question URL; send it without `q` as well.
    if (document.referrer) {
      var cleanRef = stripQ(document.referrer);
      if (cleanRef !== document.referrer) gaCfg.page_referrer = cleanRef;
    }
    // #1069: sticky user properties (age_bucket, lang, has_chart: enum values
    // only, set by base.html before this deferred file runs). A `set`, not an
    // event, so every later event is sliceable by them and nothing is counted.
    // Called before `config` so the first page_view carries them. Absent or not
    // an object -> nothing is sent, nothing throws.
    try {
      var up = window.BHAGYA_USER_PROPS;
      if (up && typeof up === 'object' && !Array.isArray(up)) {
        window.gtag('set', 'user_properties', up);
      }
    } catch (err) { /* analytics must never break the page */ }
    window.gtag('config', cfg.ga4, gaCfg);
    // #2228: the one page_view per navigation (see the header). `lastPv` is the clean
    // location we last reported, i.e. the next page's referrer; before the first
    // report it is the cleaned document.referrer (a boosted navigation never changes
    // document.referrer).
    //
    // A boosted navigation's page_view is DEFERRED: location and referrer are captured
    // at the navigation moment, but document.title still names the PREVIOUS page then
    // (measured in the real gtag.js: dl=/panchang with dt=/ask), so the event is sent
    // from the next htmx:afterSettle (a push) or htmx:historyRestore (back/forward),
    // with page_title read at SEND time. One pending hit at a time: it is sent exactly
    // once, by whichever comes first of the settle event, a fallback timer (so a
    // navigation htmx never settles, e.g. a hash change, still counts), pagehide, or
    // the next navigation, which flushes it with its own captured location.
    var PV_FALLBACK_MS = 1500;
    var lastPv = document.referrer ? stripQ(document.referrer) : null;
    var pendingPv = null;
    var flushPageView = function () {
      var pv = pendingPv;
      if (!pv) return;
      pendingPv = null;
      try {
        if (pv.timer && typeof clearTimeout === 'function') clearTimeout(pv.timer);
        if (document.title) pv.extra.page_title = document.title;
        emitPageView(pv.extra, pv.loc);
      } catch (err) { /* analytics must never break the page */ }
    };
    var capturePageView = function () {
      try {
        flushPageView();
        syncLocation();
        var pv = { loc: gaLocation(), extra: {}, timer: null };
        if (lastPv) pv.extra.page_referrer = lastPv;
        lastPv = pv.loc;
        pendingPv = pv;
        return pv;
      } catch (err) { /* analytics must never break the page */ }
    };
    var deferPageView = function () {
      var pv = capturePageView();
      if (!pv) return;
      try {
        if (typeof setTimeout !== 'function') { flushPageView(); return; }
        pv.timer = setTimeout(function () { if (pendingPv === pv) flushPageView(); }, PV_FALLBACK_MS);
      } catch (err) { flushPageView(); }
    };
    // First load: document.title is already this page's, send now.
    capturePageView();
    flushPageView();
    // hx-boost swaps pages without reloading this script. htmx raises
    // pushedIntoHistory after a boosted push; back/forward raises popstate and NOT
    // pushedIntoHistory (htmx restores history without it), so the two are exclusive
    // and each navigation sends exactly one page_view.
    document.addEventListener('htmx:pushedIntoHistory', deferPageView);
    document.addEventListener('htmx:afterSettle', flushPageView);
    document.addEventListener('htmx:historyRestore', flushPageView);
    try { window.addEventListener('pagehide', flushPageView); } catch (err) { /* ignore */ }
    // #1771: that listener runs AFTER history.pushState, and GA4's own history-
    // change page_view is hooked on pushState, so on its own it left a window in
    // which GA4 could read /ask?q=<question> or /panchang?city=<place>. Set
    // page_location for the TARGET url BEFORE the original pushState/replaceState
    // runs. The set can never come late: GA4 can only read the new URL after the
    // original returns, so whichever of the two wrappers is outer, ours is queued
    // first. The original is ALWAYS called, with its own `this` and arguments, and
    // whatever it returns is returned: this part may fail, the navigation may not.
    // Only a same-origin target is synced (a bad one makes pushState throw anyway,
    // and a `set` to about:blank would be a wrong reset). The URL is never logged.
    ['pushState', 'replaceState'].forEach(function (name) {
      try {
        var hist = window.history, orig = hist && hist[name];
        if (typeof orig !== 'function' || orig.bhagyaGa4Wrapped) return;
        var wrapped = function (state, title, url) {
          try {
            if (url !== undefined && url !== null) {
              var target = new URL(url, location.href);
              if (target.origin === location.origin) syncLocation(target.href);
            }
          } catch (err) { /* analytics must never break navigation */ }
          return orig.apply(this, arguments);
        };
        wrapped.bhagyaGa4Wrapped = true;
        hist[name] = wrapped;
      } catch (err) { /* analytics must never break the page */ }
    });
    // Back/forward restores a URL with no pushState call and no htmx event at all
    // (location is already the restored URL when popstate fires). Registered by this
    // file, before gtag.js has loaded, so it runs ahead of GA4's own listener.
    try {
      window.addEventListener('popstate', deferPageView);
    } catch (err) { /* analytics must never break the page */ }
  }

  // ── Microsoft Clarity bootstrap ──────────────────────────────────────
  if (cfg.clarity) {
    (function (c, l, a, r, i) {
      c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
      var t = l.createElement(r); t.async = 1;
      t.src = 'https://www.clarity.ms/tag/' + i;
      var y = l.getElementsByTagName(r)[0];
      y.parentNode.insertBefore(t, y);
    })(window, document, 'clarity', 'script', cfg.clarity);
  }

  // ── Internal: send an event to every configured provider ─────────────
  function track(name, params) {
    params = params || {};
    syncLocation();
    if (window.gtag) window.gtag('event', name, params);
    // Clarity has its own custom-event API — gives us tagged session
    // recordings filterable by event name in the Clarity dashboard.
    if (window.clarity) window.clarity('event', name);
  }

  // ── cta_click: a reader follows a link in the page (#570; rashifal 2026-12-28) ──
  // #276/#329/#521/#518 each claim these links get used; the only proxy was
  // pages/session, which cannot resolve at ~500 sessions/28d. One delegated
  // listener on `document` rather than an attribute per link: templates stay
  // free of gtag, no article has to be edited (#311's window is open), and it
  // survives hx-boost body swaps because `document` is never swapped.
  //
  // TOOL_ROOTS is matched on the FIRST path SEGMENT, never as a substring, so
  // /muhurat/vivah, /numerology/compatibility and /dasha/deep-dive count as the
  // tool they belong to and /kundlifoo does not count as /kundli. That also
  // admits /kundli/card (an SVG, linked from no article) -- deliberate: a
  // sub-page of a tool is still the tool. Derived 2026-11-03 from every
  // distinct non-/learn/ href in templates/learn/*.html and
  // learn_article_base.html; tests/test_learn_tool_routes.py::
  // test_every_learn_internal_href_is_classified fails when a new one appears
  // unclassified, so a new tool link cannot be silently ignored.
  var TOOL_ROOTS = [
    '/kundli', '/dasha', '/matching', '/ask', '/manglik-check',
    '/sade-sati-check', '/moon-sign', '/kaal-sarp-check', '/numerology', '/muhurat',
    // #518 slice 5: karva-chauth-2026's tip routes to the Panchang (Moonrise tile).
    '/panchang'
  ];
  // SITE CHROME NEVER COUNTS, for any path. QA round 1 measured the rendered
  // /learn/sade-sati/: ~21 tool anchors sit in the desktop nav, the mobile tab
  // bar and the footer against ~6 genuine in-article links (~3:1), and no param
  // separates them -- so a chrome click is a navigation click, and counting it
  // makes the event measure the menu rather than "an in-article tool CTA".
  // Every real CTA (in-prose links, the end-of-article card, the sticky mobile
  // CTA `#learn-sticky-cta`, a <div>) sits outside <nav>, <header> and <footer>,
  // so none is lost. The test is on position because the path cannot say.
  //
  // "/" is the extra hard case: it is BOTH the Kundli form (72 in-article
  // "Generate your free Kundli" links, the end-of-article CTA, the sticky mobile
  // CTA) and the site's Home link, so it is a tool only outside chrome -- which
  // the rule above already guarantees, hence no special case beyond listing it.
  var CHROME_SELECTOR = 'nav, header, footer';

  // The pages whose in-text tool links count.
  var CTA_PAGES = /^\/learn\//;
  // Every rashifal page, English and Hindi: the daily hub, a sign's page, the year
  // page. Here a link to ANY other page of ours counts, not only one to a tool
  // (2026-12-28): what we need to know is where a rashifal reader goes next, and
  // that is as often a sign's page or the year's reading as it is the Kundli. The
  // two kinds stay apart by from_path, so a count of tool clicks reads /learn/ only.
  // docs/decisions/2026-12-28-rashifal-onward-clicks.md.
  var RASHIFAL_PAGES = /^(\/hi)?\/rashifal(\/|$)/;
  // The home page and a finished kundli, English and Hindi, count the same way (2026-12-30). The new home page
  // marked only its coins and the 2027 campaign, so its other links looked unused, and what
  // a reader opens after a kundli was in no figure at all.
  // docs/decisions/2026-12-30-events-after-the-new-look.md.
  var ONWARD_PAGES = /^(\/hi)?(\/|\/kundli\/?)?$/;
  // A saved chart lives at /r/<id>, and the id opens it: never sent as a path.
  var PRIVATE_PATH = /^\/r(\/|$)/;

  // The rashifal pages put their own title in a <header> inside <main>, with real
  // links in it ("find your sign"). That is content, not the site's chrome.
  function inPageTitle(a) {
    var h = a.closest('header');
    return !!(h && h.closest('main') && !a.closest('nav') && !a.closest('footer'));
  }
  function samePath(a, b) { return a.replace(/\/+$/, '') === b.replace(/\/+$/, ''); }

  function isToolPath(path) {
    path = path.replace(/^\/hi(?=\/|$)/, '') || '/';  // a tool's Hindi address is the same tool
    if (path === '/') return true;
    for (var i = 0; i < TOOL_ROOTS.length; i++) {
      var r = TOOL_ROOTS[i];
      if (path === r || path.indexOf(r + '/') === 0) return true;
    }
    return false;
  }

  // PATHS ONLY: `location.pathname` and the link's `pathname`. Never the query
  // string, hash, link text or anything a visitor typed. Modified clicks
  // (ctrl/meta/shift) ARE counted -- the `click` event still fires for them and
  // a new-tab open is a follow; a middle click fires `auxclick`, not `click`,
  // and is not counted. Never preventDefault/stopPropagation: this observes.
  function ctaClickHandler(e) {
    try {
      var el = e.target;
      if (el && !el.closest && el.parentElement) el = el.parentElement;  // text node
      if (!el || !el.closest) return;
      var a = el.closest('a[href]');
      if (!a) return;
      // A template can mark ONE link as a call to action with `data-cta` (the home
      // page's Rashifal 2027 campaign). It then counts from any page and to any of our
      // pages; from_path keeps it apart from the /learn clicks this event was for.
      var marked = !!(a.getAttribute && a.getAttribute('data-cta'));
      var onward = RASHIFAL_PAGES.test(location.pathname) || ONWARD_PAGES.test(location.pathname);
      if (!marked && !onward && !CTA_PAGES.test(location.pathname)) return;
      if (a.closest(CHROME_SELECTOR) && !(onward && inPageTitle(a))) return;
      var url = new URL(a.href, location.href);
      if (url.origin !== location.origin) return;
      if (PRIVATE_PATH.test(url.pathname)) return;
      if (a.getAttribute && a.getAttribute('data-share-method')) return;  // counted as `share`
      if (onward && samePath(url.pathname, location.pathname)) return;  // a jump within the page
      if (!marked && !onward && !isToolPath(url.pathname)) return;
      window.Analytics.ctaClick({ from_path: location.pathname, to_path: url.pathname });
    } catch (err) { /* analytics must never break a click */ }
  }
  // Registered once, below, together with shareClickHandler (#1229): this file
  // keeps ONE delegated click listener (tests/test_cta_click_event.py pins it).

  // ── tool_submitted: a visitor submitted a tool's form (#1226, #1070 row 1) ──
  // The denominator for slice 1's completion events (matching_completed,
  // numerology_completed, muhurat_searched, dosha_check_completed): "completed /
  // submitted" per tool. GA4's enhanced-measurement `form_submit` cannot stand in
  // for it -- body is hx-boost, so submits are AJAX and it counted 1 in 28 days.
  //
  // ONE delegated listener on `document`, not a handler bound to each form: a
  // boosted page swap replaces <body>'s children but never `document`, so this
  // keeps working on every page a visitor reaches without a reload, exactly as
  // the cta_click listener above does. `submit` bubbles, and the browser raises
  // it only for a form that passed validation, so an incomplete form is not
  // counted as a submission.
  //
  // The tool comes from the form's own `data-tool` attribute, a fixed vocabulary
  // that templates set in markup; nothing the visitor typed is read. A missing or
  // unknown value sends nothing (TOOL_NAMES is the whole list). The only param is
  // `tool`. tests/test_analytics_tool_submitted.py pins every value here against
  // the templates that carry it. Never preventDefault/stopPropagation: observe.
  var TOOL_NAMES = ['kundli', 'matching', 'numerology', 'numerology_compat',
                    'muhurat', 'manglik', 'sade_sati', 'kaal_sarp', 'ask', 'moon_sign'];

  document.addEventListener('submit', function (e) {
    try {
      var el = e.target;
      if (el && !el.closest && el.parentElement) el = el.parentElement;  // text node
      if (!el || !el.closest) return;
      var form = el.closest('form[data-tool]');
      if (!form) return;
      window.Analytics.toolSubmitted({ tool: form.getAttribute('data-tool') });
    } catch (err) { /* analytics must never break a submit */ }
  });

  // ── tool_started: the first edit of a tool's form (2026-12-29) ─────────────
  // tool_submitted says how many finished the form; this says how many began it, so
  // "opened the form and gave up" is a number. `input` bubbles to `document` from text
  // boxes, date and time pickers and selects alike, which is what makes it hx-boost safe.
  // Once per form element: the mark is a property of the element, so a form the page
  // renders afresh (after an error, or on the way back) counts again. Only the form's
  // own data-tool is read, never the field or its value. A form submitted exactly as it
  // was served sends no start.
  // isTrusted === false is a script filling a field, not a visitor.
  document.addEventListener('input', function (e) {
    try {
      if (e.isTrusted === false) return;
      var el = e.target;
      if (el && !el.closest && el.parentElement) el = el.parentElement;  // text node
      if (!el || !el.closest) return;
      var begun = el.closest('form[data-tool]');
      if (!begun || begun.bhagyaToolStarted) return;
      begun.bhagyaToolStarted = true;
      window.Analytics.toolStarted({ tool: begun.getAttribute('data-tool') });
    } catch (err) { /* analytics must never break typing */ }
  });

  // ── language_switched: the nav language <select> (#1229, #1070 row 10) ──────
  // _lang_picker.html's <select name="lang"> carries `onchange="this.form.submit()"`.
  // HTMLFormElement.submit() does NOT raise a `submit` event (only a click on a
  // submit button or requestSubmit() does), so a `submit` listener on
  // form[action="/lang"] would never fire for the one path a visitor actually
  // uses; the observable event is the select's `change`, which bubbles to
  // `document` after the inline handler has started the navigation. Hence a
  // delegated `change` listener, not the `submit` one the issue named.
  // tests/test_analytics_share_login_lang.py pins that the template still uses
  // `.submit()` so this reasoning is rechecked if the markup changes.
  //
  // Only `to_lang` is sent, and only en|hi (LANG_CODES is the whole list): a
  // value outside it sends nothing. Beacon transport: the submit is a full page
  // navigation, which can cancel a plain gtag request. Never preventDefault or
  // stopPropagation: this observes and the form must still post.
  var LANG_CODES = ['en', 'hi'];

  document.addEventListener('change', function (e) {
    try {
      var el = e.target;
      if (el && !el.closest && el.parentElement) el = el.parentElement;  // text node
      if (!el || !el.closest || !el.closest('form[action="/lang"]')) return;
      if (el.getAttribute('name') !== 'lang') return;
      window.Analytics.languageSwitched({ to_lang: el.value });
    } catch (err) { /* analytics must never break a language switch */ }
  });

  // ── share: a visitor clicks a share control (#1229, #1070 row 11) ───────────
  // The control declares itself in markup: data-share-method (SHARE_METHODS) and
  // data-share-content (SHARE_CONTENT), set on the wa.me anchors in
  // learn_article_base / rashifal_single / _rashifal_card_content, on result.html's
  // WhatsApp controls and Cosmic Card link, and on _pdf_download_button.html when
  // its including page names a content type. Nothing is read from an href, the
  // URL or the link text -- a wa.me href carries the article title or a name.
  // One delegated click listener on `document` (hx-boost safe, no per-link
  // handler); a click on an icon inside the control bubbles to it via closest().
  // Either value missing or outside its list sends nothing. Never
  // preventDefault/stopPropagation: result.html's own handler must still run.
  var SHARE_METHODS = ['whatsapp', 'snapshot', 'pdf'];
  var SHARE_CONTENT = ['kundli', 'rashifal', 'learn'];

  function shareClickHandler(e) {
    try {
      var el = e.target;
      if (el && !el.closest && el.parentElement) el = el.parentElement;  // text node
      if (!el || !el.closest) return;
      var ctl = el.closest('[data-share-method]');
      if (!ctl) return;
      window.Analytics.share({
        method: ctl.getAttribute('data-share-method'),
        content_type: ctl.getAttribute('data-share-content')
      });
    } catch (err) { /* analytics must never break a click */ }
  }

  // The one delegated click listener: cta_click, then share. Each handler has its
  // own try/catch, so a throw in one never skips the other.
  document.addEventListener('click', function (e) {
    ctaClickHandler(e);
    shareClickHandler(e);
  });

  // ── Declared events: <div hidden data-analytics-event=... data-analytics-params=...> ──
  // Templates cannot call `Analytics.*` inline (this file is deferred, so the call
  // runs first and throws), so a template declares an event as inert markup and
  // this scan fires it. An element is stamped BEFORE it is tracked: a track() that
  // throws must not leave it unfired to be retried by every later swap, and a
  // payload that cannot be parsed must not block the next element. Nothing here
  // may throw into page code.
  //
  // Params: JSON.parse, then only string/number/boolean members are kept, so a
  // nested object or array a template slips in never reaches GA4. A malformed
  // payload fires the event WITHOUT params: the conversion still counts, and
  // nothing unparsed leaves the page.
  function fireDeclared(el) {
    try {
      el.setAttribute('data-analytics-fired', '');
      var name = el.getAttribute('data-analytics-event');
      if (!name) return;
      var params = {};
      try {
        var parsed = JSON.parse(el.getAttribute('data-analytics-params') || '{}');
        if (parsed && typeof parsed === 'object' && !Array.isArray(parsed)) {
          Object.keys(parsed).forEach(function (k) {
            var t = typeof parsed[k];
            if (t === 'string' || t === 'number' || t === 'boolean') params[k] = parsed[k];
          });
        }
      } catch (err) { params = {}; }
      track(name, params);
    } catch (err) { /* analytics must never break the page */ }
  }

  function scanDeclared() {
    try {
      var nodes = document.querySelectorAll('[data-analytics-event]:not([data-analytics-fired])');
      for (var i = 0; i < nodes.length; i++) fireDeclared(nodes[i]);
    } catch (err) { /* analytics must never break the page */ }
  }

  // A deferred script runs with readyState 'interactive', after the parser has
  // finished, so the declared elements exist already: scan now. The
  // DOMContentLoaded listener covers a script that runs earlier, and
  // htmx:afterSettle covers hx-boost swaps, which replace <body>'s children
  // without reloading this file.
  document.addEventListener('DOMContentLoaded', scanDeclared);
  document.addEventListener('htmx:afterSettle', scanDeclared);
  if (document.readyState !== 'loading') scanDeclared();

  // ── The email sign-up box and the sign-in box (2026-12-29) ────────────
  // Both are run by scripts in their own templates, which announce each step as a DOM
  // event on `document` (`bhagya:subscribe`, `bhagya:signin`) instead of calling this
  // deferred file (#1067). Every value is checked against a fixed list here and the
  // params are rebuilt, so no address, message or id can reach a provider.
  var SUBSCRIBE_TRIGGERS = ['auto', 'story', 'button'];
  var FAIL_KINDS = ['refused', 'network'];

  // A PATH: anything from the first `?` or `#` on is cut, so a caller that hands over
  // location.href or a search string still cannot put a query on the wire, and a chart
  // id is masked. Undefined for anything that is not a string.
  function cleanPath(p) {
    return typeof p === 'string' ? maskPath(p.split('?')[0].split('#')[0]) : undefined;
  }
  // The params every subscribe event shares; a missing or unlisted value is left out.
  function subscribeParams(p) {
    p = p || {};
    var out = {}, path = cleanPath(p.from_path);
    if (LANG_CODES.indexOf(p.lang) !== -1) out.lang = p.lang;
    if (path !== undefined) out.from_path = path;
    if (SUBSCRIBE_TRIGGERS.indexOf(p.trigger) !== -1) out.trigger = p.trigger;
    return out;
  }
  // Signing up and signing in are not here: their scripts already call
  // subscribeCompleted and login, from the handler that sees the answer.
  function onStep(name, steps) {
    document.addEventListener(name, function (e) {
      try {
        var d = e.detail || {};
        if (Object.prototype.hasOwnProperty.call(steps, d.step)) window.Analytics[steps[d.step]](d);
      } catch (err) { /* analytics must never break the box */ }
    });
  }
  onStep('bhagya:subscribe', { shown: 'subscribeShown', dismissed: 'subscribeDismissed', failed: 'subscribeFailed' });
  onStep('bhagya:signin', { shown: 'signinShown', failed: 'signinFailed' });

  // ── Public surface ───────────────────────────────────────────────────
  window.Analytics = {
    track: track,
    kundliGenerated:    function (p) { track('kundli_generated',     p); },
    // #1229: params rebuilt from the named fields; see subscribeParams / cleanPath.
    subscribeCompleted: function (p) { track('subscribe_completed',  subscribeParams(p)); },
    subscribeShown:     function (p) { track('subscribe_shown',      subscribeParams(p)); },
    subscribeDismissed: function (p) { track('subscribe_dismissed',  subscribeParams(p)); },
    subscribeFailed: function (p) {
      var kind = p && p.kind;
      if (FAIL_KINDS.indexOf(kind) === -1) return;
      var params = subscribeParams(p);
      params.kind = kind;
      track('subscribe_failed', params);
    },
    signinShown: function (p) {
      var path = cleanPath(p && p.from_path);
      track('signin_shown', path === undefined ? {} : { from_path: path });
    },
    signinFailed: function (p) {
      var kind = p && p.kind;
      if (FAIL_KINDS.indexOf(kind) === -1) return;
      track('signin_failed', { kind: kind });
    },
    feedbackSent:       function (p) { track('feedback_sent',        p); },

    // transport_type 'beacon': the click navigates away, and without it gtag's
    // XHR can be cancelled by the unload and the event lost. It is a
    // transport option gtag consumes on event calls, not a reported dimension.
    // Params are rebuilt from the two named fields so nothing else a caller
    // passes can reach GA4.
    ctaClick: function (p) {
      p = p || {};
      p = { from_path: maskPath(p.from_path), to_path: maskPath(p.to_path) };
      track('cta_click', {
        from_path: p.from_path,
        to_path: p.to_path,
        transport_type: 'beacon'
      });
    },

    // Params are rebuilt from the one named field, and only a value in
    // TOOL_NAMES is sent, so neither a stray attribute nor a caller can put
    // anything else on the wire.
    toolSubmitted: function (p) {
      var tool = p && p.tool;
      if (TOOL_NAMES.indexOf(tool) === -1) return;
      track('tool_submitted', { tool: tool });
    },

    toolStarted: function (p) {
      var name = p && p.tool;
      if (TOOL_NAMES.indexOf(name) !== -1) track('tool_started', { tool: name });
    },

    // #1229. transport_type 'beacon' as ctaClick: the submit that follows is a
    // full navigation. Params rebuilt from the one named field; only en|hi sent.
    languageSwitched: function (p) {
      var to = p && p.to_lang;
      if (LANG_CODES.indexOf(to) === -1) return;
      track('language_switched', { to_lang: to, transport_type: 'beacon' });
    },

    // #1229. `login` is GA4's recommended event name. method is 'google' (the only
    // sign-in there is). Beacon transport: base.html reloads the page right after.
    login: function (p) {
      var method = p && p.method;
      if (method !== 'google') return;
      track('login', { method: method, transport_type: 'beacon' });
    },

    // #1229. `share` is GA4's recommended event name. Params rebuilt from the two
    // named fields and each checked against its list, so neither a stray
    // attribute nor a caller can put anything else on the wire.
    share: function (p) {
      var method = p && p.method, content = p && p.content_type;
      if (SHARE_METHODS.indexOf(method) === -1) return;
      if (SHARE_CONTENT.indexOf(content) === -1) return;
      track('share', { method: method, content_type: content });
    },

    // Manual pageview helper, the same emitPageView the bootstrap uses for each
    // navigation (#2228). Path defaults to the current URL. No caller in src/
    // today, but tests/test_analytics_ask_location.py pins that its page_location
    // is sanitised (no `q`, no `city`), so a future caller cannot leak either.
    pageView: function (path) {
      emitPageView({ page_path: maskPath(path || location.pathname) });
    },
  };
})();
