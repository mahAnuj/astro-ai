"""Reply format for the two public form POSTs, /subscribe and /feedback (issue #1951).

The modals call these with fetch() and read JSON. A native HTML form POST (no
script, or script that failed to load) used to land on that same bare JSON. The
two are told apart by the caller's own request: the in-page fetches send
`Accept: application/json` (_subscribe_modal.html, _feedback_widget.html);
everything else, including `*/*` and a missing header, gets a rendered page.

HTML is the default and JSON the opt-in, not the reverse: the issue's repro
sends `*/*` and has to see text/html, so "HTML only if text/html is in Accept"
would fail it. Cost of that choice, in
docs/decisions/2026-12-18-form-posts-negotiate-on-accept.md: a tab still
running pre-deploy JS sends `*/*` and gets a page its r.json() cannot parse.

Same status codes on both paths (200 / 400). The page body is static i18n copy
or the already-JSON-visible error string; the submitted email or message is
never echoed, so a reply cannot be turned into a reflected-content page.
Absolute imports only: routes/feedback.py shadows `astro_ai.feedback`.
"""

from __future__ import annotations

from fastapi import Request
from fastapi.responses import JSONResponse, Response

from astro_ai.i18n import translate as t
from astro_ai.routes.deps import _lang, templates


def wants_json(request: Request) -> bool:
    """True only when the caller asked for JSON; a missing header or `*/*` is not asking."""
    return "application/json" in request.headers.get("accept", "").lower()


def form_reply(request: Request, ok: bool, *, title_key: str, body: str = "",
               body_key: str = "", status: int = 200,
               submitted_lang: str = "") -> Response:
    """JSON for the in-page fetches, a rendered error.html page for a native submit.

    `body` is the failure message the JSON path has always returned; `body_key` is
    the i18n key of the static success copy, resolved only on the HTML path so the
    JSON path does no language work. Autoescaped by Jinja; never the visitor's
    own input. `submitted_lang` is the form's own `lang` field: a native POST goes to
    /subscribe, not /hi/subscribe, so `_lang(request)` cannot see the page the visitor
    was on (#1959).
    """
    if wants_json(request):
        if ok:
            return JSONResponse({"ok": True})
        return JSONResponse({"ok": False, "error": body}, status_code=status)
    # Only "hi" overrides. /subscribe declares `lang: Form("en")`, so an absent field
    # and an explicit "en" look the same here; if "en" counted, every caller that omits
    # the field (curl, ?lang=hi, a hi-cookie visitor) would be forced to English.
    # "hi" is the one value that tells us something _lang cannot already see.
    lang = "hi" if submitted_lang == "hi" else _lang(request)
    return templates.TemplateResponse(
        request, "error.html",
        {"title": t(lang, title_key), "message": body or t(lang, body_key),
         "tone": "ok" if ok else "error", "lang": lang},
        status_code=status,
    )
