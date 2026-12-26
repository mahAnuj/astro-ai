"""#2073, Hindi slice: the plain readings under each area on /hi/rashifal/2027/planets render the SAME items as the English page,
in the astro-auditor's Hindi (ruling 2026-12-22), and say the same concepts.

WHAT IS PROVED, AND BY WHAT. Four proofs, as the architect's plan names them.

1. KEY ALIGNMENT, BOTH WAYS. Every key of the Hindi tables (emitter `_HI_*` and this file's second typing `_T_*`) equals the key of
   the ENGLISH independently typed tables in tests/test_rashifal_2027_readings_2073.py (`E1`, `ASPECT_CLAUSE`, `ADDON`, the four
   overlays). An English clause added or dropped is red on the Hindi side the day it lands.
2. CONCEPT LEXICON, BOTH WAYS. A closed table concept -> (English pattern, Hindi alternatives). For every English clause and its
   Hindi twin the SET of concepts found is equal on both sides, and every word left over is in a small closed stoplist, so an
   English clause that gains a word, or a Hindi one that does, is red until the lexicon (hence the other language) is updated. It
   catches an omitted concept, an added one (धन where English has no money) and a swapped polarity (हानि for लाभ).
3. ITEM SEQUENCE ON THE PAGE. All 72 blocks parse back to the items the oracle gives, the page's clause for each item is the typed
   table's, and the counts (2 to 4 sentences, 8 rest sentences, 11 overlays, 19 aspect-only blocks) equal the English page's.
4. SOURCE LINE. Each Hindi occupation sentence resolves (planet, house) -> English clause -> Raman's verbatim result -> its line in
   knowledge/vedic_reference.md (re-read by heading); the aspect sentences resolve through the typed 12 x 12 aspect table and the
   transit rule through the Rao 25.3 sentence, both found in the same file.

WHAT THIS DOES NOT PROVE. Idiom, grammar and tone: a lexicon checks content, not Hindi. The Hindi is NOT reviewed by a native
reader (tracked in #2079). `data/` was ABSENT: the 27 quotes are checked against knowledge/vedic_reference.md section 2A-quater, never
against Raman's book.
"""
from __future__ import annotations

import re

from test_rashifal_2027_claims import ZODIAC, _oracle, _plain  # noqa: E402  oracle helpers only
from test_rashifal_2027_readings_2073 import (  # noqa: E402  the ENGLISH independent typed copies, helpers and data only
    ADDON, ASPECT_CLAUSE, E1, E3_J_IN_7, E3_J_LOOKS_7, E3_S_IN_7, E4_S_IN_1, F2, LOOKS, MIXED, NO_OCCUPATION, REF, RULE_SENTENCE,
    S_REST, S_REST_BLOCKS, SADE_SATI_SIGNS, TAIL, _expected, _overlay, _year_covered,
)
import test_rashifal_2027_hi_claims as H  # noqa: E402  helpers and typed data only; no test function is imported by name

