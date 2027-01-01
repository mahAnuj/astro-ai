"""The chart facts of the dasha reading, written by the site, and the rule that keeps the model's words to their meaning (2027-01-01).

Until now the model wrote the whole reading. It was given the right facts, a check took out a wrong sentence, and live readings still gave a
house the wrong ruler in a wording the check did not know ("Mercury, the ruler of your 2nd house"). So the two jobs are apart:

  page_facts          every position, ruler, dignity, aspect, friendship and date the page states, in English and Hindi, from the computed chart.
  says_a_chart_fact   true of a sentence of the model's that states one itself. It is taken out, right or wrong: the page has said it.

The words come from `knowledge/`: what a house is for from houses.md, what a planet stands for from grahas.md 3, dignity from 8.1, friendship
from 11.1, combustion from 12, aspects from aspects.md. tests/test_dasha_facts.py holds the tables here to those files. The Hindi is
composed, not harvested: for the list a native reader should check (#2079).
"""
from __future__ import annotations

import re
from datetime import date
from typing import Final

from astro_ai.chart import _VIM_YEARS, RASHI_LORDS, RASHIS, Chart, DashaState, planet_dignities
from astro_ai.i18n import planet_name
from astro_ai.kundli_hi import chart_name, house_word
from astro_ai.matching import _planet_relationship
from astro_ai.rashi_story import _MONTHS

#: What each house is for: (the words of `knowledge/houses.md` it rests on, English, Hindi).
HOUSE_IS_FOR: Final[dict[int, tuple[tuple[str, ...], str, str]]] = {
    1: (("body", "personality", "life\ndirection"), "body, personality and direction in life", "शरीर, व्यक्तित्व और जीवन की दिशा"),
    2: (("wealth", "family", "speech"), "money, family and speech", "धन, परिवार और वाणी"),
    3: (("younger siblings", "courage", "communication"), "courage, younger siblings and communication", "साहस, छोटे भाई-बहन और संवाद"),
    4: (("mother", "home", "property", "vehicles"), "mother, home, property and vehicles", "माता, घर, संपत्ति और वाहन"),
    5: (("children", "intellect", "love affairs"), "children, intellect and love", "संतान, बुद्धि और प्रेम"),
    6: (("enemies", "daily health", "debts", "service"), "daily work, health, debts and rivals", "रोज़ का काम, स्वास्थ्य, कर्ज़ और विरोधी"),
    7: (("marriage", "partnerships"), "marriage and partnerships", "विवाह और साझेदारी"),
    8: (("transformative", "inheritances", "hidden things"), "deep change, inheritance and hidden things", "गहरे बदलाव, विरासत और छिपी बातें"),
    9: (("father", "fortune", "religion", "higher learning"), "father, fortune, religion and higher learning", "पिता, भाग्य, धर्म और ऊँची शिक्षा"),
    10: (("career", "status", "recognition"), "career, status and recognition", "करियर, प्रतिष्ठा और पहचान"),
    11: (("gains", "elder siblings", "friend"), "gains, elder siblings and friends", "लाभ, बड़े भाई-बहन और मित्र"),
    12: (("expenditure", "foreign residence", "sleep", "liberation"), "expenses, foreign places, sleep and spiritual liberation",
         "ख़र्च, विदेश, नींद और मोक्ष"),
}
#: What each planet stands for, in the words of `knowledge/grahas.md` 3. For the model only.
STANDS_FOR: Final = {
    "Sun": "soul, authority, father, health, government", "Moon": "mind, mother, emotions, home", "Mars": "strength, courage, siblings, land",
    "Mercury": "speech, intellect, communication, trade, education", "Jupiter": "knowledge, happiness, children, wisdom, wealth",
    "Venus": "marriage, love, luxury, arts, vehicles", "Saturn": "service, discipline, delays",
    "Rahu": "ambition, foreign matters, unusual paths, technology", "Ketu": "detachment, spirituality, hidden knowledge"}

