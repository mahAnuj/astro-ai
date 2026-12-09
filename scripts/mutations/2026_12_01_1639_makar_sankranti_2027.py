"""#1639: /learn/makar-sankranti-2027/ -- one date, one source, one convention.

Each row breaks one claim the page or its registry entry makes (a date moved off the registry row,
the source dropped, an ingress clock time moved off the ephemeris, the "previous evening" reckoning
removed, a banned phrase added, the LLM path opened, an inbound or outbound link removed) and names
the test in tests/test_makar_sankranti_2027_claims.py that must go red. Written with the page so the
gate is proven able to fail, not assumed."""

_T = "src/astro_ai/templates/learn/makar-sankranti-2027.html"
_V = "src/astro_ai/templates/learn/vivah-muhurat-2027.html"
_R = "src/astro_ai/learn_registry.py"

_PAGE = "test_route_is_200_with_the_registry_date_weekday_source_and_speakable_body"
_YEARS = "test_every_date_in_the_year_list_is_the_registry_row_for_that_year"
_CLOCK = "test_the_ingress_clock_times_are_the_ephemeris_output_and_2027_is_the_previous_evening"
_EVE = "test_the_page_states_the_2027_ingress_as_the_evening_before_the_festival"

MUTATIONS = [
    ("#1639: In-short callout moves the festival to Thursday, 14 January 2027",
     _T,
     "<strong>Friday, 15 January 2027</strong> (Drik Panchang, New Delhi).\n  Pongal, the Tamil",
     "<strong>Thursday, 14 January 2027</strong> (Drik Panchang, New Delhi).\n  Pongal, the Tamil",
     _PAGE),
    ("#1639: In-short callout drops the city from the source",
     _T,
     "<strong>Friday, 15 January 2027</strong> (Drik Panchang, New Delhi).\n  Pongal, the Tamil",
     "<strong>Friday, 15 January 2027</strong> (Drik Panchang).\n  Pongal, the Tamil",
     _PAGE),
    ("#1639: the 2028 row moves to Saturday, 14 January 2028",
     _T,
     "<li><strong>Saturday, 15 January 2028</strong>",
     "<li><strong>Saturday, 14 January 2028</strong>",
     _YEARS),
    ("#1639: the 2026 row moves to Thursday, 15 January 2026",
     _T,
     "<li><strong>Wednesday, 14 January 2026</strong>",
     "<li><strong>Thursday, 15 January 2026</strong>",
     _YEARS),
    ("#1639: the 2026 ingress is typed an hour off the ephemeris",
     _T,
     "ingress about 15:07 IST the same day.",
     "ingress about 16:07 IST the same day.",
     _CLOCK),
    ("#1639: the 2027 ingress is typed as a morning time, off the ephemeris",
     _T,
     "ingress about 21:10 IST the evening before.",
     "ingress about 11:10 IST the same day.",
     _CLOCK),
    ("#1639: the reckoning paragraph says the ingress falls that morning, not the previous evening",
     _T,
     "at about 21:10 IST the previous evening, which is after sunset in New Delhi.",
     "at about 21:10 IST that morning, which is before sunset in New Delhi.",
     _CLOCK),
    ("#1639: the 2027 list row says the ingress is on the festival day",
     _T,
     "ingress about 21:10 IST the evening before.",
     "ingress about 21:10 IST the same evening.",
     _EVE),
    ("#1639: an auspiciousness claim is added to the page",
     _T,
     "These are customs, described as they are kept, and this page makes no claim about what any of them achieves.",
     "These are customs, described as they are kept, and this auspicious page claims they achieve much.",
     "test_banned_phrases_are_absent"),
    ("#1639: a punya kaal claim is added to the registry FAQ",
     _R,
     "\"a\": \"No. This site has no sourced time window for the day's rites",
     "\"a\": \"No. The punya kaal is at sunrise. This site has no sourced time window for the day's rites",
     "test_banned_phrases_are_absent"),
    ("#1639: the registry FAQ moves the festival to Thursday, 14 January 2027",
     _R,
     "Makar Sankranti 2027 is on Friday, 15 January 2027, as listed by Drik Panchang",
     "Makar Sankranti 2027 is on Thursday, 14 January 2027, as listed by Drik Panchang",
     "test_faqs_state_the_registry_date"),
    ("#1639: the registry entry opens the LLM path with a summary",
     _R,
     "        llm_summary=\"\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"vasant-panchami-2027\"",
     "        llm_summary=\"Keypoints:\\n• Makar Sankranti 2027\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"vasant-panchami-2027\"",
     "test_the_entry_stays_out_of_the_llm_path"),
    ("#1639: the Vivah Muhurat 2027 page loses its link to the new page",
     _V,
     "<strong><a href=\"/learn/makar-sankranti-2027/\">Makar Sankranti</a></strong> — Friday, Jan 15, 2027. Winter Kharmas ends",
     "<strong>Makar Sankranti</strong> — Friday, Jan 15, 2027. Winter Kharmas ends",
     "test_vivah_page_links_to_this_one_on_words"),
    ("#1639: the page loses its link to the Gochar 2027 page",
     _T,
     "read <a href=\"/learn/gochar-2027-planetary-transits/\">Gochar 2027</a>",
     "read Gochar 2027",
     "test_page_links_the_festivals_hub_and_the_two_neighbours"),
]
