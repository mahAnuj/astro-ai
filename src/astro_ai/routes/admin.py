"""Admin console — the owner-only dashboard and its deep-dive pages (issue #154).

Owns:
    GET /admin/feedback     every feedback entry, newest first
    GET /admin              landing dashboard: KPIs, LLM spend, community counts
    GET /admin/usage        301 to /admin (the old URL, merged 2026-08-06)
    GET /admin/activity     recent kundli / ask / matching submissions + errors
    GET /admin/readings     the lookup form for one stored natal reading (#1723)
    POST /admin/readings    that reading and its quality verdict, by birth data
    GET /admin/insights     audience-shape aggregates (issue #140)
    GET /admin/ops          agent-loop control room (issue #335)
    GET /admin/subscribers  full Rashifal-email subscriber list

Auth is declared PER ROUTE, exactly as before: five of the six carry
``dependencies=[Depends(require_admin)]`` and ``/admin/usage`` deliberately does
NOT — it is an unauthenticated permanent redirect, so old bookmarks land on the
Basic-Auth prompt at /admin rather than hitting one on the redirect itself. The
gate must therefore never be hoisted onto the router.

Moved verbatim; only the decorator prefix changed (``@app.`` → ``@router.``).
Absolute imports only.
"""

from __future__ import annotations

import asyncio
import json

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse

from astro_ai import agent_status, cache, events, feedback, ops_activity, ops_agents, ops_analytics, ops_cycle, ops_data, ops_failures, ops_kpis, ops_loop_health, ops_tabs, ops_trends, ops_workflows, subscribers, users
from astro_ai.routes.deps import _lang, _no_cdn_cache, require_admin, templates
from astro_ai.session import SUPPORTED_LANGS

router = APIRouter()


@router.get("/admin/feedback", response_class=HTMLResponse,
         dependencies=[Depends(require_admin)])
async def admin_feedback(request: Request) -> HTMLResponse:
    """List every feedback entry, most recent first. Auth-gated like /admin/usage."""
    return templates.TemplateResponse(
        request, "admin_feedback.html",
        {"lang": _lang(request), "entries": feedback.list_all()},
    )


# Exactly the types admin_dashboard.html's `_type_map` renders. `signin` and
# `natal_snapshot_verdict` are counters with no feed row: unfiltered, they fell through to the
# template's `•` branch as a raw `{}` bullet and pushed real submissions out of the 10 (#1896).
_FEED_TYPES = ("form_kundli", "form_ask", "form_matching", "error")


@router.get("/admin", response_class=HTMLResponse, dependencies=[Depends(require_admin)])
async def admin_dashboard(request: Request, days: int = 1) -> HTMLResponse:
    """Admin landing dashboard — cross-cutting metrics from every subsystem.

    Sections:
      - Headline KPIs: Kundli / Ask / Matching / Errors counts for the window
      - LLM usage: token spend, cache hit rate, per-route/model/provider (formerly its own page)
      - Community: signed-in users, Rashifal subscribers, feedback count
      - Recent activity mini-feed with links to the per-type deep-dive pages

    Deep-dive pages: /admin/activity, /admin/subscribers, /admin/feedback.

    Protected by HTTP Basic Auth (username 'admin', password from
    ADMIN_PASSWORD env var). Browser shows the standard login prompt.
    """
    from astro_ai import llm_stats
    # Persistent (GCS) usage summary — survives Cloud Run cold starts and
    # deploys, unlike the SQLite version which lives in /tmp and resets on
    # every push. We supplement with cache_entries from SQLite (that count
    # IS instance-scoped but doesn't matter across restarts).
    summary = llm_stats.usage_summary(days=days)
    try:
        sqlite_summary = cache.usage_summary(days=days)
        summary["cache_entries"] = sqlite_summary.get("cache_entries", 0)
    except Exception:  # noqa: BLE001
        pass
    # Community counts. Users = Google sign-in persisted; subscribers = daily
    # Rashifal email opt-in; feedback = feedback widget submissions.
    user_count = users.count()
    subscriber_count = subscribers.count()
    feedback_count = feedback.count()
    # Per-model / per-route LLM call breakdown for the same window.
    llm_stats_summary = llm_stats.range_summary(days=days)
    # Event counts per type (form_kundli / form_ask / form_matching / error) —
    # backs the four headline KPI cards.
    event_totals = events.counts_by_type(days=days)
    # Recent-activity mini-feed: last N events of the types the template can render, newest first.
    recent_events = events.recent(types=_FEED_TYPES, days=days, limit=10)
    recent_errors = events.recent(types=["error"], days=days, limit=3)
    return templates.TemplateResponse(
        request, "admin_dashboard.html",
        {
            "lang": _lang(request),
            "summary": summary,
            "days": days,
            "user_count": user_count,
            "subscriber_count": subscriber_count,
            "feedback_count": feedback_count,
            "llm_stats": llm_stats_summary,
            "event_totals": event_totals,
            "recent_events": recent_events,
            "recent_errors": recent_errors,
        },
    )


