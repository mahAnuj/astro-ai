"""2026-12-30: home, Kundli, Matching and today's Panchang have Hindi addresses of their own."""

_R = "src/astro_ai/routes/hindi.py"
_P = "src/astro_ai/hindi_pages.py"
_T = "src/astro_ai/templates/"
_LINKS = "test_a_hindi_page_links_the_hindi_address_of_every_page_that_has_one"
_DATA = "test_the_page_data_names_the_hindi_addresses"

MUTATIONS = [
    ("Hindi four pages: today's panchang leaves the published list", _P,
     '["/", "/kundli", "/matching", "/panchang"]', '["/", "/kundli", "/matching"]',
     "test_the_sitemap_offers_the_four_and_no_dated_hindi_panchang"),
    ("Hindi four pages: the home page's language tag names /hi/, which redirects", _P,
     'hi = f"{base}{hindi_url(english)}"', 'hi = f"{base}{_HI_PREFIX}{english}"',
     "test_both_languages_carry_the_same_three_tags_with_exact_addresses"),
    ("Hindi four pages: links stay English for a Hindi reader", _P,
     'return (hindi_url(path) if lang == "hi" else None) or path', "return path", _LINKS),
    ("Hindi four pages: links turn Hindi for an English reader", _P,
     'return (hindi_url(path) if lang == "hi" else None) or path', "return hindi_url(path) or path",
     "test_an_english_page_links_no_hindi_address"),
    ("Hindi four pages: /hi/kundli is served in the reader's stored language", _R,
     "async def hindi_kundli(request: Request) -> HTMLResponse:\n    _force_hindi(request)\n",
     "async def hindi_kundli(request: Request) -> HTMLResponse:\n",
     "test_each_hindi_address_is_a_hindi_page_that_names_itself"),
    ("Hindi four pages: the Hindi match form's result is in the reader's stored language", _R,
     "dependencies=[Depends(_force_hindi)])", "dependencies=[])",
     "test_the_hindi_matching_form_gives_a_hindi_result"),
    ("Hindi four pages: the Hindi home forgets which tool asked for a chart", _R,
     "_home.index(request, needs_chart)", "_home.index(request, None)",
     "test_the_hindi_home_says_which_tool_asked_for_a_chart"),
    ("Hindi four pages: the Hindi panchang forgets the city", _R,
     "_panchang.panchang_page(request, city)", '_panchang.panchang_page(request, "")',
     "test_the_hindi_panchang_changes_city_in_hindi"),
    ("Hindi four pages: every date gets a Hindi address, a second calendar with no end", _P,
     "    english = english_url(path)\n    if english not in _published():\n        return None\n",
     '    english = english_url(path)\n    if english not in _published() and not english.startswith("/panchang/"):\n        return None\n',
     "test_no_dated_page_has_a_hindi_address"),
    ("Hindi four pages: the home page's description is English again", _T + "index.html",
     "{% block meta_description %}{% if lang == 'hi' %}", "{% block meta_description %}{% if false %}",
     "test_each_hindi_address_is_a_hindi_page_that_names_itself"),
    ("Hindi four pages: the Hindi kundli's data names the English page", _T + "kundli_landing.html",
     '{% set tool_url = lang_prefix ~ "/kundli" %}', '{% set tool_url = "/kundli" %}', _DATA),
    ("Hindi four pages: an English address with Hindi chosen claims the Hindi one", _T + "kundli_landing.html",
     "{% set lang_prefix = lang_prefix_for(lang, request.url.path) %}", "{% set lang_prefix = '/hi' if lang == 'hi' else '' %}",
     "test_hindi_by_choice_at_an_english_address_still_says_it_is_that_address"),
    ("Hindi four pages: the footer sends a Hindi reader to the English Matching page", _T + "base.html",
     """<li><a href="{{ url_in(lang, '/matching') }}\"""", '<li><a href="/matching"', _LINKS),
    ("Hindi four pages: the email box covers the empty Hindi Matching form", _T + "_subscribe_modal.html",
     "      /^(\\/hi)?\\/kundli(\\/|$)/,\n      /^(\\/hi)?\\/matching(\\/|$)/,\n",
     "      /^(\\/hi)?\\/kundli(\\/|$)/,\n      /^\\/matching(\\/|$)/,\n",
     "test_every_published_hindi_page_whose_english_twin_shows_interest_shows_it_too"),
]
