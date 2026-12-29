"""2026-12-29: someone who made a kundli counts as interested in the daily rashifal email."""

_M = "src/astro_ai/templates/_subscribe_modal.html"
_R = "src/astro_ai/templates/result.html"

MUTATIONS = [
    ("kundli makers: the script no longer reads the kundli's own mark (its makers are never asked)",
     _M,
     "document.querySelector('[data-subscribe-interest]')",
     "document.querySelector('[data-subscribe-interested]')",
     "test_a_made_kundli_shows_interest_and_is_never_covered"),
    ("kundli makers: opening the empty form counts as interest",
     _M,
     "      if (document.querySelector('[data-subscribe-interest]')) localStorage",
     "      if (path === '/kundli' || document.querySelector('[data-subscribe-interest]')) localStorage",
     "test_the_empty_kundli_form_shows_no_interest"),
    ("kundli makers: the kundli page stops marking the result",
     _R,
     "{% if not is_snapshot %}<span data-subscribe-interest hidden></span>{% endif %}",
     "",
     "test_the_kundli_page_marks_the_result_and_not_the_empty_form"),
    ("kundli makers: a shared reading marks whoever opens the link",
     _R,
     "{% if not is_snapshot %}<span data-subscribe-interest hidden></span>{% endif %}",
     "<span data-subscribe-interest hidden></span>",
     "test_a_shared_reading_is_not_the_readers_own_kundli"),
]
