"""POST /feedback spam defences (2026-12-22). tests/test_feedback_spam_defences.py."""

_F = "src/astro_ai/routes/feedback.py"

MUTATIONS = [
    ("feedback: the honeypot is ignored",
     _F, "    if honeypot or _LINK_MARKUP.search(message or \"\"):",
     "    if _LINK_MARKUP.search(message or \"\"):",
     "test_a_filled_honeypot_is_dropped"),
    ("feedback: link-markup messages are no longer dropped",
     _F, "    if honeypot or _LINK_MARKUP.search(message or \"\"):",
     "    if honeypot:",
     "test_the_observed_scam_message_is_dropped_but_answered_normally"),
    ("feedback: a POST without page is mailed again",
     _F, "    if not (page if isinstance(page, str) else \"\").strip():",
     "    if False:",
     "test_a_post_without_page_is_saved_but_not_mailed"),
    ("feedback: the per-client limit is off",
     _F, "    if len(hits) >= _PER_CLIENT_MAX:", "    if False:",
     "test_one_client_is_limited_per_hour"),
    ("feedback: the inbox cap is off",
     _F, "    if len(_notify_times) >= _NOTIFY_MAX_PER_HOUR:", "    if False:",
     "test_the_inbox_cap_holds_whatever_the_source"),
]
