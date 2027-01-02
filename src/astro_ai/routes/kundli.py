"""Janma Kundli — the natal reading, its share snapshots and the email-it route.

Issue #154. Owns:
    POST /reading               form submit → save chart → 303 to GET /kundli
    GET  /reading               safety net for stale GETs → 303 to /kundli
    GET  /natal                 legacy URL → 301 to /kundli
    GET  /kundli                the reading (or the SEO landing page when no
                                chart is saved)
    POST /email/kundli-reading  email the signed-in user their saved reading
    POST /kundli/snapshot       create a public, 30-day share link
    GET  /r/{short_id}          public read-only render of a share snapshot

plus the shared ``_render_natal_for`` renderer and the two in-process
rate-limit dicts (``_EMAIL_KUNDLI_LAST_SENT``, ``_SNAPSHOT_CREATED_TODAY``)
that the email and snapshot routes own.

Moved verbatim from ``main.py``; only the decorator prefix changed
(``@app.`` → ``@router.``). Absolute imports only — nothing here may import
``astro_ai.main``.
"""

from __future__ import annotations

import logging
import os
import time
from datetime import date

from fastapi import APIRouter, Form, Request, Response
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse

from astro_ai import cache, email_sender, events, notify, probe, reading_guard, snapshots, storage, users
from astro_ai.identity import identity_key, short_key
from astro_ai.profiling import NATAL_SNAPSHOT_EVENT, coarse_profile
from astro_ai import providers as llm_providers
from astro_ai import chart_view
from astro_ai.chart import (
    ChartError,
    compute_bhagya_score,
    compute_chart,
    compute_dasha_state,
    dasha_timeline,
    compute_dashamsa_chart,
    compute_life_chapters,
    compute_manglik_details,
    compute_navamsha_chart,
    compute_sade_sati_details,
    compute_vedic_flags,
    compute_yogas,
    symbol_for_rashi_label,
)
from astro_ai.llm import BirthDetails, generate_reading, parse_natal_reading, parse_sectioned_reading
from astro_ai.i18n import translate as t
from astro_ai.providers import AllProvidersExhausted, RequestTooLarge
from astro_ai.reading_quality import banned_by_kind, check_natal_reading
from astro_ai.routes.deps import (
    clip_name,
    clip_place,
    PROMPT_PATH,
    _ask_cta_ctx,
    _lang,
    _no_cdn_cache,
    _save_collection_synced,
    _site_url,
    templates,
)
from astro_ai.routes.llm_support import _cached, _fire_error_alert
from astro_ai.session import (
    MAX_CHARTS,
    SUPPORTED_LANGS,
    clear_event_flag,
    event_flag_present,
    load_collection,
    load_user,
    set_event_flag,
)

log = logging.getLogger(__name__)

router = APIRouter()


def _natal_cache_keys(details: BirthDetails, *, lang: str) -> tuple[str, str]:
    """`(cache_key, durable_key)` for a natal reading: the SQLite key and the GCS
    blob path, built together so the two tiers can never disagree about what a
    given reading is.

    One helper for the render path and the snapshot path because a divergence
    would be silent: the snapshot would simply regenerate a reading the render
    path had already paid for -- or, worse after #818, serve one generated for a
    different name. It used to be two restated key strings plus a durable-path helper.

    The NAME is a key segment (#818). The prompt sends `Name: ...` and the model
    may address the seeker by it, but `fingerprint_chart` hashes birth data only,
    so one visitor's reading used to be served to anyone with the same date, time
    and place -- from a GCS blob that never expires. A key that omitted the name
    still hit, silently, which is why nothing flagged it.

    Path-shaped for a human reading the bucket in the console; nothing ever
    lists it (`storage.py` has no prefix listing) so the shape is cosmetic.
    """
    chart_fp = cache.fingerprint_chart(details.birth_date, details.birth_time, details.birth_place)
    name_fp = cache.fingerprint_name(details.name)
    prompt_fp = cache.fingerprint_prompt(PROMPT_PATH)
    return (
        f"natal:{chart_fp}:n={name_fp}:{lang}:{prompt_fp}",
        f"llm/natal/{lang}/{prompt_fp}/{chart_fp}.{name_fp}.txt",
    )


def _natal_verdict_keys(text: str, *, n_sections: int, name: str, lang: str,
                        manglik: bool) -> dict:
    """The `q_*` keys of a deterministic verdict on a freshly generated natal
    reading (#327), logged as a side effect; `{}` when the checker raises.

    One helper for the render path and the snapshot path (#967) so the two can
    never disagree about what a verdict is. It stays HERE, not in
    `reading_quality.py`: the tests patch `kundli_routes.check_natal_reading`, and
    moving the call would turn those patches into no-ops that go green for the
    wrong reason. `n_sections` is passed in so the reading is parsed once.

    Counts and kind names only: the matched terms go to the log, the seeker's
    prose and name go nowhere. A checker that raises costs the keys, not the page.
    """
    try:
        _verdict = check_natal_reading(text, n_sections=n_sections, name=name, lang=lang)
        _q = {
            "q_ok": _verdict["ok"], "q_sections": _verdict["sections"],
            "q_banned": banned_by_kind(_verdict), "q_words": _verdict["words"],
            "q_manglik": manglik,
        }
        log.log(
            logging.INFO if _verdict["ok"] else logging.WARNING,
            "natal verdict ok=%s sections=%s words=%s lang=%s banned=%s",
            _verdict["ok"], _verdict["sections"], _verdict["words"], lang,
            sorted({f"{h['kind']}:{h['term']}" for h in _verdict["banned"]}),
        )
        return _q
    except Exception as err:  # noqa: BLE001 — a measurement never breaks the page
        log.warning("natal verdict failed: %s", type(err).__name__)
        return {}


