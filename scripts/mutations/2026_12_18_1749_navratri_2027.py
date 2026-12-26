"""#1749 (slice 20): /learn/navratri-2027/ -- one date and one source, how the Pratipada is reckoned, why the sunrise rule
does not give the date (no sunrise falls within the Pratipada), the amanta/purnimanta convention, two dateless neighbour
names and nothing else.

Each row breaks one claim the page or its registry entry makes (the date moved or its weekday or source dropped, the
registry row's date and rule and other years, S5 flipped to say the sunrise rule gives the date or removed or given a
rule of its own, S6 given another tithi or paksha or degree, S7's tithi at a sunrise changed (Thursday's turned into the
Pratipada, the key row) or its rule inverted, S8's window words moved off the ephemeris or its disclosure dropped, S9
given a sunrise Pratipada or a rule or the retired "the reference has no rule" overstatement (Rao's "already occurred" is
ambiguous for 2027, so the page claims no rule and says nothing about what the reference lacks), S10 given the retired
"running through Thursday" or another day or Drik's rule, S11 given the other count or a reason or a school or another
month, S12 dated or linked or given the Ganga or Navami or Ashtami or a second Mahalaya, banned content injected into the
closing callout, the closing callout's disclosures dropped, the registry entry's FAQ and SEO and related slugs and hero,
the LLM path opened, the Diwali host sentence removed or dated or reasoned or pointed elsewhere, the corpus given a
source for the festival, the hero) and names the test in tests/test_navratri_2027_claims.py that must go red. Written with
the page so the gate is proven able to fail, not assumed.

This entry was the last Article when it landed, so its LLM-path row anchored on `def all_articles`; the Dussehra 2027
entry (slice 21) now follows it and owns that anchor, so this row ends at that slug instead (the same hand-over this slice
made from the Pongal 2027 file, whose row now ends at this slug). The festival_registry.py rows only mutate the sandbox
copy; the slice does not edit that file (#1764). The article count (99 when this slice landed) in
tests/test_learn_inbound_links.py and the og card are pinned by test files the harness does not mutate. No date-gate
source was added for this page (one date, the registry's), so there is no date-gate row here."""

_T = "src/astro_ai/templates/learn/navratri-2027.html"
_DT = "src/astro_ai/templates/learn/diwali-2027.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_H = "src/astro_ai/static/learn/navratri-2027/hero.svg"
_K = "src/astro_ai/knowledge/vedic_reference.md"

_ROW = "test_nv_registry_row_the_weekdays_and_the_ephemeris_agree"
_WIN = "test_nv_the_window_words_are_the_ephemeris"
_SENT = "test_nv_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these"
_RECK = "test_nv_s5_says_the_sunrise_rule_does_not_give_the_date_and_s9_gives_the_page_no_rule"
_DIG = "test_nv_only_30_september_and_2027_and_12_degrees_are_printed"
_CNT = "test_nv_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them"
_BAN = "test_nv_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_HYG = "test_nv_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent"
_FAQ = "test_nv_faqs_state_the_date_the_no_sunrise_answer_and_what_the_page_does_not_give"
_LINKS = "test_nv_the_page_links_exactly_the_hub_and_the_panchang_and_nothing_electional"
_HOST = "test_nv_the_diwali_page_links_here_once_on_dateless_words_and_the_edge_reaches_the_sitemap_and_index"
_CARD = "test_nv_the_festivals_card_links_here_and_the_year_blind_shadow_is_pinned"
_HERO = "test_nv_the_hero_is_two_gold_ticks_and_one_dark_bar_between_them"
_CORP = "test_nv_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it"

_S1 = "<p>Navratri 2027 begins on <strong>Thursday, 30 September 2027 (Drik Panchang, New Delhi)</strong>, the Pratipada"
_S3 = "<p>Navratri begins on <strong>Thursday, 30 September 2027 (Drik Panchang, New Delhi)</strong>, in IST."
_S2_P = ("  <p>It gives no clock time and no time window for any rite, because this site has no sourced window to give."
         "</p>\n")
_S4_P = ("<p>Drik Panchang lists Navratri as beginning on this day, and prints the Pratipada as running into early "
         "Friday morning.</p>\n\n")
# The retired S4 and FAQ 1 clause: Drik's day page prints Krishna Paksha and no visible Shukla, so it does not print these.
_S4_OLD = "<p>Drik Panchang prints the day against Ashwina, Shukla Pratipada.</p>\n\n"
_FAQ1_NEW = ("which prints the Pratipada as running into early Friday morning. As this page defines it, Navratri begins "
             "on the Pratipada of the waxing fortnight of Ashwina.")
_S5_P = ("<p>The sunrise rule explained below does not give this date, so this page cites Drik Panchang for it and states "
         "no rule of its own.</p>\n\n")
