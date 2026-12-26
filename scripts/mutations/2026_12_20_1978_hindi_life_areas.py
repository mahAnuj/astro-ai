"""#1978: the six life-area blocks on /hi/learn/rashifal-2027/.

Each row breaks one claim a Hindi block makes (a house moved, a date moved, a planet's 'पूरे वर्ष' cut, a gloss word the
ruling does not carry, a barred outcome word, an id that would collide with the table's row ids, a second accordion in the
article, an area word where the ruling bars one) and names the test in tests/test_rashifal_2027_hi_claims.py that must go
red. The Hindi blocks are read by no article-dates gate, so these rows are the proof that the Hindi tests can fail on them,
not an assumption that they can.

#2073 (Hindi slice) rebuilt the blocks: a block is now 2-4 plain sentences with one closed Source fold, and the legacy
placement-and-verdict paragraph, the 'nothing to report' sentence, the per-sign caveat and the Marriage-count paragraph are
gone. Rows that tested a claim still made were RE-ANCHORED on the new text. Rows whose claim no longer exists were retired, each
with its reason, never deleted to pass the pre-flight:
  * 'Aries's Career block counts Jupiter favourable in the 6th house' (a verdict printed in a block): a reading prints no
    verdict now; the table's verdicts are pinned by test_every_hindi_saturn_and_jupiter_period_matches_the_ephemeris and
    test_the_hindi_table_says_what_the_english_table_says, and the summary's counts by
    test_twelve_summaries_have_four_sentences_with_the_counts_and_dates_the_tables_give.
  * the three 'nothing to report' rows (Aries Marriage x2, Gemini Health) and 'Taurus's Career stops being empty' kept in its
    new form below: the sentence is replaced by an aspect sentence (and, on 8 blocks, the rest sentence, which
    scripts/mutations/2026_12_22_2073_hindi_readings.py breaks).
  * 'the page says 5 of 12 signs have nothing in the 7th': the Marriage-count paragraph is gone.
  * the two 'drops the caveat' rows: the caveat is gone; the same two tests are now broken by dropping the disclosure from one
    Source summary."""

_H = "src/astro_ai/templates/hi/rashifal-2027-planets.html"

_STRUCTURE = "test_hindi_area_folds_are_twelve_in_order_each_after_its_own_sign_with_six_headings"
_RECOMPUTE = "test_every_hindi_area_placement_and_verdict_is_recomputed_from_the_ephemeris"
_EMPTY = "test_hindi_nothing_to_report_is_exactly_the_auditors_nineteen_blocks_and_marriage_says_six"
_TYPED = "test_three_typed_hindi_area_blocks_equal_the_auditor_table"
_GLOSS = "test_hindi_area_gloss_words_are_the_auditors_ruling_in_key_order_and_nothing_else"
_FIXED = "test_hindi_area_fixed_strings_appear_exactly_as_often_as_they_should"
_WORDS = "test_no_area_or_gloss_word_in_any_hindi_per_sign_paragraph_or_elsewhere_in_the_section"
_BARRED = "test_no_barred_hindi_wording_in_the_life_area_section"
_WORDING = "test_hindi_wording_no_luck_remedy_career_or_auspiciousness_stem"

_CAVEAT = ("नीचे का हर आकलन शास्त्रीय तालिका द्वारा ग्रह के भाव का आकलन है, उस क्षेत्र के बारे में कथन नहीं।")
_SUMMARY = '<summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">छह जीवन क्षेत्र</summary>\n'
_H3_ARIES = '<h3 class="font-marcellus text-xl text-bhagya-ink mt-4 mb-1">मेष राशि</h3>'
_H4 = '<h4 class="font-semibold text-bhagya-ink mt-4 mb-1">'
_EMPTY_TAIL = "इसलिए इसके लिए बताने को कुछ नहीं है। यह पृष्ठ केवल इन्हीं चार ग्रहों को गिनता है।</p>"

_SRC = ('</p>\n    <details class="mb-2">\n      <summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">'
        'स्रोत (हिंदी अनुवाद)</summary>\n      ')
