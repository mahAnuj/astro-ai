"""The "Remedies for the Antardasha" part of the dasha reading, written from our sources and not by the model (2026-12-30).

`dasha_deep_dive.txt` asked the model for three to five remedies, a mantra and a closing Sanskrit line, and gave it no source for
any of them. It answered from its training: a live reading gave a "Shani Gayatri Mantra" found nowhere in `knowledge/`. A remedy
here depends on one thing only, the planet that rules the current Antardasha, and `knowledge/remedies.md` has a row for each of
the nine. So the section is a lookup, the same for everyone under that planet. It replaces the one the model writes.

Every row says where it comes from: good deed §5, grain §5.1, mantra §6.3, deity §7.1. What §11.2 records as our own additions to
§5 (blood donation, supporting artists, serving the elderly, supporting renunciates) is left out. Venus has no named grain and
Ketu has none at all, so theirs are not filled in. The weekday goes with the mantra only, because that is all the source ties it
to (§12, row 11); Rahu and Ketu rule no weekday. No stone is suggested (§1.4). tests/test_dasha_remedies.py reads the tables and
fails when a row here says something they do not.

The Hindi is composed, not harvested: for the list a native reader should check (#2079). Standard library only.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Final


@dataclass(frozen=True)
class Remedy:
    deed_source: str              # the words of remedies.md §5 that `deed` rests on
    deed: tuple[str, str]         # (English, Hindi), as everywhere below
    grain: tuple[str, str] | None
    deities: tuple[tuple[str, str], ...]
    mantra: str                   # Devanagari, as the source asks (§6.1)
    mantra_roman: str             # §6.3, exactly
    weekday: tuple[str, str] | None


REMEDIES: Final[dict[str, Remedy]] = {
    "Sun": Remedy(
        "Visit temple; donate money to a temple; help temple administration",
        ("Visit a temple, give to it, or help the people who run it.", "मंदिर जाएँ, वहाँ दान दें, या मंदिर की व्यवस्था में हाथ बँटाएँ।"),
        ("wheat", "गेहूँ"), (("Shiva", "शिव"), ("Rama", "राम")),
        "ॐ ह्रां ह्रीं ह्रौं सः सूर्याय नमः", "Om Hraam Hreem Hraum Sah Suryaya Namah", ("Sunday", "रविवार")),
    "Moon": Remedy(
        "Donate to music institution; help a lady in need",
        ("Give to a place that teaches music, or help a woman in need.", "संगीत सिखाने वाली संस्था को दान दें, या किसी ज़रूरतमंद महिला की मदद करें।"),
        ("rice", "चावल"), (("Gauri", "गौरी"), ("Lalita", "ललिता"), ("Saraswati", "सरस्वती")),
        "ॐ श्रां श्रीं श्रौं सः चन्द्राय नमः", "Om Shraam Shreem Shraum Sah Chandraya Namah", ("Monday", "सोमवार")),
    "Mars": Remedy(
        "Physical exercise; donate money to a school gym",
        ("Take regular physical exercise, or give to a school's gym.", "नियमित व्यायाम करें, या किसी स्कूल की व्यायामशाला के लिए दान दें।"),
        ("toor dal", "तूर (अरहर) दाल"), (("Hanuman", "हनुमान"), ("Rudra", "रुद्र"), ("Kartikeya", "कार्तिकेय")),
        "ॐ क्रां क्रीं क्रौं सः भौमाय नमः", "Om Kraam Kreem Kraum Sah Bhaumaya Namah", ("Tuesday", "मंगलवार")),
    "Mercury": Remedy(
        "Donate to organizations of scholars; get blessings from a scholar",
        ("Give to a group that supports learning, or ask a learned person for their blessing.",
         "विद्वानों की किसी संस्था को दान दें, या किसी विद्वान का आशीर्वाद लें।"),
        ("moong dal", "मूँग दाल"), (("Vishnu", "विष्णु"), ("Narayana", "नारायण"), ("Buddha", "बुद्ध")),
        "ॐ ब्रां ब्रीं ब्रौं सः बुधाय नमः", "Om Braam Breem Braum Sah Budhaya Namah", ("Wednesday", "बुधवार")),
    "Jupiter": Remedy(
        "Respect and donate to a learned Brahmin/priest",
        ("Show respect to a learned priest, and give something to them.", "किसी विद्वान पुरोहित का आदर करें और उन्हें दान दें।"),
        ("chickpeas", "चना"), (("Hayagreeva", "हयग्रीव"), ("Vishnu", "विष्णु"), ("Parameswara", "परमेश्वर")),
        "ॐ ग्रां ग्रीं ग्रौं सः गुरवे नमः", "Om Graam Greem Graum Sah Gurave Namah", ("Thursday", "गुरुवार")),
    "Venus": Remedy(
        "Read poetry; help a poet",
        ("Read poetry, or help a poet.", "कविता पढ़ें, या किसी कवि की मदद करें।"),
        ("a whitish grain (our source names no single one)", "सफ़ेद रंग का कोई अन्न (हमारे स्रोत में किसी एक का नाम नहीं है)"),
        (("Lakshmi", "लक्ष्मी"), ("Parvati", "पार्वती")),
        "ॐ द्रां द्रीं द्रौं सः शुक्राय नमः", "Om Draam Dreem Draum Sah Shukraya Namah", ("Friday", "शुक्रवार")),
    "Saturn": Remedy(
        "Perform physical labor; help manual laborers",
        ("Do some physical work yourself, or help people who live by manual work.", "स्वयं कुछ शारीरिक श्रम करें, या मेहनत-मज़दूरी करने वालों की मदद करें।"),
        ("sesame seeds", "तिल"), (("Vishnu", "विष्णु"), ("Brahma", "ब्रह्मा")),
        "ॐ प्रां प्रीं प्रौं सः शनैश्चराय नमः", "Om Praam Preem Praum Sah Shanaishcharaya Namah", ("Saturday", "शनिवार")),
    "Rahu": Remedy(
        "Donate to a research organization; go on a pilgrimage",
        ("Give to a research organisation, or go on a pilgrimage.", "किसी शोध संस्था को दान दें, या तीर्थ यात्रा पर जाएँ।"),
        ("black gram (urad dal)", "उड़द दाल"), (("Durga", "दुर्गा"), ("Narasimha", "नरसिंह")),
        "ॐ भ्रां भ्रीं भ्रौं सः राहवे नमः", "Om Bhraam Bhreem Bhraum Sah Rahave Namah", None),
    "Ketu": Remedy(
        "Meditation",
        ("Sit in meditation for a little while each day.", "रोज़ थोड़ी देर ध्यान करें।"),
        None, (("Ganesha", "गणेश"),),
        "ॐ स्रां स्रीं स्रौं सः केतवे नमः", "Om Sraam Sreem Sraum Sah Ketave Namah", None),
}

_TITLE: Final = ("Remedies for the Antardasha", "अंतर्दशा के उपाय")


def _any_of(names: list[str], word: str) -> str:
    return names[0] if len(names) == 1 else f"{', '.join(names[:-1])} {word} {names[-1]}"


def remedies_section(planet: str, planet_label: str, lang: str = "en") -> tuple[str, str] | None:
    """(title, body) for the Antardasha lord, or None for a name we hold no row for. `planet_label` is its name in `lang`."""
    row = REMEDIES.get(planet)
    if row is None:
        return None
    hi = lang == "hi"
    i = 1 if hi else 0
    deities = [d[i] for d in row.deities]
    if hi:
        lines = [f"इस अंतर्दशा के स्वामी {planet_label} हैं। परंपरा उनके लिए ये सरल उपाय बताती है। जो सहज लगे, वही चुनें।", "",
                 f"- **अच्छा कर्म:** {row.deed[i]}"]
        if row.grain:
            lines.append(f"- **अन्न दान:** {row.grain[i]}।")
        lines.append(f"- **पूजा:** {_any_of(deities, 'या')} की प्रार्थना करें।")
        day = f" {row.weekday[i]} इसके जप के लिए सबसे अच्छा दिन माना जाता है।" if row.weekday else ""
        lines.append(f"- **मंत्र:** {row.mantra}।{day} पहले किसी जानकार से इसका सही उच्चारण सीख लें।")
        lines += ["", "यहाँ हम कोई रत्न नहीं सुझाते, क्योंकि ग़लत रत्न हालात बिगाड़ सकता है। पहले किसी जानकार ज्योतिषी से पूछें। "
                      "महँगी पूजा की ज़रूरत नहीं है।", "",
                  "उपाय कठिन समय को सहने में मदद करते हैं। वे उसे मिटाते नहीं।"]
    else:
        lines = [f"{planet_label} rules this Antardasha. These are the simple remedies the tradition gives for it. "
                 "Choose the one that comes naturally to you.", "",
                 f"- **A good deed:** {row.deed[i]}"]
        if row.grain:
            lines.append(f"- **A grain to give away:** {row.grain[i]}.")
        lines.append(f"- **Prayer:** pray to {_any_of(deities, 'or')}.")
        day = f" {row.weekday[i]} is held to be the best day to repeat it." if row.weekday else ""
        lines.append(f"- **Mantra:** {row.mantra} (roughly \"{row.mantra_roman}\").{day} Learn the right sound first from someone who knows it.")
        lines += ["", "We suggest no gemstone here, because the wrong stone can make things worse. Ask a knowledgeable astrologer first. "
                      "You do not need an expensive puja.", "",
                  "A remedy helps you live through a hard period. It does not take the period away."]
    return _TITLE[i], "\n".join(lines)


def remedy_rules(planets: list[str]) -> str:
    """The `--- REMEDY RULES ---` block of an /ask question about remedies: one line for each planet, in English. "" for none.

    The words of the mantra are left out: ask.txt keeps an answer free of planet names, and a mantra is made of one.
    """
    lines = []
    for planet in dict.fromkeys(planets):
        row = REMEDIES.get(planet)
        if row is None:
            continue
        grain = f" Grain to give away: {row.grain[0]}." if row.grain else ""
        lines.append(f"- {planet}: {row.deed[0]}{grain} Prayer to {_any_of([d[0] for d in row.deities], 'or')}.")
    return "--- REMEDY RULES ---\n" + "\n".join(lines) if lines else ""
