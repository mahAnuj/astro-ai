"""#1978: Raman's per-house results quoted in Hindi under each life-area block on /hi/learn/rashifal-2027/.

Each row breaks one claim the Hindi frames make (a quote swapped for another list's, a house moved, the "one result
for the whole house" sentence cut, a frame filtered out of one of two areas that read its house, a frame inside the
block's first paragraph, a stray unframed paragraph, the mixed-row sentence dropped / added / flipped, a node named as
the doer, the Rahu/Ketu declaration, intro sentences, a barred word, a named book, the दुर्भाग्य carve-out) and names
the test in tests/test_rashifal_2027_hi_claims.py that must go red. The Hindi frames are read by no article-dates gate,
so these rows are the proof that the Hindi tests can fail on them. `data/` was absent when they were written: the
quotes are checked against knowledge/vedic_reference.md section 2A-quater (through the typed English-to-Hindi map in
the test file), not against the book. The native Hindi review is still owed.

Row 17 mutates the ENGLISH template: the Hindi page must go red against English drift, which the sky-recomputing
tests would not show on their own."""

_H = "src/astro_ai/templates/hi/rashifal-2027.html"
_E = "src/astro_ai/templates/learn/rashifal-2027.html"

_FRAMES = "test_hindi_frames_are_the_english_frames_block_for_block_through_the_typed_map"
_RECOMPUTE = "test_every_hindi_area_placement_and_verdict_is_recomputed_from_the_ephemeris"
_STRUCTURE = "test_hindi_area_folds_are_twelve_in_order_each_after_its_own_sign_with_six_headings"
_MIXED = "test_hindi_mixed_sentence_is_on_exactly_jupiter_1_jupiter_9_saturn_11"
_NODES = "test_hindi_rahu_ketu_declaration_once_and_ketu_is_never_a_subject"
_INTRO = "test_hindi_intro_changes_are_the_rulings_exact_sentences"
_WORDS = "test_no_area_or_gloss_word_in_any_hindi_per_sign_paragraph_or_elsewhere_in_the_section"
_WORDING = "test_hindi_wording_no_luck_remedy_career_or_auspiciousness_stem"
_NAMES = "test_hindi_frames_name_no_author_book_chapter_or_page_and_use_no_barred_word"
_DATE = "test_hindi_json_ld_date_modified_is_not_older_than_the_sitemap_lastmod"

_TAIL = "यह ग्रंथ पूरे भाव के लिए एक ही फल देता है, हर क्षेत्र के लिए अलग नहीं।"
_BOTH_HEAD = "शास्त्रीय गोचर तालिका इस स्थिति को "
_BOTH_TAIL = " गिनती है, पर उसी ग्रंथ का इसके लिए बताया गया फल दोनों ओर संकेत करता है; यह पृष्ठ दोनों में सामंजस्य नहीं बिठाता।"
_P = "<p>शास्त्रीय ग्रंथ में "           # a frame <p> opener, after the six-space indent below
_GAP = "</p>\n      "

# Gemini Career: Saturn in the 10th for both windows, the only frame in the block.
_GEM_VERDICT = "शनि को भाव 10 में अनुकूल नहीं (3 जून तक और 20 अक्टूबर से) गिनती है।"
# Libra Career: Ketu in the 10th all year, then Saturn's 6th-house frame, then Jupiter's 10th, then the nodes' 10th.
_LIB_KETU = "वही तालिका केतु को भाव 10 में अनुकूल नहीं (पूरे वर्ष) गिनती है।"
_LIB_S6 = f'भाव 6 में शनि का फल "सुख और संपत्ति तक पहुँच" बताया गया है। {_TAIL}'
_LIB_J10 = f'भाव 10 में गुरु का फल "अलगाव, स्वास्थ्य और धन की हानि" बताया गया है। {_TAIL}'
_LIB_N10 = 'राहु और केतु की एक ही सूची भाव 10 के लिए "शत्रुता" बताती है।'
# Cancer Health: Jupiter in the 1st (a mixed row) and Ketu in the 1st all year.
_CAN_KETU = "वही तालिका केतु को भाव 1 में अनुकूल नहीं (पूरे वर्ष) गिनती है।"
_CAN_J1 = f'भाव 1 में गुरु का फल "यात्रा और भय, पुरस्कार" बताया गया है। {_TAIL}'
# Scorpio Luck: Saturn in the 5th, Jupiter in the 9th (a mixed row), Ketu in the 9th.
_SCO_KETU = "वही तालिका केतु को भाव 9 में अनुकूल नहीं (पूरे वर्ष) गिनती है।"
_SCO_S5 = f'भाव 5 में शनि का फल "शोक और परेशानी" बताया गया है। {_TAIL}'
_SCO_J9 = f'भाव 9 में गुरु का फल "धन तक पहुँच और पद तथा प्रतिष्ठा खोने का जोखिम" बताया गया है। {_TAIL}'
# Cancer Luck: Saturn in the 9th, the frame that carries दुर्भाग्य (Leo has the same frame, so the verdict before it anchors Cancer).
_CAN_V9 = "शनि को भाव 9 में अनुकूल नहीं (3 जून तक और 20 अक्टूबर से) गिनती है।"
_CAN_S9 = f'भाव 9 में शनि का फल "धन की हानि, खराब स्वास्थ्य और दुर्भाग्य" बताया गया है। {_TAIL}'
_INTRO_4 = "अपनी कोई व्याख्या जोड़े बिना।"
_INTRO_5 = ("ये उद्धृत फल किसी ग्रह के किसी भाव में होने के बारे में ग्रंथ के सामान्य कथन हैं; ये आपके साथ या उस क्षेत्र में जो "
            "घटित होता है उसका पूर्वानुमान नहीं हैं।")
