"""Mutation rows: the Hindi home page, footer, bottom bar and birth form (owner, 2026-12-26).

Tests: tests/test_hindi_shared_parts.py.
"""
_INDEX = "src/astro_ai/templates/index.html"
_BASE = "src/astro_ai/templates/base.html"
_BAR = "src/astro_ai/templates/_tab_bar.html"
_STRIP = "src/astro_ai/templates/_panchang_strip.html"
_KUNDLI = "src/astro_ai/routes/kundli.py"
_CHART = "src/astro_ai/chart.py"
_I18N = "src/astro_ai/i18n.py"
_HOME = "test_the_hindi_home_page_has_no_english_left_in_it"
_SHARED = "test_the_footer_and_the_bottom_bar_are_in_hindi_on_every_hindi_page"
_DAILY = "test_the_rashifal_links_open_the_daily_page_in_the_readers_language"
_SHORT = "test_the_hindi_form_button_stays_on_a_short_laptop_screen"

MUTATIONS = [
    ("Hindi home: the birth form's heading goes back to English", _INDEX,
     "{% if lang == 'hi' %}अपना जन्म विवरण भरें{% else %}Start with your birth details{% endif %}", "Start with your birth details", _HOME),
    ("Hindi home: a placeholder goes back to English, where no visible text shows it", _INDEX,
     "{% if lang == 'hi' %}जैसे मुंबई, भारत{% else %}e.g. Mumbai, India{% endif %}", "e.g. Mumbai, India", _HOME),
    ("Hindi home: an unnamed saved chart is called "Saved chart" again", _INDEX,
     """{{ active.name if active.name else ('सहेजी हुई कुंडली' if lang == 'hi' else 'Saved chart') }}""",
     """{{ active.name if active.name else 'Saved chart' }}""",
     "test_a_hindi_reader_with_saved_charts_gets_the_chart_list_in_hindi"),
    ("Hindi home: the Rashifal card opens the English daily page", _INDEX,
     """hindi_url("/rashifal") if lang == 'hi' else "/rashifal\"""", '"/rashifal"',
     "test_the_hindi_home_cards_open_the_hindi_pages_where_one_exists"),
    ("Hindi home: the form button is cut on a short laptop screen again", _INDEX,
     "@media (min-width: 1024px) and (max-height: 700px) {", "@media (min-width: 1024px) and (max-height: 100px) {", _SHORT),
    ("footer: a link label goes back to English on Hindi pages", _BASE,
     "{% if lang == 'hi' %}गोपनीयता नीति{% else %}Privacy Policy{% endif %}", "Privacy Policy", _SHARED),
    ("footer: Hindi readers are sent to the English daily page", _BASE,
     "{{ hindi_url('/rashifal') if lang == 'hi' else '/rashifal' }}", "/rashifal", _DAILY),
    ("Hindi pages: the letters are spaced apart again", _BASE,
     '  html[lang="hi"] [class*="tracking-"]:not([lang="sa"]) { letter-spacing: normal; }\n', "",
     "test_hindi_letters_are_not_spaced_apart"),
    ("bottom bar: the labels are English on Hindi pages", _BAR,
     "{{ _hindi[href] if lang == 'hi' else label }}", "{{ label }}", _SHARED),
    ("bottom bar: the Rashifal tab opens the English daily page", _BAR,
     "((lang == 'hi' and hindi_url(href)) or href)", "href", _DAILY),
    ("bottom bar: no tab is current on the Hindi daily page", _BAR,
     "{% set _path = strip_hi_prefix(request.url.path) %}", "{% set _path = request.url.path %}",
     "test_the_rashifal_tab_is_the_current_one_on_the_hindi_daily_page"),
    ("top strip: the weekday goes back to English", _STRIP,
     "{{ panchang_name(panchang_strip.weekday, lang) }}", "{{ panchang_strip.weekday }}", "test_the_top_strip_is_in_hindi"),
    ("top strip: a nakshatra has no Hindi form", _I18N,
     '"Ashlesha": "आश्लेषा", ', "", "test_every_name_in_the_top_strip_has_a_hindi_form"),
    ("birth form error: a Hindi reader gets the English text", _KUNDLI,
     'if lang == "hi" and err.kind in _CHART_ERROR_KEYS:', "if False:", "test_a_birth_form_error_is_in_hindi"),
    ("birth form error: an unknown place loses its kind", _CHART,
     'kind="place", place=place,', 'kind="", place=place,', "test_the_place_lookup_says_which_failure_it_was"),
]
