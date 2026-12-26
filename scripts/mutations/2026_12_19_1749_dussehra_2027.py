"""#1749 (slice 21): /learn/dussehra-2027/ -- one date and one source (Saturday, 9 October 2027, Drik Panchang), how the
Dashami is reckoned, why the sunrise rule points to the day after it (Sunday), the amanta/purnimanta convention and
nothing else.

Each row breaks one claim the page or its registry entry makes (the date moved or its weekday or source dropped, the
registry row's date and rule and other years, S4 given the retired "Drik prints Ashwina, Shukla" attribution or a Sunday
listing, S5 flipped or given a rule of its own, S6 given another tithi or paksha or degree, S7's tithi at a sunrise
changed (Saturday's turned into the Dashami, the key row) or its rule inverted, S8's window words moved off the
ephemeris or its disclosure dropped, S9 given two sunrises or a rule or a chosen day or Drik's rule, S11 given the other
count or a reason or a school or another month, banned content injected into the closing callout (the story, the
effigy, Shami, Aparajita, ayudha, Ganga Dussehra, aparahna, abujha, Bengal, Navratri, Vijayadashami, a second date), the
closing callout's disclosures dropped, the registry entry's FAQ and SEO and related slugs and hero, the LLM path opened,
Navratri's `related` losing this slug, the corpus given a source for the festival, the hero) and names the test in
tests/test_dussehra_2027_claims.py that must go red. Written with the page so the gate is proven able to fail, not
assumed. The rows are the key rows per group; every test in the claims file is named by at least one.

This entry was the last Article when it landed, so its LLM-path row anchored on `def all_articles`; the Onam 2027 entry
(slice 22) now follows it and owns that anchor, so this row ends at that slug instead (the same hand-over slices 17 to 21
made; the Navratri 2027 file's row ends at this slug). The festival_registry.py rows only mutate the sandbox copy; the
slice does not edit that file (#1764). The article count (100 when this slice landed) in
tests/test_learn_inbound_links.py and the og card are pinned by test files the harness does not mutate. No date-gate
source was added for this page (one date, the registry's), so there is no date-gate row here."""

_T = "src/astro_ai/templates/learn/dussehra-2027.html"
_NT = "src/astro_ai/templates/learn/navratri-2027.html"
_GT = "src/astro_ai/templates/learn/ganga-dussehra-2027.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_H = "src/astro_ai/static/learn/dussehra-2027/hero.svg"
_K = "src/astro_ai/knowledge/vedic_reference.md"
_RT = "src/astro_ai/routes/learn.py"

_ROW = "test_ds_registry_row_the_weekdays_and_the_ephemeris_agree"
_TABLE = "test_ds_the_sunrise_tithi_table_and_exactly_one_sunrise_falls_in_the_dashami"
_WIN = "test_ds_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move"
_SENT = "test_ds_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these"
_RECK = "test_ds_the_page_attributes_the_date_to_drik_claims_no_rule_and_prints_no_retired_overstatement"
_DIG = "test_ds_only_9_october_and_2027_and_12_degrees_are_printed"
_CNT = "test_ds_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them"
_BAN = "test_ds_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_HYG = "test_ds_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent"
_FAQ = "test_ds_faqs_state_the_date_the_sunday_answer_and_what_the_page_does_not_give_and_json_ld_carries_them"
_LLM = "test_ds_rendering_the_page_makes_no_llm_or_storage_call"
_LINKS = "test_ds_the_page_links_exactly_the_hub_and_the_panchang_and_never_ganga_dussehra"
_INB = "test_ds_navratri_links_here_and_the_edge_reaches_the_sitemap_index_and_the_festivals_card"
_HERO = "test_ds_the_hero_is_two_gold_ticks_and_one_dark_bar_that_begins_between_them_and_ends_past_the_second"
_CORP = "test_ds_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it"

_S1 = "<p>Dussehra 2027 is on <strong>Saturday, 9 October 2027 (Drik Panchang, New Delhi)</strong>, the Dashami"
_S3 = "<p>Dussehra is on <strong>Saturday, 9 October 2027 (Drik Panchang, New Delhi)</strong>, in IST."
_S2_P = ("  <p>It gives no clock time and no time window for any rite, because this site has no sourced window to give."
         "</p>\n")
_S4_P = ("<p>Drik Panchang lists Dussehra on this day, and prints the Dashami as running into Sunday morning.</p>\n\n")
# The retired S4 and FAQ 1 clause: Drik's day pages print Shukla Paksha against the DAY, not "Ashwina, Shukla Dashami"
# for the festival, so the page must not attribute the month and paksha to Drik.
_S4_OLD = "<p>Drik Panchang prints the day against Ashwina, Shukla Dashami.</p>\n\n"
_FAQ1_NEW = ("which prints the Dashami as running into Sunday morning. As this page defines it, Dussehra is on the "
             "Dashami of the waxing fortnight of Ashwina.")