def natal_blob_keys(details: BirthDetails) -> list[str]:
    """Every durable natal blob path this chart can have been written under for
    the CURRENT prompt: one per supported language (#1105).

    Derived from `_natal_cache_keys`, never restated, so erasure cannot drift from
    the key the render path writes. Blobs under an older prompt token are not
    reachable: the token is part of the path and `storage.py` cannot list.
    """
    return [_natal_cache_keys(details, lang=lang)[1] for lang in sorted(SUPPORTED_LANGS)]


def natal_sqlite_keys(details: BirthDetails) -> list[str]:
    """The per-instance SQLite rows holding the same readings as `natal_blob_keys`
    (#1293), derived from the same `_natal_cache_keys` call for the same reason."""
    return [_natal_cache_keys(details, lang=lang)[0] for lang in sorted(SUPPORTED_LANGS)]


def erase_natal_blobs(charts) -> bool:
    """Delete the natal reading blobs for `charts` (SavedChart-like). True only if
    every delete confirmed -- an absent blob counts, a failure does not (#1105).

    Keeps going after a failure so one bad key does not shield the others. Logs no
    key: it embeds hashes of birth data and the seeker's name.

    Blocking (up to 40 sequential GCS deletes: 2 chart lists x MAX_CHARTS=10 x 2
    languages, see `/account/delete`): async callers run it in a threadpool (#1293). The SQLite rows go LAST and always (`finally`): evicting first would let
    a concurrent view re-warm the row from the blob still in the bucket
    (`_cached` backfills SQLite after a durable hit). This clears only the instance
    that serves the delete; other instances keep their rows (cache.py docstring).
    """
    keys = {k for c in charts for k in natal_blob_keys(c.to_birth_details())}
    sqlite_keys = {k for c in charts for k in natal_sqlite_keys(c.to_birth_details())}
    try:
        results = [storage.delete(k) for k in sorted(keys)]
    finally:
        try:
            cache.delete_many(sorted(sqlite_keys))
        except Exception:  # noqa: BLE001 - a cache error must not change the verdict
            log.warning("erase_natal_blobs: could not evict the SQLite cache rows")
    return all(results)


# ChartError.kind -> the Hindi sentence for it (i18n.py). Written out, not assembled, so tests/test_i18n_symmetry.py sees each.
_CHART_ERROR_KEYS = {
    "place": "error_chart_place",
    "lookup": "error_chart_lookup",
    "timezone": "error_chart_timezone",
    "datetime": "error_chart_datetime",
}


def chart_error_message(err: ChartError, lang: str) -> str:
    """Why a birth form could not be computed, in the reader's language. Also used by /matching.

    English keeps the exception's own text. A Hindi reader gets the same thing in Hindi by `err.kind`; an error with no kind
    keeps the English text, which says more than a general Hindi sentence would.
    """
    if lang == "hi" and err.kind in _CHART_ERROR_KEYS:
        return t(lang, _CHART_ERROR_KEYS[err.kind], place=err.place)
    return str(err)


def _chart_error_context(err: ChartError, lang: str) -> dict:
    """error.html's context for a birth form that could not be computed, in the reader's language."""
    return {"lang": lang, "title": t(lang, "error_chart"), "message": chart_error_message(err, lang)}


@router.post("/reading")
async def reading(
    request: Request,
    name: str = Form(default=""),
    birth_date: str = Form(...),
    birth_time: str = Form(...),
    birth_place: str = Form(...),
) -> Response:
    """Form submission → save chart to cookie → 303 redirect to GET /kundli.

    Post-Redirect-Get pattern. The actual reading renders at GET /kundli,
    not here. Benefits:
      - Browser URL bar shows `/kundli` after submission (bookmarkable,
        matches the term users actually search for).
      - Refreshing the result page doesn't re-submit the form.
      - The lang picker's `next` field captures `/kundli` (a valid GET
        route) instead of `/reading` (POST only — which used to return
        a JSON 405 when the lang form tried to redirect back to it).
      - Back button works correctly.
    """
    name, birth_place = clip_name(name), clip_place(birth_place)
    details = BirthDetails(
        name=name.strip(),
        birth_date=birth_date,
        birth_time=birth_time,
        birth_place=birth_place.strip(),
    )
    # Validate chart math + geocoding up-front so the user sees birth-date
    # / city errors immediately instead of after a redirect dance.
    try:
        compute_chart(details.birth_date, details.birth_time, details.birth_place)
    except ChartError as err:
        _fire_error_alert(request, err, "chart:reading_form")
        # Opt-in for error.html's tool_error marker: fixed words, never the message.
        return templates.TemplateResponse(
            request,
            "error.html",
            {**_chart_error_context(err, _lang(request)),
             "tool_error_tool": "kundli", "tool_error_kind": "validation"},
            status_code=400,
        )
    # Cap check before saving so we don't accept a chart we can't store.
    try:
        collection = load_collection(request).add(details)
    except ValueError as err:
        lang = _lang(request)
        return templates.TemplateResponse(
            request,
            "error.html",
            {"lang": lang, "title": t(lang, "error_chart_limit_title"),
             "message": t(lang, "error_chart_limit", n=MAX_CHARTS) if lang == "hi" else str(err),
             "tool_error_tool": "kundli", "tool_error_kind": "limit"},
            status_code=400,
        )
    response = RedirectResponse("/kundli", status_code=303)
    _save_collection_synced(response, collection, request)
    # #1068: kundli_generated counts THIS completion, not every render of
    # result.html. Set last, after the collection write (see session.set_event_flag).
    set_event_flag(request, response, "kundli_generated")
    # notify.kundli_generated fires from _render_natal_for after the LLM
    # succeeds — that way the notification includes the model that actually
    # served the request. Firing here would fire on form submit, before the
    # LLM even runs (redirect target renders it).
    return response


