"""#1926: /hi/learn/rashifal-2027/ -- the published entry, the /learn/ trailing slash, and the route.

A /learn/ page is canonical WITH its slash and every other published path WITHOUT it, and `_normalise`
strips it, so the slash is put back by hand in `hindi_url` and in `hreflang_alternates`. Each row removes
one of those (or the published entry, or the route) and names a test that does not need the Hindi
template, so it is red-able before the template exists. Rows that break the Hindi template, the grid link
or the sitemap line are added with the template."""

_P = "src/astro_ai/hindi_pages.py"
_H = "src/astro_ai/routes/hindi.py"

_PURE = "test_hindi_url_and_hreflang_keep_a_learn_pages_trailing_slash"
_ROUTE = "test_the_hindi_learn_hub_route_serves_its_own_template_in_hindi"

MUTATIONS = [
    ("#1926: the Hindi rashifal-2027 hub is dropped from the published set",
     _P,
     '        + ["/learn/rashifal-2027"]\n',
     "        + []\n",
     _PURE),
    ("#1926: ?lang=hi on the hub no longer reaches the Hindi twin (the published entry is gone)",
     _P,
     '        + ["/learn/rashifal-2027"]\n',
     "        + []\n",
     "test_lang_param_redirects_to_the_hindi_url"),
    ("#1926: hindi_url drops the /learn/ trailing slash, so every switch costs a second hop",
     _P,
     '        return _HI_PREFIX + english + "/"\n',
     "        return _HI_PREFIX + english\n",
     _PURE),
    ("#1926: POST /lang sends a reader to the slash-less Hindi hub URL",
     _P,
     '        return _HI_PREFIX + english + "/"\n',
     "        return _HI_PREFIX + english\n",
     "test_post_lang_hi_from_the_learn_hub_lands_on_the_slashed_twin"),
    ("#1926: the English hreflang href loses the hub's trailing slash",
     _P,
     '    en = f"{base}{english}{slash}"\n',
     '    en = f"{base}{english}"\n',
     _PURE),
    ("#1926: the Hindi hreflang href loses the hub's trailing slash",
     _P,
     '    hi = f"{base}{_HI_PREFIX}{english}{slash}"\n',
     '    hi = f"{base}{_HI_PREFIX}{english}"\n',
     _PURE),
    ("#1926: the slash-less hub URL, a redirect and not a page, gets hreflang",
     _P,
     '    if english.startswith("/learn/") and not slash:\n        return []\n',
     "",
     _PURE),
    ("#1926: the hub's trailing slash is no longer taken off before the canonical-form check",
     _P,
     '        path, slash = path[:-1], "/"\n',
     "        pass\n",
     _PURE),
    ("#1926: the Hindi hub route is not registered (a published path would 301 to itself)",
     _H,
     '@router.get("/hi/learn/rashifal-2027/", response_class=HTMLResponse)',
     '@router.get("/hi/learn/rashifal-2027-removed/", response_class=HTMLResponse)',
     _ROUTE),
    ("#1926: the Hindi hub route stops forcing Hindi",
     _H,
     '    _force_hindi(request)\n    return templates.TemplateResponse(request, "hi/rashifal-2027.html"',
     '    return templates.TemplateResponse(request, "hi/rashifal-2027.html"',
     _ROUTE),
    ("#1926: the Hindi hub route renders the English article's template",
     _H,
     'templates.TemplateResponse(request, "hi/rashifal-2027.html", {"lang": _lang(request)})',
     'templates.TemplateResponse(request, "learn/rashifal-2027.html", {"lang": _lang(request)})',
     _ROUTE),
]