_S9 = ("<p>So no sunrise falls within the Pratipada, and counting the tithi that is running at sunrise gives it to no "
       "day. This page does not choose a day by a rule of its own.</p>")
_S9B = "This page does not choose a day by a rule of its own."
_S10C = "This page does not say what rule Drik Panchang applies."
_S12_P = ("<p><a href=\"/learn/mahalaya-amavasya-2027/\">Mahalaya Amavasya</a> comes before this day, and Dussehra comes after it; this page gives no date for either."
          "</p>\n\n")
_STORY = "It tells no story of the day."
_CLOSE_END = "see the <a href=\"/festivals\">festivals page</a>.</p>"
_HOST_SENT = ("For the first tithi of Ashwina&rsquo;s bright fortnight, read "
              "<a href=\"/learn/navratri-2027/\">Navratri 2027</a>.")
_R_FAQ2 = ("Counting the tithi that is running at sunrise gives the Pratipada to no day, and this page does not choose a "
           "day by a rule of its own.")
_R_ENTRY = "slug=\"navratri-2027\",\n"
_HERO_TICK = "    <path d=\"M230 70L230 250\"/>\n"
_HERO_BAR = "  <rect x=\"122\" y=\"150\" width=\"76\" height=\"20\" rx=\"10\" ry=\"10\" fill=\"#140F1C\"/>"
_REG_DATES = "dates={2026: \"2026-10-11\", 2027: \"2027-09-30\", 2028: \"2028-09-19\"},\n        rule=\"Ashwina Shukla Pratipada\","


def _add(story_tail: str, test: str) -> tuple[str, str, str]:
    """(old, new, test) for text added after the closing callout's story sentence."""
    return _STORY, _STORY + " " + story_tail, test


