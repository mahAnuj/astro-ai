"""#1758: the Vasant Panchami /festivals card stops asserting claims the learn page was ruled not to.

Each row restores one pre-fix defect in src/astro_ai/festival_registry.py and names the test that must go red."""

_REG = "src/astro_ai/festival_registry.py"
_ABSENT = "test_the_ruled_out_phrases_are_absent_from_the_registry_row"
_LABEL = "test_the_abujha_sentence_is_a_labelled_almanac_custom"
_CARD = "test_the_festivals_card_renders_without_the_phrases"

MUTATIONS = [
    ("#1758: Vasant Panchami significance opens the spring season again",
     _REG,
     "fifth tithi of Magha's waxing fortnight. The day is ",
     "fifth tithi of Magha's waxing fortnight and opens the spring season in the Hindu reckoning. The day is ",
     _ABSENT),
    ("#1758: the /festivals card shows 'opens the spring season' again",
     _REG,
     "fifth tithi of Magha's waxing fortnight. The day is ",
     "fifth tithi of Magha's waxing fortnight and opens the spring season in the Hindu reckoning. The day is ",
     _CARD),
    ("#1758: Vasant Panchami observance places the puja 'classically' in the forenoon again",
     _REG,
     "Books, pens and musical instruments are traditionally set before the goddess. ",
     "Books, pens and musical instruments are traditionally set before the goddess in the forenoon, where the puja is classically placed. ",
     _ABSENT),
    ("#1758: Vasant Panchami observance says 'No fast is required' again",
     _REG,
     "Books, pens and musical instruments are traditionally set before the goddess. ",
     "Books, pens and musical instruments are traditionally set before the goddess. No fast is required, though many keep a light satvik diet. ",
     _ABSENT),
    ("#1758: Vasant Panchami says new learning 'is begun today' again, as fact not custom",
     _REG,
     "It is a custom to begin a child's first ",
     "New learning is begun today, and a child's first ",
     _ABSENT),
    ("#1758: Vasant Panchami abujha goes back to 'by long custom', losing the almanac label",
     _REG,
     "Regional almanac custom lists it ",
     "By long custom the almanacs list it ",
     _LABEL),
    ("#1758: Vasant Panchami abujha sentence drops 'no book this site holds names it'",
     _REG,
     "as an abujha muhurat, a day taken as favourable; no book this site holds names it, so ",
     "as an abujha muhurat, a day taken as favourable, so ",
     _LABEL),
]
