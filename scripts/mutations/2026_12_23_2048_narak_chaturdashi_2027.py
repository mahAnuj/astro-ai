"""#2048 (slice 31): /learn/narak-chaturdashi-2027/ -- ONE date (Thursday, 28 October 2027, Drik Panchang, the registry's
narak-chaturdashi row, "Kartika Krishna Chaturdashi"; this site's own sunrise rule at New Delhi gives the same day), how the
sunrise rule is applied (Trayodashi at Wednesday's sunrise, Chaturdashi at Thursday's, exactly one sunrise inside, the window in
words: begins late on Wednesday evening, ends late in the evening on Thursday, a little under 22 hours), the two month names
Drik prints (Kartika, Ashwina), and nothing else.

Each row breaks one claim the page or its registry entry makes (the date moved or its weekday or source dropped, the festival
name dropped from the dated line so the date gate can no longer attribute it, a HAND_ALIASES name (Choti Diwali, Naraka
Chaturdashi) given to the page, the registry row's dates, rule, window and name, the tithi's degree or ordinal changed, the
sunrise tithis moved, the window words moved off the ephemeris, the "same day" sentence turned into a difference or a rule for
Drik, the month sentences stripped of Drik or given a classical voice, an oil bath / Yama lamp / Narakasura / Satyabhama /
Ganga / Kali Chaudas / Roop Chaudas / Kali Puja / Diwali / Dhanteras / pre-dawn / muhurat / auspicious / clock time / Friday /
2028 / city / lord injected into the closing callout, the registry entry's FAQ and SEO and related slugs and hero, the LLM path
opened, Dhanteras 2027's `related` losing or doubling this slug, the festivals-card lookup flipped, the date gate gaining a
Chaturdashi ComputedSource or losing an alias, the corpus given a source for the festival, the Dhanteras and Diwali pages'
instants moved off the chain, the hero) and names the test in tests/test_narak_chaturdashi_2027_claims.py that must go red.
Written with the page so the gate is proven able to fail, not assumed. The rows are the key rows per group; every test in the
claims file is named by at least one.

This entry was the last Article when it landed, so its LLM-path row anchored on `def all_articles`; the Govardhan Puja 2027 entry
(slice 32) was appended after it, so the two LLM-path rows now end at that slug and 2026_12_23_2048_govardhan_puja_2027.py owns the
`def all_articles` anchor (the Dhanteras 2027 file's rows ended at this slug the same way in slice 31; this entry's related rows now
carry the fourth card, govardhan-puja-2027, and two new rows drop and double it). The festival_registry.py rows only mutate the sandbox copy; the slice does not edit that file
(the unsourced copy was rewritten to Drik's attribution by #2122, whose own rows are in
2026_12_23_2106_2122_dhanteras_narak_registry_copy.py). The 110-article count in tests/test_learn_inbound_links.py and the og card are
pinned by test files the harness does not mutate. NO ComputedSource was added for this slice: the two sources agree, so the
gate rows here only prove that adding a Chaturdashi key, dropping the festival name, or losing a HAND_ALIASES name turns the
page's claims red."""

_T = "src/astro_ai/templates/learn/narak-chaturdashi-2027.html"
_DHT = "src/astro_ai/templates/learn/dhanteras-2027.html"
_KT = "src/astro_ai/templates/learn/karva-chauth-2027.html"
_DST = "src/astro_ai/templates/learn/diwali-2027.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_GATE = "scripts/verify_learn_article_dates.py"
_H = "src/astro_ai/static/learn/narak-chaturdashi-2027/hero.svg"
_K = "src/astro_ai/knowledge/vedic_reference.md"
_RT = "src/astro_ai/routes/learn.py"

_ROW = "test_nc_registry_row_the_weekdays_the_ephemeris_and_the_year_agreement"
_TAB = "test_nc_the_sunrise_tithi_table_exactly_one_new_delhi_sunrise_falls_in_the_chaturdashi_and_other_cities_agree"
_WIN = "test_nc_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move"
_SENT = "test_nc_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these"
_LINES = "test_nc_the_page_states_its_one_date_on_its_own_line_with_one_source"
_GT = "test_nc_the_date_gate_reads_the_date_from_the_registry_source_and_the_controls_turn_it_red"
_RULE = "test_nc_the_page_attributes_the_date_to_drik_agrees_with_the_sunrise_rule_and_claims_no_rule_for_drik"
_DIG = "test_nc_only_28_october_2027_and_these_digits_are_printed"
_CNT = "test_nc_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them"
_BAN = "test_nc_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_MON = "test_nc_the_month_names_are_drik_s_and_the_amanta_and_suklanta_fork_rests_on_the_corpus"
_HYG = "test_nc_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent"
_FAQ = "test_nc_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them"
_LLM = "test_nc_rendering_the_page_makes_no_llm_or_storage_call"
_LNK = "test_nc_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page"
_INB = "test_nc_dhanteras_links_here_the_edge_reaches_the_sitemap_the_index_and_there_is_no_shadow"
_PAN = "test_nc_the_panchang_pages_show_the_chaturdashi_at_sunrise_on_the_thursday_and_the_registry_copy_as_it_ships"
_HERO = "test_nc_the_hero_is_three_gold_ticks_and_one_short_dark_bar_lying_across_only_the_middle_one"
_COR = "test_nc_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it"
_CHAIN = "test_nc_the_chaturdashi_starts_when_dhanteras_trayodashi_ends_and_ends_when_diwali_amavasya_begins"

_CI1 = ('<p>Drik Panchang (New Delhi) lists Narak Chaturdashi on <strong>Thursday, 28 October 2027</strong>, in Kartika, '
        'Krishna Chaturdashi.</p>')
_CI2 = '<p>This site&rsquo;s own sunrise rule, applied for New Delhi, gives the same day.</p>'
_D2 = ('<p>This site&rsquo;s <a href="/festivals">festivals page</a> lists the same day as Narak Chaturdashi, as Drik Panchang '
       'does.</p>')
_W1S = "beginning late on Wednesday evening, after Wednesday&rsquo;s sunset,"
_W1E = "ending late in the evening on Thursday, after Thursday&rsquo;s sunset,"
_T1 = "The Chaturdashi begins on Wednesday and ends on Thursday, so Thursday&rsquo;s is the only sunrise inside it."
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
_REG_D = 'dates={2026: "2026-11-08", 2027: "2027-10-28", 2028: "2028-10-17"},'
_REG_RULE = 'rule="Kartika Krishna Chaturdashi (purnimanta), as listed by Drik Panchang (New Delhi)",'
_REG_OBS = 'observance_window="Chaturdashi tithi, as listed by Drik Panchang (New Delhi)",'
_REG_NAME = 'name_en="Narak Chaturdashi (Choti Diwali)",\n        name_hi="नरक चतुर्दशी (छोटी दीवाली)",'
_REG_NOTE = 'note_en="Listed by Drik Panchang (New Delhi): the Chaturdashi (14th)'
_DH_REL = 'related=("karva-chauth-2027", "diwali-2027", "sharad-purnima-2027", "narak-chaturdashi-2027"),'
_NC_REL = 'related=("dhanteras-2027", "diwali-2027", "karva-chauth-2027", "govardhan-puja-2027"),'
# Govardhan Puja 2027 is the last Article since slice 32, so this entry's tail now runs into ITS slug and the Govardhan file owns
# `def all_articles` (the same hand-over slices 17 to 31 made).
_NC_TAIL = '        llm_summary="",\n        qa_status="unaudited",\n    ),\n    Article(\n        slug="govardhan-puja-2027",'
# FAQ 1 and FAQ 3 open or close with sentences the Dhanteras 2027 entry also carries, so the anchors reach into the part that
# names THIS festival's weekday (the preflight needs each anchor to match exactly once).
_FAQ1_A = "Krishna Chaturdashi. This site's own sunrise rule, applied for New Delhi, gives the same day."
_FAQ2_WIN = ("reads the Chaturdashi as beginning late on Wednesday evening, after Wednesday's sunset, and ending late in the "
             "evening on Thursday, after Thursday's sunset, so it lasts a little under 22 hours (computed here, not taken from "
             "Drik Panchang)")
_FAQ2_TITH = ("By that rule, in New Delhi the tithi at Wednesday's sunrise is Krishna Trayodashi, the thirteenth tithi of the "
              "waning fortnight, and at Thursday's sunrise it is Krishna Chaturdashi, the fourteenth.")
_FAQ2_END = "The Chaturdashi begins on Wednesday and ends on Thursday, so Thursday's is the only sunrise inside it."
_FAQ3_A = ("It does not explain what the festival is, what is done on it, or how it relates to the days around it. It does not "
           "say which hours of any day suit any rite. This site has no sourced statement of any of these.")
