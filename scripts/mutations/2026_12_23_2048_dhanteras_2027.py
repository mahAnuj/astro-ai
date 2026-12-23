"""#2048 (slice 30): /learn/dhanteras-2027/ -- ONE date (Wednesday, 27 October 2027, Drik Panchang, the registry's dhanteras row,
"Kartika Krishna Trayodashi"; this site's own sunrise rule at New Delhi gives the same day), how the sunrise rule is applied
(Dwadashi at Tuesday's sunrise, Trayodashi at Wednesday's, exactly one sunrise inside, the window in words), the two month
names Drik prints (Kartika, Ashwina), and nothing else.

Each row breaks one claim the page or its registry entry makes (the date moved or its weekday or source dropped, the festival
name dropped from the dated line so the date gate can no longer attribute it, the registry row's dates, rule, window and
name, the tithi's degree or ordinal changed, the sunrise tithis moved, the window words moved off the ephemeris, the "same
day" sentence turned into a difference or a rule for Drik, the month sentences stripped of Drik or given a classical voice, a
Dhanvantari / metal / gold / diya / yama / Lakshmi / Kubera / pradosh / muhurat / Diwali / Narak Chaturdashi / auspicious /
clock time / Thursday / 2028 / city / lord injected into the closing callout, the registry entry's FAQ and SEO and related
slugs and hero, the LLM path opened, Karva Chauth 2027's `related` losing or doubling this slug, the festivals-card lookup
flipped, the date gate gaining a Trayodashi ComputedSource, the corpus given a source for the festival, the hero) and names
the test in tests/test_dhanteras_2027_claims.py that must go red. Written with the page so the gate is proven able to fail,
not assumed. The rows are the key rows per group; every test in the claims file is named by at least one.

This entry was the last Article when it landed, so its LLM-path row anchored on `def all_articles`; the Narak Chaturdashi 2027
entry (scripts/mutations/2026_12_23_2048_narak_chaturdashi_2027.py, slice 31) now owns that anchor and this file's row ends at
that slug instead (the same hand-over slices 17 to 30 made). This entry's `related` is also the host of the slice-31 inbound
edge: it gained narak-chaturdashi-2027 as its fourth card, so the related rows carry it. Its FAQ 1 and FAQ 3 and the "lasts a
little under 22 hours" sentence of its FAQ 2 are echoed by the Narak entry's, so those anchors reach into the part that names
THIS festival's weekday (the preflight needs each anchor to match exactly once). The festival_registry.py rows only mutate the
sandbox copy; the slice does not edit that file (the row's unsourced copy was rewritten to Drik's attribution by #2106, whose own
rows are in 2026_12_23_2106_2122_dhanteras_narak_registry_copy.py). The article count (110 since
slice 31) in tests/test_learn_inbound_links.py and the og card are pinned by test files the harness does not mutate. NO ComputedSource was added for this slice: the two sources agree, so the
gate rows here only prove that adding a Trayodashi key, or dropping the festival name, turns the page's claims red."""

_T = "src/astro_ai/templates/learn/dhanteras-2027.html"
_KT = "src/astro_ai/templates/learn/karva-chauth-2027.html"
_SPT = "src/astro_ai/templates/learn/sharad-purnima-2027.html"
_DST = "src/astro_ai/templates/learn/diwali-2027.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_GATE = "scripts/verify_learn_article_dates.py"
_H = "src/astro_ai/static/learn/dhanteras-2027/hero.svg"
_K = "src/astro_ai/knowledge/vedic_reference.md"
_RT = "src/astro_ai/routes/learn.py"

_ROW = "test_dh_registry_row_the_weekdays_the_ephemeris_and_the_one_year_agreement"
_TAB = "test_dh_the_sunrise_tithi_table_exactly_one_new_delhi_sunrise_falls_in_the_trayodashi_and_other_cities_agree"
_WIN = "test_dh_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move"
_SENT = "test_dh_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these"
_LINES = "test_dh_the_page_states_its_one_date_on_its_own_line_with_one_source"
_GT = "test_dh_the_date_gate_reads_the_date_from_the_registry_source_and_the_controls_turn_it_red"
_RULE = "test_dh_the_page_attributes_the_date_to_drik_agrees_with_the_sunrise_rule_and_claims_no_rule_for_drik"
_DIG = "test_dh_only_27_october_2027_and_these_digits_are_printed"
_CNT = "test_dh_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them"
_BAN = "test_dh_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_MON = "test_dh_the_month_names_are_drik_s_and_the_amanta_and_suklanta_fork_rests_on_the_corpus"
_HYG = "test_dh_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent"
_FAQ = "test_dh_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them"
_LLM = "test_dh_rendering_the_page_makes_no_llm_or_storage_call"
_LNK = "test_dh_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page"
_INB = "test_dh_karva_links_here_the_edge_reaches_the_sitemap_the_index_and_there_is_no_shadow"
_PAN = "test_dh_the_panchang_pages_show_the_trayodashi_at_sunrise_on_the_wednesday_and_the_registry_copy_as_it_ships"
_HERO = "test_dh_the_hero_is_three_gold_ticks_and_one_short_dark_bar_lying_across_only_the_middle_one"
_COR = "test_dh_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it"

_CI1 = ('<p>Drik Panchang (New Delhi) lists Dhanteras on <strong>Wednesday, 27 October 2027</strong>, in Kartika, '
        'Krishna Trayodashi.</p>')
_CI2 = '<p>This site&rsquo;s own sunrise rule, applied for New Delhi, gives the same day.</p>'
_D2 = ('<p>This site&rsquo;s <a href="/festivals">festivals page</a> lists the same day as Dhanteras (Dhantrayodashi), as '
       'Drik Panchang does.</p>')
_W1 = ('This site&rsquo;s ephemeris reads the Trayodashi as beginning in the small hours of Wednesday, a little after midnight '
       'and well before Wednesday&rsquo;s sunrise in New Delhi, and ending late on Wednesday evening, after '
       'Wednesday&rsquo;s sunset, so it lasts a little under 22 hours.')
_T1 = "The Trayodashi begins and ends on Wednesday, so Wednesday&rsquo;s is the only sunrise inside it."
_M1B = ('In the amanta reckoning a month begins just after the New Moon; in the other, which the classical text calls suklanta '
        'and Drik Panchang calls purnimanta, a month ends with the Shukla fortnight, at the Full Moon.')
_M1C = ('Drik Panchang names the month of this day Kartika in the purnimanta reckoning and Ashwina in the amanta '
        'reckoning.')
_M1D = ('These are Drik Panchang&rsquo;s names, not a classical statement, and this page does not say which reckoning to '
        'follow.')
_N1_P = '<p>This page reads New Delhi only; for another city, use the <a href="/panchang">Panchang</a>.</p>\n\n'
_CLOSING_ANCHOR = "It does not say which hours of any day suit any rite."
_CLOSE_END = 'see the <a href="/festivals">festivals page</a>.</p>'
_HERO_T1 = '    <path d="M70 70L70 250"/>\n'
_HERO_T2 = '    <path d="M170 70L170 250"/>\n'
_HERO_T3 = '    <path d="M270 70L270 250"/>\n'
_HERO_BAR = '  <rect x="140" y="150" width="95" height="20" rx="10" ry="10" fill="#140F1C"/>'
_REG_D = 'dates={2026: "2026-11-06", 2027: "2027-10-27", 2028: "2028-10-15"},'
_REG_RULE = 'rule="Kartika Krishna Trayodashi (purnimanta), as listed by Drik Panchang (New Delhi)",'
_REG_OBS = 'observance_window="Trayodashi tithi, as listed by Drik Panchang (New Delhi)",'
_REG_NAME = 'name_en="Dhanteras (Dhantrayodashi)",\n        name_hi="धनतेरस (धनत्रयोदशी)",'
_REG_NOTE = 'note_en="Listed by Drik Panchang (New Delhi): the Trayodashi (13th)'
_KC_REL = 'related=("sharad-purnima-2027", "diwali-2027", "dussehra-2027", "dhanteras-2027"),'
_DH_TAIL = ('        llm_summary="",\n        qa_status="unaudited",\n    ),\n    Article(\n'
            '        slug="narak-chaturdashi-2027"')
