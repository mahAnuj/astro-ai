"""Mutation rows: the last parts a Hindi reader still met in English (owner, 2026-12-26).

Tests: tests/test_last_english_parts_in_hindi.py.
"""
_T = "src/astro_ai/templates/"
_SINGLE = "test_the_hindi_sign_page_names_the_planets_and_the_colour_in_hindi"
_CARD = "test_the_opened_card_on_the_hindi_page_is_in_hindi"
_LANDING = "test_the_hindi_kundli_page_without_a_chart_has_no_english_left_in_it"
_BOXES = "test_the_sign_in_and_install_boxes_are_in_hindi"

MUTATIONS = [
    ("last English parts: the sign page names the planets in English", _T + "rashifal_single.html",
     "{{ planet_name(e.planet, lang) }}", "{{ e.planet }}", _SINGLE),
    ("last English parts: the sign page gives the colour in English", _T + "rashifal_single.html",
     "{{ day_colour_name(panchang_strip.day_color, lang) }}", "{{ panchang_strip.day_color }}", _SINGLE),
    ("last English parts: one weekday's colour has no Hindi form", "src/astro_ai/i18n.py",
     '"Blue or Black": "नीला या काला", ', "", "test_every_day_colour_has_its_own_hindi_form"),
    ("last English parts: the opened card gives the colour in English", _T + "_rashifal_card_content.html",
     "{{ day_colour_name(panchang_strip.day_color, lang) }}", "{{ panchang_strip.day_color }}", _CARD),
    ("last English parts: the opened card shares an English line", _T + "_rashifal_card_content.html",
     "t(lang, 'rashifal_single_share',", "t('en', 'rashifal_single_share',", _CARD),
    ("last English parts: /kundli shows a Hindi reader the English page", _T + "kundli_landing.html",
     "{% if lang == 'hi' %}\n  {% include \"hi/_kundli_landing_body.html\" %}", "{% if false %}", _LANDING),
    ("last English parts: the Hindi questions are gone", _T + "kundli_landing.html",
     "      {% if lang == 'hi' %}\n      {% set faqs = [", "      {% if false %}\n      {% set faqs = [", _LANDING),
    ("last English parts: the Hindi page loses an article", _T + "hi/_kundli_landing_body.html",
     '        ("/learn/sade-sati/", "साढ़े साती: शनि के साढ़े सात साल", "आरोही, मध्य और अवरोही चरण, और हर चरण आपसे क्या माँगता है।"),\n', "",
     "test_the_kundli_page_is_the_same_page_in_both_languages"),
    ("last English parts: the reader is not told the articles are in English", _T + "hi/_kundli_landing_body.html",
     "ये लेख अभी अंग्रेज़ी में हैं।", "", "test_a_link_from_the_hindi_kundli_page_to_an_english_article_says_so"),
    ("last English parts: the Hindi answer on stored data drops the public link", _T + "kundli_landing.html",
     "एक सार्वजनिक लिंक पर", "अलग से", "test_the_hindi_questions_say_the_same_in_the_page_and_in_its_data"),
    ("last English parts: the sign-in box keeps its English line on data", _T + "base.html",
     "Google से हमें केवल आपका ईमेल और नाम मिलता है।", "We only receive your email + name from Google.", _BOXES),
    ("last English parts: the install line is put in in English", _T + "base.html",
     "होम स्क्रीन पर जोड़ें: देखे हुए पन्ने बिना इंटरनेट भी खुलते हैं, और विज्ञापन नहीं हैं।", "Add to your home screen", _BOXES),
    ("last English parts: the Hindi sign-in box promises unlimited charts", _T + "base.html",
     "10 तक कुंडलियाँ सहेजें", "जितनी चाहें कुंडलियाँ सहेजें", "test_the_hindi_sign_in_box_promises_only_the_charts_an_account_holds"),
    ("last English parts: the Hindi box reports to another handler", _T + "base.html",
     'data-callback="handleGoogleSignIn"', 'data-callback="handleGoogleSignIn{{ lang }}"', "test_sign_in_works_the_same_in_both_languages"),
    ("last English parts: the Hindi Google button goes back to Google's wrong words", _T + "base.html",
     "{% if lang == 'hi' %}continue_with{% else %}", "{% if false %}continue_with{% else %}",
     "test_sign_in_works_the_same_in_both_languages"),
    ("last English parts: the English Google button changes its words too", _T + "base.html",
     "continue_with{% else %}signin_with", "continue_with{% else %}continue_with",
     "test_sign_in_works_the_same_in_both_languages"),
    ("last English parts: the home title is Hindi for everyone", _T + "index.html",
     "{% block title %}{% if lang == 'hi' %}", "{% block title %}{% if true %}",
     "test_the_home_title_is_hindi_for_a_hindi_reader_and_unchanged_for_everyone_else"),
]
