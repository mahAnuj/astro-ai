"""Panchang pages — today's almanac and the dated archive (issue #154).

Owns:
    GET /panchang              today's Panchang for the resolved city
    GET /panchang/{date_str}   per-day archive URL (SEO audit #132 Phase 2)

plus the shared ``_render_panchang`` renderer both routes delegate to.

Deliberately does NOT own ``_PANCHANG_STRIP_CACHE`` /
``panchang_strip_for_city``: those live in routes/deps.py and belong to the homepage hot path (#144)
and live in ``routes/home.py``. Nothing here reads them.

Moved verbatim from ``main.py``; only the decorator prefix changed
(``@app.`` → ``@router.``). Absolute imports only — in particular
``from astro_ai import festivals`` must stay absolute, since a relative
import would resolve to a sibling route module, not the real one. Nothing
here may import ``astro_ai.main``.
"""

from __future__ import annotations

from calendar import Calendar
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from astro_ai import day_lines, festivals
from astro_ai.chart import (
    _RAHU_KAAL_SEGMENT,
    _TITHI_NAMES,
    compute_chart,
    compute_moon_rise_set,
    compute_panchang,
    compute_transit_snapshot,
    local_today,
)
from astro_ai.i18n import panchang_name
from astro_ai.panchang_hi import place_name
from astro_ai.panchang_window import in_window
from astro_ai.routes.deps import _day_month, _lang, _no_cdn_cache, _pretty_date, templates
from astro_ai.session import load_collection

router = APIRouter()

# Appended to a dated description only when it still fits a ~160-char snippet.
_DESCRIPTION_TAIL = " Classical Vedic sidereal Lahiri."
_DESCRIPTION_TAIL_HI = " शास्त्रीय वैदिक निरयण गणना, लाहिरी अयनांश।"


def _answer_snippet(p, moon_info, city_display: str, pretty: str, lang: str = "en") -> dict:
    """The one-sentence answer under the H1 and the dated page's meta
    description, built ONCE from the values the page renders (#1074).

    A dated URL's search snippet used to say "Today's Panchang" and carry no
    value, though the answer (tithi, nakshatra, Rahu Kaal) sat in the first
    screen. Building the sentence here -- not typing it in the template, and
    not twice -- is what stops title, description and page from drifting.

    Restates computed values only; no interpretive word, no new rule. Each
    piece is omitted when the page omits it: Rahu Kaal when
    ``daylight_ordinary`` is False (#227, polar -- the window would run
    backwards), the Moon when ``moon_info`` is absent. ``p`` None (both
    geocodes failed) yields no sentence and a values-free description that
    still names the date. The tithi is the sunrise one -- the page's stated
    convention -- and the Moon is the page's own "Moon Today" value.

    A Hindi reader gets the same values in a Hindi sentence.
    """
    if lang == "hi":
        return _answer_snippet_hi(p, moon_info, city_display, pretty)
    if not p:
        return {
            "sentence": None,
            "description": (
                f"Panchang for {pretty} in {city_display} — tithi, nakshatra, "
                "Rahu Kaal and Choghadiya." + _DESCRIPTION_TAIL),
        }
    parts = [f"{p.tithi_paksha} {p.tithi_name} at sunrise"]
    if moon_info and moon_info.get("nakshatra"):
        parts.append(f"Moon in {moon_info['nakshatra']}")
    if p.daylight_ordinary:
        parts.append(
            f"Rahu Kaal {p.rahu_kaal_start:%H:%M}–{p.rahu_kaal_end:%H:%M}")
    sentence = f"On {p.weekday}, {pretty} in {city_display}: {', '.join(parts)}."
    description = sentence
    if len(sentence) + len(_DESCRIPTION_TAIL) <= 160:
        description += _DESCRIPTION_TAIL
    return {"sentence": sentence, "description": description}


def _answer_snippet_hi(p, moon_info, city_display: str, pretty: str) -> dict:
    """`_answer_snippet` in Hindi: the same values, left out in the same cases."""
    if not p:
        return {
            "sentence": None,
            "description": (
                f"{city_display} के लिए {pretty} का पंचांग: तिथि, नक्षत्र, राहु काल और चौघड़िया।" + _DESCRIPTION_TAIL_HI),
        }

    def name(word: str) -> str:
        return panchang_name(word, "hi")

    parts = [f"सूर्योदय पर {name(p.tithi_paksha)} {name(p.tithi_name)}"]
    if moon_info and moon_info.get("nakshatra"):
        parts.append(f"चंद्र {name(moon_info['nakshatra'])} नक्षत्र में")
    if p.daylight_ordinary:
        parts += [f"राहु काल {p.rahu_kaal_start:%H:%M}–{p.rahu_kaal_end:%H:%M}"]
    sentence = f"{city_display} में {name(p.weekday)}, {pretty}: {', '.join(parts)}।"
    description = sentence
    if len(sentence) + len(_DESCRIPTION_TAIL_HI) <= 160:
        description += _DESCRIPTION_TAIL_HI
    return {"sentence": sentence, "description": description}


