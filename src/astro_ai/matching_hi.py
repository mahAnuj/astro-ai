"""The Kundli Matching result's computed words in Hindi: the note beside each koota and each dosha (owner, 2026-12-26).

`matching.py` writes these in English, and that English also goes into the reading's prompt, so it stays as it is. This module
turns the same strings into Hindi for the page.

A note there is built from sentences, and which sentences depends on the two charts. So a note is read here from its start, one
known sentence at a time, and each one is replaced by its Hindi. If any part of a note is not known, the WHOLE note comes back in
English: half a note in Hindi would hide what the other half says. tests/test_hindi_panchang_matching.py runs every combination
the rules can produce and fails on a note that is not in Hindi.

Each Hindi line says what its English line says and no more: it adds no rule, no promise and no source, and it keeps every line
where the page says that something is Bhagya's own convention.

COMPOSED, not harvested: for the list a native reader should check (#2079).
"""
from __future__ import annotations

import re
from typing import Final

from astro_ai.i18n import planet_name

#: The class names a note puts into its sentences: varna, vashya, yoni, gana, nadi, a dosha's name, a severity, a person.
_TERMS: Final[dict[str, str]] = {
    "Brahmin": "ब्राह्मण", "Kshatriya": "क्षत्रिय", "Vaishya": "वैश्य", "Shudra": "शूद्र",
    "Chatushpada": "चतुष्पद", "Manava": "मानव", "Jalachara": "जलचर", "Vanachara": "वनचर", "Keeta": "कीट",
    "Horse": "अश्व", "Elephant": "गज", "Sheep": "मेष", "Serpent": "सर्प", "Dog": "श्वान", "Cat": "मार्जार", "Rat": "मूषक",
    "Cow": "गौ", "Buffalo": "महिष", "Tiger": "व्याघ्र", "Deer": "मृग", "Monkey": "वानर", "Mongoose": "नकुल", "Lion": "सिंह",
    "Deva": "देव", "Manushya": "मनुष्य", "Rakshasa": "राक्षस",
    "Adi": "आदि", "Madhya": "मध्य", "Antya": "अन्त्य",
    "Shadashtaka (6/8)": "षडाष्टक (6/8)", "Nava-panchama (5/9)": "नव-पंचम (5/9)", "Dwirdwadasha (2/12)": "द्विर्द्वादश (2/12)",
    "low": "अल्प", "moderate": "मध्यम", "high": "उच्च",
    "groom": "वर", "bride": "वधू",
    "not Manglik": "मांगलिक नहीं",
    "Manglik BUT classical cancellation applies": "मांगलिक, पर शास्त्रीय परिहार लागू",
    "Manglik with mitigating factors": "मांगलिक, पर दोष हल्का करने वाले कारण मौजूद",
    "Manglik (uncancelled)": "मांगलिक (परिहार नहीं)",
}

_STATUS: Final = r"(?:not Manglik|Manglik BUT classical cancellation applies|Manglik with mitigating factors|Manglik \(uncancelled\))"
_DOSHA: Final = r"[A-Z][a-z-]+ \(\d+/\d+\)"

# What a `{slot}` in an English sentence below may hold.
_SLOTS: Final[dict[str, str]] = {
    "a": r"[A-Za-z]+", "b": r"[A-Za-z]+", "n": r"\d+", "m": r"\d+", "dosha": _DOSHA, "g_status": _STATUS, "b_status": _STATUS,
}

