"""#1978: the six life-area blocks on /learn/rashifal-2027/.

Each row breaks one claim a block makes (a verdict flipped, a house moved, a date moved, a sentence
cut, a gloss word that is in only one of the two sources, a word the ruling bars) and names the test that must go red. The blocks are read by no
article-dates gate, so these rows are the proof that tests/test_rashifal_2027_claims.py can fail on
them, not an assumption that it can."""

_T = "src/astro_ai/templates/rashifal_2027_planets.html"
_R = "src/astro_ai/learn_registry.py"

_SECTION = "test_each_section_states_the_houses_verdicts_and_windows_the_ephemeris_gives"
_OCCUPATION = "test_every_occupation_sentence_matches_the_oracle_and_the_typed_clause"
_S_REST = "test_s_rest_is_on_exactly_the_eight_blocks_where_no_item_lasts_all_year"
_STRUCTURE = "test_area_blocks_are_six_per_sign_in_order_after_the_two_paragraphs"
_GLOSS = "test_area_glosses_are_in_both_houses_md_and_rao_7_2"
_WORDING = "test_wording_no_unsourced_phrase_superlative_or_harm_promise_stem"

# #2073 rewrote the blocks: a block is now plain readings (the file below `tests/test_rashifal_2027_readings_2073.py`
# pins them) and the per-block "nothing to report" paragraph, the caveat and the "N of twelve" sentence are gone. Dropped
# for that reason, each replaced by a row in 2026_12_22_2073_rashifal_readings.py: Aries's Marriage "nothing to report"
# (-> the rest sentence row), "five of twelve signs have nothing in the 7th" (no such sentence), and "Aries's fold drops the
# caveat" (no caveat). Re-aimed at the new text: the verdict rows (the two data paragraphs still carry the verdicts) and
# the three occupation rows (Gemini Career, Gemini Family, Libra Career).

MUTATIONS = [
    ("#1978: Aries's section counts Saturn favourable in the 1st house, which the table counts unfavourable",
     _T,
     "and unfavourable in the 1st house (from 3 June to 20 October). The same table counts Jupiter as favourable in "
     "the 5th house",
     "and favourable in the 1st house (from 3 June to 20 October). The same table counts Jupiter as favourable in "
     "the 5th house",
     _SECTION),
    ("#1978: Leo's section counts Rahu unfavourable in the 6th house, which the table counts favourable",
     _T,
     "Rahu sits in Capricorn, the 6th house from the Moon sign, and Ketu in Cancer, the 12th, all year (true node); the "
     "same table counts Rahu as favourable",
     "Rahu sits in Capricorn, the 6th house from the Moon sign, and Ketu in Cancer, the 12th, all year (true node); the "
     "same table counts Rahu as unfavourable",
     _SECTION),
    ("#1978: Gemini's Career block puts Saturn in the 11th house for the stretch it spends in the 10th",
     _T,
     "<p>Saturn is in the 10th house from your Moon sign until 3 June and from 20 October; the classical text links that "
     "with loss of wealth. Jupiter also looks at the 6th house",
     "<p>Saturn is in the 11th house from your Moon sign until 3 June and from 20 October; the classical text links that "
     "with loss of wealth. Jupiter also looks at the 6th house",
     _OCCUPATION),
    ("#1978: Gemini's Family block moves Jupiter's 4th-house stretch to 26 October, a date no ingress supports",
     _T,
     "Jupiter is in the 4th house from your Moon sign from 26 November; the classical text links that with money going "
     "out, through loss and expenses. Ketu is in the 2nd house",
     "Jupiter is in the 4th house from your Moon sign from 26 October; the classical text links that with money going "
     "out, through loss and expenses. Ketu is in the 2nd house",
     _OCCUPATION),
    ("#1978: Libra's Career block says Ketu is in the 10th house for part of the year only (loses 'all year')",
     _T,
     "Ketu is in the 10th house from your Moon sign all year; the classical text's single list for Rahu and Ketu links "
     "that with ill-will with others. Jupiter also looks at the 6th house",
     "Ketu is in the 10th house from your Moon sign; the classical text's single list for Rahu and Ketu links "
     "that with ill-will with others. Jupiter also looks at the 6th house",
     _OCCUPATION),
    ("#2073: Taurus's Marriage block loses its 'at other times' sentence (one item left, a block of one sentence)",
     _T,
     "from 25 January to 26 June: Jupiter is the natural benefic; its influence on this house is classically read as "
     "supportive. Classical practice reads Jupiter's gaze on the 7th as supportive of marriage. At other times of the "
     "year none of Saturn, Jupiter, Rahu or Ketu is in or looks at these houses.",
     "from 25 January to 26 June: Jupiter is the natural benefic; its influence on this house is classically read as "
     "supportive. Classical practice reads Jupiter's gaze on the 7th as supportive of marriage.",
     _S_REST),
    ("#1978: an area heading is placed before the first sign's two paragraphs",
     _T,
     '<h3 id="aries" class="scroll-mt-20">Aries / Mesha / मेष</h3>',
     '<h4 class="font-semibold text-bhagya-ink mt-4 mb-1">Career (10th and 6th from the Moon sign)</h4>\n'
     '<h3 id="aries" class="scroll-mt-20">Aries / Mesha / मेष</h3>',
     _STRUCTURE),
    ("#1978: the Career gloss says 'status', which Rao 7.2's 10th row does not carry",
     _T,
     "(profession, career, karma) and the 6th (service)",
     "(profession, status, karma) and the 6th (service)",
     _GLOSS),
    ("#1978: the intro says what will happen, which the table does not",
     _T,
     "in or looks at those houses in 2027, and when that changes;",
     "in or looks at those houses in 2027, and what will happen;",
     _WORDING),
    ("#1978: the intro counts the house from 'your 10th', which reads as the Lagna",
     _T,
     "counted from your Moon sign, not from the Lagna in a kundli.",
     "counted from your 10th house, not from the Lagna in a kundli.",
     _WORDING),
    ("#1978: an aspect sentence is worded as favourable 'for' the houses it looks at, a claim about the area",
     _T,
     "speech) from 26 November, and the 11th house (income, gains) until 25 January and from 26 June to 26 November: Jupiter is "
     "the natural benefic; its influence on these houses is classically read as supportive, and Jupiter also stands for "
     "wealth and family (the 2nd house) and gains (the 11th house).",
     "speech) from 26 November, and the 11th house (income, gains) until 25 January and from 26 June to 26 November: Jupiter is "
     "the natural benefic; its influence on these houses is classically read as favourable for these houses, and Jupiter "
     "also stands for wealth and family (the 2nd house) and gains (the 11th house).",
     _WORDING),
    ("#1978: the registry summary promises an area ('career') beyond the approved phrase, which the registry is barred from doing",
     _R,
     "the dates when the year turns, and what to do. Read from",
     "the dates when the year turns, and your career. Read from",
     _WORDING),
]
