"""#2048 slice 36: the tulsi-vivah registry row and the tulsi-vivah-2027 Article entry.

Each row restores one pre-fix string, adds a word the ruling bans, moves a date or the window, or drops a pinned card, and names the
test that must go red. Copy rows name tests in tests/test_festival_copy_2048_tulsi_vivah.py; Article rows name tests in
tests/test_tulsi_vivah_2027_claims.py. No row targets the page template or the hero: neither existed when this file landed (the
frontend dispatch adds them), and an anchor on a missing file fails the pre-flight. The page rows belong in a follow-up file.

The significance tail ("A tithi can begin ... this card gives none.") and the `observance=` line are shared with the devuthani,
chhath, bhai-dooj, govardhan, dhanteras, mahalaya and 1779 rows, so every anchor here starts at text only the tulsi-vivah row carries
(its own "and the tithi after Ekadashi. A tithi can begin", its own note_en / note_hi, the comment line after the row)."""

_REG = "src/astro_ai/festival_registry.py"
_LEARN = "src/astro_ai/learn_registry.py"
_JSON = "tests/festival_dates_expected.json"
_COPY = "test_the_row_carries_the_exact_new_english_copy_tulsi_vivah"
_HI = "test_the_hindi_note_is_exact_devanagari_attributed_and_ends_in_a_danda_tulsi_vivah"
_BANNED = "test_no_banned_phrase_survives_in_any_user_facing_field_tulsi_vivah"
_ABUJHA = "test_the_slug_is_not_in_the_abujha_set_and_no_field_names_abujha_or_panchak_tulsi_vivah"
_AUSP = "test_no_field_of_the_row_calls_the_tithi_auspicious_or_inauspicious_tulsi_vivah"
_RULE = "test_the_rule_names_neither_purnima_nor_amavasya_and_the_window_is_unchanged_tulsi_vivah"
_FROZEN = "test_the_name_dates_and_priority_are_unchanged_tulsi_vivah"
_JSON_T = "test_the_json_fixture_agrees_with_the_registry_tulsi_vivah"
_HYG = "test_tv_the_registry_entry_hygiene"
_FAQS = "test_tv_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give"
_INBOUND = "test_tv_devuthani_links_here_through_its_fourth_related_card_and_this_page_links_back"

_NOTE = 'note_en="Listed by Drik Panchang (New Delhi): the Dwadashi (12th) tithi of the Shukla paksha.",'
_OBS_END = (
    '        observance="We cite no source for how this day is observed, so this card does not say.",\n'
    '    ),\n'
    '    # verified 2026-11-21 · Drik Panchang, New Delhi — year page and monthly page\n'
    '    # agree on all three dates (Kartika Shukla Purnima)'
)

