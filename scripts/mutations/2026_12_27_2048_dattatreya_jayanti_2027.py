"""#2048 slice 41: the dattatreya-jayanti-2027 Article entry, its page and its edges.

Each row moves a date, a rule, a window word or a related card, or adds a word the ruling bans, and names the test that must go red.
Article rows name tests in tests/test_dattatreya_jayanti_2027_claims.py; the dates[2026] row names the 2026 page's own date test. The
page rows edit templates/learn/dattatreya-jayanti-2027.html and static/learn/dattatreya-jayanti-2027/hero.svg, one row per concern:
a clock time, the word midnight, a Chaturdashi/Purnima swap, a deity-identification sentence, an outbound link, the hero bar and the
hero title id. The festival_registry.py row is unchanged by this slice apart from a comment, so every festival row here moves a field
the new tests pin. The gita-jayanti-2027 related-tuple row is in this file because the edge to this page is this slice's."""

_REG = "src/astro_ai/festival_registry.py"
_LEARN = "src/astro_ai/learn_registry.py"
_DATE = "test_dj27_registry_row_is_13_december_2027_and_the_ephemeris_agrees"
_DATE26 = "test_dj_registry_row_is_23_december_2026_and_the_ephemeris_places_the_purnima_between_two_sunrises"
_HYG = "test_dj27_the_registry_entry_hygiene"
_FAQS = "test_dj27_faqs_state_the_date_the_which_day_answer_the_tuesday_sunrise_tithi_and_what_the_page_does_not_give"
_EDGE = "test_dj27_gita_jayanti_links_here_through_its_fourth_related_card_and_this_page_links_back"
_REUSE = "test_dj27_the_registry_article_reuses_no_sentence_of_the_festival_row"
_TPL = "src/astro_ai/templates/learn/dattatreya-jayanti-2027.html"
_HERO = "src/astro_ai/static/learn/dattatreya-jayanti-2027/hero.svg"
_WIN = "test_dj27_the_window_words_are_the_ephemeris"
_BAN = "test_dj27_ban_classes_are_absent_in_the_rendered_body_and_the_visible_template"
_ROUTE = "test_dj27_route_is_200_with_the_date_weekday_source_and_speakable_body"
_LINKS = "test_dj27_links_are_the_hub_the_panchang_and_the_vivah_muhurat_page_only"
_HEROT = "test_dj27_the_hero_is_three_gold_ticks_and_one_dark_bar_to_scale_across_only_the_middle_one"

_DATES = 'dates={2026: "2026-12-23", 2027: "2027-12-13", 2028: "2028-12-01"},\n        rule="Margashirsha Purnima",'
_GJ_REL = 'related=("vivah-panchami-2027", "devuthani-ekadashi-2027", "vivah-muhurat-2027", "dattatreya-jayanti-2027"),'
_RELATED = 'related=("gita-jayanti-2027", "kartika-purnima-2027", "vivah-muhurat-2027"),'
_SUMMARY = "Dattatreya Jayanti 2027 is on Monday, 13 December 2027 (Drik Panchang, New Delhi), Margashirsha Purnima."
_FAQ2 = "It is running at Monday's sunrise; this page does not say which reckoning a given almanac follows."
_WINDOW = "Chaturdashi, the tithi before the Purnima. By this site's ephemeris the Purnima begins late on Sunday night, before Monday's sunrise, and ends"
_SUN = "Sunday's sunrise falls in Chaturdashi, the tithi before the Purnima."
_FAQ3 = "the Purnima is over before that sunrise; this page states the tithi and passes no judgement on it."
_FAQ4 = "so for its customs ask your family or your priest."