_WEEKDAYS = {"en": ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"), "hi": ("सोम", "मंगल", "बुध", "गुरु", "शुक्र", "शनि", "रवि")}


def _festival_name(row: dict, lang: str) -> str:
    return (row.get("name_hi") or row["name_en"]) if lang == "hi" else row["name_en"]


def _month(day: date, tz_name: str, lang: str) -> dict:
    """The month around `day` with the Moon's phase at each noon and the festival days marked.

    `linked` is False on the days outside `panchang_window`: the template draws those as buttons, not links."""
    zone = ZoneInfo(tz_name)
    today = local_today(tz_name)

    def cell(d: date) -> dict | None:
        if d.month != day.month:
            return None
        return {"iso": d.isoformat(), "day": d.day, "festival": bool(festivals.festivals_for_date(d)),
                "linked": in_window(d, today),
                "angle": day_lines.phase_angle(datetime(d.year, d.month, d.day, 12, tzinfo=zone))}

    # "29 December 2026" without its day, so the month's name comes from the one place that spells it in both languages.
    title = _pretty_date(day.isoformat(), lang).split(" ", 1)[1]
    return {"title": title, "weekdays": _WEEKDAYS["hi" if lang == "hi" else "en"],
            "weeks": [[cell(d) for d in week] for week in Calendar(0).monthdatescalendar(day.year, day.month)]}


def _coming_up(day: date, lang: str, most: int = 3) -> list[dict]:
    """The next festival days after `day`, one row a day, looking four months ahead."""
    rows: list[dict] = []
    for n in range(1, 121):
        d = day + timedelta(days=n)
        names = [_festival_name(f, lang) for f in festivals.festivals_for_date(d)]
        if names:
            rows.append({"iso": d.isoformat(), "pretty": _day_month(d, lang), "name": ", ".join(names)})
            if len(rows) == most:
                break
    return rows


def _lines_context(p, chart_for_loc, target_date: date, is_today: bool, lang: str) -> dict:
    """What the five lines, the Choghadiya strip and the Moon need (redesign, step 4). Empty where there is no panchang."""
    empty = {"lines": None, "tithi_now": None, "now_percent": None, "day_percent": None, "month": None, "ticks": [],
             "rahu_left": 0, "tithi_names": [], "moon_angle": 0.0}
    if not p or not chart_for_loc:
        return empty
    tz = chart_for_loc.birth_tz
    lines = day_lines.day_lines(target_date, chart_for_loc.birth_lat, chart_for_loc.birth_lon, tz, p.sunrise)
    now = datetime.now(ZoneInfo(tz))
    # Before sunrise the civil day has begun and these lines have not: the mark is left out and the sunrise tithi is named.
    now_percent = lines.percent(now) if is_today else None
    day_percent = None
    if is_today and p.daylight_ordinary and p.sunrise <= now <= p.sunset:
        day_percent = round((now - p.sunrise) / (p.sunset - p.sunrise) * 100, 2)
    quarter = (lines.finish - lines.begin) / 4
    return empty | {
        "lines": lines,
        "tithi_now": lines.at("tithi", now if now_percent is not None else lines.begin),
        "now_percent": now_percent,
        "day_percent": day_percent,
        "ticks": [(lines.begin + quarter * i).strftime("%H:%M") for i in range(4)],
        "rahu_left": (_RAHU_KAAL_SEGMENT[target_date.weekday()] - 1) * 12.5,
        "tithi_names": [f"{panchang_name('Shukla' if i < 15 else 'Krishna', lang)} {panchang_name(n, lang)}" for i, n in enumerate(_TITHI_NAMES)],
        "moon_angle": day_lines.phase_angle(now) if now_percent is not None else lines.angle,
        "month": _month(target_date, tz, lang),
    }


def _render_panchang(request: Request, target_date, city: str = "") -> HTMLResponse:
    """Shared Panchang renderer — powers both /panchang (today) and
    /panchang/{YYYY-MM-DD} (archive URLs — SEO audit #132 Phase 2).

    City resolution priority:
      1. ?city= query param (form-submitted or shared link)
      2. Saved active chart's birth_place if user has one
      3. Default 'Mumbai, India' (largest Indian-Vedic user base)

    Panchang is location-dependent (sunrise/sunset shifts change Rahu
    Kaal, Abhijit, Choghadiya). Compute via compute_panchang against a
    throwaway chart_for_loc; degrade gracefully to Mumbai if geocoding
    fails.

    `target_date` is a `datetime.date` — the day whose panchang we want — or
    None for "today", which is the civil date in the RESOLVED city's timezone
    (#593): not `date.today()`, which is the server's UTC date and made this
    page a day behind the home strip from 00:00 to 05:30 IST. That is why the
    city has to be resolved before the date is known.
    """
    from astro_ai.muhurat import _choghadiya_windows as _choghadiya
    from datetime import datetime as _datetime
    from zoneinfo import ZoneInfo as _ZoneInfo
    resolved_city = (city or "").strip()
    error = False
    error_kind = None  # #1402: fixed word for the tool_error marker, never the exception
    if not resolved_city:
        saved = load_collection(request).active
        resolved_city = (saved.birth_place if saved else "") or "Mumbai, India"
    want_today = target_date is None
    # Anchor the compute at local noon on the target date so daily-shifting
    # signals (tithi, sunrise, choghadiya) fall on the intended day.
    def _target_moment(chart) -> _datetime:
        tz = _ZoneInfo(chart.birth_tz)
        return _datetime(target_date.year, target_date.month, target_date.day, 12, 0, tzinfo=tz)
    try:
        chart_for_loc = compute_chart("2000-01-01", "12:00", resolved_city)
        if want_today:
            target_date = local_today(chart_for_loc.birth_tz)
        p = compute_panchang(chart_for_loc, when=_target_moment(chart_for_loc))
    except Exception:
        error = True
        error_kind = "geocode"  # the requested city failed; a Mumbai fallback is tried below
        resolved_city = "Mumbai, India"
        try:
            chart_for_loc = compute_chart("2000-01-01", "12:00", resolved_city)
            # Re-derived, not carried over: the first city's "today" may be a
            # different calendar day from Mumbai's.
            if want_today:
                target_date = local_today(chart_for_loc.birth_tz)
            p = compute_panchang(chart_for_loc, when=_target_moment(chart_for_loc))
        except Exception:
            p = None
            chart_for_loc = None
            error_kind = "compute"  # the fallback failed too, so no panchang at all
    if target_date is None:
        # Nothing resolved at all, so there is no city timezone to ask. India
        # is the audience and the default city's zone, as `llm.today_anchor`
        # also assumes.
        target_date = local_today("Asia/Kolkata")
    choghadiya_windows = []
    moon_info = None
    moon_times = None
    if p and chart_for_loc:
        # Choghadiya divides sunrise-to-sunset into 8. When the date has no
        # ordinary daylight span (polar latitudes — see
        # DailyPanchang.daylight_ordinary), that division is of a negative
        # number and the 8 windows run BACKWARDS. Tromso 2026-05-17 rendered
        # 01:14→01:05→00:57→… at 200 OK. Show nothing rather than that; the
        # template says why. #227.
        if p.daylight_ordinary:
            try:
                choghadiya_windows = _choghadiya(p.weekday, p.sunrise, p.sunset)
            except Exception:
                choghadiya_windows = []
        try:
            transit = compute_transit_snapshot(chart_for_loc, when=_target_moment(chart_for_loc))
            moon = next((pl for pl in transit.planets if pl.name == "Moon"), None)
            if moon:
                moon_info = {"rashi": moon.rashi, "nakshatra": moon.nakshatra}
        except Exception:
            moon_info = None
        # Moonrise/moonset — `compute_moon_rise_set`, not a `DailyPanchang`
        # field, because a `/muhurat` search computes 90 panchangs and reads
        # neither (#150). Two shapes have to survive rendering, and neither is
        # exotic:
        #   * an instant on D+1 — successive moonrises are ~24h50m apart, so a
        #     calendar day can hold none of its own. 13 of 365 Delhi days in
        #     2026. The template prints the DATE on those, never a bare clock.
        #   * None — the Moon neither rose nor set inside the local day. This
        #     is the Moon's own version of #227's polar case and it fires far
        #     more often than the Sun's, because the Moon's orbit is inclined
        #     ~5.1deg to the ecliptic: measured over 2026, both instants are
        #     absent on 166 of 365 days at Tromso and 88 at Reykjavik, against
        #     5 sun-flagged days at Tromso. Delhi and Mumbai: 0.
        # Deliberately NOT keyed off `p.daylight_ordinary` — that flag is about
        # the Sun and says nothing about the Moon; Tromso 2026-05-16 has no
        # ordinary daylight span AND a perfectly good moonrise at 00:36.
        try:
            m_rise, m_set = compute_moon_rise_set(
                chart_for_loc, when=_target_moment(chart_for_loc))
            moon_times = {
                "rise": m_rise,
                "set": m_set,
                # An instant is on the target date or on D+1 — measured max
                # 25.96h past local midnight across Delhi/Mumbai/Reykjavik/
                # Tromso over 2026 — so "not today" means "tomorrow", and the
                # template labels it with the date rather than guessing.
                "rise_next_day": bool(m_rise) and m_rise.date() != target_date,
                "set_next_day": bool(m_set) and m_set.date() != target_date,
                "neither": m_rise is None and m_set is None,
            }
        except Exception:
            moon_times = None
    lang = _lang(request)
    # The "Today" badge compares against the same city-local date the strip
    # uses, so /panchang/2026-10-30 is badged at 05:15 IST on 30 Oct (#593).
    today_iso = local_today(
        chart_for_loc.birth_tz if chart_for_loc else "Asia/Kolkata").isoformat()
    today = date.fromisoformat(today_iso)
    target_iso = target_date.isoformat()
    is_today = (target_iso == today_iso)
    # Prev / next day for navigation on archive pages (skip on today to
    # keep the today URL clean).
    before, after = target_date - timedelta(days=1), target_date + timedelta(days=1)
    today_pretty = _pretty_date(target_iso, lang)
    city_display = place_name(resolved_city, lang)
    snippet = _answer_snippet(p, moon_info, city_display, today_pretty, lang)
    return templates.TemplateResponse(
        request, "panchang.html",
        {
            "p": p,
            "answer_sentence": snippet["sentence"],
            "dated_description": snippet["description"],
            # "Mumbai" from "Mumbai, India": keeps a dated <title> near 65 chars.
            "city_short": city_display.split(",")[0].strip(),
            "city": city or city_display,
            "city_display": city_display,
            "today_date": target_iso,       # the rendered day (used by <time> element)
            "today_pretty": today_pretty,
            "is_today": is_today,
            "true_today_iso": today_iso,
            "prev_day": before.isoformat(),
            "next_day": after.isoformat(),
            # A day outside the window is a button and not a link, so a crawler has nothing to follow (panchang_window).
            "prev_linked": in_window(before, today),
            "next_linked": in_window(after, today),
            "choghadiya": choghadiya_windows,
            "moon_info": moon_info,
            "moon_times": moon_times,
            **_lines_context(p, chart_for_loc, target_date, is_today, lang),
            # On /panchang only. A dated page is about its own day: the claim tests hold the day before a festival to not naming it.
            "coming_up": _coming_up(target_date, lang) if want_today else [],
            "moon_dark": day_lines.moon_dark,
            # Keyed off target_date, not today — an archive URL for a festival
            # date must surface that date's festival (issue #132 cross-link).
            # ALL festivals, not the first: this callout and the /festivals hub
            # render the same day and must not disagree about it. 2026-01-14 is
            # both Makar Sankranti and Pongal; the singular lookup showed one.
            "festivals_on_date": festivals.festivals_for_date(target_date),
            "error": error,
            "error_kind": error_kind,
            "lang": lang,
        },
    )


@router.get("/panchang", response_class=HTMLResponse)
async def panchang_page(request: Request, city: str = "") -> HTMLResponse:
    """Today's Panchang. Delegates to _render_panchang, which resolves "today"
    in the city's own timezone (#593) -- so no date is passed here."""
    return _no_cdn_cache(_render_panchang(request, None, city))


@router.get("/panchang/{date_str}", response_class=HTMLResponse)
async def panchang_archive(request: Request, date_str: str, city: str = "") -> HTMLResponse:
    """Panchang for a specific YYYY-MM-DD (SEO audit #132 Phase 2).

    Each historical / future day gets its own URL. Rolling 90-day window
    sitemap ensures Google discovers a fresh 3-month archive. Every date from
    1900 to 2100 opens for a person; crawlers are pointed only at the days
    within a year of today, by the links and by robots.txt (panchang_window).
    """
    lang = _lang(request)
    try:
        target = date.fromisoformat(date_str)
    except ValueError:
        return templates.TemplateResponse(
            request, "error.html",
            {"lang": lang, "title": "तारीख़ सही नहीं है",
             "message": f"'{date_str}' सही तारीख़ नहीं है। तारीख़ ऐसे लिखें: 2027-01-15। आज का पंचांग /panchang पर है।"} if lang == "hi" else
            {"title": "Bad date", "message": f"'{date_str}' is not a valid YYYY-MM-DD date. Try /panchang for today."},
            status_code=404,
        )
    # Sanity-guard against absurd dates (Swiss Ephemeris breaks pre-1800 /
    # post-2400). Also blocks crawlers from generating 100M URLs.
    if target.year < 1900 or target.year > 2100:
        return _no_cdn_cache(templates.TemplateResponse(
            request, "error.html",
            {"lang": lang, "title": "इस तारीख़ का पंचांग नहीं है",
             "message": "पंचांग 1900 से 2100 तक की तारीख़ों के लिए मिलता है।"} if lang == "hi" else
            {"title": "Out-of-range date", "message": "Panchang is available for dates between 1900 and 2100."},
            status_code=400,
        ))
    return _no_cdn_cache(_render_panchang(request, target, city))