# ---------------------------------------------------------------------------- typed from the ruling (a second time)
# (planet or "nodes", house) -> the clause the page inserts before "से जोड़ता है" (the mixed tail is a separate sentence).
_T_E1 = {
    ("Jupiter", 1): "यात्रा और कुछ बेचैनी से, और साथ ही पुरस्कार",
    ("Jupiter", 2): "मुनाफ़ा और धन में लाभ",
    ("Jupiter", 4): "हानि और व्यय के रूप में धन के बाहर जाने",
    ("Jupiter", 5): "सुख, संतान के जन्म और आनंद",
    ("Jupiter", 6): "उदासी और अप्रसन्नता",
    ("Jupiter", 7): "अच्छे स्वास्थ्य और अच्छे भाग्य",
    ("Jupiter", 9): "धन तक पहुँच से, और साथ ही पद और प्रतिष्ठा खोने के जोखिम",
    ("Jupiter", 10): "अलगाव से, और स्वास्थ्य तथा धन की कुछ हानि",
    ("Jupiter", 11): "मुनाफ़ा और हाथ में लिए कामों में सफलता",
    ("Saturn", 1): "जोखिम और धन की कुछ हानि",
    ("Saturn", 2): "उदासी और दुर्घटनाओं",
    ("Saturn", 4): "व्यय, कुछ बीमारी और चिंता",
    ("Saturn", 5): "उदासी और कुछ परेशानी",
    ("Saturn", 6): "सुख और संपत्ति तक पहुँच",
    ("Saturn", 7): "मन और शरीर पर दबाव, और काफ़ी कठिनाई",
    ("Saturn", 9): "धन की हानि, खराब स्वास्थ्य और दुर्भाग्य",
    ("Saturn", 10): "धन की हानि",
    ("Saturn", 11): "कठोरता से, और साथ ही धन तक पहुँच",
    ("nodes", 1): "खराब स्वास्थ्य और बेचैनी",
    ("nodes", 2): "धन की हानि, कहासुनी और ग़लतफ़हमियों",
    ("nodes", 4): "बीमारी, जोखिम और उदासी",
    ("nodes", 5): "आर्थिक हानि और चिंता",
    ("nodes", 6): "आनंद और सुख",
    ("nodes", 7): "हानि और बेचैनी",
    ("nodes", 9): "कहासुनी, मानसिक चिंता और हानि",
    ("nodes", 10): "दूसरों के साथ मनमुटाव",
    ("nodes", 11): "सुख और धन के मिलने",
}
_T_ASPECT = {  # planet -> (one house, several houses)
    "Jupiter": ("गुरु एक स्वाभाविक सौम्य ग्रह है; इस भाव पर उसका प्रभाव शास्त्रीय रूप से सहायक माना जाता है",
                "गुरु एक स्वाभाविक सौम्य ग्रह है; इन भावों पर उसका प्रभाव शास्त्रीय रूप से सहायक माना जाता है"),
    "Saturn": ("शनि अनुशासन और देरी का प्रतीक है; इस भाव से जुड़े विषय अधिक धीमी गति से आगे बढ़ सकते हैं",
               "शनि अनुशासन और देरी का प्रतीक है; इन भावों से जुड़े विषय अधिक धीमी गति से आगे बढ़ सकते हैं"),
}
_T_ADDON = {"Jupiter": {2: "धन और परिवार", 5: "संतान", 9: "भाग्य", 11: "लाभ"}, "Saturn": {6: "सेवा"}}
_T_PLANET = {"Saturn": "शनि", "Jupiter": "गुरु", "Rahu": "राहु", "Ketu": "केतु"}
_T_NUMBER = ("शून्य", "एक", "दो", "तीन", "चार")
_T_VERDICT = {"favourable": "अनुकूल", "unfavourable": "अनुकूल नहीं"}
_T_FIVE_DATES = ("25 जनवरी", "3 जून", "26 जून", "20 अक्टूबर", "26 नवंबर")
_T_TOP_NOTE = (
    "यह चंद्र राशि के अनुसार एक सामान्य पठन है, व्यक्तिगत नहीं। यह शनि, गुरु, राहु और केतु को आपकी चंद्र राशि से भाव गिनकर "
    "देखता है; असली पठन में आपकी जन्म कुंडली और आपकी दशा पहले आती है, और तालिका केवल पहला अनुमान है। नीचे हर क्षेत्र बताता है "
    "कि शास्त्रीय ग्रंथ उसके भावों को किससे जोड़ते हैं, और उसके नीचे के स्रोत में ग्रंथ के शब्दों का हिंदी अनुवाद है। आपका अपना "
    "वर्ष, आपकी सहेजी हुई कुंडली के अनुसार, आपके 12 महीने के दृष्टिकोण में है।")
_T_TOP_NOTE_LABEL = "इस पृष्ठ को कैसे पढ़ें"
_T_AREAS = tuple((label, houses) for label, houses in H._AUDITOR_AREAS)


