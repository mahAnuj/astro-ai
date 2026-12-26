"""#2073: the plain readings under each life area on /learn/rashifal-2027/ (English).

Each row breaks one claim a reading makes (a clause word, a house, a dropped aspect target, a rest sentence that would be
false, a mixed cell's fixed tail, a softened source word, a forbidden word, a date outside the five, a Source note left
open, a verdict on an aspect sentence, an overlay cut, a wrong count) and names the test that must go red. The readings
are read by no article-dates gate, so these rows are the proof that tests/test_rashifal_2027_readings_2073.py and the
rewritten tests/test_rashifal_2027_claims.py can fail on them. `data/` was absent when they were written: the clauses are
checked against knowledge/vedic_reference.md section 2A-quater and the auditor's ruling, not against the book."""

_T = "src/astro_ai/templates/rashifal_2027_planets.html"

_OCCUPATION = "test_every_occupation_sentence_matches_the_oracle_and_the_typed_clause"
_ASPECT = "test_every_aspect_sentence_targets_come_from_the_typed_table"
_S_REST = "test_s_rest_is_on_exactly_the_eight_blocks_where_no_item_lasts_all_year"
_OVERLAY = "test_overlays_only_where_their_condition_holds_and_every_block_has_two_to_four_sentences"
_SUMMARY = "test_summary_has_four_sentences_with_counts_from_the_tables"
_FORBIDDEN = "test_no_remedy_event_or_date_outside_the_five"
_MIXED = "test_mixed_cells_carry_both_halves_and_the_fixed_tail_and_no_verdict_tone"
_EMPTY = "test_nothing_to_report_for_exactly_the_signs_with_no_slow_planet_in_the_areas_houses"
_STRUCTURE = "test_area_blocks_are_six_per_sign_in_order_after_the_two_paragraphs"
_WORDING = "test_wording_no_unsourced_phrase_superlative_or_harm_promise_stem"
_LINKS = "test_convention_and_links_and_registry_wiring"

_SRC = '<summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">Source</summary>'