# (a sentence matching.py writes, the Hindi). Longer sentences come before the ones they begin with.
_ROWS: Final[tuple[tuple[str, str], ...]] = (
    # Varna.
    ("Groom {a} / Bride {b}. Compatible", "वर {a} / वधू {b}। अनुकूल"),
    ("Groom {a} / Bride {b}. Bride's varna outranks groom's — 0 points", "वर {a} / वधू {b}। वधू का वर्ण वर के वर्ण से ऊपर है: 0 अंक"),
    # Vashya.
    ("Same vashya ({a}) — full match", "एक ही वश्य ({a}): पूरा मेल"),
    ("Friendly vashya ({a} / {b}) — partial match", "मित्र वश्य ({a} / {b}): आंशिक मेल"),
    ("Vashya mismatch ({a} / {b})", "वश्य का मेल नहीं ({a} / {b})"),
    # Tara.
    ("Both taras favourable — full strength", "दोनों तारा अनुकूल: पूरे अंक"),
    ("Half-favourable — one direction works, the other doesn't", "आधा अनुकूल: एक ओर से गिनने पर ठीक, दूसरी ओर से नहीं"),
    ("Neither tara favourable", "कोई तारा अनुकूल नहीं"),
    # Yoni.
    ("Same yoni ({a}) — full match", "एक ही योनि ({a}): पूरा मेल"),
    ("Enemy yonis ({a} / {b}) — full opposition", "शत्रु योनियाँ ({a} / {b}): पूरा विरोध"),
    ("Neutral yonis ({a} / {b})", "सम योनियाँ ({a} / {b})"),
    # Graha Maitri.
    ("Lords {a} & {b} are mutual friends — full match", "राशि स्वामी {a} और {b} आपस में मित्र: पूरा मेल"),
    ("Lords {a} & {b}: one friend / one neutral", "राशि स्वामी {a} और {b}: एक ओर से मित्र, एक ओर से सम"),
    ("Lords {a} & {b} are mutually neutral", "राशि स्वामी {a} और {b} आपस में सम"),
    ("Lords {a} & {b}: mixed friend / enemy", "राशि स्वामी {a} और {b}: एक ओर से मित्र, एक ओर से शत्रु"),
    ("Lords {a} & {b}: one neutral / one enemy", "राशि स्वामी {a} और {b}: एक ओर से सम, एक ओर से शत्रु"),
    ("Lords {a} & {b} are mutual enemies", "राशि स्वामी {a} और {b} आपस में शत्रु"),
    # Gana.
    ("Same gana ({a}) — full harmony", "एक ही गण ({a}): पूरा सामंजस्य"),
    ("Groom {a} / bride {b} — favourable", "वर {a} / वधू {b}: अनुकूल"),
    ("Groom {a} / bride {b} — tolerated, but the milder direction of this pair", "वर {a} / वधू {b}: स्वीकार्य, पर इस जोड़ी की हल्की दिशा"),
    ("Groom {a} / bride {b} — opposed temperaments", "वर {a} / वधू {b}: विपरीत स्वभाव"),
    # Bhakoot, the koota's own note.
    ("Bhakoot dosha — the {dosha} distance between the Moon signs is scored 0 here as Bhagya's own convention; the classical text "
     "we hold names only the 6/8 and 2/12 afflictions.",
     "भकूट दोष: चंद्र राशियों की {dosha} दूरी को यहाँ 0 अंक देना शुभ भाग्य की अपनी परिपाटी है; हमारे पास उपलब्ध शास्त्रीय ग्रंथ में केवल "
     "6/8 और 2/12 की अशुभता बताई गई है।"),
    ("Bhakoot dosha — the {dosha} distance between the Moon signs is classically an obstacle.",
     "भकूट दोष: चंद्र राशियों की {dosha} दूरी शास्त्रों में बाधा मानी जाती है।"),
    ("Any cancellation is reported separately and does not change this score.",
     "कोई परिहार हो तो वह अलग से बताया जाता है और इस अंक को नहीं बदलता।"),
    ("No bhakoot dosha (Moon-rashi distance {n}/{m})", "भकूट दोष नहीं (चंद्र राशियों की दूरी {n}/{m})"),
    # Nadi, the koota's own note.
    ("Different nadis ({a} / {b}) — favourable", "अलग-अलग नाड़ियाँ ({a} / {b}): अनुकूल"),
    ("Same nadi ({a}) — Nadi Dosha.", "एक ही नाड़ी ({a}): नाड़ी दोष।"),
    ("Any classical mitigation is reported separately and does not change this score.",
     "शास्त्रों में दोष को हल्का करने वाली कोई बात हो तो वह अलग से बताई जाती है और इस अंक को नहीं बदलती।"),
    # Mangal Dosh.
    ("Neither partner is Manglik.", "दोनों में से कोई मांगलिक नहीं है।"),
    ("No Mangal Dosh concerns indicated.", "मंगल दोष की कोई चिंता नहीं दिखती।"),
    ("Groom: {g_status}. Bride: {b_status}.", "वर: {g_status}। वधू: {b_status}।"),
    ("Both effectively clear after classical cancellations.", "शास्त्रीय परिहारों के बाद दोनों पर दोष प्रभावी नहीं रहता।"),
    ("No Mangal Dosh concerns for the match.", "इस मिलान में मंगल दोष की कोई चिंता नहीं।"),
    ("Both effectively Manglik — the dosha cancels through matching per one held antidote list.",
     "दोनों प्रभावी रूप से मांगलिक हैं: हमारे पास उपलब्ध परिहारों की एक सूची के अनुसार ऐसे मिलान में दोष कट जाता है।"),
    ("Mars-related marital concerns are mitigated by the symmetry.", "दोनों ओर एक जैसी स्थिति होने से विवाह में मंगल से जुड़ी चिंता कम हो जाती है।"),
    ("Both are effectively Manglik, but at different strengths ({a} versus {b}).",
     "दोनों प्रभावी रूप से मांगलिक हैं, पर अलग-अलग स्तर के (एक {a}, दूसरा {b})।"),
    ("Bhagya's own comparable-severity condition, which these two do not meet, stops us applying the cancellation here — this pairing "
     "still needs careful evaluation.",
     "दोनों का स्तर मिलता-जुलता हो, यह शुभ भाग्य की अपनी शर्त है। यह जोड़ी उसे पूरा नहीं करती, इसलिए हम यहाँ परिहार लागू नहीं करते। "
     "इस मिलान को अब भी ध्यान से जाँचने की ज़रूरत है।"),
    ("Only the {a} is effectively Manglik (the {b} is {b_status}).", "केवल {a} प्रभावी रूप से मांगलिक है ({b}: {b_status})।"),
    ("Classically the configuration requiring careful evaluation.", "शास्त्रों में इसी स्थिति को ध्यान से जाँचने की ज़रूरत मानी जाती है।"),
    ("Look at the severity grade and consult before deciding — this is the case where matching may need extra remediation.",
     "फ़ैसला करने से पहले दोष का स्तर देखें और सलाह लें: यही वह स्थिति है जिसमें मिलान के लिए अतिरिक्त उपाय की ज़रूरत पड़ सकती है।"),
    ("Severity here is an internal weighting, not a classical grade: counting the houses Mars occupies from the Lagna, the Moon and "
     "Venus, 7th or 8th is high, 1st, 4th or 12th moderate, 2nd alone low — and one grade lower when only the Venus-axis count "
     "qualifies.",
     "यहाँ दोष का स्तर हमारा अपना पैमाना है, शास्त्रीय श्रेणी नहीं: लग्न, चंद्र और शुक्र से मंगल का भाव गिनने पर 7 या 8 उच्च है, "
     "1, 4 या 12 मध्यम, और केवल 2 अल्प। मंगल केवल शुक्र से गिनने पर दोष में आए तो स्तर एक सीढ़ी नीचे रखा जाता है।"),
    ("One held antidote list names no severity condition; comparable severity is Bhagya's own condition, not scripture — Bhagya "
     "treats equal or adjacent grades as comparable, and a low-versus-high pairing as not comparable.",
     "हमारे पास उपलब्ध परिहारों की एक सूची में स्तर की कोई शर्त नहीं है; मिलते-जुलते स्तर की शर्त शुभ भाग्य की अपनी है, शास्त्र की नहीं। "
     "शुभ भाग्य बराबर या साथ-साथ के स्तरों को मिलता-जुलता मानता है, और अल्प तथा उच्च की जोड़ी को नहीं।"),
    # Bhakoot dosha, the strip.
    ("{dosha} Bhakoot dosha is counted here by Bhagya's own convention; the classical text we hold does not name this distance, and "
     "none of the cancelling conditions Bhagya applies to it hold.",
     "{dosha} भकूट दोष यहाँ शुभ भाग्य की अपनी परिपाटी से गिना गया है; हमारे पास उपलब्ध शास्त्रीय ग्रंथ में इस दूरी का नाम नहीं है, और शुभ "
     "भाग्य इस पर जो परिहार जाँचता है, उनमें से कोई लागू नहीं होता।"),
    ("{dosha} Bhakoot dosha is counted here by Bhagya's own convention; the classical text we hold does not name this distance.",
     "{dosha} भकूट दोष यहाँ शुभ भाग्य की अपनी परिपाटी से गिना गया है; हमारे पास उपलब्ध शास्त्रीय ग्रंथ में इस दूरी का नाम नहीं है।"),
    ("The five cancelling conditions are that text's list for the 6/8 distance and are applied to this one by extension.",
     "परिहार की पाँच शर्तें उस ग्रंथ में 6/8 की दूरी के लिए दी गई हैं और यहाँ इस दूरी पर भी लागू की गई हैं।"),
    ("{dosha} Bhakoot dosha is present, but the classical tradition cancels it when any one of five conditions holds.",
     "{dosha} भकूट दोष है, पर पाँच में से कोई एक शर्त भी पूरी हो तो शास्त्रीय परंपरा इसका परिहार मानती है।"),
    ("{dosha} Bhakoot dosha is present and none of the classical cancelling conditions apply.",
     "{dosha} भकूट दोष है और कोई शास्त्रीय परिहार लागू नहीं होता।"),
    ("Here {n} of them apply.", "यहाँ उनमें से {n} लागू हैं।"),
    ("Here one applies.", "यहाँ एक लागू है।"),
    ("A cancellation removes the dosha; it does not add points to the score above.",
     "परिहार दोष को हटाता है; वह ऊपर के अंकों में कुछ नहीं जोड़ता।"),
    ("Note that the tradition still requires Nadi to be clean regardless of any cancellation, and it is not clean here.",
     "ध्यान दें: परिहार हो तब भी परंपरा में नाड़ी का शुद्ध होना ज़रूरी है, और यहाँ नाड़ी शुद्ध नहीं है।"),
    # Bhakoot dosha, the conditions listed under it.
    ("Both Moon signs are ruled by the same planet ({a})", "दोनों चंद्र राशियों का स्वामी एक ही ग्रह है ({a})"),
    ("The Moon-sign lords ({a} and {b}) are natural friends", "चंद्र राशियों के स्वामी ({a} और {b}) स्वभाव से मित्र हैं"),
    ("The Vashya relation holds between the Moon signs", "चंद्र राशियों के बीच वश्य संबंध है"),
    ("Tara (birth-star) compatibility is clean", "तारा (जन्म नक्षत्र) का मेल शुद्ध है"),
    ("Friendship of the strong Navamsha lords — not evaluated, as we do not compute planetary strength",
     "बलवान नवांश स्वामियों की मित्रता: जाँची नहीं गई, क्योंकि हम ग्रहों के बल की गणना नहीं करते"),
    ("No Bhakoot dosha between the Moon signs.", "चंद्र राशियों के बीच भकूट दोष नहीं है।"),
    # Nadi dosha, the strip.
    ("The two Nadis differ — no Nadi dosha.", "दोनों की नाड़ियाँ अलग हैं: नाड़ी दोष नहीं है।"),
    ("Both Moons fall in the {a} Nadi, which the tradition treats as the gravest form of this affliction rather than an ordinary one.",
     "दोनों के चंद्र {a} नाड़ी में हैं, जिसे परंपरा इस दोष का साधारण नहीं, सबसे गंभीर रूप मानती है।"),
    ("Both Moons share the {a} Nadi — Nadi dosha is present.", "दोनों के चंद्र {a} नाड़ी में हैं: नाड़ी दोष है।"),
    ("One mitigation applies, below.", "इसे हल्का करने वाली एक बात लागू है, जो नीचे दी गई है।"),
    ("Nadi is not among the Bhakoot parihāras and is required to be sound alongside them, and the tradition prescribes shanti where it "
     "is present.",
     "नाड़ी भकूट के परिहारों में नहीं आती और उनके साथ इसका शुद्ध होना भी ज़रूरी है; दोष हो तो परंपरा शांति कराने को कहती है।"),
    ("The regional and community exemptions it records do not extend to the Madhya Nadi.",
     "परंपरा में क्षेत्र और समुदाय के आधार पर जो छूट दी गई है, वह मध्य नाड़ी पर लागू नहीं होती।"),
    ("It also records exemptions by region and community (shown below), which we do not apply.",
     "परंपरा में क्षेत्र और समुदाय के आधार पर कुछ छूट भी दी गई है (नीचे देखें), जिसे हम लागू नहीं करते।"),
    ("Both Moons share the {a} Nadi, but reckoned at pada level they differ (padas {n} and {m}).",
     "दोनों के चंद्र {a} नाड़ी में हैं, पर पाद के स्तर पर गिनने से नाड़ियाँ अलग हैं (पाद {n} और {m})।"),
    ("The tradition calls the dosha slight in this case — reduced, not removed.",
     "परंपरा इस स्थिति में दोष को अल्प कहती है: कम हुआ, हटा नहीं।"),
    ("The tradition also scopes this dosha by region and community — outside the Madhya Nadi it is waived in parts of the south, and "
     "for some communities.",
     "परंपरा इस दोष को क्षेत्र और समुदाय के अनुसार भी सीमित करती है: मध्य नाड़ी को छोड़कर, दक्षिण के कुछ भागों में और कुछ समुदायों के लिए "
     "यह दोष नहीं माना जाता।"),
    ("We do not apply those exemptions automatically.", "हम ये छूट अपने-आप लागू नहीं करते।"),
)


