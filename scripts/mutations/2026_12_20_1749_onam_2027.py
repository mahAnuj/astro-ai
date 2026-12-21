"""#1749 (slice 22): /learn/onam-2027/ -- one date and one source (Sunday, 12 September 2027, Drik Panchang), the rule as
Drik prints it, how the nakshatra and the Simha stay are reckoned, this site's own Shravana window in words, and nothing
else.

Each row breaks one claim the page or its registry entry makes (the date moved or its weekday or source dropped, the
registry row's date and rule and other years, S4's quoted rule dropped or turned into a rule for Drik, S5 flipped or given
a rule of its own, S6 given a tithi or another nakshatra or sign, S7's divisions or degrees or ordinal changed, S7B's
sidereal frame dropped, S8's months or its count changed, S9's window words moved off the ephemeris or given a Monday
sunrise or its disclosure dropped, S10's cities or Sunday changed, S11 given a method for Kerala, banned content injected
into the closing callout (the Mahabali story, pookalam, sadya, payasam, onakkodi, the boats, Atham and the ten days,
Chingam, Thiruvonam, Malayalam, Vamana, communities, a harvest festival, a second date, another year, a muhurat, a
sunrise rule, Monday excluded), the closing callout's disclosures dropped, the registry entry's FAQ and SEO and related
slugs and hero, the LLM path opened, Dussehra's `related` losing this slug, the corpus given a source for the festival,
the hero) and names the test in tests/test_onam_2027_claims.py that must go red. Written with the page so the gate is
proven able to fail, not assumed. The rows are the key rows per group; every test in the claims file is named by at
least one.

This entry was the last Article when it landed, so its LLM-path row anchored on `def all_articles`; the Hartalika Teej
2027 entry (slice 23) now follows it and owns that anchor, so this row ends at that slug instead (the same hand-over
slices 17 to 22 made; the Dussehra 2027 file's row ends at this slug). The
festival_registry.py rows only mutate the sandbox copy; the slice does not edit that file (#1764). The article count
(101 when this slice landed) in tests/test_learn_inbound_links.py and the og card are pinned by test files the harness does not mutate. No date-gate
source was added for this page (one date, the registry's), so there is no date-gate row here."""

_T = "src/astro_ai/templates/learn/onam-2027.html"
_DT = "src/astro_ai/templates/learn/dussehra-2027.html"
_NT = "src/astro_ai/templates/learn/navratri-2027.html"
_GT = "src/astro_ai/templates/learn/ganga-dussehra-2027.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_H = "src/astro_ai/static/learn/onam-2027/hero.svg"
_K = "src/astro_ai/knowledge/vedic_reference.md"
_KR = "src/astro_ai/knowledge/rashis.md"
_RT = "src/astro_ai/routes/learn.py"

_ROW = "test_on_registry_row_weekday_and_ephemeris_agree"
_WIN = "test_on_shravana_window_words_are_the_ephemeris_and_move_when_the_numbers_move"
_SIMHA = "test_on_sun_in_simha_month_words"
_SENT = "test_on_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these"
_RECK = "test_on_the_page_attributes_the_date_to_drik_claims_no_rule_and_prints_no_retired_overstatement"
_DIG = "test_on_only_12_september_and_2027_and_the_nakshatra_degrees_are_printed"
_CNT = "test_on_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them"
_BAN = "test_on_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_HYG = "test_on_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent"
_FAQ = "test_on_faqs_state_the_date_the_reckoning_and_what_is_left_off_and_json_ld_carries_them"
_LLM = "test_on_rendering_the_page_makes_no_llm_or_storage_call"
_LINKS = "test_on_the_page_links_exactly_the_hub_and_the_panchang"
_INB = "test_on_dussehra_links_here_and_the_edge_reaches_the_sitemap_index_and_the_festivals_card"
_HERO = "test_on_the_hero_is_one_gold_tick_and_one_dark_bar_that_begins_before_it_and_ends_past_it"
_CORP = "test_on_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it"

_S1 = "<p>Onam 2027 is on <strong>Sunday, 12 September 2027 (Drik Panchang, New Delhi)</strong>, the day of Shravana nakshatra"
_S3 = "<p>Onam is on <strong>Sunday, 12 September 2027 (Drik Panchang, New Delhi)</strong>, in IST."
_S2_P = ("  <p>It gives no clock time and no time window for any rite, because this site has no sourced window to give."
         "</p>\n")
_S4_P = ("<p>Drik Panchang lists Onam on this day, with the rule printed as &ldquo;Sun in Simha &amp; Shravana "
         "Nakshatra&rdquo;, and this page follows that rule.</p>\n\n")