@router.get("/reading")
async def reading_get() -> RedirectResponse:
    """Safety net for any stale GET to /reading (bookmarks, lang next=, etc.)."""
    return RedirectResponse("/kundli", status_code=303)


@router.get("/natal", include_in_schema=False)
async def natal_legacy_redirect() -> RedirectResponse:
    """Old URL — kept so existing bookmarks, SEO indexes, and any cached
    SW responses still work. Permanent redirect to the renamed canonical
    /kundli route."""
    return RedirectResponse("/kundli", status_code=301)


@router.get("/kundli", response_class=HTMLResponse)
async def kundli(request: Request) -> HTMLResponse:
    """Render the Janma Kundli reading for the currently active saved chart.

    When no chart is saved (typical for Googlebot + first-time visitors)
    we render an SEO landing page with the birth-details form inline instead
    of redirecting to home. Before this change (SEO audit #123) Googlebot
    was 303-redirected to '/' with a canonical pointing at '/', so /kundli
    had no indexable page of its own — competitors' /kundli URLs sat on
    2,000-word explainers while ours was invisible in search.
    """
    saved = load_collection(request).active
    if saved is None:
        return templates.TemplateResponse(
            request, "kundli_landing.html",
            {"lang": _lang(request)},
        )
    return await _render_natal_for(request, saved.to_birth_details(), chart_id=saved.id)


def _natal_reading_unavailable(err: Exception, lang: str) -> dict:
    """The notice shown in place of the written reading when generation fails.

    Three outcomes, mirroring `_llm_error_friendly` so the distinction between a
    transient quota window and a structural 413 survives to the page: only the
    first two invite a retry, because re-requesting a too-large chart builds the
    same request.
    """
    if isinstance(err, RequestTooLarge):
        return {"title": t(lang, "natal_unavailable_title"),
                "message": t(lang, "natal_unavailable_msg_large"), "retry": False}
    if isinstance(err, AllProvidersExhausted):
        return {"title": t(lang, "natal_unavailable_title"),
                "message": t(lang, "natal_unavailable_msg_busy"), "retry": True}
    return {"title": t(lang, "natal_unavailable_title"),
            "message": t(lang, "natal_unavailable_msg_error"), "retry": True}


def _natal_sections(text: str, in_sade_sati: bool) -> list[tuple[str, str]]:
    """A natal reading as (title, body) pairs, without a Sade Sati the chart is not in (reading_guard).

    Done on the way to the reader and not in the prompt: a natal reading is saved for good, so this corrects the ones already
    written, and a change to natal.txt would have every one of them written again.
    """
    return parse_natal_reading(text if in_sade_sati else reading_guard.without_sade_sati(text, "natal"))