_ARIES_CAREER_J6 = ("आपकी चंद्र राशि से गिने भाव 6 में गुरु 26 नवंबर से है; शास्त्रीय ग्रंथ इसे उदासी और अप्रसन्नता से जोड़ता है।")
_P4 = "जिनका यहाँ उपयोग नहीं किया गया है।"

MUTATIONS = [
    ("#2073 hi: Aries's Career block gives Jupiter in the 6th the clause of the 2nd ('profit and gains'), a swapped polarity",
     _H,
     _ARIES_CAREER_J6 + " आपकी चंद्र राशि से गिने भाव 10 में राहु",
     "आपकी चंद्र राशि से गिने भाव 6 में गुरु 26 नवंबर से है; शास्त्रीय ग्रंथ इसे मुनाफ़ा और धन में लाभ से जोड़ता है। आपकी चंद्र राशि से गिने भाव 10 में राहु",
     "test_all_72_blocks_parse_back_to_the_oracle_items_with_the_typed_clauses"),
    ("#1978 hi: Gemini's Career block puts Saturn in the 11th house for the stretch it spends in the 10th",
     _H,
     "<p>आपकी चंद्र राशि से गिने भाव 10 में शनि 3 जून तक और 20 अक्टूबर से है; शास्त्रीय ग्रंथ इसे धन की हानि से जोड़ता है। गुरु की दृष्टि",
     "<p>आपकी चंद्र राशि से गिने भाव 11 में शनि 3 जून तक और 20 अक्टूबर से है; शास्त्रीय ग्रंथ इसे धन की हानि से जोड़ता है। गुरु की दृष्टि",
     _RECOMPUTE),
    ("#1978 hi: Gemini's Marriage block says Saturn looks at the 8th house, and the typed Hindi block says the 7th",
     _H,
     "<p>शनि की दृष्टि आपकी चंद्र राशि से गिने भाव 7 (विवाह) पर 3 जून तक और 20 अक्टूबर से भी रहती है: शनि अनुशासन और देरी का प्रतीक है; "
     "इस भाव से जुड़े विषय अधिक धीमी गति से आगे बढ़ सकते हैं। गुरु की दृष्टि आपकी चंद्र राशि से गिने भाव 7 (विवाह) पर 25 जनवरी तक",
     "<p>शनि की दृष्टि आपकी चंद्र राशि से गिने भाव 8 (विवाह) पर 3 जून तक और 20 अक्टूबर से भी रहती है: शनि अनुशासन और देरी का प्रतीक है; "
     "इस भाव से जुड़े विषय अधिक धीमी गति से आगे बढ़ सकते हैं। गुरु की दृष्टि आपकी चंद्र राशि से गिने भाव 7 (विवाह) पर 25 जनवरी तक",
     _TYPED),
    ("#1978 hi: Gemini's Family block moves Jupiter's 4th-house stretch to 26 October, a date no ingress supports",
     _H,
     "आपकी चंद्र राशि से गिने भाव 4 में गुरु 26 नवंबर से है; शास्त्रीय ग्रंथ इसे हानि और व्यय के रूप में धन के बाहर जाने से जोड़ता है। "
     "आपकी चंद्र राशि से गिने भाव 2 में केतु",
     "आपकी चंद्र राशि से गिने भाव 4 में गुरु 26 अक्टूबर से है; शास्त्रीय ग्रंथ इसे हानि और व्यय के रूप में धन के बाहर जाने से जोड़ता है। "
     "आपकी चंद्र राशि से गिने भाव 2 में केतु",
     _RECOMPUTE),
    ("#1978 hi: Libra's Career block loses 'पूरे वर्ष' on its node sentence",
     _H,
     "आपकी चंद्र राशि से गिने भाव 10 में केतु पूरे वर्ष है; शास्त्रीय ग्रंथ की राहु और केतु की एक ही सूची इसे दूसरों के साथ मनमुटाव से जोड़ती है।",
     "आपकी चंद्र राशि से गिने भाव 10 में केतु है; शास्त्रीय ग्रंथ की राहु और केतु की एक ही सूची इसे दूसरों के साथ मनमुटाव से जोड़ती है।",
     _RECOMPUTE),
    ("#1978 hi: Taurus's Career block stops being aspect-only: a block with no occupation is not on the auditor's list of nineteen",
     _H,
     '<h4 class="font-semibold text-bhagya-ink mt-4 mb-1">व्यवसाय (चंद्र राशि से भाव 10 और 6)</h4>\n    <p>शनि की दृष्टि आपकी चंद्र राशि से गिने भाव 6 '
     '(सेवा, स्वास्थ्य) पर 3 जून से 20 अक्टूबर तक भी रहती है',
     '<h4 class="font-semibold text-bhagya-ink mt-4 mb-1">व्यवसाय (चंद्र राशि से भाव 10 और 6)</h4>\n    <p>आपकी चंद्र राशि से गिने भाव 10 में शनि '
     '3 जून से 20 अक्टूबर तक है; शास्त्रीय ग्रंथ इसे धन की हानि से जोड़ता है। शनि की दृष्टि आपकी चंद्र राशि से गिने भाव 6 '
     '(सेवा, स्वास्थ्य) पर 3 जून से 20 अक्टूबर तक भी रहती है',
     _EMPTY),
    ("#1978 hi: Aries's first Source fold drops '(हिंदी अनुवाद)' from its summary",
     _H,
     "सहायक माना जाता है।</p>\n    <details class=\"mb-2\">\n      <summary class=\"cursor-pointer py-2 "
     "font-semibold text-bhagya-ink\">स्रोत (हिंदी अनुवाद)</summary>\n      <p>शास्त्रीय ग्रंथ में भाव 6 में गुरु का फल \"शोक और संताप\" बताया गया है। "
     "यह ग्रंथ पूरे भाव के लिए एक ही फल देता है, हर क्षेत्र के लिए अलग नहीं।</p>\n      <p>शास्त्रीय ग्रंथ में राहु और केतु की एक ही सूची भाव 10",
     "सहायक माना जाता है।</p>\n    <details class=\"mb-2\">\n      <summary class=\"cursor-pointer py-2 "
     "font-semibold text-bhagya-ink\">स्रोत</summary>\n      <p>शास्त्रीय ग्रंथ में भाव 6 में गुरु का फल \"शोक और संताप\" बताया गया है। "
     "यह ग्रंथ पूरे भाव के लिए एक ही फल देता है, हर क्षेत्र के लिए अलग नहीं।</p>\n      <p>शास्त्रीय ग्रंथ में राहु और केतु की एक ही सूची भाव 10",
     _STRUCTURE),
    ("#1978 hi: Aries's first Source fold drops '(हिंदी अनुवाद)', and the page then carries it 71 times, not 72",
     _H,
     "सहायक माना जाता है।</p>\n    <details class=\"mb-2\">\n      <summary class=\"cursor-pointer py-2 "
     "font-semibold text-bhagya-ink\">स्रोत (हिंदी अनुवाद)</summary>\n      <p>शास्त्रीय ग्रंथ में भाव 6 में गुरु का फल \"शोक और संताप\" बताया गया है। "
     "यह ग्रंथ पूरे भाव के लिए एक ही फल देता है, हर क्षेत्र के लिए अलग नहीं।</p>\n      <p>शास्त्रीय ग्रंथ में राहु और केतु की एक ही सूची भाव 10",
     "सहायक माना जाता है।</p>\n    <details class=\"mb-2\">\n      <summary class=\"cursor-pointer py-2 "
     "font-semibold text-bhagya-ink\">स्रोत</summary>\n      <p>शास्त्रीय ग्रंथ में भाव 6 में गुरु का फल \"शोक और संताप\" बताया गया है। "
     "यह ग्रंथ पूरे भाव के लिए एक ही फल देता है, हर क्षेत्र के लिए अलग नहीं।</p>\n      <p>शास्त्रीय ग्रंथ में राहु और केतु की एक ही सूची भाव 10",
     _FIXED),
    ("#1978 hi: the key's Career line says 'प्रतिष्ठा' (status), a word the ruling does not carry",
     _H,
     "व्यवसाय: चंद्र राशि से भाव 10 (व्यवसाय, कर्म) और भाव 6 (सेवा)।",
     "व्यवसाय: चंद्र राशि से भाव 10 (व्यवसाय, प्रतिष्ठा) और भाव 6 (सेवा)।",
     _GLOSS),
    ("#1978 hi: the key's Health line adds 'रोग' (disease), a word in only one of the two sources",
     _H,
     "स्वास्थ्य: चंद्र राशि से भाव 1 (शरीर) और भाव 6 (स्वास्थ्य)।",
     "स्वास्थ्य: चंद्र राशि से भाव 1 (शरीर) और भाव 6 (स्वास्थ्य, रोग)।",
     _GLOSS),
    ("#1978 hi: the intro says what will happen ('होगा'), which the table does not",
     _H,
     _P4,
     "जिनका यहाँ उपयोग नहीं किया गया है, और आगे क्या होगा।",
     _BARRED),
    ("#1978 hi: a reading says 'अनुकूल नहीं के लिए' the area, a claim about the area",
     _H,
     _ARIES_CAREER_J6 + " आपकी चंद्र राशि से गिने भाव 10 में राहु",
     "आपकी चंद्र राशि से गिने भाव 6 में गुरु 26 नवंबर से है; शास्त्रीय ग्रंथ इसे उदासी और अप्रसन्नता से जोड़ता है। अनुकूल नहीं के लिए "
     "आपकी चंद्र राशि से गिने भाव 10 में राहु",
     _BARRED),
    ("#1978 hi: the intro reads the house as the reader's own ('आपके भाव 10'), which reads as the Lagna",
     _H,
     "और भाव आपकी चंद्र राशि से गिने जाते हैं, कुंडली के लग्न से नहीं।",
     "और आपके भाव 10 से गिने जाते हैं, कुंडली के लग्न से नहीं।",
     _BARRED),
    ("#1978 hi: Aries's Career heading says करियर, which is barred, instead of व्यवसाय",
     _H,
     _H4 + "व्यवसाय (चंद्र राशि से भाव 10 और 6)</h4>\n    <p>" + _ARIES_CAREER_J6,
     _H4 + "करियर (चंद्र राशि से भाव 10 और 6)</h4>\n    <p>" + _ARIES_CAREER_J6,
     _WORDING),
    ("#1978 hi: Aries's Career heading says करियर, and the structure test pins the six headings",
     _H,
     _H4 + "व्यवसाय (चंद्र राशि से भाव 10 और 6)</h4>\n    <p>" + _ARIES_CAREER_J6,
     _H4 + "करियर (चंद्र राशि से भाव 10 और 6)</h4>\n    <p>" + _ARIES_CAREER_J6,
     _STRUCTURE),
    ("#1978 hi: a reading names an area word ('परिवार') where only approved sentences, headings and the key may",
     _H,
     "आपकी चंद्र राशि से गिने भाव 4 में गुरु 25 जनवरी से 26 जून तक है; शास्त्रीय ग्रंथ इसे हानि और व्यय के रूप में धन के बाहर जाने से जोड़ता है। "
     "आपकी चंद्र राशि से गिने भाव 4 में केतु",
     "आपकी चंद्र राशि से गिने भाव 4 में परिवार गुरु 25 जनवरी से 26 जून तक है; शास्त्रीय ग्रंथ इसे हानि और व्यय के रूप में धन के बाहर जाने से जोड़ता है। "
     "आपकी चंद्र राशि से गिने भाव 4 में केतु",
     _WORDS),
    ("#1978 hi: Aries's h3 carries id=\"aries\", which the table row already owns (ids.count(slug) would be 2)",
     _H,
     _H3_ARIES,
     '<h3 id="aries" class="font-marcellus text-xl text-bhagya-ink mt-4 mb-1">मेष राशि</h3>',
     _STRUCTURE),
    ("#1978 hi: a thirteenth <details> is added inside the article, where only the twelve folds may sit",
     _H,
     '    <h2 class="font-marcellus text-2xl text-bhagya-ink pt-4">आगे कहाँ</h2>',
     '    <details class="group"><summary>x</summary><p>x</p></details>\n'
     '    <h2 class="font-marcellus text-2xl text-bhagya-ink pt-4">आगे कहाँ</h2>',
     _STRUCTURE),
]