MUTATIONS = [
    ("#2048 s36: tulsi-vivah note_en restores the pre-fix wedding-season copy",
     _REG, _NOTE,
     'note_en="Ceremonial marriage of Tulsi to Vishnu — marks the start of the Hindu wedding season.",',
     _COPY),
    ("#2048 s36: tulsi-vivah note_en names the wedding season in a new wording",
     _REG, _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Dwadashi (12th) tithi of the Shukla paksha, the first wedding of the season.",',
     _BANNED),
    ("#2048 s36: tulsi-vivah note_en prints a clock time",
     _REG, _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Dwadashi (12th) tithi of the Shukla paksha, ending at 10:07 AM.",',
     _BANNED),
    ("#2048 s36: tulsi-vivah note_en names abujha",
     _REG, _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Dwadashi (12th) tithi of the Shukla paksha. Regional almanac custom calls the day abujha.",',
     _ABUJHA),
    ("#2048 s36: tulsi-vivah note_en calls the day auspicious",
     _REG, _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Dwadashi (12th) tithi of the Shukla paksha, an auspicious day.",',
     _AUSP),
    ("#2048 s36: tulsi-vivah note_hi restores the pre-fix wedding-season Hindi copy",
     _REG, 'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की द्वादशी तिथि।",',
     'note_hi="तुलसी का विष्णु से प्रतीकात्मक विवाह — हिन्दू विवाह ऋतु का शुभारम्भ।",',
     _HI),
    ("#2048 s36: tulsi-vivah note_hi loses its closing danda",
     _REG, 'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की द्वादशी तिथि।",',
     'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की द्वादशी तिथि",',
     _HI),
    ("#2048 s36: tulsi-vivah significance names a Panchak rule",
     _REG, "and the tithi after Ekadashi. A tithi can begin ",
     "and the tithi after Ekadashi, a day taken as abujha unless Panchak falls on it. A tithi can begin ",
     _ABUJHA),
    ("#2048 s36: tulsi-vivah significance names kanyadaan",
     _REG, "and the tithi after Ekadashi. A tithi can begin ",
     "and the tithi after Ekadashi, when kanyadaan is held to be earned. A tithi can begin ",
     _BANNED),
    ("#2048 s36: tulsi-vivah observance restores the sugarcane mandap and pradosh",
     _REG, _OBS_END,
     '        observance="A small mandap of sugarcane is raised over the tulsi pot and the wedding is held at pradosh.",\n    ),\n'
     '    # verified 2026-11-21 · Drik Panchang, New Delhi — year page and monthly page\n'
     '    # agree on all three dates (Kartika Shukla Purnima)',
     _COPY),
    ("#2048 s36: tulsi-vivah window goes back to pradosh, which contradicts the date",
     _REG, 'rule="Kartika Shukla Ekadashi/Dwadashi",\n        observance_window="sunrise",',
     'rule="Kartika Shukla Ekadashi/Dwadashi",\n        observance_window="pradosh",',
     _RULE),
    ("#2048 s36: tulsi-vivah rule gains Purnima (would enter verify_lunar_observances Gate B)",
     _REG, 'rule="Kartika Shukla Ekadashi/Dwadashi",\n        observance_window="sunrise",',
     'rule="Kartika Shukla Ekadashi/Dwadashi to Purnima",\n        observance_window="sunrise",',
     _RULE),
    ("#2048 s36: tulsi-vivah 2027 date moves a day",
     _REG, 'dates={2026: "2026-11-21", 2027: "2027-11-11", 2028: "2028-10-29"},\n        rule="Kartika Shukla Ekadashi/Dwadashi",',
     'dates={2026: "2026-11-21", 2027: "2027-11-12", 2028: "2028-10-29"},\n        rule="Kartika Shukla Ekadashi/Dwadashi",',
     _FROZEN),
    ("#2048 s36: the JSON fixture's tulsi-vivah window drifts back to pradosh",
     _JSON, '"observance_window": "sunrise",\n      "tithi_based": true,\n      "note": "Re-read 2026-12-25 (#2048 slice 36)',
     '"observance_window": "pradosh",\n      "tithi_based": true,\n      "note": "Re-read 2026-12-25 (#2048 slice 36)',
     _JSON_T),
    ("#2048 s36: the Article summary opens naming Smarta (a banned school word)",
     _LEARN, 'summary="Tulsi Vivah 2027 is on Thursday, 11 November 2027 (Drik Panchang, New Delhi)',
     'summary="Smarta Tulsi Vivah 2027 is on Thursday, 11 November 2027 (Drik Panchang, New Delhi)',
     _HYG),
    ("#2048 s36: the Article drops its Devuthani related card",
     _LEARN, 'related=("devuthani-ekadashi-2027", "vivah-muhurat-2027", "devshayani-ekadashi-2027", "kartika-purnima-2027"),',
     'related=("vivah-muhurat-2027", "devshayani-ekadashi-2027", "kartika-purnima-2027"),',
     _HYG),
    ("#2048 s36: the Article's first FAQ moves the day to Friday",
     _LEARN, '"a": "Tulsi Vivah 2027 is on Thursday, 11 November 2027, as listed',
     '"a": "Tulsi Vivah 2027 is on Friday, 12 November 2027, as listed',
     _FAQS),
    ("#2048 s36: the Article's window FAQ prints a clock time",
     _LEARN, "begins on Wednesday morning and ends on Thursday morning (computed here",
     "begins at 9:11 on Wednesday and ends at 10:07 on Thursday (computed here",
     _FAQS),
    ("#2048 s36: the Devuthani page loses its fourth related card (the inbound edge)",
     _LEARN, '"vivah-muhurat-2027", "tulsi-vivah-2027"),',
     '"vivah-muhurat-2027"),',
     _INBOUND),
]
