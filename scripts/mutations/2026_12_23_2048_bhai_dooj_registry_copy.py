"""#2048 slice 33: the bhai-dooj registry row stops asserting what no held source carries.

Each row restores one pre-fix string, or deletes one kept sentence or attribution, or moves a date, or adds a word the rule gate
reads, and names the test in tests/test_festival_copy_2048_bhai_dooj.py that must go red. The note_en / note_hi rows are the ones that
reach the rashifal prompt, the daily email and /panchang/<date> (llm.py reads only those); the last rows break the panchang and
festivals templates that print the copy to the visitor.

The significance tail ("A tithi can begin ... this card gives none.") is shared word for word with the govardhan row, so the anchors
that touch it start at the bhai-dooj row's own "Pratipada. A tithi can begin" and run on from there; the govardhan file anchors on
its own "Amavasya. A tithi can begin" for the same reason. `observance=` is shared by several rows, so its anchor runs on into the
comment block that opens the chhath-puja row (its first two lines, which only that comment carries). Every other anchor is pinned to text only the bhai-dooj row carries."""

_REG = "src/astro_ai/festival_registry.py"
_JSON = "tests/festival_dates_expected.json"
_PANCHANG = "src/astro_ai/templates/panchang.html"
_FESTIVALS = "src/astro_ai/festivals.py"
_CARD_T = "src/astro_ai/templates/festivals_index.html"
_T = "tests/test_festival_copy_2048_bhai_dooj.py"
_COPY = "test_the_row_carries_the_exact_new_english_copy"
_HI = "test_the_hindi_note_is_exact_devanagari_attributed_and_ends_in_a_danda"
_BANNED = "test_no_banned_phrase_survives_in_any_user_facing_field"
_CLASSICAL = "test_no_field_of_the_row_says_classical"
_STANDING = "test_no_festival_row_says_classical_or_prescribed"
_RULE = "test_the_rule_names_neither_purnima_nor_amavasya"
_ECHO = "test_the_note_does_not_open_with_the_festival_name"
_FROZEN = "test_the_name_dates_and_priority_are_unchanged"
_JSON_T = "test_the_json_fixture_agrees_with_the_registry"
_TABLE = "test_the_prompt_and_email_table_carries_the_new_notes_on_all_three_dates"
_PAGE = "test_acceptance_the_panchang_date_page_shows_the_new_note_and_none_of_the_old"
_PTEMPLATE = "test_the_panchang_template_still_prints_the_note"
_CARD = "test_the_festivals_card_renders_the_new_text_and_not_the_old"
_CARD_HI = "test_the_hindi_festivals_card_renders_the_new_note_and_not_the_old"

_NOTE = 'note_en="Listed by Drik Panchang (New Delhi): the Dwitiya (2nd) tithi of the Shukla paksha, the tithi after Pratipada.",'
_NOTE_HI = 'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की द्वितीया तिथि, प्रतिपदा के बाद की तिथि।",'
_RULE_LINE = 'rule="Kartika Shukla Dwitiya, as listed by Drik Panchang (New Delhi)",'
_WIN = 'observance_window="Dwitiya tithi, as listed by Drik Panchang (New Delhi)",'
_SIG_HEAD = (
    '"Dwitiya is the second tithi of the waxing Shukla paksha, the 2nd of the 30 tithis "\n'
    '            "when a lunar month is numbered from the waxing fortnight, and the tithi after Pratipada. A tithi can begin "\n'
)
_SIG_PRE = (
    'Pratipada. A tithi can begin "\n'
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
    '    ),\n    # verified 2026-12-23 · Drik Panchang, New Delhi (geoname-id 1261481) — the monthly calendar\n'
    '    # pages print "Chhath Puja'
)
_OBS_TAIL = '    ),\n    # verified 2026-12-23 · Drik Panchang, New Delhi (geoname-id 1261481) — the monthly calendar\n    # pages print "Chhath Puja'
_DATES = 'dates={2026: "2026-11-11", 2027: "2027-10-31", 2028: "2028-10-19"},\n        rule="Kartika Shukla Dwitiya'
_NAME_HI = 'name_hi="भाई दूज",'
_JSON_WIN = '"observance_window": "Dwitiya tithi, as listed by Drik Panchang (New Delhi)",'
_JSON_RULE = '"rule": "Kartika Shukla Dwitiya, as listed by Drik Panchang (New Delhi)",'
_JSON_NOTE = "agrees in all three years (sunrise tithi index 1 on each, no kshaya)"
_NOTE_P = "<p class=\"text-sm sm:text-base text-bhagya-ink leading-relaxed\">{{ festival.note_en }}</p>"
_SIG_P = '<p class="text-sm sm:text-base text-bhagya-ink leading-relaxed">{{ f.significance }}</p>'
_OBS_P = '<p class="text-sm sm:text-base text-bhagya-ink leading-relaxed">{{ f.observance }}</p>'
_WIN_SPAN = "almanac reckoning: {{ f.observance_window }}"
_NOTE_CARD = 'leading-relaxed font-semibold" {% if lang == "hi" %}lang="hi"{% endif %}>{{ f.note }}</p>'