@router.get("/admin/usage", include_in_schema=False)
async def admin_usage_redirect(days: int = 1) -> RedirectResponse:
    """Old URL — /admin/usage merged into the main /admin dashboard on
    2026-08-06. Permanent redirect so bookmarks and any linked-to URLs
    continue to work."""
    return RedirectResponse(f"/admin?days={days}", status_code=301)


@router.get("/admin/activity", response_class=HTMLResponse, dependencies=[Depends(require_admin)])
async def admin_activity(request: Request, days: int = 7, limit: int = 200) -> HTMLResponse:
    """Recent form submissions, Ask questions, and errors — auth-gated.

    Query params: days=1|7|30, limit=100|200|500.
    """
    kundlis = events.recent(types=["form_kundli"], days=days, limit=limit)
    matches = events.recent(types=["form_matching"], days=days, limit=limit)
    asks = events.recent(types=["form_ask"], days=days, limit=limit)
    errs = events.recent(types=["error"], days=days, limit=limit)
    totals = events.counts_by_type(days=days)
    return templates.TemplateResponse(
        request, "admin_activity.html",
        {
            "lang": _lang(request),
            "days": days, "limit": limit,
            "kundlis": kundlis, "matches": matches, "asks": asks, "errors": errs,
            "totals": totals,
        },
    )


# Fixed strings only: nothing the admin typed is ever echoed back (#1723).
_READINGS_BAD_INPUT = ("Birth date, birth time and birth place are required, the language must be "
                       "English or Hindi, and no field may be longer than 200 characters.")
_READINGS_NOT_FOUND = (
    "No stored reading under this key. Three causes look the same from here: the data was typed "
    "differently (the name is part of the key), the reading was generated under an earlier prompt "
    "version, or the bucket could not be reached (a read failure and an absent blob both come back "
    "empty).")


def _readings_page(request: Request, status: int = 200, *, result=None, error: str = "",
                   notice: str = "") -> HTMLResponse:
    """One response shape for every outcome of /admin/readings: private, no-store."""
    return _no_cdn_cache(templates.TemplateResponse(
        request, "admin_readings.html",
        {"lang": _lang(request), "result": result, "error": error, "notice": notice},
        status_code=status,
    ))


@router.get("/admin/readings", response_class=HTMLResponse, dependencies=[Depends(require_admin)])
async def admin_readings_form(request: Request) -> HTMLResponse:
    """The lookup form. Takes no query string: birth data in a URL would land in
    the access log, browser history and Referer, so the lookup is a POST."""
    return _readings_page(request)