# ---------------------------------------------------------------------------- the concept lexicon (proof 2)
# (concept, English pattern, Hindi alternatives). Patterns are matched longest first and removed from the text, so a short
# concept never matches inside a longer one ("health" inside "ill-health"). Hindi alternatives are Devanagari-boundary aware.
_LEX = [
    # --- the 27 occupation clauses
    ("travel", r"travel", ["यात्रा"]),
    ("anxiety", r"anxiety", ["बेचैनी"]),
    ("rewards", r"rewards", ["पुरस्कार"]),
    ("also", r"also", ["साथ ही"]),
    ("profit", r"profit", ["मुनाफ़ा"]),
    ("gain", r"gains?", ["लाभ"]),
    ("receive", r"gaining", ["मिलने"]),
    ("money", r"money|wealth", ["धन"]),               # the ruling collapses English money AND wealth to धन
    ("loss", r"loss", ["हानि"]),
    ("expenses", r"expenses", ["व्यय"]),
    ("going out", r"going out", ["बाहर जाने"]),
    ("through", r"through", ["के रूप में"]),
    ("happiness", r"happiness", ["सुख"]),
    ("birth", r"birth", ["जन्म"]),
    ("children", r"children", ["संतान"]),
    ("pleasure", r"pleasure", ["आनंद"]),
    ("sadness", r"sadness", ["उदासी"]),
    ("unhappiness", r"unhappiness", ["अप्रसन्नता"]),
    ("good", r"good", ["अच्छे", "अच्छा"]),
    ("ill-health", r"ill-health", ["खराब स्वास्थ्य"]),
    ("health", r"health", ["स्वास्थ्य"]),
    ("misfortune", r"misfortune", ["दुर्भाग्य"]),
    ("fortune", r"fortune", ["भाग्य"]),
    ("access", r"access", ["तक पहुँच"]),
    ("position", r"position", ["पद"]),
    ("reputation", r"reputation", ["प्रतिष्ठा"]),
    ("losing", r"losing", ["खोने"]),
    ("risk", r"risk", ["जोखिम"]),
    ("separation", r"separation", ["अलगाव"]),
    ("some", r"some", ["कुछ"]),
    ("success", r"success", ["सफलता"]),
    ("take on", r"what you take on", ["हाथ में लिए कामों"]),
    ("accidents", r"accidents", ["दुर्घटनाएँ", "दुर्घटनाओं"]),
    ("sickness", r"sickness", ["बीमारी"]),
    ("worry", r"worry", ["चिंता"]),
    ("trouble", r"trouble", ["परेशानी"]),
    ("property", r"property", ["संपत्ति"]),
    ("strain", r"strain", ["दबाव"]),
    ("mind", r"mind", ["मन"]),
    ("body", r"body", ["शरीर"]),
    ("considerable", r"considerable", ["काफ़ी"]),
    ("hardship", r"hardship", ["कठिनाई"]),
    ("harshness", r"harshness", ["कठोरता"]),
    ("arguments", r"arguments", ["कहासुनी"]),
    ("misunderstandings", r"misunderstandings", ["ग़लतफ़हमियाँ", "ग़लतफ़हमियों"]),
    ("mental", r"mental", ["मानसिक"]),
    ("ill-will", r"ill-will", ["मनमुटाव"]),
    ("others", r"with others", ["दूसरों के साथ"]),
    ("financial", r"financial", ["आर्थिक"]),
    # --- the aspect clauses, the add-ons, the overlays, the rest sentence and the tail
    ("jupiter", r"Jupiter(?:'s)?", ["गुरु"]),
    ("saturn", r"Saturn", ["शनि"]),
    ("rahu", r"Rahu", ["राहु"]),
    ("ketu", r"Ketu", ["केतु"]),
    ("natural benefic", r"is the natural benefic", ["एक स्वाभाविक सौम्य ग्रह है"]),
    ("influence", r"its influence on", ["उसका प्रभाव"]),
    ("this house", r"this house", ["इस भाव"]),
    ("these houses", r"these houses", ["इन भावों"]),
    ("classically", r"is classically read as supportive", ["शास्त्रीय रूप से सहायक माना जाता है"]),
    ("stands for", r"stands for", ["का प्रतीक है"]),
    ("discipline", r"discipline", ["अनुशासन"]),
    ("delay", r"delay", ["देरी"]),
    ("matters", r"matters of", ["से जुड़े विषय"]),
    ("move slowly", r"can move more slowly", ["अधिक धीमी गति से आगे बढ़ सकते हैं"]),
    ("family", r"family", ["परिवार"]),
    ("service", r"service", ["सेवा"]),
    ("practice", r"Classical practice", ["शास्त्रीय परंपरा"]),
    ("second text", r"A second classical text", ["एक अन्य शास्त्रीय ग्रंथ"]),
    ("counts", r"counts", ["गिनती है"]),
    ("jupiter transit 7", r"a Jupiter transit through the 7th house", ["गुरु के भाव 7 में गोचर को"]),
    ("one of the signs", r"as one of the signs read for", ["देखे जाने वाले संकेतों में से एक"]),
    ("marriage", r"marriage", ["विवाह"]),
    ("dasha", r"together with the dasha", ["दशा के साथ"]),
    ("reads gaze", r"reads Jupiter's gaze on the 7th as supportive of", ["भाव 7 पर गुरु की दृष्टि को", "सहायक मानती है"]),
    ("reads saturn 7", r"reads Saturn in the 7th as a time that", ["शनि के भाव 7 में होने को ऐसा समय मानता है जिसमें"]),
    ("may put strain", r"may put strain on a", ["दबाव पड़ सकता है"]),
    ("relationship", r"relationship", ["रिश्ते"]),
    ("adds", r"adds that", ["जोड़ता है कि"]),
    ("moon sign", r"Saturn over the Moon sign may create", ["चंद्र राशि पर शनि का गोचर", "पैदा कर सकता है"]),
    ("frustration", r"frustration", ["कुंठा"]),
    ("low spirits", r"low spirits", ["निरुत्साह"]),
    ("rest", r"At other times of the year none of", ["वर्ष के अन्य समय में"]),
    ("or", r"or", ["या"]),
    ("is in or looks at", r"is in or looks at", ["में से कोई भी", "में नहीं है और न ही उन पर दृष्टि डालता है"]),
    ("tail", r"The text points both ways for this position", ["ग्रंथ इस स्थिति के लिए दोनों ओर संकेत करता है"]),
]
_EN_STOP = {"and", "of", "in", "the", "a", "on", "to", "for", "with", "its", "is", "are", "at", "as", "that", "this", "one", "text",
            "second", "than", "it", "from", "your", "you"}