async def _render_natal_for(request: Request, details: BirthDetails,
                            chart_id: str = "") -> HTMLResponse:
    """Shared natal-reading renderer used by both GET /natal and POST /reading."""
    try:
        chart = compute_chart(details.birth_date, details.birth_time, details.birth_place)
    except ChartError as err:
        _fire_error_alert(request, err, "chart:natal_render")
        return templates.TemplateResponse(
            request,
            "error.html",
            _chart_error_context(err, _lang(request)),
            status_code=400,
        )
    if not os.environ.get("OPENAI_API_KEY"):
        return templates.TemplateResponse(
            request,
            "error.html",
            {
                "title": "API key not configured",
                "message": (
                    "The server can't reach the LLM because OPENAI_API_KEY isn't set. "
                    "Add it to .env and reload."
                ),
            },
            status_code=503,
        )
    flags = compute_vedic_flags(chart)
    life_chapters = compute_life_chapters(chart)
    dasha_state = compute_dasha_state(chart)
    lang = _lang(request)
    cache_key, durable_key = _natal_cache_keys(details, lang=lang)
    # Whether this render counts as a fresh generation (worth notifying
    # about) or a re-view of an already-generated reading (silent — the user
    # is refreshing or navigating back to their chart).
    #
    # This used to be a `cache.get(cache_key) is not None` probe before the
    # call. That answered "is it in SQLITE", which stopped being the same
    # question once `_cached` grew a durable GCS tier: a reading restored from
    # the bucket after a cold start is a re-view, but the SQLite probe would
    # have called it fresh and sent a duplicate Telegram ping plus a phantom
    # `form_kundli` event — exactly the defect the guard below was added to
    # fix. Recording whether `call_fn` actually ran answers the real question
    # at any number of tiers, and costs one fewer cache lookup. Do NOT
    # reintroduce a pre-check that reads the durable tier: that would put a
    # cross-continent round-trip on the hot path (#144).
    _generated = {"fired": False, "secs": None}

    def _generate() -> str:
        _generated["fired"] = True
        started = time.monotonic()
        try:
            return generate_reading(
                details, chart=chart, flags=flags, life_chapters=life_chapters,
                prompt_path=PROMPT_PATH, lang=lang, dasha_state=dasha_state,
            )
        finally:
            _generated["secs"] = time.monotonic() - started

    # #1088: the chart, dasha, doshas and yogas below are all computed above and
    # need no LLM. When generation fails, the page still renders them with an
    # honest notice where the written reading would sit, instead of withholding
    # a finished chart behind an error page. `_cached` raised, so nothing was
    # stored and the next GET /kundli retries generation.
    reading_unavailable = None
    try:
        reading_text = _cached(
            cache_key, route="natal", lang=lang, ttl_days=None,
            call_fn=_generate,
            durable_key=durable_key,
        )
    except Exception as err:
        log.exception("natal LLM generation failed")
        _fire_error_alert(request, err, "natal")
        reading_text = ""
        reading_unavailable = _natal_reading_unavailable(err, lang)
    # A failed generation is neither a fresh reading nor a re-view: it must not
    # fire the owner alert or the `form_kundli` event, and there is no text to
    # check or to save to the seeker's history.
    was_cached = not _generated["fired"] or reading_unavailable is not None
    sade_sati = compute_sade_sati_details(chart)
    sections = _natal_sections(reading_text, sade_sati.is_active) if reading_text else []
    # One DashaState for both template variables — the strip and the
    # active-pair detail line must agree, and passing the same object is how
    # that is guaranteed rather than hoped for.
    #
    # This IS a second call in this function (there is already a `dasha_state`
    # for the prompt), and deliberately so: the two live in different branches
    # and tying them together would couple the render path to the LLM path for
    # no gain. Measured 2026-09-04: compute_dasha_state is 0.0299 ms and
    # dasha_timeline 0.0004 ms, against a ~3 ms warm page. Below the noise.
    _dasha = compute_dasha_state(chart)

    # Fire owner-notification + activity event ONLY on fresh generation.
    # Every /kundli page render (refresh, back-nav, HTMX-boosted click)
    # used to re-fire these — annoying duplicate Telegram pings for the
    # same person + inflated activity counts. Cache-hit means the user
    # is re-viewing their already-generated reading, not a new event.
    _u_natal = load_user(request)
    if not was_cached:
        # The alert and the event carry a keyed hash and the rashi triple, never
        # the name / date / time / place (#255). The relay is a diagnostic:
        # which chart shape, which model, what it cost.
        _lagna, _moon, _sun = notify.chart_rashis(chart)
        _id_full = identity_key(
            details.name, details.birth_date, details.birth_time, details.birth_place)
        _model = llm_providers.last_used_model()
        # #327: a deterministic verdict on the reading against natal.txt's own
        # bans, recorded and logged, NEVER acted on. Fresh generations only --
        # a cached re-view was checked when it was generated -- and the
        # snapshot route's generations arrive as their own event type from
        # `create_kundli_snapshot` (#967). Counts and kind names only: the
        # matched terms go to the log, the seeker's prose and name go nowhere.
        # A checker that raises costs the keys, not the page. Computed BEFORE the
        # owner alert, which prints it as one QUALITY line (#967), and whether or
        # not the alert is suppressed: the event below needs it either way.
        _q = _natal_verdict_keys(
            reading_text, n_sections=len(parse_natal_reading(reading_text)), name=details.name, lang=lang,
            manglik=bool(flags.manglik))
        # The production verifier reaches this through POST /reading -> 303 ->
        # GET /kundli with a cookie jar, on every push to `main` (#618). It
        # declares itself with `X-Bhagya-Probe`, and this alert is one of the
        # four `notify.py` documents as PII-free, so it is suppressible. The
        # allow-list lives in `probe.py` and is not restated here.
        #
        # `events.record` below is DELIBERATELY NOT suppressed: it is the
        # activity log, not the alert channel, and the fix is scoped to the
        # thing that was paging a person. That the probe also shows up as a
        # `form_kundli` event is a separate question (#618 notes it).
        if not probe.suppresses_owner_alert(request, "kundli_generated"):
            notify.kundli_generated(
                lagna=_lagna, moon=_moon, sun=_sun, lang=lang,
                key=short_key(_id_full), model=_model,
                tokens=llm_providers.last_used_tokens(),
                latency_s=_generated["secs"],
                quality=_q,
            )
        events.record(
            type="form_kundli",
            email=(_u_natal.email if _u_natal else ""),
            data={
                "identity": _id_full[:32],
                "lang": lang, "model": _model,
                # #1272: a non-PII bool, always written so key presence means
                # "marked". verify-production's probe fires this event too and
                # GA4 never sees curl, so the count exports split on it.
                "probe": probe.is_probe(request),
                "rashi_lagna": _lagna, "rashi_moon": _moon, "rashi_sun": _sun,
                **coarse_profile(details.birth_date, details.birth_place),
                **_q,
            },
        )

    # Persist to signed-in user's reading history so they can revisit it
    # from any device. Best-effort — never fails the render.
    _signed_in = load_user(request)
    if _signed_in and _signed_in.sub and reading_text:
        _title = f"{details.name}'s Kundli reading" if details.name else "Kundli reading"
        try:
            users.save_reading(
                sub=_signed_in.sub,
                kind="natal",
                chart_id=chart_id,
                title=_title,
                body=reading_text,
                meta={"birth_date": details.birth_date,
                      "birth_place": details.birth_place},
            )
        except Exception:  # noqa: BLE001 — history is best-effort
            log.warning("save_reading(natal) failed for %s", _signed_in.sub)

    # Pre-compute SS progress for the template (Jinja can't do date arithmetic cleanly).
    ss_progress = 0
    ss_elapsed_years = 0.0
    ss_remaining_years = 0.0
    if sade_sati.is_active and sade_sati.overall_start and sade_sati.overall_end:
        today = date.today()
        total_days = (sade_sati.overall_end - sade_sati.overall_start).days
        elapsed_days = max(0, min(total_days, (today - sade_sati.overall_start).days))
        ss_progress = int(elapsed_days / total_days * 100) if total_days else 0
        ss_elapsed_years = round(elapsed_days / 365.25, 1)
        ss_remaining_years = round((total_days - elapsed_days) / 365.25, 1)

    # Zodiac glyphs for the three summary chips (Lagna, Moon, Sun).
    moon_plt = next(p for p in chart.planets if p.name == "Moon")
    sun_plt  = next(p for p in chart.planets if p.name == "Sun")
    # #1068: true only on the GET that follows a successful POST /reading.
    fire_kundli_generated = event_flag_present(request, "kundli_generated")
    response = templates.TemplateResponse(
        request,
        "result.html",
        {
            "fire_kundli_generated": fire_kundli_generated,
            "details": details,
            "reading": reading_text,
            "reading_unavailable": reading_unavailable,
            "sections": sections,
            "chart": chart,
            "view": chart_view.page(chart),
            "flags": flags,
            "lang": lang,
            "lagna_glyph": symbol_for_rashi_label(chart.lagna_rashi),
            "moon_glyph":  symbol_for_rashi_label(moon_plt.rashi),
            "sun_glyph":   symbol_for_rashi_label(sun_plt.rashi),
            **_ask_cta_ctx(request, hint="about your chart"),
            # Bhagya Score — 0-100 gamified 'current chapter weather' reading.
            # Aggregates yogas, doshas, dashas, dignities into one number
            # with 'why' drivers for transparency. Feature spec in
            # chart.py compute_bhagya_score.
            "bhagya_score": compute_bhagya_score(chart, lang=_lang(request)),
            # Structured insight panels — see chart.py for shape.
            "manglik":  compute_manglik_details(chart),
            "navamsha_chart": compute_navamsha_chart(chart),
            "dashamsa_chart": compute_dashamsa_chart(chart),
            "yogas":    compute_yogas(chart),
            "sade_sati": sade_sati,
            "dasha":    _dasha,
            "dasha_strip": dasha_timeline(_dasha),
            # Pre-computed SS timeline values for the panel.
            "sade_sati_progress": ss_progress,
            "sade_sati_elapsed_years": ss_elapsed_years,
            "sade_sati_remaining_years": ss_remaining_years,
        },
    )
    if fire_kundli_generated:
        # Consumed whether or not the reading generated: a failed generation
        # still rendered the page the seeker was sent to.
        clear_event_flag(request, response, "kundli_generated")
    if reading_unavailable is not None:
        # A degraded page must never be pinned by a shared cache: the seeker's
        # retry has to reach the app and regenerate.
        _no_cdn_cache(response)
    return response


