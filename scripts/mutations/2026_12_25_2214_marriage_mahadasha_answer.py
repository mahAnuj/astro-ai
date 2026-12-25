"""#2214: the marriage-mahadasha-timing page answers "which Mahadasha is best for marriage" first."""

_T = "src/astro_ai/templates/learn/marriage-mahadasha-timing.html"
_N = "test_marriage_mahadasha_timing_answers_which_mahadasha_is_best_before_the_framing"

MUTATIONS = [
    ("#2214: marriage-mahadasha-timing drops the which-Mahadasha answer heading",
     _T,
     "<h2>Which Mahadasha is best for marriage?</h2>",
     "<h2>Mahadasha and marriage</h2>",
     _N),
    ("#2214: marriage-mahadasha-timing drops the Jupiter-for-women convention note",
     _T,
     "the other common convention reads Jupiter Mahadasha (16 years) for women",
     "Jupiter Mahadasha (16 years) for women",
     _N),
    ("#2214: marriage-mahadasha-timing restores the unsourced 80% statistic",
     _T,
     "evenly across life. The classical",
     "evenly across life — some 20-year Mahadashas coincide with marriage 80% of the time; others rarely produce it. The classical",
     _N),
    ("#2214: marriage-mahadasha-timing loses the /dasha link",
     _T,
     '<a href="/dasha">See which Mahadasha you are running</a>',
     "See which Mahadasha you are running",
     _N),
]
