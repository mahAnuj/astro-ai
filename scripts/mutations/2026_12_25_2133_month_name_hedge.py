"""#2133: the waxing-fortnight month-name sentence is hedged as this site's own reading on every page and FAQ answer.
#2227 adds the Holi page, whose wording is "counted amanta, it is the same full moon and carries the same name".

Each row strips the hedge from one place, or the "derived" label from the knowledge addendum, and names the test in
tests/test_month_name_hedge_2133.py that must go red."""

_PAGE_T = "test_every_learn_page_that_states_the_waxing_fortnight_month_name_rule_hedges_it"
_REG_T = "test_every_registry_faq_answer_that_states_the_rule_hedges_it"
_REF_T = "test_the_derivation_the_pages_point_to_is_in_the_knowledge_file_and_says_it_is_derived"
_DUSS = "src/astro_ai/templates/learn/dussehra-2027.html"
_AKSH = "src/astro_ai/templates/learn/akshaya-tritiya-2027.html"
_HOLI = "src/astro_ai/templates/learn/holi-2027.html"
_REG = "src/astro_ai/learn_registry.py"
_REF = "src/astro_ai/knowledge/vedic_reference.md"

MUTATIONS = [
    ("#2133: the Dussehra page states the month-name rule unhedged again",
     _DUSS,
     "On this site&rsquo;s reading of the two month-end conventions, the waxing fortnight carries",
     "The waxing fortnight carries",
     _PAGE_T),
    ("#2133: the Akshaya Tritiya page states the month-name rule unhedged again",
     _AKSH,
     "On this site&rsquo;s reading of the two month-end conventions, the waxing fortnight carries",
     "The waxing fortnight carries",
     _PAGE_T),
    ("#2227: the Holi page states the amanta month-name sentence unhedged again",
     _HOLI,
     "On this site&rsquo;s reading of the two month-end conventions, counted amanta, it is the same",
     "Counted amanta, it is the same",
     _PAGE_T),
    ("#2133: a registry FAQ answer states the month-name rule unhedged again",
     _REG,
     "Jyeshtha, Shukla Dashami; on this site's reading of the two month-end conventions, the waxing fortnight carries",
     "Jyeshtha, Shukla Dashami; the waxing fortnight carries",
     _REG_T),
    ("#2133: the knowledge addendum loses its 'not a quoted rule' label",
     _REF,
     "It is not a quoted classical rule, and no held book states it.",
     "It is the classical rule.",
     _REF_T),
]
