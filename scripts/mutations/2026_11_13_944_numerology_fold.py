"""#944: /numerology keeps its first input above the mobile tab bar.

Each row re-breaks one part of the fix and names the test that must go red."""

MUTATIONS = [
    ("#944: the long lede is shown at every width again (7 lines push the form under the tab bar)",
     "src/astro_ai/templates/numerology.html",
     '<p class="hidden sm:block text-lg',
     '<p class="block text-lg',
     "test_long_lede_is_hidden_below_sm"),
    ("form first: the tradition note moves out from under the title",
     "src/astro_ai/templates/numerology.html",
     "  </header>\n  {{ tradition_note() }}\n",
     "  </header>\n",
     "test_the_tradition_note_stands_between_the_title_and_the_form"),
    ("#944: the tradition note is trimmed to hide its lead sentence",
     "src/astro_ai/templates/numerology.html",
     "<strong>Note:</strong> Numerology is a modern Western tradition, not classical Vedic Jyotish. <span",
     "<strong>Note:</strong> Numerology is a modern tradition. <span",
     "test_tradition_note_is_untouched_and_stays_visible"),
    ("#944: the short mobile lede shows at every width",
     "src/astro_ai/templates/numerology.html",
     '<p class="sm:hidden text-base leading-snug text-bhagya-muted mt-4">',
     '<p class="text-base leading-snug text-bhagya-muted mt-4">',
     "test_a_short_lede_shows_only_below_sm"),
]