_HI_STOP = {"और", "के", "की", "का", "में", "से", "तथा", "है", "पर", "को", "ही", "भी", "जो", "कि", "या", "एक", "यह", "इस", "इन", "लिए", "किसी"}
# "पर" is the postposition for "on" and for "in" alike, so it is a function word here, never a concept
_DEV = "ऀ-ॿ"


def _en_find(text: str) -> tuple[set[str], list[str]]:
    """(concepts found, words left over) for an English clause: patterns longest first, each match removed."""
    found: set[str] = set()
    for concept, pat, _ in sorted(_LEX, key=lambda row: -len(row[1])):
        rx = re.compile(rf"(?<![A-Za-z-])(?:{pat})(?![A-Za-z-])", re.I)
        if rx.search(text):
            found.add(concept)
            text = rx.sub(" ", text)
    return found, re.findall(r"[A-Za-z][A-Za-z'-]*|\d+\w*", text)


def _hi_find(text: str) -> tuple[set[str], list[str]]:
    found: set[str] = set()
    alts = sorted(((concept, alt) for concept, _, hindi in _LEX for alt in hindi), key=lambda row: -len(row[1]))
    for concept, alt in alts:
        rx = re.compile(rf"(?<![{_DEV}]){re.escape(alt)}(?![{_DEV}])")
        if rx.search(text):
            found.add(concept)
            text = rx.sub(" ", text)
    return found, re.findall(rf"[{_DEV}]+|[A-Za-z]+|\d+", text)


def _concepts_equal(english: str, hindi: str) -> None:
    en, en_left = _en_find(english)
    hi, hi_left = _hi_find(hindi)
    assert en == hi, f"concepts differ: english-only {sorted(en - hi)}, hindi-only {sorted(hi - en)}\n  {english}\n  {hindi}"
    assert set(en_left) <= _EN_STOP, f"English words outside the lexicon and the stoplist: {sorted(set(en_left) - _EN_STOP)} in {english!r}"
    assert set(hi_left) <= _HI_STOP, f"Hindi words outside the lexicon and the stoplist: {sorted(set(hi_left) - _HI_STOP)} in {hindi!r}"


# ---------------------------------------------------------------------------- proof 1: key alignment
def test_hindi_tables_have_exactly_the_keys_of_the_english_independent_tables():
    for table in (_T_E1, H._HI_E1):
        assert set(table) == set(E1) and len(table) == 27, sorted(set(table) ^ set(E1))
    for table in (_T_ASPECT, H._HI_E2_CLAUSE):
        assert set(table) == set(ASPECT_CLAUSE) == {"Jupiter", "Saturn"}
        assert all(len(v) == 2 and v[0] != v[1] for v in table.values())
    for table in (_T_ADDON, H._HI_E2_ADDON):
        assert {p: set(v) for p, v in table.items()} == {p: set(v) for p, v in ADDON.items()}
    assert set(H._HI_OVERLAY) == set(H._T_HI_OVERLAY) == {"E3_JUPITER_IN_7", "E3_JUPITER_LOOKS_AT_7", "E3_SATURN_IN_7", "E4_SATURN_IN_1"}
    assert set(H._T_EN_OVERLAY_ID.values()) == set(H._HI_OVERLAY)
    # the emitter's tables are the ruling: a word changed there cannot satisfy both this file and the page
    assert H._HI_E1 == _T_E1 and H._HI_E2_CLAUSE == _T_ASPECT and H._HI_E2_ADDON == _T_ADDON
    assert H._HI_OVERLAY == H._T_HI_OVERLAY and H._HI_S_REST == H._T_HI_REST and H._HI_RULE_LINE == H._T_HI_RULE_LINE
    assert H._HI_MIXED_TAIL == H._T_HI_TAIL and tuple(H._HI_NUMBER) == _T_NUMBER
    # the mixed cells are the English mixed cells
    assert {k for k, (clause, *_) in E1.items() if clause.endswith(TAIL)} == MIXED == H._RAMAN_MIXED


# ---------------------------------------------------------------------------- proof 2: concept lexicon
def test_every_occupation_clause_says_the_same_concepts_in_hindi_as_in_english():
    for key, (clause, _, _) in E1.items():
        english = clause.replace(f". {TAIL}", "")
        _concepts_equal(english, _T_E1[key])
        # polarity: the same words on the page's side of the ruling, not a swapped loss/gain
        assert ("loss" in _en_find(english)[0]) == ("loss" in _hi_find(_T_E1[key])[0]), key
        assert ("profit" in _en_find(english)[0]) == ("profit" in _hi_find(_T_E1[key])[0]), key
    _concepts_equal(TAIL, H._T_HI_TAIL)


