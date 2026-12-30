"""Mutation rows: the kundli result in Hindi, and readings without the prompt's marks (owner, 2026-12-26).

Tests: tests/test_hindi_kundli.py.
"""
_R = "src/astro_ai/templates/result.html"
_K = "src/astro_ai/kundli_hi.py"
_L = "src/astro_ai/llm.py"
_PAGE = "test_the_hindi_kundli_result_has_no_english_left_in_it"
_MARKS = "test_no_reading_shows_the_prompts_marks"
_ONLY = "test_only_the_marks_leave_the_text"

MUTATIONS = [
    ("Hindi kundli: the tiles print the sign and planet names in English", _R, "{{ chart_name(value, lang) }}", "{{ value }}", _PAGE),
    ("Hindi kundli: a yoga's effect goes back to English", _R, "{{ rule_text(y.effect, lang) }}", "{{ y.effect }}", _PAGE),
    ("Hindi kundli: a yoga's name goes back to English", _R, "{{ yoga_name(y.name, lang) }}", "{{ y.name }}", _PAGE),
    ("Hindi kundli: the chart drawing prints English letters", "src/astro_ai/templates/_diamond_labels.html",
     "{{ chart_short(p[0], lang) }}", "{{ p[0] }}", _PAGE),
    ("Hindi kundli: the dasha strip names the current planet in English", "src/astro_ai/templates/_dasha_timeline.html",
     "{{ planet_name(dasha.mahadasha.lord, lang) }}", "{{ dasha.mahadasha.lord }}", _PAGE),
    ("Hindi kundli: the Rashifal button opens the English page", _R,
     """<a href="{{ hindi_url('/rashifal') if lang == 'hi' else '/rashifal' }}#""", '<a href="/rashifal#',
     "test_the_rashifal_button_opens_the_page_in_the_readers_language"),
    ("Hindi kundli: a yoga has no Hindi line", _K,
     '    ("Wealthy, intelligent, long-lived, victorious", "धनवान, बुद्धिमान, दीर्घायु, विजयी"),\n', "",
     "test_every_yoga_and_manglik_rule_has_a_hindi_form"),
    ("Hindi kundli: the note that the 6° limit is ours is lost", _K,
     "; 6° की सीमा हमारी है, उनकी नहीं, और कमज़ोर होने पर मतभेद है", "", "test_a_hindi_line_keeps_the_numbers_and_the_disclosures"),
    ("Hindi kundli: a planet has no short form of its own", _K, '"Sa": "श"', '"Sa": "शु"',
     "test_every_name_the_chart_prints_has_its_own_hindi_form"),
    ("Hindi kundli: the line before a Learn link stays in English", "src/astro_ai/routes/deps.py",
     'text = _FOR_MORE.sub("विस्तार से पढ़ें: ", text)', "pass",
     "test_a_hindi_reading_links_the_article_in_hindi_and_says_it_is_in_english"),
    ("readings: the page shows the reading as the model wrote it", "src/astro_ai/routes/kundli.py",
     "sections = _natal_sections(reading_text, sade_sati.is_active) if", "sections = parse_sectioned_reading(reading_text) if", _MARKS),
    ("readings: a shared copy shows the marks", "src/astro_ai/routes/kundli.py",
     "sections = _natal_sections(snap.reading_text, sade_sati.is_active)", "sections = parse_sectioned_reading(snap.reading_text)",
     "test_a_shared_hindi_kundli_has_no_english_left_in_it"),
    ("readings: a chapter tag with spaces inside is shown", _L, r'_CHAPTER_TAG = r"\[\s*(?:', r'_CHAPTER_TAG = r"\[(?:', _ONLY),
    ("readings: bold marks are shown", _L, r'(re.compile(r"\*\*|__|`"), ""),', "", _ONLY),
]
