"""A written reading says about Sade Sati, remedies and names only what the chart and our sources say (2026-12-30)."""

_G = "src/astro_ai/reading_guard.py"
_D = "src/astro_ai/dasha_remedies.py"
_L = "src/astro_ai/llm.py"
_R = "src/astro_ai/routes/"
_P = "src/astro_ai/prompts/"
_OUT = "test_a_chart_outside_sade_sati_is_never_told_of_it"
_MATCH = "test_a_match_reading_says_nothing_the_match_did_not_check"
_DASHA = "test_the_dasha_remedies_come_from_our_sources"

MUTATIONS = [
    ("reading guard: Sade Sati in Hindi passes", _G, r'[\s-]*साती|शनि की साती"', r'[\s-]*सातीX|शनि की साती"',
     "test_every_way_of_naming_sade_sati_is_taken_out"),
    ("reading guard: a heading stays over an empty space", _G,
     "if not under or _HEADING.match(under):\n                continue", "if not under or _HEADING.match(under):\n                pass",
     "test_a_heading_left_with_nothing_under_it_goes_too"),
    ("reading guard: the tradition gets our own 5/9 rule", _G,
     "return bool(_BHAKOOT.search(sentence)) or not _SOURCED_CONCERN.search(sentence)", "return False",
     "test_our_own_bhakoot_rule_is_not_given_to_the_tradition"),
    ("reading guard: the model's own link stays beside ours", _G,
     'body = _logged(drop_sentences(text, _LEARN.search), "own_link", route)', "body = text",
     "test_the_closing_link_is_chosen_by_code"),
    ("today: the page trusts the model about Sade Sati", _R + "today.py", "if not flags.sade_sati:", "if False:", _OUT),
    ("outlook: the page trusts the model about Sade Sati", _R + "outlook.py", "if not flags.sade_sati:", "if False:", _OUT),
    ("today: Sade Sati is taken out of a chart that is in it", _R + "today.py", "if not flags.sade_sati:", "if True:",
     "test_a_chart_in_sade_sati_still_is"),
    ("yearly: a late December reading links the old year's transits", _R + "outlook.py", "timedelta(days=events_days // 2)",
     "timedelta(days=0)", _OUT),
    ("kundli: a saved reading is shown uncorrected", _R + "kundli.py", "return parse_natal_reading(text if in_sade_sati else",
     "return parse_natal_reading(text if True else", "test_a_saved_kundli_reading_is_corrected_when_it_is_shown"),
    ("dasha: the model's mantra is shown", _R + "dasha.py",
     'reading_guard.without_mantras_or_gems(reading_guard.without_sade_sati(body, "dasha"), "dasha")',
     'reading_guard.without_sade_sati(body, "dasha")', _DASHA),
    ("dasha: the model's own remedies stand beside ours", _R + "dasha.py", "if not _REMEDY_TITLE.search(s[0])]", "]", _DASHA),
    ("dasha: remedies under a new title stand beside ours", _R + "dasha.py", "kept = kept[:_PARTS_BEFORE_REMEDIES]", "pass", _DASHA),
    ("dasha: no remedies are added", _R + "dasha.py", "    if sections and remedies:", "    if False:", _DASHA),
    ("dasha remedies: Saturn gets a grain the source gives to the Moon", _D, '("sesame seeds", "तिल")', '("rice", "तिल")',
     "test_a_row_says_what_the_source_says"),
    ("dasha remedies: Saturn's mantra is written with another planet's sound", _D, "ॐ प्रां प्रीं प्रौं सः शनैश्चराय नमः",
     "ॐ ब्रां ब्रीं ब्रौं सः शनैश्चराय नमः", "test_the_devanagari_mantra_is_the_one_in_the_source"),
    ("match: Sade Sati may be named", _R + "matching.py",
     'narrative_text = reading_guard.without_sade_sati(narrative_text, "matching")', "pass", _MATCH),
    ("match: the model is not told that the 5/9 rule is ours", _L,
     "_OWN_BHAKOOT_RULE if guna.bhakoot_dosha.convention_only else", "_OWN_BHAKOOT_RULE if False else", _MATCH),
    ("match: a classical Bhakoot is called our own rule", _L,
     "_OWN_BHAKOOT_RULE if guna.bhakoot_dosha.convention_only else", "_OWN_BHAKOOT_RULE if True else",
     "test_a_classical_bhakoot_is_not_called_our_own_rule"),
    ("readings: a link to an article that does not exist is shown", _R + "deps.py",
     "any(slug not in _ARTICLE_TITLE_BY_SLUG for slug in _LEARN_SLUG.findall(s))", "False", _MATCH),
    ("match prompt: the guide link opens nothing", _P + "matching.txt", "/learn/kundali-matching-ashtakoot/",
     "/learn/kundali-matching-guide/", "test_every_article_a_prompt_names_exists"),
    ("learn: the short address of the matching guide is a 404 again", _R + "learn.py",
     "for _alias, _slug in learn_registry.ALSO_KNOWN_AS.items():", "for _alias, _slug in ():",
     "test_the_address_in_older_match_readings_opens_the_article"),
    ("readings: an article's other name is not turned into its own", _R + "deps.py",
     "learn_registry.ALSO_KNOWN_AS.get(m.group(1), m.group(1))", "m.group(1)", _MATCH),
    ("match prompt: an example names a person", _P + "matching.txt", "Never write any other name for them.",
     'For example: "Anuj may find...".', "test_no_prompt_uses_a_persons_name_as_an_example"),
    ("ask: an answer brings up a Sade Sati the chart is not in", _L, "not flags.sade_sati and not asked:", "False:",
     "test_an_answer_brings_up_sade_sati_only_when_it_is_true_or_asked"),
    ("ask: a remedy question gets no sources", _L, 'return f"{block}\\n\\n" if block else ""', 'return ""',
     "test_a_question_about_remedies_is_answered_from_our_sources"),
    ("matching page: a shared Nadi is said to be cancelled", "src/astro_ai/templates/matching.html",
     "and nothing gives those points back.", "unless it is cancelled.",
     "test_the_matching_page_gives_no_nadi_points_back_and_promises_no_links"),
]
