"""#1646: /learn/makar-sankranti-2027/ must not promise an explanation it then declines to give, and
must not say the date sits in one place while listing 14 -> 15 -> 15 January.

Each row re-inserts one of the two retired phrases and names the test in
tests/test_makar_sankranti_2027_claims.py that must go red."""

_T = "src/astro_ai/templates/learn/makar-sankranti-2027.html"

_WORDING = "test_the_page_does_not_promise_a_why_it_declines_to_give_or_pin_the_date_to_one_place"

MUTATIONS = [
    ("#1646: the In-short callout again promises why the ingress is computed for the evening before",
     _T,
     "what the Sun&rsquo;s ingress time is and which day the almanac lists",
     "why the Sun&rsquo;s ingress is computed for the evening before the date the almanac lists",
     _WORDING),
    ("#1646: the reckoning paragraph again says the date sits at the same place in the Gregorian calendar",
     _T,
     "it stays within a day of the same Gregorian date from year to year (14, 15 and 15 January in the list below)",
     "it sits at the same place in the Gregorian calendar from year to year",
     _WORDING),
]
