"""#2048 slice 35: the devuthani-ekadashi registry row and the devuthani-ekadashi-2027 Article entry.

Each row restores one pre-fix string, adds a word the ruling bans, moves a date, or drops a pinned card, and names the test that must
go red. Copy rows name tests in tests/test_festival_copy_2048_devuthani_ekadashi.py; Article rows name tests in
tests/test_devuthani_ekadashi_2027_claims.py. No row targets the page template or the hero: neither existed when this file landed
(the frontend dispatch adds them), and an anchor on a missing file fails the pre-flight. The page rows belong in a follow-up file.

The significance tail ("A tithi can begin ... this card gives none.") and the `observance=` line are shared with the chhath, bhai-dooj,
govardhan, dhanteras, mahalaya and 1779 rows, so every anchor here starts at text only the devuthani row carries (its own
"Dashami. A tithi can begin", its own note_en / note_hi, the line before `slug="tulsi-vivah"`)."""

_REG = "src/astro_ai/festival_registry.py"
_LEARN = "src/astro_ai/learn_registry.py"
_JSON = "tests/festival_dates_expected.json"
_COPY = "test_the_row_carries_the_exact_new_english_copy"
_HI = "test_the_hindi_note_is_exact_devanagari_attributed_and_ends_in_a_danda"
_BANNED = "test_no_banned_phrase_survives_in_any_user_facing_field"
_RETIRED = "test_the_slug_is_retired_from_the_abujha_set_and_no_field_names_abujha_or_panchak"
_AUSP = "test_no_field_of_the_row_calls_the_tithi_auspicious_or_inauspicious"
_RULE = "test_the_rule_names_neither_purnima_nor_amavasya_and_the_window_is_unchanged"
_FROZEN = "test_the_name_dates_and_priority_are_unchanged"
_JSON_T = "test_the_json_fixture_agrees_with_the_registry"
_HYG = "test_dv_registry_entry_hygiene"
_FAQS = "test_dv_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give"
_INBOUND = "test_dv_devshayani_links_here_through_its_fourth_related_card"

_NOTE = 'note_en="Listed by Drik Panchang (New Delhi): the Ekadashi (11th) tithi of the Shukla paksha.",'
_OBS_END = (
    '        observance="We cite no source for how this day is observed, so this card does not say.",\n'
    '    ),\n'
    '    # Re-read 2026-12-25 (#2048 slice 36), data only: Drik Panchang, New Delhi,'
)

