"""Mutation rows: the campaign's line on laptops, and the sign-up box on the Rashifal year pages (owner, 2026-12-26).

Tests: tests/test_rashifal_2027_page.py, tests/test_subscribe_modal_after_story.py.
"""
_LINE = "src/astro_ai/templates/_campaign_rashifal_2027_line.html"
_INDEX = "src/astro_ai/templates/index.html"
_MODAL = "src/astro_ai/templates/_subscribe_modal.html"
_STORIES = "src/astro_ai/templates/_rashifal_year_stories.html"
_TOP = "test_a_laptop_gets_one_line_at_the_top_that_moves_nothing"
_WAITS = "test_on_a_year_page_it_waits_for_the_end_of_an_open_story"
_ESC = "test_escape_closes_it_once_and_only_while_it_is_open"

MUTATIONS = [
    ("campaign line: it takes its own height and pushes the birth form down", _LINE,
     "display: block; position: absolute; top: 0;", "display: block; top: 0;", _TOP),
    ("campaign line: a phone gets it too", _LINE,
     ".campaign-line { display: none; }", "", _TOP),
    ("campaign line: a Hindi reader is sent to the English page", _LINE,
     "'/hi/rashifal/2027' if lang == 'hi' else '/rashifal/2027'", "'/rashifal/2027'", _TOP),
    ("campaign line: its taps are not counted", _LINE,
     ' data-cta="rashifal-2027"', "", _TOP),
    ("campaign line: it stays after the campaign has ended", _INDEX,
     '{% if campaign_2027 %}{% include "_campaign_rashifal_2027_line.html" %}{% endif %}',
     '{% include "_campaign_rashifal_2027_line.html" %}', _TOP),
    ("sign-up box: it opens over the sign picker on the third page again", _STORIES,
     '<div class="rashi-year" data-subscribe-after-story>', '<div class="rashi-year">', _WAITS),
    ("sign-up box: it opens in the middle of a story", _MODAL,
     "if (!end || end.getBoundingClientRect().top > window.innerHeight) return;", "if (!end) return;", _WAITS),
    ("sign-up box: a load of the year page counts as a visit", _MODAL,
     "if (stories) { askAfterStory(stories); return; }", "if (stories) askAfterStory(stories);", _WAITS),
    ("sign-up box: a quick scroll to the end counts as reading", _MODAL,
     "var STORY_READ_MS = 20000;", "var STORY_READ_MS = 0;", "test_scrolling_past_a_story_is_not_reading_it"),
    ("sign-up box: a second story inherits the first one's time", _MODAL,
     "if (story !== open) { open = story; since = Date.now(); }", "if (!open && story) { open = story; since = Date.now(); }",
     "test_scrolling_past_a_story_is_not_reading_it"),
    ("sign-up box: a reader who closed it is asked again at the next story", _MODAL,
     "      if (parseInt(localStorage.getItem(DISMISSED_KEY) || '0', 10) > 0) return;\n", "",
     "test_a_reader_who_closed_it_or_signed_up_is_not_asked_there"),
    ("sign-up box: Escape does nothing", _MODAL,
     "    document.addEventListener('keydown', onEscape);\n", "", _ESC),
    ("sign-up box: one Escape counts as two dismissals after a boosted navigation", _MODAL,
     "if (window.bhagyaSubscribeEscape) document.removeEventListener('keydown', window.bhagyaSubscribeEscape);\n    ", "", _ESC),
    ("sign-up box: any key closes it", _MODAL,
     "if (e.key !== 'Escape' || e.defaultPrevented", "if (e.defaultPrevented", _ESC),
]
