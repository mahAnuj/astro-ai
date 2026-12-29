"""The kundli result page's computed words in Hindi: names, the yoga cards and the Manglik rules (owner, 2026-12-26).

`chart.py` writes these in English, and that English also goes into the reading's prompt, so it stays as it is. This module
turns the same strings into Hindi for the page. A string with no Hindi form comes back unchanged, so a rule added to chart.py
later shows in English instead of breaking the page; tests/test_hindi_kundli.py sweeps charts and fails on that.

Each Hindi line says what its English line says and no more: it adds no rule, no promise and no source. The book title stays in
English because the book is in English.

COMPOSED, not harvested: for the list a native reader should check (#2079).
"""
from __future__ import annotations

import re
from typing import Final

from astro_ai.i18n import panchang_name, planet_name

#: What the chart drawings print: the usual first letters, as on a printed Hindi kundli. Keyed by chart.PLANET_SHORT's values.
_SHORT_HI: Final[dict[str, str]] = {
    "Su": "सू", "Mo": "चं", "Ma": "मं", "Me": "बु", "Ju": "गु", "Ve": "शु", "Sa": "श", "Ra": "रा", "Ke": "के",
}

#: chart.RASHI_SHORT -> the sign's name, short enough in Hindi to print whole.
_SIGN_SHORT_HI: Final[dict[str, str]] = {
    "Ari": "मेष", "Tau": "वृषभ", "Gem": "मिथुन", "Can": "कर्क", "Leo": "सिंह", "Vir": "कन्या",
    "Lib": "तुला", "Sco": "वृश्चिक", "Sag": "धनु", "Cap": "मकर", "Aqu": "कुम्भ", "Pis": "मीन",
}

#: "in the Nth house", for a house number the reader counts from the Lagna.
_IN_HOUSE_HI: Final[dict[int, str]] = {
    1: "पहले", 2: "दूसरे", 3: "तीसरे", 4: "चौथे", 5: "पाँचवें", 6: "छठे",
    7: "सातवें", 8: "आठवें", 9: "नौवें", 10: "दसवें", 11: "ग्यारहवें", 12: "बारहवें",
}

