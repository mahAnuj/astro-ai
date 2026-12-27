"""The Panchang page's computed words in Hindi: yogas, karanas, Choghadiya windows and the notes beside them (owner, 2026-12-26).

`chart.py` and `muhurat.py` write these in English, and that English also goes into prompts, so it stays as it is. This module
turns the same strings into Hindi for the page. A string with no Hindi form comes back unchanged, so a name or a note added there
later shows in English instead of breaking the page; tests/test_hindi_panchang_matching.py reads the tables themselves and
fails on that. The weekday, tithi, nakshatra and sign names are in `i18n.panchang_name`.

Each Hindi line says what its English line says and no more: it adds no rule, no promise and no source.

COMPOSED, not harvested: for the list a native reader should check (#2079).
"""
from __future__ import annotations

from typing import Final

#: The city the page shows when the reader has chosen none (routes/panchang.py). Any other place is shown as it was typed.
_CITIES_HI: Final[dict[str, str]] = {"Mumbai, India": "मुंबई, भारत"}

_TEXT_HI: Final[dict[str, str]] = {
    # The 27 yogas of the almanac: chart._NITYA_YOGA_NAMES.
    "Vishkambha": "विष्कम्भ", "Priti": "प्रीति", "Ayushman": "आयुष्मान", "Saubhagya": "सौभाग्य", "Shobhana": "शोभन",
    "Atiganda": "अतिगण्ड", "Sukarma": "सुकर्मा", "Dhriti": "धृति", "Shula": "शूल", "Ganda": "गण्ड",
    "Vriddhi": "वृद्धि", "Dhruva": "ध्रुव", "Vyaghata": "व्याघात", "Harshana": "हर्षण", "Vajra": "वज्र",
    "Siddhi": "सिद्धि", "Vyatipata": "व्यतीपात", "Variyana": "वरीयान", "Parigha": "परिघ", "Shiva": "शिव",
    "Siddha": "सिद्ध", "Sadhya": "साध्य", "Shubha": "शुभ", "Shukla": "शुक्ल", "Brahma": "ब्रह्म",
    "Indra": "इन्द्र", "Vaidhriti": "वैधृति",
    # The 11 karanas: chart._MOVABLE_KARANA_NAMES, _FIXED_TAIL_KARANA_NAMES, _FIRST_KARANA_NAME.
    "Bava": "बव", "Balava": "बालव", "Kaulava": "कौलव", "Taitila": "तैतिल", "Gara": "गर", "Vanij": "वणिज", "Vishti": "विष्टि",
    "Shakuni": "शकुनि", "Chatushpada": "चतुष्पाद", "Naga": "नाग", "Kimstughna": "किंस्तुघ्न",
    # Choghadiya: muhurat._CHOGHADIYA_AUSPICIOUSNESS, names and ratings.
    "Amrit": "अमृत", "Shubh": "शुभ", "Labh": "लाभ", "Chal": "चर", "Rog": "रोग", "Kaal": "काल", "Udveg": "उद्वेग",
    "best": "सर्वोत्तम", "good": "उत्तम", "neutral": "सामान्य", "avoid": "वर्जित",
    # chart._TITHI_SIGNIFICANCE.
    "fasting day, spiritual introspection, avoid grains": "व्रत का दिन, आत्म-चिंतन, अन्न का त्याग",
    "breaking-fast day after Ekadashi, gentle refuelling": "एकादशी के बाद व्रत खोलने का दिन, हल्का भोजन",
    "Pradosh Vrat — evening Shiva worship, releasing tension": "प्रदोष व्रत: शाम को शिव की पूजा, तनाव छोड़ना",
    "sensitive day, meditation and quiet effort favoured": "संवेदनशील दिन, ध्यान और शांत काम के लिए अच्छा",
    "full moon — culmination, generosity, worship, emotional peak":
        "पूरा चाँद: पूर्णता, उदारता, पूजा, भावनाओं का चरम",
    "new moon — ancestral rites (Pitru), quiet resets, avoid new ventures":
        "नया चाँद: पितरों के कर्म, शांति से मन को फिर सँभालना, नए काम शुरू न करें",
    "Ganesh day — removing obstacles; a Rikta tithi, so the texts we hold do not favour starting new work on it":
        "गणेश का दिन: विघ्नों को दूर करना; यह रिक्ता तिथि है, इसलिए हमारे पास उपलब्ध ग्रंथ इसमें नया काम शुरू करने के पक्ष में नहीं हैं",
    "Nag/Saraswati themes — learning, arts, snakes in symbolism": "नाग और सरस्वती से जुड़ी: विद्या, कला, प्रतीक के रूप में सर्प",
    "Sun-themed — health, vitality, father matters": "सूर्य से जुड़ी: स्वास्थ्य, ऊर्जा, पिता से जुड़े विषय",
    "Durga/Shakti themes — courage, protection, inner resolve; Raman places the 8th on his avoid list for new undertakings, "
    "though Rao's table recommends it":
        "दुर्गा और शक्ति से जुड़ी: साहस, रक्षा, भीतर का संकल्प; रमन नए कामों के लिए अष्टमी को वर्जित तिथियों में रखते हैं, "
        "जबकि राव की तालिका में इसे अच्छा बताया गया है",
    "Devi themes — completion of a cycle of worship": "देवी से जुड़ी: पूजा के एक क्रम की पूर्णता",
    "Vijayadashami undertones — victory, right action": "विजयादशमी का भाव: विजय, सही कर्म",
    # chart._NITYA_YOGA_SIGNIFICANCE.
    "classically inauspicious — avoid new undertakings": "शास्त्रों में अशुभ: नए काम शुरू न करें",
    "favourable for accomplishment and completion": "काम सिद्ध और पूरा करने के लिए अनुकूल",
    "nectar-like; broadly favourable": "अमृत जैसा; सामान्य रूप से अनुकूल",
    "longevity and vitality themes": "लंबी आयु और ऊर्जा से जुड़ा",
    "good fortune, favourable for auspicious work": "सौभाग्य, शुभ कामों के लिए अनुकूल",
    "broadly auspicious": "सामान्य रूप से शुभ",
    "joy, celebration, favourable news": "आनंद, उत्सव, अच्छे समाचार",
    # chart._KARANA_SIGNIFICANCE.
    "Bhadra — traditionally avoided for auspicious beginnings": "भद्रा: परंपरा में शुभ काम की शुरुआत के लिए वर्जित",
    "fixed karana; suited to remedial and medicinal work": "स्थिर करण; उपचार और औषधि के काम के लिए उपयुक्त",
    "fixed karana; cattle, land and ancestral rites": "स्थिर करण; पशु, भूमि और पितरों के कर्म",
    "fixed karana; ancestral and propitiatory rites": "स्थिर करण; पितरों के कर्म और शांति कर्म",
    "fixed karana; favourable for auspicious beginnings": "स्थिर करण; शुभ काम की शुरुआत के लिए अनुकूल",
    "favourable for stable, long-lasting undertakings": "स्थिर और लंबे समय के कामों के लिए अनुकूल",
    "favourable for learning and devotional work": "विद्या और भक्ति के काम के लिए अनुकूल",
    "favourable for friendship and alliances": "मित्रता और मेल-जोल के लिए अनुकूल",
    "favourable for trade and negotiation": "व्यापार और बातचीत से सौदा तय करने के लिए अनुकूल",
    "favourable for agriculture and building": "खेती और निर्माण के लिए अनुकूल",
    "favourable for commerce and transactions": "वाणिज्य और लेन-देन के लिए अनुकूल",
}


def panchang_text(text: str, lang: str) -> str:
    """A yoga, karana or Choghadiya name, its rating, or a tithi/yoga/karana note, in the reader's language."""
    return _TEXT_HI.get(text, text) if lang == "hi" else text


def place_name(place: str, lang: str) -> str:
    """The default city in the reader's language. A place the reader typed or saved is unchanged."""
    return _CITIES_HI.get(place, place) if lang == "hi" else place