#: Rahu and Ketu, `knowledge/grahas.md` 11.1. The seven planets are in `matching._FRIENDS` and `_ENEMIES`, from the same table.
_NODES: Final = ("Rahu", "Ketu")
_NODE_FRIENDS: Final = ("Venus", "Saturn")
_NODE_ENEMIES: Final = ("Sun", "Moon", "Mars")
_COUNTS_AS: Final = {"friend": ("a friend", "मित्र"), "enemy": ("an enemy", "शत्रु"), "neutral": ("neutral", "सम (न मित्र, न शत्रु)")}


def friendship(a: str, b: str, lang: str = "en") -> str:
    """How two period lords stand to each other by nature, in a sentence. Empty when both are the same planet."""
    hi = lang == "hi"
    one, two = planet_name(a, lang), planet_name(b, lang)
    if a == b:
        return ""
    if a in _NODES and b in _NODES:
        return (f"हमारे स्रोत नहीं बताते कि {one} और {two} आपस में मित्र हैं या शत्रु।" if hi
                else f"The sources give no friendship or enmity between {one} and {two}.")
    if a in _NODES or b in _NODES:
        other = b if a in _NODES else a
        one, two = planet_name(a if a in _NODES else b, lang), planet_name(other, lang)
        two = two if hi else _the(two)
        stand = (("friends", "मित्र") if other in _NODE_FRIENDS else ("enemies", "शत्रु") if other in _NODE_ENEMIES
                 else ("neutral to each other", "एक-दूसरे के लिए सम (न मित्र, न शत्रु)"))[hi]
        if hi:
            return f"स्वभाव से {one} और {two} {stand} हैं (राहु और केतु पर परंपराएँ अलग-अलग हैं)।"
        return f"{one} and {two} are by nature {stand} (traditions vary on Rahu and Ketu)."
    there, back = _COUNTS_AS[_planet_relationship(a, b)][hi], _COUNTS_AS[_planet_relationship(b, a)][hi]
    if hi:
        return f"स्वभाव से {one} के लिए {two} {there} है, और {two} के लिए {one} {back} है।"
    one, two = (one, two) if hi else (_the(one), _the(two))
    return f"By nature {one} counts {two} {there}, and {two} counts {one} {back}."


# --------------------------------------------------------------------------- what the page says

#: Counted from the planet's own house. Every planet aspects the 7th; `knowledge/aspects.md` gives a further pair to these three alone.
_FURTHER_ASPECTS: Final = {"Mars": (4, 8), "Jupiter": (5, 9), "Saturn": (3, 10)}
_DIGNITY: Final = (
    ("EXALTED", "It is exalted there, the sign where a planet gives its best.", "यह वहाँ उच्च का है। ऐसी राशि में ग्रह अपना सबसे अच्छा फल देता है।"),
    ("OWN SIGN", "That is its own sign, where a planet is at home.", "यह इसकी अपनी राशि है, जहाँ ग्रह सहज रहता है।"),
    ("DEBILITATED", "It is debilitated there, a sign where a planet's results are held back.",
     "यह वहाँ नीच का है। ऐसी राशि में ग्रह के फल रुक-रुककर मिलते हैं।"),
)
_COMBUST: Final = ("It is so close to the Sun that the tradition calls it combust, which weakens it.",
                   "यह सूर्य के इतने पास है कि परंपरा इसे अस्त कहती है, और इससे यह कमज़ोर होता है।")


def _aspected(planet: str, house: int) -> list[int]:
    return sorted((house + n - 2) % 12 + 1 for n in (7, *_FURTHER_ASPECTS.get(planet, ())))


def _day(d: date, lang: str) -> str:
    return f"{d.day} {_MONTHS[d.month - 1][lang == 'hi']} {d.year}"


def _and(words: list[str], lang: str) -> str:
    return words[0] if len(words) == 1 else f"{', '.join(words[:-1])} {'और' if lang == 'hi' else 'and'} {words[-1]}"


def _houses(houses: list[int], lang: str) -> str:
    """ "your 4th house (mother, home, property and vehicles) and your 5th house (...)". """
    if lang == "hi":
        return _and([f"{house_word(h, lang)} भाव ({HOUSE_IS_FOR[h][2]})" for h in houses], lang)
    return _and([f"your {house_word(h, lang)} house ({HOUSE_IS_FOR[h][1]})" for h in houses], lang)