def test_aspect_clauses_addons_overlays_and_rest_sentence_say_the_same_concepts_in_hindi_as_in_english():
    for planet, (one, many) in ASPECT_CLAUSE.items():
        _concepts_equal(one, _T_ASPECT[planet][0])
        _concepts_equal(many, _T_ASPECT[planet][1])
    for planet, houses in ADDON.items():
        for house, noun in houses.items():
            _concepts_equal(noun, _T_ADDON[planet][house])
    english = {"E3_JUPITER_IN_7": E3_J_IN_7, "E3_JUPITER_LOOKS_AT_7": E3_J_LOOKS_7, "E3_SATURN_IN_7": E3_S_IN_7,
               "E4_SATURN_IN_1": E4_S_IN_1}
    for oid, text in english.items():
        _concepts_equal(text.rstrip("."), H._T_HI_OVERLAY[oid])
    _concepts_equal(S_REST.rstrip("."), H._T_HI_REST.rstrip("।"))
    # the lexicon is not vacuous: a swapped polarity, an added concept and an omitted one each trip it
    for english, bad in (("loss of wealth", "धन का लाभ"), ("profit and gains in money", "मुनाफ़ा और धन में लाभ और हानि"),
                         ("profit and gains in money", "मुनाफ़ा और लाभ")):
        try:
            _concepts_equal(english, bad)
        except AssertionError:
            continue
        raise AssertionError(f"the lexicon accepted {bad!r} for {english!r}")
    try:
        _concepts_equal("loss of wealth and a new word", "धन की हानि")
    except AssertionError:
        pass
    else:
        raise AssertionError("an English word outside the lexicon was accepted")


# ---------------------------------------------------------------------------- proof 3: item sequence on the page
def _every_block(client):
    folds = H._hi_folds(H._hi_html(client))
    for moon in ZODIAC:
        for k, (label, houses) in enumerate(_T_AREAS):
            yield moon, label, houses, folds[moon]["blocks"][k][1], folds[moon], _expected(moon, label, houses)


def test_all_72_blocks_parse_back_to_the_oracle_items_with_the_typed_clauses(client):
    n = 0
    seen: set[tuple] = set()
    for moon, label, houses, text, _, exp in _every_block(client):
        n += 1
        items = H._hi_parse_area(moon, text)["items"]
        occ = [i for i in items if i[0] == "occ"]
        asp = [i for i in items if i[0] == "asp"]
        assert 2 <= len(re.split(r"(?<=।) ", text.replace(f" {H._T_HI_TAIL}।", ""))) <= 4, (moon, label, text)
        assert len(occ) == len(exp["occupation"]), (moon, label)
        for i, (key, planet, house, _) in zip(occ, exp["occupation"]):
            assert (i[1], i[2]) == (planet, house), (moon, label, i[:3])
            assert i[4] == _T_E1[(key, house)], (moon, label, key, house, i[4])      # the clause is the typed table's, not the emitter's
            assert i[5] == ((key, house) in MIXED), (moon, label, key, house)       # the tail is on exactly the mixed cells
            seen.add((key, house))
        for i in asp:
            targets = [t for t, _, _ in i[2]]
            many = len(targets) > 1
            clause = _T_ASPECT[i[1]][1 if many else 0]
            addons = [(t, _T_ADDON[i[1]][t]) for t in targets if t in _T_ADDON[i[1]]]
            if addons:
                if many:
                    clause += f", और {_T_PLANET[i[1]]} " + H._hi_join([f"भाव {t} के लिए {x} का" for t, x in addons]) + " भी प्रतीक है"
                else:
                    clause += f", और {_T_PLANET[i[1]]} {addons[0][1]} का भी प्रतीक है"
            assert i[3] == clause, (moon, label, i[1], i[3], clause)
        assert [i[1] for i in asp] == list(exp["aspects"]), (moon, label)
    assert n == 72 and seen == set(E1), sorted(set(E1) ^ seen)


