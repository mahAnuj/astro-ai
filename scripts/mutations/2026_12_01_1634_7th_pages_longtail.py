"""#1634 / #1635: the two 7th-house marriage guides answer their long-tail queries without an unhedged claim.

Held: knowledge/houses.md (7th, 12th, Saturn in the 7th), knowledge/vedic_reference.md 5.5, knowledge/yogas.md (Malavya).
Not held: a per-house 7th-lord outcome or a ranking of planets for the 7th. Each row re-breaks one claim and names
the test that must go red.

DATA ONLY. `MUTATIONS` must stay a literal list (see `verify_no_relaxation.py`)."""

_R = "src/astro_ai/learn_registry.py"
_L = "src/astro_ai/templates/learn/7th-lord-placement-marriage-guide.html"
_P = "src/astro_ai/templates/learn/planets-in-7th-house-marriage.html"

MUTATIONS = [
    ("#1634: the 12th-house FAQ answer loses its opening hedge and gets the unhedged yes back",
     _R,
     "\"a\": \"This is interpretive practice, not a rule the sources we hold state: they do not set out the 7th lord house by house.",
     "\"a\": \"Foreign spouse is the usual reading of 7th lord in the 12th, yes: they do not set out the 7th lord house by house.",
     "test_the_12th_faq_answer_carries_the_hedge_in_html_and_json_ld"),
    ("#1634: the 12th-house lead drops 'interpretive practice' from the sentence",
     _L,
     "Putting the two together is interpretive practice, because those sources do not set out the 7th lord house by house, so take it as a possibility and not a verdict.",
     "Putting the two together is the usual reading, so take it as a verdict.",
     "test_the_12th_lead_hedges_inside_the_lead_and_links_love_vs_arranged"),
    ("#1634: Saturn goes back into the planets FAQ's most-challenging list",
     _R,
     "are commonly read as Rahu (unconventional/foreign, sometimes unstable)",
     "are commonly read as Saturn (delay), Rahu (unconventional/foreign, sometimes unstable)",
     "test_the_planets_faq_answer_hedges_and_keeps_saturn_out_of_the_most_challenging_list"),
    ("#1634: the planets lead replaces 'the sources do not rank planets' with a bare ranking",
     _P,
     "<p>The sources we work from do not rank planets for the 7th house, so there is no sourced \"best planet\". What they do give is narrower.",
     "<p>Venus is the best planet in the 7th house, followed by Jupiter. The sources give the following.",
     "test_the_planets_lead_says_the_sources_do_not_rank_planets_and_names_only_sourced_items"),
    ("#1634: the 7th-lord 12th H2 loses its query-word suffix",
     _L,
     "<h2>7th lord in the 12th house: spouse, foreign residence and expenditure</h2>",
     "<h2>7th lord in the 12th house</h2>",
     "test_the_two_lord_h2s_carry_the_query_words_and_the_other_ten_stay_bare"),
    ("#1634: the 7th-lord 7th-house lead claims how you meet your spouse",
     _L,
     "The sources we hold do not read how you meet your spouse from this placement, so this section does not say whether it points to a love or an arranged marriage.",
     "This placement points to a love marriage.",
     "test_the_7th_house_lead_says_the_sources_do_not_read_how_you_meet_your_spouse"),
    ("#1634: the typo returns",
     _P,
     "outlasts the early flare of passion.",
     "outlasts flarelamps of passion.",
     "test_the_flarelamps_typo_is_gone"),
]
