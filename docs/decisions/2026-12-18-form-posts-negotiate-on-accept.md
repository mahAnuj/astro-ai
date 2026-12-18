# POST /subscribe and POST /feedback answer HTML unless the caller asks for JSON

- **Date:** 2026-12-18
- **PR / issue:** #1951

## Why, measured

A native form POST (no script, or script that did not load) to `/subscribe` or `/feedback`
landed on bare JSON: `POST /subscribe` with `email=bad` returned HTTP 400,
`content-type: application/json`, body `{"ok":false,"error":"..."}` (probed on production
2026-12-18 by project-manager; reproduced locally with `TestClient`). #1912 made those forms
POST without script, so the JSON page became reachable.

**The rule** (`routes/form_reply.py`): `wants_json(request)` is true only when
`application/json` appears in the `Accept` header. Then the body, status and headers are
exactly what they were. Anything else (a browser's `text/html,...`, `*/*`, no header) gets
`error.html` with the same status code (200 / 400): an emerald success box, or the rose
error box. The two fetch callers (`_subscribe_modal.html`, `_feedback_widget.html`) now send
`Accept: application/json`. `/subscribe/lookup` stays JSON-only and is untouched.

The page never echoes the submitted email or message, and the success copy is static and
the same for a new and an existing address, so the #1159/#1163 same-body property holds on
the HTML path too. The welcome email is still queued as a background task, so no awaited
work was added. Token cost: 0, no LLM call.

## Rejected

- **HTML only if `text/html` is in `Accept`.** The issue's own repro sends `*/*` (it is the
  `requests`/`curl`/`TestClient` default), so this default fails the acceptance test. JSON is
  the opt-in; HTML is what an unlabelled caller gets.
- **Post/Redirect/Get.** A redirect to a confirmation URL needs somewhere to put the outcome
  (a query string or a cookie) for a page that is meant to say one static sentence; it adds
  a route, and a failed submit loses the form either way. Not worth it for a rare no-script
  path.

## Accepted costs

- **Stale tab at deploy.** A tab opened before this deploy runs the old JS, which sends no
  `Accept: application/json`. It now gets HTML, `r.json()` fails and the modal shows its
  "network error" text although the POST saved. The window is one open tab's lifetime and
  the failure mode is a wrong message, not lost data. The second submit is harmless for
  `/subscribe` (idempotent) and a duplicate for `/feedback`.
- **Refresh duplicates feedback.** The confirmation is the response to a POST, so reloading
  it re-POSTs and appends a second feedback entry. `/subscribe` is idempotent and does not
  have this. PRG would remove it; see above for why it is not built.

## Language of the page (#1959)

A native POST goes to `/subscribe` or `/feedback`, never `/hi/...`, so `_lang(request)` sees
no forced language, no `?lang=` and no cookie, and a no-script visitor on a `/hi/` page got
the English reply. `form_reply(..., submitted_lang=)` takes the form's own `lang` field
(`/subscribe` already had it; `_feedback_widget.html` now posts a hidden one). The rule:
`"hi" if submitted_lang == "hi" else _lang(request)`. HTML branch only; the JSON reply is
unchanged and does no language work. The field is not stored.

**Why only `hi` wins.** `/subscribe` declares `lang: Form("en")`, so an absent field and an
explicit `en` are the same value in the handler. If `en` counted, every caller omitting the
field (curl, a `?lang=hi` post, a cookie-`hi` visitor) would be forced to English. `hi` is
the only value carrying information `_lang` cannot already see. The value is compared to a
literal and never rendered.

**Accepted cost.** A cookie-`hi` visitor with JS off who picks English as the email language
on the form still gets a Hindi page: the page follows the UI language, the email language
is a separate choice.

**Rejected.** Both `en` and `hi` winning (breaks the absent-field callers above, and `Form("")`
to detect presence changes `/subscribe`'s signature for a value `_lang` already yields);
reading `Referer` (stripped or spoofed, and a second resolver beside `_lang`); the `page`
field on `/feedback` (only the script appends it, so it is absent on exactly this path).
Token cost: 0, no LLM call.