def test_hindi_counts_equal_the_english_pages_counts_and_the_nineteen_blocks_are_aspect_only(client):
    rest_blocks, overlay_blocks, aspect_only = set(), set(), set()
    for moon, label, houses, text, fold, exp in _every_block(client):
        items = H._hi_parse_area(moon, text)["items"]
        kinds = [i[0] for i in items]
        en_label = "Marriage and relationships" if label == "Marriage and partnerships" else label
        if ("rest",) in items:
            rest_blocks.add((moon, en_label))
            assert text.count(H._T_HI_REST) == 1
        if "overlay" in kinds:
            overlay_blocks.add((moon, en_label, [i for i in items if i[0] == "overlay"][0][1]))
        if "occ" not in kinds:
            aspect_only.add((en_label, moon))
        # a rest sentence is true only while nothing lasts the whole year (recomputed, as the English test does)
        if ("rest",) in items:
            wins = [w for _, _, _, ws in exp["occupation"] for w in ws] + [w for t in exp["aspects"].values() for ws in t.values() for w in ws]
            assert not _year_covered(wins) and all(w != (None, None) for w in wins), (moon, label)
    assert rest_blocks == S_REST_BLOCKS and len(rest_blocks) == 8
    assert aspect_only == NO_OCCUPATION and len(aspect_only) == 19
    # the overlay on each block is the one the English rule gives (first condition wins), and Aries Health is capped out
    for moon, label, houses, text, fold, exp in _every_block(client):
        want = _overlay(moon, "Marriage and relationships" if label == "Marriage and partnerships" else label, exp)
        got = [i[1] for i in H._hi_parse_area(moon, text)["items"] if i[0] == "overlay"]
        ids = {E3_J_IN_7: "E3_JUPITER_IN_7", E3_J_LOOKS_7: "E3_JUPITER_LOOKS_AT_7", E3_S_IN_7: "E3_SATURN_IN_7", E4_S_IN_1: "E4_SATURN_IN_1"}
        n_core = len(exp["occupation"]) + len(exp["aspects"])
        if want and n_core + 1 <= 4:
            assert got == [ids[want]], (moon, label, got, want)
        else:
            assert got == [], (moon, label, got)
    assert len(overlay_blocks) == 11, len(overlay_blocks)


def test_twelve_summaries_have_four_sentences_with_the_counts_and_dates_the_tables_give(client):
    folds = H._hi_folds(H._hi_html(client))
    for i, moon in enumerate(ZODIAC):
        o = _oracle(moon)
        f = folds[moon]
        name = H._hindi_name(moon)
        k0, k5 = F2[moon][0], F2[moon][-1]
        assert f["summary_h4"] == f"{name} राशि के रूप में आपका 2027", moon
        s1 = (f"शनि, गुरु, राहु और केतु में से जितने ग्रह आपकी चंद्र राशि से शास्त्रीय तालिका के अनुसार अनुकूल भाव में हैं, उनकी गिनती "
              f"2027 शुरू होने पर {_T_NUMBER[k0]} है और वर्ष के अंत में {_T_NUMBER[k5]}; यह तालिका के आकलनों की गिनती है, कोई अंक नहीं।")
        h = [x for _, x in o["Jupiter"]]
        fav = {2, 5, 7, 9, 11}
        words = ["अनुकूल" if x in fav else "अनुकूल नहीं" for x in h]
        dates = ("25 जनवरी", "26 जून", "26 नवंबर")
        changes = [(a, b, d) for a, b, d in zip(words, words[1:], dates) if a != b]
        if changes:
            parts = [f"{d} को {a} से {b} में" for a, b, d in changes]
            tail = "; तालिका में उसकी गिनती " + (", ".join(parts[:-1]) + " और " + parts[-1] if len(parts) > 1 else parts[0]) + " बदलती है।"
        else:
            tail = f"; तालिका में उसकी गिनती नहीं बदलती; वह {words[0]} है।"
        s2 = (f"आपकी चंद्र राशि से गिनने पर गुरु, जिसे शास्त्रीय ग्रंथ वर्ष के प्रभाव के लिए पढ़ते हैं, भाव {h[0]} से भाव {h[1]} में 25 जनवरी "
              f"को, भाव {h[2]} में 26 जून को और भाव {h[3]} में 26 नवंबर को जाता है{tail}")
        sade = moon in SADE_SATI_SIGNS
        sentences = re.split(r"(?<=।) (?=[^\s])", f["summary"])
        # S3 is one or two sentences (the mind sentence follows on the four Sade Sati signs); S1, S2 and S4 are exact
        assert sentences[0] == s1 and sentences[1] == s2, (moon, sentences[:2])
        rahu, ketu = o["nodes"]
        s4 = (f"बदलाव की तारीख़ें {', '.join(_T_FIVE_DATES[:-1])} और {_T_FIVE_DATES[-1]} हैं, जब गुरु या शनि भाव बदलता है; राहु आपकी चंद्र राशि "
              f"से भाव {rahu} में और केतु भाव {ketu} में पूरे वर्ष रहता है।")
        assert sentences[-1] == s4, (moon, sentences[-1])
        mind = "साढ़े साती मन पर बोझ डाल सकती है; चंद्रमा मन का प्रतीक है।"
        middle = sentences[2:-1]
        if sade:
            assert len(middle) == 2 and middle[1] == mind and middle[0].startswith(f"{name} राशि वालों के लिए, शनि "), (moon, middle)
        else:
            assert middle == [f"{name} राशि वालों पर 2027 में साढ़े साती लागू नहीं होती: शनि चंद्र राशि से भाव 12, 1 या 2 में कभी नहीं रहता।"], (moon, middle)
        assert len(sentences) == (5 if sade else 4), moon
    assert sum(1 for m in ZODIAC if m in SADE_SATI_SIGNS) == 4