MUTATIONS = [
    ("#2048: bhai-dooj note_en says 'Sisters apply tilak on brothers' foreheads ... Brothers gift in return' again",
     _REG,
     _NOTE,
     'note_en="Sisters apply tilak on brothers\' foreheads, pray for their long life. Brothers gift in return.",',
     _COPY),
    ("#2048: bhai-dooj note_en drops 'Listed by Drik Panchang (New Delhi):' so the date is no longer attributed",
     _REG,
     _NOTE,
     'note_en="The Dwitiya (2nd) tithi of the Shukla paksha, the tithi after Pratipada.",',
     _COPY),
    ("#2048: bhai-dooj note_en says it closes the five days of Diwali again",
     _REG,
     _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Dwitiya (2nd) tithi of the Shukla paksha, closing the five days of Diwali.",',
     _BANNED),
    ("#2048: bhai-dooj note_en names the rite (sisters apply tilak) in a Drik-attributed note",
     _REG,
     _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Dwitiya (2nd) tithi of the Shukla paksha, when sisters apply tilak.",',
     _BANNED),
    ("#2048: bhai-dooj note_en opens with the festival's own name",
     _REG,
     _NOTE,
     'note_en="Bhai Dooj, listed by Drik Panchang (New Delhi): the Dwitiya (2nd) tithi of the Shukla paksha, the tithi after Pratipada.",',
     _ECHO),
    ("#2048: bhai-dooj note_hi says 'बहनें भाई के माथे पर तिलक लगाती हैं' again",
     _REG,
     _NOTE_HI,
     'note_hi="बहनें भाई के माथे पर तिलक लगाती हैं, उनकी दीर्घायु की प्रार्थना। भाई बदले में उपहार देते हैं।",',
     _HI),
    ("#2048: bhai-dooj note_hi drops the 'दृक पंचांग (नई दिल्ली)' attribution",
     _REG,
     _NOTE_HI,
     'note_hi="शुक्ल पक्ष की द्वितीया तिथि, प्रतिपदा के बाद की तिथि।",',
     _HI),
    ("#2048: bhai-dooj note_hi loses its closing danda",
     _REG,
     _NOTE_HI,
     'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की द्वितीया तिथि, प्रतिपदा के बाद की तिथि",',
     _HI),
    ("#2048: bhai-dooj note_hi gains Latin letters (Yamuna written out) in a Hindi note",
     _REG,
     _NOTE_HI,
     'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की द्वितीया तिथि, प्रतिपदा के बाद की तिथि। Yamuna",',
     _HI),
    ("#2048: bhai-dooj note_hi names the rite (तिलक) in a Drik-attributed note",
     _REG,
     _NOTE_HI,
     'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की द्वितीया तिथि, जब बहनें तिलक लगाती हैं।",',
     _BANNED),
    ("#2048: bhai-dooj rule reads 'Kartika Shukla Dwitiya' with no Drik attribution again",
     _REG,
     _RULE_LINE,
     'rule="Kartika Shukla Dwitiya",',
     _COPY),
    ("#2048: bhai-dooj rule gains 'Amavasya', so verify_lunar_observances Gate B would read the row against the sunrise rule",
     _REG,
     _RULE_LINE,
     'rule="Kartika Shukla Dwitiya after Amavasya, as listed by Drik Panchang (New Delhi)",',
     _RULE),
    ("#2048: bhai-dooj rule gains 'Purnima' (the other word Gate B keys on)",
     _REG,
     _RULE_LINE,
     'rule="Kartika Shukla Dwitiya (purnimanta Purnima count), as listed by Drik Panchang (New Delhi)",',
     _RULE),
    ("#2048: bhai-dooj window is 'aparahna' again (0 corpus hits for the term)",
     _REG,
     _WIN,
     'observance_window="aparahna",',
     _COPY),
    ("#2048: bhai-dooj window starts 'sunrise, Dwitiya prevailing' (a date selector, not the Drik attribution)",
     _REG,
     _WIN,
     'observance_window="sunrise, Dwitiya prevailing",',
     _RULE),
    ("#2048: bhai-dooj window names the aparahna hours again beside the Drik attribution",
     _REG,
     _WIN,
     'observance_window="Dwitiya tithi, as listed by Drik Panchang (New Delhi), aparahna",',
     _RULE),
    ("#2048: bhai-dooj significance has the 'closes the five days of Diwali' opening and the Yamuna story again",
     _REG,
     _SIG_HEAD,
     '"Bhai Dooj falls on the second tithi of Kartika\'s bright fortnight and closes the five days of Diwali. The story "\n'
     '            "kept is of Yamuna receiving her brother Yama at her home. A tithi can begin "\n',
     _BANNED),
    ("#2048: bhai-dooj significance drops 'the tithi after Pratipada'",
     _REG,
     _SIG_HEAD,
     '"Dwitiya is the second tithi of the waxing Shukla paksha, the 2nd of the 30 tithis "\n'
     '            "when a lunar month is numbered from the waxing fortnight. A tithi can begin "\n',
     _COPY),
    ("#2048: bhai-dooj significance borrows a 'classical instruction' for the tilak beside the numbering",
     _REG,
     _SIG_HEAD,
     '"Dwitiya is the second tithi of the waxing Shukla paksha, the 2nd of the 30 tithis "\n'
     '            "when a lunar month is numbered from the waxing fortnight, and the tithi after Pratipada; the classical instruction is the tilak. A tithi can begin "\n',
     _CLASSICAL),
    ("#2048: bhai-dooj significance goes to 'the classical table's numbering' (the standing rule of #1778 does not allow it in a row)",
     _REG,
     _SIG_HEAD,
     '"Dwitiya is the second tithi of the waxing Shukla paksha, the 2nd of the 30 tithis "\n'
     '            "in the classical table\'s numbering, and the tithi after Pratipada. A tithi can begin "\n',
     _STANDING),
    ("#2048: bhai-dooj significance goes to 'the classical table's numbering' (the row's own test names the reworded sentence)",
     _REG,
     _SIG_HEAD,
     '"Dwitiya is the second tithi of the waxing Shukla paksha, the 2nd of the 30 tithis "\n'
     '            "in the classical table\'s numbering, and the tithi after Pratipada. A tithi can begin "\n',
     _COPY),
    ("#2048: bhai-dooj significance drops the sentence that the listed day and the sunrise day need not be the same",
     _REG,
     _SIG_DIFF,
     _SIG_PRE + '"here and the day on which the tithi is running at sunrise are the same. "\n',
     _COPY),
    ("#2048: bhai-dooj significance drops the 'we cite no source' sentence (a Raksha Bandhan comparison put in its place)",
     _REG,
     _SIG_NO_SOURCE,
     _SIG_PRE + _SIG_HERE + '            "Where Raksha Bandhan places the sister under her brother\'s protection, this turns it around."\n',
     _BANNED),
    ("#2048: bhai-dooj significance ends at the convention sentence (the no-source line deleted)",
     _REG,
     _SIG_NO_SOURCE,
     _SIG_PRE + _SIG_HERE + '            "Nothing more."\n',
     _COPY),
    ("#2048: bhai-dooj observance has the tilak / aarti / roli / gift custom again",
     _REG,
     _OBS,
     'observance="The tilak is applied in the aparahna hours. She performs aarti, marks his forehead with roli and rice, '
     'and he gives a gift in return.",\n' + _OBS_TAIL,
     _BANNED),
    ("#2048: bhai-dooj observance says 'Brothers without a sister go to a cousin's house' (a custom with no source)",
     _REG,
     _OBS,
     'observance="Brothers without a sister go to a cousin\'s house.",\n' + _OBS_TAIL,
     _COPY),
    ("#2048: bhai-dooj 2028 date moves to 2028-10-20",
     _REG,
     _DATES,
     'dates={2026: "2026-11-11", 2027: "2027-10-31", 2028: "2028-10-20"},\n        rule="Kartika Shukla Dwitiya',
     _FROZEN),
    ("#2048: bhai-dooj 2027 date moves to Govardhan's day 2027-10-30",
     _REG,
     _DATES,
     'dates={2026: "2026-11-11", 2027: "2027-10-30", 2028: "2028-10-19"},\n        rule="Kartika Shukla Dwitiya',
     _FROZEN),
    ("#2048: bhai-dooj name_hi loses 'दूज'",
     _REG,
     _NAME_HI,
     'name_hi="भाई",',
     _FROZEN),
    ("#2048: the expected table keeps the old bhai-dooj window, so JSON and registry diverge",
     _JSON,
     _JSON_WIN,
     '"observance_window": "aparahna",',
     _JSON_T),
    ("#2048: the expected table keeps the old bhai-dooj rule, so JSON and registry diverge",
     _JSON,
     _JSON_RULE,
     '"rule": "Kartika Shukla Dwitiya",',
     _JSON_T),
    ("#2048: the expected table's bhai-dooj note stops recording the sunrise-rule agreement",
     _JSON,
     _JSON_NOTE,
     "agrees in two of the three years",
     _JSON_T),
    ("#2048: the prompt and email table hands the prompt the row name instead of its note_en (bhai-dooj included)",
     _FESTIVALS,
     '"note_en": _fest.note_en,',
     '"note_en": _fest.name_en,',
     _TABLE),
    ("#2048: the panchang date page prints the festival name instead of its note_en (bhai-dooj included)",
     _PANCHANG,
     _NOTE_P,
     "<p class=\"text-sm sm:text-base text-bhagya-ink leading-relaxed\">{{ festival.name_en }}</p>",
     _PAGE),
    ("#2048: the panchang date page stops printing note_en at all (the dependency the bhai-dooj acceptance tests read)",
     _PANCHANG,
     _NOTE_P,
     "<p class=\"text-sm sm:text-base text-bhagya-ink leading-relaxed\">{{ festival.name_hi }}</p>",
     _PTEMPLATE),
    ("#2048: the festivals card prints the note where its significance belongs (bhai-dooj included)",
     _CARD_T,
     _SIG_P,
     '<p class="text-sm sm:text-base text-bhagya-ink leading-relaxed">{{ f.note }}</p>',
     _CARD),
    ("#2048: the festivals card prints the significance where its observance belongs (bhai-dooj included)",
     _CARD_T,
     _OBS_P,
     '<p class="text-sm sm:text-base text-bhagya-ink leading-relaxed">{{ f.significance }}</p>',
     _CARD),
    ("#2048: the festivals card stops printing the almanac-reckoning window (bhai-dooj included)",
     _CARD_T,
     _WIN_SPAN,
     "almanac reckoning: {{ f.rule }}",
     _CARD),
    ("#2048: the festivals card prints the English note where the Hindi one belongs (bhai-dooj included)",
     _CARD_T,
     _NOTE_CARD,
     'leading-relaxed font-semibold" {% if lang == "hi" %}lang="hi"{% endif %}>{{ f.significance }}</p>',
     _CARD_HI),
]