# The tail runs on to "of the Chaturdashi" because the Chhath Puja 2027 entry (slice 34, also a Wednesday-to-Thursday tithi) repeats
# everything before it word for word; the anchors must reach the one clause only this entry carries.
_FAQ3_TAIL = " The Thursday date is Drik Panchang's for New Delhi. The sunrise-rule placement on Thursday, and the start and end of the Chaturdashi"
_FAQ3_UNIQ = _FAQ3_A + _FAQ3_TAIL
_ANCHOR_K = '> "Look at the sunrise to determine a Tithi.'


def _add(tail: str, test: str) -> tuple[str, str, str]:
    """(old, new, test) for text added after the closing callout's "which hours of any day suit any rite" sentence."""
    return _CLOSING_ANCHOR, _CLOSING_ANCHOR + " " + tail, test


def _corpus(line: str) -> tuple[str, str]:
    """(old, new) adding a quoted line to the corpus just before the sunrise-rule quotation."""
    return _ANCHOR_K, "> " + line + "\n" + _ANCHOR_K


MUTATIONS = [
    # --- the callout: the one date, its weekday and its source ----------------------------------------------------------------
    ("#2048 narak-chaturdashi-2027: CI1 moves Drik's date to 29 October", _T, _CI1,
         _CI1.replace("Thursday, 28 October", "Friday, 29 October"), _SENT),
    ("#2048 narak-chaturdashi-2027: CI1 moves Drik's date to 27 October", _T, _CI1,
         _CI1.replace("Thursday, 28 October", "Wednesday, 27 October"), _DIG),
    ("#2048 narak-chaturdashi-2027: CI1 changes only Drik's weekday (the date gate reads Gate 2 red)", _T, _CI1,
         _CI1.replace("Thursday,", "Friday,"), _GT),
    ("#2048 narak-chaturdashi-2027: CI1 moves the year to 2028 (the date gate reads Gate 1 red)", _T, _CI1,
         _CI1.replace("28 October 2027", "28 October 2028"), _GT),
    ("#2048 narak-chaturdashi-2027: CI1 drops the festival name (the date gate can no longer attribute it)", _T, _CI1,
         _CI1.replace("lists Narak Chaturdashi on", "lists the day on"), _GT),
    ("#2048 narak-chaturdashi-2027: CI1 drops the festival name (the one-source-per-line pin)", _T, _CI1,
         _CI1.replace("lists Narak Chaturdashi on", "lists the day on"), _LINES),
    ("#2048 narak-chaturdashi-2027: CI1 gives the festival its Choti Diwali alias (a HAND_ALIASES name on the dated line)", _T, _CI1,
         _CI1.replace("lists Narak Chaturdashi on", "lists Narak Chaturdashi (Choti Diwali) on"), _LINES),
    ("#2048 narak-chaturdashi-2027: CI1 calls the festival Naraka Chaturdashi (a HAND_ALIASES spelling)", _T, _CI1,
         _CI1.replace("lists Narak Chaturdashi on", "lists Naraka Chaturdashi on"), _BAN),
    ("#2048 narak-chaturdashi-2027: CI1 drops the source", _T, _CI1, _CI1.replace("Drik Panchang (New Delhi) lists", "It lists"), _SENT),
    ("#2048 narak-chaturdashi-2027: CI1 drops New Delhi", _T, _CI1, _CI1.replace(" (New Delhi)", ""), _SENT),
    ("#2048 narak-chaturdashi-2027: CI1 moves the tithi to the waxing half", _T, _CI1, _CI1.replace("Krishna Chaturdashi", "Shukla Chaturdashi"), _SENT),
    ("#2048 narak-chaturdashi-2027: CI1 names the Trayodashi", _T, _CI1, _CI1.replace("Krishna Chaturdashi", "Krishna Trayodashi"), _SENT),
    ("#2048 narak-chaturdashi-2027: CI1 names Ashwina as Drik's month", _T, _CI1, _CI1.replace("in Kartika,", "in Ashwina,"), _SENT),
    ("#2048 narak-chaturdashi-2027: CI1 names the month Kartik (a bare month the corpus has no word for)", _T, _CI1,
         _CI1.replace("in Kartika,", "in Kartik,"), _BAN),
    ("#2048 narak-chaturdashi-2027: CI1 carries a second date on its line", _T, _CI1,
         _CI1.replace("Krishna Chaturdashi.</p>", "Krishna Chaturdashi; and <strong>Friday, 29 October 2027</strong>.</p>"), _LINES),
    ("#2048 narak-chaturdashi-2027: CI1 gives Drik a rule", _T, _CI1,
         _CI1.replace("lists Narak Chaturdashi on", "follows a rule and lists Narak Chaturdashi on"), _RULE),
    ("#2048 narak-chaturdashi-2027: CI2 turns the same day into a different day", _T, _CI2,
         _CI2.replace("gives the same day", "gives a different day"), _SENT),
    ("#2048 narak-chaturdashi-2027: CI2 gives Friday", _T, _CI2, _CI2.replace("gives the same day", "gives Friday"), _BAN),
    ("#2048 narak-chaturdashi-2027: CI2 prints a second date", _T, _CI2,
         _CI2.replace("gives the same day.", "gives the same day, 28 October 2027."), _LINES),
    ("#2048 narak-chaturdashi-2027: CI2 carries the Chaturthi-source key phrase (the key must be on no page)", _T, _CI2,
         _CI2.replace("This site&rsquo;s own sunrise rule, applied for New Delhi,", "This site&rsquo;s sunrise reckoning places the Chaturthi tithi"), _LINES),
    ("#2048 narak-chaturdashi-2027: CI2 loses 'own'", _T, _CI2, _CI2.replace("own ", ""), _SENT),
    ("#2048 narak-chaturdashi-2027: CI2 names Drik beside the sunrise rule", _T, _CI2,
         _CI2.replace("This site&rsquo;s own sunrise rule", "Drik Panchang follows this site&rsquo;s own sunrise rule"), _RULE),
    ("#2048 narak-chaturdashi-2027: CI2 calls the two sources two dates", _T, _CI2,
         _CI2.replace("gives the same day.", "gives the same day, so there are two dates."), _RULE),
    ("#2048 narak-chaturdashi-2027: CI2 is removed", _T, "  " + _CI2 + "\n", "", _SENT),
    ("#2048 narak-chaturdashi-2027: the labelled callout loses its label", _T, '<div class="callout-label">In short</div>',
         '<div class="callout-label">Summary</div>', _SENT),
    ("#2048 narak-chaturdashi-2027: the tip callout loses its Panchang link", _T, '<a href="/panchang">Open the Panchang</a>',
         "Open the Panchang", _LNK),
    ("#2048 narak-chaturdashi-2027: the tip callout is given a clock time", _T, "for your city and any date you choose.</p>",
         "for your city and any date you choose, for instance 06:30 IST.</p>", _DIG),
    # --- the date paragraph -----------------------------------------------------------------------------------------------------
    ("#2048 narak-chaturdashi-2027: D2 says the festivals page lists the next day", _T, _D2, _D2.replace("the same day", "the next day"), _SENT),
    ("#2048 narak-chaturdashi-2027: D2 unlinks the festivals page", _T, _D2, _D2.replace('<a href="/festivals">festivals page</a>', "festivals page"), _LNK),
    ("#2048 narak-chaturdashi-2027: D2 says the festivals page follows Drik", _T, _D2, _D2.replace(", as Drik Panchang does.", ", because it follows Drik Panchang."), _RULE),
    ("#2048 narak-chaturdashi-2027: D2 links a /learn page", _T, _D2, _D2.replace("does.</p>", 'does. See <a href="/learn/diwali-2027/">Diwali</a>.</p>'), _LNK),
    ("#2048 narak-chaturdashi-2027: D2 names the festival a third time", _T, _D2, _D2.replace("does.</p>", "does, as Narak Chaturdashi.</p>"), _CNT),
    ("#2048 narak-chaturdashi-2027: D2 gives the Choti Diwali alias", _T, _D2, _D2.replace("Narak Chaturdashi,", "Narak Chaturdashi (Choti Diwali),"), _BAN),
    ("#2048 narak-chaturdashi-2027: D2 drops the festival name", _T, _D2, _D2.replace("as Narak Chaturdashi,", "as the festival,"), _SENT),
    # --- the tithi: the ordinal, the degree, the paksha, the corpus spelling ---------------------------------------------------------
    ("#2048 narak-chaturdashi-2027: R1 calls Chaturdashi the thirteenth tithi", _T, "Chaturdashi is the fourteenth tithi of a fortnight.", "Chaturdashi is the thirteenth tithi of a fortnight.", _SENT),
    ("#2048 narak-chaturdashi-2027: R1B makes the fortnight the waxing half", _T, "In the waning, Krishna, fortnight", "In the waxing, Shukla, fortnight", _SENT),
    ("#2048 narak-chaturdashi-2027: R1B calls Chaturdashi the 14th tithi of the month", _T, "it is the 29th of the lunar month", "it is the 14th of the lunar month", _DIG),
    ("#2048 narak-chaturdashi-2027: R1B calls Chaturdashi the 28th tithi of the month", _T, "it is the 29th of the lunar month", "it is the 28th of the lunar month", _DIG),
    ("#2048 narak-chaturdashi-2027: R1B counts 29 tithis in the month", _T, "month&rsquo;s 30 tithis", "month&rsquo;s 29 tithis", _DIG),
    ("#2048 narak-chaturdashi-2027: R1B drops 'classical'", _T, "and the classical table spells it", "and the table spells it", _CNT),
    ("#2048 narak-chaturdashi-2027: R1B spells the table's word as the page's own", _T, "spells it Chaturdasi.", "spells it Chaturdashi.", _SENT),
    ("#2048 narak-chaturdashi-2027: R1B names the lord of the tithi", _T, "spells it Chaturdasi.", "spells it Chaturdasi, with Venus as its lord.", _BAN),
    ("#2048 narak-chaturdashi-2027: R1B calls the tithi Rikta", _T, "spells it Chaturdasi.", "spells it Chaturdasi, which is Rikta.", _BAN),
    ("#2048 narak-chaturdashi-2027: R1C says a tithi is 10 degrees", _T, "changes by exactly 12 degrees", "changes by exactly 10 degrees", _DIG),
    ("#2048 narak-chaturdashi-2027: R1C measures the tithi between the Moon and the Ascendant", _T, "the Moon and the Sun changes", "the Moon and the Ascendant changes", _SENT),
    ("#2048 narak-chaturdashi-2027: R2 chooses the day by sunset", _T, "running at sunrise, and a tithi can span two civil days",
         "running at sunset, and a tithi can span two civil days", _SENT),
    ("#2048 narak-chaturdashi-2027: R2 says a tithi never spans two days", _T, "and a tithi can span two civil days.", "and a tithi never spans two civil days.", _SENT),
    ("#2048 narak-chaturdashi-2027: R2 generalises to every year", _T, "and a tithi can span two civil days.", "and a tithi can span two civil days, every year.", _BAN),
    ("#2048 narak-chaturdashi-2027: R2B puts Chaturdashi at Wednesday's sunrise", _T, "at Wednesday&rsquo;s sunrise is Krishna Trayodashi", "at Wednesday&rsquo;s sunrise is Krishna Chaturdashi", _SENT),
    ("#2048 narak-chaturdashi-2027: R2B puts Trayodashi at Thursday's sunrise", _T, "at Thursday&rsquo;s sunrise it is Krishna Chaturdashi,", "at Thursday&rsquo;s sunrise it is Krishna Trayodashi,", _SENT),
    ("#2048 narak-chaturdashi-2027: R2B moves Wednesday's tithi to the waxing half", _T, "is Krishna Trayodashi, the thirteenth", "is Shukla Trayodashi, the thirteenth", _SENT),
    ("#2048 narak-chaturdashi-2027: R2B calls the Trayodashi the twelfth tithi", _T, "Krishna Trayodashi, the thirteenth tithi", "Krishna Trayodashi, the twelfth tithi", _SENT),
    ("#2048 narak-chaturdashi-2027: R2B calls the Chaturdashi the fifteenth", _T, "Krishna Chaturdashi, the fourteenth.", "Krishna Chaturdashi, the fifteenth.", _SENT),
    ("#2048 narak-chaturdashi-2027: R2B drops the New Delhi qualifier", _T, "By that rule, in New Delhi the tithi", "By that rule the tithi", _SENT),
    ("#2048 narak-chaturdashi-2027: R2B prints the tithi indices", _T, "the thirteenth tithi of the waning fortnight,", "the thirteenth tithi (index 27) of the waning fortnight,", _BAN),
    ("#2048 narak-chaturdashi-2027: R2B prints the Chaturdashi's lord", _T, "Krishna Chaturdashi, the fourteenth.", "Krishna Chaturdashi, the fourteenth, ruled by Venus.", _BAN),
    ("#2048 narak-chaturdashi-2027: R2B names the tithi after the Chaturdashi", _T, "Krishna Chaturdashi, the fourteenth.", "Krishna Chaturdashi, the fourteenth, before the Amavasya.", _BAN),
    ("#2048 narak-chaturdashi-2027: R2B names the tithi before the Trayodashi", _T, "is Krishna Trayodashi, the thirteenth", "is Krishna Trayodashi, after the Dwadashi, the thirteenth", _BAN),
    ("#2048 narak-chaturdashi-2027: R2C says Friday", _T, "falls on Thursday in New Delhi.", "falls on Friday in New Delhi.", _SENT),
    ("#2048 narak-chaturdashi-2027: R2C drops the New Delhi qualifier", _T, "falls on Thursday in New Delhi.", "falls on Thursday.", _SENT),
    ("#2048 narak-chaturdashi-2027: R2C says the rule decides", _T, "So by the sunrise rule, the Chaturdashi tithi falls on Thursday in New Delhi.",
         "So the sunrise rule decides: the Chaturdashi tithi falls on Thursday in New Delhi.", _RULE),
    ("#2048 narak-chaturdashi-2027: R2C is removed", _T, " So by the sunrise rule, the Chaturdashi tithi falls on Thursday in New Delhi.", "", _SENT),
    # --- W1: the window words ---------------------------------------------------------------------------------------------------------
    ("#2048 narak-chaturdashi-2027: W1 moves the start to Wednesday afternoon", _T, _W1S,
         "beginning on Wednesday afternoon, before Wednesday&rsquo;s sunset,", _BAN),
    ("#2048 narak-chaturdashi-2027: W1 moves the start to Wednesday just after sunset", _T, _W1S,
         "beginning on Wednesday evening, just after Wednesday&rsquo;s sunset,", _SENT),
    ("#2048 narak-chaturdashi-2027: W1 moves the start to Tuesday evening", _T, _W1S,
         "beginning late on Tuesday evening, after Tuesday&rsquo;s sunset,", _SENT),
    ("#2048 narak-chaturdashi-2027: W1 moves the start past midnight", _T, _W1S,
         "beginning in the small hours of Thursday, after midnight,", _BAN),
    ("#2048 narak-chaturdashi-2027: W1 moves the start to the pre-dawn", _T, _W1S,
         "beginning in the pre-dawn of Thursday,", _BAN),
    ("#2048 narak-chaturdashi-2027: W1 moves the start to dusk", _T, _W1S, "beginning at dusk on Wednesday,", _BAN),
    ("#2048 narak-chaturdashi-2027: W1 moves the end to the afternoon", _T, _W1E,
         "ending on Thursday afternoon, before Thursday&rsquo;s sunset,", _SENT),
    ("#2048 narak-chaturdashi-2027: W1 moves the end to Friday", _T, _W1E,
         "ending late in the evening on Friday, after Friday&rsquo;s sunset,", _SENT),
    ("#2048 narak-chaturdashi-2027: W1 moves the end to just after sunset", _T, _W1E,
         "ending on Thursday evening, just after Thursday&rsquo;s sunset,", _SENT),
    ("#2048 narak-chaturdashi-2027: W1 moves the end to midnight", _T, _W1E,
         "ending at midnight on Thursday,", _BAN),
    ("#2048 narak-chaturdashi-2027: W1 moves the end to the pradosh", _T, _W1E, "ending in the pradosh,", _BAN),
    ("#2048 narak-chaturdashi-2027: W1 moves the end to dusk", _T, _W1E, "ending at dusk,", _BAN),
    ("#2048 narak-chaturdashi-2027: W1 moves the end to Thursday afternoon (the Diwali chain)", _T, _W1E,
         "ending on Thursday afternoon, after Thursday&rsquo;s sunrise,", _CHAIN),
    ("#2048 narak-chaturdashi-2027: W1 moves the start to Wednesday afternoon (the Dhanteras chain)", _T, _W1S,
         "beginning on Wednesday afternoon, after Wednesday&rsquo;s sunrise,", _CHAIN),
    ("#2048 narak-chaturdashi-2027: W1 says it lasts 24 hours", _T, "a little under 22 hours", "a little under 24 hours", _DIG),
    ("#2048 narak-chaturdashi-2027: W1 says it lasts exactly 22 hours", _T, "a little under 22 hours", "22 hours", _DIG),
    ("#2048 narak-chaturdashi-2027: W1 says it lasts about 22 hours", _T, "a little under 22 hours", "about 22 hours", _DIG),
    ("#2048 narak-chaturdashi-2027: W1 says it lasts a little over 22 hours", _T, "a little under 22 hours", "a little over 22 hours", _SENT),
    ("#2048 narak-chaturdashi-2027: W1 says it lasts nearly a day", _T, "so it lasts a little under 22 hours", "so it lasts nearly a day", _SENT),
    ("#2048 narak-chaturdashi-2027: W1 prints the start as a clock time", _T, _W1S, "beginning at 22:50 on Wednesday,", _DIG),
    ("#2048 narak-chaturdashi-2027: W1 prints the end as a clock time", _T, _W1E, "ending at 20:48 on Thursday,", _DIG),
    ("#2048 narak-chaturdashi-2027: W1 counts minutes", _T, "a little under 22 hours", "21 hours and 58 minutes", _DIG),
    ("#2048 narak-chaturdashi-2027: W1B drops its computed-here disclosure", _T, "These times are computed here, not taken from Drik Panchang.", "These times are given.", _SENT),
    ("#2048 narak-chaturdashi-2027: W1B says the times are taken from Drik Panchang", _T, "computed here, not taken from Drik Panchang.", "taken from Drik Panchang.", _SENT),
    ("#2048 narak-chaturdashi-2027: W1B prints Drik's own clock time", _T, "These times are computed here, not taken from Drik Panchang.", "These times are computed here, not taken from Drik Panchang (which prints 08:47 PM).", _DIG),
    ("#2048 narak-chaturdashi-2027: W1B says the times agree with Drik's to within two minutes", _T, "These times are computed here, not taken from Drik Panchang.",
         "These times are computed here and agree with Drik Panchang to within about two minutes.", _BAN),
    ("#2048 narak-chaturdashi-2027: W1 is split from its paragraph", _T, "so it lasts a little under 22 hours. These times", "so it lasts a little under 22 hours.</p>\n\n<p>These times", _SENT),
    # --- T1: one sunrise inside ---------------------------------------------------------------------------------------------------------
    ("#2048 narak-chaturdashi-2027: T1 begins and ends on Thursday", _T, "The Chaturdashi begins on Wednesday and ends on Thursday,", "The Chaturdashi begins and ends on Thursday,", _SENT),
    ("#2048 narak-chaturdashi-2027: T1 begins on Tuesday", _T, "The Chaturdashi begins on Wednesday and ends on Thursday,", "The Chaturdashi begins on Tuesday and ends on Thursday,", _SENT),
    ("#2048 narak-chaturdashi-2027: T1 ends on Friday", _T, "The Chaturdashi begins on Wednesday and ends on Thursday,", "The Chaturdashi begins on Wednesday and ends on Friday,", _SENT),
    ("#2048 narak-chaturdashi-2027: T1 names the Chaturdashi's sunrise count as two", _T, "so Thursday&rsquo;s is the only sunrise inside it.", "so Thursday&rsquo;s is one of two sunrises inside it.", _SENT),
    ("#2048 narak-chaturdashi-2027: T1 names Friday's sunrise", _T, "so Thursday&rsquo;s is the only sunrise inside it.", "so Thursday&rsquo;s is the only sunrise inside it, and Friday&rsquo;s is the next.", _BAN),
    ("#2048 narak-chaturdashi-2027: T1 is removed", _T, " " + _T1, "", _SENT),
    ("#2048 narak-chaturdashi-2027: T1 says why Drik lists the day", _T, _T1, _T1 + " That is why Drik Panchang lists it.", _RULE),
    # --- the month paragraph: Drik's names and the corpus's one fork ------------------------------------------------------------------------
    ("#2048 narak-chaturdashi-2027: M1 says there are three ways to reckon a month", _T, "A lunar month can be reckoned in two ways.", "A lunar month can be reckoned in three ways.", _SENT),
    ("#2048 narak-chaturdashi-2027: M1B makes the amanta month begin at the Full Moon", _T, "a month begins just after the New Moon;", "a month begins just after the Full Moon;", _SENT),
    ("#2048 narak-chaturdashi-2027: M1B gives suklanta to Drik instead of the classical text", _T, "which the classical text calls suklanta and Drik Panchang calls purnimanta",
         "which Drik Panchang calls suklanta and the classical text calls purnimanta", _MON),
    ("#2048 narak-chaturdashi-2027: M1B gives purnimanta a classical voice", _T, "and Drik Panchang calls purnimanta,", "and the classical text calls purnimanta,", _MON),
    ("#2048 narak-chaturdashi-2027: M1B drops Drik from the purnimanta name", _T, "which the classical text calls suklanta and Drik Panchang calls purnimanta,",
         "which the classical text calls suklanta,", _CNT),
    ("#2048 narak-chaturdashi-2027: M1B ends the month with the Krishna fortnight", _T, "a month ends with the Shukla fortnight, at the Full Moon.", "a month ends with the Krishna fortnight, at the New Moon.", _SENT),
    ("#2048 narak-chaturdashi-2027: M1C gives the month names a classical voice", _T, "Drik Panchang names the month of this day Kartika", "The classical text names the month of this day Kartika", _MON),
    ("#2048 narak-chaturdashi-2027: M1C names the month Kartik", _T, "names the month of this day Kartika in", "names the month of this day Kartik in", _BAN),
    ("#2048 narak-chaturdashi-2027: M1C names the amanta month Ashwin", _T, "and Ashwina in the amanta reckoning.", "and Ashwin in the amanta reckoning.", _BAN),
    ("#2048 narak-chaturdashi-2027: M1C swaps the two month names", _T, "Kartika in the purnimanta reckoning and Ashwina in the amanta reckoning.", "Ashwina in the purnimanta reckoning and Kartika in the amanta reckoning.", _SENT),
    ("#2048 narak-chaturdashi-2027: M1C adds Gujarat (a region Drik was not read to name for this day)", _T, "and Ashwina in the amanta reckoning.", "and Ashwina in the amanta reckoning, followed in Gujarat.", _BAN),
    ("#2048 narak-chaturdashi-2027: M1C adds the same day in every state", _T, "and Ashwina in the amanta reckoning.", "and Ashwina in the amanta reckoning, and says the day is the same in every state.", _MON),
    ("#2048 narak-chaturdashi-2027: M1C says the day is the same every year", _T, "and Ashwina in the amanta reckoning.", "and Ashwina in the amanta reckoning, the same every year.", _BAN),
    ("#2048 narak-chaturdashi-2027: M1C names a third month", _T, "and Ashwina in the amanta reckoning.", "and Ashwina or Bhadrapada in the amanta reckoning.", _BAN),
    ("#2048 narak-chaturdashi-2027: M1D drops 'not a classical statement'", _T, "These are Drik Panchang&rsquo;s names, not a classical statement, and", "These are Drik Panchang&rsquo;s names, and", _MON),
    ("#2048 narak-chaturdashi-2027: M1D says which reckoning to follow", _T, "and this page does not say which reckoning to follow.", "and this page follows the amanta reckoning.", _RULE),
    ("#2048 narak-chaturdashi-2027: M1D chooses the purnimanta reckoning", _T, "and this page does not say which reckoning to follow.", "and this page chooses the purnimanta reckoning.", _SENT),
    ("#2048 narak-chaturdashi-2027: M1D names the names as the classical text's own", _T, "These are Drik Panchang&rsquo;s names,", "These are the classical text&rsquo;s names,", _MON),
    ("#2048 narak-chaturdashi-2027: the month paragraph is stripped to one reckoning", _T, "<p>A lunar month can be reckoned in two ways.", "<p>A lunar month can be reckoned in one way, but this page names no month.", _SENT),
    ("#2048 narak-chaturdashi-2027: the month heading changes", _T, "<h2>Purnimanta and amanta are two reckonings</h2>", "<h2>The month of the day</h2>", _SENT),
    ("#2048 narak-chaturdashi-2027: the date heading changes", _T, "<h2>The date, and where it comes from</h2>", "<h2>The date</h2>", _SENT),
    ("#2048 narak-chaturdashi-2027: the reckoning heading changes", _T, "<h2>How the day is reckoned</h2>", "<h2>How the day is reckoned, in full</h2>", _SENT),
    # --- N1 and the closing callout -----------------------------------------------------------------------------------------------------------
    ("#2048 narak-chaturdashi-2027: N1 names Kolkata", _T, "This page reads New Delhi only;", "This page reads Kolkata only;", _BAN),
    ("#2048 narak-chaturdashi-2027: N1 drops its Panchang link", _T, _N1_P, _N1_P.replace('<a href="/panchang">Panchang</a>', "Panchang"), _LNK),
    ("#2048 narak-chaturdashi-2027: N1 is removed", _T, _N1_P, "", _SENT),
    ("#2048 narak-chaturdashi-2027: the closing callout carries another year", _T, "and the page carries 2027 only", "and the page carries 2027 and 2028", _DIG),
    ("#2048 narak-chaturdashi-2027: the closing callout drops its no-source sentence", _T,
         "This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page. ",
         "", _SENT),
    ("#2048 narak-chaturdashi-2027: the closing callout calls the Thursday date this site's own", _T, "The Thursday date is Drik Panchang&rsquo;s for New Delhi.",
         "The Thursday date is this site&rsquo;s own for New Delhi.", _SENT),
    ("#2048 narak-chaturdashi-2027: the closing callout drops the festivals link", _T, _CLOSE_END, "see the festivals page.</p>", _LNK),
    ("#2048 narak-chaturdashi-2027: the closing callout links a /learn page", _T, _CLOSE_END,
         'see the <a href="/festivals">festivals page</a> and <a href="/learn/dhanteras-2027/">Dhanteras</a>.</p>', _LNK),
    ("#2048 narak-chaturdashi-2027: the closing callout links the older Diwali page", _T, _CLOSE_END,
         'see the <a href="/festivals">festivals page</a> and <a href="/learn/diwali-muhurat-2026/">Diwali</a>.</p>', _LNK),
    ("#2048 narak-chaturdashi-2027: the closing callout adds the oil bath", _T, *_add("The pre-dawn oil bath is the central act.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds abhyanga", _T, *_add("Abhyanga snan is done on this day.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds an ubtan", _T, *_add("An ubtan of haldi is applied.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds apamarga", _T, *_add("Apamarga leaves are circled overhead.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds massage", _T, *_add("A massage with sesame oil comes first.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a bath in the Ganga", _T, *_add("It is rated with a bath in the Ganga.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds the Yama lamp", _T, *_add("A lamp for Yama is lit.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a lamp facing south", _T, *_add("The deepak faces south.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds the threshold", _T, *_add("It is set at the threshold.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Narakasura", _T, *_add("Narakasura was killed on this day.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Satyabhama", _T, *_add("Satyabhama is remembered.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Krishna as a person", _T, *_add("Krishna freed the captives.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds sixteen thousand", _T, *_add("Sixteen thousand were freed.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Kali Chaudas", _T, *_add("It is called Kali Chaudas elsewhere.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Roop Chaudas", _T, *_add("It is called Roop Chaudas elsewhere.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Kali Puja", _T, *_add("Kali Puja is on the same day.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Hanuman", _T, *_add("Hanuman is remembered.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Tamil Deepavali", _T, *_add("Tamil Deepavali is the same day.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Choti Diwali", _T, *_add("It is also called Choti Diwali.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Chhoti Diwali (a HAND_ALIASES name)", _T, *_add("It is also called Chhoti Diwali.", _LINES)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Kali Chaudas (a HAND_ALIASES name)", _T, *_add("It is also called Kali Chaudas.", _LINES)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Naraka Chaturdashi (a HAND_ALIASES name)", _T, *_add("It is also called Naraka Chaturdashi.", _LINES)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Diwali", _T, *_add("Diwali follows it.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Deepavali", _T, *_add("Deepavali begins here.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds the first or last day of Diwali", _T, *_add("It is the first or last day of Diwali.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds the five days", _T, *_add("It is one of the five days.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Lakshmi", _T, *_add("Lakshmi Puja is the next day.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Dhanteras", _T, *_add("Dhanteras comes the day before.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Govardhan Puja", _T, *_add("Govardhan Puja follows.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Bhai Dooj", _T, *_add("Bhai Dooj ends the sequence.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Karva Chauth", _T, *_add("Karva Chauth comes earlier.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Sharad Purnima", _T, *_add("Sharad Purnima comes earlier.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Amavasya", _T, *_add("The Amavasya follows.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds the Dwadashi", _T, *_add("The Dwadashi comes before.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Kartik", _T, *_add("Kartik is the month.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Ashwin", _T, *_add("Ashwin is the month.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a third Kartika", _T, *_add("Kartika is the month.", _CNT)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a second Ashwina", _T, *_add("Ashwina is the month.", _CNT)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a third Narak Chaturdashi", _T, *_add("Narak Chaturdashi is the name.", _CNT)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a second Trayodashi", _T, *_add("The Trayodashi comes before.", _CNT)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a fourth Chaturdashi", _T, *_add("The Chaturdashi is the tithi.", _CNT)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds the pre-dawn window", _T, *_add("The Chaturdashi must prevail before dawn.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds pre-dawn", _T, *_add("It is a pre-dawn day.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds pradosh", _T, *_add("The pradosh is the time.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a muhurat", _T, *_add("The muhurat is short.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds dusk", _T, *_add("It is kept at dusk.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds midnight", _T, *_add("It ends before midnight.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a puja", _T, *_add("A puja is performed.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds worship", _T, *_add("The household worships.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a rite", _T, *_add("The rite is kept on the Thursday.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a fast", _T, *_add("Some keep a fast.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a mantra", _T, *_add("A mantra is recited.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds health", _T, *_add("The day belongs to health.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a Rikta verdict", _T, *_add("The Chaturdashi is Rikta.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds an auspiciousness verdict", _T, *_add("The Chaturdashi is not auspicious.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds the best time", _T, *_add("The best time is the evening.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds favourable", _T, *_add("It is a favourable day.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds an avoid-list", _T, *_add("Avoid a wedding on the Chaturdashi.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a custom", _T, *_add("This is the custom.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a popularity claim", _T, *_add("It is a popular day.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a clock time", _T, *_add("The tithi ends at 20:48 IST.", _DIG)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds an hour count", _T, *_add("It lasts 21 hours.", _DIG)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Friday", _T, *_add("Friday is the day after.", _DIG)),
    ("#2048 narak-chaturdashi-2027: the closing callout dates the Wednesday", _T, *_add("Wednesday is 27 October.", _DIG)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds the year 2026", _T, *_add("It fell on 8 November in 2026.", _DIG)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds the year 2028", _T, *_add("It falls on 17 October in 2028.", _DIG)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Kolkata", _T, *_add("In Kolkata the tithi is the same.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds Gujarat", _T, *_add("In Gujarat it is the same day.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds the lord", _T, *_add("Venus is the lord of the Chaturdashi.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds the tithi index", _T, *_add("The tithi index is 28.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds a nakshatra", _T, *_add("The Moon is in Hasta nakshatra.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout names Drik's rule", _T, *_add("Drik Panchang follows the pre-dawn rule.", _RULE)),
    ("#2048 narak-chaturdashi-2027: the closing callout says Drik uses pre-dawn", _T, *_add("Drik Panchang uses pre-dawn.", _RULE)),
    ("#2048 narak-chaturdashi-2027: the closing callout calls Drik wrong", _T, *_add("Drik Panchang is wrong.", _RULE)),
    ("#2048 narak-chaturdashi-2027: the closing callout says the rule always gives the day", _T, *_add("The sunrise rule always gives the day.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout says every year", _T, *_add("It is the same every year.", _BAN)),
    ("#2048 narak-chaturdashi-2027: the closing callout adds because", _T, *_add("This is because the page has no source.", _RULE)),
    ("#2048 narak-chaturdashi-2027: the closing callout says the sources differ", _T, *_add("The two sources differ.", _RULE)),
    # --- the template header -----------------------------------------------------------------------------------------------------------------
    ("#2048 narak-chaturdashi-2027: the lastmod header is stale", _T, "{# lastmod: 2026-12-23 #}", "{# lastmod: 2026-12-20 #}", _SENT),
    # --- the festival registry row -------------------------------------------------------------------------------------------------------------
    ("#2048 narak-chaturdashi-2027: the festival registry row's 2027 date moves to 29 October (the row test)", _FR, _REG_D,
         _REG_D.replace("2027-10-28", "2027-10-29"), _ROW),
    ("#2048 narak-chaturdashi-2027: the festival registry row's 2027 date moves to 27 October (the sunrise table)", _FR, _REG_D,
         _REG_D.replace("2027-10-28", "2027-10-27"), _TAB),
    ("#2048 narak-chaturdashi-2027: the festival registry row's 2027 date moves (the window test)", _FR, _REG_D,
         _REG_D.replace("2027-10-28", "2027-10-29"), _WIN),
    ("#2048 narak-chaturdashi-2027: the festival registry row's 2027 date moves (the festivals card)", _FR, _REG_D,
         _REG_D.replace("2027-10-28", "2027-10-27"), _INB),
    ("#2048 narak-chaturdashi-2027: the festival registry row's 2027 date moves (the date gate)", _FR, _REG_D,
         _REG_D.replace("2027-10-28", "2027-10-29"), _GT),
    ("#2048 narak-chaturdashi-2027: the festival registry row's 2027 date moves (the panchang box)", _FR, _REG_D,
         _REG_D.replace("2027-10-28", "2027-10-29"), _PAN),
    ("#2048 narak-chaturdashi-2027: the festival registry row's 2027 date moves (the cross-page chain)", _FR, _REG_D,
         _REG_D.replace("2027-10-28", "2027-10-27"), _CHAIN),
    ("#2048 narak-chaturdashi-2027: the festival registry row's 2026 date moves off the sunrise-Chaturdashi day (the three-year datum)", _FR, _REG_D,
         _REG_D.replace("2026-11-08", "2026-11-07"), _ROW),
    ("#2048 narak-chaturdashi-2027: the festival registry row's 2028 date moves off the sunrise-Chaturdashi day (the three-year datum)", _FR, _REG_D,
         _REG_D.replace("2028-10-17", "2028-10-16"), _ROW),
    ("#2048 narak-chaturdashi-2027: the festival registry row's 2028 date moves (the year-blind card)", _FR, _REG_D,
         _REG_D.replace("2028-10-17", "2028-10-19"), _INB),
    ("#2048 narak-chaturdashi-2027: the festival registry row's rule is no longer Kartika Krishna Chaturdashi", _FR, _REG_RULE,
         _REG_RULE.replace("Kartika Krishna Chaturdashi", "Ashwina Krishna Chaturdashi"), _ROW),
    ("#2048 narak-chaturdashi-2027: the festival registry row's observance_window is changed (it is data, pinned)", _FR, _REG_OBS,
         'observance_window="sunrise",', _ROW),
    ("#2048 narak-chaturdashi-2027: the festival registry row's name no longer matches the page's registry source", _FR, _REG_NAME,
         'name_en="Narak Chaturdashi",\n        name_hi="नरक चतुर्दशी (छोटी दीवाली)",', _ROW),
    ("#2048 narak-chaturdashi-2027: the festival registry row loses the Narak Chaturdashi phrase (the date gate cannot attribute the dated line)", _FR, _REG_NAME,
         'name_en="Choti Diwali",\n        name_hi="नरक चतुर्दशी (छोटी दीवाली)",', _GT),
    ("#2048 narak-chaturdashi-2027: the festival registry row's slug no longer matches the article", _FR,
         '        slug="narak-chaturdashi",\n        name_en="Narak Chaturdashi (Choti Diwali)",',
         '        slug="narak-chaturdashi-x",\n        name_en="Narak Chaturdashi (Choti Diwali)",', _INB),
    ("#2048 narak-chaturdashi-2027: the festival registry row's note_en loses the Drik attribution (the panchang box ships it)", _FR, _REG_NOTE,
         'note_en="The Chaturdashi (14th)', _PAN),
    ("#2048 narak-chaturdashi-2027: the festival registry row's note_en is rewritten (the registry copy ships as written)", _FR, _REG_NOTE,
         'note_en="Narak Chaturdashi is on this day.', _HYG),
    ("#2048 narak-chaturdashi-2027: the card lookup requires another year", _FR, '    prefix = fest.slug + "-"\n',
         '    prefix = fest.slug + "-2026"\n', _INB),
    ("#2048 narak-chaturdashi-2027: the card lookup returns no article for an exact-slug match", _FR,
         "        if article.slug == fest.slug or article.slug.startswith(prefix):",
         "        if article.slug == fest.slug:", _INB),
    # --- the date gate: no Chaturdashi ComputedSource, the festival name stays the registry's, the aliases stay --------------------------------------------
    ("#2048 narak-chaturdashi-2027: the date gate gains a Chaturdashi computed source (the page needs none)", _GATE,
         'sources["sunrise reckoning places the chaturthi"] = ComputedSource(', 'sources["sunrise reckoning places the chaturdashi"] = ComputedSource(', _GT),
    ("#2048 narak-chaturdashi-2027: the date gate's Chaturthi key is renamed after Narak Chaturdashi (a computed key on the festival name)", _GATE,
         'sources["sunrise reckoning places the chaturthi"] = ComputedSource(', 'sources["narak chaturdashi sunrise reckoning"] = ComputedSource(', _GT),
    ("#2048 narak-chaturdashi-2027: the date gate loses its Chhoti Diwali alias for this festival", _GATE,
         '    "chhoti diwali": "narak-chaturdashi",\n', "", _LINES),
    ("#2048 narak-chaturdashi-2027: the date gate loses its Kali Chaudas alias for this festival", _GATE,
         '    "kali chaudas": "narak-chaturdashi",\n', "", _LINES),
    ("#2048 narak-chaturdashi-2027: the date gate loses its Naraka Chaturdashi alias for this festival", _GATE,
         '    "naraka chaturdashi": "narak-chaturdashi",\n', "", _LINES),
    # --- the registry entry ----------------------------------------------------------------------------------------------------------------------
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 1 moves Drik's date to 29 October", _R,
         "Drik Panchang (New Delhi) lists Narak Chaturdashi on Thursday, 28 October 2027, in Kartika, Krishna Chaturdashi.",
         "Drik Panchang (New Delhi) lists Narak Chaturdashi on Friday, 29 October 2027, in Kartika, Krishna Chaturdashi.", _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 1 turns the same day into a different day", _R, _FAQ1_A,
         _FAQ1_A.replace("gives the same day", "gives a different day"), _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 1 calls Drik wrong", _R, _FAQ1_A, _FAQ1_A + " Drik is wrong.", _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 1 pastes the registry's observance copy", _R, _FAQ1_A,
         _FAQ1_A + " The pre-dawn oil bath is the day's central act.", _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 1 question changes", _R, '"q": "When is Narak Chaturdashi in 2027?",',
         '"q": "When is Choti Diwali in 2027?",', _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 2 moves the start to Tuesday evening", _R,
         "beginning late on Wednesday evening, after Wednesday's sunset, and ending",
         "beginning late on Tuesday evening, after Tuesday's sunset, and ending", _WIN),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 2 moves the end to Thursday afternoon", _R,
         "ending late in the evening on Thursday, after Thursday's sunset, so it lasts",
         "ending on Thursday afternoon, before Thursday's sunset, so it lasts", _WIN),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 2 says under 24 hours", _R,
         "Thursday's sunset, so it lasts a little under 22 hours (computed here",
         "Thursday's sunset, so it lasts a little under 24 hours (computed here", _WIN),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 2 says the start is just after sunset", _R,
         "beginning late on Wednesday evening, after Wednesday's sunset, and ending late in the evening on Thursday",
         "beginning on Wednesday evening, just after Wednesday's sunset, and ending late in the evening on Thursday", _WIN),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 2 drops the computed-here disclosure", _R,
         _FAQ2_WIN, _FAQ2_WIN.replace(" (computed here, not taken from Drik Panchang)", ""), _WIN),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 2 puts Chaturdashi at Wednesday's sunrise", _R, _FAQ2_TITH,
         _FAQ2_TITH.replace("Wednesday's sunrise is Krishna Trayodashi", "Wednesday's sunrise is Krishna Chaturdashi"), _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 2 puts Trayodashi at Thursday's sunrise", _R, _FAQ2_TITH,
         _FAQ2_TITH.replace("it is Krishna Chaturdashi, the fourteenth", "it is Krishna Trayodashi, the thirteenth"), _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 2 gives Drik the sunrise rule", _R,
         "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that rule, in New Delhi the tithi at Wednesday's sunrise is Krishna",
         "Drik Panchang follows the rule that a tithi belongs to the day on which it is running at sunrise. By that rule, in New Delhi the tithi at Wednesday's sunrise is Krishna", _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 2 says why Drik lists the day", _R, _FAQ2_END,
         _FAQ2_END + " Drik Panchang lists it because the pre-dawn decides.", _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 2 drops its final sentence", _R, " " + _FAQ2_END, "", _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 2 dates the Friday", _R,
         "so it lasts a little under 22 hours (computed here, not taken from Drik Panchang). The Chaturdashi",
         "so it lasts a little under 22 hours (Friday 29 October follows) (computed here, not taken from Drik Panchang). The Chaturdashi", _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 2 question changes", _R, '"q": "Why is Narak Chaturdashi 2027 on a Thursday?",',
         '"q": "Why is Narak Chaturdashi 2027 on two days?",', _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 3 describes the rites", _R, _FAQ3_UNIQ,
         _FAQ3_UNIQ.replace("It does not explain what the festival is, what is done on it", "It explains the festival, the bath done on it"), _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 3 opens like Karva Chauth 2027's", _R, _FAQ3_UNIQ,
         _FAQ3_UNIQ.replace("It does not explain what the festival is, what is done on it, or how it relates to the days around it.",
                            "It does not describe what is kept on this day, who keeps it, or how it relates to any other day."), _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 3 drops the Thursday attribution", _R,
         "The Thursday date is Drik Panchang's for New Delhi. The sunrise-rule placement on Thursday, and the start and end of the Chaturdashi",
         "The Thursday date is correct. The sunrise-rule placement on Thursday, and the start and end of the Chaturdashi", _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 3 question changes", _R,
         '"q": "What does this page not give?",\n                "a": "' + _FAQ3_UNIQ,
         '"q": "What does this page leave out?",\n                "a": "' + _FAQ3_UNIQ, _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's FAQ 3 gains a because", _R,
         "This site has no sourced statement of any of these." + _FAQ3_TAIL,
         "This site has no sourced statement of any of these, because none exists." + _FAQ3_TAIL, _FAQ),
    ("#2048 narak-chaturdashi-2027: the registry entry's SEO description moves a date", _R,
         "Narak Chaturdashi 2027: Drik Panchang lists Thursday, 28 October, and the sunrise rule in New Delhi gives the same day. How the day is reckoned.",
         "Narak Chaturdashi 2027: Drik Panchang lists Friday, 29 October, and the sunrise rule in New Delhi gives the same day. How the day is reckoned.", _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry's SEO description is too long", _R,
         "gives the same day. How the day is reckoned.\",\n        category=\"Life Questions\",\n        hero_image=\"/static/learn/narak-chaturdashi-2027/hero.svg\",",
         "gives the same day. How the day is reckoned, and what the older guide on this site says about the observance on the day, in some detail.\",\n        category=\"Life Questions\",\n        hero_image=\"/static/learn/narak-chaturdashi-2027/hero.svg\",", _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry's SEO title moves a date", _R, 'seo_title="Narak Chaturdashi 2027: Thursday, 28 October",',
         'seo_title="Narak Chaturdashi 2027: Friday, 29 October",', _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry's SEO title is too long", _R, 'seo_title="Narak Chaturdashi 2027: Thursday, 28 October",',
         'seo_title="Narak Chaturdashi 2027: Thursday, 28 October, and how the day is reckoned in New Delhi",', _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry's title names the oil bath", _R,
         'title="Narak Chaturdashi 2027: Date and How the Day Is Reckoned",', 'title="Narak Chaturdashi 2027: Oil Bath Date and Muhurat",', _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry's title drops the year", _R,
         'title="Narak Chaturdashi 2027: Date and How the Day Is Reckoned",', 'title="Narak Chaturdashi: Date and How the Day Is Reckoned",', _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry's summary gains a rite time", _R,
         'with no clock time and no window for any rite.",\n        seo_title="Narak Chaturdashi',
         'with the oil bath at 05:00 IST.",\n        seo_title="Narak Chaturdashi', _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry's summary moves Drik's date", _R,
         "Drik Panchang (New Delhi) lists Narak Chaturdashi on Thursday, 28 October 2027; this site's own sunrise rule",
         "Drik Panchang (New Delhi) lists Narak Chaturdashi on Friday, 29 October 2027; this site's own sunrise rule", _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry's read time changes", _R,
         'hero_image="/static/learn/narak-chaturdashi-2027/hero.svg",\n        read_time="3 min",',
         'hero_image="/static/learn/narak-chaturdashi-2027/hero.svg",\n        read_time="9 min",', _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry's last_updated moves", _R,
         'last_updated="2026-12",\n        related=("dhanteras-2027", "diwali-2027", "karva-chauth-2027", "govardhan-puja-2027"),',
         'last_updated="2026-11",\n        related=("dhanteras-2027", "diwali-2027", "karva-chauth-2027", "govardhan-puja-2027"),', _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry's related slugs gain the older Diwali page", _R,
         _NC_REL, 'related=("dhanteras-2027", "diwali-2027", "karva-chauth-2027", "govardhan-puja-2027", "diwali-muhurat-2026"),', _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry's related slugs gain the older Karva Chauth page", _R,
         _NC_REL, 'related=("dhanteras-2027", "diwali-2027", "karva-chauth-2027", "govardhan-puja-2027", "karva-chauth-2026"),', _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry's related slugs gain Navratri", _R,
         _NC_REL, 'related=("dhanteras-2027", "diwali-2027", "karva-chauth-2027", "govardhan-puja-2027", "navratri-2027"),', _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry's related slugs lose Diwali", _R,
         _NC_REL, 'related=("dhanteras-2027", "karva-chauth-2027", "govardhan-puja-2027"),', _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry's related slugs lose Dhanteras", _R,
         _NC_REL, 'related=("diwali-2027", "karva-chauth-2027", "govardhan-puja-2027"),', _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry's related slugs gain Dhanteras' page twice", _R,
         _NC_REL, 'related=("dhanteras-2027", "dhanteras-2027", "diwali-2027", "karva-chauth-2027", "govardhan-puja-2027"),', _INB),
    ("#2048 govardhan-puja-2027: Narak's related slugs lose the inbound edge to govardhan-puja-2027 (slice 32)", _R,
         _NC_REL, 'related=("dhanteras-2027", "diwali-2027", "karva-chauth-2027"),', _HYG),
    ("#2048 govardhan-puja-2027: Narak's page loses its fourth related card (the edge, rendered once outside the article)", _R,
         _NC_REL, 'related=("dhanteras-2027", "diwali-2027", "karva-chauth-2027"),', _INB),
    ("#2048 govardhan-puja-2027: Narak's related slugs gain govardhan-puja-2027 twice (the card would render twice)", _R,
         _NC_REL, 'related=("dhanteras-2027", "diwali-2027", "karva-chauth-2027", "govardhan-puja-2027", "govardhan-puja-2027"),', _INB),
    ("#2048 narak-chaturdashi-2027: the registry entry's hero path changes", _R, 'hero_image="/static/learn/narak-chaturdashi-2027/hero.svg",',
         'hero_image="/static/learn/dhanteras-2027/hero.svg",', _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry opens the LLM path with a summary", _R, _NC_TAIL,
         _NC_TAIL.replace('llm_summary=""', 'llm_summary="Keypoints:\\n• Narak Chaturdashi 2027"'), _HYG),
    ("#2048 narak-chaturdashi-2027: the registry entry is marked audited", _R, _NC_TAIL,
         _NC_TAIL.replace('qa_status="unaudited"', 'qa_status="audited"'), _HYG),
    ("#2048 narak-chaturdashi-2027: rendering the article calls storage", _RT,
         "    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",",
         "    from astro_ai import storage\n    storage.get(\"x\")\n    return templates.TemplateResponse(\n        request,\n        f\"learn/{slug}.html\",", _LLM),
    # --- the inbound edge on Dhanteras 2027, the sitemap, the index and the festivals card ----------------------------------------------------------
    ("#2048 narak-chaturdashi-2027: Dhanteras' related slugs lose narak-chaturdashi-2027", _R, _DH_REL,
         'related=("karva-chauth-2027", "diwali-2027", "sharad-purnima-2027"),', _INB),
    ("#2048 narak-chaturdashi-2027: Dhanteras' related slugs gain narak-chaturdashi-2027 twice", _R, _DH_REL,
         'related=("karva-chauth-2027", "diwali-2027", "sharad-purnima-2027", "narak-chaturdashi-2027", "narak-chaturdashi-2027"),', _INB),
    ("#2048 narak-chaturdashi-2027: Dhanteras' related slugs gain the older Karva Chauth page", _R, _DH_REL,
         'related=("karva-chauth-2027", "diwali-2027", "sharad-purnima-2027", "narak-chaturdashi-2027", "karva-chauth-2026"),', _INB),
    ("#2048 narak-chaturdashi-2027: Dhanteras' related slugs put narak-chaturdashi-2027 first", _R, _DH_REL,
         'related=("narak-chaturdashi-2027", "karva-chauth-2027", "diwali-2027", "sharad-purnima-2027"),', _INB),
    ("#2048 narak-chaturdashi-2027: Dhanteras' template is given a body link to this page", _DHT, "{# lastmod:",
         '<a href="/learn/narak-chaturdashi-2027/">Narak Chaturdashi 2027</a>{# lastmod:', _INB),
    ("#2048 narak-chaturdashi-2027: Dhanteras' template names Narak Chaturdashi in its body", _DHT, "and the page carries 2027 only.",
         "and the page carries 2027 only. Narak Chaturdashi follows.", _INB),
    ("#2048 narak-chaturdashi-2027: Dhanteras' template lastmod is bumped", _DHT, "{# lastmod: 2026-12-23 #}", "{# lastmod: 2026-12-24 #}", _INB),
    ("#2048 narak-chaturdashi-2027: Karva Chauth's template is given a body link to this page", _KT, "{# lastmod:",
         '<a href="/learn/narak-chaturdashi-2027/">Narak Chaturdashi 2027</a>{# lastmod:', _INB),
    ("#2048 narak-chaturdashi-2027: Diwali's template is given a body link to this page", _DST, "{# lastmod:",
         '<a href="/learn/narak-chaturdashi-2027/">Narak Chaturdashi 2027</a>{# lastmod:', _INB),
    # --- the cross-page chain: the Dhanteras page's end and the Diwali page's start are this page's start and end ------------------------------------
    ("#2048 narak-chaturdashi-2027: Dhanteras' end words move off the chain", _DHT, "ending late on Wednesday evening, after Wednesday&rsquo;s sunset",
         "ending on Wednesday afternoon, before Wednesday&rsquo;s sunset", _CHAIN),
    ("#2048 narak-chaturdashi-2027: Diwali's start words move off the chain", _DST, "beginning in the late evening on Thursday",
         "beginning on Thursday afternoon", _CHAIN),
    # --- the corpus and the reference lines the page rests on ------------------------------------------------------------------------------------------
    ("#2048 narak-chaturdashi-2027: the corpus gains a Narak Chaturdashi line", _K, *_corpus("Narak Chaturdashi is the Kartika Krishna Chaturdashi."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus gains a Narakasura line", _K, *_corpus("Narakasura is killed on the Chaturdashi."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus gains a Chaturdashi line", _K, *_corpus("Chaturdashi at sunrise is the day."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus gains a Kali Chaudas line", _K, *_corpus("Kali Chaudas is the night of the Chaturdashi."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus gains an abhyanga line", _K, *_corpus("Abhyanga is done before sunrise."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus gains an ubtan line", _K, *_corpus("An ubtan is applied."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus gains a deepak line", _K, *_corpus("A deepak is lit at dusk."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus gains an apamarga line", _K, *_corpus("Apamarga leaves are circled."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus gains an Ashwina line", _K, *_corpus("Ashwina is the amanta month of the day."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus gains a Diwali line", _K, *_corpus("Diwali follows the Chaturdashi."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus gains a Satyabhama line", _K, *_corpus("Satyabhama is the queen."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus gains a Ganga line", _K, *_corpus("A bath in the Ganga is rated."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus gains a pradosh line", _K, *_corpus("Pradosh decides the day."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus gains a Yama lamp line", _K, *_corpus("A lamp is lit for Yama."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus gains a second Chaturdasi line", _K, *_corpus("Chaturdasi is the day."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus gains a Dhanteras line", _K, *_corpus("Dhanteras is the Kartika Krishna Trayodashi."), _COR),
    ("#2048 narak-chaturdashi-2027: the corpus Chaturdasi row changes", _K, "| 14th | 29th | Chaturdasi | Venus |", "| 14th | 28th | Chaturdasi | Venus |", _RULE),
    ("#2048 narak-chaturdashi-2027: the corpus Chaturdasi row is respelled", _K, "| 14th | 29th | Chaturdasi | Venus |", "| 14th | 29th | Chaturdashi | Venus |", _COR),
    ("#2048 narak-chaturdashi-2027: the corpus Trayodasi row changes", _K, "| 13th | 28th | Trayodasi | Jupiter |", "| 13th | 27th | Trayodasi | Jupiter |", _RULE),
    ("#2048 narak-chaturdashi-2027: the corpus Amavasya row changes", _K, "| — | 30th | Amavasya (New Moon) | Rahu |", "| — | 29th | Amavasya (New Moon) | Rahu |", _RULE),
    ("#2048 narak-chaturdashi-2027: the corpus sunrise-rule line changes", _K, _ANCHOR_K, '> "Look at the moonrise to determine a Tithi.', _RULE),
    ("#2048 narak-chaturdashi-2027: the corpus tithi definition changes", _K, 'changes by exactly 12°."', 'changes by exactly 10°."', _RULE),
    ("#2048 narak-chaturdashi-2027: the corpus paksha line changes", _K, "paksha is waning, Moon ahead by 180°–360°.",
         "paksha is waxing, Moon ahead by 180°–360°.", _RULE),
    ("#2048 narak-chaturdashi-2027: the corpus amanta definition changes (the month-name test)", _K, "In\n> AMANTA, new months starts just after AMAVASYA.",
         "In\n> AMANTA, new months starts just after PURNIMA.", _MON),
    ("#2048 narak-chaturdashi-2027: the corpus gains a second Kartika line (the month-name test)", _K, *_corpus("Kartika Krishna Chaturdashi is Narak Chaturdashi."), _MON),
    # --- the hero ---------------------------------------------------------------------------------------------------------------------------------------
    ("#2048 narak-chaturdashi-2027: the hero gains a circle", _H, _HERO_BAR, _HERO_BAR + '\n  <circle cx="160" cy="160" r="20" fill="#C8A44D"/>', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero gains a text element", _H, _HERO_BAR, _HERO_BAR + '\n  <text x="160" y="300">Narak</text>', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero loses its first tick", _H, _HERO_T1, "", _HERO),
    ("#2048 narak-chaturdashi-2027: the hero loses its middle tick", _H, _HERO_T2, "", _HERO),
    ("#2048 narak-chaturdashi-2027: the hero loses its third tick", _H, _HERO_T3, "", _HERO),
    ("#2048 narak-chaturdashi-2027: the hero gains a fourth tick", _H, _HERO_T3, _HERO_T3 + '    <path d="M300 70L300 250"/>\n', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's first tick is not vertical", _H, "M70 70L70 250", "M70 70L80 250", _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's bar begins on the first tick", _H, '<rect x="140" y="150" width="95"', '<rect x="68" y="150" width="167"', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's bar begins on the middle tick", _H, '<rect x="140" y="150" width="95"', '<rect x="168" y="150" width="67"', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's bar begins before the first tick", _H, '<rect x="140" y="150" width="95"', '<rect x="20" y="150" width="215"', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's bar stops before the middle tick", _H, 'width="95" height="20"', 'width="40" height="20"', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's bar ends on the middle tick", _H, 'width="95" height="20"', 'width="30" height="20"', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's bar ends on the third tick (covers two ticks)", _H, 'width="95" height="20"', 'width="130" height="20"', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's bar runs past the third tick", _H, 'width="95" height="20"', 'width="170" height="20"', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's bar is a square", _H, 'width="95" height="20"', 'width="20" height="20"', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's ticks are no longer gold", _H, 'stroke="#C8A44D" stroke-width="4"', 'stroke="#9E2B25" stroke-width="4"', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's bar is gold, not dark", _H, 'fill="#140F1C"/>', 'fill="#C8A44D"/>', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's ticks are thick", _H, 'stroke-width="4" stroke-linecap', 'stroke-width="14" stroke-linecap', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's bar pokes out of the ticks' span", _H, '<rect x="140" y="150"', '<rect x="140" y="60"', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's header no longer says it states no date, time or verdict", _H,
         "states no date, time or verdict", "states the date", _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's title and description ids no longer match", _H, '<title id="title-nc27">', '<title id="title-nc26">', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's title names Dhanteras", _H, '<title id="title-nc27">Narak Chaturdashi 2027</title>',
         '<title id="title-nc27">Dhanteras 2027</title>', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's title names Diwali", _H, '<title id="title-nc27">Narak Chaturdashi 2027</title>',
         '<title id="title-nc27">Diwali 2027</title>', _HERO),
    ("#2048 narak-chaturdashi-2027: the hero's palette gains a red", _H, '<rect x="0" y="0" width="320" height="320" rx="28" ry="28" fill="#FAF6EF"/>',
         '<rect x="0" y="0" width="320" height="320" rx="28" ry="28" fill="#9E2B25"/>', _HERO),
]