def _pattern(english: str) -> re.Pattern[str]:
    out = re.escape(english)
    for slot, holds in _SLOTS.items():
        out = out.replace(r"\{" + slot + r"\}", f"(?P<{slot}>{holds})")
    return re.compile(out + r"(?=\s|$)")


_PATTERNS: Final = tuple((_pattern(en), hi) for en, hi in _ROWS)


def _term(word: str) -> str:
    return _TERMS.get(word) or planet_name(word, "hi")


def match_text(text: str, lang: str) -> str:
    """A koota's or a dosha's note, or a name inside one, in the reader's language. Anything not known is unchanged."""
    if lang != "hi":
        return text
    if text in _TERMS:
        return _TERMS[text]
    out, at = [], 0
    while at < len(text):
        for pattern, hindi in _PATTERNS:
            m = pattern.match(text, at)
            if m:
                out.append(hindi.format(**{k: _term(v) for k, v in m.groupdict().items()}))
                at = m.end()
                break
        else:
            return text
        while at < len(text) and text[at].isspace():
            at += 1
    return " ".join(out)


# Terms the reading's prompt names in English letters, which the model often copies into a Hindi reading as they stand. Seen live
# 2026-12-27: "Bhakoot dosha", "Nadi dosha", "Manglik". Longer terms come first. Words that are also people's names (Guna, Tara,
# Gana, Varna, Uttam) are left out on purpose: the reading addresses the couple by the names they typed.
_READING_TERMS: Final[tuple[tuple[str, str], ...]] = (
    (r"Bhakoot Dosha?", "भकूट दोष"), (r"Nadi Dosha?", "नाड़ी दोष"), (r"(?:Mangal|Manglik) Dosha?", "मंगल दोष"),
    (r"Graha Maitri", "ग्रह मैत्री"), (r"Sade Sati", "साढ़े साती"), (r"Guna Milan", "गुण मिलान"),
    (r"Ashtakoota?", "अष्टकूट"), (r"Bhakoot", "भकूट"), (r"Manglik", "मांगलिक"), (r"Nadi", "नाड़ी"),
    (r"Kunda?li", "कुंडली"), (r"Nakshatra", "नक्षत्र"), (r"Lagna", "लग्न"), (r"Koota", "कूट"), (r"Dosha?", "दोष"),
)
# Not inside a longer word, and not inside a /learn/ address, whose parts are joined by "-" and "/".
_READING_PATTERNS: Final = tuple(
    (re.compile(r"(?<![A-Za-z0-9/-])" + term.replace(" ", r"[ \u00a0-]") + r"(?![A-Za-z0-9/-])", re.I), hindi)
    for term, hindi in _READING_TERMS
)


def reading_text(text: str, lang: str) -> str:
    """The written match reading with its astrology terms in the reader's script. It changes no other word, and no address.

    Done when a reading is SHOWN: readings are cached for good, so the ones already written carry the English terms.
    """
    if lang != "hi":
        return text
    for pattern, hindi in _READING_PATTERNS:
        text = pattern.sub(hindi, text)
    return text
