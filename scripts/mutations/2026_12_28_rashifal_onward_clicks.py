"""Where a rashifal reader goes next: `cta_click` counts every link to another page of ours (2026-12-28).

docs/decisions/2026-12-28-rashifal-onward-clicks.md. tests/test_cta_click_event.py."""

_JS = "src/astro_ai/static/analytics.js"
_ANY = "test_on_a_rashifal_page_a_link_to_any_other_page_of_ours_counts"
_TITLE = "test_on_a_rashifal_page_the_title_block_is_content_and_the_menu_is_not"
_PRIVATE = "test_nothing_private_leaves_a_rashifal_page"

MUTATIONS = [
    ("rashifal clicks: only links to a tool count, so a move to a sign's page is invisible", _JS,
     "if (!marked && !rashifal && !isToolPath(url.pathname)) return;", "if (!marked && !isToolPath(url.pathname)) return;", _ANY),
    ("rashifal clicks: the Hindi pages are not counted", _JS,
     r"var RASHIFAL_PAGES = /^(\/hi)?\/rashifal(\/|$)/;", r"var RASHIFAL_PAGES = /^\/rashifal(\/|$)/;", _ANY),
    ("rashifal clicks: a jump within the page counts as a move", _JS,
     "if (rashifal && samePath(url.pathname, location.pathname)) return;", "if (false) return;",
     "test_a_jump_within_a_rashifal_page_is_not_a_move"),
    ("rashifal clicks: a trailing slash makes the same page a different one", _JS,
     r"return a.replace(/\/+$/, '') === b.replace(/\/+$/, '');", "return a === b;",
     "test_a_jump_within_a_rashifal_page_is_not_a_move"),
    ("rashifal clicks: the page's own title block is read as the site's menu", _JS,
     "if (a.closest(CHROME_SELECTOR) && !(rashifal && inPageTitle(a))) return;", "if (a.closest(CHROME_SELECTOR)) return;", _TITLE),
    ("rashifal clicks: a menu inside the title block counts", _JS,
     "h.closest('main') && !a.closest('nav') && !a.closest('footer')", "h.closest('main')", _TITLE),
    ("rashifal clicks: a Learn article's title block starts to count", _JS,
     "!(rashifal && inPageTitle(a))", "!inPageTitle(a)", "test_a_learn_page_title_block_still_does_not_count"),
    ("rashifal clicks: a saved chart's address, which opens it, is sent", _JS,
     "if (PRIVATE_PATH.test(url.pathname)) return;", "if (false) return;", _PRIVATE),
]
