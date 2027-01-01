"""The reading guard's edges: a title is not a full stop, an idiom is not a stone, a figure we cannot source is not printed (2026-12-30, #2392)."""

_G = "src/astro_ai/reading_guard.py"
_M = "src/astro_ai/templates/matching.html"

MUTATIONS = [
    ("reading guard: Dr. ends a sentence", _G, r"(?<!\bDr\.)(?<!\bMr\.)", r"(?<!\bMr\.)",
     "test_an_abbreviation_does_not_end_a_sentence_in_a_removed_line"),
    ("reading guard: any 'gem of' is let through, not only the idiom", _G, r"\bgem(?:s|stones?)?\b(?! of a\b)", r"\bgem(?:s|stones?)?\b(?! of\b)",
     "test_a_gem_or_pearl_idiom_is_kept_and_a_stone_to_wear_is_not"),
    ("reading guard: any 'pearl of' is let through, not only the idiom", _G, r"\bpearls?\b(?! of wisdom\b)", r"\bpearls?\b(?! of\b)",
     "test_a_gem_or_pearl_idiom_is_kept_and_a_stone_to_wear_is_not"),
    ("matching: Ashtama Shani gets a figure the books do not give", _M,
     "Ashtama Shani (Saturn in the 8th from the Moon; a modern name, not found in the books we hold)",
     "Ashtama Shani (about 2.5 years)",
     "test_the_matching_page_gives_no_ashtama_figure_and_says_the_term_is_not_in_our_books"),
    ("kundli email: a reading for another chart is judged against the active one's state, not its own", "src/astro_ai/routes/kundli.py",
     "    sections = _natal_sections(kundli_reading.body, in_sade_sati)", "    sections = _natal_sections(kundli_reading.body, True)",
     "test_an_emailed_reading_for_another_chart_is_checked_against_that_chart"),
]