def _ruled(chart: Chart, planet: str) -> list[int]:
    lagna = RASHIS.index(chart.lagna_rashi)
    return [n + 1 for n in range(12) if RASHI_LORDS[(lagna + n) % 12] == planet]


def _stands(chart: Chart, planet: str, lang: str) -> str:
    """Where one planet is: sign and house."""
    p = next(x for x in chart.planets if x.name == planet)
    name = planet_name(planet, lang)
    if lang == "hi":
        return f"{name} {chart_name(p.rashi, lang)} राशि में है, यानी आपके {_houses([p.house], lang)} में।"
    return f"In your birth chart {_the(name)} is in {p.rashi.split(' (')[0]}, {_houses([p.house], lang)}."


def _the(name: str) -> str:
    return f"the {name}" if name in ("Sun", "Moon") else name


def _cap(text: str) -> str:
    return text[:1].upper() + text[1:]


def _whole(chart: Chart, planet: str, lang: str) -> str:
    """Everything the page says of a running planet: where it is, its dignity, who is with it, the houses it rules and aspects.

    The planet is named again after the line about its neighbours: an "it" there would read as one of them.
    """
    hi = lang == "hi"
    out = [_stands(chart, planet, lang)]
    tags = next((tags for p, tags in planet_dignities(chart) if p.name == planet), [])
    out += [(en, hindi)[hi] for tag, en, hindi in _DIGNITY if tag in tags][:1]
    if any(tag.startswith("COMBUST") for tag in tags):
        out.append(_COMBUST[hi])
    house = next(p.house for p in chart.planets if p.name == planet)
    beside = [planet_name(p.name, lang) for p in chart.planets if p.house == house and p.name != planet]
    if beside:
        out.append(f"{_and(beside, lang)} भी उसी भाव में {'है' if len(beside) == 1 else 'हैं'}।" if hi
                   else f"{_cap(_and([_the(b) for b in beside], lang))} {'is' if len(beside) == 1 else 'are'} in that house too.")
    name = planet_name(planet, lang)
    ruled = _ruled(chart, planet)   # none for Rahu and Ketu: this site gives the twelve signs to the seven planets
    seen = _houses(_aspected(planet, house), lang)
    if hi:
        out += [f"{name} आपके {_houses(ruled, lang)} का स्वामी है।"] if ruled else []
        out.append(f"{name} की दृष्टि आपके {seen} पर है।")
    else:
        out += [f"{_cap(_the(name))} rules {_houses(ruled, lang)}."] if ruled else []
        out.append(f"{_cap(_the(name))} aspects {seen}.")
    return " ".join(out)


def _together(chart: Chart, a: str, b: str, lang: str) -> str:
    hi = lang == "hi"
    one, two = (planet_name(x, lang) if hi else _the(x) for x in (a, b))
    if a == b:
        return f"महादशा और अंतर्दशा, दोनों के स्वामी {one} हैं।" if hi else f"{_cap(one)} rules both the Mahadasha and the Antardasha."
    house = {p.name: p.house for p in chart.planets}
    out = [friendship(a, b, lang)]
    if house[a] == house[b]:
        out.append(f"दोनों आपके {_houses([house[a]], lang)} में साथ हैं।" if hi else f"They sit together in {_houses([house[a]], lang)}.")
        return " ".join(out)
    out.append(f"{one} आपके {house_word(house[a], lang)} भाव में है और {two} {house_word(house[b], lang)} भाव में।" if hi
               else f"{_cap(one)} sits in your {house_word(house[a], lang)} house and {two} in your {house_word(house[b], lang)}.")
    looks = [x for x, y in ((a, b), (b, a)) if house[y] in _aspected(x, house[x])]
    if len(looks) == 2:
        out.append("दोनों की दृष्टि एक-दूसरे पर है।" if hi else "Each aspects the other.")
    elif looks:
        x, y = (one, two) if looks[0] == a else (two, one)
        out.append(f"{x} की दृष्टि {y} पर है।" if hi else f"{_cap(x)} aspects {y}.")
    else:
        out.append("किसी की दृष्टि दूसरे पर नहीं है।" if hi else "Neither aspects the other.")
    return " ".join(out)