_EMAIL_KUNDLI_LAST_SENT: dict[str, float] = {}
_EMAIL_KUNDLI_MIN_INTERVAL_SEC = 60.0  # user can email themselves at most once per minute

# Sweep threshold for the two rate-limit dicts below (#182). Both grew without
# bound for the lifetime of a Cloud Run instance; the snapshot one is keyed by
# user sub OR CLIENT IP, so every distinct anonymous visitor left a permanent
# entry. A slow leak, worst on exactly the long-lived warm instances we want.
#
# NOT the evict-oldest that routes/deps.py uses for _PANCHANG_STRIP_CACHE (a clear() until 9054f36).
# That is right for a cache — dropping a cached value costs a recompute — and
# WRONG for a rate limiter, where wiping the dict hands every currently
# limited caller an immediate reset. Someone at their daily snapshot cap would
# only need to wait for an unrelated visitor to push the dict past the
# threshold. These sweeps therefore drop entries by AGE, so live limits
# survive and only expired ones go.
_RATE_DICT_SWEEP_AT = 500


def _sweep_expired(store: dict, is_expired) -> None:
    """Drop expired keys from a module-level rate-limit dict.

    Materialises the key list before mutating: these dicts are shared across
    worker threads, and iterating one while another request writes to it
    raises "dictionary changed size during iteration". Individual dict
    operations are atomic under the GIL, so a snapshot of the keys plus
    per-key deletes is safe without a lock. A key written during the sweep
    is simply missed and swept next time — it is fresh, so that is correct.
    """
    for key in list(store.keys()):
        value = store.get(key)
        if value is not None and is_expired(value):
            store.pop(key, None)