_S5_P = ("<p>This page names no hour of the day at which the nakshatra must be running, and chooses the day by no rule of "
         "its own.</p>\n\n")
_S8_P = ("<p>The Sun is in Simha from mid-August to mid-September, and Shravana falls inside that stay once, in the days "
         "around Onam.</p>\n\n")
_S9 = ("This site&rsquo;s ephemeris reads Shravana as beginning in the small hours of Sunday morning and ending early on "
       "Monday morning.")
_S9B = ("These times are computed here, not taken from Drik Panchang; another almanac may differ by a few minutes.")
_S10 = ("On this site&rsquo;s ephemeris Shravana is running at sunrise, at midday and at sunset on Sunday, at New Delhi and "
        "also at Thiruvananthapuram and Kochi.")
_S11_P = ("<p>Kerala&rsquo;s own almanacs may reckon the Sun&rsquo;s entry into Simha and the end of a nakshatra slightly "
          "differently, and this page has not checked them; the date here is Drik Panchang&rsquo;s for New Delhi.</p>\n\n")
_STORY = "It tells no story of the day and describes no custom of it."
_CLOSE_END = "see the <a href=\"/festivals\">festivals page</a>.</p>"
_HERO_TICK = "    <path d=\"M160 70L160 250\"/>\n"
_HERO_BAR = "  <rect x=\"100\" y=\"150\" width=\"120\" height=\"20\" rx=\"10\" ry=\"10\" fill=\"#140F1C\"/>"
_REG_DATES = ("dates={2026: \"2026-08-26\", 2027: \"2027-09-12\", 2028: \"2028-09-01\"},\n"
              "        rule=\"Thiruvonam nakshatra with the Sun in Simha (Chingam, Malayalam solar month)\",")
_DS_REL = "related=(\"navratri-2027\", \"diwali-2027\", \"vivah-muhurat-2027\", \"onam-2027\"),"
_ON_REL = ("related=(\"dussehra-2027\", \"ganesh-chaturthi-2027\", \"vivah-muhurat-2027\", "
           "\"hartalika-teej-2027\"),")
_FAQ1_RULE = "which prints the rule as \\u201cSun in Simha & Shravana Nakshatra\\u201d. This page follows that rule"
_FAQ2_WIN = ("This site's ephemeris reads Shravana as beginning in the small hours of Sunday morning and ending early on "
             "Monday morning (computed here")
_FAQ3_A = "No clock time, no window for any rite, and no word on what the day is good for; no story and no custom of the day"
_ON_TAIL = "        llm_summary=\"\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"hartalika-teej-2027\""


def _add(tail: str, test: str) -> tuple[str, str, str]:
    """(old, new, test) for text added after the closing callout's story sentence."""
    return _STORY, _STORY + " " + tail, test


