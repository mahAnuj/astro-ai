"""#2048 slice 32: the govardhan-puja registry row stops asserting what no held source carries.

Each row restores one pre-fix string, or deletes one kept sentence or attribution, or moves a date, or adds a word the rule gate
reads, and names the test in tests/test_festival_copy_2048_govardhan.py that must go red. The note_en / note_hi rows are the ones that
reach the rashifal prompt, the daily email and /panchang/<date> (llm.py reads only those); the last rows break the panchang and
festivals templates that print the copy to the visitor.

The Govardhan row of 2026_12_11_1778_festival_copy_slice3.py ('a lesson often drawn') is re-pointed there at the new significance, not moved
here: the old anchor no longer exists once the significance is replaced. The row's closing literal is `"this card gives none."` on its own line (as Narak's row wraps), so the
2026_12_11_1779_festival_copy_slice4.py anchor on `"so this card gives none."` still matches the Mahalaya row only.
The significance's numbering sentence reads "numbered from the waxing fortnight", not "the classical table's numbering": the standing rule
of tests/test_festival_copy_1778.py (no row says "classical") is not narrowed, and two rows restore the old wording against it.
Every anchor below is pinned to text only the govardhan row carries; `observance=` is shared by several rows, so its anchor runs on
into the comment block that opens the bhai-dooj row (slice 33 put one there), and the significance tail anchors start at
Govardhan's own "Amavasya. A tithi can begin" because the bhai-dooj row repeats the rest of that sentence word for word."""

_REG = "src/astro_ai/festival_registry.py"
_JSON = "tests/festival_dates_expected.json"
_PANCHANG = "src/astro_ai/templates/panchang.html"
_FESTIVALS = "src/astro_ai/festivals.py"
_CARD_T = "src/astro_ai/templates/festivals_index.html"
_T = "tests/test_festival_copy_2048_govardhan.py"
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

_NOTE = 'note_en="Listed by Drik Panchang (New Delhi): the Pratipada (1st) tithi of the Shukla paksha, the tithi after Amavasya.",'
_NOTE_HI = 'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की प्रतिपदा तिथि, अमावस्या के बाद की तिथि।",'
_RULE_LINE = 'rule="Kartika Shukla Pratipada, as listed by Drik Panchang (New Delhi)",'
_WIN = 'observance_window="Pratipada tithi, as listed by Drik Panchang (New Delhi)",'
_SIG_HEAD = (
    '"Pratipada is the first tithi of the waxing Shukla paksha, the 1st of the 30 tithis "\n'
    '            "when a lunar month is numbered from the waxing fortnight, and the tithi after Amavasya. A tithi can begin "\n'
)
# The tail of the significance is shared word for word with the bhai-dooj row (slice 33), so these anchors start at the one
# word that differs, Govardhan's "Amavasya. A tithi can begin", and run on from there.
_SIG_PRE = (
    'Amavasya. A tithi can begin "\n'
    '            "partway through one civil day and end partway through the next, so the day listed "\n'
    '            '
)
_SIG_HERE = (
    '"here and the day on which the tithi is running at sunrise need not be the same: "\n'
    '            "Drik Panchang (New Delhi) lists this day on 18 October 2028, while this site\'s New "\n'
    '            "Delhi sunrise count finds Amavasya running at sunrise on 18 October 2028 and Dwitiya "\n'
    '            "on 19 October, with no sunrise inside the Pratipada between them. "\n'
)
_SIG_DIFF = _SIG_PRE + _SIG_HERE
_SIG_NO_SOURCE = (
    _SIG_PRE + _SIG_HERE +
    '            "We cite no source for the customs of this day, so "\n'
    '            "this card gives none."\n'
)
# `observance=` is shared by several rows, so the anchor runs on into the comment block that opens the bhai-dooj row.
_BD_OPEN = '    ),\n    # verified 2026-12-23 · Drik Panchang, New Delhi (geoname-id 1261481) — the monthly calendar\n    # page for October 2027 prints "Bhaiya Dooj'
_OBS = (
    'observance="We cite no source for how this day is observed, so this card does not say.",\n'
    + _BD_OPEN
)
_DATES = 'dates={2026: "2026-11-10", 2027: "2027-10-30", 2028: "2028-10-18"},\n        rule="Kartika Shukla Pratipada'
_NAME_HI = 'name_hi="गोवर्धन पूजा",'
_JSON_WIN = '"observance_window": "Pratipada tithi, as listed by Drik Panchang (New Delhi)",'
_JSON_RULE = '"rule": "Kartika Shukla Pratipada, as listed by Drik Panchang (New Delhi)",'
_JSON_NOTE = "and DISAGREES in 2028: Pratipada has no sunrise (kshaya)"
_NOTE_P = "<p class=\"text-sm sm:text-base text-bhagya-ink leading-relaxed\">{{ festival.note_en }}</p>"
_SIG_P = '<p class="text-sm sm:text-base text-bhagya-ink leading-relaxed">{{ f.significance }}</p>'
_OBS_P = '<p class="text-sm sm:text-base text-bhagya-ink leading-relaxed">{{ f.observance }}</p>'
_WIN_SPAN = "almanac reckoning: {{ f.observance_window }}"
_NOTE_CARD = 'leading-relaxed font-semibold" {% if lang == "hi" %}lang="hi"{% endif %}>{{ f.note }}</p>'

