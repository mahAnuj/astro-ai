"""#1951 -- /subscribe and /feedback answer a native form POST with a page, a fetch with JSON.
Each row re-breaks one way it rots: the negotiation reads every caller as wanting JSON
(a no-script visitor is back on bare JSON), either fetch caller stops asking for JSON
(the modal's r.json() meets a page and shows 'network error' though the POST saved), and
the HTML branch loses its status (a failed submit reads as a 200 success page)."""

_REPLY = "src/astro_ai/routes/form_reply.py"
_SUB = "src/astro_ai/templates/_subscribe_modal.html"
_FB = "src/astro_ai/templates/_feedback_widget.html"

MUTATIONS = [
    ("#1951: wants_json is always True (a native form POST gets bare JSON again)",
     _REPLY,
     'return "application/json" in request.headers.get("accept", "").lower()',
     'return True',
     "test_subscribe_without_accept_json_answers_html_with_the_same_status"),
    ("#1951: wants_json is always True (feedback side of the same break)",
     _REPLY,
     'return "application/json" in request.headers.get("accept", "").lower()',
     'return True',
     "test_feedback_without_accept_json_answers_html_with_the_same_status"),
    ("#1951: the subscribe fetch stops sending Accept: application/json",
     _SUB,
     ", headers: { 'Accept': 'application/json' } })",
     " })",
     "test_the_fetch_callers_send_accept_json"),
    ("#1951: the feedback fetch stops sending Accept: application/json",
     _FB,
     ", headers: { 'Accept': 'application/json' } })",
     " })",
     "test_the_fetch_callers_send_accept_json"),
    ("#1951: the HTML branch drops status_code (a rejected submit renders as 200)",
     _REPLY,
     '        status_code=status,\n    )',
     '    )',
     "test_subscribe_without_accept_json_answers_html_with_the_same_status"),
    ("#1951: the HTML branch drops status_code (feedback side)",
     _REPLY,
     '        status_code=status,\n    )',
     '    )',
     "test_feedback_without_accept_json_answers_html_with_the_same_status"),
]
