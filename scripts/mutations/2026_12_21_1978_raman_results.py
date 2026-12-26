"""#1978: Raman's per-house results quoted under each life-area block on /learn/rashifal-2027/.

Each row breaks one claim the frames make (a quote word, a house, the "one result for the whole house" sentence, an
area verdict beside a quote, the mixed-row sentence, a frame filtered out of one of two areas that read its house, a
node named as the doer, the Rahu/Ketu declaration, the gloss union, a forbidden word, a named author, and the md
source row itself) and names the test that must go red. The frames are read by no article-dates gate, so these rows
are the proof that tests/test_rashifal_2027_claims.py can fail on them. `data/` was absent when they were written:
the quotes are checked against knowledge/vedic_reference.md section 2A-quater, not against the book."""

_T = "src/astro_ai/templates/rashifal_2027_planets.html"
_M = "src/astro_ai/knowledge/vedic_reference.md"

_END = "It gives one result for the whole house, not one per area."
_BOTH = ("The classical Gochara table counts this position as {v}, but the result the same text prints for it points "
         "both ways; this page does not reconcile the two.")

_EVERY = "test_every_block_prints_ramans_result_for_each_placed_planet_house_under_every_area_with_that_house"
_TABLE = "test_raman_table_equals_vedic_reference_2a_quater"
_MIXED = "test_mixed_sentence_is_on_exactly_jupiter_1_jupiter_9_saturn_11"
_GLOSS = "test_frame_gloss_is_the_ordered_union_of_the_auditor_gloss"
_WORDS = "test_raman_paragraphs_have_no_banned_or_area_wording_outside_the_exact_frames"
_NODES = "test_rahu_ketu_declaration_once_and_ketu_is_never_a_subject"
_NAMES = "test_page_names_no_author_book_chapter_or_page_for_the_quotes"

