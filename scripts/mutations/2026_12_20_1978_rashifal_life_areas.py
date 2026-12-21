"""#1978: the six life-area blocks on /learn/rashifal-2027/.

Each row breaks one claim a block makes (a verdict flipped, a house moved, a date moved, the
"nothing to report" sentence cut, a gloss word that is in only one of the two sources, the caveat
dropped, a word the ruling bars) and names the test that must go red. The blocks are read by no
article-dates gate, so these rows are the proof that tests/test_rashifal_2027_claims.py can fail on
them, not an assumption that it can."""

_T = "src/astro_ai/templates/learn/rashifal-2027.html"
_R = "src/astro_ai/learn_registry.py"

_RECOMPUTE = "test_every_area_placement_and_verdict_is_recomputed_from_the_ephemeris"
_STRUCTURE = "test_area_blocks_are_six_per_sign_in_order_after_the_two_paragraphs"
_EMPTY = "test_nothing_to_report_for_exactly_the_signs_with_no_slow_planet_in_the_areas_houses"
_GLOSS = "test_area_glosses_are_in_both_houses_md_and_rao_7_2"
_WORDING = "test_wording_no_unsourced_phrase_superlative_or_harm_promise_stem"

MUTATIONS = [
    ("#1978: Aries's Health block counts Saturn favourable in the 1st house, which the table counts unfavourable",
     _T,
     "counts Saturn as unfavourable in the 1st house (from 3 June to 20 October). The same table counts Jupiter as "
     "unfavourable in the 6th house (from 26 November).</p>",
     "counts Saturn as favourable in the 1st house (from 3 June to 20 October). The same table counts Jupiter as "
     "unfavourable in the 6th house (from 26 November).</p>",
     _RECOMPUTE),
    ("#1978: Leo's Health block counts Rahu unfavourable in the 6th house, which the table counts favourable",
     _T,
     "Jupiter as unfavourable in the 1st house (until 25 January and from 26 June to 26 November). The same table "
     "counts Rahu as favourable in the 6th house (all year).",
     "Jupiter as unfavourable in the 1st house (until 25 January and from 26 June to 26 November). The same table "
     "counts Rahu as unfavourable in the 6th house (all year).",
     _RECOMPUTE),
    ("#1978: Gemini's Career block puts Saturn in the 11th house for the stretch it spends in the 10th",
     _T,
     "Saturn is in the 10th house until 3 June and from 20 October. Jupiter, Rahu and Ketu are in neither the 10th nor "
     "the 6th in 2027.",
     "Saturn is in the 11th house until 3 June and from 20 October. Jupiter, Rahu and Ketu are in neither the 10th nor "
     "the 6th in 2027.",
     _RECOMPUTE),
    ("#1978: Gemini's Family block moves Jupiter's 4th-house stretch to 26 October, a date no ingress supports",
     _T,
     "Jupiter is in the 2nd house from 25 January to 26 June and the 4th house from 26 November. Ketu is in the 2nd "
     "house all year.",
     "Jupiter is in the 2nd house from 25 January to 26 June and the 4th house from 26 October. Ketu is in the 2nd "
     "house all year.",
     _RECOMPUTE),
    ("#1978: Libra's Career block loses '(all year)' on Ketu's verdict",
     _T,
     "counts Ketu as unfavourable in the 10th house (all year)",
     "counts Ketu as unfavourable in the 10th house",
     _RECOMPUTE),
    ("#1978: Aries's Marriage block loses its 'nothing to report' sentence",
     _T,
     "<p>For Aries Moons, none of Saturn, Jupiter, Rahu or Ketu is in the 7th house in 2027, so there is nothing to "
     "report for it. This page tracks only these four planets.</p>",
     "<p>For Aries Moons, none of Saturn, Jupiter, Rahu or Ketu is in the 7th house in 2027.</p>",
     _RECOMPUTE),
    ("#1978: the page says five of twelve signs have nothing in the 7th, six is what the ephemeris gives",
     _T,
     "in it for six of the twelve Moon signs",
     "in it for five of the twelve Moon signs",
     _EMPTY),
    ("#1978: an area heading is placed before the first sign's two paragraphs",
     _T,
     '<h3 id="aries" class="scroll-mt-20">Aries / Mesha / मेष</h3>',
     '<h4 class="font-semibold text-bhagya-ink mt-4 mb-1">Career (10th and 6th from the Moon sign)</h4>\n'
     '<h3 id="aries" class="scroll-mt-20">Aries / Mesha / मेष</h3>',
     _STRUCTURE),
    ("#1978: Aries's fold drops the 'rates the house, not the area' caveat",
     _T,
     'The six life areas for Aries Moons</summary>\n<p class="text-sm text-bhagya-muted">Each verdict below is the '
     "classical table's rating of a planet's house, not a statement about the area.</p>\n",
     "The six life areas for Aries Moons</summary>\n",
     _STRUCTURE),
    ("#1978: the Career gloss says 'status', which Rao 7.2's 10th row does not carry",
     _T,
     "(profession, career, karma) and the 6th (service)",
     "(profession, status, karma) and the 6th (service)",
     _GLOSS),
    ("#1978: the intro says what will happen, which the table does not",
     _T,
     "and the rating itself describes no event.",
     "and the rating itself says what will happen.",
     _WORDING),
    ("#1978: the intro counts the house from 'your 10th', which reads as the Lagna",
     _T,
     "counted from your Moon sign, not from the Lagna in a kundli.",
     "counted from your 10th house, not from the Lagna in a kundli.",
     _WORDING),
    ("#1978: Aries's Career verdict is worded as unfavourable 'for' the house, a claim about the area",
     _T,
     "counts Rahu as unfavourable in the 10th house (all year)",
     "counts Rahu as unfavourable for the 10th house (all year)",
     _WORDING),
    ("#1978: the registry summary names an area ('career'), which the registry is barred from doing",
     _R,
     "and six life areas each read from the house the classical texts assign to it",
     "and your career read from the house the classical texts assign to it",
     _WORDING),
]