@router.post("/email/kundli-reading")
async def email_kundli_reading(request: Request) -> JSONResponse:
    """Email the signed-in user their most-recent saved Kundli reading.

    Auth-gated (only signed-in users, sending to their own address) so
    there's no abuse vector — a caller can never target a third-party
    email. Rate-limited per-user in-memory to prevent hammering.
    """
    user = load_user(request)
    if not user or not user.sub or not user.email:
        return JSONResponse({"ok": False, "error": "sign_in_required"}, status_code=401)

    import time
    now = time.time()
    last = _EMAIL_KUNDLI_LAST_SENT.get(user.sub, 0.0)
    if now - last < _EMAIL_KUNDLI_MIN_INTERVAL_SEC:
        return JSONResponse({"ok": False, "error": "rate_limited"}, status_code=429)

    readings = users.list_readings(user.sub, limit=5)
    kundli_reading = next((r for r in readings if r.kind == "natal"), None)
    if not kundli_reading:
        return JSONResponse({"ok": False, "error": "no_reading"}, status_code=404)

    lang = _lang(request)
    saved_chart = load_collection(request).active
    chart_ctx = None
    birth_details_ctx = None
    if saved_chart is not None:
        details = saved_chart.to_birth_details()
        birth_details_ctx = {
            "name": details.name,
            "birth_date": details.birth_date,
            "birth_time": details.birth_time,
            "birth_place": details.birth_place,
        }
        try:
            chart_ctx = compute_chart(details.birth_date, details.birth_time, details.birth_place)
        except Exception:  # noqa: BLE001 — chart is best-effort for the email header
            chart_ctx = None
    # The saved reading may belong to another of their charts: judge it against that chart, not the active one. A chart we
    # cannot find or compute leaves the text as written, because then we cannot say whether it is in Sade Sati.
    in_sade_sati = True
    owner = load_collection(request).get(kundli_reading.chart_id) if kundli_reading.chart_id else None
    if owner is not None:
        try:
            d = owner.to_birth_details()
            in_sade_sati = compute_sade_sati_details(compute_chart(d.birth_date, d.birth_time, d.birth_place)).is_active
        except Exception:  # noqa: BLE001 — unknown beats a wrong correction
            in_sade_sati = True
    sections = _natal_sections(kundli_reading.body, in_sade_sati)

    ctx = {
        "lang": lang,
        "site_url": _site_url(),
        "user_name": user.name or "",
        "birth_details": birth_details_ctx,
        "chart": chart_ctx,
        "sections": sections,
        "unsubscribe_url": "",  # transactional — no subscription list to leave
    }
    html = templates.env.get_template("email/kundli_reading.html").render(**ctx)
    subject = (
        "आपकी कुंडली रीडिंग — Shubh Bhagya"
        if lang == "hi"
        else "Your Kundli Reading — Shubh Bhagya"
    )
    ok = email_sender.send(user.email, subject=subject, html=html)
    if ok:
        # An entry older than the interval can no longer rate-limit anyone —
        # the next check subtracts and passes regardless — so it is garbage
        # (#182). Swept on write, the only place this dict grows.
        if len(_EMAIL_KUNDLI_LAST_SENT) > _RATE_DICT_SWEEP_AT:
            cutoff = now - _EMAIL_KUNDLI_MIN_INTERVAL_SEC
            _sweep_expired(_EMAIL_KUNDLI_LAST_SENT, lambda ts: ts < cutoff)
        _EMAIL_KUNDLI_LAST_SENT[user.sub] = now
        return JSONResponse({"ok": True, "email": user.email})
    # Brevo failed — infra issue worth an alert (rate limit, key rotation,
    # network flake). Raise an exception object so _fire_error_alert has
    # something structured to report.
    _fire_error_alert(request, RuntimeError(f"Brevo send failed for {user.email}"), "email:kundli")
    return JSONResponse({"ok": False, "error": "send_failed"}, status_code=502)


# Per-user rate limit on snapshot creation — 5/day/user cap. Keeps casual
# WhatsApp-share behaviour cheap but prevents someone from generating a
# thousand snapshots and bloating the storage bucket.
_SNAPSHOT_CREATED_TODAY: dict[str, list[float]] = {}
_SNAPSHOT_DAILY_CAP = 5


def _snapshot_rate_ok(key: str) -> bool:
    """True if `key` (user sub or IP) hasn't exceeded today's snapshot cap."""
    import time as _t
    now = _t.time()
    day_ago = now - 86400
    # A key whose every hit is older than the 24h window can never affect a
    # decision again, so it is pure garbage (#182). Swept here rather than on
    # a timer because this is the only place the dict is written.
    if len(_SNAPSHOT_CREATED_TODAY) > _RATE_DICT_SWEEP_AT:
        _sweep_expired(
            _SNAPSHOT_CREATED_TODAY,
            lambda hits: not any(t > day_ago for t in hits),
        )
    hits = [t for t in _SNAPSHOT_CREATED_TODAY.get(key, []) if t > day_ago]
    if len(hits) >= _SNAPSHOT_DAILY_CAP:
        _SNAPSHOT_CREATED_TODAY[key] = hits
        return False
    hits.append(now)
    _SNAPSHOT_CREATED_TODAY[key] = hits
    return True


