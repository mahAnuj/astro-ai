"""#1749 (slice 19): /learn/pongal-2027/ -- one date and one source, the Sun's entry into Makara against Chennai's sunset
and sunrise, the sunrise-to-sunset definition of a night, two disclosed unsourced sentences (the Tamil reckoning and the
four days by name), one Makar Sankranti listing sentence and nothing else.

Each row breaks one claim the page or its registry entry makes (the date moved or its weekday or source dropped, a second
source or Makar Sankranti put on the date line, the Drik-only sentence removed, the entry's weekday or clock time changed,
the Chennai sunset or sunrise changed to the plan's superseded disc-centre figures or to another city, "about three hours"
changed, S4 removed or merged or turned into a day, S5 removed or merged or duplicated or given as sourced or generalised to
every year, S6 removed or merged or given a gloss or a month-day or a different weekday run, S7 removed or given an identity
word, a proverb, pot, kolam, Surya, cattle, Pongalo, jaggery, rice, "first day of Thai", punya kala, Uttarayana, auspicious
or muhurat clause, a clock time for a rite, a second date, a second year, the registry copy pasted onto the page, an outbound
link added or removed, the registry entry's copy and SEO and related slugs and FAQ, the LLM path, the inbound sentence on
the Makar Sankranti 2027 page removed or given a date or pointed elsewhere, the festival registry row's date and rule and
other years, the hero) and names the test in tests/test_pongal_2027_claims.py that must go red. Written with the page so the
gate is proven able to fail, not assumed.

This entry was the last Article when it landed, so its LLM-path row anchored on `def all_articles`; the Navratri 2027
entry now follows it and owns that anchor, so this row ends at that slug instead (the Krishna Janmashtami 2027 file's row
ends at this slug, the same hand-over slice 18 made from the Nag Panchami 2027 file). The festival_registry.py rows
only mutate the sandbox copy; the slice does not edit that file (#1764). The article count (98 when this slice landed) in
tests/test_learn_inbound_links.py and the og card are pinned by test files the harness does not mutate.
No date-gate source was added for this page (one date, the registry's), so there is no date-gate row here. The Chennai
times the rows move are the SITE'S function (18:01 / 06:35), not the plan's disc-centre 18:00 / 06:36, which is itself a row."""

_T = "src/astro_ai/templates/learn/pongal-2027.html"
_MT = "src/astro_ai/templates/learn/makar-sankranti-2027.html"
_R = "src/astro_ai/learn_registry.py"
_FR = "src/astro_ai/festival_registry.py"
_H = "src/astro_ai/static/learn/pongal-2027/hero.svg"

_ROW = "test_pg_registry_row_the_weekdays_the_ingress_and_the_chennai_times_are_the_functions_output"
_SENT = "test_pg_page_states_each_sentence_once_and_the_standalone_ones_stand_alone"
_DIG = "test_pg_only_15_january_and_2027_and_the_three_clock_times_are_printed"
_CNT = "test_pg_the_names_the_unsourced_words_and_the_one_next_day_are_counted"
_BAN = "test_pg_banned_words_are_absent_in_the_rendered_body_the_template_and_the_registry_entry"
_HYG = "test_pg_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent"
_HOST = "test_pg_makar_sankranti_page_links_to_this_one_and_the_edge_reaches_the_sitemap_and_index"
_CARD = "test_pg_the_festivals_card_links_here_and_the_year_blind_shadow_is_pinned"
_HERO = "test_pg_the_hero_is_abstract_four_ticks_and_one_gold_second"
_LINKS = "test_pg_body_links_exactly_the_hub_the_panchang_and_makar_sankranti_and_nothing_electional"

_S1_DATE = "<strong>Friday, 15 January 2027 (Drik Panchang, New Delhi)</strong>.</p>"
_S1B_P = ("<p>Drik Panchang is the only almanac this page has read for the date, and it gives the date for New Delhi."
          "</p>\n\n")
