"""2026-12-29: a Hindi rashifal reader counts as interested in the daily rashifal email."""

_M = "src/astro_ai/templates/_subscribe_modal.html"

MUTATIONS = [
    ("hindi readers: /hi/rashifal drops out of the pages that show interest (its readers are never asked)",
     _M,
     "      /^(\\/hi)?\\/rashifal(\\/|$)/,\n",
     "      /^\\/rashifal(\\/|$)/,\n",
     "test_a_hindi_rashifal_page_shows_interest_as_its_english_twin_does"),
    ("hindi readers: any address that mentions the rashifal shows interest",
     _M,
     "      /^(\\/hi)?\\/rashifal(\\/|$)/,\n",
     "      /\\/rashifal/,\n",
     "test_a_page_that_is_not_about_the_rashifal_still_shows_no_interest"),
    ("hindi readers: the box opens on the first visit",
     _M,
     "    var SHOW_AT_VISITS = [2, 5];",
     "    var SHOW_AT_VISITS = [1, 2, 5];",
     "test_the_box_still_waits_for_the_second_visit"),
]