_S5_P = ("<p>The sunrise rule explained below points to the next day, so this page cites Drik Panchang for this date and "
         "states no rule of its own.</p>\n\n")
_S9_P = ("<p>So exactly one sunrise falls within the Dashami, Sunday&rsquo;s, and counting the tithi that is running at "
         "sunrise gives it to Sunday, the day after the date Drik Panchang lists.")
_S9B = ("This page does not choose between the two days by a rule of its own, and does not say what rule Drik Panchang "
        "applies.")
_STORY = "It tells no story of the day."
_TWO_DAYS = "It does not say which of the two days to keep, or which hours of either suit any rite."
_CLOSE_END = "see the <a href=\"/festivals\">festivals page</a>.</p>"
_R_FAQ2 = ("Counting the tithi that is running at sunrise gives the Dashami to Sunday, and this page does not choose "
           "between the two days by a rule of its own.")
_HERO_TICK = "    <path d=\"M230 70L230 250\"/>\n"
_HERO_BAR = "  <rect x=\"150\" y=\"150\" width=\"110\" height=\"20\" rx=\"10\" ry=\"10\" fill=\"#140F1C\"/>"
_REG_DATES = "dates={2026: \"2026-10-20\", 2027: \"2027-10-09\", 2028: \"2028-09-27\"},\n        rule=\"Ashwina Shukla Dashami\","
_NAV_REL = ("related=(\"diwali-2027\", \"ganesh-chaturthi-2027\", \"vivah-muhurat-2027\", \"dussehra-2027\"),")
_DS_REL = "related=(\"navratri-2027\", \"diwali-2027\", \"vivah-muhurat-2027\", \"onam-2027\"),"


def _add(story_tail: str, test: str) -> tuple[str, str, str]:
    """(old, new, test) for text added after the closing callout's story sentence."""
    return _STORY, _STORY + " " + story_tail, test