def _now(dasha: DashaState, lang: str) -> str:
    maha, antar = dasha.mahadasha, dasha.antardasha
    years = _VIM_YEARS[maha.lord]
    born_in_it = bool(dasha.sequence) and dasha.active_index == 0
    m, a = (planet_name(x.lord, lang) for x in (maha, antar))
    if lang == "hi":
        return (f"आप {m} की महादशा में हैं। यह महादशा कुल {years} साल की होती है। "
                + (f"आपके जन्म के समय यह चल रही थी, और {_day(maha.end, lang)} तक चलेगी। " if born_in_it
                   else f"आपके लिए यह {_day(maha.start, lang)} से {_day(maha.end, lang)} तक है। ")
                + f"इसके भीतर अभी {a} की अंतर्दशा है, {_day(antar.start, lang)} से {_day(antar.end, lang)} तक।")
    return (f"You are in the {m} Mahadasha. A full {m} Mahadasha lasts {years} years. "
            + (f"It was already running when you were born, and it ends on {_day(maha.end, lang)}. " if born_in_it
               else f"Yours runs from {_day(maha.start, lang)} to {_day(maha.end, lang)}. ")
            + f"Inside it you are now in the {a} Antardasha, from {_day(antar.start, lang)} to {_day(antar.end, lang)}.")


def _next_lord(dasha: DashaState) -> str | None:
    """Who rules the next Antardasha. After a Mahadasha's last one comes the next Mahadasha, which opens with its own lord."""
    coming = dasha.upcoming_antardashas[0] if dasha.upcoming_antardashas else dasha.next_mahadasha
    return coming.lord if coming else None


def _ahead(chart: Chart, dasha: DashaState, lang: str) -> str:
    hi = lang == "hi"
    maha, antar, after = dasha.mahadasha, dasha.antardasha, dasha.next_mahadasha
    m, a = (planet_name(x.lord, lang) for x in (maha, antar))
    out = [f"{a} की अंतर्दशा {_day(antar.end, lang)} को पूरी होगी।" if hi else f"The {a} Antardasha ends on {_day(antar.end, lang)}."]
    if dasha.upcoming_antardashas:
        n = dasha.upcoming_antardashas[0]
        name = planet_name(n.lord, lang)
        out.append(f"उसके बाद {name} की अंतर्दशा है, {_day(n.end, lang)} तक।" if hi
                   else f"The {name} Antardasha follows, until {_day(n.end, lang)}.")
        out.append(_stands(chart, n.lord, lang))
    else:
        out.append(f"यह {m} की महादशा की आख़िरी अंतर्दशा है।" if hi else f"It is the last Antardasha of the {m} Mahadasha.")
    if after:
        name, years = planet_name(after.lord, lang), _VIM_YEARS[after.lord]
        out.append(f"{m} की महादशा {_day(maha.end, lang)} को पूरी होगी, और फिर {name} की महादशा {years} साल चलेगी।" if hi
                   else f"The {m} Mahadasha ends on {_day(maha.end, lang)}, and the {name} Mahadasha then runs for {years} years.")
        if not dasha.upcoming_antardashas:
            out.append(f"वह {name} की ही अंतर्दशा से शुरू होती है।" if hi else f"It opens with the Antardasha of {_the(name)} itself.")
            out.append(_stands(chart, after.lord, lang))
    return " ".join(out)


#: The five parts of a reading. The remedies are the sixth (`dasha_remedies`).
_TITLES: Final = (
    ("Where you are in the Dasha journey", "दशा की यात्रा में आप कहाँ हैं"), ("The Mahadasha backdrop ({m})", "महादशा की पृष्ठभूमि ({m})"),
    ("The Antardasha flavour ({a})", "अंतर्दशा का रंग ({a})"), ("How these two interact for you", "दोनों का आप पर मिला-जुला असर"),
    ("The road ahead", "आगे का रास्ता"))
PARTS: Final = len(_TITLES)