# ---------------------------------------------------------------------------- proof 4: the source line
def _vedic_reference_rows() -> dict[str, dict[int, tuple[str, int]]]:
    """key -> house -> (quote, 1-based line number), re-read from knowledge/vedic_reference.md section 2A-quater by heading."""
    lines = REF.read_text(encoding="utf-8").split("\n")
    start = next(i for i, x in enumerate(lines) if x.startswith("#### 2A-quater"))
    out = {}
    for title, key in (("Jupiter", "Jupiter"), ("Saturn", "Saturn"), ("Rahu and Ketu", "nodes")):
        head = next(i for i in range(start, len(lines)) if lines[i].startswith(f"##### {title}"))
        end = next(i for i in range(head + 1, len(lines)) if lines[i].startswith("##### "))
        out[key] = {}
        for i in range(head, end):
            m = re.match(r'^\| (\d+) \| "([^"]*)" \|', lines[i])
            if m:
                out[key][int(m.group(1))] = (m.group(2), i + 1)
    return out


def test_every_hindi_occupation_sentence_resolves_to_a_line_in_vedic_reference_through_the_english_clause(client):
    rows = _vedic_reference_rows()
    by_clause = {v: k for k, v in _T_E1.items()}
    assert len(by_clause) == 27
    frames_checked = 0
    for moon, label, houses, text, fold, exp in _every_block(client):
        k = [lbl for lbl, _ in _T_AREAS].index(label)
        page_frames = {(kind, house): quote for kind, house, quote, _ in fold["frames"][k]}
        for i in (x for x in H._hi_parse_area(moon, text)["items"] if x[0] == "occ"):
            key = by_clause[i[4]]                                   # Hindi sentence -> its (planet or nodes, house)
            en_clause, raman, line = E1[key]
            quote, got_line = rows[key[0]][key[1]]
            assert (quote, got_line) == (raman, line), (key, quote, got_line)       # English clause -> Raman verbatim -> line
            _concepts_equal(en_clause.replace(f". {TAIL}", ""), i[4])               # ... and the Hindi says the English clause
            assert page_frames[key] == H._T_HI_RAMAN[key][1] and H._T_HI_RAMAN[key][0] == raman, (moon, label, key)
            frames_checked += 1
    assert frames_checked == 77, frames_checked
    # the aspect sentences resolve through the typed 12 x 12 table (offsets 3rd/7th/10th and 5th/7th/9th) to a house inside the area
    for planet, offsets in (("Saturn", (2, 6, 9)), ("Jupiter", (4, 6, 8))):
        for h in range(1, 13):
            assert LOOKS[planet][h] == tuple(sorted(((h - 1 + k) % 12) + 1 for k in offsets)), (planet, h)
    # the transit rule line: its English sentence is in vedic_reference.md and the Hindi line says the same concepts
    ref = REF.read_text(encoding="utf-8")
    assert RULE_SENTENCE in ref.replace("\n", " ") or RULE_SENTENCE.split(". ")[0] in ref
    line_no = next(n for n, x in enumerate(ref.split("\n"), 1) if "A planet occupying or aspecting a rasi in transit" in x)
    assert 1000 < line_no < 1100, line_no
    quoted = re.search(r'"(.*)"', H._T_HI_RULE_LINE).group(1)
    assert quoted.count("।") == 1 and quoted.endswith("।") and "रमन" not in quoted and "राव" not in quoted


# ---------------------------------------------------------------------------- the top note, the disclosure, wording
def test_the_top_note_is_pinned_word_for_word_and_links_the_personal_year(client):
    html = H._hi_html(client)
    m = re.search(r'<div class="text-xs font-semibold tracking-wider text-bhagya-sindoor mb-2">'
                  + re.escape(_T_TOP_NOTE_LABEL) + r"</div>\s*<p>(.*?)</p>", html, re.S)
    assert m and html.count(_T_TOP_NOTE_LABEL) == 1
    assert _plain(m.group(1)) == _T_TOP_NOTE
    link = re.search(r'<a href="([^"]*)"[^>]*>12 महीने के दृष्टिकोण</a>', m.group(1))
    assert link and link.group(1) == "/?needs_chart=yearly", link
    # the note sits after the "find your Moon sign" box and before the table's h2
    assert html.index("पहले अपनी चंद्र राशि जानें") < html.index(_T_TOP_NOTE_LABEL) < html.index("बारह चंद्र राशियाँ एक नज़र में")
    assert "भविष्य" not in _T_TOP_NOTE and "होगा" not in _T_TOP_NOTE


def test_the_translation_disclosure_is_in_the_intro_the_top_note_and_every_source_summary(client):
    html = H._hi_html(client)
    text = _plain(H._main_region(html))
    disclosure = H._T_HI_INTRO[1]
    assert text.count(disclosure) == 1
    # 1 (intro) + 1 (top note) + 72 (the Source summaries) = 74, the ruling's count (#2075)
    assert text.count("अनुवाद") == 74, text.count("अनुवाद")
    assert text.count("अपने शब्द") == 0
    assert html.count(f">{H._T_HI_SOURCE_SUMMARY}</summary>") == 72
    for fold in H._hi_folds(html).values():
        assert "open" not in "".join(fold["details"]).split(">")[0]
    # the disclosure names no author, book or page
    assert not re.search(r"रमन|राव|अध्याय|पृ\.", disclosure)