_DH_REL = 'related=("karva-chauth-2027", "diwali-2027", "sharad-purnima-2027", "narak-chaturdashi-2027"),'
_FAQ1_A = "Krishna Trayodashi. This site's own sunrise rule, applied for New Delhi, gives the same day."
_FAQ2_WIN = ("reads the Trayodashi as beginning in the small hours of Wednesday, a little after midnight and well before "
             "Wednesday's sunrise in New Delhi, and ending late on Wednesday evening, after Wednesday's sunset, so it lasts a "
             "little under 22 hours (computed here, not taken from Drik Panchang)")
_FAQ2_TITH = ("By that rule, in New Delhi the tithi at Tuesday's sunrise is Krishna Dwadashi, the twelfth tithi of the waning "
              "fortnight, and at Wednesday's sunrise it is Krishna Trayodashi, the thirteenth.")
_FAQ2_END = "The Trayodashi begins and ends on Wednesday, so Wednesday's is the only sunrise inside it."
_FAQ3_A = ("It does not explain what the festival is, what is done on it, or how it relates to the days around it. It does not "
           "say which hours of any day suit any rite. This site has no sourced statement of any of these. The Wednesday date")


def _add(tail: str, test: str) -> tuple[str, str, str]:
    """(old, new, test) for text added after the closing callout's "which hours of any day suit any rite" sentence."""
    return _CLOSING_ANCHOR, _CLOSING_ANCHOR + " " + tail, test


