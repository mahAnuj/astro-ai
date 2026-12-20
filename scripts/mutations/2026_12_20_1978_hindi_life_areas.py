"""#1978: the six life-area blocks on /hi/learn/rashifal-2027/.

Each row breaks one claim a Hindi block makes (a verdict flipped, a house moved, a date moved, the
"nothing to report" sentence cut, the caveat dropped, the Marriage count, a gloss word the ruling does
not carry, a barred outcome word, an id that would collide with the table's row ids, a second accordion in
the article, an area word where the ruling bars one) and names the test in
tests/test_rashifal_2027_hi_claims.py that must go red. The Hindi blocks are read by no article-dates gate,
so these rows are the proof that the Hindi tests can fail on them, not an assumption that they can.

The last row mutates the ENGLISH template: it proves the Hindi-equals-English test goes red when the
English block drifts, which none of the sky-recomputing tests would show on their own."""

_H = "src/astro_ai/templates/hi/rashifal-2027.html"
_E = "src/astro_ai/templates/learn/rashifal-2027.html"

_STRUCTURE = "test_hindi_area_folds_are_twelve_in_order_each_after_its_own_sign_with_six_headings"
_RECOMPUTE = "test_every_hindi_area_placement_and_verdict_is_recomputed_from_the_ephemeris"
_SUBSET = "test_hindi_area_blocks_say_what_the_english_blocks_say_as_a_strict_subset"
_EMPTY = "test_hindi_nothing_to_report_is_exactly_the_auditors_nineteen_blocks_and_marriage_says_six"
_TYPED = "test_three_typed_hindi_area_blocks_equal_the_auditor_table"
_GLOSS = "test_hindi_area_gloss_words_are_the_auditors_ruling_in_key_order_and_nothing_else"
_FIXED = "test_hindi_area_fixed_strings_appear_exactly_as_often_as_they_should"
_WORDS = "test_no_area_or_gloss_word_in_any_hindi_per_sign_paragraph_or_elsewhere_in_the_section"
_BARRED = "test_no_barred_hindi_wording_in_the_life_area_section"
_WORDING = "test_hindi_wording_no_luck_remedy_career_or_auspiciousness_stem"

_CAVEAT = ("नीचे का हर आकलन शास्त्रीय तालिका द्वारा ग्रह के भाव का आकलन है, उस क्षेत्र के बारे में कथन नहीं। "
           "शनि, राहु और केतु भाव 6 में तालिका के अनुसार अनुकूल हैं, क्योंकि भाव 6 उपचय भाव है।")
_SUMMARY = '<summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">छह जीवन क्षेत्र</summary>\n'
_H3_ARIES = '<h3 class="font-marcellus text-xl text-bhagya-ink mt-4 mb-1">मेष राशि</h3>'
_H4 = '<h4 class="font-semibold text-bhagya-ink mt-4 mb-1">'
_EMPTY_TAIL = "इसलिए इसके लिए बताने को कुछ नहीं है। यह पृष्ठ केवल इन्हीं चार ग्रहों को गिनता है।</p>"