_DECL = ("यह पृष्ठ राहु और केतु के लिए शास्त्रीय ग्रंथ की एक ही सूची को दोनों के लिए लेता है। एक अन्य ग्रंथ केतु को मंगल की तरह "
         "पढ़ता है; यहाँ केतु के लिए दिए शब्द केवल पहले ग्रंथ का अनुसरण करते हैं।")

MUTATIONS = [
    ("#1978 hi: Gemini's Career frame quotes Jupiter's 4th-house list for Saturn in the 10th",
     _H,
     f'{_GEM_VERDICT}{_GAP}{_P}भाव 10 में शनि का फल "धन की हानि" बताया',
     f'{_GEM_VERDICT}{_GAP}{_P}भाव 10 में शनि का फल "धन की हानि और व्यय" बताया',
     _FRAMES),
    ("#1978 hi: Gemini's Career frame says the 11th house, where Saturn is in the 10th",
     _H,
     f'{_GEM_VERDICT}{_GAP}{_P}भाव 10 में शनि का फल',
     f'{_GEM_VERDICT}{_GAP}{_P}भाव 11 में शनि का फल',
     _FRAMES),
    ("#1978 hi: Gemini's Career frame loses 'यह ग्रंथ पूरे भाव के लिए एक ही फल देता है, हर क्षेत्र के लिए अलग नहीं।'",
     _H,
     f'{_GEM_VERDICT}{_GAP}{_P}भाव 10 में शनि का फल "धन की हानि" बताया गया है। {_TAIL}</p>',
     f'{_GEM_VERDICT}{_GAP}{_P}भाव 10 में शनि का फल "धन की हानि" बताया गया है।</p>',
     _FRAMES),
    ("#1978 hi: Gemini's Money block drops the Jupiter 2nd-house frame, which its Family block keeps",
     _H,
     f'सामंजस्य नहीं बिठाता।{_GAP}{_P}भाव 2 में गुरु का फल "मुनाफ़ा और धन का लाभ" बताया गया है। {_TAIL}{_GAP}'
     f'{_P}राहु और केतु की एक ही सूची भाव 2 के लिए',
     f'सामंजस्य नहीं बिठाता।{_GAP}{_P}राहु और केतु की एक ही सूची भाव 2 के लिए',
     _FRAMES),
    ("#1978 hi: Gemini's Career frame is merged INTO the block's first paragraph instead of following it",
     _H,
     f'{_GEM_VERDICT}{_GAP}{_P}भाव 10 में शनि का फल',
     f'{_GEM_VERDICT} शास्त्रीय ग्रंथ में भाव 10 में शनि का फल',
     _RECOMPUTE),
    ("#1978 hi: Gemini's Career block gains a stray paragraph after its frame that is not an exact frame",
     _H,
     f'{_GEM_VERDICT}{_GAP}{_P}भाव 10 में शनि का फल "धन की हानि" बताया गया है। {_TAIL}</p>',
     f'{_GEM_VERDICT}{_GAP}{_P}भाव 10 में शनि का फल "धन की हानि" बताया गया है। {_TAIL}</p>\n      <p>अतिरिक्त वाक्य।</p>',
     _STRUCTURE),
    ("#1978 hi: Cancer's Health frame for Jupiter in the 1st drops the mixed-row sentence",
     _H,
     f'{_CAN_KETU}{_GAP}{_P}{_CAN_J1} {_BOTH_HEAD}अनुकूल नहीं{_BOTH_TAIL}</p>',
     f'{_CAN_KETU}{_GAP}{_P}{_CAN_J1}</p>',
     _MIXED),
    ("#1978 hi: Libra's Career frame for Saturn in the 6th (not a mixed row) gains the mixed-row sentence",
     _H,
     f'{_LIB_KETU}{_GAP}{_P}{_LIB_S6}</p>',
     f'{_LIB_KETU}{_GAP}{_P}{_LIB_S6} {_BOTH_HEAD}अनुकूल{_BOTH_TAIL}</p>',
     _MIXED),
    ("#1978 hi: Scorpio's Luck mixed sentence for Jupiter in the 9th says अनुकूल नहीं; the table counts it अनुकूल",
     _H,
     f'{_SCO_KETU}{_GAP}{_P}{_SCO_S5}{_GAP}{_P}{_SCO_J9} {_BOTH_HEAD}अनुकूल{_BOTH_TAIL}',
     f'{_SCO_KETU}{_GAP}{_P}{_SCO_S5}{_GAP}{_P}{_SCO_J9} {_BOTH_HEAD}अनुकूल नहीं{_BOTH_TAIL}',
     _MIXED),
    ("#1978 hi: Libra's Career nodes frame makes Ketu the doer ('केतु का फल')",
     _H,
     f'{_LIB_J10}{_GAP}{_P}{_LIB_N10}',
     f'{_LIB_J10}{_GAP}{_P}केतु का फल भाव 10 के लिए "शत्रुता" बताती है।',
     _NODES),
    ("#1978 hi: the Rahu/Ketu declaration paragraph is removed",
     _H,
     f"    <p>{_DECL}</p>\n\n",
     "",
     _NODES),
    ("#1978 hi: intro sentence 5 (the quotes are not a forecast) is dropped",
     _H,
     f"    <p>{_INTRO_5}</p>\n\n",
     "",
     _INTRO),
    ("#1978 hi: intro sentence 4 gains the area word धन",
     _H,
     _INTRO_4,
     "अपनी कोई व्याख्या जोड़े बिना, धन के बारे में भी।",
     _WORDS),
    ("#1978 hi: intro sentence 5 says भविष्यवाणी for पूर्वानुमान",
     _H,
     "उसका पूर्वानुमान नहीं हैं।",
     "उसकी भविष्यवाणी नहीं हैं।",
     _WORDING),
    ("#1978 hi: the intro names the author of the quoted results",
     _H,
     "उस ग्रह के लिए उस भाव में शास्त्रीय ग्रंथ के अपने शब्द भी",
     "उस ग्रह के लिए उस भाव में रमन के अपने शब्द भी",
     _NAMES),
    ("#1978 hi: Cancer's Saturn-9th frame says बदक़िस्मती for the classical text's दुर्भाग्य",
     _H,
     f'{_CAN_V9}{_GAP}{_P}{_CAN_S9}',
     f'{_CAN_V9}{_GAP}{_P}{_CAN_S9.replace("दुर्भाग्य", "बदक़िस्मती")}',
     _FRAMES),
    ("#1978 hi: दुर्भाग्य appears in an intro sentence, outside the two Saturn-9th frames",
     _H,
     _INTRO_4,
     "अपनी कोई व्याख्या जोड़े बिना, दुर्भाग्य के बारे में नहीं।",
     _WORDING),
    ("#1978 hi: the ENGLISH Gemini Career Source frame quotes 'loss of money' for Saturn in the 10th; the Hindi page must go red",
     _E,
'<p>Saturn is in the 10th house from your Moon sign until 3 June and from 20 October; the classical text links that '
     'with loss of wealth. Jupiter also looks at the 6th house from your Moon sign (service, health) from 25 January to 26 June, '
     'and the 10th house (profession, career, karma) from 25 January to 26 June and from 26 November: Jupiter is the natural '
     'benefic; its influence on these houses is classically read as supportive.</p>\n<details class="mb-2">\n'
     '<summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">Source</summary>\n'
     '<p>The classical text\'s result for Saturn in the 10th house (profession, career, karma) is "loss of wealth".',
'<p>Saturn is in the 10th house from your Moon sign until 3 June and from 20 October; the classical text links that '
     'with loss of wealth. Jupiter also looks at the 6th house from your Moon sign (service, health) from 25 January to 26 June, '
     'and the 10th house (profession, career, karma) from 25 January to 26 June and from 26 November: Jupiter is the natural '
     'benefic; its influence on these houses is classically read as supportive.</p>\n<details class="mb-2">\n'
     '<summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">Source</summary>\n'
     '<p>The classical text\'s result for Saturn in the 10th house (profession, career, karma) is "loss of money".',
     _FRAMES),
    ("#1978 hi: the Hindi JSON-LD dateModified lags the shared sitemap lastmod",
     _H,
     '"dateModified": "2026-12-22"',
     '"dateModified": "2026-12-20"',
     _DATE),
]
