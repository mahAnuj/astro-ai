"""Mutation rows: Panchang and Kundli Matching in Hindi, and two wrong English lines (owner, 2026-12-27).

Tests: tests/test_hindi_panchang_matching.py, and one in tests/test_matching_bhakoot_59_disclosure.py.
"""
_T = "src/astro_ai/templates/"
_P = _T + "panchang.html"
_R = _T + "matching_result.html"
_PAN = "test_the_hindi_panchang_page_has_no_english_left_in_it"
_FORM = "test_the_hindi_matching_form_has_no_english_left_in_it"
_RES = "test_the_hindi_matching_result_has_no_english_left_in_it"
_MARKS = "test_a_hindi_reading_shows_no_marks_and_links_the_article_in_hindi"

MUTATIONS = [
    ("Hindi panchang: the yoga is named in English", _P, "panchang_text(p.yoga_name, lang)", "p.yoga_name", _PAN),
    ("Hindi panchang: the day's colour is in English", _P, "{{ day_colour_name(p.day_color, lang) }}", "{{ p.day_color }}", _PAN),
    ("Hindi panchang: a festival's note is in English", _P, "{{ festival.note_hi }}", "{{ festival.note_en }}", _PAN),
    ("Hindi panchang: the Choghadiya names are in English", _P, "font-semibold\">{{ panchang_text(w.name, lang) }}</td>", "font-semibold\">{{ w.name }}</td>", _PAN),
    ("Hindi panchang: the text below the cards is the English one", _P,
     "{% if lang == 'hi' %}\n  {% include \"hi/_panchang_body.html\" %}", "{% if false %}", _PAN),
    ("Hindi panchang: the default city is in English", "src/astro_ai/panchang_hi.py", '{"Mumbai, India": "मुंबई, भारत"}', "{}", _PAN),
    ("Hindi panchang: the sentence under the heading is the English one", "src/astro_ai/routes/panchang.py",
     "        return _answer_snippet_hi(p, moon_info, city_display, pretty)\n", "        pass\n",
     "test_the_hindi_sentence_under_the_heading_carries_the_day"),
    ("Hindi panchang: the text calls Udveg neutral, against its own table", _P,
     "<strong>रोग / काल / उद्वेग</strong> वर्जित हैं; <strong>चर</strong>", "<strong>रोग / काल</strong> वर्जित हैं; <strong>उद्वेग / चर</strong>",
     "test_the_hindi_choghadiya_text_says_what_the_table_beside_it_says"),
    ("Hindi panchang: a karana's note has no Hindi form", "src/astro_ai/panchang_hi.py",
     '    "favourable for commerce and transactions": "वाणिज्य और लेन-देन के लिए अनुकूल",\n', "",
     "test_every_name_and_note_on_the_panchang_page_has_a_hindi_form"),
    ("Hindi panchang: a wrong date is refused in English", "src/astro_ai/routes/panchang.py",
     '"title": "तारीख़ सही नहीं है"', '"title": "Bad date"',
     "test_a_city_that_is_not_found_and_a_date_that_is_not_one_are_said_in_hindi"),
    ("Hindi matching: the text below the form is the English one", _T + "matching.html",
     "{% if lang == 'hi' %}\n  {% include \"hi/_matching_body.html\" %}", "{% if false %}", _FORM),
    ("Hindi matching: the page says a shared nakshatra earns the Nadi points back", _T + "hi/_matching_body.html",
     "और हम यह बताते हैं; अंक इससे नहीं बदलते।", "और पूरे 8 अंक मिलते हैं।",
     "test_the_hindi_page_promises_no_nadi_points_that_the_scoring_does_not_give"),
    ("Hindi matching: the koota notes are in English", _R, "{{ match_text(k.note, lang) }}", "{{ k.note }}", _RES),
    ("Hindi matching: the Mangal Dosh note is in English", _R, "{{ match_text(guna.mangal_dosh_note, lang) }}",
     "{{ guna.mangal_dosh_note }}", _RES),
    ("Hindi matching: the chart drawings print English letters", _R, "'#b45309', lang=lang) }}", "'#b45309') }}", _RES),
    ("Hindi matching: the positions line prints English letters", _T + "_chart_positions.html",
     "{{ chart_short(p[0], lang) }}", "{{ p[0] }}", _RES),
    ("Hindi matching: the total's footnote calls a 5/9 cancellation classical", _R,
     "परिहार उन शर्तों से हुआ है जो शुभ भाग्य इस पर लागू करता है", "परिहार शास्त्रीय शर्तों से हुआ है",
     "test_totals_footnote_does_not_call_a_five_nine_cancellation_classical"),
    ("Hindi matching: a note no longer says the 5/9 zero is Bhagya's own", "src/astro_ai/matching_hi.py",
     "दूरी को यहाँ 0 अंक देना शुभ भाग्य की अपनी परिपाटी है", "दूरी को यहाँ 0 अंक मिलते हैं",
     "test_a_hindi_note_keeps_what_the_page_says_about_its_own_rules"),
    ("Hindi matching: a koota has no Hindi note", "src/astro_ai/matching_hi.py",
     '    ("Same gana ({a}) — full harmony", "एक ही गण ({a}): पूरा सामंजस्य"),\n', "",
     "test_every_matching_note_has_a_hindi_form_with_the_same_numbers"),
    ("Hindi matching: a note with an unknown sentence is cut short", "src/astro_ai/matching_hi.py",
     "        else:\n            return text\n", '        else:\n            return " ".join(out)\n',
     "test_a_note_with_one_unknown_sentence_stays_whole_in_english"),
    ("Hindi matching: the reading links the article by its English title", _R, "linkify_learn(lang)", "linkify_learn", _MARKS),
    ("Hindi matching: the line before the link stays in English", "src/astro_ai/routes/deps.py", "|Learn more about", "", _MARKS),
    ("Hindi matching: a reading without headings is titled Reading", "src/astro_ai/routes/matching.py",
     'if title == "Reading" else', "if False else", _MARKS),
    ("Hindi matching: a place that is not found is said in English", "src/astro_ai/routes/matching.py",
     '"message": chart_error_message(err, lang),', '"message": str(err),', "test_a_place_that_is_not_found_is_said_in_hindi"),
    ("English /kundli: the example is born on 15 April again", _T + "kundli_landing.html", "born on 5 April with", "born on 15 April with",
     "test_the_english_kundli_example_has_the_sun_where_it_says"),
    ("English sign-in box: unlimited charts again", _T + "base.html", "Save up to 10 charts", "Save unlimited charts",
     "test_the_english_sign_in_box_promises_only_the_charts_an_account_holds"),
    ("Hindi matching: the reading's terms stay in English letters", "src/astro_ai/routes/matching.py",
     "reading_text(title, lang), reading_text(body, lang))", "title, body)",
     "test_the_terms_the_model_leaves_in_english_are_shown_in_hindi"),
    ("Hindi matching: a term is replaced inside a longer word or an address", "src/astro_ai/matching_hi.py",
     'r"(?![A-Za-z0-9/-])", re.I)', 'r"", re.I)', "test_a_reading_keeps_every_word_that_is_not_a_term"),
]