MUTATIONS = [
    # --- S1, S2, the tip, S3, S4 ------------------------------------------------------------------------------------
    ("#1749 dussehra-2027: S1 moves the date to 8 October", _T, _S1,
         _S1.replace("Saturday, 9 October", "Friday, 8 October"), _SENT),
    ("#1749 dussehra-2027: S1 moves the date to Sunday 10 October", _T, _S1,
         _S1.replace("Saturday, 9 October", "Sunday, 10 October"), _SENT),
    ("#1749 dussehra-2027: S1 changes only the weekday", _T, _S1, _S1.replace("Saturday,", "Sunday,"), _SENT),
    ("#1749 dussehra-2027: S1 drops the city from the source", _T, _S1, _S1.replace("Drik Panchang, New Delhi", "Drik Panchang"), _SENT),
    ("#1749 dussehra-2027: S1 drops the source", _T, _S1, _S1.replace(" (Drik Panchang, New Delhi)", ""), _SENT),
    ("#1749 dussehra-2027: S1 names the other lunar month", _T, "the Dashami of Ashwina&rsquo;s bright fortnight.",
         "the Dashami of Chaitra&rsquo;s bright fortnight.", _BAN),
    ("#1749 dussehra-2027: S1 turns the Dashami into the Navami", _T, "the Dashami of Ashwina&rsquo;s bright fortnight.",
         "the Navami of Ashwina&rsquo;s bright fortnight.", _SENT),
    ("#1749 dussehra-2027: S1 says the sunrise rule gives the date", _T, "why the sunrise rule points to the day after it.",
         "why the sunrise rule gives it.", _SENT),
    ("#1749 dussehra-2027: S2, the no-window sentence, is removed", _T, _S2_P, "", _SENT),
    ("#1749 dussehra-2027: S2 is given a second reason", _T, "no sourced window to give.</p>",
         "no sourced window to give, because the window differs by city.</p>", _RECK),
    ("#1749 dussehra-2027: the tip callout loses its Panchang link", _T, "<a href=\"/panchang\">Open the Panchang</a>",
         "Open the Panchang", _LINKS),
    ("#1749 dussehra-2027: the tip callout is given a clock time", _T, "for your city and any date you choose.</p>",
         "for your city and any date you choose, for instance 06:18 IST.</p>", _DIG),
    ("#1749 dussehra-2027: S3 moves the date to 8 October", _T, _S3,
         _S3.replace("Saturday, 9 October", "Friday, 8 October"), _SENT),
    ("#1749 dussehra-2027: S3 changes only the weekday", _T, _S3, _S3.replace("Saturday,", "Sunday,"), _SENT),
    ("#1749 dussehra-2027: S3 drops the source", _T, _S3, _S3.replace(" (Drik Panchang, New Delhi)", ""), _SENT),
    ("#1749 dussehra-2027: S3 drops the time zone", _T, ", in IST. That is the date", ". That is the date", _SENT),
    ("#1749 dussehra-2027: S3 unlinks the festivals page", _T, "its <a href=\"/festivals\">festivals page</a> carry",
         "its festivals page carry", _LINKS),
    ("#1749 dussehra-2027: S4 restores the false 'Drik prints the day against Ashwina, Shukla Dashami'", _T, _S4_P, _S4_OLD, _RECK),
    ("#1749 dussehra-2027: S4 says Drik lists Dussehra on Sunday", _T, _S4_P,
         _S4_P.replace("on this day", "on Sunday"), _SENT),
    ("#1749 dussehra-2027: S4 moves the Dashami's end to Monday", _T, _S4_P, _S4_P.replace("Sunday morning", "Monday morning"), _SENT),
    ("#1749 dussehra-2027: S4 is removed", _T, _S4_P, "", _SENT),
    # --- the festival registry row ---------------------------------------------------------------------------------
    ("#1749 dussehra-2027: the festival registry row's date moves to 10 October", _FR, _REG_DATES,
         _REG_DATES.replace("2027-10-09", "2027-10-10"), _ROW),
    ("#1749 dussehra-2027: the festival registry row's date moves to 10 October (the window test)", _FR, _REG_DATES,
         _REG_DATES.replace("2027-10-09", "2027-10-10"), _WIN),
    ("#1749 dussehra-2027: the festival registry row's date moves to 8 October (the sunrise table)", _FR, _REG_DATES,
         _REG_DATES.replace("2027-10-09", "2027-10-08"), _TABLE),
    ("#1749 dussehra-2027: the festival registry row's rule is no longer the Dashami", _FR, _REG_DATES,
         _REG_DATES.replace("Shukla Dashami", "Shukla Ekadashi"), _ROW),
    ("#1749 dussehra-2027: the festival registry row's rule is no longer Shukla", _FR, _REG_DATES,
         _REG_DATES.replace("Ashwina Shukla", "Ashwina Krishna"), _ROW),
    ("#1749 dussehra-2027: the festival registry row's 2026 date moves (the control is pinned)", _FR, _REG_DATES,
         _REG_DATES.replace("2026-10-20", "2026-10-21"), _TABLE),
    ("#1749 dussehra-2027: the festival registry row's 2028 date moves (the control is pinned)", _FR, _REG_DATES,
         _REG_DATES.replace("2028-09-27", "2028-09-28"), _TABLE),
    ("#1749 dussehra-2027: the festival registry row's slug no longer matches the article", _FR,
         "        slug=\"dussehra\",\n        name_en=\"Dussehra (Vijayadashami)\",",
         "        slug=\"vijayadashami\",\n        name_en=\"Dussehra (Vijayadashami)\",", _INB),
    ("#1749 dussehra-2027: the festival registry row's observance_window is changed (it is data, pinned)", _FR,
         "rule=\"Ashwina Shukla Dashami\",\n        observance_window=\"aparahna\",",
         "rule=\"Ashwina Shukla Dashami\",\n        observance_window=\"sunrise\",", _HYG),
    # --- S5 ---------------------------------------------------------------------------------------------------------
    ("#1749 dussehra-2027: S5 is flipped to say the sunrise rule gives the date", _T, "The sunrise rule explained below points to the next day",
         "The sunrise rule explained below gives this date", _RECK),
    ("#1749 dussehra-2027: S5 says the rule points to the same day", _T, "points to the next day, so this page",
         "points to the same day, so this page", _SENT),
    ("#1749 dussehra-2027: S5 is removed", _T, _S5_P, "", _SENT),
    ("#1749 dussehra-2027: S5 claims a rule of the page's own", _T, "and states no rule of its own.</p>",
         "and states a rule of its own.</p>", _RECK),
    ("#1749 dussehra-2027: S5 cites a second almanac", _T, "so this page cites Drik Panchang for this date", "so this page cites Prokerala for this date", _CNT),
    ("#1749 dussehra-2027: S5 is merged into the S4 paragraph", _T, "into Sunday morning.</p>\n\n<p>The sunrise rule explained below",
         "into Sunday morning. The sunrise rule explained below", _SENT),
    # --- S6 ---------------------------------------------------------------------------------------------------------
    ("#1749 dussehra-2027: S6 calls the Dashami the ninth tithi", _T, "Dashami is the tenth tithi of the waxing",
         "Dashami is the ninth tithi of the waxing", _SENT),
    ("#1749 dussehra-2027: S6 puts the Dashami in the waning fortnight", _T, "of the waxing, Shukla, fortnight.",
         "of the waning, Krishna, fortnight.", _SENT),
    ("#1749 dussehra-2027: S6 says 15 degrees", _T, "changes by exactly 12 degrees.", "changes by exactly 15 degrees.", _DIG),
    ("#1749 dussehra-2027: S6's tithi definition is removed", _T,
         " A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly 12 degrees.",
         "", _SENT),
    # --- S7 ---------------------------------------------------------------------------------------------------------
    ("#1749 dussehra-2027: S7 makes the tithi at Saturday's sunrise the Dashami (the key row)", _T,
         "at Saturday&rsquo;s sunrise is Navami", "at Saturday&rsquo;s sunrise is Dashami", _SENT),
    ("#1749 dussehra-2027: S7 makes the tithi at Sunday's sunrise the Navami", _T,
         "at Sunday&rsquo;s sunrise it is Dashami", "at Sunday&rsquo;s sunrise it is Navami", _SENT),
    ("#1749 dussehra-2027: S7 makes the tithi at Monday's sunrise the Dashami", _T,
         "at Monday&rsquo;s sunrise it is Ekadashi", "at Monday&rsquo;s sunrise it is Dashami", _SENT),
    ("#1749 dussehra-2027: S7 inverts the sunrise rule to the day a tithi ends", _T,
         "belongs to the day on which it is running at sunrise", "belongs to the day on which it ends", _SENT),
    ("#1749 dussehra-2027: S7 drops the two-civil-days clause", _T, ", and a tithi can span two civil days.", ".", _SENT),
    ("#1749 dussehra-2027: S7 is generalised to every year", _T, "By that rule the tithi at Saturday&rsquo;s sunrise",
         "By that rule, every year, the tithi at Saturday&rsquo;s sunrise", _RECK),
    # --- S8 ---------------------------------------------------------------------------------------------------------
    ("#1749 dussehra-2027: S8 moves the start to the afternoon", _T, "beginning on Saturday morning, after sunrise",
         "beginning on Saturday afternoon", _SENT),
    ("#1749 dussehra-2027: S8 moves the start to Friday", _T, "beginning on Saturday morning, after sunrise",
         "beginning on Friday morning, after sunrise", _SENT),
    ("#1749 dussehra-2027: S8 moves the start before sunrise", _T, "beginning on Saturday morning, after sunrise",
         "beginning on Saturday morning, before sunrise", _SENT),
    ("#1749 dussehra-2027: S8 moves the end to early Sunday", _T, "ending late on Sunday morning", "ending early on Sunday morning", _SENT),
    ("#1749 dussehra-2027: S8 moves the end to Monday", _T, "ending late on Sunday morning", "ending late on Monday morning", _SENT),
    ("#1749 dussehra-2027: S8 prints the start as a clock time", _T, "beginning on Saturday morning, after sunrise",
         "beginning on Saturday morning at 09:02, after sunrise", _DIG),
    ("#1749 dussehra-2027: S8 drops its computed-here disclosure", _T, "These times are computed here, not taken from Drik Panchang; another",
         "Another", _SENT),
    ("#1749 dussehra-2027: S8 says the times are taken from Drik Panchang", _T, "computed here, not taken from Drik Panchang;",
         "taken from Drik Panchang;", _SENT),
    ("#1749 dussehra-2027: S8 says another almanac may differ by an hour", _T, "may differ by a few minutes.",
         "may differ by an hour.", _BAN),
    # --- S9 ---------------------------------------------------------------------------------------------------------
    ("#1749 dussehra-2027: S9 says two sunrises fall within the Dashami", _T, "<p>So exactly one sunrise falls within the Dashami,",
         "<p>So two sunrises fall within the Dashami,", _SENT),
    ("#1749 dussehra-2027: S9 gives the Dashami to Saturday", _T, "gives it to Sunday, the day after", "gives it to Saturday, the day after", _SENT),
    ("#1749 dussehra-2027: S9 makes it Saturday's sunrise that falls within", _T, "within the Dashami, Sunday&rsquo;s, and",
         "within the Dashami, Saturday&rsquo;s, and", _SENT),
    ("#1749 dussehra-2027: S9 chooses Saturday by a rule of its own", _T, _S9B, "This page chooses Saturday by a rule of its own.", _RECK),
    ("#1749 dussehra-2027: S9 chooses Sunday by a rule of its own", _T, _S9B, _S9B + " This page chooses Sunday by a rule of its own.", _RECK),
    ("#1749 dussehra-2027: S9 asserts the rule Drik Panchang applies", _T, "and does not say what rule Drik Panchang applies.",
         "and Drik Panchang applies the sunrise rule.", _RECK),
    ("#1749 dussehra-2027: S9 says the sunrise rule gives Saturday", _T, _S9B, _S9B + " The sunrise rule gives Saturday.", _RECK),
    ("#1749 dussehra-2027: S9 says the Dashami is running at Saturday's sunrise", _T, "<p>So exactly one sunrise falls within the Dashami,",
         "<p>So the Dashami is running at Saturday&rsquo;s sunrise,", _RECK),
    ("#1749 dussehra-2027: S9 brings back Navratri's 'gives it to no day' sentence", _T, "gives it to Sunday, the day after the date Drik Panchang lists.",
         "gives it to no day.", _RECK),
    ("#1749 dussehra-2027: S9's second sentence is removed", _T, " " + _S9B, "", _SENT),
    ("#1749 dussehra-2027: S9 is merged into the S8 paragraph", _T, "differ by a few minutes.</p>\n\n<p>So exactly one",
         "differ by a few minutes. So exactly one", _SENT),
    # --- S11 --------------------------------------------------------------------------------------------------------
    ("#1749 dussehra-2027: S11 says the calendar follows the purnimanta month", _T, "follows the amanta month, which opens at the new moon",
         "follows the purnimanta month, which opens at the new moon", _SENT),
    ("#1749 dussehra-2027: S11 says the day differs under the two counts", _T, "is the same day under either",
         "is a different day under the other", _SENT),
    ("#1749 dussehra-2027: S11 drops the count the page follows", _T, "; this page follows the amanta count.", ".", _SENT),
    ("#1749 dussehra-2027: S11 is given a reason", _T, "this page follows the amanta count.</p>",
         "this page follows the amanta count because the fortnight is the same.</p>", _RECK),
    ("#1749 dussehra-2027: S11 names a school", _T, "Some books count the month the other way", "Some smarta books count the month the other way", _CNT),
    ("#1749 dussehra-2027: S11 names another month", _T, "so Ashwina Shukla Dashami is the same day", "so Bhadrapada Shukla Dashami is the same day", _CNT),
    # --- banned content injected into the closing callout ---------------------------------------------------------
    ("#1749 dussehra-2027: Rama and Ravana are printed", _T, *_add("Rama defeats Ravana.", _BAN)),
    ("#1749 dussehra-2027: the effigy and the burning are printed", _T, *_add("The effigy is burned.", _BAN)),
    ("#1749 dussehra-2027: Shami and Aparajita are printed", _T, *_add("Shami puja and Aparajita puja follow.", _BAN)),
    ("#1749 dussehra-2027: the ayudha puja is printed", _T, *_add("Tools are honoured in the ayudha puja.", _BAN)),
    ("#1749 dussehra-2027: Vidyarambham is printed", _T, *_add("Children begin Vidyarambham.", _BAN)),
    ("#1749 dussehra-2027: Durga and Mahishasura are printed", _T, *_add("Durga slays Mahishasura.", _BAN)),
    ("#1749 dussehra-2027: Ramlila is printed", _T, *_add("Ramlila ends here.", _BAN)),
    ("#1749 dussehra-2027: the nine nights are printed", _T, *_add("It follows the nine nights.", _BAN)),
    ("#1749 dussehra-2027: Ganga Dussehra is named", _T, *_add("It is not Ganga Dussehra.", _BAN)),
    ("#1749 dussehra-2027: Vijayadashami is named", _T, *_add("It is also called Vijayadashami.", _BAN)),
    ("#1749 dussehra-2027: Bengal Vijayadashami is named", _T, *_add("Bengal Vijayadashami is the next day.", _BAN)),
    ("#1749 dussehra-2027: Mysore Dasara is named", _T, *_add("Mysore Dasara is the next day.", _BAN)),
    ("#1749 dussehra-2027: Durga Visarjan is named", _T, *_add("Durga Visarjan is the next day.", _BAN)),
    ("#1749 dussehra-2027: Maha Navami is named", _T, *_add("Maha Navami is the day before.", _BAN)),
    ("#1749 dussehra-2027: Navratri is named", _T, *_add("It ends Navratri.", _BAN)),
    ("#1749 dussehra-2027: Mahalaya is named", _T, *_add("Mahalaya comes before it.", _BAN)),
    ("#1749 dussehra-2027: abujha is printed", _T, *_add("It is an abujha day.", _BAN)),
    ("#1749 dussehra-2027: aparahna is printed", _T, *_add("The rite is in the aparahna.", _BAN)),
    ("#1749 dussehra-2027: Drik's Vijay Muhurta is printed", _T, *_add("The Vijay Muhurta is 02:05 PM to 02:52 PM.", _BAN)),
    ("#1749 dussehra-2027: a puja time is printed", _T, *_add("The puja time is in the afternoon.", _BAN)),
    ("#1749 dussehra-2027: a muhurat is printed", _T, *_add("There is a muhurat.", _BAN)),
    ("#1749 dussehra-2027: Abhijit is printed", _T, *_add("Abhijit is the best.", _BAN)),
    ("#1749 dussehra-2027: Sunday's date is printed", _T, *_add("Sunday is 10 October.", _DIG)),
    ("#1749 dussehra-2027: Friday's date is printed", _T, *_add("Maha Navami is 8 October.", _DIG)),
    ("#1749 dussehra-2027: another year is printed", _T, *_add("In 2028 it is on 27 September.", _DIG)),
    ("#1749 dussehra-2027: auspicious is printed", _T, *_add("It is an auspicious day.", _BAN)),
    ("#1749 dussehra-2027: 'every year' is printed", _T, *_add("It is the same every year.", _BAN)),
    ("#1749 dussehra-2027: a sunrise-rule-gives sentence is printed", _T, *_add("So the sunrise rule gives Saturday.", _RECK)),
    ("#1749 dussehra-2027: a day to keep is prescribed", _T, *_add("You should keep Sunday.", _RECK)),
    # --- the closing callout's disclosures dropped -----------------------------------------------------------------
    ("#1749 dussehra-2027: the closing callout drops the no-story disclosure", _T, _STORY + " ", "", _SENT),
    ("#1749 dussehra-2027: the closing callout drops the which-day-to-keep disclosure", _T, " " + _TWO_DAYS, "", _SENT),
    ("#1749 dussehra-2027: the closing callout drops the own-computation disclosure", _T,
         " The Dashami start and end are this site&rsquo;s own computation, given in words, and the page carries 2027 only.", "", _SENT),
    ("#1749 dussehra-2027: the closing callout drops the no-sourced-statement sentence", _T,
         " This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page.",
         "", _SENT),
    ("#1749 dussehra-2027: the closing callout stops saying the date is Drik's", _T, " The date is Drik Panchang&rsquo;s for New Delhi.", "", _SENT),
    ("#1749 dussehra-2027: the closing callout drops its festivals link", _T, _CLOSE_END, "see the festivals page.</p>", _LINKS),
    ("#1749 dussehra-2027: the closing callout gains an outbound learn link", _T, _CLOSE_END,
         "see the <a href=\"/festivals\">festivals page</a>. Read <a href=\"/learn/navratri-2027/\">Navratri 2027</a>.</p>", _LINKS),
    ("#1749 dussehra-2027: the closing callout gains a link to Ganga Dussehra", _T, _CLOSE_END,
         "see the <a href=\"/festivals\">festivals page</a>. Read <a href=\"/learn/ganga-dussehra-2027/\">the other one</a>.</p>", _LINKS),
    ("#1749 dussehra-2027: the closing callout gains an external link", _T, _CLOSE_END,
         "see the <a href=\"/festivals\">festivals page</a> or <a href=\"https://www.drikpanchang.com/\">Drik</a>.</p>", _LINKS),
    # --- the registry entry -----------------------------------------------------------------------------------------
    ("#1749 dussehra-2027: the registry entry's FAQ 1 moves the date to 8 October", _R,
         "Dussehra 2027 is on Saturday, 9 October 2027, as listed by Drik Panchang for New Delhi",
         "Dussehra 2027 is on Friday, 8 October 2027, as listed by Drik Panchang for New Delhi", _FAQ),
    ("#1749 dussehra-2027: the registry entry's FAQ 1 restores the false Drik-prints-Shukla clause", _R, _FAQ1_NEW,
         "against Ashwina, Shukla Dashami.", _RECK),
    ("#1749 dussehra-2027: the registry entry's FAQ 1 attributes the definition to Drik", _R, "As this page defines it, Dussehra is on",
         "Drik Panchang prints that Dussehra is on", _FAQ),
    ("#1749 dussehra-2027: the registry entry's FAQ 1 moves the Dashami's end to Monday", _R, "into Sunday morning. As this page",
         "into Monday morning. As this page", _FAQ),
    ("#1749 dussehra-2027: the registry entry's FAQ 1 pastes the registry observance copy", _R, _FAQ1_NEW,
         _FAQ1_NEW + " The Ravana effigies are burned and Shami puja and Aparajita puja are performed.", _HYG),
    ("#1749 dussehra-2027: the registry entry's FAQ 2 moves the start to the afternoon", _R,
         "the Dashami begins on Saturday morning, after sunrise, and ends", "the Dashami begins on Saturday afternoon, and ends", _WIN),
    ("#1749 dussehra-2027: the registry entry's FAQ 2 moves the end to early Sunday", _R,
         "and ends late on Sunday morning (computed here", "and ends early on Sunday morning (computed here", _WIN),
    ("#1749 dussehra-2027: the registry entry's FAQ 2 makes the Saturday sunrise tithi the Dashami", _R,
         "the tithi at Saturday's sunrise is Navami, at Sunday's it is Dashami", "the tithi at Saturday's sunrise is Dashami, at Sunday's it is Dashami", _FAQ),
    ("#1749 dussehra-2027: the registry entry's FAQ 2 says two sunrises fall within it", _R,
         "so exactly one sunrise falls within it, Sunday's: the tithi at Saturday's sunrise is Navami",
         "so two sunrises fall within it, Sunday's: the tithi at Saturday's sunrise is Navami", _FAQ),
    ("#1749 dussehra-2027: the registry entry's FAQ 2 chooses Saturday by a rule of its own", _R, _R_FAQ2,
         "Counting the tithi that is running at sunrise gives the Dashami to Sunday, and this page chooses Saturday by a rule of its own.", _FAQ),
    ("#1749 dussehra-2027: the registry entry's FAQ 2 asserts the rule Drik Panchang applies", _R, "gives the Dashami to Sunday, and this page does not choose between the two days by a rule of its own. It does not say what rule Drik Panchang applies.",
         "gives the Dashami to Sunday, and this page does not choose between the two days by a rule of its own. Drik Panchang applies the sunrise rule.", _FAQ),
    ("#1749 dussehra-2027: the registry entry's FAQ 3 tells the story", _R, "tells no story of it, and does not say which of the two days to keep, because this site has no sourced statement of any of these. The date is Drik Panchang's for New Delhi, and the Dashami",
         "tells the story of it, and does not say which of the two days to keep, because this site has no sourced statement of any of these. The date is Drik Panchang's for New Delhi, and the Dashami", _FAQ),
    ("#1749 dussehra-2027: the registry entry's FAQ 3 question changes", _R,
         "\"q\": \"What does this page not give?\",\n                \"a\": \"It gives no clock time and no time window for any rite, says nothing of what the day is good for or what keeping it achieves, tells no story of it, and does not say which of the two days to keep, because this site has no sourced statement of any of these. The date is Drik Panchang's for New Delhi, and the Dashami",
         "\"q\": \"What does this page leave out?\",\n                \"a\": \"It gives no clock time and no time window for any rite, says nothing of what the day is good for or what keeping it achieves, tells no story of it, and does not say which of the two days to keep, because this site has no sourced statement of any of these. The date is Drik Panchang's for New Delhi, and the Dashami", _FAQ),
    ("#1749 dussehra-2027: the registry entry's SEO description moves the date", _R,
         "seo_description=\"Dussehra 2027 is on Saturday, 9 October (Drik", "seo_description=\"Dussehra 2027 is on Friday, 8 October (Drik", _HYG),
    ("#1749 dussehra-2027: the registry entry's SEO title moves the date", _R, "seo_title=\"Dussehra 2027: Date, 9 October\",",
         "seo_title=\"Dussehra 2027: Date, 10 October\",", _HYG),
    ("#1749 dussehra-2027: the registry entry's title claims the sunrise rule gives the date", _R,
         "title=\"Dussehra 2027: Date, and Why the Sunrise Rule Points to the Next Day\",", "title=\"Dussehra 2027: Date, by the Sunrise Rule\",", _HYG),
    ("#1749 dussehra-2027: the registry entry's summary gains a rite time", _R, "bright fortnight. This page states the date, how it is reckoned, and why the sunrise rule points to the day after it, with no clock time and no window for any rite.",
         "bright fortnight. This page states the date, how it is reckoned, and why the sunrise rule points to the day after it, with the rite at 14:05 IST.", _HYG),
    ("#1749 dussehra-2027: the registry entry's related slugs lose Navratri", _R, _DS_REL,
         "related=(\"diwali-2027\", \"vivah-muhurat-2027\", \"onam-2027\"),", _HYG),
    ("#1749 dussehra-2027: the registry entry's related slugs gain Ganga Dussehra", _R, _DS_REL,
         "related=(\"navratri-2027\", \"diwali-2027\", \"vivah-muhurat-2027\", \"onam-2027\", \"ganga-dussehra-2027\"),", _LINKS),
    ("#1749 dussehra-2027: the registry entry's hero path changes", _R, "hero_image=\"/static/learn/dussehra-2027/hero.svg\",",
         "hero_image=\"/static/learn/navratri-2027/hero.svg\",", _HYG),
    ("#1749 dussehra-2027: the registry entry opens the LLM path with a summary", _R,
         "        llm_summary=\"\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"onam-2027\"",
         "        llm_summary=\"Keypoints:\\n• Dussehra 2027\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"onam-2027\"", _HYG),
    ("#1749 dussehra-2027: rendering the article calls storage", _RT,
         "    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",",
         "    from astro_ai import storage\n    storage.get(\"x\")\n    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",", _LLM),
    # --- the inbound edge on Navratri's page, the sitemap, the index and the festivals card ---------------------------
    ("#1749 dussehra-2027: Navratri's related slugs lose dussehra-2027", _R, _NAV_REL,
         "related=(\"diwali-2027\", \"ganesh-chaturthi-2027\", \"vivah-muhurat-2027\"),", _INB),
    ("#1749 dussehra-2027: Navratri's related slugs gain dussehra-2027 twice", _R, _NAV_REL,
         "related=(\"diwali-2027\", \"ganesh-chaturthi-2027\", \"vivah-muhurat-2027\", \"dussehra-2027\", \"dussehra-2027\"),", _INB),
    ("#1749 dussehra-2027: Navratri's template is given a body link to Dussehra", _NT, "and Dussehra comes after it",
         "and <a href=\"/learn/dussehra-2027/\">Dussehra</a> comes after it", _INB),
    ("#1749 dussehra-2027: Navratri's template lastmod is bumped", _NT, "{# lastmod: 2026-12-26 #}", "{# lastmod: 2026-12-27 #}", _INB),
    ("#1749 dussehra-2027: Ganga Dussehra's page is given a link to this page", _GT, "see the <a href=\"/festivals\">festivals page</a>. For the new moon of the previous",
         "see the <a href=\"/festivals\">festivals page</a>. Read <a href=\"/learn/dussehra-2027/\">Dussehra 2027</a>. For the new moon of the previous", _INB),
    # --- the corpus and the reference lines the page rests on -------------------------------------------------------
    ("#1749 dussehra-2027: the corpus gains a source for the festival", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> Dussehra falls on Ashwina Shukla Dashami.\n> \"Look at the sunrise to determine a Tithi.", _CORP),
    ("#1749 dussehra-2027: the corpus sunrise-rule line changes", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> \"Look at the moonrise to determine a Tithi.", _RECK),
    ("#1749 dussehra-2027: the corpus Dasami row changes", _K, "| 10th | 25th | Dasami | Moon |", "| 10th | 25th | Dasami | Sun |", _RECK),
    # --- the hero ----------------------------------------------------------------------------------------------------
    ("#1749 dussehra-2027: the hero gains a circle", _H, _HERO_BAR, _HERO_BAR + "\n  <circle cx=\"160\" cy=\"160\" r=\"20\" fill=\"#C8A44D\"/>", _HERO),
    ("#1749 dussehra-2027: the hero gains a text element", _H, _HERO_BAR, _HERO_BAR + "\n  <text x=\"160\" y=\"300\">Dussehra</text>", _HERO),
    ("#1749 dussehra-2027: the hero loses a tick", _H, _HERO_TICK, "", _HERO),
    ("#1749 dussehra-2027: the hero's second tick is not vertical", _H, "M230 70L230 250", "M230 70L240 250", _HERO),
    ("#1749 dussehra-2027: the hero's bar touches the left tick", _H, "<rect x=\"150\" y=\"150\"", "<rect x=\"86\" y=\"150\"", _HERO),
    ("#1749 dussehra-2027: the hero's bar ends before the right tick", _H, "width=\"110\" height=\"20\"", "width=\"60\" height=\"20\"", _HERO),
    ("#1749 dussehra-2027: the hero's bar is a square", _H, "width=\"110\" height=\"20\"", "width=\"20\" height=\"20\"", _HERO),
    ("#1749 dussehra-2027: the hero's ticks are no longer gold", _H, "stroke=\"#C8A44D\" stroke-width=\"4\"", "stroke=\"#9E2B25\" stroke-width=\"4\"", _HERO),
    ("#1749 dussehra-2027: the hero's bar is gold, not dark", _H, "fill=\"#140F1C\"/>", "fill=\"#C8A44D\"/>", _HERO),
    ("#1749 dussehra-2027: the hero's ticks are thick", _H, "stroke-width=\"4\" stroke-linecap", "stroke-width=\"14\" stroke-linecap", _HERO),
    ("#1749 dussehra-2027: the hero's header no longer says it states no date, time or verdict", _H, "Purely illustrative: it states no date, time or verdict.",
         "Purely illustrative.", _HERO),
    ("#1749 dussehra-2027: the hero's title and description ids no longer match", _H, "<title id=\"title-ds27\">", "<title id=\"title-ds26\">", _HERO),
]