_S3 = ("Thursday&rsquo;s sunset in Chennai is about 18:01 IST, so the entry is about three hours after it; "
       "Friday&rsquo;s sunrise in Chennai is about 06:35 IST.")
_S4_P = ("<p>This site&rsquo;s reference defines a day as running from sunrise to sunset and a night as running from "
         "sunset to the next sunrise; the entry is therefore in the night that ends at Friday&rsquo;s sunrise.</p>\n\n")
_S5_P = ("<p>Tamil almanacs are reported to count a Sun entry into Makara after sunset as starting the new month the "
         "next day; this site&rsquo;s corpus has no statement of that rule, so it is given here as an almanac convention "
         "and not as a sourced rule, and it is applied to 2027 only.</p>\n\n")
_S6_P = ("<p>The festival is kept over four days, called Bhogi, Thai Pongal, Mattu Pongal and Kaanum Pongal, which fall "
         "on Thursday, Friday, Saturday and Sunday in 2027; this site&rsquo;s corpus has no statement of the four days or "
         "their order, and no meaning, rite or custom is given here.</p>\n\n")
_S7_P = ("<p>This site lists Makar Sankranti on the same Friday; the ingress and that listing are read on the "
         "<a href=\"/learn/makar-sankranti-2027/\">Makar Sankranti 2027</a> page.</p>\n\n")
_STORY = "It tells no story of the day."
_NEXT_H2 = "<h2>The four days</h2>"
_MS_IN = ("<p>For the four Tamil days and the Tamil sunset reckoning, read <a href=\"/learn/pongal-2027/\">Pongal "
          "2027</a>.</p>\n\n")
_REG_DATES = ("dates={2026: \"2026-01-14\", 2027: \"2027-01-15\", 2028: \"2028-01-15\"},\n"
              "        rule=\"solar — first day of Thai,")
_REG_FAQ1 = "\"a\": \"Thai Pongal 2027 is on Friday, 15 January 2027 (Drik Panchang, New Delhi).\","
_REG_SEO = ("seo_description=\"Thai Pongal 2027 is on Friday, 15 January (Drik Panchang, New Delhi). The Sun's entry, the "
            "Tamil sunset reckoning and the four days.\",")
_REG_Q2 = "Thursday's sunset in Chennai is about 18:01 IST, so the entry is about three hours after it; Friday's sunrise in Chennai is about 06:35 IST."
_REG_ONLY = "and it is applied to 2027 only.\","
_REG_TAIL = "and the page carries 2027 only.\","
_HERO_RIM = "  <circle cx=\"160\" cy=\"160\" r=\"94\" fill=\"none\" stroke=\"#C8A44D\" stroke-width=\"2\" opacity=\"0.8\"/>\n"
_HERO_GOLD = ("<path d=\"M264 160L292 160\" fill=\"none\" stroke=\"#C8A44D\" stroke-width=\"4\" "
              "stroke-linecap=\"round\"/>")