MUTATIONS = [
    # --- S1, S2, the tip, S3, S4 ------------------------------------------------------------------------------------
    ("#1749 onam-2027: S1 moves the date to Saturday 11 September", _T, _S1,
         _S1.replace("Sunday, 12 September", "Saturday, 11 September"), _SENT),
    ("#1749 onam-2027: S1 moves the date to Monday 13 September", _T, _S1,
         _S1.replace("Sunday, 12 September", "Monday, 13 September"), _SENT),
    ("#1749 onam-2027: S1 changes only the weekday", _T, _S1, _S1.replace("Sunday,", "Monday,"), _SENT),
    ("#1749 onam-2027: S1 drops the city from the source", _T, _S1, _S1.replace("Drik Panchang, New Delhi", "Drik Panchang"), _SENT),
    ("#1749 onam-2027: S1 drops the source", _T, _S1, _S1.replace(" (Drik Panchang, New Delhi)", ""), _SENT),
    ("#1749 onam-2027: S1 turns Shravana into Dhanishta", _T, _S1, _S1.replace("Shravana nakshatra", "Dhanishta nakshatra"), _SENT),
    ("#1749 onam-2027: S1 puts the Sun in Kanya", _T, "with the Sun in Simha. This page gives the date",
         "with the Sun in Kanya. This page gives the date", _SENT),
    ("#1749 onam-2027: S1B stops saying how the date is reckoned", _T, "This page gives the date and how it is reckoned.",
         "This page gives the date.", _SENT),
    ("#1749 onam-2027: S1B says the sunrise rule gives the date", _T, "This page gives the date and how it is reckoned.",
         "This page gives the date and says the sunrise rule gives it.", _RECK),
    ("#1749 onam-2027: S2, the no-window sentence, is removed", _T, _S2_P, "", _SENT),
    ("#1749 onam-2027: S2 is given a second reason", _T, "no sourced window to give.</p>",
         "no sourced window to give, because the window differs by city.</p>", _RECK),
    ("#1749 onam-2027: the tip callout loses its Panchang link", _T, "<a href=\"/panchang\">Open the Panchang</a>",
         "Open the Panchang", _LINKS),
    ("#1749 onam-2027: the tip callout is given a clock time", _T, "for your city and any date you choose.</p>",
         "for your city and any date you choose, for instance 06:04 IST.</p>", _DIG),
    ("#1749 onam-2027: S3 moves the date to 11 September", _T, _S3,
         _S3.replace("Sunday, 12 September", "Saturday, 11 September"), _SENT),
    ("#1749 onam-2027: S3 changes only the weekday", _T, _S3, _S3.replace("Sunday,", "Monday,"), _SENT),
    ("#1749 onam-2027: S3 drops the source", _T, _S3, _S3.replace(" (Drik Panchang, New Delhi)", ""), _SENT),
    ("#1749 onam-2027: S3 drops the time zone", _T, ", in IST. That is the date", ". That is the date", _SENT),
    ("#1749 onam-2027: S3 unlinks the festivals page", _T, "its <a href=\"/festivals\">festivals page</a> carry",
         "its festivals page carry", _LINKS),
    ("#1749 onam-2027: S4 is removed", _T, _S4_P, "", _SENT),
    ("#1749 onam-2027: S4 drops the rule as Drik prints it", _T, "with the rule printed as &ldquo;Sun in Simha &amp; Shravana Nakshatra&rdquo;, and",
         "and", _SENT),
    ("#1749 onam-2027: S4 turns the rule into a Drik sunrise rule", _T, "and this page follows that rule.</p>",
         "and Drik Panchang applies the sunrise rule.</p>", _RECK),
    ("#1749 onam-2027: S4 says Drik lists Onam on Monday", _T, _S4_P, _S4_P.replace("on this day", "on Monday"), _SENT),
    ("#1749 onam-2027: S4 prints Drik's Shravana end as a clock time", _T, "and this page follows that rule.</p>",
         "and prints Shravana upto 06:04 AM.</p>", _DIG),
    # --- the festival registry row ---------------------------------------------------------------------------------
    ("#1749 onam-2027: the festival registry row's date moves to 13 September", _FR, _REG_DATES,
         _REG_DATES.replace("2027-09-12", "2027-09-13"), _ROW),
    ("#1749 onam-2027: the festival registry row's date moves to 13 September (the window test)", _FR, _REG_DATES,
         _REG_DATES.replace("2027-09-12", "2027-09-13"), _WIN),
    ("#1749 onam-2027: the festival registry row's date moves to the August Shravana (the Simha test)", _FR, _REG_DATES,
         _REG_DATES.replace("2027-09-12", "2027-08-16"), _SIMHA),
    ("#1749 onam-2027: the festival registry row's rule is no longer Thiruvonam", _FR, _REG_DATES,
         _REG_DATES.replace("Thiruvonam nakshatra", "Atham nakshatra"), _ROW),
    ("#1749 onam-2027: the festival registry row's rule is no longer in Simha", _FR, _REG_DATES,
         _REG_DATES.replace("Sun in Simha", "Sun in Kanya"), _ROW),
    ("#1749 onam-2027: the festival registry row's 2026 date moves (the control is pinned)", _FR, _REG_DATES,
         _REG_DATES.replace("2026-08-26", "2026-08-27"), _ROW),
    ("#1749 onam-2027: the festival registry row's 2028 date moves (the control is pinned)", _FR, _REG_DATES,
         _REG_DATES.replace("2028-09-01", "2028-09-02"), _ROW),
    ("#1749 onam-2027: the festival registry row's slug no longer matches the article", _FR,
         "        slug=\"onam\",\n        name_en=\"Onam (Thiruvonam)\",",
         "        slug=\"thiruvonam\",\n        name_en=\"Onam (Thiruvonam)\",", _INB),
    ("#1749 onam-2027: the festival registry row's observance_window is changed (it is data, pinned)", _FR,
         "rule=\"Thiruvonam nakshatra with the Sun in Simha (Chingam, Malayalam solar month)\",\n        observance_window=\"sunrise\",",
         "rule=\"Thiruvonam nakshatra with the Sun in Simha (Chingam, Malayalam solar month)\",\n        observance_window=\"aparahna\",", _HYG),
    # --- S5 ---------------------------------------------------------------------------------------------------------
    ("#1749 onam-2027: S5 is removed", _T, _S5_P, "", _SENT),
    ("#1749 onam-2027: S5 claims a rule of the page's own", _T, "and chooses the day by no rule of its own.</p>",
         "and chooses the day by a rule of its own.</p>", _SENT),
    ("#1749 onam-2027: S5 chooses the day by the sunrise rule", _T, "and chooses the day by no rule of its own.</p>",
         "and chooses the day by the sunrise rule.</p>", _RECK),
    ("#1749 onam-2027: S5 names an hour for the nakshatra", _T, "names no hour of the day at which", "names the hour of the day at which", _SENT),
    ("#1749 onam-2027: S5 is merged into the S4 paragraph", _T, "follows that rule.</p>\n\n<p>This page names no hour",
         "follows that rule. This page names no hour", _SENT),
    # --- S6 ---------------------------------------------------------------------------------------------------------
    ("#1749 onam-2027: S6 says Onam is kept by a tithi", _T, "Onam is not kept by a tithi.", "Onam is kept by a tithi.", _SENT),
    ("#1749 onam-2027: S6 puts the Moon in Dhanishta", _T, "in the nakshatra Shravana while", "in the nakshatra Dhanishta while", _SENT),
    ("#1749 onam-2027: S6 puts the Sun in Kanya", _T, "in the sign Simha.</p>", "in the sign Kanya.</p>", _SENT),
    ("#1749 onam-2027: S6 gives the rule a sunrise", _T, "while the Sun is in the sign Simha.</p>",
         "while the Sun is in the sign Simha, by the sunrise rule.</p>", _RECK),
    ("#1749 onam-2027: S6 generalises to every year", _T, "It falls on the day", "It falls, every year, on the day", _RECK),
    # --- S7 ---------------------------------------------------------------------------------------------------------
    ("#1749 onam-2027: S7 says 28 divisions", _T, "one of 27 equal divisions", "one of 28 equal divisions", _DIG),
    ("#1749 onam-2027: S7 says 12 degrees wide", _T, "each 13 degrees 20 minutes wide", "each 12 degrees 20 minutes wide", _DIG),
    ("#1749 onam-2027: S7 says 21st", _T, "Shravana is the 22nd,", "Shravana is the 21st,", _DIG),
    ("#1749 onam-2027: S7 moves Shravana to Aquarius", _T, "of Capricorn.", "of Aquarius.", _SENT),
    ("#1749 onam-2027: S7 starts Shravana at 12 degrees", _T, "from 10 degrees to 23 degrees", "from 12 degrees to 23 degrees", _DIG),
    ("#1749 onam-2027: S7B calls Simha the tropical Leo", _T, "Simha is the sidereal Leo", "Simha is the tropical Leo", _SENT),
    ("#1749 onam-2027: S7B drops the Lahiri frame", _T, "the sidereal (Lahiri) zodiac", "the sidereal zodiac", _SENT),
    # --- S8 ---------------------------------------------------------------------------------------------------------
    ("#1749 onam-2027: S8 moves the stay to mid-July", _T, "from mid-August to mid-September", "from mid-July to mid-September", _SENT),
    ("#1749 onam-2027: S8 prints the Sankranti date", _T, "from mid-August to mid-September", "from 17 August to mid-September", _DIG),
    ("#1749 onam-2027: S8 says Shravana falls inside the stay twice", _T, "falls inside that stay once", "falls inside that stay twice", _SENT),
    ("#1749 onam-2027: S8 names Atham", _T, "in the days around Onam.</p>", "in the days around Atham.</p>", _BAN),
    ("#1749 onam-2027: S8 is removed", _T, _S8_P, "", _SENT),
    # --- S9 ---------------------------------------------------------------------------------------------------------
    ("#1749 onam-2027: S9 moves the start to the afternoon", _T, "beginning in the small hours of Sunday morning",
         "beginning on Sunday afternoon", _SENT),
    ("#1749 onam-2027: S9 moves the start to Saturday", _T, "in the small hours of Sunday morning", "in the small hours of Saturday morning", _SENT),
    ("#1749 onam-2027: S9 moves the end to late Monday", _T, "ending early on Monday morning", "ending late on Monday morning", _SENT),
    ("#1749 onam-2027: S9 moves the end to Tuesday", _T, "ending early on Monday morning", "ending early on Tuesday morning", _SENT),
    ("#1749 onam-2027: S9 prints Monday's sunrise (the knife-edge)", _T, "ending early on Monday morning.",
         "ending early on Monday morning, before sunrise.", _RECK),
    ("#1749 onam-2027: S9 says Monday is excluded", _T, "ending early on Monday morning.",
         "ending early on Monday morning, so Monday is excluded.", _RECK),
    ("#1749 onam-2027: S9 prints the start as a clock time", _T, "in the small hours of Sunday morning",
         "in the small hours of Sunday morning, at 02:58", _DIG),
    ("#1749 onam-2027: S9B drops its computed-here disclosure", _T, "These times are computed here, not taken from Drik Panchang; another",
         "Another", _SENT),
    ("#1749 onam-2027: S9B says the times are taken from Drik Panchang", _T, "computed here, not taken from Drik Panchang;",
         "taken from Drik Panchang;", _SENT),
    ("#1749 onam-2027: S9B says another almanac may differ by an hour", _T, "may differ by a few minutes.", "may differ by an hour.", _BAN),
    ("#1749 onam-2027: S9 is merged into the S8 paragraph", _T, "in the days around Onam.</p>\n\n<p>This site&rsquo;s ephemeris reads",
         "in the days around Onam. This site&rsquo;s ephemeris reads", _SENT),
    # --- S10 --------------------------------------------------------------------------------------------------------
    ("#1749 onam-2027: S10 drops the sunset", _T, ", at midday and at sunset on Sunday", " and at midday on Sunday", _SENT),
    ("#1749 onam-2027: S10 moves the day to Monday (a Monday sunrise sentence)", _T, "at sunset on Sunday, at New Delhi",
         "at sunset on Monday, at New Delhi", _RECK),
    ("#1749 onam-2027: S10 names Kerala instead of the two cities", _T, "at Thiruvananthapuram and Kochi", "in Kerala", _CNT),
    ("#1749 onam-2027: S10 drops Kochi", _T, " at New Delhi and also at Thiruvananthapuram and Kochi.", " at New Delhi and also at Thiruvananthapuram.", _SENT),
    ("#1749 onam-2027: S10 claims Kerala counts by sunrise", _T, "at Thiruvananthapuram and Kochi.</p>",
         "at Thiruvananthapuram and Kochi, where Kerala uses sunrise.</p>", _RECK),
    # --- S11 --------------------------------------------------------------------------------------------------------
    ("#1749 onam-2027: S11 is removed", _T, _S11_P, "", _SENT),
    ("#1749 onam-2027: S11 says the page has checked Kerala's almanacs", _T, "this page has not checked them", "this page has checked them", _SENT),
    ("#1749 onam-2027: S11 asserts how Kerala reckons", _T, "Kerala&rsquo;s own almanacs may reckon", "Kerala uses sunrise and may reckon", _RECK),
    ("#1749 onam-2027: S11 gives Kerala a sunrise rule", _T, "slightly differently, and", "slightly differently, by a sunrise rule, and", _RECK),
    # --- banned content injected into the closing callout ---------------------------------------------------------
    ("#1749 onam-2027: Mahabali's return is printed", _T, *_add("Mahabali returns for one day.", _BAN)),
    ("#1749 onam-2027: Vamana is printed", _T, *_add("Vamana sent him down.", _BAN)),
    ("#1749 onam-2027: the pookalam is printed", _T, *_add("A pookalam is laid at the door.", _BAN)),
    ("#1749 onam-2027: the sadya is printed", _T, *_add("The sadya is served on a banana leaf.", _BAN)),
    ("#1749 onam-2027: payasam is printed", _T, *_add("It ends with payasam.", _BAN)),
    ("#1749 onam-2027: onakkodi is printed", _T, *_add("Onakkodi is given.", _BAN)),
    ("#1749 onam-2027: boat races are printed", _T, *_add("Vallamkali boat races follow.", _BAN)),
    ("#1749 onam-2027: Thiruvathira kali and Pulikali are printed", _T, *_add("Thiruvathira kali and Pulikali fill the day.", _BAN)),
    ("#1749 onam-2027: Atham and the ten days are printed", _T, *_add("The ten days begin with Atham.", _BAN)),
    ("#1749 onam-2027: Hasta is printed", _T, *_add("Hasta comes nine days earlier.", _BAN)),
    ("#1749 onam-2027: Chingam is printed", _T, *_add("It is kept in Chingam.", _BAN)),
    ("#1749 onam-2027: Thiruvonam is printed", _T, *_add("It is also called Thiruvonam.", _BAN)),
    ("#1749 onam-2027: Malayalam is printed", _T, *_add("It follows the Malayalam calendar.", _BAN)),
    ("#1749 onam-2027: Kollavarsham is printed", _T, *_add("It begins the Kollavarsham year.", _BAN)),
    ("#1749 onam-2027: the festival is called a Kerala harvest festival", _T, *_add("It is Kerala's harvest festival.", _BAN)),
    ("#1749 onam-2027: 'all communities' is printed", _T, *_add("It is kept by all communities.", _BAN)),
    ("#1749 onam-2027: 'more than a religious festival' is printed", _T, *_add("It is more than a religious festival.", _BAN)),
    ("#1749 onam-2027: Dhanishta is printed", _T, *_add("Dhanishta follows on Monday.", _BAN)),
    ("#1749 onam-2027: Vamana Jayanti is printed", _T, *_add("Vamana Jayanti is the same day.", _BAN)),
    ("#1749 onam-2027: a muhurat is printed", _T, *_add("There is a muhurat.", _BAN)),
    ("#1749 onam-2027: Drik's Shravana end is printed as a clock time", _T, *_add("Shravana ends at 06:04 AM.", _DIG)),
    ("#1749 onam-2027: the Sankranti date is printed", _T, *_add("The Sun enters Simha on 17 August.", _DIG)),
    ("#1749 onam-2027: the Atham date is printed", _T, *_add("Atham is on 3 September.", _DIG)),
    ("#1749 onam-2027: another year is printed", _T, *_add("In 2028 it is on 1 September.", _DIG)),
    ("#1749 onam-2027: auspicious is printed", _T, *_add("It is an auspicious day.", _BAN)),
    ("#1749 onam-2027: 'every year' is printed", _T, *_add("It is the same every year.", _BAN)),
    ("#1749 onam-2027: a sunrise-rule sentence is printed", _T, *_add("So the sunrise rule gives Sunday.", _RECK)),
    ("#1749 onam-2027: 'only Sunday has Shravana' is printed", _T, *_add("Only Sunday has Shravana at sunrise.", _RECK)),
    ("#1749 onam-2027: 'Monday is excluded' is printed", _T, *_add("Monday is excluded.", _RECK)),
    ("#1749 onam-2027: a Drik rule is asserted", _T, *_add("Drik Panchang applies the sunrise rule.", _RECK)),
    ("#1749 onam-2027: a Kerala rule is asserted", _T, *_add("Kerala follows its own rule.", _RECK)),
    # --- the closing callout's disclosures dropped -----------------------------------------------------------------
    ("#1749 onam-2027: the closing callout drops the no-story disclosure", _T, _STORY + " ", "", _SENT),
    ("#1749 onam-2027: the closing callout drops the which-hours disclosure", _T, " It does not say which hours of the day suit any rite.", "", _SENT),
    ("#1749 onam-2027: the closing callout drops the own-computation disclosure", _T,
         " The Shravana times are this site&rsquo;s own computation, given in words, and the page carries 2027 only.", "", _SENT),
    ("#1749 onam-2027: the closing callout drops the no-sourced-statement sentence", _T,
         " This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page.",
         "", _SENT),
    ("#1749 onam-2027: the closing callout stops saying the date is Drik's", _T, " The date is Drik Panchang&rsquo;s for New Delhi.", "", _SENT),
    ("#1749 onam-2027: the closing callout drops its festivals link", _T, _CLOSE_END, "see the festivals page.</p>", _LINKS),
    ("#1749 onam-2027: the closing callout gains an outbound learn link", _T, _CLOSE_END,
         "see the <a href=\"/festivals\">festivals page</a>. Read <a href=\"/learn/dussehra-2027/\">Dussehra 2027</a>.</p>", _LINKS),
    ("#1749 onam-2027: the closing callout gains an external link", _T, _CLOSE_END,
         "see the <a href=\"/festivals\">festivals page</a> or <a href=\"https://www.drikpanchang.com/\">Drik</a>.</p>", _LINKS),
    ("#1749 onam-2027: the date-source stamp comment is removed", _T,
         "geoname-id 1261481), IST, read 2026-12-20 by astro-auditor", "IST", _SENT),
    ("#1749 onam-2027: the lastmod header is stale", _T, "{# lastmod: 2026-12-20 #}", "{# lastmod: 2026-12-19 #}", _SENT),
    # --- the registry entry -----------------------------------------------------------------------------------------
    ("#1749 onam-2027: the registry entry's FAQ 1 moves the date to 11 September", _R,
         "Onam 2027 is on Sunday, 12 September 2027, as listed by Drik Panchang for New Delhi",
         "Onam 2027 is on Saturday, 11 September 2027, as listed by Drik Panchang for New Delhi", _FAQ),
    ("#1749 onam-2027: the registry entry's FAQ 1 drops the quoted rule", _R, _FAQ1_RULE,
         "which prints the rule. This page follows that rule", _FAQ),
    ("#1749 onam-2027: the registry entry's FAQ 1 attributes a sunrise rule to Drik", _R, _FAQ1_RULE,
         "which applies the sunrise rule. This page follows that rule", _RECK),
    ("#1749 onam-2027: the registry entry's FAQ 1 pastes the registry's Mahabali copy", _R, "This page follows that rule: Onam is the day",
         "Mahabali returns for one day. This page follows that rule: Onam is the day", _HYG),
    ("#1749 onam-2027: the registry entry's FAQ 2 says Onam is kept by a tithi", _R, "Onam is not kept by a tithi. It falls",
         "Onam is kept by a tithi. It falls", _FAQ),
    ("#1749 onam-2027: the registry entry's FAQ 2 says the 21st nakshatra", _R, "the 22nd of the 27 nakshatras", "the 21st of the 27 nakshatras", _FAQ),
    ("#1749 onam-2027: the registry entry's FAQ 2 moves the start to the afternoon", _R,
         "beginning in the small hours of Sunday morning and ending early", "beginning on Sunday afternoon and ending early", _FAQ),
    ("#1749 onam-2027: the registry entry's FAQ 2 moves the end to Tuesday", _R,
         "ending early on Monday morning (computed here", "ending early on Tuesday morning (computed here", _FAQ),
    ("#1749 onam-2027: the registry entry's FAQ 2 prints Monday's sunrise", _R, _FAQ2_WIN,
         _FAQ2_WIN.replace("Monday morning (computed", "Monday morning, before sunrise (computed"), _RECK),
    ("#1749 onam-2027: the registry entry's FAQ 2 drops the disclosure", _R, "Monday morning (computed here, not taken from Drik Panchang; another almanac may differ by a few minutes)",
         "Monday morning", _FAQ),
    ("#1749 onam-2027: the registry entry's FAQ 2 claims a rule of its own", _R, "chooses the day by no rule of its own.", "chooses the day by a rule of its own.", _FAQ),
    ("#1749 onam-2027: the registry entry's FAQ 2 names Kerala", _R, "in the sidereal (Lahiri) zodiac.", "in the sidereal (Lahiri) zodiac, as Kerala does.", _FAQ),
    ("#1749 onam-2027: the registry entry's FAQ 3 tells the story", _R, _FAQ3_A, _FAQ3_A.replace("no story and no custom", "the story and the custom"), _FAQ),
    ("#1749 onam-2027: the registry entry's FAQ 3 question changes", _R, "\"q\": \"What is left off this page?\"", "\"q\": \"What does this page not give?\"", _FAQ),
    ("#1749 onam-2027: the registry entry's SEO description moves the date", _R,
         "seo_description=\"Onam 2027 is on Sunday, 12 September (Drik", "seo_description=\"Onam 2027 is on Saturday, 11 September (Drik", _HYG),
    ("#1749 onam-2027: the registry entry's SEO title moves the date", _R, "seo_title=\"Onam 2027: Date, 12 September\",",
         "seo_title=\"Onam 2027: Date, 13 September\",", _HYG),
    ("#1749 onam-2027: the registry entry's title claims Kerala's method", _R,
         "title=\"Onam 2027: Date, and the Nakshatra That Fixes It\",", "title=\"Onam 2027: Date, by the Kerala Sunrise Rule\",", _HYG),
    ("#1749 onam-2027: the registry entry's summary gains a rite time", _R, "with no clock time and no window for any rite.\",\n        seo_title=\"Onam 2027",
         "with the rite at 06:04 IST.\",\n        seo_title=\"Onam 2027", _HYG),
    ("#1749 onam-2027: the registry entry's related slugs lose Dussehra", _R, _ON_REL,
         "related=(\"ganesh-chaturthi-2027\", \"vivah-muhurat-2027\", \"hartalika-teej-2027\"),", _HYG),
    ("#1749 onam-2027: the registry entry's related slugs gain Ganga Dussehra", _R, _ON_REL,
         "related=(\"dussehra-2027\", \"ganesh-chaturthi-2027\", \"vivah-muhurat-2027\", \"hartalika-teej-2027\", "
         "\"ganga-dussehra-2027\"),", _HYG),
    ("#1749 onam-2027: the registry entry's hero path changes", _R, "hero_image=\"/static/learn/onam-2027/hero.svg\",",
         "hero_image=\"/static/learn/dussehra-2027/hero.svg\",", _HYG),
    ("#1749 onam-2027: the registry entry opens the LLM path with a summary", _R, _ON_TAIL,
         "        llm_summary=\"Keypoints:\\n• Onam 2027\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"hartalika-teej-2027\"", _HYG),
    ("#1749 onam-2027: rendering the article calls storage", _RT,
         "    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",",
         "    from astro_ai import storage\n    storage.get(\"x\")\n    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",", _LLM),
    # --- the inbound edge on Dussehra's page, the sitemap, the index and the festivals card -------------------------
    ("#1749 onam-2027: Dussehra's related slugs lose onam-2027", _R, _DS_REL,
         "related=(\"navratri-2027\", \"diwali-2027\", \"vivah-muhurat-2027\"),", _INB),
    ("#1749 onam-2027: Dussehra's related slugs gain onam-2027 twice", _R, _DS_REL,
         "related=(\"navratri-2027\", \"diwali-2027\", \"vivah-muhurat-2027\", \"onam-2027\", \"onam-2027\"),", _INB),
    ("#1749 onam-2027: Dussehra's template is given a body link to Onam", _DT, "the date Drik Panchang lists.",
         "the date Drik Panchang lists. Read <a href=\"/learn/onam-2027/\">Onam 2027</a>.", _INB),
    ("#1749 onam-2027: Dussehra's template lastmod is bumped", _DT, "{# lastmod: 2026-12-19 #}", "{# lastmod: 2026-12-20 #}", _INB),
    ("#1749 onam-2027: Navratri's page is given a link to this page", _NT, "and Dussehra comes after it",
         "and Dussehra comes after it, then <a href=\"/learn/onam-2027/\">Onam</a>", _INB),
    # --- the corpus and the reference lines the page rests on -------------------------------------------------------
    ("#1749 onam-2027: the corpus gains a source for the festival", _K, "Nakshatras are the **27 divisions of the 360° zodiac**",
         "Onam falls on the Thiruvonam nakshatra in Chingam.\nNakshatras are the **27 divisions of the 360° zodiac**", _CORP),
    ("#1749 onam-2027: the corpus Shravana row changes", _K, "| 22 | **Shravana** | Cap 10°00'–23°20' |",
         "| 22 | **Shravana** | Aqu 10°00'–23°20' |", _RECK),
    ("#1749 onam-2027: the corpus nakshatra width line changes", _K, "Nakshatras are the **27 divisions of the 360° zodiac**",
         "Nakshatras are the **28 divisions of the 360° zodiac**", _RECK),
    ("#1749 onam-2027: the corpus Leo row changes", _KR, "| Leo (Simha) | Sun |", "| Leo (Simha) | Moon |", _RECK),
    ("#1749 onam-2027: the corpus sunrise-rule line changes", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> \"Look at the moonrise to determine a Tithi.", _RECK),
    # --- the hero ----------------------------------------------------------------------------------------------------
    ("#1749 onam-2027: the hero gains a circle", _H, _HERO_BAR, _HERO_BAR + "\n  <circle cx=\"160\" cy=\"160\" r=\"20\" fill=\"#C8A44D\"/>", _HERO),
    ("#1749 onam-2027: the hero gains a text element", _H, _HERO_BAR, _HERO_BAR + "\n  <text x=\"160\" y=\"300\">Onam</text>", _HERO),
    ("#1749 onam-2027: the hero gains a second tick", _H, _HERO_TICK, _HERO_TICK + "    <path d=\"M240 70L240 250\"/>\n", _HERO),
    ("#1749 onam-2027: the hero loses its tick", _H, _HERO_TICK, "", _HERO),
    ("#1749 onam-2027: the hero's tick is not vertical", _H, "M160 70L160 250", "M160 70L170 250", _HERO),
    ("#1749 onam-2027: the hero's bar begins on the tick", _H, "<rect x=\"100\" y=\"150\"", "<rect x=\"158\" y=\"150\"", _HERO),
    ("#1749 onam-2027: the hero's bar ends before the tick", _H, "width=\"120\" height=\"20\"", "width=\"40\" height=\"20\"", _HERO),
    ("#1749 onam-2027: the hero's bar is a square", _H, "width=\"120\" height=\"20\"", "width=\"20\" height=\"20\"", _HERO),
    ("#1749 onam-2027: the hero's tick is no longer gold", _H, "stroke=\"#C8A44D\" stroke-width=\"4\"", "stroke=\"#9E2B25\" stroke-width=\"4\"", _HERO),
    ("#1749 onam-2027: the hero's bar is gold, not dark", _H, "fill=\"#140F1C\"/>", "fill=\"#C8A44D\"/>", _HERO),
    ("#1749 onam-2027: the hero's tick is thick", _H, "stroke-width=\"4\" stroke-linecap", "stroke-width=\"14\" stroke-linecap", _HERO),
    ("#1749 onam-2027: the hero's bar pokes out of the tick's span", _H, "<rect x=\"100\" y=\"150\"", "<rect x=\"100\" y=\"60\"", _HERO),
    ("#1749 onam-2027: the hero's header no longer says it states no date, time or verdict", _H,
         "Purely illustrative: it states no date, time or verdict.", "Purely illustrative.", _HERO),
    ("#1749 onam-2027: the hero's title and description ids no longer match", _H, "<title id=\"title-on27\">", "<title id=\"title-on26\">", _HERO),
]