@router.post("/kundli/snapshot")
async def create_kundli_snapshot(request: Request) -> JSONResponse:
    """Create a public read-only snapshot of the caller's active Kundli reading.

    Returns a short URL the caller can paste into WhatsApp or any messenger;
    the URL renders a public, expiry-gated view of the exact reading. See
    snapshots.py for storage + expiry semantics (30-day TTL).

    Requires: an active chart in the session cookie AND (if signed in) a
    saved reading in the user's history; anonymous callers get the reading
    text from the fresh render path — no signed-in requirement for the
    happy path because most /kundli visitors are anonymous.
    """
    saved = load_collection(request).active
    if saved is None:
        return JSONResponse({"ok": False, "error": "no_chart"}, status_code=400)

    # Rate-limit by signed-in sub if available, else by client IP. Loose but
    # sufficient for MVP; a real abuse case would need per-IP + captcha.
    user = load_user(request)
    rate_key = user.sub if (user and user.sub) else (
        request.client.host if request.client else "unknown"
    )
    if not _snapshot_rate_ok(rate_key):
        return JSONResponse(
            {"ok": False, "error": "rate_limited",
             "message": "Too many share links created today. Try again tomorrow."},
            status_code=429,
        )

    # Get the reading text — prefer the persisted reading (signed-in users),
    # else regenerate from cache. Regeneration path is fast — cache hits
    # for the same chart+lang; only cold-cache visitors take the LLM hit.
    details = saved.to_birth_details()
    lang = _lang(request)

    reading_text = None
    if user and user.sub:
        # The share must carry the ACTIVE chart's own reading: name, birth details
        # and text all describe one person. Matching on kind alone took the most
        # recent natal reading in history, so switching charts before "Share"
        # published one person's reading under another's name and birth details
        # (#shared-reading). Match on the active chart's id; if there is no saved
        # reading for it, fall through and generate one from the active chart.
        readings = users.list_readings(user.sub, limit=10)
        for r in readings:
            if r.kind == "natal" and r.chart_id == saved.id:
                reading_text = r.body
                break

    if reading_text is None:
        # Anonymous or no saved reading — synth from cache (or LLM if missed).
        # Same fired-flag as GET /kundli: the only construct that answers "did a
        # model run for THIS request" across SQLite, GCS and a self-healing
        # re-generate. Never a pre-read of the durable tier (#144).
        _gen = {"fired": False}

        def _generate() -> str:
            _gen["fired"] = True
            return generate_reading(
                details, chart=chart, flags=flags, life_chapters=life_chapters,
                prompt_path=PROMPT_PATH, lang=lang, dasha_state=dasha_state,
            )

        try:
            chart = compute_chart(details.birth_date, details.birth_time, details.birth_place)
            flags = compute_vedic_flags(chart)
            life_chapters = compute_life_chapters(chart)
            dasha_state = compute_dasha_state(chart)
            cache_key, durable_key = _natal_cache_keys(details, lang=lang)
            reading_text = _cached(
                cache_key, route="natal", lang=lang, ttl_days=None,
                call_fn=_generate,
                # Same durable blob the render path writes — a seeker sharing a
                # reading they already viewed must not pay to generate it again.
                durable_key=durable_key,
            )
        except Exception as err:  # noqa: BLE001 — snapshot can't be built without a reading
            log.exception("snapshot: reading generation failed")
            _fire_error_alert(request, err, "snapshot:reading")
            return JSONResponse(
                {"ok": False, "error": "reading_unavailable"},
                status_code=502,
            )
        # #967: a reading born here never reaches GET /kundli's verdict (that
        # route then hits the cache), so it is checked here, once, and filed under
        # its own event type -- NOT `form_kundli`, which is the activity record
        # (funnel, trust bar, GA4 reconciliation) and pairs with an owner alert
        # this route does not fire. Before `snapshots.create`: the generation cost
        # tokens whether or not the share link then fails. Counts only: no
        # identity, email, birth fields or name (#255). No event when the checker
        # raised -- an event without a verdict is noise the rate cannot use.
        if _gen["fired"]:
            q = _natal_verdict_keys(
                reading_text, n_sections=len(parse_sectioned_reading(reading_text)),
                name=details.name, lang=lang, manglik=bool(flags.manglik))
            if q:
                events.record(
                    type=NATAL_SNAPSHOT_EVENT,
                    data={"lang": lang, "model": llm_providers.last_used_model(), **q},
                )

    birth_details_dict = {
        "name": details.name or "",
        "birth_date": details.birth_date,
        "birth_time": details.birth_time,
        "birth_place": details.birth_place,
    }
    snap = snapshots.create(
        birth_details=birth_details_dict,
        reading_text=reading_text,
        lang=lang,
        created_by_sub=(user.sub if (user and user.sub) else ""),
    )
    if snap is None:
        # Storage unavailable (no GCS bucket configured OR write failed).
        # Fall back to a graceful error rather than a broken WhatsApp share.
        _fire_error_alert(
            request, RuntimeError("snapshots.create returned None (GCS + local fallback both failed)"),
            "snapshot:storage",
        )
        return JSONResponse(
            {"ok": False, "error": "storage_unavailable",
             "message": "Sharing is temporarily unavailable. Please try again later."},
            status_code=503,
        )
    if user and user.sub:
        # Record the id against the owner so `POST /account/delete` can expire this
        # link at once instead of leaving it live for its 30-day TTL (#shared-reading
        # deletion). Best-effort: a missed record only means the link falls back to
        # expiring on its TTL, never a failed share.
        try:
            users.add_snapshot(user.sub, snap.id)
        except Exception:  # noqa: BLE001 - the share already succeeded
            log.warning("could not record snapshot id for later deletion")
    return JSONResponse({
        "ok": True,
        "id": snap.id,
        "url": f"{_site_url()}/r/{snap.id}",
        "expires_at": snap.expires_at,
    })