_T_HI_READING_BARRED = (   # the Source-quote words may appear ONLY inside a Source fold, never in a reading (ruling section 1)
    "भय", "खतरा", "शोक", "दुख", "संताप", "पीड़ा", "क्रूरता", "झगड़े", "शत्रुता", "प्राप्ति", "हाथ में लिए गए कार्यों")
_T_HI_FORBIDDEN = (   # remedies, events, clinical words, superlatives and promises (the Hindi counterpart of the English W6)
    "रत्न", "मंत्र", "उपवास", "दान", "पूजा", "उपाय", "रंग", "तलाक", "शादी", "गर्भ", "पदोन्नति", "नौकरी", "ऑपरेशन", "शल्य", "मृत्यु",
    "हृदय", "गुर्दा", "यकृत", "अवसाद", "सर्वश्रेष्ठ", "सर्वोत्तम", "गारंटी", "निश्चित", "अवश्य", "आपदा", "विनाश", "शाप", "खतरनाक",
    "बुरा", "शुभ", "अशुभ", "भाग्यशाली", "वसंत", "ग्रीष्म", "वर्षा", "शरद", "मानसून", "कारक", "अष्टम", "कण्टक")
_T_HI_MONTHS = "जनवरी|फ़रवरी|फरवरी|मार्च|अप्रैल|मई|जून|जुलाई|अगस्त|सितंबर|अक्टूबर|नवंबर|दिसंबर"


def test_no_source_word_remedy_event_or_date_outside_the_five_in_any_reading(client):
    whole = lambda w: rf"(?<![{_DEV}]){re.escape(w)}(?![{_DEV}])"  # noqa: E731
    n = 0
    for moon, label, houses, text, fold, exp in _every_block(client):
        n += 1
        reading = text
        # the one carve-out: दुर्भाग्य inside the typed Saturn-9th clause (ruling 3.1), nowhere else
        stripped = reading.replace(_T_E1[("Saturn", 9)], " ")
        assert "दुर्भाग्य" not in stripped, (moon, label)
        for w in _T_HI_READING_BARRED:
            assert not re.search(whole(w), reading), (moon, label, w)
        for w in _T_HI_FORBIDDEN:
            assert not re.search(whole(w), stripped), (moon, label, w)
        dates = set(re.findall(rf"\d{{1,2}} (?:{_T_HI_MONTHS})", reading))
        assert dates <= set(_T_FIVE_DATES), (moon, label, dates - set(_T_FIVE_DATES))
        assert not re.search(r"\b20(?:2[0-9]|3[0-9])\b", reading), (moon, label)
        # an event noun only inside the cell whose printed result carries it
        for noun, clause in (("दुर्घटना", _T_E1[("Saturn", 2)]), ("यात्रा", _T_E1[("Jupiter", 1)]), ("संपत्ति", _T_E1[("Saturn", 6)])):
            if noun in reading:
                assert clause in reading, (moon, label, noun)
        # no verdict word in a reading, and no prediction verb
        assert "अनुकूल" not in reading and not re.search(whole("होगा") + "|" + whole("होगी") + "|" + whole("देगा"), reading), (moon, label)
        # दुर्भाग्य never sits in an aspect sentence or an overlay
        for it in H._hi_parse_area(moon, text)["items"]:
            if it[0] == "asp":
                assert "दुर्भाग्य" not in it[3], (moon, label)
    assert n == 72
    for moon, fold in H._hi_folds(H._hi_html(client)).items():
        assert "दुर्भाग्य" not in fold["summary"] and "दुर्भाग्य" not in fold["summary_h4"], moon
        dates = set(re.findall(rf"\d{{1,2}} (?:{_T_HI_MONTHS})", fold["summary"]))
        assert dates <= set(_T_FIVE_DATES), (moon, dates)
        for w in _T_HI_FORBIDDEN:
            assert not re.search(whole(w), fold["summary"]), (moon, w)


def test_hindi_readings_inputs_are_not_vacuous():
    """Each proof needs something to see: 27 clauses, 4 aspect clauses, 5 add-ons, 4 overlays, 8 mixed or rest sentences."""
    assert len(_T_E1) == 27 and sum(len(v) for v in _T_ASPECT.values()) == 4 and sum(len(v) for v in _T_ADDON.values()) == 5
    assert len(_LEX) > 80 and len({c for c, _, _ in _LEX}) == len(_LEX)
    assert len(MIXED) == 3 and len(S_REST_BLOCKS) == 8 and len(NO_OCCUPATION) == 19
