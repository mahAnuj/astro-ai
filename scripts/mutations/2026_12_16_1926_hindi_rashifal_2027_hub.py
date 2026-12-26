"""#1926: /hi/rashifal/2027 (until 2026-12-26 /hi/learn/rashifal-2027/) -- the published entry and the route.

Each row removes one of those and names a test that does not need the Hindi template. The rows from "the Hindi grid" down break the
Hindi template and the grid link (added with the template, by the frontend step)."""

_P = "src/astro_ai/hindi_pages.py"
_H = "src/astro_ai/routes/hindi.py"

_PURE = "test_hindi_url_and_hreflang_keep_a_learn_pages_trailing_slash"
_ROUTE = "test_the_hindi_learn_hub_route_serves_its_own_template_in_hindi"
_TPL = "src/astro_ai/templates/hi/rashifal-2027.html"
_TABLE = "src/astro_ai/templates/hi/rashifal-2027-planets.html"
_GRID = "src/astro_ai/templates/rashifal_grid.html"

MUTATIONS = [
    # The page moved to /hi/rashifal/2027 on 2026-12-26 and with it went the /learn/ slash special case: the five rows that
    # removed one half of that case (hindi_url, POST /lang, the two hreflang hrefs, the slash-less redirect, the canonical-form
    # check) were retired with the code. The redirects that replaced it are in 2026_12_26_rashifal_2027_page.py.
    ("#1926: the Hindi Rashifal 2027 page is dropped from the published set",
     _P,
     '        + ["/rashifal/2027"]\n',
     "        + []\n",
     _PURE),
    ("#1926: ?lang=hi on the page no longer reaches the Hindi twin (the published entry is gone)",
     _P,
     '        + ["/rashifal/2027"]\n',
     "        + []\n",
     "test_lang_param_redirects_to_the_hindi_url"),
    ("#1926: the Hindi route is not registered (the per-sign route would answer 404)",
     _H,
     '@router.get("/hi/rashifal/2027", response_class=HTMLResponse)',
     '@router.get("/hi/rashifal/2027-removed", response_class=HTMLResponse)',
     _ROUTE),
    ("#1926: the Hindi route stops forcing Hindi",
     _H,
     '    _force_hindi(request)\n    return _keep_hindi(request, templates.TemplateResponse(request, "hi/rashifal-2027.html"',
     '    return _keep_hindi(request, templates.TemplateResponse(request, "hi/rashifal-2027.html"',
     _ROUTE),
    ("#1926: the Hindi route renders the English page's template",
     _H,
     'templates.TemplateResponse(request, "hi/rashifal-2027.html", {"lang": _lang(request)})',
     'templates.TemplateResponse(request, "learn/rashifal-2027.html", {"lang": _lang(request)})',
     _ROUTE),
    ("#1926: the Hindi /hi/rashifal grid links the English hub",
     _GRID,
     "hindi_url('/rashifal/2027') if lang == 'hi' else",
     "'/rashifal/2027' if lang == 'hi' else",
     "test_rashifal_grid_links_the_hub_in_english_only"),
    ("#1926: the Hindi hub's Aries Rahu cell says unfavourable-for-favourable (a pasted cell edited by hand)",
     _TABLE,
     '<td class="py-2">राहु भाव 10 अनुकूल नहीं<br>केतु भाव 4 अनुकूल नहीं</td>',
     '<td class="py-2">राहु भाव 10 अनुकूल<br>केतु भाव 4 अनुकूल नहीं</td>',
     "test_the_hindi_table_says_what_the_english_table_says"),
    ("#1926: the Hindi hub's Aries Saturn change date drifts by a month",
     _TABLE,
     "भाव 1 अनुकूल नहीं, 3 जून से, साढ़े साती मध्य चरण",
     "भाव 1 अनुकूल नहीं, 3 जुलाई से, साढ़े साती मध्य चरण",
     "test_every_hindi_saturn_and_jupiter_period_matches_the_ephemeris"),
    ("#1926: the Hindi hub's Sade Sati sentence names Aquarius's window against Taurus's",
     _TABLE,
     "3 जून से 20 अक्टूबर तक कुम्भ राशि साढ़े साती से बाहर है। साढ़े साती का अर्थ",
     "3 जून से 20 अक्टूबर तक वृषभ राशि साढ़े साती से बाहर है। साढ़े साती का अर्थ",
     "test_the_hindi_page_pins_who_is_in_sade_sati_in_one_sentence"),
    ("#1926: the Hindi hub's Article JSON-LD claims the English URL",
     _TPL,
     '    "url": "{{ site_url }}/hi/rashifal/2027",',
     '    "url": "{{ site_url }}/rashifal/2027",',
     "test_hindi_structured_data_claims_the_hindi_url_and_never_the_english_one"),
    ("#1926: the Hindi hub's Article JSON-LD says English",
     _TPL,
     '"inLanguage": "hi",',
     '"inLanguage": "en",',
     "test_hindi_structured_data_claims_the_hindi_url_and_never_the_english_one"),
    ("#1926: a sentence of English prose lands in the Hindi hub's <main>",
     _TABLE,
     "<p>चंद्र राशि का पृष्ठ एक ही राशि में जन्मे",
     "<p>This paragraph is plain English prose on an indexed Hindi page. चंद्र राशि का पृष्ठ एक ही राशि में जन्मे",
     "test_hindi_main_has_no_english_prose_and_is_mostly_devanagari"),
    ("#1926: the Hindi hub's modern-usage sentence loses its label",
     _TABLE,
     "आधुनिक प्रचलन में चंद्र राशि से शनि के आठवें भाव को अष्टम शनि",
     "चंद्र राशि से शनि के आठवें भाव को अष्टम शनि",
     "test_hindi_sade_sati_and_modern_flags_follow_saturns_house"),
]