@router.get("/r/{short_id}", response_class=HTMLResponse)
async def view_kundli_snapshot(request: Request, short_id: str) -> HTMLResponse:
    """Public read-only render of a shared Kundli snapshot.

    Renders the sender's reading (chart + LLM sections + flags) with a
    prominent 'Get your own free reading' CTA. No edit/regenerate paths;
    no session-state mutation. Expired snapshots 404.
    """
    snap = snapshots.load(short_id)
    if snap is None:
        return templates.TemplateResponse(
            request,
            "snapshot_expired.html",
            {"lang": _lang(request), "short_id": short_id},
            status_code=404,
        )

    # Re-compute chart deterministically from birth details — cheaper than
    # storing the full chart object in the snapshot, and always fresh with
    # any chart.py improvements shipped since the snapshot was created.
    try:
        chart = compute_chart(
            snap.birth_details.get("birth_date", ""),
            snap.birth_details.get("birth_time", ""),
            snap.birth_details.get("birth_place", ""),
        )
    except ChartError as err:
        _fire_error_alert(request, err, "snapshot:view")
        return templates.TemplateResponse(
            request,
            "error.html",
            {"title": "Couldn't render shared reading", "message": str(err)},
            status_code=400,
        )

    sade_sati = compute_sade_sati_details(chart)
    sections = _natal_sections(snap.reading_text, sade_sati.is_active)
    # One DashaState for both template variables — the strip and the
    # active-pair detail line must agree, and passing the same object is how
    # that is guaranteed rather than hoped for.
    #
    # This IS a second call in this function (there is already a `dasha_state`
    # for the prompt), and deliberately so: the two live in different branches
    # and tying them together would couple the render path to the LLM path for
    # no gain. Measured 2026-09-04: compute_dasha_state is 0.0299 ms and
    # dasha_timeline 0.0004 ms, against a ~3 ms warm page. Below the noise.
    _dasha = compute_dasha_state(chart)
    moon_plt = next(p for p in chart.planets if p.name == "Moon")
    sun_plt = next(p for p in chart.planets if p.name == "Sun")

    ss_progress = 0
    ss_elapsed_years = 0.0
    ss_remaining_years = 0.0
    if sade_sati.is_active and sade_sati.overall_start and sade_sati.overall_end:
        today = date.today()
        total_days = (sade_sati.overall_end - sade_sati.overall_start).days
        elapsed_days = max(0, min(total_days, (today - sade_sati.overall_start).days))
        ss_progress = int(elapsed_days / total_days * 100) if total_days else 0
        ss_elapsed_years = round(elapsed_days / 365.25, 1)
        ss_remaining_years = round((total_days - elapsed_days) / 365.25, 1)

    # Rebuild BirthDetails so result.html can treat this like a normal render.
    details = BirthDetails(
        name=snap.birth_details.get("name", ""),
        birth_date=snap.birth_details.get("birth_date", ""),
        birth_time=snap.birth_details.get("birth_time", ""),
        birth_place=snap.birth_details.get("birth_place", ""),
    )
    return templates.TemplateResponse(
        request,
        "result.html",
        {
            "details": details,
            "reading": snap.reading_text,
            "sections": sections,
            "chart": chart,
            "view": chart_view.page(chart),
            "flags": compute_vedic_flags(chart),
            "lang": snap.lang,
            "lagna_glyph": symbol_for_rashi_label(chart.lagna_rashi),
            "moon_glyph": symbol_for_rashi_label(moon_plt.rashi),
            "sun_glyph": symbol_for_rashi_label(sun_plt.rashi),
            "manglik": compute_manglik_details(chart),
            "navamsha_chart": compute_navamsha_chart(chart),
            "dashamsa_chart": compute_dashamsa_chart(chart),
            "yogas": compute_yogas(chart),
            "sade_sati": sade_sati,
            "dasha": _dasha,
            "dasha_strip": dasha_timeline(_dasha),
            "sade_sati_progress": ss_progress,
            "sade_sati_elapsed_years": ss_elapsed_years,
            "sade_sati_remaining_years": ss_remaining_years,
            # Snapshot-mode flag — result.html hides interactive controls
            # (bookmark/email/sign-in/return-triggers) when this is set.
            "is_snapshot": True,
            "snapshot": snap,
        },
    )