MUTATIONS = [
    # --- the callout: the one date, its weekday and its source ----------------------------------------------------------------
    ("#2048 dhanteras-2027: CI1 moves Drik's date to 28 October", _T, _CI1,
         _CI1.replace("Wednesday, 27 October", "Thursday, 28 October"), _SENT),
    ("#2048 dhanteras-2027: CI1 moves Drik's date to 26 October", _T, _CI1,
         _CI1.replace("Wednesday, 27 October", "Tuesday, 26 October"), _DIG),
    ("#2048 dhanteras-2027: CI1 changes only Drik's weekday (the date gate reads Gate 2 red)", _T, _CI1,
         _CI1.replace("Wednesday,", "Thursday,"), _GT),
    ("#2048 dhanteras-2027: CI1 moves the year to 2028 (the date gate reads Gate 1 red)", _T, _CI1,
         _CI1.replace("27 October 2027", "27 October 2028"), _GT),
    ("#2048 dhanteras-2027: CI1 drops the festival name (the date gate can no longer attribute it)", _T, _CI1,
         _CI1.replace("lists Dhanteras on", "lists the day on"), _GT),
    ("#2048 dhanteras-2027: CI1 drops the festival name (the one-source-per-line pin)", _T, _CI1,
         _CI1.replace("lists Dhanteras on", "lists the day on"), _LINES),
    ("#2048 dhanteras-2027: CI1 drops the source", _T, _CI1, _CI1.replace("Drik Panchang (New Delhi) lists", "It lists"), _SENT),
    ("#2048 dhanteras-2027: CI1 drops New Delhi", _T, _CI1, _CI1.replace(" (New Delhi)", ""), _SENT),
    ("#2048 dhanteras-2027: CI1 moves the tithi to the waxing half", _T, _CI1, _CI1.replace("Krishna Trayodashi", "Shukla Trayodashi"), _SENT),
    ("#2048 dhanteras-2027: CI1 names the Dwadashi", _T, _CI1, _CI1.replace("Krishna Trayodashi", "Krishna Dwadashi"), _SENT),
    ("#2048 dhanteras-2027: CI1 names Ashwina as Drik's month", _T, _CI1, _CI1.replace("in Kartika,", "in Ashwina,"), _SENT),
    ("#2048 dhanteras-2027: CI1 names the month Kartik (a bare month the corpus has no word for)", _T, _CI1,
         _CI1.replace("in Kartika,", "in Kartik,"), _BAN),
    ("#2048 dhanteras-2027: CI1 carries a second date on its line", _T, _CI1,
         _CI1.replace("Krishna Trayodashi.</p>", "Krishna Trayodashi; and <strong>Thursday, 28 October 2027</strong>.</p>"), _LINES),
    ("#2048 dhanteras-2027: CI1 gives Drik a rule", _T, _CI1, _CI1.replace("lists Dhanteras on", "follows a rule and lists Dhanteras on"), _RULE),
    ("#2048 dhanteras-2027: CI2 turns the same day into a different day", _T, _CI2,
         _CI2.replace("gives the same day", "gives a different day"), _SENT),
    ("#2048 dhanteras-2027: CI2 gives Thursday", _T, _CI2, _CI2.replace("gives the same day", "gives Thursday"), _BAN),
    ("#2048 dhanteras-2027: CI2 prints a second date", _T, _CI2,
         _CI2.replace("gives the same day.", "gives the same day, 27 October 2027."), _LINES),
    ("#2048 dhanteras-2027: CI2 carries the Chaturthi-source key phrase (the key must be on no page)", _T, _CI2,
         _CI2.replace("This site&rsquo;s own sunrise rule, applied for New Delhi,", "This site&rsquo;s sunrise reckoning places the Chaturthi tithi"), _LINES),
    ("#2048 dhanteras-2027: CI2 loses 'own'", _T, _CI2, _CI2.replace("own ", ""), _SENT),
    ("#2048 dhanteras-2027: CI2 names Drik beside the sunrise rule", _T, _CI2,
         _CI2.replace("This site&rsquo;s own sunrise rule", "Drik Panchang follows this site&rsquo;s own sunrise rule"), _RULE),
    ("#2048 dhanteras-2027: CI2 calls the two sources two dates", _T, _CI2,
         _CI2.replace("gives the same day.", "gives the same day, so there are two dates."), _RULE),
    ("#2048 dhanteras-2027: CI2 is removed", _T, "  " + _CI2 + "\n", "", _SENT),
    ("#2048 dhanteras-2027: the labelled callout loses its label", _T, '<div class="callout-label">In short</div>',
         '<div class="callout-label">Summary</div>', _SENT),
    ("#2048 dhanteras-2027: the tip callout loses its Panchang link", _T, '<a href="/panchang">Open the Panchang</a>',
         "Open the Panchang", _LNK),
    ("#2048 dhanteras-2027: the tip callout is given a clock time", _T, "for your city and any date you choose.</p>",
         "for your city and any date you choose, for instance 06:29 IST.</p>", _DIG),
    # --- the date paragraph -----------------------------------------------------------------------------------------------------
    ("#2048 dhanteras-2027: D2 says the festivals page lists the next day", _T, _D2, _D2.replace("the same day", "the next day"), _SENT),
    ("#2048 dhanteras-2027: D2 unlinks the festivals page", _T, _D2, _D2.replace('<a href="/festivals">festivals page</a>', "festivals page"), _LNK),
    ("#2048 dhanteras-2027: D2 says the festivals page follows Drik", _T, _D2, _D2.replace(", as Drik Panchang does.", ", because it follows Drik Panchang."), _RULE),
    ("#2048 dhanteras-2027: D2 links a /learn page", _T, _D2, _D2.replace("does.</p>", 'does. See <a href="/learn/diwali-2027/">Diwali</a>.</p>'), _LNK),
    ("#2048 dhanteras-2027: D2 names Dhanteras a third time", _T, _D2, _D2.replace("does.</p>", "does, as Dhanteras.</p>"), _CNT),
    ("#2048 dhanteras-2027: D2 drops the Dhantrayodashi name", _T, _D2, _D2.replace(" (Dhantrayodashi)", ""), _SENT),
    ("#2048 dhanteras-2027: D2 prints the Dhantrayodashi name twice", _T, _D2, _D2.replace("(Dhantrayodashi)", "(Dhantrayodashi, Dhantrayodashi)"), _CNT),
    # --- the tithi: the ordinal, the degree, the paksha, the corpus spelling ---------------------------------------------------------
    ("#2048 dhanteras-2027: R1 calls Trayodashi the twelfth tithi", _T, "Trayodashi is the thirteenth tithi of a fortnight.", "Trayodashi is the twelfth tithi of a fortnight.", _SENT),
    ("#2048 dhanteras-2027: R1B makes the fortnight the waxing half", _T, "In the waning, Krishna, fortnight", "In the waxing, Shukla, fortnight", _SENT),
    ("#2048 dhanteras-2027: R1B calls Trayodashi the 13th tithi of the month", _T, "it is the 28th of the lunar month", "it is the 13th of the lunar month", _DIG),
    ("#2048 dhanteras-2027: R1B calls Trayodashi the 27th tithi of the month", _T, "it is the 28th of the lunar month", "it is the 27th of the lunar month", _DIG),
    ("#2048 dhanteras-2027: R1B counts 29 tithis in the month", _T, "month&rsquo;s 30 tithis", "month&rsquo;s 29 tithis", _DIG),
    ("#2048 dhanteras-2027: R1B drops 'classical'", _T, "and the classical table spells it", "and the table spells it", _CNT),
    ("#2048 dhanteras-2027: R1B spells the table's word as the page's own", _T, "spells it Trayodasi.", "spells it Trayodashi.", _SENT),
    ("#2048 dhanteras-2027: R1B names the lord of the tithi", _T, "spells it Trayodasi.", "spells it Trayodasi, with Jupiter as its lord.", _BAN),
    ("#2048 dhanteras-2027: R1C says a tithi is 10 degrees", _T, "changes by exactly 12 degrees", "changes by exactly 10 degrees", _DIG),
    ("#2048 dhanteras-2027: R1C measures the tithi between the Moon and the Ascendant", _T, "the Moon and the Sun changes", "the Moon and the Ascendant changes", _SENT),
    ("#2048 dhanteras-2027: R2 chooses the day by sunset", _T, "running at sunrise, and a tithi can span two civil days",
         "running at sunset, and a tithi can span two civil days", _SENT),
    ("#2048 dhanteras-2027: R2 says a tithi never spans two days", _T, "and a tithi can span two civil days.", "and a tithi never spans two civil days.", _SENT),
    ("#2048 dhanteras-2027: R2 generalises to every year", _T, "and a tithi can span two civil days.", "and a tithi can span two civil days, every year.", _BAN),
    ("#2048 dhanteras-2027: R2B puts Trayodashi at Tuesday's sunrise", _T, "at Tuesday&rsquo;s sunrise is Krishna Dwadashi", "at Tuesday&rsquo;s sunrise is Krishna Trayodashi", _SENT),
    ("#2048 dhanteras-2027: R2B puts Dwadashi at Wednesday's sunrise", _T, "at Wednesday&rsquo;s sunrise it is Krishna Trayodashi.", "at Wednesday&rsquo;s sunrise it is Krishna Dwadashi.", _SENT),
    ("#2048 dhanteras-2027: R2B moves Tuesday's tithi to the waxing half", _T, "is Krishna Dwadashi, the twelfth", "is Shukla Dwadashi, the twelfth", _SENT),
    ("#2048 dhanteras-2027: R2B calls the Dwadashi the eleventh tithi", _T, "Krishna Dwadashi, the twelfth tithi", "Krishna Dwadashi, the eleventh tithi", _SENT),
    ("#2048 dhanteras-2027: R2B drops the New Delhi qualifier", _T, "By that rule, in New Delhi the tithi", "By that rule the tithi", _SENT),
    ("#2048 dhanteras-2027: R2B prints the tithi indices", _T, "the twelfth tithi of the waning fortnight,", "the twelfth tithi (index 26) of the waning fortnight,", _BAN),
    ("#2048 dhanteras-2027: R2B prints the Trayodashi's lord", _T, "and at Wednesday&rsquo;s sunrise it is Krishna Trayodashi.", "and at Wednesday&rsquo;s sunrise it is Krishna Trayodashi, ruled by Jupiter.", _BAN),
    ("#2048 dhanteras-2027: R2B names the tithi after the Trayodashi", _T, "and at Wednesday&rsquo;s sunrise it is Krishna Trayodashi.", "and at Wednesday&rsquo;s sunrise it is Krishna Trayodashi, before the Chaturdashi.", _BAN),
    ("#2048 dhanteras-2027: R2C says Thursday", _T, "falls on Wednesday in New Delhi.", "falls on Thursday in New Delhi.", _SENT),
    ("#2048 dhanteras-2027: R2C drops the New Delhi qualifier", _T, "falls on Wednesday in New Delhi.", "falls on Wednesday.", _SENT),
    ("#2048 dhanteras-2027: R2C says the rule decides", _T, "So by the sunrise rule, the Trayodashi tithi falls on Wednesday in New Delhi.",
         "So the sunrise rule decides: the Trayodashi tithi falls on Wednesday in New Delhi.", _RULE),
    ("#2048 dhanteras-2027: R2C is removed", _T, " So by the sunrise rule, the Trayodashi tithi falls on Wednesday in New Delhi.", "", _SENT),
    # --- W1: the window words ---------------------------------------------------------------------------------------------------------
    ("#2048 dhanteras-2027: W1 moves the start to Tuesday evening", _T, "beginning in the small hours of Wednesday, a little after midnight and well before Wednesday&rsquo;s sunrise",
         "beginning on Tuesday evening, a little after Tuesday&rsquo;s sunset and well before Wednesday&rsquo;s sunrise", _SENT),
    ("#2048 dhanteras-2027: W1 says the start is long after midnight", _T, "a little after midnight and well before", "long after midnight and well before", _SENT),
    ("#2048 dhanteras-2027: W1 says the start is just before sunrise", _T, "and well before Wednesday&rsquo;s sunrise", "and just before Wednesday&rsquo;s sunrise", _SENT),
    ("#2048 dhanteras-2027: W1 moves the start to Wednesday morning", _T, "beginning in the small hours of Wednesday,", "beginning on Wednesday morning,", _BAN),
    ("#2048 dhanteras-2027: W1 moves the start to the night", _T, "beginning in the small hours of Wednesday,", "beginning in the night of Wednesday,", _BAN),
    ("#2048 dhanteras-2027: W1 moves the end to the afternoon", _T, "ending late on Wednesday evening, after Wednesday&rsquo;s sunset", "ending on Wednesday afternoon, before Wednesday&rsquo;s sunset", _SENT),
    ("#2048 dhanteras-2027: W1 moves the end to Thursday", _T, "ending late on Wednesday evening,", "ending late on Thursday evening,", _SENT),
    ("#2048 dhanteras-2027: W1 moves the end to just after sunset", _T, "ending late on Wednesday evening, after Wednesday&rsquo;s sunset", "ending on Wednesday evening, just after Wednesday&rsquo;s sunset", _SENT),
    ("#2048 dhanteras-2027: W1 moves the end to the pradosh", _T, "ending late on Wednesday evening,", "ending in the pradosh,", _BAN),
    ("#2048 dhanteras-2027: W1 moves the end to dusk", _T, "ending late on Wednesday evening,", "ending at dusk,", _BAN),
    ("#2048 dhanteras-2027: W1 says it lasts 24 hours", _T, "a little under 22 hours", "a little under 24 hours", _DIG),
    ("#2048 dhanteras-2027: W1 says it lasts a little over 22 hours", _T, "a little under 22 hours", "a little over 22 hours", _SENT),
    ("#2048 dhanteras-2027: W1 says it lasts nearly a day", _T, "so it lasts a little under 22 hours", "so it lasts nearly a day", _SENT),
    ("#2048 dhanteras-2027: W1 prints the start as a clock time", _T, "beginning in the small hours of Wednesday,", "beginning at 01:04 on Wednesday,", _DIG),
    ("#2048 dhanteras-2027: W1 prints the end as a clock time", _T, "ending late on Wednesday evening,", "ending at 22:50 on Wednesday,", _DIG),
    ("#2048 dhanteras-2027: W1 counts minutes", _T, "a little under 22 hours", "21 hours and 46 minutes", _DIG),
    ("#2048 dhanteras-2027: W1 drops the New Delhi qualifier on the start", _T, "sunrise in New Delhi, and ending", "sunrise, and ending", _SENT),
    ("#2048 dhanteras-2027: W1B drops its computed-here disclosure", _T, "These times are computed here, not taken from Drik Panchang.", "These times are given.", _SENT),
    ("#2048 dhanteras-2027: W1B says the times are taken from Drik Panchang", _T, "computed here, not taken from Drik Panchang.", "taken from Drik Panchang.", _SENT),
    ("#2048 dhanteras-2027: W1B prints Drik's own clock time", _T, "These times are computed here, not taken from Drik Panchang.", "These times are computed here, not taken from Drik Panchang (which prints 10:49 PM).", _DIG),
    ("#2048 dhanteras-2027: W1B says the times agree with Drik's to within two minutes", _T, "These times are computed here, not taken from Drik Panchang.",
         "These times are computed here and agree with Drik Panchang to within about two minutes.", _BAN),
    ("#2048 dhanteras-2027: W1 is split from its paragraph", _T, "so it lasts a little under 22 hours. These times", "so it lasts a little under 22 hours.</p>\n\n<p>These times", _SENT),
    # --- T1: one sunrise inside ---------------------------------------------------------------------------------------------------------
    ("#2048 dhanteras-2027: T1 spans two civil days", _T, "The Trayodashi begins and ends on Wednesday,", "The Trayodashi spans Wednesday and Thursday,", _SENT),
    ("#2048 dhanteras-2027: T1 spans Tuesday and Wednesday", _T, "The Trayodashi begins and ends on Wednesday,", "The Trayodashi begins on Tuesday and ends on Wednesday,", _SENT),
    ("#2048 dhanteras-2027: T1 names the Trayodashi's sunrise count as two", _T, "so Wednesday&rsquo;s is the only sunrise inside it.", "so Wednesday&rsquo;s is one of two sunrises inside it.", _SENT),
    ("#2048 dhanteras-2027: T1 names Thursday's sunrise", _T, "so Wednesday&rsquo;s is the only sunrise inside it.", "so Wednesday&rsquo;s is the only sunrise inside it, and Thursday&rsquo;s is the next.", _BAN),
    ("#2048 dhanteras-2027: T1 is removed", _T, " " + _T1, "", _SENT),
    ("#2048 dhanteras-2027: T1 says why Drik lists the day", _T, _T1, _T1 + " That is why Drik Panchang lists it.", _RULE),
    # --- the month paragraph: Drik's names and the corpus's one fork ------------------------------------------------------------------------
    ("#2048 dhanteras-2027: M1 says there are three ways to reckon a month", _T, "A lunar month can be reckoned in two ways.", "A lunar month can be reckoned in three ways.", _SENT),
    ("#2048 dhanteras-2027: M1B makes the amanta month begin at the Full Moon", _T, "a month begins just after the New Moon;", "a month begins just after the Full Moon;", _SENT),
    ("#2048 dhanteras-2027: M1B gives suklanta to Drik instead of the classical text", _T, "which the classical text calls suklanta and Drik Panchang calls purnimanta",
         "which Drik Panchang calls suklanta and the classical text calls purnimanta", _MON),
    ("#2048 dhanteras-2027: M1B gives purnimanta a classical voice", _T, "and Drik Panchang calls purnimanta,", "and the classical text calls purnimanta,", _MON),
    ("#2048 dhanteras-2027: M1B drops Drik from the purnimanta name", _T, "which the classical text calls suklanta and Drik Panchang calls purnimanta,",
         "which the classical text calls suklanta,", _CNT),
    ("#2048 dhanteras-2027: M1B ends the month with the Krishna fortnight", _T, "a month ends with the Shukla fortnight, at the Full Moon.", "a month ends with the Krishna fortnight, at the New Moon.", _SENT),
    ("#2048 dhanteras-2027: M1C gives the month names a classical voice", _T, "Drik Panchang names the month of this day Kartika", "The classical text names the month of this day Kartika", _MON),
    ("#2048 dhanteras-2027: M1C names the month Kartik", _T, "names the month of this day Kartika in", "names the month of this day Kartik in", _BAN),
    ("#2048 dhanteras-2027: M1C names the amanta month Ashwin", _T, "and Ashwina in the amanta reckoning.", "and Ashwin in the amanta reckoning.", _BAN),
    ("#2048 dhanteras-2027: M1C swaps the two month names", _T, "Kartika in the purnimanta reckoning and Ashwina in the amanta reckoning.", "Ashwina in the purnimanta reckoning and Kartika in the amanta reckoning.", _SENT),
    ("#2048 dhanteras-2027: M1C adds Gujarat (a region Drik was not read to name for this day)", _T, "and Ashwina in the amanta reckoning.", "and Ashwina in the amanta reckoning, followed in Gujarat.", _BAN),
    ("#2048 dhanteras-2027: M1C adds the same day in every state", _T, "and Ashwina in the amanta reckoning.", "and Ashwina in the amanta reckoning, and says the day is the same in every state.", _MON),
    ("#2048 dhanteras-2027: M1C says the day is the same every year", _T, "and Ashwina in the amanta reckoning.", "and Ashwina in the amanta reckoning, the same every year.", _BAN),
    ("#2048 dhanteras-2027: M1C names a third month", _T, "and Ashwina in the amanta reckoning.", "and Ashwina or Bhadrapada in the amanta reckoning.", _BAN),
    ("#2048 dhanteras-2027: M1D drops 'not a classical statement'", _T, "These are Drik Panchang&rsquo;s names, not a classical statement, and", "These are Drik Panchang&rsquo;s names, and", _MON),
    ("#2048 dhanteras-2027: M1D says which reckoning to follow", _T, "and this page does not say which reckoning to follow.", "and this page follows the amanta reckoning.", _RULE),
    ("#2048 dhanteras-2027: M1D chooses the purnimanta reckoning", _T, "and this page does not say which reckoning to follow.", "and this page chooses the purnimanta reckoning.", _SENT),
    ("#2048 dhanteras-2027: M1D names the names as the classical text's own", _T, "These are Drik Panchang&rsquo;s names,", "These are the classical text&rsquo;s names,", _MON),
    ("#2048 dhanteras-2027: the month paragraph is stripped to one reckoning", _T, "<p>A lunar month can be reckoned in two ways.", "<p>A lunar month can be reckoned in one way, but this page names no month.", _SENT),
    ("#2048 dhanteras-2027: the month heading changes", _T, "<h2>Purnimanta and amanta are two reckonings</h2>", "<h2>The month of the day</h2>", _SENT),
    ("#2048 dhanteras-2027: the date heading changes", _T, "<h2>The date, and where it comes from</h2>", "<h2>The date</h2>", _SENT),
    ("#2048 dhanteras-2027: the reckoning heading changes", _T, "<h2>How the day is reckoned</h2>", "<h2>How the day is reckoned, in full</h2>", _SENT),
    # --- N1 and the closing callout -----------------------------------------------------------------------------------------------------------
    ("#2048 dhanteras-2027: N1 names Kolkata", _T, "This page reads New Delhi only;", "This page reads Kolkata only;", _BAN),
    ("#2048 dhanteras-2027: N1 drops its Panchang link", _T, _N1_P, _N1_P.replace('<a href="/panchang">Panchang</a>', "Panchang"), _LNK),
    ("#2048 dhanteras-2027: N1 is removed", _T, _N1_P, "", _SENT),
    ("#2048 dhanteras-2027: the closing callout carries another year", _T, "and the page carries 2027 only", "and the page carries 2027 and 2028", _DIG),
    ("#2048 dhanteras-2027: the closing callout drops its no-source sentence", _T,
         "This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page. ",
         "", _SENT),
    ("#2048 dhanteras-2027: the closing callout calls the Wednesday date this site's own", _T, "The Wednesday date is Drik Panchang&rsquo;s for New Delhi.",
         "The Wednesday date is this site&rsquo;s own for New Delhi.", _SENT),
    ("#2048 dhanteras-2027: the closing callout drops the festivals link", _T, _CLOSE_END, "see the festivals page.</p>", _LNK),
    ("#2048 dhanteras-2027: the closing callout links a /learn page", _T, _CLOSE_END,
         'see the <a href="/festivals">festivals page</a> and <a href="/learn/diwali-2027/">Diwali</a>.</p>', _LNK),
    ("#2048 dhanteras-2027: the closing callout links the older Diwali page", _T, _CLOSE_END,
         'see the <a href="/festivals">festivals page</a> and <a href="/learn/diwali-muhurat-2026/">Diwali</a>.</p>', _LNK),
    ("#2048 dhanteras-2027: the closing callout adds Dhanvantari", _T, *_add("Dhanvantari is remembered on this day.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Ayurveda", _T, *_add("Ayurveda keeps the day as its own.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds amrita", _T, *_add("The pot of amrita rose from the churning.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds buying metal", _T, *_add("Buy metal on this day.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds gold", _T, *_add("Gold or silver is bought.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds a new vessel", _T, *_add("A new vessel is the older custom.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds wealth", _T, *_add("The day is for wealth.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds the dhan of the name", _T, *_add("The dhan of the name is money.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds thirteen diyas", _T, *_add("Thirteen diyas are lit.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds a lamp", _T, *_add("A lamp is lit.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds the yama deepam", _T, *_add("The yama deepam faces south.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds untimely death", _T, *_add("It protects against untimely death.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds the threshold", _T, *_add("Clean the threshold.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Lakshmi", _T, *_add("Lakshmi is worshipped.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Kubera", _T, *_add("Kubera is worshipped.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Krishna as a deity", _T, *_add("Krishna is remembered.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Ganesha", _T, *_add("Ganesha is remembered.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds pradosh", _T, *_add("The pradosh is the time.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds the pradosh window", _T, *_add("The pradosh window at dusk is what counts.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Vrishabha", _T, *_add("Vrishabha lagna is the time.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds a muhurat", _T, *_add("The muhurat is short.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds dusk", _T, *_add("It is kept at dusk.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds a puja", _T, *_add("A puja is performed.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds worship", _T, *_add("The household worships.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds a rite", _T, *_add("The rite is kept on the Wednesday.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds a fast", _T, *_add("Some keep a fast.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds a mantra", _T, *_add("A mantra is recited.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds health", _T, *_add("The day belongs to health.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds the first day of Diwali", _T, *_add("It is the first day of Diwali.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Diwali", _T, *_add("Diwali follows it.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Deepavali", _T, *_add("Deepavali begins here.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Narak Chaturdashi", _T, *_add("Narak Chaturdashi follows.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Kali Chaudas", _T, *_add("Kali Chaudas follows.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Govardhan Puja", _T, *_add("Govardhan Puja follows.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Bhai Dooj", _T, *_add("Bhai Dooj ends the sequence.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds the five days", _T, *_add("It opens the five days.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Karva Chauth", _T, *_add("Karva Chauth comes earlier.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Sharad Purnima", _T, *_add("Sharad Purnima comes earlier.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Navratri", _T, *_add("Navratri ends before it.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Amavasya", _T, *_add("The Amavasya follows.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Kartik", _T, *_add("Kartik is the month.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Ashwin", _T, *_add("Ashwin is the month.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds a third Kartika", _T, *_add("Kartika is the month.", _CNT)),
    ("#2048 dhanteras-2027: the closing callout adds a second Ashwina", _T, *_add("Ashwina is the month.", _CNT)),
    ("#2048 dhanteras-2027: the closing callout adds a third Dhanteras", _T, *_add("Dhanteras is the name.", _CNT)),
    ("#2048 dhanteras-2027: the closing callout adds the tithi after the Trayodashi", _T, *_add("Chaturdashi follows.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds a second Dwadashi", _T, *_add("Dwadashi comes before.", _CNT)),
    ("#2048 dhanteras-2027: the closing callout adds an auspiciousness verdict", _T, *_add("The Trayodashi is auspicious.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds the best time", _T, *_add("The best time is the evening.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds favourable", _T, *_add("It is a favourable day.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds an avoid-list", _T, *_add("Avoid a wedding on the Trayodashi.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds a custom", _T, *_add("This is the custom.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds a popularity claim", _T, *_add("It is a popular day.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds a clock time", _T, *_add("The tithi begins at 01:04 IST.", _DIG)),
    ("#2048 dhanteras-2027: the closing callout adds an hour count", _T, *_add("It lasts 21 hours.", _DIG)),
    ("#2048 dhanteras-2027: the closing callout adds Thursday", _T, *_add("Thursday is the day after.", _DIG)),
    ("#2048 dhanteras-2027: the closing callout dates the Tuesday", _T, *_add("Tuesday is 26 October.", _DIG)),
    ("#2048 dhanteras-2027: the closing callout adds the year 2026", _T, *_add("It fell on 6 November in 2026.", _DIG)),
    ("#2048 dhanteras-2027: the closing callout adds the year 2028", _T, *_add("It falls on 15 October in 2028.", _DIG)),
    ("#2048 dhanteras-2027: the closing callout adds Kolkata", _T, *_add("In Kolkata the tithi is the same.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds Punjab", _T, *_add("In Punjab it is the same day.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds the lord", _T, *_add("Jupiter is the lord of the Trayodashi.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds the tithi index", _T, *_add("The tithi index is 27.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds a nakshatra", _T, *_add("The Moon is in Rohini nakshatra.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout names Drik's rule", _T, *_add("Drik Panchang follows the pradosh rule.", _RULE)),
    ("#2048 dhanteras-2027: the closing callout says Drik uses pradosh", _T, *_add("Drik Panchang uses pradosh.", _RULE)),
    ("#2048 dhanteras-2027: the closing callout calls Drik wrong", _T, *_add("Drik Panchang is wrong.", _RULE)),
    ("#2048 dhanteras-2027: the closing callout says the rule always gives the day", _T, *_add("The sunrise rule always gives the day.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout says every year", _T, *_add("It is the same every year.", _BAN)),
    ("#2048 dhanteras-2027: the closing callout adds because", _T, *_add("This is because the page has no source.", _RULE)),
    ("#2048 dhanteras-2027: the closing callout says the sources differ", _T, *_add("The two sources differ.", _RULE)),
    # --- the template header -----------------------------------------------------------------------------------------------------------------
    ("#2048 dhanteras-2027: the lastmod header is stale", _T, "{# lastmod: 2026-12-23 #}", "{# lastmod: 2026-12-20 #}", _SENT),
    # --- the festival registry row -------------------------------------------------------------------------------------------------------------
    ("#2048 dhanteras-2027: the festival registry row's 2027 date moves to 28 October (the row test)", _FR, _REG_D,
         _REG_D.replace("2027-10-27", "2027-10-28"), _ROW),
    ("#2048 dhanteras-2027: the festival registry row's 2027 date moves to 26 October (the sunrise table)", _FR, _REG_D,
         _REG_D.replace("2027-10-27", "2027-10-26"), _TAB),
    ("#2048 dhanteras-2027: the festival registry row's 2027 date moves (the window test)", _FR, _REG_D,
         _REG_D.replace("2027-10-27", "2027-10-28"), _WIN),
    ("#2048 dhanteras-2027: the festival registry row's 2027 date moves (the festivals card)", _FR, _REG_D,
         _REG_D.replace("2027-10-27", "2027-10-26"), _INB),
    ("#2048 dhanteras-2027: the festival registry row's 2027 date moves (the date gate)", _FR, _REG_D,
         _REG_D.replace("2027-10-27", "2027-10-28"), _GT),
    ("#2048 dhanteras-2027: the festival registry row's 2027 date moves (the panchang box)", _FR, _REG_D,
         _REG_D.replace("2027-10-27", "2027-10-28"), _PAN),
    ("#2048 dhanteras-2027: the festival registry row's 2026 date moves to the sunrise-Trayodashi day (the one-year datum)", _FR, _REG_D,
         _REG_D.replace("2026-11-06", "2026-11-07"), _ROW),
    ("#2048 dhanteras-2027: the festival registry row's 2028 date moves to the sunrise-Trayodashi day (the one-year datum)", _FR, _REG_D,
         _REG_D.replace("2028-10-15", "2028-10-16"), _ROW),
    ("#2048 dhanteras-2027: the festival registry row's 2028 date moves (the year-blind card)", _FR, _REG_D,
         _REG_D.replace("2028-10-15", "2028-10-17"), _INB),
    ("#2048 dhanteras-2027: the festival registry row's rule is no longer Kartika Krishna Trayodashi", _FR, _REG_RULE,
         _REG_RULE.replace("Kartika Krishna Trayodashi", "Ashwina Krishna Trayodashi"), _ROW),
    ("#2048 dhanteras-2027: the festival registry row's observance_window is changed (it is data, pinned)", _FR, _REG_OBS,
         'observance_window="sunrise",', _ROW),
    ("#2048 dhanteras-2027: the festival registry row's name no longer matches the page's registry source", _FR, _REG_NAME,
         'name_en="Dhanteras",\n        name_hi="धनतेरस (धनत्रयोदशी)",', _ROW),
    ("#2048 dhanteras-2027: the festival registry row loses the Dhanteras phrase (the date gate cannot attribute the dated line)", _FR, _REG_NAME,
         'name_en="Dhantrayodashi",\n        name_hi="धनतेरस (धनत्रयोदशी)",', _GT),
    ("#2048 dhanteras-2027: the festival registry row's slug no longer matches the article", _FR,
         '        slug="dhanteras",\n        name_en="Dhanteras (Dhantrayodashi)",',
         '        slug="dhan-teras",\n        name_en="Dhanteras (Dhantrayodashi)",', _INB),
    ("#2048 dhanteras-2027: the festival registry row's note_en loses the Drik attribution (the panchang box ships it)", _FR, _REG_NOTE,
         'note_en="The Trayodashi (13th)', _PAN),
    ("#2048 dhanteras-2027: the festival registry row's note_en is rewritten (the registry copy ships as written)", _FR, _REG_NOTE,
         'note_en="Dhanteras (Dhantrayodashi) is on this day.', _HYG),
    ("#2048 dhanteras-2027: the card lookup requires another year", _FR, '    prefix = fest.slug + "-"\n',
         '    prefix = fest.slug + "-2026"\n', _INB),
    ("#2048 dhanteras-2027: the card lookup returns no article for an exact-slug match", _FR,
         "        if article.slug == fest.slug or article.slug.startswith(prefix):",
         "        if article.slug == fest.slug:", _INB),
    # --- the date gate: no Trayodashi ComputedSource, and the festival name stays the registry's -------------------------------------------------
    ("#2048 dhanteras-2027: the date gate gains a Trayodashi computed source (the page needs none)", _GATE,
         'sources["sunrise reckoning places the chaturthi"] = ComputedSource(', 'sources["sunrise reckoning places the trayodashi"] = ComputedSource(', _GT),
    ("#2048 dhanteras-2027: the date gate's Chaturthi key is renamed after Dhanteras (a computed key on the festival name)", _GATE,
         'sources["sunrise reckoning places the chaturthi"] = ComputedSource(', 'sources["dhanteras sunrise reckoning"] = ComputedSource(', _GT),
    # --- the registry entry ----------------------------------------------------------------------------------------------------------------------
    ("#2048 dhanteras-2027: the registry entry's FAQ 1 moves Drik's date to 28 October", _R,
         "Drik Panchang (New Delhi) lists Dhanteras on Wednesday, 27 October 2027, in Kartika, Krishna Trayodashi.",
         "Drik Panchang (New Delhi) lists Dhanteras on Thursday, 28 October 2027, in Kartika, Krishna Trayodashi.", _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 1 turns the same day into a different day", _R, _FAQ1_A,
         _FAQ1_A.replace("gives the same day", "gives a different day"), _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 1 calls Drik wrong", _R, _FAQ1_A, _FAQ1_A + " Drik is wrong.", _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 1 pastes the registry's observance copy", _R, _FAQ1_A,
         _FAQ1_A + " Buying metal is the day's best-known custom.", _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 1 question changes", _R, '"q": "When is Dhanteras in 2027?",',
         '"q": "When is Dhantrayodashi in 2027?",', _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 2 moves the start to Tuesday evening", _R,
         "beginning in the small hours of Wednesday, a little after midnight and well before Wednesday's sunrise in New Delhi, and ending",
         "beginning on Tuesday evening, a little after Tuesday's sunset and well before Wednesday's sunrise in New Delhi, and ending", _WIN),
    ("#2048 dhanteras-2027: the registry entry's FAQ 2 moves the end to Wednesday afternoon", _R,
         "ending late on Wednesday evening, after Wednesday's sunset, so it lasts",
         "ending on Wednesday afternoon, before Wednesday's sunset, so it lasts", _WIN),
    ("#2048 dhanteras-2027: the registry entry's FAQ 2 says under 24 hours", _R, "Wednesday's sunset, so it lasts a little under 22 hours (computed here",
         "Wednesday's sunset, so it lasts a little under 24 hours (computed here", _WIN),
    ("#2048 dhanteras-2027: the registry entry's FAQ 2 says long after midnight", _R, "a little after midnight and well before Wednesday's sunrise",
         "long after midnight and well before Wednesday's sunrise", _WIN),
    ("#2048 dhanteras-2027: the registry entry's FAQ 2 drops the computed-here disclosure", _R,
         _FAQ2_WIN, _FAQ2_WIN.replace(" (computed here, not taken from Drik Panchang)", ""), _WIN),
    ("#2048 dhanteras-2027: the registry entry's FAQ 2 puts Trayodashi at Tuesday's sunrise", _R, _FAQ2_TITH,
         _FAQ2_TITH.replace("Krishna Dwadashi", "Krishna Trayodashi"), _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 2 puts Dwadashi at Wednesday's sunrise", _R, _FAQ2_TITH,
         _FAQ2_TITH.replace("it is Krishna Trayodashi, the thirteenth", "it is Krishna Dwadashi, the twelfth"), _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 2 gives Drik the sunrise rule", _R,
         "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that rule, in New Delhi the tithi at Tuesday's",
         "Drik Panchang follows the rule that a tithi belongs to the day on which it is running at sunrise. By that rule, in New Delhi the tithi at Tuesday's", _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 2 says why Drik lists the day", _R, _FAQ2_END,
         _FAQ2_END + " Drik Panchang lists it because the pradosh decides.", _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 2 drops its final sentence", _R, " " + _FAQ2_END, "", _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 2 dates the Thursday", _R, "Wednesday's sunset, so it lasts a little under 22 hours (computed here",
         "Wednesday's sunset, so it lasts a little under 22 hours (Thursday 28 October follows) (computed here", _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 2 question changes", _R, '"q": "Why is Dhanteras 2027 on a Wednesday?",',
         '"q": "Why is Dhanteras 2027 on two days?",', _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 3 describes the rites", _R, _FAQ3_A,
         _FAQ3_A.replace("It does not explain what the festival is, what is done on it", "It explains the festival, the puja done on it"), _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 3 opens like Karva Chauth 2027's", _R, _FAQ3_A,
         _FAQ3_A.replace("It does not explain what the festival is, what is done on it, or how it relates to the days around it.",
                         "It does not describe what is kept on this day, who keeps it, or how it relates to any other day."), _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 3 drops the Wednesday attribution", _R,
         "The Wednesday date is Drik Panchang's for New Delhi. The sunrise-rule placement",
         "The Wednesday date is correct. The sunrise-rule placement", _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 3 question changes", _R,
         '"q": "What does this page not give?",\n                "a": "' + _FAQ3_A,
         '"q": "What does this page leave out?",\n                "a": "' + _FAQ3_A, _FAQ),
    ("#2048 dhanteras-2027: the registry entry's FAQ 3 gains a because", _R, "This site has no sourced statement of any of these. The Wednesday",
         "This site has no sourced statement of any of these, because none exists. The Wednesday", _FAQ),
    ("#2048 dhanteras-2027: the registry entry's SEO description moves a date", _R,
         "Dhanteras 2027: Drik Panchang lists Wednesday, 27 October, and the sunrise rule in New Delhi gives the same day. How the day is reckoned.",
         "Dhanteras 2027: Drik Panchang lists Thursday, 28 October, and the sunrise rule in New Delhi gives the same day. How the day is reckoned.", _HYG),
    ("#2048 dhanteras-2027: the registry entry's SEO description is too long", _R,
         "gives the same day. How the day is reckoned.\",\n        category=\"Life Questions\",\n        hero_image=\"/static/learn/dhanteras-2027/hero.svg\",",
         "gives the same day. How the day is reckoned, and what the older guide on this site says about the observance on the day, in some detail.\",\n        category=\"Life Questions\",\n        hero_image=\"/static/learn/dhanteras-2027/hero.svg\",", _HYG),
    ("#2048 dhanteras-2027: the registry entry's SEO title moves a date", _R, 'seo_title="Dhanteras 2027: Wednesday, 27 October",',
         'seo_title="Dhanteras 2027: Thursday, 28 October",', _HYG),
    ("#2048 dhanteras-2027: the registry entry's SEO title is too long", _R, 'seo_title="Dhanteras 2027: Wednesday, 27 October",',
         'seo_title="Dhanteras 2027: Wednesday, 27 October, and how the day is reckoned in New Delhi",', _HYG),
    ("#2048 dhanteras-2027: the registry entry's title names the puja", _R,
         'title="Dhanteras 2027: Date and How the Day Is Reckoned",', 'title="Dhanteras 2027: Puja Date and Muhurat",', _HYG),
    ("#2048 dhanteras-2027: the registry entry's title drops the year", _R,
         'title="Dhanteras 2027: Date and How the Day Is Reckoned",', 'title="Dhanteras: Date and How the Day Is Reckoned",', _HYG),
    ("#2048 dhanteras-2027: the registry entry's summary gains a rite time", _R,
         'with no clock time and no window for any rite.",\n        seo_title="Dhanteras',
         'with the puja at 18:00 IST.",\n        seo_title="Dhanteras', _HYG),
    ("#2048 dhanteras-2027: the registry entry's summary moves Drik's date", _R,
         "Drik Panchang (New Delhi) lists Dhanteras on Wednesday, 27 October 2027; this site's own sunrise rule",
         "Drik Panchang (New Delhi) lists Dhanteras on Thursday, 28 October 2027; this site's own sunrise rule", _HYG),
    ("#2048 dhanteras-2027: the registry entry's category changes", _R,
         'hero_image="/static/learn/dhanteras-2027/hero.svg",\n        read_time="3 min",',
         'hero_image="/static/learn/dhanteras-2027/hero.svg",\n        read_time="9 min",', _HYG),
    ("#2048 dhanteras-2027: the registry entry's last_updated moves", _R,
         'last_updated="2026-12",\n        related=("karva-chauth-2027", "diwali-2027", "sharad-purnima-2027", "narak-chaturdashi-2027"),',
         'last_updated="2026-11",\n        related=("karva-chauth-2027", "diwali-2027", "sharad-purnima-2027", "narak-chaturdashi-2027"),', _HYG),
    ("#2048 dhanteras-2027: the registry entry's related slugs gain the older Diwali page", _R,
         _DH_REL, 'related=("karva-chauth-2027", "diwali-2027", "sharad-purnima-2027", "narak-chaturdashi-2027", "diwali-muhurat-2026"),', _HYG),
    ("#2048 dhanteras-2027: the registry entry's related slugs gain the older Karva Chauth page", _R,
         _DH_REL, 'related=("karva-chauth-2027", "diwali-2027", "sharad-purnima-2027", "narak-chaturdashi-2027", "karva-chauth-2026"),', _HYG),
    ("#2048 dhanteras-2027: the registry entry's related slugs gain Navratri", _R,
         _DH_REL, 'related=("karva-chauth-2027", "diwali-2027", "sharad-purnima-2027", "narak-chaturdashi-2027", "navratri-2027"),', _HYG),
    ("#2048 dhanteras-2027: the registry entry's related slugs lose Diwali", _R,
         _DH_REL, 'related=("karva-chauth-2027", "sharad-purnima-2027", "narak-chaturdashi-2027"),', _HYG),
    ("#2048 dhanteras-2027: the registry entry's related slugs lose Karva Chauth", _R,
         _DH_REL, 'related=("diwali-2027", "sharad-purnima-2027", "narak-chaturdashi-2027"),', _HYG),
    ("#2048 dhanteras-2027: the registry entry's related slugs gain Karva Chauth's page twice", _R,
         _DH_REL, 'related=("karva-chauth-2027", "karva-chauth-2027", "diwali-2027", "sharad-purnima-2027", "narak-chaturdashi-2027"),', _INB),
    ("#2048 dhanteras-2027: the registry entry's hero path changes", _R, 'hero_image="/static/learn/dhanteras-2027/hero.svg",',
         'hero_image="/static/learn/karva-chauth-2027/hero.svg",', _HYG),
    ("#2048 dhanteras-2027: the registry entry opens the LLM path with a summary", _R, _DH_TAIL,
         _DH_TAIL.replace('llm_summary=""', 'llm_summary="Keypoints:\\n• Dhanteras 2027"'), _HYG),
    ("#2048 dhanteras-2027: the registry entry is marked audited", _R, _DH_TAIL,
         _DH_TAIL.replace('qa_status="unaudited"', 'qa_status="audited"'), _HYG),
    ("#2048 dhanteras-2027: rendering the article calls storage", _RT,
         "    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",",
         "    from astro_ai import storage\n    storage.get(\"x\")\n    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",", _LLM),
    # --- the inbound edge on Karva Chauth 2027, the sitemap, the index and the festivals card ----------------------------------------------------------
    ("#2048 dhanteras-2027: Karva Chauth's related slugs lose dhanteras-2027", _R, _KC_REL,
         'related=("sharad-purnima-2027", "diwali-2027", "dussehra-2027"),', _INB),
    ("#2048 dhanteras-2027: Karva Chauth's related slugs gain dhanteras-2027 twice", _R, _KC_REL,
         'related=("sharad-purnima-2027", "diwali-2027", "dussehra-2027", "dhanteras-2027", "dhanteras-2027"),', _INB),
    ("#2048 dhanteras-2027: Karva Chauth's related slugs gain the older Karva Chauth page", _R, _KC_REL,
         'related=("sharad-purnima-2027", "diwali-2027", "dussehra-2027", "dhanteras-2027", "karva-chauth-2026"),', _INB),
    ("#2048 dhanteras-2027: Karva Chauth's related slugs put dhanteras-2027 first", _R, _KC_REL,
         'related=("dhanteras-2027", "sharad-purnima-2027", "diwali-2027", "dussehra-2027"),', _INB),
    ("#2048 dhanteras-2027: Karva Chauth's template is given a body link to this page", _KT, "{# lastmod:",
         '<a href="/learn/dhanteras-2027/">Dhanteras 2027</a>{# lastmod:', _INB),
    ("#2048 dhanteras-2027: Karva Chauth's template names Dhanteras in its body", _KT, "and it does not say which of the two days to keep.",
         "and it does not say which of the two days to keep. Dhanteras follows.", _INB),
    ("#2048 dhanteras-2027: Karva Chauth's template lastmod is bumped", _KT, "{# lastmod: 2026-12-23 #}", "{# lastmod: 2026-12-24 #}", _INB),
    ("#2048 dhanteras-2027: Sharad Purnima's template is given a body link to this page", _SPT, "{# lastmod:",
         '<a href="/learn/dhanteras-2027/">Dhanteras 2027</a>{# lastmod:', _INB),
    ("#2048 dhanteras-2027: Diwali's template is given a body link to this page", _DST, "{# lastmod:",
         '<a href="/learn/dhanteras-2027/">Dhanteras 2027</a>{# lastmod:', _INB),
    # --- the corpus and the reference lines the page rests on ------------------------------------------------------------------------------------------
    ("#2048 dhanteras-2027: the corpus gains a Dhantrayodashi line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Dhantrayodashi is the Kartika Krishna Trayodashi.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 dhanteras-2027: the corpus gains a Dhanvantari line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Dhanvantari is born on the Trayodashi.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 dhanteras-2027: the corpus gains a pradosh line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Pradosh decides the Trayodashi day.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 dhanteras-2027: the corpus gains a Trayodashi line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Trayodashi at sunrise is the day.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 dhanteras-2027: the corpus gains a Kubera line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Kubera is worshipped.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 dhanteras-2027: the corpus gains a diya line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> A diya is lit at dusk.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 dhanteras-2027: the corpus gains an Ashwina line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Ashwina is the amanta month of the day.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 dhanteras-2027: the corpus gains a second Dhanteras line", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Dhanteras is the Kartika Krishna Trayodashi.\n> "Look at the sunrise to determine a Tithi.', _COR),
    ("#2048 dhanteras-2027: the corpus Trayodasi row changes", _K, "| 13th | 28th | Trayodasi | Jupiter |", "| 13th | 27th | Trayodasi | Jupiter |", _RULE),
    ("#2048 dhanteras-2027: the corpus Trayodasi row is respelled", _K, "| 13th | 28th | Trayodasi | Jupiter |", "| 13th | 28th | Trayodashi | Jupiter |", _COR),
    ("#2048 dhanteras-2027: the corpus Dwadasi row changes", _K, "| 12th | 27th | Dwadasi | Mercury |", "| 12th | 26th | Dwadasi | Mercury |", _RULE),
    ("#2048 dhanteras-2027: the corpus Dwadasi row is respelled", _K, "| 12th | 27th | Dwadasi | Mercury |", "| 12th | 27th | Dwadashi | Mercury |", _COR),
    ("#2048 dhanteras-2027: the corpus Shukla column header changes", _K, "| Shukla | Krishna | Name (Rao's spellings) | Lord |",
         "| Krishna | Shukla | Name (Rao's spellings) | Lord |", _RULE),
    ("#2048 dhanteras-2027: the corpus sunrise-rule line changes", _K, '> "Look at the sunrise to determine a Tithi.',
         '> "Look at the moonrise to determine a Tithi.', _RULE),
    ("#2048 dhanteras-2027: the corpus tithi definition changes", _K, 'changes by exactly 12°."', 'changes by exactly 10°."', _RULE),
    ("#2048 dhanteras-2027: the corpus paksha line changes", _K, "paksha is waning, Moon ahead by 180°–360°.",
         "paksha is waxing, Moon ahead by 180°–360°.", _RULE),
    ("#2048 dhanteras-2027: the corpus amanta definition changes (the month-name test)", _K, "In\n> AMANTA, new months starts just after AMAVASYA.",
         "In\n> AMANTA, new months starts just after PURNIMA.", _MON),
    ("#2048 dhanteras-2027: the corpus gains a second Kartika line (the month-name test)", _K, '> "Look at the sunrise to determine a Tithi.',
         '> Kartika Krishna Trayodashi is Dhanteras.\n> "Look at the sunrise to determine a Tithi.', _MON),
    ("#2048 dhanteras-2027: the corpus Dhanteras audit row loses its UNSOURCED flag", _K, "| **Abujha muhurats (Akshaya Tritiya, Basant Panchami, Dev Uthani…)** | **UNSOURCED (absent)** |",
         "| **Abujha muhurats (Akshaya Tritiya, Basant Panchami, Dev Uthani…)** | **SOURCED** |", _COR),
    # --- the hero ---------------------------------------------------------------------------------------------------------------------------------------
    ("#2048 dhanteras-2027: the hero gains a circle", _H, _HERO_BAR, _HERO_BAR + '\n  <circle cx="160" cy="160" r="20" fill="#C8A44D"/>', _HERO),
    ("#2048 dhanteras-2027: the hero gains a text element", _H, _HERO_BAR, _HERO_BAR + '\n  <text x="160" y="300">Dhan</text>', _HERO),
    ("#2048 dhanteras-2027: the hero loses its first tick", _H, _HERO_T1, "", _HERO),
    ("#2048 dhanteras-2027: the hero loses its middle tick", _H, _HERO_T2, "", _HERO),
    ("#2048 dhanteras-2027: the hero loses its third tick", _H, _HERO_T3, "", _HERO),
    ("#2048 dhanteras-2027: the hero gains a fourth tick", _H, _HERO_T3, _HERO_T3 + '    <path d="M300 70L300 250"/>\n', _HERO),
    ("#2048 dhanteras-2027: the hero's first tick is not vertical", _H, "M70 70L70 250", "M70 70L80 250", _HERO),
    ("#2048 dhanteras-2027: the hero's bar begins on the first tick", _H, '<rect x="140" y="150" width="95"', '<rect x="68" y="150" width="167"', _HERO),
    ("#2048 dhanteras-2027: the hero's bar begins on the middle tick", _H, '<rect x="140" y="150" width="95"', '<rect x="168" y="150" width="67"', _HERO),
    ("#2048 dhanteras-2027: the hero's bar begins before the first tick", _H, '<rect x="140" y="150" width="95"', '<rect x="20" y="150" width="215"', _HERO),
    ("#2048 dhanteras-2027: the hero's bar stops before the middle tick", _H, 'width="95" height="20"', 'width="40" height="20"', _HERO),
    ("#2048 dhanteras-2027: the hero's bar ends on the middle tick", _H, 'width="95" height="20"', 'width="30" height="20"', _HERO),
    ("#2048 dhanteras-2027: the hero's bar ends on the third tick (covers two ticks)", _H, 'width="95" height="20"', 'width="130" height="20"', _HERO),
    ("#2048 dhanteras-2027: the hero's bar runs past the third tick", _H, 'width="95" height="20"', 'width="170" height="20"', _HERO),
    ("#2048 dhanteras-2027: the hero's bar is a square", _H, 'width="95" height="20"', 'width="20" height="20"', _HERO),
    ("#2048 dhanteras-2027: the hero's ticks are no longer gold", _H, 'stroke="#C8A44D" stroke-width="4"', 'stroke="#9E2B25" stroke-width="4"', _HERO),
    ("#2048 dhanteras-2027: the hero's bar is gold, not dark", _H, 'fill="#140F1C"/>', 'fill="#C8A44D"/>', _HERO),
    ("#2048 dhanteras-2027: the hero's ticks are thick", _H, 'stroke-width="4" stroke-linecap', 'stroke-width="14" stroke-linecap', _HERO),
    ("#2048 dhanteras-2027: the hero's bar pokes out of the ticks' span", _H, '<rect x="140" y="150"', '<rect x="140" y="60"', _HERO),
    ("#2048 dhanteras-2027: the hero's header no longer says it states no date, time or verdict", _H,
         "states no date, time or verdict", "states the date", _HERO),
    ("#2048 dhanteras-2027: the hero's title and description ids no longer match", _H, '<title id="title-dh27">', '<title id="title-dh26">', _HERO),
    ("#2048 dhanteras-2027: the hero's title names Karva Chauth", _H, '<title id="title-dh27">Dhanteras 2027</title>',
         '<title id="title-dh27">Karva Chauth 2027</title>', _HERO),
    ("#2048 dhanteras-2027: the hero's title names Diwali", _H, '<title id="title-dh27">Dhanteras 2027</title>',
         '<title id="title-dh27">Diwali 2027</title>', _HERO),
    ("#2048 dhanteras-2027: the hero's palette gains a red", _H, '<rect x="0" y="0" width="320" height="320" rx="28" ry="28" fill="#FAF6EF"/>',
         '<rect x="0" y="0" width="320" height="320" rx="28" ry="28" fill="#9E2B25"/>', _HERO),
]
