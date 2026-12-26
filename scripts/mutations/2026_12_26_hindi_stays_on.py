"""Mutation rows: a reader who lands on a Hindi page stays in Hindi (owner, 2026-12-26).

Tests: tests/test_hindi_stays_on.py.
"""
_HI = "src/astro_ai/routes/hindi.py"
_LAND = "test_landing_on_a_hindi_page_keeps_the_next_pages_in_hindi"

MUTATIONS = [
    ("Hindi stays on: landing on a Hindi page remembers nothing", _HI,
     '        save_lang(response, "hi", request)\n', "", _LAND),
    ("Hindi stays on: the Rashifal 2027 page is left out", _HI,
     'return _keep_hindi(request, templates.TemplateResponse(request, "hi/rashifal-2027.html", {"lang": _lang(request)}))',
     'return templates.TemplateResponse(request, "hi/rashifal-2027.html", {"lang": _lang(request)})', _LAND),
    ("Hindi stays on: a Hindi link undoes a picked English", _HI,
     " and not has_lang(request)\n", "\n", "test_picking_english_wins_and_stays_after_another_hindi_page"),
    ("Hindi stays on: a page that does not exist writes the language", _HI,
     "response.status_code == 200 and ", "", "test_what_is_not_a_hindi_page_writes_nothing"),
    ("Hindi stays on: a shared cache may keep the answer that sets the cookie", _HI,
     '        _no_cdn_cache(response)\n', "", "test_no_shared_cache_may_keep_a_page_in_the_readers_language"),
]