# (what chart.py prints, the Hindi). `{name}` is a planet or a sign, `{n}` a number; both are put into the Hindi.
_ROWS: Final[tuple[tuple[str, str], ...]] = (
    # Yoga effects.
    ("Fiery great-man: courage, leadership, victory, occult skill",
     "अग्नि तत्व का महापुरुष योग: साहस, नेतृत्व, विजय, गूढ़ विद्याओं में कौशल"),
    ("Earthy great-man: learning, eloquence, systematic mind, business",
     "पृथ्वी तत्व का महापुरुष योग: विद्या, अच्छी वाणी, व्यवस्थित बुद्धि, व्यापार"),
    ("Ethery great-man: wisdom, dharma, respect, scholarly fame",
     "आकाश तत्व का महापुरुष योग: ज्ञान, धर्म, सम्मान, विद्वान के रूप में यश"),
    ("Watery great-man: beauty, luxury, art, marital happiness",
     "जल तत्व का महापुरुष योग: सौंदर्य, सुख-सुविधा, कला, वैवाहिक सुख"),
    ("Airy great-man: discipline, leadership of multitudes, charity",
     "वायु तत्व का महापुरुष योग: अनुशासन, बहुत लोगों का नेतृत्व, दान"),
    ("All comforts, royal stature; planets flanking the Sun on both sides",
     "सभी सुख, राजसी प्रतिष्ठा; सूर्य के दोनों ओर ग्रह"),
    ("Balanced outlook, truthful, content", "संतुलित दृष्टि, सत्यनिष्ठ, संतुष्ट"),
    ("Skillful, charitable, famous, learned", "कुशल, दानी, प्रसिद्ध, विद्वान"),
    ("Intelligence, skill, respect; bright mind", "बुद्धि, कौशल, सम्मान; तेज़ दिमाग"),
    ("Intelligence, skill, respect; bright mind (weakened — Mercury is combust within 6° of Sun)",
     "बुद्धि, कौशल, सम्मान; तेज़ दिमाग (कमज़ोर: बुध सूर्य से 6° के भीतर अस्त है)"),
    ("Pleasures, charity, wealth, vehicles, good servants", "सुख, दान, धन, वाहन, अच्छे सेवक"),
    ("Royal stature; intelligence, wealth, fame, self-earned success",
     "राजसी प्रतिष्ठा; बुद्धि, धन, यश, अपने बल पर सफलता"),
    ("Good-looking, disease-free, reputed, comfortable", "सुंदर रूप, नीरोग, प्रतिष्ठित, सुखी"),
    ("Lonely / unsupported Moon; emotional fragility — verify cancellations before alarm",
     "अकेला, बिना सहारे का चंद्र; भावनात्मक नाज़ुकता। चिंता करने से पहले इसके भंग होने के नियम जाँचें"),
    ("Worldly-wise, materially successful; energetic relationship with money",
     "दुनियादारी की समझ, भौतिक सफलता; धन के मामले में सक्रिय"),
    ("Fame, wealth, intelligence, virtue, favor from authority", "यश, धन, बुद्धि, सद्गुण, अधिकारियों की कृपा"),
    ("Fame, wealth, intelligence, virtue, favor from authority (weakened — Jupiter debilitated in Capricorn)",
     "यश, धन, बुद्धि, सद्गुण, अधिकारियों की कृपा (कमज़ोर: गुरु मकर राशि में नीच का है)"),
    ("Strength against enemies and illness; success after struggle", "शत्रुओं और रोग के सामने बल; संघर्ष के बाद सफलता"),
    ("Long life, fearlessness, learning, lasting prosperity", "लंबी आयु, निडरता, विद्या, स्थायी समृद्धि"),
    ("Frugality, independence, noble character", "मितव्ययिता, स्वतंत्रता, श्रेष्ठ चरित्र"),
    ("Righteous energy; courage directed at dharmic action", "धर्मपूर्ण ऊर्जा; धर्म के काम में लगा साहस"),
    ("Wealthy, intelligent, long-lived, victorious", "धनवान, बुद्धिमान, दीर्घायु, विजयी"),
    ("Ever-lasting fame, royal respect, virtue — clean reputation through career",
     "चिरस्थायी यश, राजसम्मान, सद्गुण; काम-काज में साफ़ छवि"),
    ("Abundant wealth — benefics concentrated in growth-houses", "प्रचुर धन; शुभ ग्रह उपचय यानी वृद्धि के भावों में"),
    ("Leadership at scale — minister, army chief, or trusted authority",
     "बड़े स्तर का नेतृत्व: मंत्री, सेनापति या भरोसेमंद अधिकारी"),
    # Yoga sources. The section number is `{n}`.
    ("Rao, Vedic Astrology: An Integrated Approach §{n}", "राव, Vedic Astrology: An Integrated Approach §{n}"),
    ("Rao, Vedic Astrology: An Integrated Approach §{n} — the 6° cut-off is ours, not his, and the weakening is contested",
     "राव, Vedic Astrology: An Integrated Approach §{n}; 6° की सीमा हमारी है, उनकी नहीं, और कमज़ोर होने पर मतभेद है"),
    ("Rao, Vedic Astrology: An Integrated Approach §{n} — simplified; his benefic-aspect condition is not applied",
     "राव, Vedic Astrology: An Integrated Approach §{n}; सरल रूप में, शुभ ग्रह वाली उनकी शर्त यहाँ नहीं जाँची गई"),
    # Manglik rules.
    ("Mars in own sign ({name})", "मंगल अपनी ही राशि {name} में"),
    ("Mars exalted in Capricorn", "मंगल मकर राशि में उच्च का"),
    ("Mars debilitated in Cancer (lacks strength to disturb)", "मंगल कर्क राशि में नीच का (बाधा डालने का बल नहीं)"),
    ("Mars in Libra (movable sign — Chara rashi cancellation)", "मंगल तुला राशि में (चर राशि का निवारण)"),
    ("Mars in Jupiter's sign ({name}) — dispositor benefic mitigates",
     "मंगल गुरु की राशि {name} में: राशि का स्वामी शुभ ग्रह है, इसलिए दोष हल्का"),
    ("Mars in Taurus (Venus's sign) — dispositor karaka softens marriage impact",
     "मंगल शुक्र की राशि वृषभ में: राशि का स्वामी विवाह का कारक है, इसलिए विवाह पर असर हल्का"),
    ("Cancer Lagna — Mars is Yogakaraka (rules 5th + 10th); excluded from dosha",
     "कर्क लग्न: मंगल योगकारक है (पाँचवें और दसवें भाव का स्वामी), इसलिए दोष में नहीं गिना जाता"),
    ("Leo Lagna — Mars is Yogakaraka (rules 4th + 9th); excluded from dosha",
     "सिंह लग्न: मंगल योगकारक है (चौथे और नौवें भाव का स्वामी), इसलिए दोष में नहीं गिना जाता"),
    ("Mars conjunct Jupiter (Jupiter neutralises Martian disturbance)", "मंगल और गुरु साथ (गुरु मंगल की बाधा को शांत करता है)"),
    ("Jupiter aspects Mars (primary classical Mangal Dosha cancellation)",
     "मंगल पर गुरु की दृष्टि (मंगल दोष का प्रमुख शास्त्रीय निवारण)"),
    ("Jupiter aspects the 7th house (marital karaka support)", "सातवें भाव पर गुरु की दृष्टि (विवाह के कारक का सहारा)"),
    ("Jupiter aspects the 7th lord ({name})", "सातवें भाव के स्वामी {name} पर गुरु की दृष्टि"),
    ("Venus conjunct Mars (relationship karaka channels Martian energy)",
     "शुक्र और मंगल साथ (संबंधों का कारक मंगल की ऊर्जा को दिशा देता है)"),
    ("Venus aspects Mars from 7th (opposition — relationship karaka moderates)",
     "मंगल पर सामने से शुक्र की सातवीं दृष्टि (संबंधों का कारक असर कम करता है)"),
    ("Mars combust (within {n}° of Sun)", "मंगल अस्त (सूर्य से {n}° के भीतर)"),
    # What the page prints beside each Manglik rule.
    ("widely repeated in the tradition; the modern textbook we checked lists different sign exceptions, house by house",
     "परंपरा में बहुत प्रचलित; जो आधुनिक पुस्तक हमने देखी, उसमें राशियों के अपवाद भाव के अनुसार अलग हैं"),
    ("widely repeated in the tradition; the modern textbook we checked also lists Mars-Jupiter conjunction",
     "परंपरा में बहुत प्रचलित; जो आधुनिक पुस्तक हमने देखी, उसमें भी मंगल-गुरु की युति दी गई है"),
    ("widely repeated in the tradition; sources differ, and the modern textbook we checked does not list it",
     "परंपरा में बहुत प्रचलित; स्रोतों में मतभेद है, और जो आधुनिक पुस्तक हमने देखी, उसमें यह नहीं है"),
    ("Classical compatibility practice", "कुंडली मिलान की पारंपरिक रीति"),
    ("unsourced: absent from the classical Kuja-dosha antidote lists we hold",
     "स्रोत नहीं मिला: कुज दोष के निवारणों की जो शास्त्रीय सूचियाँ हमारे पास हैं, उनमें यह नहीं है"),
)