MUTATIONS = [
    ("#1978: Gemini's Career frame quotes 'loss of money' for Saturn in the 10th; the book prints 'loss of wealth'",
     _T,
     'and from 26 November: Jupiter is the natural benefic; its influence on these houses is classically read as '
     'supportive.</p>\n<details class="mb-2">\n<summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">Source'
     '</summary>\n<p>The classical text\'s result for Saturn in the 10th house (profession, career, karma) is '
     '"loss of wealth".',
     'and from 26 November: Jupiter is the natural benefic; its influence on these houses is classically read as '
     'supportive.</p>\n<details class="mb-2">\n<summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">Source'
     '</summary>\n<p>The classical text\'s result for Saturn in the 10th house (profession, career, karma) is '
     '"loss of money".',
     _EVERY),
    ("#1978: Gemini's Career frame says the 11th house, where Saturn is in the 10th",
     _T,
     'and from 26 November: Jupiter is the natural benefic; its influence on these houses is classically read as '
     'supportive.</p>\n<details class="mb-2">\n<summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">Source'
     '</summary>\n<p>The classical text\'s result for Saturn in the 10th house (profession, career, karma) is',
     'and from 26 November: Jupiter is the natural benefic; its influence on these houses is classically read as '
     'supportive.</p>\n<details class="mb-2">\n<summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">Source'
     '</summary>\n<p>The classical text\'s result for Saturn in the 11th house (profession, career, karma) is',
     _EVERY),
    ("#1978: Aries's Family Jupiter frame loses 'It gives one result for the whole house, not one per area.'",
     _T,
     f'"loss of money and expenses". {_END}</p>\n<p>The classical text\'s single list for Rahu and Ketu gives, for the '
     f'4th house (mother), "sickness, danger and sorrow".',
     '"loss of money and expenses".</p>\n<p>The classical text\'s single list for Rahu and Ketu gives, for the '
     '4th house (mother), "sickness, danger and sorrow".',
     _EVERY),
    ("#1978: Gemini's Money Jupiter frame appends an area verdict after the quote",
     _T,
     f'"profits and gain of money". {_END}</p>\n<p>The classical text\'s single list for Rahu and Ketu gives, for the '
     f'2nd house (wealth, family, speech), "loss of wealth, quarrelling and misunderstandings". {_END}</p>\n',
     f'"profits and gain of money, good for money". {_END}</p>\n<p>The classical text\'s single list for Rahu and Ketu '
     f'gives, for the 2nd house (wealth, family, speech), "loss of wealth, quarrelling and misunderstandings". '
     f'{_END}</p>\n',
     _WORDS),
    ("#1978: Cancer's Health frame for Jupiter in the 1st drops the mixed-row sentence",
     _T,
     f'"Travelling and fear, rewards". {_END} {_BOTH.format(v="unfavourable")}</p>\n<p>The classical text\'s single '
     f'list for Rahu and Ketu gives, for the 1st house (body), "Sickness and fear".',
     f'"Travelling and fear, rewards". {_END}</p>\n<p>The classical text\'s single list for Rahu and Ketu gives, for '
     f'the 1st house (body), "Sickness and fear".',
     _MIXED),
    ("#1978: Libra's Career frame for Saturn in the 6th (not a mixed row) gains the mixed-row sentence",
     _T,
     f'and from 26 November: Jupiter is the natural benefic; its influence on this house is classically read as supportive.'
     f'</p>\n<details class="mb-2">\n<summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">Source</summary>\n'
     f'<p>The classical text\'s result for Saturn in the 6th house (service, health) is "happiness and access to '
     f'property". {_END}</p>\n<p>The classical text\'s result for Jupiter in the 10th house (profession, career, karma)',
     f'and from 26 November: Jupiter is the natural benefic; its influence on this house is classically read as supportive.'
     f'</p>\n<details class="mb-2">\n<summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">Source</summary>\n'
     f'<p>The classical text\'s result for Saturn in the 6th house (service, health) is "happiness and access to '
     f'property". {_END} {_BOTH.format(v="favourable")}</p>\n<p>The classical text\'s result for Jupiter in the 10th '
     f'house (profession, career, karma)',
     _MIXED),
    ("#1978: Scorpio's Luck mixed sentence for Jupiter in the 9th says unfavourable; the table counts it favourable",
     _T,
     f'and reputation". {_END} {_BOTH.format(v="favourable")}</p>\n<p>The classical text\'s single list for Rahu and '
     f'Ketu gives, for the 9th house (fortune), "quarrelling, mental worry and loss".',
     f'and reputation". {_END} {_BOTH.format(v="unfavourable")}</p>\n<p>The classical text\'s single list for Rahu and '
     f'Ketu gives, for the 9th house (fortune), "quarrelling, mental worry and loss".',
     _MIXED),
    ("#1978: Gemini's Money block loses the Jupiter 2nd-house frame while Family keeps it (filtered by area)",
     _T,
     f'points both ways; this page does not reconcile the two.</p>\n<p>The classical text\'s result for Jupiter in the '
     f'2nd house (wealth, family, speech) is "profits and gain of money". {_END}</p>\n',
     'points both ways; this page does not reconcile the two.</p>\n',
     _EVERY),
    ("#1978: Aries's Family node frame makes Ketu the doer",
     _T,
     f'"loss of money and expenses". {_END}</p>\n<p>The classical text\'s single list for Rahu and Ketu gives, for '
     f'the 4th house (mother),',
     f'"loss of money and expenses". {_END}</p>\n<p>The classical text\'s single list for Rahu and Ketu together. '
     f'Ketu gives, for the 4th house (mother),',
     _NODES),
    ("#1978: the Rahu/Ketu declaration is removed",
     _T,
     "<p>This page uses the classical text's single list for Rahu and Ketu together. Another text reads Ketu like "
     "Mars; the Ketu wording here follows the first text only.</p>\n\n",
     "",
     _NODES),
    ("#1978: Gemini's Money node frame glosses the 2nd house as (wealth) only, though Family reads it too",
     _T,
     f'"profits and gain of money". {_END}</p>\n<p>The classical text\'s single list for Rahu and Ketu gives, for the '
     f'2nd house (wealth, family, speech),',
     f'"profits and gain of money". {_END}</p>\n<p>The classical text\'s single list for Rahu and Ketu gives, for the '
     f'2nd house (wealth),',
     _GLOSS),
    ("#1978: the intro promises what to expect from the quoted results",
     _T,
     "Open Source under an area to read the classical text's own words.",
     "Open Source under an area to read the classical text's own words; expect more.",
     _WORDS),
    ("#1978: the intro names the author of the quoted results",
     _T,
     "Open Source under an area to read the classical text's own words.",
     "Open Source under an area to read Raman's own words.",
     _NAMES),
    ("#1978: section 2A-quater's Jupiter 2nd-house result is edited, so the page quotes what the source no longer says",
     _M,
     '| 2 | "profits and gain of money" | benefic | yes |',
     '| 2 | "profit and gain of money" | benefic | yes |',
     _TABLE),
]