def page_facts(chart: Chart, dasha: DashaState, lang: str = "en") -> list[tuple[str, str]]:
    """(title, what the chart says) for each part of the reading, in the reader's language. Every word is computed or from a table."""
    m, a = dasha.mahadasha.lord, dasha.antardasha.lord
    again = (f"इस अंतर्दशा के स्वामी भी {planet_name(a, lang)} ही हैं, इसलिए ऊपर कही बातें यहाँ भी लागू होती हैं।" if lang == "hi"
             else f"{_cap(_the(a))} rules this Antardasha too, so what your chart says above holds here as well.")
    said = (_now(dasha, lang), _whole(chart, m, lang), again if m == a else _whole(chart, a, lang), _together(chart, m, a, lang), _ahead(chart, dasha, lang))
    names = {"m": planet_name(m, lang), "a": planet_name(a, lang)}
    return [(title[lang == "hi"].format(**names), facts) for title, facts in zip(_TITLES, said, strict=True)]


# --------------------------------------------------------------------------- what the model may say

def lords_of_part(dasha: DashaState, part: int) -> set[str]:
    """The planets the model may name in a part: the two running ones, and in the last part the ones that come next."""
    lords = {dasha.mahadasha.lord, dasha.antardasha.lord}
    if part == PARTS - 1:
        lords |= {_next_lord(dasha) or "", dasha.next_mahadasha.lord if dasha.next_mahadasha else ""} - {""}
    return lords


def facts_for_prompt(chart: Chart, dasha: DashaState) -> str:
    """The user message's facts and the model's own job. The system prompt still asks for houses and dates, so this says who writes them."""
    shown = "\n".join(f"{n}. {title}: {facts}" for n, (title, facts) in enumerate(page_facts(chart, dasha), 1))
    lords = sorted(lords_of_part(dasha, PARTS - 1))
    return (
        "--- WHAT THE PAGE ALREADY SAYS (the site prints this above your words in each section) ---\n"
        f"{shown}\n\n"
        "--- WHAT EACH PLANET STANDS FOR (use no other meanings) ---\n"
        + "\n".join(f"{lord}: {STANDS_FOR[lord]}" for lord in lords)
        + "\n\n--- YOUR PART (where this differs from the instructions above, follow this) ---\n"
        "Write only what those facts MEAN for the seeker's daily life, and how to live through the period. The chart facts are printed for you, "
        "so do not repeat them. Every sentence of yours that holds one of these is deleted: a house number, a zodiac sign, a ruler, an aspect, a "
        "dignity, where a planet is placed, whether it is strong or weak, who is whose friend or enemy, a date, a year, any digit, any length of "
        f"time, or a planet other than {dasha.mahadasha.lord} and {dasha.antardasha.lord}"
        f" (in The road ahead also {' and '.join(sorted(lords_of_part(dasha, PARTS - 1) - lords_of_part(dasha, 0))) or 'no other'}).\n"
        "Say \"your home\" or \"your work\", never \"your 4th house\". Draw life areas only from the brackets in the facts. "
        "Start each section with its `## ` heading, in the same order, 100 to 160 words each. Leave out Remedies: the site writes them."
    )


#: Every name a reading gives a planet or a sign, in both languages. "रवि" is the Sun, and a reading has called Rahu that.
_PLANET_NAMES: Final = {
    "Sun": "Sun|Surya|Ravi|सूर्य|सूर्यदेव|रवि", "Moon": "Moon|Chandra|चंद्र|चन्द्र|चंद्रमा|चन्द्रमा", "Mars": "Mars|Mangal|मंगल",
    "Mercury": "Mercury|Budh|Budha|बुध", "Jupiter": "Jupiter|Guru|Brihaspati|गुरु|बृहस्पति", "Venus": "Venus|Shukra|शुक्र",
    "Saturn": "Saturn|Shani|शनि|शनिदेव|शनैश्चर", "Rahu": "Rahu|राहु|राहू", "Ketu": "Ketu|केतु|केतू"}
_SIGNS: Final = (
    "Aries|Mesha|मेष|Taurus|Vrishabha|वृषभ|Gemini|Mithuna|मिथुन|Cancer|Karka|कर्क|Leo|Simha|सिंह|Virgo|Kanya|कन्या|Libra|Tula|तुला|Scorpio|Vrishchika"
    "|वृश्चिक|Sagittarius|Dhanu|धनु|Capricorn|Makara|मकर|Aquarius|Kumbha|कुम्भ|कुंभ|Pisces|Meena|मीन")