def _pattern(english: str) -> re.Pattern[str]:
    """`english` as a whole-string pattern, its `{name}` and `{n}` open."""
    out = re.escape(english)
    return re.compile(out.replace(r"\{name\}", r"(?P<name>[A-Za-z]+)").replace(r"\{n\}", r"(?P<n>\d+(?:\.\d+)*)"))


_PATTERNS: Final = tuple((_pattern(en), hi) for en, hi in _ROWS)


def rule_text(text: str, lang: str) -> str:
    """A yoga's effect or source, or a Manglik rule's description or source, in the reader's language."""
    if lang != "hi":
        return text
    for pattern, hindi in _PATTERNS:
        m = pattern.fullmatch(text)
        if m:
            got = m.groupdict()
            return hindi.format(name=chart_name(got.get("name") or "", lang), n=got.get("n") or "")
    return text


def chart_name(name: str, lang: str) -> str:
    """A planet, a nakshatra, or a sign ("Leo" or "Leo (Simha)") in the reader's language. Anything else is unchanged."""
    if lang != "hi":
        return name
    return planet_name(name, lang) if planet_name(name, lang) != name else panchang_name(name.split(" (")[0], lang)


def chart_short(abbr: str, lang: str) -> str:
    """A planet's or a sign's short form inside a chart drawing."""
    if lang != "hi":
        return abbr
    return _SHORT_HI.get(abbr) or _SIGN_SHORT_HI.get(abbr, abbr)


def house_word(house: int, lang: str) -> str:
    """A house as it is said in a sentence: "2nd" in English, "दूसरे" in Hindi."""
    if lang == "hi":
        return in_house_hi(house)
    return f"{house}{'th' if 11 <= house <= 13 else {1: 'st', 2: 'nd', 3: 'rd'}.get(house % 10, 'th')}"


def in_house_hi(house: int) -> str:
    return _IN_HOUSE_HI.get(house, str(house))