MUTATIONS = [
    ("#2073: Virgo's Marriage reading swaps Saturn 7th's 'considerable hardship' for the source's 'great suffering'",
     _T,
     "until 3 June and from 20 October; the classical text links that with strain on mind and body, and considerable "
     "hardship. Jupiter also looks at the 7th house",
     "until 3 June and from 20 October; the classical text links that with strain on mind and body, and great "
     "suffering. Jupiter also looks at the 7th house",
     _OCCUPATION),
    ("#2073: Taurus's Marriage reading says Jupiter looks at the 6th house, where its 7th is the one in the area",
     _T,
     "Jupiter also looks at the 7th house from your Moon sign (marriage) from 25 January to 26 June: Jupiter is the "
     "natural benefic",
     "Jupiter also looks at the 6th house from your Moon sign (marriage) from 25 January to 26 June: Jupiter is the "
     "natural benefic",
     _ASPECT),
    ("#2073: Gemini's Career reading drops Jupiter's second aspect target (the 10th house) and keeps the first",
     _T,
     "Jupiter also looks at the 6th house from your Moon sign (service, health) from 25 January to 26 June, and the "
     "10th house (profession, career, karma) from 25 January to 26 June and from 26 November: Jupiter is the natural "
     "benefic; its influence on these houses is classically read as supportive.",
     "Jupiter also looks at the 6th house from your Moon sign (service, health) from 25 January to 26 June: Jupiter is "
     "the natural benefic; its influence on this house is classically read as supportive.",
     _ASPECT),
    ("#2073: Gemini's Career reading moves Jupiter's first aspect window to 27 June, a date no ingress supports",
     _T,
     "(service, health) from 25 January to 26 June, and the 10th house (profession, career, karma)",
     "(service, health) from 25 January to 27 June, and the 10th house (profession, career, karma)",
     _FORBIDDEN),
    ("#2073: Capricorn's Marriage reading gains the rest sentence although Ketu is in the 7th all year (false)",
     _T,
     "Rahu and Ketu links that with loss and anxiety. Classical practice counts a Jupiter transit through the 7th house "
     "as one of the signs read for marriage, together with the dasha.",
     "Rahu and Ketu links that with loss and anxiety. Classical practice counts a Jupiter transit through the 7th house "
     "as one of the signs read for marriage, together with the dasha. At other times of the year none of Saturn, "
     "Jupiter, Rahu or Ketu is in or looks at these houses.",
     _S_REST),
    ("#2073: Scorpio's Luck reading drops the fixed tail from Jupiter's mixed 9th-house cell",
     _T,
     "access to wealth, and also a risk of losing position and reputation. The text points both ways for this position. "
     "Ketu is in the 9th house",
     "access to wealth, and also a risk of losing position and reputation. Ketu is in the 9th house",
     _MIXED),
    ("#2073: Scorpio's Luck reading uses the source word 'grief' for Saturn 5th (the softening map says 'sadness')",
     _T,
     "links that with sadness and some trouble. Jupiter is in the 9th house from your Moon sign from 25 January to 26 "
     "June; the classical text links that with access to wealth",
     "links that with grief and some trouble. Jupiter is in the 9th house from your Moon sign from 25 January to 26 "
     "June; the classical text links that with access to wealth",
     _FORBIDDEN),
    ("#2073: Taurus's Marriage reading gains a remedy sentence",
     _T,
     "from 25 January to 26 June: Jupiter is the natural benefic; its influence on this house is classically read as "
     "supportive. Classical practice reads Jupiter's gaze on the 7th as supportive of marriage.",
     "from 25 January to 26 June: Jupiter is the natural benefic; its influence on this house is classically read as "
     "supportive. Classical practice reads Jupiter's gaze on the 7th as supportive of marriage. A mantra may help.",
     _FORBIDDEN),
    ("#2073: the top note says 'forecast' again",
     _T,
     "This is a general reading by Moon sign, not a personal one.",
     "This is a forecast by Moon sign, not a personal one.",
     _WORDING),
    ("#2073: the top note's outlook link is a bare /yearly href, which redirects a visitor with no chart",
     _T,
     "is in your <a href=\"{{ chart_href(request, '/yearly') }}\">12-month outlook</a>.",
     "is in your <a href=\"/yearly\">12-month outlook</a>.",
     _LINKS),
    ("#2073: the top note says there is nothing to report for some areas",
     _T,
     "and the table is a first approximation. Each area below says",
     "and the table is a first approximation, with nothing to report for some areas. Each area below says",
     _EMPTY),
    ("#2073: Aries's Career Source note is left open",
     _T,
     "until 3 June and from 20 October, and the 10th house (profession, career, karma) from 3 June to 20 October: Saturn "
     "stands for discipline and delay; matters of these houses can move more slowly, and Saturn also stands for service "
     "(the 6th house). Jupiter also looks at the 10th house from your Moon sign (profession, career, karma) from 25 "
     "January to 26 June and from 26 November: Jupiter is the natural benefic; its influence on this house is "
     "classically read as supportive.</p>\n<details class=\"mb-2\">\n",
     "until 3 June and from 20 October, and the 10th house (profession, career, karma) from 3 June to 20 October: Saturn "
     "stands for discipline and delay; matters of these houses can move more slowly, and Saturn also stands for service "
     "(the 6th house). Jupiter also looks at the 10th house from your Moon sign (profession, career, karma) from 25 "
     "January to 26 June and from 26 November: Jupiter is the natural benefic; its influence on this house is "
     "classically read as supportive.</p>\n<details open class=\"mb-2\">\n",
     _STRUCTURE),
    ("#2073: Aries's Money reading gives Saturn's aspect sentence a verdict",
     _T,
     "matters of this house can move more slowly. Jupiter also looks at the 2nd house from your Moon sign (wealth, "
     "family, speech) from 26 November, and the 11th",
     "matters of this house can move more slowly, which the table counts unfavourable. Jupiter also looks at the 2nd "
     "house from your Moon sign (wealth, family, speech) from 26 November, and the 11th",
     _ASPECT),
    ("#2073: Pisces's Health reading loses the Saturn-over-the-Moon-sign overlay it is owed",
     _T,
     " A second classical text adds that Saturn over the Moon sign may create frustration and low spirits.",
     "",
     _OVERLAY),
    ("#2073: Gemini's summary gives the Sade Sati sentence to a sign Saturn never puts in it",
     _T,
     "Sade Sati does not apply to Gemini Moons in 2027: Saturn is never in the 12th, 1st or 2nd house from the Moon "
     "sign. The turning points",
     "Sade Sati does not apply to Gemini Moons in 2027: Saturn is never in the 12th, 1st or 2nd house from the Moon "
     "sign. Sade Sati may weigh on the mind; the Moon stands for the mind. The turning points",
     _SUMMARY),
    ("#2073: Taurus's summary counts two favourable positions when 2027 ends where the table gives three",
     _T,
     "Of Saturn, Jupiter, Rahu and Ketu, two are in houses the classical table counts as favourable from your Moon sign "
     "when 2027 begins, and three when it ends",
     "Of Saturn, Jupiter, Rahu and Ketu, two are in houses the classical table counts as favourable from your Moon sign "
     "when 2027 begins, and two when it ends",
     _SUMMARY),
]