MUTATIONS = [
    ("#1749 pongal-2027: the In-short sentence moves the date to 14 January", _T, _S1_DATE,
         _S1_DATE.replace("15 January", "14 January"), _SENT),
    ("#1749 pongal-2027: the In-short sentence moves the date to 16 January", _T, _S1_DATE,
         _S1_DATE.replace("15 January", "16 January"), _SENT),
    ("#1749 pongal-2027: the In-short sentence changes only the weekday", _T, _S1_DATE,
         _S1_DATE.replace("Friday,", "Thursday,"), _SENT),
    ("#1749 pongal-2027: the In-short sentence drops the city from the source", _T, _S1_DATE,
         _S1_DATE.replace("Drik Panchang, New Delhi", "Drik Panchang"), _SENT),
    ("#1749 pongal-2027: the In-short sentence drops the source", _T, _S1_DATE,
         _S1_DATE.replace(" (Drik Panchang, New Delhi)", ""), _SENT),
    ("#1749 pongal-2027: the date line names Makar Sankranti as a second source", _T, _S1_DATE,
         _S1_DATE.replace("New Delhi)</strong>.", "New Delhi)</strong>, as Makar Sankranti."), _SENT),
    ("#1749 pongal-2027: the date line gains a second almanac", _T, _S1_DATE,
         _S1_DATE.replace("Drik Panchang, New Delhi", "Drik Panchang, New Delhi; Prokerala"), _SENT),
    ("#1749 pongal-2027: the date line respells Pongal", _T, "<p>Thai Pongal 2027 is on <strong>", "<p>Thai Pongol 2027 is on <strong>", _SENT),
    ("#1749 pongal-2027: the Drik-only sentence is removed", _T, _S1B_P, "", _SENT),
    ("#1749 pongal-2027: the Drik-only sentence claims another almanac", _T, "is the only almanac this page has read",
         "is one of the almanacs this page has read", _SENT),
    ("#1749 pongal-2027: the festival registry row's date moves to 16 January", _FR, _REG_DATES,
         _REG_DATES.replace("2027-01-15", "2027-01-16"), _ROW),
    ("#1749 pongal-2027: the festival registry row's rule is no longer solar", _FR, _REG_DATES,
         _REG_DATES.replace("solar — first day", "lunar — first day"), _ROW),
    ("#1749 pongal-2027: the festival registry row's 2026 date moves (the year-blind shadow is pinned)", _FR, _REG_DATES,
         _REG_DATES.replace("2026-01-14", "2026-01-15"), _CARD),
    ("#1749 pongal-2027: the festival registry row's 2028 date moves", _FR, _REG_DATES,
         _REG_DATES.replace("2028-01-15", "2028-01-16"), _CARD),
    ("#1749 pongal-2027: the festival registry row's slug no longer matches the article", _FR,
         "        slug=\"pongal\",\n        name_en=\"Pongal (Thai Pongal)\",",
         "        slug=\"thai-pongal\",\n        name_en=\"Pongal (Thai Pongal)\",", _CARD),
    ("#1749 pongal-2027: S2 moves the entry to Friday evening", _T, "Makara at about 21:10 IST on Thursday evening.",
         "Makara at about 21:10 IST on Friday evening.", _SENT),
    ("#1749 pongal-2027: S2 moves the entry to 21:11", _T, "about 21:10 IST on Thursday evening", "about 21:11 IST on Thursday evening", _SENT),
    ("#1749 pongal-2027: S2 moves the entry to 22:10", _T, "about 21:10 IST on Thursday evening", "about 22:10 IST on Thursday evening", _SENT),
    ("#1749 pongal-2027: S2 prints the entry's seconds", _T, "about 21:10 IST on Thursday evening", "at 21:10:25 IST on Thursday evening", _DIG),
    ("#1749 pongal-2027: S2 says Capricorn for Makara", _T, "into Makara at about 21:10", "into Capricorn at about 21:10", _SENT),
    ("#1749 pongal-2027: S3 prints the plan's disc-centre sunset 18:00", _T, "sunset in Chennai is about 18:01 IST",
         "sunset in Chennai is about 18:00 IST", _SENT),
    ("#1749 pongal-2027: S3 prints the disc-centre sunset 17:59", _T, "sunset in Chennai is about 18:01 IST",
         "sunset in Chennai is about 17:59 IST", _DIG),
    ("#1749 pongal-2027: S3 prints the plan's disc-centre sunrise 06:36", _T, "sunrise in Chennai is about 06:35 IST",
         "sunrise in Chennai is about 06:36 IST", _SENT),
    ("#1749 pongal-2027: S3 moves the sunrise to Saturday", _T, "Friday&rsquo;s sunrise in Chennai is about 06:35",
         "Saturday&rsquo;s sunrise in Chennai is about 06:35", _SENT),
    ("#1749 pongal-2027: S3 says two hours after sunset", _T, "about three hours after it", "about two hours after it", _SENT),
    ("#1749 pongal-2027: S3 says Delhi for the sunset city", _T, "Thursday&rsquo;s sunset in Chennai", "Thursday&rsquo;s sunset in Delhi", _SENT),
    ("#1749 pongal-2027: S3 is removed from its paragraph", _T, " " + _S3, "", _SENT),
    ("#1749 pongal-2027: S3 gains a seconds figure", _T, "about 06:35 IST.</p>", "about 06:35:52 IST.</p>", _DIG),
    ("#1749 pongal-2027: S3 is given a rite time", _T, "about 06:35 IST.</p>", "about 06:35 IST; the rite is at 07:30 IST.</p>", _DIG),
    ("#1749 pongal-2027: S4, the night-definition sentence, is removed", _T, _S4_P, "", _SENT),
    ("#1749 pongal-2027: S4 is merged into the S3 paragraph", _T, "about 06:35 IST.</p>\n\n<p>This site&rsquo;s reference",
         "about 06:35 IST. This site&rsquo;s reference", _SENT),
    ("#1749 pongal-2027: S4 says the entry is in the day", _T, "the entry is therefore in the night that ends at Friday&rsquo;s sunrise",
         "the entry is therefore in the day that ends at Friday&rsquo;s sunset", _SENT),
    ("#1749 pongal-2027: S4 says the night ends at Saturday's sunrise", _T, "night that ends at Friday&rsquo;s sunrise",
         "night that ends at Saturday&rsquo;s sunrise", _SENT),
    ("#1749 pongal-2027: S4 swaps the definitions of day and night", _T, "defines a day as running from sunrise to sunset and a night as "
         "running from sunset to the next sunrise", "defines a day as running from sunset to the next sunrise and a night "
         "as running from sunrise to sunset", _SENT),
    ("#1749 pongal-2027: S5, the Tamil reckoning, is removed", _T, _S5_P, "", _SENT),
    ("#1749 pongal-2027: S5 is merged into the S4 paragraph", _T, "sunrise.</p>\n\n<h2>The Tamil reckoning</h2>\n\n<p>Tamil almanacs",
         "sunrise. Tamil almanacs", _SENT),
    ("#1749 pongal-2027: S5 is duplicated", _T, _S5_P, _S5_P + _S5_P, _SENT),
    ("#1749 pongal-2027: S5 is given as a sourced rule", _T, "and not as a sourced rule", "as a sourced rule", _SENT),
    ("#1749 pongal-2027: S5 drops its disclosure that the corpus has no such statement", _T,
         "this site&rsquo;s corpus has no statement of that rule, so it is given here as", "it is given here as", _SENT),
    ("#1749 pongal-2027: S5 is generalised to every year", _T, "and it is applied to 2027 only.</p>",
         "and it is applied to every year.</p>", _SENT),
    ("#1749 pongal-2027: S5 says the Tamil rule begins the month the same day", _T, "starting the new month the next day",
         "starting the new month the same day", _SENT),
    ("#1749 pongal-2027: S5 names the rule as a rule of the Tamil month Thai", _T, "starting the new month the next day",
         "starting the Tamil month of Thai the next day", _BAN),
    ("#1749 pongal-2027: S6, the four days, is removed", _T, _S6_P, "", _SENT),
    ("#1749 pongal-2027: S6 is merged into the S5 paragraph", _T, "applied to 2027 only.</p>\n\n<h2>The four days</h2>\n\n<p>The festival",
         "applied to 2027 only. The festival", _SENT),
    ("#1749 pongal-2027: S6 gains a gloss on Bhogi", _T, "called Bhogi, Thai Pongal", "called Bhogi (the day of discarding), Thai Pongal", _SENT),
    ("#1749 pongal-2027: S6 gains a gloss on Mattu Pongal", _T, "Mattu Pongal and", "Mattu Pongal (the day of the cattle) and", _BAN),
    ("#1749 pongal-2027: S6 gives Bhogi a month-day", _T, "called Bhogi, Thai Pongal", "called Bhogi (14 January), Thai Pongal", _DIG),
    ("#1749 pongal-2027: S6 shifts the four weekdays one earlier", _T, "on Thursday, Friday, Saturday and Sunday in 2027",
         "on Wednesday, Thursday, Friday and Saturday in 2027", _SENT),
    ("#1749 pongal-2027: S6 reverses the order of the days", _T, "called Bhogi, Thai Pongal, Mattu Pongal and Kaanum Pongal",
         "called Kaanum Pongal, Mattu Pongal, Thai Pongal and Bhogi", _SENT),
    ("#1749 pongal-2027: S6 drops its disclosure that the corpus has no statement", _T,
         "this site&rsquo;s corpus has no statement of the four days or their order, and no meaning",
         "and no meaning", _SENT),
    ("#1749 pongal-2027: S6 calls the festival five days", _T, "kept over four days", "kept over five days", _SENT),
    ("#1749 pongal-2027: S7, the Makar Sankranti listing, is removed", _T, _S7_P, "", _SENT),
    ("#1749 pongal-2027: S7 says the two are the same instant", _T, "on the same Friday; the ingress", "at the same instant; the ingress", _BAN),
    ("#1749 pongal-2027: S7 says the two are one event", _T, "on the same Friday;", "on the same Friday as one event;", _BAN),
    ("#1749 pongal-2027: S7 is given a reason", _T, "on the same Friday; the ingress", "on the same Friday because the ingress", _SENT),
    ("#1749 pongal-2027: S7 moves to Saturday", _T, "Makar Sankranti on the same Friday;", "Makar Sankranti on the same Saturday;", _SENT),
    ("#1749 pongal-2027: S7 drops its link", _T, "<a href=\"/learn/makar-sankranti-2027/\">Makar Sankranti 2027</a>", "Makar Sankranti 2027",
         _LINKS),
    ("#1749 pongal-2027: S7's link points at the 2026 Makar Sankranti article", _T, "href=\"/learn/makar-sankranti-2027/\"",
         "href=\"/learn/makar-sankranti-2026/\"", _LINKS),
    ("#1749 pongal-2027: the page links an electional article", _T, "see the <a href=\"/festivals\">festivals page</a>.",
         "see the <a href=\"/festivals\">festivals page</a> and <a href=\"/learn/vivah-muhurat-2027/\">weddings</a>.", _LINKS),
    ("#1749 pongal-2027: the festivals link is removed", _T, "see the <a href=\"/festivals\">festivals page</a>.",
         "see the festivals page.", _LINKS),
    ("#1749 pongal-2027: the Panchang link is removed from the tip", _T, "<a href=\"/panchang\">Open the Panchang</a>",
         "Open the Panchang", _LINKS),
    ("#1749 pongal-2027: the page links an external source", _T, "see the <a href=\"/festivals\">festivals page</a>.",
         "see the <a href=\"/festivals\">festivals page</a> or <a href=\"https://www.drikpanchang.com/\">Drik</a>.", _LINKS),
    ("#1749 pongal-2027: a proverb is printed", _T, _STORY, _STORY + " A Tamil proverb says a way opens.", _BAN),
    ("#1749 pongal-2027: a clay pot is printed", _T, _STORY, _STORY + " Rice is cooked in a clay pot.", _BAN),
    ("#1749 pongal-2027: a kolam is printed", _T, _STORY, _STORY + " A kolam is drawn.", _BAN),
    ("#1749 pongal-2027: Surya is printed", _T, _STORY, _STORY + " The first serving is offered to Surya.", _BAN),
    ("#1749 pongal-2027: cattle are printed", _T, _STORY, _STORY + " Cattle are honoured on Mattu Pongal.", _BAN),
    ("#1749 pongal-2027: Pongalo is printed", _T, _STORY, _STORY + " The family calls out Pongalo Pongal.", _BAN),
    ("#1749 pongal-2027: jaggery is printed", _T, _STORY, _STORY + " It is cooked with jaggery.", _BAN),
    ("#1749 pongal-2027: harvest is printed", _T, _STORY, _STORY + " It is a harvest festival.", _BAN),
    ("#1749 pongal-2027: Thai is given as a month", _T, _STORY, _STORY + " Thai Pongal is the first day of Thai.", _BAN),
    ("#1749 pongal-2027: the Tamil month is named", _T, _STORY, _STORY + " It opens the Tamil month.", _BAN),
    ("#1749 pongal-2027: Thai Pongal is declared the same as Makar Sankranti", _T, _STORY,
         _STORY + " Thai Pongal and Makar Sankranti are one solar event.", _BAN),
    ("#1749 pongal-2027: punya kala is printed", _T, _STORY, _STORY + " The punya kala begins at sunrise.", _BAN),
    ("#1749 pongal-2027: Uttarayana is printed", _T, _STORY, _STORY + " Uttarayana begins.", _BAN),
    ("#1749 pongal-2027: auspicious is printed", _T, _STORY, _STORY + " It is an auspicious day.", _BAN),
    ("#1749 pongal-2027: muhurat is printed", _T, _STORY, _STORY + " The muhurat is at sunrise.", _BAN),
    ("#1749 pongal-2027: a remedy is printed", _T, _STORY, _STORY + " It is a remedy for the Sun.", _BAN),
    ("#1749 pongal-2027: a clock time of a rite is printed in the tip", _T, "any date you choose.</p>",
         "any date you choose; the pot boils at 07:30 IST.</p>", _DIG),
    ("#1749 pongal-2027: a second date is printed in the closing callout", _T, "The date is Drik Panchang&rsquo;s for New Delhi.",
         "The date is Drik Panchang&rsquo;s for New Delhi, and Bhogi is 14 January.", _DIG),
    ("#1749 pongal-2027: a second year is printed in the closing callout", _T, "the page carries 2027 only",
         "the page carries 2027 and 2028", _DIG),
    ("#1749 pongal-2027: the closing callout drops its Chennai-is-computed disclosure", _T,
         "The Sun&rsquo;s entry, the sunset and the sunrise are this site&rsquo;s own computation, and ", "", _SENT),
    ("#1749 pongal-2027: the closing callout drops the no-meaning disclosure", _T, "It tells no story of the day. ", "", _SENT),
    ("#1749 pongal-2027: the registry's own note is pasted onto the page", _T, "<h2>Makar Sankranti on the same Friday</h2>",
         "<p>Tamil harvest thanksgiving — new rice is boiled over in the open and offered to the Sun as Uttarayana begins."
         "</p>\n\n<h2>Makar Sankranti on the same Friday</h2>", _HYG),
    ("#1749 pongal-2027: the registry's observance copy is pasted onto the page", _T, "<h2>Makar Sankranti on the same Friday</h2>",
         "<p>Cattle are bathed and garlanded on Mattu Pongal.</p>\n\n<h2>Makar Sankranti on the same Friday</h2>", _HYG),
    ("#1749 pongal-2027: the registry entry's FAQ date moves to 16 January", _R, _REG_FAQ1,
         _REG_FAQ1.replace("15 January", "16 January"), _HYG),
    ("#1749 pongal-2027: the registry entry's SEO description moves the date", _R, _REG_SEO, _REG_SEO.replace("15 January", "16 January"), _HYG),
    ("#1749 pongal-2027: the registry entry's SEO title moves the date", _R, "seo_title=\"Pongal 2027: Thai Pongal Date, 15 January\",",
         "seo_title=\"Pongal 2027: Thai Pongal Date, 14 January\",", _HYG),
    ("#1749 pongal-2027: the registry entry's title gains a Makar Sankranti claim", _R,
         "title=\"Pongal 2027: Date, the Four Tamil Days and the Tamil Sunset Reckoning\",",
         "title=\"Pongal 2027: Date, the Four Tamil Days and Makar Sankranti\",", _HYG),
    ("#1749 pongal-2027: the registry entry's related slugs lose Makar Sankranti", _R,
         "related=(\"makar-sankranti-2027\", \"vivah-muhurat-2027\", \"gochar-2027-planetary-transits\"),",
         "related=(\"vivah-muhurat-2027\", \"gochar-2027-planetary-transits\"),", _HYG),
    ("#1749 pongal-2027: the registry entry's FAQ 2 prints the plan's disc-centre sunset", _R, _REG_Q2,
         _REG_Q2.replace("18:01", "18:00"), _HYG),
    ("#1749 pongal-2027: the registry entry's FAQ 2 prints the plan's disc-centre sunrise", _R, _REG_Q2,
         _REG_Q2.replace("06:35", "06:36"), _HYG),
    ("#1749 pongal-2027: the registry entry's FAQ 2 generalises the Tamil rule", _R, _REG_ONLY,
         "and it is applied to every year.\",", _HYG),
    ("#1749 pongal-2027: the registry entry's FAQ 3 gains a story", _R, _REG_TAIL,
         "and the page carries 2027 only. Rice is cooked in a clay pot.\",", _HYG),
    ("#1749 pongal-2027: the registry entry's summary gains a rite time", _R, "with no clock time for any rite.\",",
         "with the rite at 07:30 IST.\",", _HYG),
    ("#1749 pongal-2027: the registry entry's hero path changes", _R, "hero_image=\"/static/learn/pongal-2027/hero.svg\",",
         "hero_image=\"/static/learn/pongal-2026/hero.svg\",", _HYG),
    ("#1749 pongal-2027: the registry entry's related slugs gain its own slug", _R,
         "related=(\"makar-sankranti-2027\", \"vivah-muhurat-2027\", \"gochar-2027-planetary-transits\"),",
         "related=(\"makar-sankranti-2027\", \"vivah-muhurat-2027\", \"gochar-2027-planetary-transits\", "
         "\"pongal-2027\"),", _HYG),
    ("#1749 pongal-2027: the inbound sentence on the Makar Sankranti 2027 page is removed", _MT, _MS_IN, "", _HOST),
    ("#1749 pongal-2027: the inbound sentence is given a date", _MT, "read <a href=\"/learn/pongal-2027/\">Pongal 2027</a>.",
         "read <a href=\"/learn/pongal-2027/\">Pongal 2027</a> for 15 January.", _HOST),
    ("#1749 pongal-2027: the inbound sentence is given a reason", _MT, "<p>For the four Tamil days and the Tamil sunset reckoning, read",
         "<p>Because it is the same day, for the four Tamil days and the Tamil sunset reckoning, read", _HOST),
    ("#1749 pongal-2027: the inbound link points at another festival page", _MT, "<a href=\"/learn/pongal-2027/\">",
         "<a href=\"/learn/vasant-panchami-2027/\">", _HOST),
    ("#1749 pongal-2027: the hero gains a sun", _H, _HERO_RIM, _HERO_RIM + "  <circle cx=\"160\" cy=\"160\" r=\"20\" id=\"sun\"/>\n", _HERO),
    ("#1749 pongal-2027: the hero loses a tick", _H, "    <path d=\"M160 56L160 44\"/>\n", "", _HERO),
    ("#1749 pongal-2027: the hero's second tick is no longer gold", _H, _HERO_GOLD, _HERO_GOLD.replace("#C8A44D", "#9E2B25"), _HERO),
    ("#1749 pongal-2027: the hero's gold tick moves to the third position", _H, "M264 160L292 160", "M160 264L160 292", _HERO),
    ("#1749 pongal-2027: the hero's gold tick is no longer longer than the others", _H, "M264 160L292 160", "M264 160L276 160", _HERO),
    ("#1749 pongal-2027: the registry entry opens the LLM path with a summary", _R,
         "        llm_summary=\"\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n        slug=\"navratri-2027\"",
         "        llm_summary=\"Keypoints:\\n• Pongal 2027\",\n        qa_status=\"unaudited\",\n    ),\n    Article(\n"
         "        slug=\"navratri-2027\"", _HYG),
]