MUTATIONS = [
    ("#1978 hi: Aries's Career block counts Jupiter favourable in the 6th house, which the table counts unfavourable",
     _H,
     "गुरु को भाव 6 में अनुकूल नहीं (26 नवंबर से) गिनती है। वही तालिका राहु को भाव 10 में अनुकूल नहीं (पूरे वर्ष)",
     "गुरु को भाव 6 में अनुकूल (26 नवंबर से) गिनती है। वही तालिका राहु को भाव 10 में अनुकूल नहीं (पूरे वर्ष)",
     _RECOMPUTE),
    ("#1978 hi: Gemini's Career block puts Saturn in the 11th house for the stretch it spends in the 10th",
     _H,
     "<p>मिथुन राशि के लिए, शनि 3 जून तक और 20 अक्टूबर से भाव 10 में है।",
     "<p>मिथुन राशि के लिए, शनि 3 जून तक और 20 अक्टूबर से भाव 11 में है।",
     _RECOMPUTE),
    ("#1978 hi: Gemini's Career block puts Saturn in the 11th house, and the typed Hindi block says the 10th",
     _H,
     "<p>मिथुन राशि के लिए, शनि 3 जून तक और 20 अक्टूबर से भाव 10 में है।",
     "<p>मिथुन राशि के लिए, शनि 3 जून तक और 20 अक्टूबर से भाव 11 में है।",
     _TYPED),
    ("#1978 hi: Gemini's Family block moves Jupiter's 4th-house stretch to 26 October, a date no ingress supports",
     _H,
     "गुरु 25 जनवरी से 26 जून तक भाव 2 में और 26 नवंबर से भाव 4 में है।",
     "गुरु 25 जनवरी से 26 जून तक भाव 2 में और 26 अक्टूबर से भाव 4 में है।",
     _RECOMPUTE),
    ("#1978 hi: Libra's Career block loses '(पूरे वर्ष)' on its node verdict",
     _H,
     "वही तालिका केतु को भाव 10 में अनुकूल नहीं (पूरे वर्ष) गिनती है।</p>\n      "
     "<h4 class=\"font-semibold text-bhagya-ink mt-4 mb-1\">धन",
     "वही तालिका केतु को भाव 10 में अनुकूल नहीं गिनती है।</p>\n      "
     "<h4 class=\"font-semibold text-bhagya-ink mt-4 mb-1\">धन",
     _RECOMPUTE),
    ("#1978 hi: Aries's Marriage block loses its 'nothing to report' sentence",
     _H,
     "<p>मेष राशि के लिए, शनि, गुरु, राहु और केतु में से कोई भी 2027 में भाव 7 में नहीं है, " + _EMPTY_TAIL,
     "<p>मेष राशि के लिए, शनि, गुरु, राहु और केतु में से कोई भी 2027 में भाव 7 में नहीं है।</p>",
     _RECOMPUTE),
    ("#1978 hi: Aries's Marriage block loses its 'nothing to report' sentence, and the typed Hindi block has it",
     _H,
     "<p>मेष राशि के लिए, शनि, गुरु, राहु और केतु में से कोई भी 2027 में भाव 7 में नहीं है, " + _EMPTY_TAIL,
     "<p>मेष राशि के लिए, शनि, गुरु, राहु और केतु में से कोई भी 2027 में भाव 7 में नहीं है।</p>",
     _TYPED),
    ("#1978 hi: Gemini's Health block names only three planets in its nothing-to-report sentence",
     _H,
     "<p>मिथुन राशि के लिए, शनि, गुरु, राहु और केतु में से कोई भी 2027 में भाव 1 या 6 में नहीं है,",
     "<p>मिथुन राशि के लिए, शनि, गुरु और राहु में से कोई भी 2027 में भाव 1 या 6 में नहीं है,",
     _RECOMPUTE),
    ("#1978 hi: Taurus's Career block stops being empty: a block named empty is not on the auditor's list of nineteen",
     _H,
     "<p>वृषभ राशि के लिए, शनि, गुरु, राहु और केतु में से कोई भी 2027 में भाव 10 या 6 में नहीं है, " + _EMPTY_TAIL,
     "<p>वृषभ राशि के लिए, शनि 3 जून तक और 20 अक्टूबर से भाव 10 में है। शास्त्रीय गोचर तालिका शनि को भाव 10 में "
     "अनुकूल नहीं (3 जून तक और 20 अक्टूबर से) गिनती है।</p>",
     _EMPTY),
    ("#1978 hi: the page says 5 of 12 signs have nothing in the 7th, 6 is what the ephemeris gives",
     _H,
     "12 में से 6 चंद्र राशियों",
     "12 में से 5 चंद्र राशियों",
     _EMPTY),
    ("#1978 hi: Aries's fold drops the 'rates the house, not the area' caveat",
     _H,
     _H3_ARIES + '\n    <details class="mb-2">\n      ' + _SUMMARY + '      <p class="text-sm text-bhagya-muted">' + _CAVEAT + "</p>\n",
     _H3_ARIES + '\n    <details class="mb-2">\n      ' + _SUMMARY,
     _STRUCTURE),
    ("#1978 hi: Aries's fold drops the caveat, and the page then carries it eleven times, not twelve",
     _H,
     _H3_ARIES + '\n    <details class="mb-2">\n      ' + _SUMMARY + '      <p class="text-sm text-bhagya-muted">' + _CAVEAT + "</p>\n",
     _H3_ARIES + '\n    <details class="mb-2">\n      ' + _SUMMARY,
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
     "और किसी घटना का वर्णन नहीं करती।",
     "और यह नहीं बताती कि आगे क्या होगा।",
     _BARRED),
    ("#1978 hi: a block says the Jupiter verdict is 'अनुकूल नहीं के लिए' the area, a claim about the area",
     _H,
     "गुरु को भाव 6 में अनुकूल नहीं (26 नवंबर से) गिनती है। वही तालिका राहु को भाव 10",
     "गुरु को भाव 6 में अनुकूल नहीं के लिए (26 नवंबर से) गिनती है। वही तालिका राहु को भाव 10",
     _BARRED),
    ("#1978 hi: the intro reads the house as the reader's own ('आपके भाव 10'), which reads as the Lagna",
     _H,
     "और भाव आपकी चंद्र राशि से गिने जाते हैं, कुंडली के लग्न से नहीं।",
     "और आपके भाव 10 से गिने जाते हैं, कुंडली के लग्न से नहीं।",
     _BARRED),
    ("#1978 hi: Aries's Career heading says करियर, which is barred, instead of व्यवसाय",
     _H,
     _H4 + "व्यवसाय (चंद्र राशि से भाव 10 और 6)</h4>\n      <p>मेष राशि के लिए, गुरु 26 नवंबर",
     _H4 + "करियर (चंद्र राशि से भाव 10 और 6)</h4>\n      <p>मेष राशि के लिए, गुरु 26 नवंबर",
     _WORDING),
    ("#1978 hi: Aries's Career heading says करियर, and the structure test pins the six headings",
     _H,
     _H4 + "व्यवसाय (चंद्र राशि से भाव 10 और 6)</h4>\n      <p>मेष राशि के लिए, गुरु 26 नवंबर",
     _H4 + "करियर (चंद्र राशि से भाव 10 और 6)</h4>\n      <p>मेष राशि के लिए, गुरु 26 नवंबर",
     _STRUCTURE),
    ("#1978 hi: a placement paragraph names an area word ('परिवार') where only headings and the key may",
     _H,
     "<p>मेष राशि के लिए, गुरु 25 जनवरी से 26 जून तक भाव 4 में है। केतु पूरे वर्ष भाव 4 में है।",
     "<p>मेष राशि के लिए, परिवार में गुरु 25 जनवरी से 26 जून तक भाव 4 में है। केतु पूरे वर्ष भाव 4 में है।",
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
    ("#1978 hi: the English page moves Gemini's Family Jupiter stretch to 26 October; the Hindi block must go red against it",
     _E,
     "Jupiter is in the 2nd house from 25 January to 26 June and the 4th house from 26 November. Ketu is in the 2nd "
     "house all year.",
     "Jupiter is in the 2nd house from 25 January to 26 June and the 4th house from 26 October. Ketu is in the 2nd "
     "house all year.",
     _SUBSET),
]