def _word(names: str, flags: int = 0) -> re.Pattern[str]:
    # \b does not see where a Hindi word ends: a vowel sign is not a letter to it. "रविवार" is not "रवि".
    return re.compile(rf"(?<![\w\u0900-\u0963])(?:{names})(?![\w\u0900-\u0963])", flags)


_PLANET: Final = {planet: _word(names) for planet, names in _PLANET_NAMES.items()}
_ORDINAL: Final = "first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth"
_ORDINAL_HI: Final = (
    "पहले|प्रथम|दूसरे|द्वितीय|तीसरे|तृतीय|चौथे|चतुर्थ|पाँचवें|पांचवें|पंचम|छठे|छठवें|षष्ठ|सातवें|सप्तम|आठवें|अष्टम|नौवें|नवें|नवम|दसवें|दशम|ग्यारहवें|एकादश|बारहवें|द्वादश")
_COUNT: Final = ("one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty"
                 "|half|couple of")
_COUNT_HI: Final = ("एक|दो|तीन|चार|पाँच|पांच|छह|छः|छे|सात|आठ|नौ|दस|ग्यारह|बारह|तेरह|चौदह|पंद्रह|पन्द्रह|सोलह|सत्रह|अठारह|अट्ठारह|उन्नीस|बीस|आधे|डेढ़|ढाई")
_MONTH: Final = "|".join(m[0] for m in _MONTHS)
#: A chart fact whatever planet it is about: a digit, a house, a sign, a dignity, a date, a length of time, how far along the period is.
_ALWAYS: Final = tuple((
    re.compile(r"\d"),
    _word(rf"(?:{_ORDINAL})[\s-]+(?:house|lord|bhava)s?|houses? (?:of|lord|ruler)s?|lords? of (?:the|your)|lagna|ascendant|zodiac|nakshatras?|rashis?", re.I),
    _word(_SIGNS),
    _word(rf"(?:{_ORDINAL_HI}) भाव|भाव (?:का|के) स्वामी|लग्न|लग्नेश|नक्षत्र|राशि|राशियों"),
    _word(r"exalt\w*|debilitat\w*|combust\w*|retrograde|conjunct\w*|conjoin\w*|own sign|stelli\w+|स्वराशि|युति|वक्री", re.I),
    _word(rf"(?i:in|by|until|till|since|from|after|before|of|through) (?:early |late |mid-?)?(?:{_MONTH})"),
    _word("|".join(m[1] for m in _MONTHS if m[1] != "मई") + "|मई (?:में|तक|से|के)"),
    _word(rf"(?:{_COUNT})[\s\u2010-\u2015-]+(?:an? )?(?:more )?(?:years?|months?|weeks?|decades?)", re.I),
    _word(rf"(?:{_COUNT_HI}) (?:और )?(?:साल|सालों|वर्ष|वर्षों|वर्षीय|बरस|महीने|महीनों|माह|हफ़्ते|हफ्ते|दशक)"),
    _word(r"(?:middle|midpoint|half|halfway|beginning|start|end|early|final|last|closing|opening|first) (?:point )?(?:of|through|into|stretch|part|phase|stage|years|months)"
          r" (?:of )?(?:the|this|your|its)? ?(?:\w+ )?(?:mahadasha|antardasha|period|sub-?period|dasha|chapter|cycle)", re.I),
    _word(r"(?:महादशा|अंतर्दशा|दशा|अवधि) (?:के|की|का) (?:मध्य|बीच|बीचोंबीच|आख़िरी|आखिरी|अंतिम|शुरुआती|पहले|पहला|शुरुआत)"),
))
#: A chart fact when the sentence names a planet, or speaks of "the planet" or of both: where it is, how strong, what it rules or looks at.
_OF_A_PLANET: Final = tuple((
    _word(r"(?:is |are |being |well[- ]|badly )?(?:placed|positioned|posited|located|situated)|placement|position of|sits?|sitting|seated|occup(?:y|ies|ying)|resid(?:es|ing)", re.I),
    _word(r"(?:is|are|stands?|being) (?:\w+ )?(?:strong|weak|powerful|afflicted|dignified)|strong in|weak in|dignity", re.I),
    _word(r"rul(?:es(?! (?:and|or|that|of)\b)|ed by|er of|ers of|ing) \w+|rulers?|owns?|owner|lord(?:ship)? over", re.I),
    _word(r"aspect(?:s|ed|ing)?(?= (?:on|to|your|the|from|by|it|its|upon|over|each)\b)", re.I),
    _word(r"(?<!महादशा )(?<!अंतर्दशा )(?<!दशा )(?:का|के|की) स्वामी|स्वामित्व|दृष्टि|स्थित|विराजमान|बैठा|बैठे|बलवान|बली|कमज़ोर|कमजोर|निर्बल|पीड़ित|उच्च (?:का|के|की)|नीच|अस्त(?!-)"),
))
_PLANET_OR_PAIR: Final = _word(r"(?:the|this|that|both|these|either|two) planets?|the two|यह ग्रह|ये ग्रह|दोनों", re.I)
_FRIENDS: Final = _word(r"friend\w*|enem\w+|neutral|hostile|all(?:y|ies)|rivals?|मित्र|मित्रता|शत्रु|शत्रुता|दुश्मन|दोस्त", re.I)
_MAHA: Final = r"(?:Maha[\s-]?[dD]asha|major period|main period|महादशा|महादाशा)"
_ANTAR: Final = r"(?:Antar[\s-]?[dD]asha|Bhukti|sub[\s-]?period|अं(?:तर्|तर|त)द(?:शा|ाशा)|अन्तर्दशा|अन्तरदशा|उपदशा)"
_SAYS_NEXT: Final = re.compile(rf"\bnext {_ANTAR}|अगल[ाीे] {_ANTAR}", re.I)


