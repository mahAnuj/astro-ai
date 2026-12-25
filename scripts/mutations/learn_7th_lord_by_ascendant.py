"""#2191 -- the Ascendant-to-7th-lord table on /learn/7th-lord-placement-marriage-guide/ is pinned row by
row against chart.RASHI_LORDS. Each row edits one lord cell and names the test that must go red."""

_PAGE = "src/astro_ai/templates/learn/7th-lord-placement-marriage-guide.html"

MUTATIONS = [
    ("7th lord by Ascendant: the Leo-rising row says Sun instead of Saturn",
     _PAGE,
     'whitespace-nowrap">Leo</th><td class="py-2 pr-3 whitespace-nowrap">Aquarius</td><td class="py-2 whitespace-nowrap">Saturn</td>',
     'whitespace-nowrap">Leo</th><td class="py-2 pr-3 whitespace-nowrap">Aquarius</td><td class="py-2 whitespace-nowrap">Sun</td>',
     "test_every_row_is_the_opposite_sign_and_its_lord"),
    ("7th lord by Ascendant: the Capricorn-rising row says Mars instead of Moon",
     _PAGE,
     'whitespace-nowrap">Capricorn</th><td class="py-2 pr-3 whitespace-nowrap">Cancer</td><td class="py-2 whitespace-nowrap">Moon</td>',
     'whitespace-nowrap">Capricorn</th><td class="py-2 pr-3 whitespace-nowrap">Cancer</td><td class="py-2 whitespace-nowrap">Mars</td>',
     "test_every_row_is_the_opposite_sign_and_its_lord"),
    # --- #2220 Saturn block ---
    ("Saturn block: Cancer rising is paired with Aquarius instead of Capricorn",
     _PAGE,
     "Cancer rising (7th house Capricorn)",
     "Cancer rising (7th house Aquarius)",
     "test_saturn_block_names_both_ascendants_and_signs"),
    ("Saturn block: the link points at the 11th-house anchor",
     _PAGE,
     'href="#7th-lord-in-12th-house"',
     'href="#7th-lord-in-11th-house"',
     "test_saturn_block_links_to_the_twelfth_house_section"),
    ("Saturn block: the 12th-house anchor id is renamed so the link dangles",
     _PAGE,
     '<div id="7th-lord-in-12th-house"',
     '<div id="7th-lord-in-12th"',
     "test_saturn_block_links_to_the_twelfth_house_section"),
    ("Saturn block: the label is replaced by Reading order, so the block no longer precedes it",
     _PAGE,
     '<div class="callout-label">Saturn as your 7th lord</div>',
     '<div class="callout-label">Reading order</div>',
     "test_saturn_block_sits_between_the_table_and_reading_order"),
    ("Saturn block: an attribution and outcome phrase is appended to the paragraph",
     _PAGE,
     "section</a> below.</p>",
     "section</a> below. a classical sign of delay.</p>",
     "test_saturn_block_has_no_attribution_outcome_or_nodes"),
]
