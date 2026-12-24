"""#2048 slice 34: the chhath-puja registry row stops asserting what no held source carries.

Each row restores one pre-fix string, or deletes one kept sentence or attribution, or moves a date, or adds a word the rule gate
reads, and names the test in tests/test_festival_copy_2048_chhath_puja.py that must go red. The note_en / note_hi rows are the ones
that reach the rashifal prompt, the daily email and /panchang/<date> (llm.py reads only those); the last rows break the panchang and
festivals templates that print the copy to the visitor.

The significance tail ("A tithi can begin ... this card gives none.") is shared word for word with the govardhan and bhai-dooj rows,
so the anchors that touch it start at the chhath-puja row's own "Panchami. A tithi can begin" and run on from there; the other two
files anchor on their own "Amavasya." and "Pratipada." for the same reason. `observance=` is shared by several rows, so its anchor
runs on into the comment block that opens the devuthani-ekadashi row (the chhath row's closing parenthesis, then that comment's first
line). Every other anchor is pinned to text only the chhath-puja row carries."""

_REG = "src/astro_ai/festival_registry.py"
_JSON = "tests/festival_dates_expected.json"
_PANCHANG = "src/astro_ai/templates/panchang.html"
_FESTIVALS = "src/astro_ai/festivals.py"
_CARD_T = "src/astro_ai/templates/festivals_index.html"
_COPY = "test_the_row_carries_the_exact_new_english_copy"
_HI = "test_the_hindi_note_is_exact_devanagari_attributed_and_ends_in_a_danda"
_BANNED = "test_no_banned_phrase_survives_in_any_user_facing_field"
_CLASSICAL = "test_no_field_of_the_row_says_classical"
_AUSP = "test_no_field_of_the_row_calls_the_tithi_auspicious_or_inauspicious"
_RULE = "test_the_rule_names_neither_purnima_nor_amavasya"
_ECHO = "test_the_note_does_not_open_with_the_festival_name"
_FROZEN = "test_the_name_dates_and_priority_are_unchanged"
_JSON_T = "test_the_json_fixture_agrees_with_the_registry"
_TABLE = "test_the_prompt_and_email_table_carries_the_new_notes_on_all_three_dates"
_PAGE = "test_acceptance_the_panchang_date_page_shows_the_new_note_and_none_of_the_old"
_PTEMPLATE = "test_the_panchang_template_still_prints_the_note"
_CARD = "test_the_festivals_card_renders_the_new_text_and_not_the_old"
_CARD_HI = "test_the_hindi_festivals_card_renders_the_new_note_and_not_the_old"

_NOTE = 'note_en="Listed by Drik Panchang (New Delhi): the Shashthi (6th) tithi of the Shukla paksha.",'
_NOTE_HI = 'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की षष्ठी तिथि।",'
_RULE_LINE = 'rule="Kartika Shukla Shashthi, as listed by Drik Panchang (New Delhi)",'
_WIN = 'observance_window="Shashthi tithi, as listed by Drik Panchang (New Delhi)",'
_SIG_HEAD = (
    '"Shashthi is the sixth tithi of the waxing Shukla paksha, the 6th of the 30 tithis "\n'
    '            "when a lunar month is numbered from the waxing fortnight, and the tithi after Panchami. A tithi can begin "\n'
)
_SIG_PRE = (
    'Panchami. A tithi can begin "\n'
    '            "partway through one civil day and end partway through the next, so the day listed "\n'
    '            '
)
_SIG_HERE = '"here and the day on which the tithi is running at sunrise need not be the same. "\n'
_SIG_DIFF = _SIG_PRE + _SIG_HERE
_SIG_NO_SOURCE = (
    _SIG_PRE + _SIG_HERE +
    '            "We cite no source for the customs of this day, so "\n'
    '            "this card gives none."\n'
)
_OBS = (
    'observance="We cite no source for how this day is observed, so this card does not say.",\n'
    '    ),\n    # verified 2026-08-08 · computed FIRST, not typed:'
)
_OBS_TAIL = '    ),\n    # verified 2026-08-08 · computed FIRST, not typed:'
_DATES = 'dates={2026: "2026-11-15", 2027: "2027-11-04", 2028: "2028-10-23"},\n        rule="Kartika Shukla Shashthi'
_NAME_HI = 'name_hi="छठ पूजा",'
_JSON_WIN = '"observance_window": "Shashthi tithi, as listed by Drik Panchang (New Delhi)",'
_JSON_RULE = '"rule": "Kartika Shukla Shashthi, as listed by Drik Panchang (New Delhi)",'
_JSON_NOTE = "agrees in all three years (sunrise tithi index 5 on each, no kshaya)"
_JSON_WHY = '"why": "Kartika Amavasya -> Kartika Shukla Shashthi, 6 tithis."'
_JSON_NAMES = "Skanda Sashti and Yamuna Chhath"
_NOTE_P = "<p class=\"text-sm sm:text-base text-bhagya-ink leading-relaxed\">{{ festival.note_en }}</p>"
_SIG_P = '<p class="text-sm sm:text-base text-bhagya-ink leading-relaxed">{{ f.significance }}</p>'
_OBS_P = '<p class="text-sm sm:text-base text-bhagya-ink leading-relaxed">{{ f.observance }}</p>'
_WIN_SPAN = "almanac reckoning: {{ f.observance_window }}"
_NOTE_CARD = 'leading-relaxed font-semibold" {% if lang == "hi" %}lang="hi"{% endif %}>{{ f.note }}</p>'