MUTATIONS = [
    ("#2048: govardhan note_en says 'The day Krishna lifted Mt Govardhan — honour cows, prepare annakut' again",
     _REG,
     _NOTE,
     'note_en="The day Krishna lifted Mt Govardhan — honour cows, prepare annakut (mountain of food).",',
     _COPY),
    ("#2048: govardhan note_en drops 'Listed by Drik Panchang (New Delhi):' so the date is no longer attributed",
     _REG,
     _NOTE,
     'note_en="The Pratipada (1st) tithi of the Shukla paksha, the tithi after Amavasya.",',
     _COPY),
    ("#2048: govardhan note_en claims 'the day after Diwali' again (false in 2026: Diwali 8 Nov, this day 10 Nov)",
     _REG,
     _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Pratipada (1st) tithi of the Shukla paksha, the day after Diwali.",',
     _COPY),
    ("#2048: govardhan note_en names the festival story (Krishna) in a Drik-attributed note",
     _REG,
     _NOTE,
     'note_en="Listed by Drik Panchang (New Delhi): the Pratipada (1st) tithi of the Shukla paksha, when Krishna lifted the hill.",',
     _BANNED),
    ("#2048: govardhan note_en opens with the festival's own name",
     _REG,
     _NOTE,
     'note_en="Govardhan Puja, listed by Drik Panchang (New Delhi): the Pratipada (1st) tithi of the Shukla paksha, the tithi after Amavasya.",',
     _ECHO),
    ("#2048: govardhan note_hi says 'the day Krishna lifted the Govardhan mountain, honour cows, annakut' again",
     _REG,
     _NOTE_HI,
     'note_hi="जिस दिन कृष्ण ने गोवर्धन पर्वत उठाया — गायों का सम्मान, अन्नकूट तैयार करें।",',
     _HI),
    ("#2048: govardhan note_hi drops the 'दृक पंचांग (नई दिल्ली)' attribution",
     _REG,
     _NOTE_HI,
     'note_hi="शुक्ल पक्ष की प्रतिपदा तिथि, अमावस्या के बाद की तिथि।",',
     _HI),
    ("#2048: govardhan note_hi loses its closing danda",
     _REG,
     _NOTE_HI,
     'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की प्रतिपदा तिथि, अमावस्या के बाद की तिथि",',
     _HI),
    ("#2048: govardhan note_hi gains Latin letters (Krishna written out) in a Hindi note",
     _REG,
     _NOTE_HI,
     'note_hi="दृक पंचांग (नई दिल्ली) में सूचीबद्ध — शुक्ल पक्ष की प्रतिपदा तिथि, अमावस्या के बाद की तिथि। Govardhan",',
     _HI),
    ("#2048: govardhan rule reads 'Kartika Shukla Pratipada' with no Drik attribution again",
     _REG,
     _RULE_LINE,
     'rule="Kartika Shukla Pratipada",',
     _COPY),
    ("#2048: govardhan rule gains 'Amavasya', so verify_lunar_observances Gate B would read the row against the sunrise rule",
     _REG,
     _RULE_LINE,
     'rule="Kartika Shukla Pratipada after Amavasya, as listed by Drik Panchang (New Delhi)",',
     _RULE),
    ("#2048: govardhan rule gains 'Purnima' (the other word Gate B keys on)",
     _REG,
     _RULE_LINE,
     'rule="Kartika Shukla Pratipada (purnimanta Purnima count), as listed by Drik Panchang (New Delhi)",',
     _RULE),
    ("#2048: govardhan window is 'sunrise' again (Gate B would tighten it to offset 0 and Drik's 2028 date is not the sunrise day)",
     _REG,
     _WIN,
     'observance_window="sunrise",',
     _COPY),
    ("#2048: govardhan window starts 'sunrise, Pratipada prevailing' (a date selector, not the Drik attribution)",
     _REG,
     _WIN,
     'observance_window="sunrise, Pratipada prevailing",',
     _RULE),
    ("#2048: govardhan window reads as a worship time again ('Govardhan puja at sunrise')",
     _REG,
     _WIN,
     'observance_window="Pratipada tithi, as listed by Drik Panchang (New Delhi), puja at sunrise",',
     _RULE),
    ("#2048: govardhan significance has the 'falls ... the day after Diwali' opening and Krishna story again",
     _REG,
     _SIG_HEAD,
     '"Govardhan Puja falls on the first tithi of Kartika\'s bright fortnight, the day after Diwali. It remembers Krishna "\n'
     '            "lifting Mount Govardhan on one finger for seven days to shelter Braj from Indra\'s rain. A tithi can begin "\n',
     _BANNED),
    ("#2048: govardhan significance drops 'the tithi after Amavasya'",
     _REG,
     _SIG_HEAD,
     '"Pratipada is the first tithi of the waxing Shukla paksha, the 1st of the 30 tithis "\n'
     '            "when a lunar month is numbered from the waxing fortnight. A tithi can begin "\n',
     _COPY),
    ("#2048: govardhan significance borrows a 'classical instruction' for Annakut beside the numbering",
     _REG,
     _SIG_HEAD,
     '"Pratipada is the first tithi of the waxing Shukla paksha, the 1st of the 30 tithis "\n'
     '            "when a lunar month is numbered from the waxing fortnight, and the tithi after Amavasya; the classical instruction is Annakut. A tithi can begin "\n',
     _CLASSICAL),
    ("#2048: govardhan significance goes back to 'the classical table's numbering' (the wording the standing rule of #1778 does not allow in a row)",
     _REG,
     _SIG_HEAD,
     '"Pratipada is the first tithi of the waxing Shukla paksha, the 1st of the 30 tithis "\n'
     '            "in the classical table\'s numbering, and the tithi after Amavasya. A tithi can begin "\n',
     _STANDING),
    ("#2048: govardhan significance goes back to 'the classical table's numbering' (the row's own test names the reworded sentence)",
     _REG,
     _SIG_HEAD,
     '"Pratipada is the first tithi of the waxing Shukla paksha, the 1st of the 30 tithis "\n'
     '            "in the classical table\'s numbering, and the tithi after Amavasya. A tithi can begin "\n',
     _COPY),
    ("#2048: govardhan significance drops the sentence that the listed day and the sunrise day need not be the same",
     _REG,
     _SIG_DIFF,
     _SIG_PRE + '"here and the day on which the tithi is running at sunrise are the same. "\n',
     _COPY),
    ("#2048: govardhan significance drops the 'we cite no source' sentence",
     _REG,
     _SIG_NO_SOURCE,
     _SIG_PRE + _SIG_HERE + '            "Annakut is offered."\n',
     _BANNED),
    ("#2048: govardhan significance ends at the convention sentence (the no-source line deleted)",
     _REG,
     _SIG_NO_SOURCE,
     _SIG_PRE + _SIG_HERE + '            "Nothing more."\n',
     _COPY),
    ("#2048: govardhan observance has the cowdung hill / parikrama / fifty-six dishes custom again",
     _REG,
     _OBS,
     'observance="A small hill of cowdung or earth is shaped in the courtyard and worshipped with parikrama; fifty-six dishes '
     'are offered.",\n' + _BD_OPEN,
     _BANNED),
    ("#2048: govardhan observance says 'It is a day of feeding, not of fasting' (a negative prescription with no source)",
     _REG,
     _OBS,
     'observance="It is a day of feeding, not of fasting.",\n' + _BD_OPEN,
     _COPY),
    ("#2048: govardhan 2028 date moves to the sunrise day 2028-10-19 (the product call, not made here)",
     _REG,
     _DATES,
     'dates={2026: "2026-11-10", 2027: "2027-10-30", 2028: "2028-10-19"},\n        rule="Kartika Shukla Pratipada',
     _FROZEN),
    ("#2048: govardhan 2027 date moves to Diwali's day 2027-10-29",
     _REG,
     _DATES,
     'dates={2026: "2026-11-10", 2027: "2027-10-29", 2028: "2028-10-18"},\n        rule="Kartika Shukla Pratipada',
     _FROZEN),
    ("#2048: govardhan name_hi loses 'पूजा'",
     _REG,
     _NAME_HI,
     'name_hi="गोवर्धन",',
     _FROZEN),
    ("#2048: the expected table keeps the old govardhan window, so JSON and registry diverge",
     _JSON,
     _JSON_WIN,
     '"observance_window": "sunrise",',
     _JSON_T),
    ("#2048: the expected table keeps the old govardhan rule, so JSON and registry diverge",
     _JSON,
     _JSON_RULE,
     '"rule": "Kartika Shukla Pratipada",',
     _JSON_T),
    ("#2048: the expected table's govardhan note stops recording the 2028 kshaya disagreement",
     _JSON,
     _JSON_NOTE,
     "and agrees in 2028 too",
     _JSON_T),
    ("#2048: the prompt and email table hands the prompt the row name instead of its note_en (govardhan included)",
     _FESTIVALS,
     '"note_en": _fest.note_en,',
     '"note_en": _fest.name_en,',
     _TABLE),
    ("#2048: the panchang date page prints the festival name instead of its note_en",
     _PANCHANG,
     _NOTE_P,
     "<p class=\"text-sm sm:text-base text-bhagya-ink leading-relaxed\">{{ festival.name_en }}</p>",
     _PAGE),
    ("#2048: the panchang date page stops printing note_en at all (the dependency the acceptance tests read)",
     _PANCHANG,
     _NOTE_P,
     "<p class=\"text-sm sm:text-base text-bhagya-ink leading-relaxed\">{{ festival.name_hi }}</p>",
     _PTEMPLATE),
    ("#2048: the festivals card prints the note where its significance belongs",
     _CARD_T,
     _SIG_P,
     '<p class="text-sm sm:text-base text-bhagya-ink leading-relaxed">{{ f.note }}</p>',
     _CARD),
    ("#2048: the festivals card prints the significance where its observance belongs",
     _CARD_T,
     _OBS_P,
     '<p class="text-sm sm:text-base text-bhagya-ink leading-relaxed">{{ f.significance }}</p>',
     _CARD),
    ("#2048: the festivals card stops printing the almanac-reckoning window",
     _CARD_T,
     _WIN_SPAN,
     "almanac reckoning: {{ f.rule }}",
     _CARD),
    ("#2048: the festivals card prints the English note where the Hindi one belongs",
     _CARD_T,
     _NOTE_CARD,
     'leading-relaxed font-semibold" {% if lang == "hi" %}lang="hi"{% endif %}>{{ f.significance }}</p>',
     _CARD_HI),
]