MUTATIONS = [
    ("#2048 s35: devuthani note_en restores the pre-fix wedding / abujha / Panchak copy",
     _REG, _NOTE,
     'note_en="Vishnu wakes and Chaturmas ends: the wedding season reopens. Regional almanac custom calls the day abujha; confirm the tithi, star and Panchak for any wedding or griha pravesh.",',
     _COPY),
    ("#2048 s35: devuthani note_en names abujha again",
     _REG, _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Ekadashi (11th) tithi of the Shukla paksha. Regional almanac custom calls the day abujha.",',
     _RETIRED),
    ("#2048 s35: devuthani note_en prints a clock time",
     _REG, _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Ekadashi (11th) tithi of the Shukla paksha, beginning at 7:35 AM.",',
     _BANNED),
    ("#2048 s35: devuthani note_en calls the day auspicious",
     _REG, _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Ekadashi (11th) tithi of the Shukla paksha, an auspicious day.",',
     _AUSP),
    ("#2048 s35: devuthani note_hi restores the pre-fix abujha / Panchak Hindi copy",
     _REG, 'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की एकादशी तिथि।",',
     'note_hi="विष्णु का जागरण, चातुर्मास समाप्त: विवाह ऋतु पुनः आरम्भ। क्षेत्रीय पंचांग-प्रथा इसे अबूझ कहती है; विवाह या गृहप्रवेश के लिए तिथि, नक्षत्र और पंचक जाँचें।",',
     _HI),
    ("#2048 s35: devuthani note_hi loses its closing danda",
     _REG, 'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की एकादशी तिथि।",',
     'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की एकादशी तिथि",',
     _HI),
    ("#2048 s35: devuthani significance names a Panchak rule again",
     _REG, "and the tithi after Dashami. A tithi can begin ",
     "and the tithi after Dashami, a day taken as abujha unless Panchak falls on it. A tithi can begin ",
     _RETIRED),
    ("#2048 s35: devuthani observance restores the fast and parana",
     _REG, _OBS_END,
     '        observance="Keep the Ekadashi fast, with parana the next morning.",\n    ),\n    # Re-read 2026-12-25 (#2048 slice 36), data only: Drik Panchang, New Delhi,',
     _COPY),
    ("#2048 s35: devuthani rule gains Purnima (would enter verify_lunar_observances Gate B)",
     _REG, '        rule="Kartika Shukla Ekadashi",\n        observance_window="sunrise",\n        significance=(\n            "Ekadashi is the eleventh',
     '        rule="Kartika Shukla Ekadashi to Purnima",\n        observance_window="sunrise",\n        significance=(\n            "Ekadashi is the eleventh',
     _RULE),
    ("#2048 s35: devuthani 2027 date moves a day",
     _REG, 'dates={2026: "2026-11-20", 2027: "2027-11-10", 2028: "2028-10-28"},\n        rule="Kartika Shukla Ekadashi",',
     'dates={2026: "2026-11-20", 2027: "2027-11-11", 2028: "2028-10-28"},\n        rule="Kartika Shukla Ekadashi",',
     _FROZEN),
    ("#2048 s35: the JSON fixture's devuthani rule drifts from the registry",
     _JSON, '"rule": "Kartika Shukla Ekadashi",\n      "observance_window": "sunrise",\n      "tithi_based": true,\n      "note": "Typed from the Drik Panchang New Delhi MONTHLY calendars for November 2026, November 2027',
     '"rule": "Kartika Shukla Ekadashi/Dwadashi",\n      "observance_window": "sunrise",\n      "tithi_based": true,\n      "note": "Typed from the Drik Panchang New Delhi MONTHLY calendars for November 2026, November 2027',
     _JSON_T),
    ("#2048 s35: the Article summary opens naming Smarta (a banned school word)",
     _LEARN, 'summary="Devuthani Ekadashi 2027 is on Wednesday, 10 November 2027 (Drik Panchang, New Delhi)',
     'summary="Smarta Devuthani Ekadashi 2027 is on Wednesday, 10 November 2027 (Drik Panchang, New Delhi)',
     _HYG),
    ("#2048 s35: the Article drops its Chhath related card",
     _LEARN, 'related=("devshayani-ekadashi-2027", "chhath-puja-2027", "vivah-muhurat-2027", "tulsi-vivah-2027"),',
     'related=("devshayani-ekadashi-2027", "vivah-muhurat-2027", "tulsi-vivah-2027"),',
     _HYG),
    ("#2048 s35: the Article's first FAQ moves the day to Friday",
     _LEARN, '"a": "Devuthani Ekadashi 2027 is on Wednesday, 10 November 2027, as listed',
     '"a": "Devuthani Ekadashi 2027 is on Friday, 12 November 2027, as listed',
     _FAQS),
    ("#2048 s35: the Article's window FAQ prints a clock time",
     _LEARN, "begins on Tuesday morning and ends on Wednesday morning (computed here",
     "begins at 7:35 on Tuesday and ends at 9:11 on Wednesday (computed here",
     _FAQS),
    ("#2048 s35: the Devshayani page loses its fourth related card (the inbound edge)",
     _LEARN, '"griha-pravesh-muhurat-2026-2027", "devuthani-ekadashi-2027"),',
     '"griha-pravesh-muhurat-2026-2027"),',
     _INBOUND),
]