MUTATIONS = [
    # --- S1, S2, the tip, S3, S4 ------------------------------------------------------------------------------------
    ("#1749 navratri-2027: S1 moves the date to 29 September", _T, _S1,
         _S1.replace("Thursday, 30 September", "Wednesday, 29 September"), _SENT),
    ("#1749 navratri-2027: S1 moves the date to Friday 1 October", _T, _S1,
         _S1.replace("Thursday, 30 September", "Friday, 1 October"), _SENT),
    ("#1749 navratri-2027: S1 changes only the weekday", _T, _S1, _S1.replace("Thursday,", "Friday,"), _SENT),
    ("#1749 navratri-2027: S1 drops the city from the source", _T, _S1, _S1.replace("Drik Panchang, New Delhi", "Drik Panchang"), _SENT),
    ("#1749 navratri-2027: S1 drops the source", _T, _S1, _S1.replace(" (Drik Panchang, New Delhi)", ""), _SENT),
    ("#1749 navratri-2027: S1 names the other lunar month", _T, "the Pratipada of Ashwina&rsquo;s bright fortnight.",
         "the Pratipada of Chaitra&rsquo;s bright fortnight.", _BAN),
    ("#1749 navratri-2027: S1 turns the Pratipada into the Dwitiya", _T, "the Pratipada of Ashwina&rsquo;s bright fortnight.",
         "the Dwitiya of Ashwina&rsquo;s bright fortnight.", _SENT),
    ("#1749 navratri-2027: S1 says the sunrise rule gives the date", _T, "why the sunrise rule does not give it.",
         "why the sunrise rule gives it.", _SENT),
    ("#1749 navratri-2027: S2, the no-window sentence, is removed", _T, _S2_P, "", _SENT),
    ("#1749 navratri-2027: S2 is given a second reason", _T, "no sourced window to give.</p>",
         "no sourced window to give, because the window differs by city.</p>", _RECK),
    ("#1749 navratri-2027: the tip callout loses its Panchang link", _T, "<a href=\"/panchang\">Open the Panchang</a>",
         "Open the Panchang", _LINKS),
    ("#1749 navratri-2027: the tip callout is given a clock time", _T, "for your city and any date you choose.</p>",
         "for your city and any date you choose, for instance 06:13 IST.</p>", _DIG),
    ("#1749 navratri-2027: S3 moves the date to 29 September", _T, _S3,
         _S3.replace("Thursday, 30 September", "Wednesday, 29 September"), _SENT),
    ("#1749 navratri-2027: S3 changes only the weekday", _T, _S3, _S3.replace("Thursday,", "Friday,"), _SENT),
    ("#1749 navratri-2027: S3 drops the source", _T, _S3, _S3.replace(" (Drik Panchang, New Delhi)", ""), _SENT),
    ("#1749 navratri-2027: S3 drops the time zone", _T, ", in IST. That is the date", ". That is the date", _SENT),
    ("#1749 navratri-2027: S3 unlinks the festivals page", _T, "its <a href=\"/festivals\">festivals page</a> carry",
         "its festivals page carry", _LINKS),
    ("#1749 navratri-2027: S4 restores the false 'Drik prints the day against Ashwina, Shukla Pratipada'", _T, _S4_P, _S4_OLD, _RECK),
    ("#1749 navratri-2027: S4 moves the Pratipada's end to Saturday", _T, _S4_P, _S4_P.replace("early Friday", "early Saturday"), _SENT),
    ("#1749 navratri-2027: S4 says Drik lists Navratri on the next day", _T, _S4_P,
         _S4_P.replace("beginning on this day", "beginning on the next day"), _SENT),
    ("#1749 navratri-2027: S4 is removed", _T, _S4_P, "", _SENT),
    # --- the festival registry row ---------------------------------------------------------------------------------
    ("#1749 navratri-2027: the festival registry row's date moves to 1 October", _FR, _REG_DATES,
         _REG_DATES.replace("2027-09-30", "2027-10-01"), _ROW),
    ("#1749 navratri-2027: the festival registry row's rule is no longer the Pratipada", _FR, _REG_DATES,
         _REG_DATES.replace("Shukla Pratipada", "Shukla Dwitiya"), _ROW),
    ("#1749 navratri-2027: the festival registry row's rule is no longer Shukla", _FR, _REG_DATES,
         _REG_DATES.replace("Ashwina Shukla", "Ashwina Krishna"), _ROW),
    ("#1749 navratri-2027: the festival registry row's 2026 date moves (the control is pinned)", _FR, _REG_DATES,
         _REG_DATES.replace("2026-10-11", "2026-10-12"), _CARD),
    ("#1749 navratri-2027: the festival registry row's 2028 date moves (the control is pinned)", _FR, _REG_DATES,
         _REG_DATES.replace("2028-09-19", "2028-09-20"), _CARD),
    ("#1749 navratri-2027: the festival registry row's slug no longer matches the article", _FR,
         "        slug=\"navratri\",\n        name_en=\"Navratri (begins)\",",
         "        slug=\"sharad-navratri\",\n        name_en=\"Navratri (begins)\",", _CARD),
    ("#1749 navratri-2027: the festival registry row's observance_window is changed (it is data, pinned)", _FR,
         "rule=\"Ashwina Shukla Pratipada\",\n        observance_window=\"sunrise\",",
         "rule=\"Ashwina Shukla Pratipada\",\n        observance_window=\"sunset\",", _HYG),
    # --- S5 ---------------------------------------------------------------------------------------------------------
    ("#1749 navratri-2027: S5 is flipped to say the sunrise rule gives the date", _T, "The sunrise rule explained below does not give this date",
         "The sunrise rule explained below gives this date", _RECK),
    ("#1749 navratri-2027: S5 is removed", _T, _S5_P, "", _SENT),
    ("#1749 navratri-2027: S5 claims a rule of the page's own", _T, "and states no rule of its own.</p>",
         "and states a rule of its own.</p>", _RECK),
    ("#1749 navratri-2027: S5 cites a second almanac", _T, "so this page cites Drik Panchang for it", "so this page cites Prokerala for it", _CNT),
    ("#1749 navratri-2027: S5 is merged into the S4 paragraph", _T, "early Friday morning.</p>\n\n<p>The sunrise rule explained below",
         "early Friday morning. The sunrise rule explained below", _SENT),
    # --- S6 ---------------------------------------------------------------------------------------------------------
    ("#1749 navratri-2027: S6 calls the Pratipada the second tithi", _T, "Pratipada is the first tithi of the waxing",
         "Pratipada is the second tithi of the waxing", _SENT),
    ("#1749 navratri-2027: S6 puts the Pratipada in the waning fortnight", _T, "of the waxing, Shukla, fortnight.",
         "of the waning, Krishna, fortnight.", _SENT),
    ("#1749 navratri-2027: S6 says 15 degrees", _T, "changes by exactly 12 degrees.", "changes by exactly 15 degrees.", _DIG),
    ("#1749 navratri-2027: S6's tithi definition is removed", _T,
         " A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly 12 degrees.",
         "", _SENT),
    # --- S7 ---------------------------------------------------------------------------------------------------------
    ("#1749 navratri-2027: S7 makes the tithi at Thursday's sunrise the Pratipada (the key row)", _T,
         "at Thursday&rsquo;s sunrise it is Amavasya", "at Thursday&rsquo;s sunrise it is Pratipada", _SENT),
    ("#1749 navratri-2027: S7 makes the tithi at Wednesday's sunrise Trayodashi", _T,
         "at Wednesday&rsquo;s sunrise is Chaturdashi", "at Wednesday&rsquo;s sunrise is Trayodashi", _SENT),
    ("#1749 navratri-2027: S7 makes the tithi at Friday's sunrise the Pratipada", _T,
         "at Friday&rsquo;s sunrise it is Dwitiya", "at Friday&rsquo;s sunrise it is Pratipada", _SENT),
    ("#1749 navratri-2027: S7 inverts the sunrise rule to the day a tithi ends", _T,
         "belongs to the day on which it is running at sunrise", "belongs to the day on which it ends", _SENT),
    ("#1749 navratri-2027: S7 drops the two-civil-days clause", _T, ", and a tithi can span two civil days.", ".", _SENT),
    ("#1749 navratri-2027: S7 is generalised to every year", _T, "By that rule the tithi at Wednesday&rsquo;s sunrise",
         "By that rule, every year, the tithi at Wednesday&rsquo;s sunrise", _RECK),
    # --- S8 ---------------------------------------------------------------------------------------------------------
    ("#1749 navratri-2027: S8 moves the start to the afternoon", _T, "beginning on Thursday morning, after sunrise",
         "beginning on Thursday afternoon", _SENT),
    ("#1749 navratri-2027: S8 moves the start to Wednesday", _T, "beginning on Thursday morning, after sunrise",
         "beginning on Wednesday morning, after sunrise", _SENT),
    ("#1749 navratri-2027: S8 moves the start before sunrise", _T, "beginning on Thursday morning, after sunrise",
         "beginning on Thursday morning, before sunrise", _SENT),
    ("#1749 navratri-2027: S8 moves the end to after Friday's sunrise", _T, "ending early on Friday morning, before sunrise",
         "ending on Friday, after sunrise", _SENT),
    ("#1749 navratri-2027: S8 moves the end to Saturday", _T, "ending early on Friday morning, before sunrise",
         "ending early on Saturday morning, before sunrise", _SENT),
    ("#1749 navratri-2027: S8 prints the start as a clock time", _T, "beginning on Thursday morning, after sunrise",
         "beginning on Thursday morning at 08:06, after sunrise", _DIG),
    ("#1749 navratri-2027: S8 drops its computed-here disclosure", _T, "These times are computed here, not taken from Drik Panchang; another",
         "Another", _SENT),
    ("#1749 navratri-2027: S8 says the times are taken from Drik Panchang", _T, "computed here, not taken from Drik Panchang;",
         "taken from Drik Panchang;", _SENT),
    ("#1749 navratri-2027: S8 says another almanac may differ by an hour", _T, "may differ by a few minutes.",
         "may differ by an hour.", _BAN),
    # --- S9 ---------------------------------------------------------------------------------------------------------
    ("#1749 navratri-2027: S9 says a sunrise does fall within the Pratipada", _T, "<p>So no sunrise falls within the Pratipada,",
         "<p>So a sunrise falls within the Pratipada,", _SENT),
    ("#1749 navratri-2027: S9 gives the Pratipada to Thursday", _T, "gives it to no day.", "gives it to Thursday.", _SENT),
    ("#1749 navratri-2027: S9 gives the Pratipada to Friday by the sunrise rule", _T, _S9B, _S9B + " The sunrise rule gives Friday.", _RECK),
    ("#1749 navratri-2027: S9 chooses Thursday by a rule of its own", _T, _S9B, "This page chooses Thursday by a rule of its own.", _RECK),
    ("#1749 navratri-2027: S9 brings back the retired 'the reference has no rule' sentence", _T, _S9B,
         "This site&rsquo;s reference has no rule for a tithi that no sunrise reaches, so this page claims none.", _RECK),
    ("#1749 navratri-2027: S9 says what the reference lacks", _T, _S9B, _S9B + " The reference has none.", _RECK),
    ("#1749 navratri-2027: S9's second sentence is removed", _T, " " + _S9B, "", _SENT),
    ("#1749 navratri-2027: S9 is merged into the S8 paragraph", _T, "differ by a few minutes.</p>\n\n<p>So no sunrise",
         "differ by a few minutes. So no sunrise", _SENT),
    ("#1749 navratri-2027: S9 says the Pratipada is running at Friday's sunrise", _T, "<p>So no sunrise falls within the Pratipada,",
         "<p>So the Pratipada is running at Friday&rsquo;s sunrise,", _RECK),
    # --- S10 --------------------------------------------------------------------------------------------------------
    ("#1749 navratri-2027: S10 defines a day as sunrise to the next sunrise", _T, "defines a day as running from sunrise to sunset",
         "defines a day as running from sunrise to the next sunrise", _SENT),
    ("#1749 navratri-2027: S10 brings back the retired 'running through Thursday' wording", _T, "The Pratipada begins within Thursday&rsquo;s daytime",
         "The Pratipada is running through Thursday&rsquo;s daytime", _RECK),
    ("#1749 navratri-2027: S10 makes Friday the only day touched", _T, "so Thursday is the only day whose daytime it touches",
         "so Friday is the only day whose daytime it touches", _SENT),
    ("#1749 navratri-2027: S10 says the Pratipada has ended before Friday's sunset", _T, "has ended before Friday&rsquo;s sunrise, so Thursday",
         "has ended before Friday&rsquo;s sunset, so Thursday", _SENT),
    ("#1749 navratri-2027: S10 asserts the rule Drik Panchang applies", _T, _S10C,
         "Drik Panchang applies the sunrise rule.", _RECK),
    ("#1749 navratri-2027: S10's Drik sentence is removed", _T, " " + _S10C, "", _SENT),
    # --- S11 --------------------------------------------------------------------------------------------------------
    ("#1749 navratri-2027: S11 says the calendar follows the purnimanta month", _T, "follows the amanta month, which opens at the new moon",
         "follows the purnimanta month, which opens at the new moon", _SENT),
    ("#1749 navratri-2027: S11 says the day differs under the two counts", _T, "is the same day under either",
         "is a different day under the other", _SENT),
    ("#1749 navratri-2027: S11 drops the count the page follows", _T, "; this page follows the amanta count.", ".", _SENT),
    ("#1749 navratri-2027: S11 is given a reason", _T, "this page follows the amanta count.</p>",
         "this page follows the amanta count because the fortnight is the same.</p>", _RECK),
    ("#1749 navratri-2027: S11 names a school", _T, "Some books count the month the other way", "Some smarta books count the month the other way", _CNT),
    ("#1749 navratri-2027: S11 names another month", _T, "so Ashwina Shukla Pratipada is the same day", "so Bhadrapada Shukla Pratipada is the same day", _CNT),
    # --- S12 --------------------------------------------------------------------------------------------------------
    ("#1749 navratri-2027: S12 is given a date for Dussehra", _T, "and Dussehra comes after it;", "and Dussehra comes after it, on 9 October;", _DIG),
    ("#1749 navratri-2027: S12 links Dussehra", _T, "and Dussehra comes after it", "and <a href=\"/learn/dussehra-2027/\">Dussehra</a> comes after it", _LINKS),
    ("#1749 navratri-2027: S12 names the Ganga", _T, "and Dussehra comes after it", "and Ganga Dussehra comes after it", _BAN),
    ("#1749 navratri-2027: S12 names Navami", _T, "and Dussehra comes after it", "and Maha Navami and Dussehra come after it", _BAN),
    ("#1749 navratri-2027: S12 names Ashtami", _T, "<a href=\"/learn/mahalaya-amavasya-2027/\">Mahalaya Amavasya</a> comes before this day,", "<a href=\"/learn/mahalaya-amavasya-2027/\">Mahalaya Amavasya</a> and Ashtami come before this day,", _BAN),
    ("#1749 navratri-2027: S12 names Mahalaya twice", _T, "<a href=\"/learn/mahalaya-amavasya-2027/\">Mahalaya Amavasya</a> comes before", "<a href=\"/learn/mahalaya-amavasya-2027/\">Mahalaya Amavasya</a>, the Mahalaya, comes before", _CNT),
    ("#1749 navratri-2027: S12 puts Mahalaya at dawn", _T, "<a href=\"/learn/mahalaya-amavasya-2027/\">Mahalaya Amavasya</a> comes before this day,", "<a href=\"/learn/mahalaya-amavasya-2027/\">Mahalaya Amavasya</a> comes before this day, at dawn,", _BAN),
    ("#1749 navratri-2027: S12 says it gives the date of either", _T, "this page gives no date for either.", "this page gives the date of either.", _SENT),
    ("#1749 navratri-2027: S12 is removed", _T, _S12_P, "", _SENT),
    # --- banned content injected into the closing callout ---------------------------------------------------------
    ("#1749 navratri-2027: a Ghatasthapana time is printed", _T, *_add("The Ghatasthapana muhurat is at 06:13.", _BAN)),
    ("#1749 navratri-2027: Ghatasthapana is named", _T, *_add("It is the day of Ghatasthapana.", _BAN)),
    ("#1749 navratri-2027: the nine nights and Durga are named", _T, *_add("The nine nights honour Durga.", _BAN)),
    ("#1749 navratri-2027: the Goddess is named", _T, *_add("The Goddess is invoked.", _BAN)),
    ("#1749 navratri-2027: a kalash is printed", _T, *_add("A kalash is placed.", _BAN)),
    ("#1749 navratri-2027: barley sown is printed", _T, *_add("Barley is sown.", _BAN)),
    ("#1749 navratri-2027: a fast is printed", _T, *_add("A fast is kept.", _BAN)),
    ("#1749 navratri-2027: garba and dandiya are printed", _T, *_add("Garba and dandiya follow.", _BAN)),
    ("#1749 navratri-2027: kanya pujan is printed", _T, *_add("Kanya pujan ends it.", _BAN)),
    ("#1749 navratri-2027: Rama and Ravana are printed", _T, *_add("Rama defeats Ravana.", _BAN)),
    ("#1749 navratri-2027: Mahishasura is printed", _T, *_add("Mahishasura is slain.", _BAN)),
    ("#1749 navratri-2027: the Saptashati is printed", _T, *_add("The Saptashati is recited.", _BAN)),
    ("#1749 navratri-2027: Sharad is printed", _T, *_add("This is Sharad Navratri.", _BAN)),
    ("#1749 navratri-2027: Chaitra is printed", _T, *_add("The other Navratri is in Chaitra.", _BAN)),
    ("#1749 navratri-2027: Ashtami and a second date are printed", _T, *_add("Ashtami is on 7 October.", _BAN)),
    ("#1749 navratri-2027: a second date is printed", _T, *_add("The Pratipada ends on 1 October.", _DIG)),
    ("#1749 navratri-2027: another year is printed", _T, *_add("In 2026 it is on 11 October.", _DIG)),
    ("#1749 navratri-2027: auspicious is printed", _T, *_add("It is an auspicious day.", _BAN)),
    ("#1749 navratri-2027: a Pratipada-at-sunrise sentence is printed", _T, *_add("The Pratipada is running at sunrise on Friday.", _RECK)),
    ("#1749 navratri-2027: a sunrise-rule-gives sentence is printed", _T, *_add("So the sunrise rule gives Thursday.", _RECK)),
    ("#1749 navratri-2027: 'every year' is printed", _T, *_add("It is the same every year.", _BAN)),
    # --- the closing callout's disclosures dropped -----------------------------------------------------------------
    ("#1749 navratri-2027: the closing callout drops the no-story disclosure", _T, _STORY + " ", "", _SENT),
    ("#1749 navratri-2027: the closing callout drops the hours-of-Thursday disclosure", _T, " It does not say which hours of Thursday suit any rite.", "", _SENT),
    ("#1749 navratri-2027: the closing callout drops the own-computation disclosure", _T,
         " The Pratipada start and end are this site&rsquo;s own computation, given in words, and the page carries 2027 only.", "", _SENT),
    ("#1749 navratri-2027: the closing callout drops the no-sourced-statement sentence", _T,
         " This site has no sourced statement of any of these, and a time that differs by city is better read from a local panchang than from a general page.",
         "", _SENT),
    ("#1749 navratri-2027: the closing callout stops saying the date is Drik's", _T, " The date is Drik Panchang&rsquo;s for New Delhi.", "", _SENT),
    ("#1749 navratri-2027: the closing callout drops its festivals link", _T, _CLOSE_END, "see the festivals page.</p>", _LINKS),
    ("#1749 navratri-2027: the closing callout gains an outbound learn link", _T, _CLOSE_END,
         "see the <a href=\"/festivals\">festivals page</a>. Read <a href=\"/learn/diwali-2027/\">Diwali 2027</a>.</p>", _LINKS),
    ("#1749 navratri-2027: the closing callout gains an external link", _T, _CLOSE_END,
         "see the <a href=\"/festivals\">festivals page</a> or <a href=\"https://www.drikpanchang.com/\">Drik</a>.</p>", _LINKS),
    # --- the registry entry -----------------------------------------------------------------------------------------
    ("#1749 navratri-2027: the registry entry's FAQ 1 moves the date to 29 September", _R,
         "Navratri 2027 begins on Thursday, 30 September 2027, as listed by Drik Panchang for New Delhi",
         "Navratri 2027 begins on Wednesday, 29 September 2027, as listed by Drik Panchang for New Delhi", _FAQ),
    ("#1749 navratri-2027: the registry entry's FAQ 1 restores the false Drik-prints-Shukla clause", _R, _FAQ1_NEW,
         "against Ashwina, Shukla Pratipada.", _RECK),
    ("#1749 navratri-2027: the registry entry's FAQ 1 attributes the definition to Drik", _R, "As this page defines it, Navratri begins",
         "Drik Panchang prints that Navratri begins", _FAQ),
    ("#1749 navratri-2027: the registry entry's FAQ 1 moves the Pratipada's end to Saturday", _R, "into early Friday morning. As this page",
         "into early Saturday morning. As this page", _FAQ),
    ("#1749 navratri-2027: the registry entry's FAQ 1 pastes the registry note", _R, _FAQ1_NEW,
         _FAQ1_NEW + " Nine nights of Devi worship — each night honours one form of the Goddess.", _HYG),
    ("#1749 navratri-2027: the registry entry's FAQ 2 moves the start to the afternoon", _R,
         "the Pratipada begins on Thursday morning, after sunrise, and ends", "the Pratipada begins on Thursday afternoon, and ends", _WIN),
    ("#1749 navratri-2027: the registry entry's FAQ 2 moves the end to after sunrise", _R,
         "and ends early on Friday morning, before sunrise (computed here", "and ends on Friday, after sunrise (computed here", _WIN),
    ("#1749 navratri-2027: the registry entry's FAQ 2 makes the Thursday sunrise tithi the Pratipada", _R,
         "the tithi at Thursday's sunrise is Amavasya and at Friday's it is Dwitiya", "the tithi at Thursday's sunrise is Pratipada and at Friday's it is Dwitiya", _FAQ),
    ("#1749 navratri-2027: the registry entry's FAQ 2 brings back the retired overstatement", _R, _R_FAQ2,
         "This site's reference has no rule for a tithi that no sunrise reaches, so this page claims none.", _FAQ),
    ("#1749 navratri-2027: the registry entry's FAQ 2 asserts the rule Drik Panchang applies", _R, "Pratipada touches. It does not say what rule Drik Panchang applies.",
         "Pratipada touches. Drik Panchang applies the sunrise rule.", _FAQ),
    ("#1749 navratri-2027: the registry entry's FAQ 3 tells the story", _R, "and tells no story of it, because", "and tells the story of it, because", _FAQ),
    ("#1749 navratri-2027: the registry entry's FAQ 3 question changes", _R, "\"q\": \"What does this page not give?\",\n                \"a\": \"It gives no clock time and no time window for any rite, says nothing of what the day is good for or what keeping it achieves, and tells no story",
         "\"q\": \"What does this page leave out?\",\n                \"a\": \"It gives no clock time and no time window for any rite, says nothing of what the day is good for or what keeping it achieves, and tells no story", _FAQ),
    ("#1749 navratri-2027: the registry entry's SEO description moves the date", _R,
         "seo_description=\"Navratri 2027 begins on Thursday, 30 September (Drik", "seo_description=\"Navratri 2027 begins on Thursday, 29 September (Drik", _HYG),
    ("#1749 navratri-2027: the registry entry's SEO title moves the date", _R, "seo_title=\"Navratri 2027: Date, 30 September\",",
         "seo_title=\"Navratri 2027: Date, 1 October\",", _HYG),
    ("#1749 navratri-2027: the registry entry's title claims the sunrise rule gives the date", _R,
         "title=\"Navratri 2027: Date, and Why the Sunrise Rule Cannot Give It\",", "title=\"Navratri 2027: Date, by the Sunrise Rule\",", _HYG),
    ("#1749 navratri-2027: the registry entry's summary gains a rite time", _R, "the sunrise rule does not give it, with no clock time and no window for any rite.",
         "the sunrise rule does not give it, with the rite at 06:30 IST.", _HYG),
    ("#1749 navratri-2027: the registry entry's related slugs lose Diwali", _R,
         "hero_image=\"/static/learn/navratri-2027/hero.svg\",\n        read_time=\"3 min\",\n        last_updated=\"2026-12\",\n        related=(\"diwali-2027\", \"ganesh-chaturthi-2027\", \"vivah-muhurat-2027\", \"dussehra-2027\"),",
         "hero_image=\"/static/learn/navratri-2027/hero.svg\",\n        read_time=\"3 min\",\n        last_updated=\"2026-12\",\n        related=(\"ganesh-chaturthi-2027\", \"vivah-muhurat-2027\", \"dussehra-2027\"),", _HYG),
    ("#1749 navratri-2027: the registry entry's related slugs gain its own slug", _R,
         "hero_image=\"/static/learn/navratri-2027/hero.svg\",\n        read_time=\"3 min\",\n        last_updated=\"2026-12\",\n        related=(\"diwali-2027\", \"ganesh-chaturthi-2027\", \"vivah-muhurat-2027\", \"dussehra-2027\"),",
         "hero_image=\"/static/learn/navratri-2027/hero.svg\",\n        read_time=\"3 min\",\n        last_updated=\"2026-12\",\n        related=(\"diwali-2027\", \"ganesh-chaturthi-2027\", \"vivah-muhurat-2027\", \"dussehra-2027\", \"navratri-2027\"),", _HYG),
    ("#1749 navratri-2027: the registry entry's hero path changes", _R, "hero_image=\"/static/learn/navratri-2027/hero.svg\",",
         "hero_image=\"/static/learn/navratri-2026/hero.svg\",", _HYG),
    ("#1749 navratri-2027: the registry entry opens the LLM path with a summary", _R,
         "        llm_summary=\"\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"dussehra-2027\"",
         "        llm_summary=\"Keypoints:\\n• Navratri 2027\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n"
         "        slug=\"dussehra-2027\"", _HYG),
    # --- the Diwali 2027 host ---------------------------------------------------------------------------------------
    ("#1749 navratri-2027: the inbound sentence on the Diwali 2027 page is removed", _DT, " " + _HOST_SENT, "", _HOST),
    ("#1749 navratri-2027: the inbound sentence is given a date", _DT, "Navratri 2027</a>.</p>", "Navratri 2027</a> for 30 September.</p>", _HOST),
    ("#1749 navratri-2027: the inbound sentence is given a reason", _DT, "For the first tithi of Ashwina&rsquo;s bright fortnight, read",
         "Because it is the same month, for the first tithi of Ashwina&rsquo;s bright fortnight, read", _HOST),
    ("#1749 navratri-2027: the inbound sentence claims the same month opens", _DT, "For the first tithi of Ashwina&rsquo;s bright fortnight, read",
         "For the first tithi of the month this one opens, read", _HOST),
    ("#1749 navratri-2027: the inbound link points at another festival page", _DT, "<a href=\"/learn/navratri-2027/\">",
         "<a href=\"/learn/ganesh-chaturthi-2027/\">", _HOST),
    ("#1749 navratri-2027: the inbound sentence is no longer the last of the closing paragraph", _DT, "<a href=\"/learn/navratri-2027/\">Navratri 2027</a>.</p>",
         "<a href=\"/learn/navratri-2027/\">Navratri 2027</a>. See the festivals page.</p>", _HOST),
    ("#1749 navratri-2027: the Diwali page's lastmod is not bumped", _DT, "{# lastmod: 2026-12-26 #}", "{# lastmod: 2026-12-14 #}", _HOST),
    # --- the corpus and the reference lines the page rests on -------------------------------------------------------
    ("#1749 navratri-2027: the corpus gains a source for the festival", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> Navratri begins on Ashwina Shukla Pratipada.\n> \"Look at the sunrise to determine a Tithi.", _CORP),
    ("#1749 navratri-2027: the corpus sunrise-rule line changes", _K, "> \"Look at the sunrise to determine a Tithi.",
         "> \"Look at the moonrise to determine a Tithi.", _RECK),
    ("#1749 navratri-2027: the corpus day definition changes", _K, "> \"A day starts at the time of sunrise and ends at the time of sunset.",
         "> \"A day starts at the time of sunrise and ends at the time of next sunrise.", _RECK),
    # --- the hero ----------------------------------------------------------------------------------------------------
    ("#1749 navratri-2027: the hero gains a circle", _H, _HERO_BAR, _HERO_BAR + "\n  <circle cx=\"160\" cy=\"160\" r=\"20\" fill=\"#C8A44D\"/>", _HERO),
    ("#1749 navratri-2027: the hero gains a text element", _H, _HERO_BAR, _HERO_BAR + "\n  <text x=\"160\" y=\"300\">Navratri</text>", _HERO),
    ("#1749 navratri-2027: the hero loses a tick", _H, _HERO_TICK, "", _HERO),
    ("#1749 navratri-2027: the hero's second tick is not vertical", _H, "M230 70L230 250", "M230 70L240 250", _HERO),
    ("#1749 navratri-2027: the hero's bar touches the left tick", _H, "<rect x=\"122\" y=\"150\"", "<rect x=\"86\" y=\"150\"", _HERO),
    ("#1749 navratri-2027: the hero's bar is a square", _H, "width=\"76\" height=\"20\"", "width=\"20\" height=\"20\"", _HERO),
    ("#1749 navratri-2027: the hero's ticks are no longer gold", _H, "stroke=\"#C8A44D\" stroke-width=\"4\"", "stroke=\"#9E2B25\" stroke-width=\"4\"", _HERO),
    ("#1749 navratri-2027: the hero's bar is gold, not dark", _H, "fill=\"#140F1C\"/>", "fill=\"#C8A44D\"/>", _HERO),
    ("#1749 navratri-2027: the hero's ticks are thick", _H, "stroke-width=\"4\" stroke-linecap", "stroke-width=\"14\" stroke-linecap", _HERO),
    ("#1749 navratri-2027: the hero's header no longer says it states no date, time or verdict", _H, "Purely illustrative: it states no date, time or verdict.",
         "Purely illustrative.", _HERO),
    ("#1749 navratri-2027: the hero's title and description ids no longer match", _H, "<title id=\"title-nv27\">", "<title id=\"title-nv26\">", _HERO),
]