@router.post("/admin/readings", response_class=HTMLResponse, dependencies=[Depends(require_admin)])
async def admin_readings(
    request: Request,
    name: str = Form(default=""),
    birth_date: str = Form(default=""),
    birth_time: str = Form(default=""),
    birth_place: str = Form(default=""),
    lang: str = Form(default=""),
) -> HTMLResponse:
    """One stored natal reading and its quality verdict, found by birth data (#1723).

    The admin types the birth data and name; the blob path is rebuilt with the
    SAME helper `/kundli` writes it with, so the two cannot drift. There is no
    chart-to-blob index and none can exist (`identity_key` is a keyed HMAC and
    `storage.py` cannot list), so the data has to be typed. Read-only and free: one
    GCS GET, no LLM call, no write, and no field, key or text is logged. Calls
    `storage.get` directly, never `_durable_get`, whose miss memo would make the
    live instance skip the bucket for a key this probe had just asked about.

    The verdict is the CURRENT rules applied to the stored text; `/kundli`'s `q_*`
    keys were computed with the rules at generation time.
    """
    from astro_ai import storage
    from astro_ai.identity import identity_key, short_key
    from astro_ai.llm import BirthDetails, parse_sectioned_reading
    from astro_ai.reading_quality import EXPECTED_SECTIONS, banned_by_kind, check_natal_reading
    from astro_ai.routes.kundli import _natal_cache_keys

    fields = (name, birth_date, birth_time, birth_place, lang)
    if (lang not in SUPPORTED_LANGS
            or not (birth_date.strip() and birth_time.strip() and birth_place.strip())
            or any(len(f) > 200 for f in fields)):
        return _readings_page(request, 400, error=_READINGS_BAD_INPUT)

    # Built exactly as `POST /reading` builds it (strip name and place, date/time raw).
    details = BirthDetails(name=name.strip(), birth_date=birth_date,
                           birth_time=birth_time, birth_place=birth_place.strip())
    key = _natal_cache_keys(details, lang=lang)[1]
    text = await asyncio.to_thread(storage.get, key)
    if not text or not text.strip():
        return _readings_page(request, notice=_READINGS_NOT_FOUND)

    parts = parse_sectioned_reading(text)
    verdict = check_natal_reading(text, n_sections=len(parts), name=details.name, lang=lang)
    kinds = sorted(banned_by_kind(verdict).items(), key=lambda kv: (-kv[1], kv[0]))
    terms = list(dict.fromkeys((h["kind"], h["term"]) for h in verdict["banned"]))[:50]
    return _readings_page(request, result={
        "lang_code": lang,
        # Hindi: the banned terms are Latin words, so a Hindi verdict is "not rated".
        "rated": lang == "en",
        "ok": verdict["ok"],
        "sections": verdict["sections"],
        "expected": EXPECTED_SECTIONS,
        "words": verdict["words"],
        "kinds": kinds,
        "terms": terms,
        "parts": parts,
        "key8": short_key(identity_key(
            details.name, details.birth_date, details.birth_time, details.birth_place)),
    })


@router.get("/admin/insights", response_class=HTMLResponse, dependencies=[Depends(require_admin)])
async def admin_insights(request: Request, days: int = 30,
                         refresh: int = 0) -> HTMLResponse:
    """Audience-shape aggregates — who's actually using the site.

    Runs `profiling.audience_summary(days)`, which reads from the existing
    GCS events log (no new collection). Cached per-day at the profiling
    layer, so repeated loads within an hour are cheap. `?refresh=1` forces
    a re-aggregate — useful right after new features change the substrate.

    See GitHub issue #140 for the dimension list and roadmap (Phase 1
    covers cheap dims; rashi + intent-NLP land in later phases).
    """
    from astro_ai import profiling
    summary = profiling.audience_summary(days=days, force_refresh=bool(refresh))
    return templates.TemplateResponse(
        request, "admin_insights.html",
        {"lang": _lang(request), "days": days, "summary": summary},
    )


@router.get("/admin/ops", response_class=HTMLResponse,
            dependencies=[Depends(require_admin)])