def _of_period(period: str) -> dict[str, re.Pattern[str]]:
    """For each planet: "the Saturn Antardasha", "Saturn's Antardasha", "the Antardasha of Saturn", "शनि की अंतर्दशा", "अंतर्दशा के स्वामी शनि"."""
    return {planet: re.compile(
        rf"(?<![\w\u0900-\u0963])(?:(?:{names})(?:['’]s)?(?: (?:की|के|का))? {period}"
        rf"|{period},? (?:of|lord,?|ruler,?|(?:के|का) स्वामी(?: ग्रह)?,?) (?:the )?(?:{names})(?![\w\u0900-\u0963]))")
        for planet, names in _PLANET_NAMES.items()}


#: The model sets "**Saturn** Antardasha" with marks, narrow spaces and its own hyphens. A rule must not miss a sentence for that.
_AS_TYPED: Final = str.maketrans({"*": "", "\u00a0": " ", "\u202f": " ", "\u2009": " ", "\u2010": "-", "\u2011": "-"})
_ITS_MAHA: Final = _of_period(_MAHA)
_ITS_ANTAR: Final = _of_period(_ANTAR)


def says_a_chart_fact(sentence: str, dasha: DashaState, part: int) -> bool:
    """True of a sentence of the model's that states what only the site may state, or names a planet that has no business in this part.

    It does not ask whether the sentence is right. That question needed a pattern for every way of being wrong, and one was always missing.
    """
    sentence = sentence.translate(_AS_TYPED)
    if any(rule.search(sentence) for rule in _ALWAYS):
        return True
    named = {planet for planet, name in _PLANET.items() if name.search(sentence)}
    if named - lords_of_part(dasha, part):
        return True
    if (named or _PLANET_OR_PAIR.search(sentence)) and any(rule.search(sentence) for rule in _OF_A_PLANET):
        return True
    if (len(named) > 1 or _PLANET_OR_PAIR.search(sentence)) and _FRIENDS.search(sentence):
        return True
    coming, after = _next_lord(dasha), dasha.next_mahadasha.lord if dasha.next_mahadasha else None
    if any(p not in (dasha.mahadasha.lord, after) for p in named if _ITS_MAHA[p].search(sentence)):
        return True
    if any(p not in (dasha.antardasha.lord, coming) for p in named if _ITS_ANTAR[p].search(sentence)):
        return True
    return bool(named) and bool(_SAYS_NEXT.search(sentence)) and coming not in named
