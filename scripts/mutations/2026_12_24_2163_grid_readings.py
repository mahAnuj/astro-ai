"""#2163: the hub's 12 readings come from the stored day, each its own, through the single route's
gate, and a page view never fails or reaches the LLM. tests/test_rashifal_grid_readings.py."""

_D = "src/astro_ai/rashifal_derive.py"
_R = "src/astro_ai/routes/rashifal.py"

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
]