async def admin_ops(request: Request, window: str = "", day: str = "", tab: str = "", activity: str = "", wf: str = "", grp: str = "", sub: str = "") -> HTMLResponse:
    """The agent team's control room — what the loop did, costs, and the backlog.

    Mostly the committed `measurements/*.json` files via `ops_data`, which
    returns None per file on failure rather than raising, so a missing file
    blanks one panel and the footer names it.

    THREE THINGS ARE FETCHED LIVE, and the page says so on each: the open
    backlog (#353) and the "shipped today" / "failed today" tiles. The old
    rule here was "nothing calls the GitHub API at request time", on the
    grounds that Cloud Run's egress IP is shared and an unauthenticated call
    starts failing at 60/hour invisibly. That reasoning still holds and is why
    every live path falls back to the snapshot and labels itself — but
    "invisible" was the thing to fix, not "live". A committed file cannot
    answer "what happened today" at all: on 2026-10-18 the three today tiles
    read 0/0/0 from a file written on the 15th, while five loop runs had
    failed. See `ops_today` for the measurement and the budget.

    The same snapshot is serialised into the page as JSON so the drill-downs
    filter data already rendered — a drill-down cannot disagree with the
    headline it was opened from.

    `?activity=` picks the Recent activity chip on Overview (All, Agents, Workflows,
    Issues); an unknown value shows All. `?wf=` does the same for the Workflows tab's
    All / Active / Paused chips, and `?grp=` for the Agents tab's group chips. `?sub=` picks the
    Analytics tab's sub-tab (Overview, Impact, Cost & Usage); an unknown value shows Overview.
    """
    # `window` is the Token budget / App health span in days. Validated inside
    # `snapshot`, against an explicit set: an unknown value falls back to the
    # default rather than being clamped, because a clamped 3650 would render
    # 30 days of data under a heading claiming ten years.
    # A STRING, parsed here, not an `int` parameter. Declaring it `int` makes
    # FastAPI answer `?window=abc` with a 422 validation page -- a mistyped URL
    # would take the whole control room down instead of showing the default
    # window. The page degrades; it does not argue.
    try:
        days = int(window)
    except ValueError:
        days = 0
    # OFF THE EVENT LOOP. `snapshot()` is synchronous and now makes up to three
    # blocking `urllib` calls at OPS_HTTP_TIMEOUT (4s) each -- awaited inline in
    # a coroutine that is 12s of a single-process app serving nobody, not 12s of
    # this request. #353 introduced the pattern with one call; this page has
    # three, so it is moved rather than documented.
    # `day` is a string for the same reason: ops_data.pick_day refuses a bad
    # value and the page shows the window instead of a 422.
    ops = await asyncio.to_thread(ops_data.snapshot, app_days=days, app_day=day)
    # The "Agents right now" cards: 3 GitHub reads per CACHE_TTL, never raises.
    agents_now = await asyncio.to_thread(agent_status.snapshot)
    # `tab` is a string for the same reason `window` is: an unknown value shows
    # Overview rather than a 422 (#1133). Membership-tested, never echoed; the
    # rail links are built from `ops`, which `snapshot()` already validated.
    tab = ops_tabs.pick_tab(tab)
    L, I = ops["loop"], ops["issues"]
    full = {
        "repo": "mahAnuj/astro-ai",
        "cycles": L["rows"],
        "issues": I["rows"],
        "today_shipped": L["today_shipped"],
        "today_failed": L["today_failed"],
        # Which SHAPE the two lists above carry: live rows are PRs and runs,
        # the fallback rows are attributed cycles. The drill-down renderer
        # picks its template from this rather than sniffing the first row.
        "today_live": L.get("today_live", False),
        # The backlog has its own live flag (#353) and its own failure mode,
        # so "Filed today" cannot borrow the delivery one.
        "filed_live": I.get("live", False),
        "filed_today": I["filed_today"],
        "by_priority": I.get("by_priority", {}),
        "by_area": I.get("by_area", {}),
        "by_type": I.get("by_type", {}),
    }
    # The two "today" tiles link a row to its Cycle Detail page (#1133 slice 3a). COPIES,
    # because the live rows come from a shared in-process cache; a row with no cycle page
    # (a workflow run that is not agent-work) gets no `cycle` key and so no link.
    full["today_shipped"] = ops_cycle.annotate(full["today_shipped"], L["rows"], "shipped")
    full["today_failed"] = ops_cycle.annotate(full["today_failed"], L["rows"], "failed")
    # The KPI cards (#1133 slice 2a) are Overview's alone, so the other six tabs
    # do not pay for computing them. `build` never raises and reads nothing new.
    # `tab_links` is built once: the rail uses it and so do the trend rows' links,
    # so no raw query value reaches an href through either.
    tab_links = ops_tabs.tab_links(tab, ops["app_days"], ops["app"]["day"])
    kpis = trends = loop_health = recent = None
    tabs_health = ops_tabs.health(ops["alerts"], ops["reds"], ops["missing"])
    if tab == "overview":
        kpis = ops_kpis.build(ops)
        full["kpi_rows"] = kpis["rows"]
        # PRs-shipped bars and Key metrics (#1133 slice 2b): derived from `ops`
        # and `kpis`, so 0 new reads.
        trends = ops_trends.build(ops, kpis, tab_links)
        # The loop ring, Agent health and System health (#1133 slice 2c): `ops`,
        # the cards already fetched above and the rail's health block, so 0 reads.
        loop_health = ops_loop_health.build(ops, agents_now, tabs_health, tab_links)
        # Recent activity (#1133 slice 2d): the same `ops`, 0 new reads. `activity` is a
        # string for the `tab` reason: membership-tested in pick_filter, never echoed.
        recent = ops_activity.build(ops, tab_links, ops_activity.pick_filter(activity))
    # The Workflows tab's donut, table and Deployments (#1133 slice 4b) are that tab's alone.
    # `workflow-runs.json` is read HERE, not in `snapshot()`: that runs for all seven tabs, so a
    # cold container would pay an extra raw-CDN GET per 300 s on tabs that never show it. Both
    # reads are `_fetch` (disk, then the CDN; 300 s cache; `loop.json` is already warm from the
    # snapshot), off the event loop for the same reason `snapshot` is. 0 GitHub API calls.
    workflows = None
    if tab == "workflows":
        runs_doc = await asyncio.to_thread(ops_data._fetch, "workflow-runs.json")
        loop_doc = await asyncio.to_thread(ops_data._fetch, "loop.json")
        workflows = ops_workflows.build(ops, runs_doc, loop_doc, flt=ops_workflows.pick_filter(wf))
    # The Agents tab's roster and per-loop scorecards (#1133 slice 5) are that tab's alone, read
    # the same way and for the same reason as the Workflows tab's: `loop.json` is the RAW doc (the
    # snapshot's copy has the verify_/merge_ keys stripped) and `lessons.json` is read here, never
    # in `snapshot()`, which runs for all seven tabs. `grp` is a string that `build` membership-
    # tests against the groups present and never echoes. 0 GitHub API calls, 0 LLM tokens.
    agents_tab = None
    if tab == "agents":
        loop_doc = await asyncio.to_thread(ops_data._fetch, "loop.json")
        lessons_doc = await asyncio.to_thread(ops_data._fetch, "lessons.json")
        agents_tab = ops_agents.build(ops, agents_now, loop_doc, lessons_doc, grp=grp)
    # The Monitoring tab's failure intelligence (#1133 slice 6) is that tab's alone, read the same
    # way and for the same reason as the two tabs above: three files through `_fetch` (disk, then
    # the CDN; 300 s cache), never in `snapshot()`, which runs for all seven tabs. `ops["app"]` is
    # the App health dict `snapshot()` already holds, so its numbers follow `?window=` / `?day=`.
    # 0 GitHub API calls, 0 GCS reads beyond `snapshot()`'s own, 0 LLM tokens.
    failures = None
    if tab == "monitoring":
        lessons_doc = await asyncio.to_thread(ops_data._fetch, "lessons.json")
        gate_doc = await asyncio.to_thread(ops_data._fetch, "gate_failures.json")
        runs_doc = await asyncio.to_thread(ops_data._fetch, "workflow-runs.json")
        failures = ops_failures.build(ops, lessons_doc, gate_doc, runs_doc)
    # The Analytics tab's sub-tabs (#1133 slice 7a). `sub` is a string for the `tab` reason and is
    # membership-tested, never echoed. `lessons.json` is read ONLY on the Impact sub-tab, through
    # `_fetch` (300 s cache) and off the event loop, never in `snapshot()`, which runs for all seven
    # tabs; the Overview sub-tab is built from `ops` alone. Slice 7b: the Cost & Usage sub-tab
    # reads `claude_usage.json` (its readings list; the headline is `ops["claude"]`) and
    # `llm-usage.json` the same way, on that sub-tab only. 0 GitHub API calls, 0 LLM tokens.
    a_sub = ops_analytics.pick_sub(sub)
    analytics = None
    if tab == "analytics":
        impact_doc = claude_doc = llm_doc = None
        if a_sub == "impact":
            impact_doc = await asyncio.to_thread(ops_data._fetch, "lessons.json")
        elif a_sub == "cost":
            claude_doc = await asyncio.to_thread(ops_data._fetch, "claude_usage.json")
            llm_doc = await asyncio.to_thread(ops_data._fetch, "llm-usage.json")
        analytics = ops_analytics.build(ops, tab_links, a_sub, impact_doc,
                                        claude_doc=claude_doc, llm_doc=llm_doc)
    # Each tab ships only what its own drill-downs read (#1133): the whole blob
    # was 438,553 B on every tab. ops_tabs.BLOB_KEYS is the table.
    client = ops_tabs.blob_for(tab, full)
    return templates.TemplateResponse(
        request, "admin_ops.html",
        {
            "lang": _lang(request),
            "ops": ops,
            "agents_now": agents_now,
            "tab": tab,
            "tab_label": ops_tabs.tab_label(tab),
            "kpis": kpis,
            "trends": trends,
            "loop_health": loop_health,
            "activity": recent,
            "workflows": workflows,
            "agents_tab": agents_tab,
            "failures": failures,
            "analytics": analytics,
            "a_sub": a_sub,
            "tab_links": tab_links,
            "tabs_health": tabs_health,
            # </script> inside a JSON string would end the block early.
            "ops_json": json.dumps(client).replace("</", "<\\/"),
        },
    )


