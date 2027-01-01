"""Date-only Moon sign finder (#2436).

Owns:
    GET/POST /moon-sign

POST so the birth date never reaches GA4 in a page_location (#2228, #2287).
Stateless: nothing is saved, alerted or cached -- we hold no name or place.
Absolute imports only -- nothing here may import ``astro_ai.main``.
"""

from __future__ import annotations

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse

from astro_ai.chart import RASHIS
from astro_ai.llm import RASHI_CANONICAL_SLUGS
from astro_ai.moon_sign import moon_sign_for_day, parse_day, parse_time, sade_sati_running
from astro_ai.routes.deps import templates
from astro_ai.routes.dosha import _prefill_from_cookie

router = APIRouter()

_TITLE = "Find Your Moon Sign by Date of Birth"
_META = (
    "Find your Moon sign (Janma Rashi) from your date of birth. On most days the "
    "date alone is enough; otherwise you get both signs and the time it changes. Free."
)
# A fixed sentence: the typed text is never echoed back.
_ERROR = "Please enter a valid birth date (1900 to 2100) and, if you know it, a time as HH:MM."


def _ctx(request: Request, result=None, prefill=None, error=None) -> dict:
    return {
        "page_title": _TITLE,
        "page_meta_description": _META,
        "result": result,
        "prefill": prefill,
        "error": error,
        "error_kind": "validation" if error else None,
        "slugs": RASHI_CANONICAL_SLUGS,
    }


@router.get("/moon-sign", response_class=HTMLResponse)
async def moon_sign_form(request: Request) -> HTMLResponse:
    prefill = _prefill_from_cookie(request)
    # Only the date: a saved chart's time is local to its birth place, ours is IST.
    prefill = {"birth_date": prefill["birth_date"]} if prefill else None
    return templates.TemplateResponse(request, "moon_sign.html", _ctx(request, prefill=prefill))


@router.post("/moon-sign", response_class=HTMLResponse)
async def moon_sign_result(
    request: Request,
    birth_date: str = Form(default=""),
    birth_time: str = Form(default=""),
) -> HTMLResponse:
    d = parse_day(birth_date)
    t = parse_time(birth_time)
    if d is None or t is False:
        return templates.TemplateResponse(
            request, "moon_sign.html", _ctx(request, error=_ERROR), status_code=400)
    res = moon_sign_for_day(d, t)
    shown = res.signs if res.sign_at_time is None else (res.sign_at_time,)
    rows = [
        {"name": RASHIS[i], "slug": RASHI_CANONICAL_SLUGS[i], "sade_sati": sade_sati_running(i)}
        for i in shown
    ]
    result = {
        "rows": rows,
        "two_signs": res.sign_at_time is None and len(res.signs) == 2,
        "change_time_ist": res.change_time_ist,
        "near_change": res.near_change,
        "timed": res.sign_at_time is not None,
    }
    prefill = {"birth_date": d.isoformat(), "birth_time": t.strftime("%H:%M") if t else ""}
    return templates.TemplateResponse(request, "moon_sign.html", _ctx(request, result=result, prefill=prefill))
