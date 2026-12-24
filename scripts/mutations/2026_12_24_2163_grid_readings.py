"""#2163: the hub's 12 readings come from the stored day, each its own, through the single route's
gate, and a page view never fails or reaches the LLM. tests/test_rashifal_grid_readings.py."""

_D = "src/astro_ai/rashifal_derive.py"
_R = "src/astro_ai/routes/rashifal.py"
_T = "src/astro_ai/templates/rashifal_grid.html"

MUTATIONS = [
    ("#2163: derive_all_readings stops applying the single route's quality gate",
     _D,
     '            ok, reason = llm_providers.passes_quality(body, "rashifal_single")\n'
     '            if not ok:\n'
     '                log.warning("rashifal derive: section %d/%s fails the gate (%s)", idx, lang, reason)\n'
     '                continue\n',
     "",
     "test_derive_all_drops_a_body_the_single_gate_would_refuse"),
    ("#2163: derive_all_readings lets a derive failure out as a 500",
     _D,
     '        log.warning("rashifal derive_all failed for lang=%s (swallowed)", lang, exc_info=True)\n'
     '        return {}\n',
     '        log.warning("rashifal derive_all failed for lang=%s (swallowed)", lang, exc_info=True)\n'
     '        raise\n',
     "test_derive_all_never_raises"),
    ("#2163: the hub fills a missing sign from the sign before it",
     _R, "        body = stored.get(idx)\n", "        body = stored.get(idx) or stored.get(idx - 1)\n",
     "test_a_missing_sign_is_skipped_in_the_context"),
    ("#2163: the Hindi hub links the sign pages without the /hi prefix",
     _R, "    prefix = _lang_prefix(lang, request.url.path)\n    readings = []",
     '    prefix = ""\n    readings = []',
     "test_hi_grid_context_has_hindi_names_and_hi_links"),
    ("#2163: the hub stops splitting the opening from the rest",
     _R, 'opening, _, rest = body.strip().partition("\\n\\n")',
     'opening, rest = body.strip(), ""',
     "test_a_reading_is_split_on_its_first_blank_line"),
    ("#2163: the hub puts the signs in reverse classical order",
     _R, "for idx, slug in enumerate(RASHI_CANONICAL_SLUGS):\n        body = stored.get(idx)",
     "for idx, slug in reversed(list(enumerate(RASHI_CANONICAL_SLUGS))):\n        body = stored.get(idx)",
     "test_grid_context_has_twelve_readings_in_classical_order"),
    ("#2163: the readings block is never rendered",
     _T, "  {% if readings %}\n  <section aria-labelledby", "  {% if false %}\n  <section aria-labelledby",
     "test_hi_grid_serves_twelve_linked_hindi_readings_in_order"),
    ("#2163: the readings block renders even on a missing day",
     _T, "  {% if readings %}\n  <section aria-labelledby", "  {% if true %}\n  <section aria-labelledby",
     "test_missing_day_renders_cards_and_no_readings_block"),
    ("#2163: the reading is marked |safe",
     _T, "{{ r.opening }}</p>", "{{ r.opening | safe }}</p>",
     "test_a_reading_is_escaped_in_the_served_html"),
    ("#2163: the rest of the reading is dropped from the HTML",
     _T, "{{ r.rest }}</div>", "</div>",
     "test_opening_is_visible_and_the_rest_is_in_the_html_inside_details"),
    ("#2163: the sign heading stops linking to the sign page",
     _T, '<a href="{{ r.href }}" class="text-bhagya-sindoor hover:underline">',
     '<a class="text-bhagya-sindoor hover:underline">',
     "test_hi_grid_serves_twelve_linked_hindi_readings_in_order"),
    ("#2163: every article is titled by the first sign's reading",
     _T, '<article id="{{ r.slug }}"', '<article id="aries"',
     "test_each_marker_sits_in_its_own_sign_article"),
    ("#2163: the Hindi card placeholder goes back to English",
     _T, "{{ t(lang, 'rashifal_card_busy') }}", "Reading today's sky…",
     "test_hi_card_faces_and_placeholder_have_no_english"),
    ("#2163: the Hindi card face shows the English name again",
     _T, "          {% if lang == 'hi' %}\n          <div class=\"font-marcellus text-lg sm:text-xl text-bhagya-ink\">{{ t(lang, 'rashi_name_' ~ slug) }}</div>\n          {% else %}",
     "          {% if false %}\n          <div class=\"font-marcellus text-lg sm:text-xl text-bhagya-ink\">{{ t(lang, 'rashi_name_' ~ slug) }}</div>\n          {% else %}",
     "test_hi_card_faces_and_placeholder_have_no_english"),
    ("#2163: the Hindi meta description claims 12 readings on a page with none",
     _T, "{% if readings %}आज का राशिफल — {{ today_pretty }}। सभी 12", "{% if true %}आज का राशिफल — {{ today_pretty }}। सभी 12",
     "test_hi_meta_and_intro_never_say_padhai_dekhen"),
    ("#2163: the wrong Hindi phrase returns to the intro",
     _T, "अपनी राशि पर क्लिक करें और आज का राशिफल देखें। सभी 12 राशियों के लिए मुफ़्त, कोई साइनअप नहीं।\n      {% else %}",
     "अपनी राशि पर क्लिक करें और आज के लिए पढ़ाई देखें। सभी 12 राशियों के लिए मुफ़्त, कोई साइनअप नहीं।\n      {% else %}",
     "test_hi_meta_and_intro_never_say_padhai_dekhen"),
]