@router.get("/admin/ops/cycle/{run_id}", response_class=HTMLResponse,
            dependencies=[Depends(require_admin)])
async def admin_ops_cycle(request: Request, run_id: str) -> HTMLResponse:
    """One loop cycle, as the committed files record it (#1133 slice 3a).

    Reads `loop.json` and `lessons.json` through `ops_data._fetch` and NOTHING else: not
    `snapshot()` (up to three live GitHub reads on a cache miss), not `agent_status`, not
    `ops_today`. So the page makes 0 GitHub API calls at request time and `_fetch`'s 300 s
    cache serves it.

    `run_id` is a STRING, parsed by `ops_cycle.parse_run_id`: declaring it `int` makes
    FastAPI answer `/abc` with a 422 page, and the house rule is to degrade, never argue.
    Auth is the dependency, so it runs before the id is looked at and an unauthenticated
    probe cannot learn whether a run exists. A malformed id and an unknown id are both 404
    (the global handler's page), and nothing from the URL is echoed.

    An UNREADABLE `loop.json` is HTTP 200 with a short "unavailable" page, never a 503:
    `http_errors` books every 5xx per route for the weekly production measurement, and a
    raw.githubusercontent blip would count as a server error on an admin page. 404 means
    "read fine, not there".
    """
    run = ops_cycle.parse_run_id(run_id)
    if run is None:
        raise HTTPException(status_code=404)
    # Off the event loop: `_fetch` is blocking urllib at a 4 s timeout.
    doc = await asyncio.to_thread(ops_data._fetch, "loop.json")
    lessons = await asyncio.to_thread(ops_data._fetch, "lessons.json")
    cycle = ops_cycle.build(run, doc, lessons)
    if cycle["state"] == "notfound":
        raise HTTPException(status_code=404)
    return templates.TemplateResponse(request, "admin_ops_cycle.html", {"cycle": cycle})


@router.get("/admin/subscribers", response_class=HTMLResponse, dependencies=[Depends(require_admin)])
async def admin_subscribers(request: Request) -> HTMLResponse:
    """Full Rashifal-email subscriber list — auth-gated."""
    subs = subscribers.list_subscribers()
    # Newest first — subscribers.list_subscribers order is insertion order.
    subs_sorted = sorted(subs, key=lambda s: s.get("subscribed_at", ""), reverse=True)
    return templates.TemplateResponse(
        request, "admin_subscribers.html",
        {
            "lang": _lang(request),
            "subscribers": subs_sorted,
            "total": len(subs_sorted),
        },
    )