MUTATIONS = [
    ("#2048: chhath-puja note_en says 'Arghya to the setting Sun ... the hardest vrat in the calendar' again",
     _REG,
     _NOTE,
     'note_en="Arghya to the setting Sun, then to the rising one, standing in water — the hardest vrat in the calendar.",',
     _COPY),
    ("#2048: chhath-puja note_en drops 'Listed by Drik Panchang (New Delhi):' so the date is no longer attributed",
     _REG,
     _NOTE,
     'note_en="The Shashthi (6th) tithi of the Shukla paksha.",',
     _COPY),
    ("#2048: chhath-puja note_en calls it the hardest vrat in a Drik-attributed note",
     _REG,
     _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Shashthi (6th) tithi of the Shukla paksha, the hardest vrat.",',
     _BANNED),
    ("#2048: chhath-puja note_en names the rite (arghya to the Sun) in a Drik-attributed note",
     _REG,
     _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Shashthi (6th) tithi of the Shukla paksha, with arghya to the Sun.",',
     _BANNED),
    ("#2048: chhath-puja note_en names Chhathi Maiya in a Drik-attributed note",
     _REG,
     _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Shashthi (6th) tithi of the Shukla paksha, for Chhathi Maiya.",',
     _BANNED),
    ("#2048: chhath-puja note_en calls the tithi auspicious (Raman L2982 and Rao L3016 disagree)",
     _REG,
     _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Shashthi (6th) tithi of the Shukla paksha, an auspicious tithi.",',
     _AUSP),
    ("#2048: chhath-puja note_en opens with the festival's own name",
     _REG,
     _NOTE,
     'note_en="Chhath Puja, listed by Drik Panchang (New Delhi): the Shashthi (6th) tithi of the Shukla paksha.",',
     _ECHO),
    ("#2048: chhath-puja note_hi says 'जल में खड़े होकर ... सूर्य को अर्घ्य' again",
     _REG,
     _NOTE_HI,
     'note_hi="जल में खड़े होकर पहले अस्ताचल और फिर उदयाचल सूर्य को अर्घ्य — पञ्चाङ्ग का कठिनतम व्रत।",',
     _HI),
    ("#2048: chhath-puja note_hi drops the 'दृक पंचांग (नई दिल्ली)' attribution",
     _REG,
     _NOTE_HI,
     'note_hi="शुक्ल पक्ष की षष्ठी तिथि।",',
     _HI),
    ("#2048: chhath-puja note_hi loses its closing danda",
     _REG,
     _NOTE_HI,
     'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की षष्ठी तिथि",',
     _HI),
    ("#2048: chhath-puja note_hi gains Latin letters (Surya written out) in a Hindi note",
     _REG,
     _NOTE_HI,
     'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की षष्ठी तिथि। Surya",',
     _HI),
    ("#2048: chhath-puja note_hi names the rite (अर्घ्य) in a Drik-attributed note",
     _REG,
     _NOTE_HI,
     'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की षष्ठी तिथि, जब सूर्य को अर्घ्य दिया जाता है।",',
     _BANNED),
    ("#2048: chhath-puja note_hi calls the tithi शुभ (the sources disagree on its auspiciousness)",
     _REG,
     _NOTE_HI,
     'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की षष्ठी तिथि, एक शुभ तिथि।",',
     _AUSP),
    ("#2048: chhath-puja rule reads 'Kartika Shukla Shashthi' with no Drik attribution again",
     _REG,
     _RULE_LINE,
     'rule="Kartika Shukla Shashthi",',
     _COPY),
    ("#2048: chhath-puja rule gains 'Amavasya', so verify_lunar_observances Gate B would read the row against the sunrise rule",
     _REG,
     _RULE_LINE,
     'rule="Kartika Shukla Shashthi after Amavasya, as listed by Drik Panchang (New Delhi)",',
     _RULE),
    ("#2048: chhath-puja rule gains 'Purnima' (the other word Gate B keys on)",
     _REG,
     _RULE_LINE,
     'rule="Kartika Shukla Shashthi (purnimanta Purnima count), as listed by Drik Panchang (New Delhi)",',
     _RULE),
    ("#2048: chhath-puja window is 'sunset, Shashthi prevailing' again (a placement rule, not the Drik attribution)",
     _REG,
     _WIN,
     'observance_window="sunset, Shashthi prevailing",',
     _COPY),
    ("#2048: chhath-puja window starts 'sunrise, Shashthi prevailing' (a date selector Gate B would tighten)",
     _REG,
     _WIN,
     'observance_window="sunrise, Shashthi prevailing",',
     _RULE),
    ("#2048: chhath-puja window names the sandhya arghya again beside the Drik attribution",
     _REG,
     _WIN,
     'observance_window="Shashthi tithi, as listed by Drik Panchang (New Delhi), sandhya arghya",',
     _RULE),
    ("#2048: chhath-puja significance has the Surya / Chhathi Maiya opening and the regions again",
     _REG,
     _SIG_HEAD,
     '"Chhath is kept on the sixth tithi of Kartika\'s bright fortnight for Surya and for Chhathi Maiya, "\n'
     '            "chiefly in Bihar, Jharkhand, eastern UP and the Nepal Terai. A tithi can begin "\n',
     _BANNED),
    ("#2048: chhath-puja significance drops 'the tithi after Panchami'",
     _REG,
     _SIG_HEAD,
     '"Shashthi is the sixth tithi of the waxing Shukla paksha, the 6th of the 30 tithis "\n'
     '            "when a lunar month is numbered from the waxing fortnight. A tithi can begin "\n',
     _COPY),
    ("#2048: chhath-puja significance borrows a 'classical instruction' for the arghya beside the numbering",
     _REG,
     _SIG_HEAD,
     '"Shashthi is the sixth tithi of the waxing Shukla paksha, the 6th of the 30 tithis "\n'
     '            "when a lunar month is numbered from the waxing fortnight, and the tithi after Panchami; the classical instruction is the arghya. A tithi can begin "\n',
     _CLASSICAL),
    ("#2048: chhath-puja significance goes to 'the classical table's numbering' (the row's own test names the reworded sentence)",
     _REG,
     _SIG_HEAD,
     '"Shashthi is the sixth tithi of the waxing Shukla paksha, the 6th of the 30 tithis "\n'
     '            "in the classical table\'s numbering, and the tithi after Panchami. A tithi can begin "\n',
     _COPY),
    ("#2048: chhath-puja significance calls Shashthi auspicious beside the numbering",
     _REG,
     _SIG_HEAD,
     '"Shashthi is the sixth tithi of the waxing Shukla paksha, the 6th of the 30 tithis "\n'
     '            "when a lunar month is numbered from the waxing fortnight, and an auspicious tithi after Panchami. A tithi can begin "\n',
     _AUSP),
    ("#2048: chhath-puja significance drops the sentence that the listed day and the sunrise day need not be the same",
     _REG,
     _SIG_DIFF,
     _SIG_PRE + '"here and the day on which the tithi is running at sunrise are the same. "\n',
     _COPY),
    ("#2048: chhath-puja significance drops the 'we cite no source' sentence (the no-idol, no-priest claim put in its place)",
     _REG,
     _SIG_NO_SOURCE,
     _SIG_PRE + _SIG_HERE + '            "There is no priest, no idol and no intermediary; the vrati stands in the water."\n',
     _BANNED),
    ("#2048: chhath-puja significance ends at the convention sentence (the no-source line deleted)",
     _REG,
     _SIG_NO_SOURCE,
     _SIG_PRE + _SIG_HERE + '            "Nothing more."\n',
     _COPY),
    ("#2048: chhath-puja observance has the four-day nahay-khay / kharna / nirjala rite again",
     _REG,
     _OBS,
     'observance="Four days: nahay-khay, then kharna, then a nirjala fast of roughly thirty-six hours.",\n' + _OBS_TAIL,
     _BANNED),
    ("#2048: chhath-puja observance says 'the vrati stands in a river or pond with a bamboo soop' (a rite with no source)",
     _REG,
     _OBS,
     'observance="The vrati stands in a river or pond and offers milk from a bamboo soop carrying thekua.",\n' + _OBS_TAIL,
     _COPY),
    ("#2048: chhath-puja 2028 date moves to 2028-10-24",
     _REG,
     _DATES,
     'dates={2026: "2026-11-15", 2027: "2027-11-04", 2028: "2028-10-24"},\n        rule="Kartika Shukla Shashthi',
     _FROZEN),
    ("#2048: chhath-puja 2027 date moves to Friday 2027-11-05 (the Saptami sunrise)",
     _REG,
     _DATES,
     'dates={2026: "2026-11-15", 2027: "2027-11-05", 2028: "2028-10-23"},\n        rule="Kartika Shukla Shashthi',
     _FROZEN),
    ("#2048: chhath-puja name_hi loses 'पूजा'",
     _REG,
     _NAME_HI,
     'name_hi="छठ",',
     _FROZEN),
    ("#2048: the expected table keeps the old chhath-puja window, so JSON and registry diverge",
     _JSON,
     _JSON_WIN,
     '"observance_window": "sunset, Shashthi prevailing",',
     _JSON_T),
    ("#2048: the expected table keeps the old chhath-puja rule, so JSON and registry diverge",
     _JSON,
     _JSON_RULE,
     '"rule": "Kartika Shukla Shashthi",',
     _JSON_T),
    ("#2048: the expected table's chhath-puja note stops recording the sunrise-rule agreement",
     _JSON,
     _JSON_NOTE,
     "agrees in two of the three years",
     _JSON_T),
    ("#2048: the expected table's chhath-puja note stops naming Drik's other names (Skanda Sashti, Yamuna Chhath) as unused data",
     _JSON,
     _JSON_NAMES,
     "Skanda and Yamuna",
     _JSON_T),
    ("#2048: the Diwali -> Chhath relation gets the retired 'day three of the four-day vrat' claim back",
     _JSON,
     _JSON_WHY,
     '"why": "Kartika Amavasya -> Kartika Shukla Shashthi, 6 tithis. Chhath\'s sandhya arghya is day three of the four-day vrat."',
     _JSON_T),
    ("#2048: the prompt and email table hands the prompt the row name instead of its note_en (chhath-puja included)",
     _FESTIVALS,
     '"note_en": _fest.note_en,',
     '"note_en": _fest.name_en,',
     _TABLE),
    ("#2048: the panchang date page prints the festival name instead of its note_en (chhath-puja included)",
     _PANCHANG,
     _NOTE_P,
     "<p class=\"text-sm sm:text-base text-bhagya-ink leading-relaxed\">{{ festival.name_en }}</p>",
     _PAGE),
    ("#2048: the panchang date page stops printing note_en at all (the dependency the chhath-puja acceptance tests read)",
     _PANCHANG,
     _NOTE_P,
     "<p class=\"text-sm sm:text-base text-bhagya-ink leading-relaxed\">{{ festival.name_hi }}</p>",
     _PTEMPLATE),
    ("#2048: the festivals card prints the note where its significance belongs (chhath-puja included)",
     _CARD_T,
     _SIG_P,
     '<p class="text-sm sm:text-base text-bhagya-ink leading-relaxed">{{ f.note }}</p>',
     _CARD),
    ("#2048: the festivals card prints the significance where its observance belongs (chhath-puja included)",
     _CARD_T,
     _OBS_P,
     '<p class="text-sm sm:text-base text-bhagya-ink leading-relaxed">{{ f.significance }}</p>',
     _CARD),
    ("#2048: the festivals card stops printing the almanac-reckoning window (chhath-puja included)",
     _CARD_T,
     _WIN_SPAN,
     "almanac reckoning: {{ f.rule }}",
     _CARD),
    ("#2048: the festivals card prints the English note where the Hindi one belongs (chhath-puja included)",
     _CARD_T,
     _NOTE_CARD,
     'leading-relaxed font-semibold" {% if lang == "hi" %}lang="hi"{% endif %}>{{ f.significance }}</p>',
     _CARD_HI),
]