MUTATIONS = [
    ("#2048 s41: dattatreya-jayanti registry row moves the 2027 date to the Sunday",
     _REG, _DATES,
     'dates={2026: "2026-12-23", 2027: "2027-12-12", 2028: "2028-12-01"},\n        rule="Margashirsha Purnima",', _DATE),
    ("#2048 s41: dattatreya-jayanti registry row moves the 2026 date to the Thursday",
     _REG, _DATES,
     'dates={2026: "2026-12-24", 2027: "2027-12-13", 2028: "2028-12-01"},\n        rule="Margashirsha Purnima",', _DATE26),
    ("#2048 s41: dattatreya-jayanti registry row changes the rule to the Krishna fortnight",
     _REG, _DATES,
     'dates={2026: "2026-12-23", 2027: "2027-12-13", 2028: "2028-12-01"},\n        rule="Margashirsha Amavasya",', _DATE),
    ("#2048 s41: gita-jayanti-2027 drops the inbound edge to dattatreya-jayanti-2027",
     _LEARN, _GJ_REL, 'related=("vivah-panchami-2027", "devuthani-ekadashi-2027", "vivah-muhurat-2027"),', _EDGE),
    ("#2048 s41: dattatreya-jayanti-2027 Article swaps a related card",
     _LEARN, _RELATED, 'related=("gita-jayanti-2027", "kartika-purnima-2027", "diwali-muhurat-2026"),', _HYG),
    ("#2048 s41: dattatreya-jayanti-2027 summary names Sunday",
     _LEARN, _SUMMARY,
     "Dattatreya Jayanti 2027 is on Sunday, 12 December 2027 (Drik Panchang, New Delhi), Margashirsha Purnima.", _HYG),
    ("#2048 s41: dattatreya-jayanti-2027 FAQ claims which reckoning a temple follows",
     _LEARN, _FAQ2, "It is running at Monday's sunrise; this page says a temple at Girnar follows the sunrise tithi.", _FAQS),
    ("#2048 s41: dattatreya-jayanti-2027 FAQ moves the Purnima start to Monday morning",
     _LEARN, _WINDOW, "Chaturdashi, the tithi before the Purnima. By this site's ephemeris the Purnima begins early on Monday, after sunrise, and ends", _FAQS),
    ("#2048 s41: dattatreya-jayanti-2027 FAQ prints the word midnight",
     _LEARN, _WINDOW, "Chaturdashi, the tithi before the Purnima. By this site's ephemeris the Purnima begins just before midnight on Sunday, before Monday's sunrise, and ends", _HYG),
    ("#2048 s41: dattatreya-jayanti-2027 FAQ puts Pratipada at Sunday's sunrise",
     _LEARN, _SUN, "Sunday's sunrise falls in Pratipada, the tithi after the Purnima.", _FAQS),
    ("#2048 s41: dattatreya-jayanti-2027 FAQ judges the Tuesday sunrise tithi",
     _LEARN, _FAQ3, "the Purnima is over before that sunrise; this page states the tithi and calls it the day to break the fast.", _FAQS),
    ("#2048 s41: dattatreya-jayanti-2027 FAQ reuses the festival row's note sentence",
     _LEARN, _FAQ4, _FAQ4 + " The full-moon 15th tithi, as Drik Panchang (New Delhi) prints the day.", _REUSE),
    ("#2048 s41: dattatreya-jayanti-2027 page prints a clock time for the Purnima start",
     _TPL, "as beginning late on Sunday night, before Monday&rsquo;s sunrise,", "as beginning at 23:55 on Sunday night, before Monday&rsquo;s sunrise,", _WIN),
    ("#2048 s41: dattatreya-jayanti-2027 page says the Purnima begins on a bare Sunday",
     _TPL, "as beginning late on Sunday night,", "as beginning on Sunday,", _WIN),
    ("#2048 s41: dattatreya-jayanti-2027 page prints the word midnight",
     _TPL, "A tithi can span two civil days.", "A tithi can span two civil days, midnight to midnight.", _BAN),
    ("#2048 s41: dattatreya-jayanti-2027 page swaps the tithi at Sunday's sunrise to Purnima",
     _TPL, "the tithi at Sunday&rsquo;s sunrise is Chaturdashi", "the tithi at Sunday&rsquo;s sunrise is Purnima", _ROUTE),
    ("#2048 s41: dattatreya-jayanti-2027 page identifies who Dattatreya is",
     _TPL, "We cite no source for the customs of this day, so this page gives none.",
     "We cite no source for the customs of this day, so this page gives none. Dattatreya is an avatar of the three gods.", _BAN),
    ("#2048 s41: dattatreya-jayanti-2027 page adds an outbound link",
     _TPL, '<a href="/festivals">festivals page</a> carry.', '<a href="https://www.drikpanchang.com/">festivals page</a> carry.', _LINKS),
    ("#2048 s41: dattatreya-jayanti-2027 hero moves the bar to the first day",
     _HERO, '<rect x="140.3" y="150" width="90.5"', '<rect x="98.3" y="150" width="90.5"', _HEROT),
    ("#2048 s41: dattatreya-jayanti-2027 hero renames the title id",
     _HERO, 'id="title-dj27"', 'id="title-dj"', _HEROT),
]
