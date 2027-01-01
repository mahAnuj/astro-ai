"""What the dasha reading may say about its two period lords, computed (2026-12-30).

`dasha_deep_dive.txt` asks the model to weigh houses, aspects, dignity and the friendship of the two lords, and the message held only the
positions, so it made the rest up. Read live, for a Libra Lagna in Rahu-Saturn: "Saturn rules the 10th from Libra" (the 10th is Cancer, the
Moon's) and "Rahu and Saturn are natural enemies" (`knowledge/grahas.md` 11.1 calls them friendly).
"""
from __future__ import annotations

import re
from typing import Final

from astro_ai.chart import (
    _VIM_YEARS,
    RASHI_LORDS,
    RASHIS,
    Chart,
    DashaState,
    format_planet_dignity_for_prompt,
)
from astro_ai.matching import _planet_relationship

#: Rahu and Ketu, `knowledge/grahas.md` 11.1. The seven planets are in `matching._FRIENDS` and `_ENEMIES`, from the same table.
_NODES: Final = ("Rahu", "Ketu")
_NODE_FRIENDS: Final = ("Venus", "Saturn")
_NODE_ENEMIES: Final = ("Sun", "Moon", "Mars")
_COUNTS_AS: Final = {"friend": "a friend", "enemy": "an enemy", "neutral": "neutral"}


def friendship(a: str, b: str) -> str:
    """How two period lords stand to each other by nature, in a sentence. Empty when both are the same planet."""
    if a == b:
        return ""
    if a in _NODES and b in _NODES:
        return f"The sources give no friendship or enmity between {a} and {b}."
    if a in _NODES or b in _NODES:
        node, other = (a, b) if a in _NODES else (b, a)
        stand = "friends" if other in _NODE_FRIENDS else "enemies" if other in _NODE_ENEMIES else "neutral to each other"
        return f"{node} and {other} are by nature {stand} (traditions vary on Rahu and Ketu)."
    return (f"By nature {a} counts {b} {_COUNTS_AS[_planet_relationship(a, b)]}, "
            f"and {b} counts {a} {_COUNTS_AS[_planet_relationship(b, a)]}.")


#: Every name a reading gives a planet or a sign, in both languages. "रवि" is the Sun, and a reading has called Rahu that.
_PLANET_NAMES: Final = {
    "Sun": "Sun|Surya|Ravi|सूर्य|सूर्यदेव|रवि", "Moon": "Moon|Chandra|चंद्र|चन्द्र|चंद्रमा|चन्द्रमा", "Mars": "Mars|Mangal|मंगल",
    "Mercury": "Mercury|Budh|Budha|बुध", "Jupiter": "Jupiter|Guru|Brihaspati|गुरु|बृहस्पति", "Venus": "Venus|Shukra|शुक्र",
    "Saturn": "Saturn|Shani|शनि|शनिदेव|शनैश्चर", "Rahu": "Rahu|राहु|राहू", "Ketu": "Ketu|केतु|केतू"}
_SIGN_NAMES: Final = (
    "Aries|Mesha|मेष", "Taurus|Vrishabha|वृषभ", "Gemini|Mithuna|मिथुन", "Cancer|Karka|कर्क", "Leo|Simha|सिंह", "Virgo|Kanya|कन्या",
    "Libra|Tula|तुला", "Scorpio|Vrishchika|वृश्चिक", "Sagittarius|Dhanu|धनु", "Capricorn|Makara|मकर", "Aquarius|Kumbha|कुम्भ|कुंभ",
    "Pisces|Meena|मीन")


def _word(names: str, after: str = "") -> re.Pattern[str]:
    # \b does not see where a Hindi word ends: a vowel sign is not a letter to it. "रविवार" is not "रवि".
    return re.compile(rf"(?<![\w\u0900-\u0963])(?:{names})(?![\w\u0900-\u0963]){after}")


_PLANET: Final = {planet: _word(names) for planet, names in _PLANET_NAMES.items()}
#: A sign as a PLACE: "in Capricorn", "in the sign of Capricorn", "मकर में", "मकर राशि में". "The ruler of Aquarius" is not one.
_IN_SIGN: Final = tuple(
    re.compile(rf"\bin (?:the sign of )?(?:{names})\b|" + _word(names, r"\s+(?:राशि\s+)?में").pattern) for names in _SIGN_NAMES)
_ANY_PLANET: Final = "|".join(_PLANET_NAMES)
#: "Saturn is exalted in Libra" and "transiting Saturn in Pisces" name a sign that is not where the planet was at birth.
_NOT_AT_BIRTH: Final = re.compile(r"\b(?:exalt|debilitat|transit|gochar)|उच्च|नीच|गोचर", re.I)
_LAGNA: Final = re.compile(r"\b(?:lagna|ascendant|rising)\b|लग्न", re.I)
_RULES: Final = re.compile(rf"\b({_ANY_PLANET}) (?:also )?rules (?:the|your) (\d{{1,2}})(?:st|nd|rd|th)\b")
_RULED: Final = re.compile(rf"\b(\d{{1,2}})(?:st|nd|rd|th) house\b[^.;]{{0,40}}?\bruled by ({_ANY_PLANET})\b")

#: The houses in Hindi. A reading writes "चौथे", "चतुर्थ" or "4वें".
_HOUSES_HI: Final = (
    "पहले|प्रथम", "दूसरे|द्वितीय", "तीसरे|तृतीय", "चौथे|चतुर्थ", "पाँचवें|पांचवें|पंचम", "छठे|छठवें|षष्ठ", "सातवें|सप्तम", "आठवें|अष्टम",
    "नौवें|नवें|नवम", "दसवें|दशम", "ग्यारहवें|एकादश", "बारहवें|द्वादश")
_HOUSE_HI: Final = rf"(?<![\w\u0900-\u0963])((?:{'|'.join(_HOUSES_HI)})|\d{{1,2}}\s?(?:वें|वीं|वाँ|वां|था|थे|रा|रे|ला|ले|ठा|ठे)) भाव"
_PLANET_HI: Final = "(" + "|".join(n for names in _PLANET_NAMES.values() for n in names.split("|") if n[0] > "z") + r")(?![\w\u0900-\u0963])"
_RULED_HI: Final = re.compile(rf"{_HOUSE_HI} (?:के|का) स्वामी(?: ग्रह)?,? {_PLANET_HI}")
_RULES_HI: Final = re.compile(rf"{_PLANET_HI},? (?:आपके )?{_HOUSE_HI} (?:के|का) स्वामी(?!(?: ग्रह)?,? {_PLANET_HI})")
#: "राहु का स्वामित्व वाला 4था भाव", read live on 2027-01-01.
_OWNS_HI: Final = re.compile(rf"{_PLANET_HI} (?:का|के) (?:अपना |अपने )?स्वामित्व (?:वाला|वाले) {_HOUSE_HI}")
#: "Saturn aspects your 6th house". "The 3rd, 7th and 10th from itself" counts from the planet and "the 7th lord" is not a house: neither is judged.
_ASPECTS: Final = re.compile(
    rf"\b({_ANY_PLANET})(?:['’]s)? (?:also )?aspects? (?:on |to |over |falls on )?(?:the|your) (\d{{1,2}})(?:st|nd|rd|th)\b(?! (?:house )?from| lord|[^.;]*\bfrom (?:itself|its))")
_ASPECTED: Final = re.compile(rf"\b(\d{{1,2}})(?:st|nd|rd|th) house (?:is |also )*aspect\W?ed by ({_ANY_PLANET})\b")
_ASPECTS_HI: Final = re.compile(rf"{_PLANET_HI} की (?:\S+ )?दृष्टि (?:आपके )?{_HOUSE_HI}")
_ASPECTS_ON_HI: Final = re.compile(rf"{_PLANET_HI} (?:की|का) (?:आपके )?{_HOUSE_HI}(?: \([^)]*\))? पर [^।,;]{{0,25}}दृष्टि")
#: "The planet also aspects the 7th house", under the heading of one of the two lords.
_A_LORD_ASPECTS: Final = re.compile(r"\b[Tt]h(?:e|is) planet (?:also )?aspects? (?:the|your) (\d{1,2})(?:st|nd|rd|th) house(?! from)")
#: Counted from the planet's own house. Every planet aspects the 7th; `knowledge/aspects.md` gives a further pair to these three alone.
_FURTHER_ASPECTS: Final = {"Mars": (4, 8), "Jupiter": (5, 9), "Saturn": (3, 10)}
#: "The Rahu Mahadasha, a fourteen-year chapter". How much of it is left may be any number.
_NUMBERS: Final = ("one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen "
                   "twenty").split()
_LASTS: Final = re.compile(rf"\b({'|'.join(_NUMBERS)}|\d{{1,3}})[\W_]year (?:chapter|period|phase|cycle|mahadasha)\b", re.I)
_PART_OF_IT: Final = re.compile(r"\b(?:remaining|left|remain|first|last|final|next)\b", re.I)


def _house_number(word: str) -> int:
    digits = re.match(r"\d+", word)  # reads Devanagari digits too
    return int(digits.group()) if digits else next(n for n, names in enumerate(_HOUSES_HI, 1) if word in names.split("|"))


def _planet_called(name: str) -> str:
    return next(planet for planet, names in _PLANET_NAMES.items() if name in names.split("|"))


def _aspected(planet: str, house: int) -> list[int]:
    return sorted((house + n - 2) % 12 + 1 for n in (7, *_FURTHER_ASPECTS.get(planet, ())))


def _wrong_length(sentence: str, dasha: DashaState) -> bool:
    if "mahadasha" not in sentence.lower() or _PART_OF_IT.search(sentence):
        return False
    named = [planet for planet, name in _PLANET.items() if name.search(sentence)]
    right = {_VIM_YEARS[planet] for planet in named or [dasha.mahadasha.lord]}
    right |= {sum(_VIM_YEARS.values()), int(dasha.antardasha.years), int(dasha.antardasha.years) + 1}
    said = (_NUMBERS.index(n.lower()) + 1 if n.lower() in _NUMBERS else int(n) for n in _LASTS.findall(sentence))
    return any(years not in right for years in said)


def _wrong_aspect(sentence: str, chart: Chart, dasha: DashaState | None) -> bool:
    said = [(planet, int(house)) for planet, house in _ASPECTS.findall(sentence)]
    said += [(planet, int(house)) for house, planet in _ASPECTED.findall(sentence)]
    said += [(_planet_called(name), _house_number(house)) for name, house in _ASPECTS_HI.findall(sentence) + _ASPECTS_ON_HI.findall(sentence)]
    house_of = {p.name: p.house for p in chart.planets}
    lords = (dasha.mahadasha.lord, dasha.antardasha.lord) if dasha else ()
    if lords and any(all(int(house) not in _aspected(lord, house_of[lord]) for lord in lords) for house in _A_LORD_ASPECTS.findall(sentence)):
        return True
    return any(house not in _aspected(planet, house_of[planet]) for planet, house in said)


def contradicts_chart(sentence: str, chart: Chart, dasha: DashaState | None = None) -> bool:
    """True of a sentence that puts the planets it names in a sign none of them is in, gives a house the wrong ruler, gives a
    planet an aspect it does not have, or gives a Mahadasha the wrong length. A sentence that names the Lagna may name its sign too."""
    lagna = RASHIS.index(chart.lagna_rashi)
    said = [(planet, int(house)) for planet, house in _RULES.findall(sentence)]
    said += [(planet, int(house)) for house, planet in _RULED.findall(sentence)]
    said += [(_planet_called(name), _house_number(house)) for house, name in _RULED_HI.findall(sentence)]
    said += [(_planet_called(m[0]), _house_number(m[1])) for m in _RULES_HI.findall(sentence) + _OWNS_HI.findall(sentence)]
    if _wrong_aspect(sentence, chart, dasha) or (dasha and _wrong_length(sentence, dasha)):
        return True
    if any(1 <= house <= 12 and RASHI_LORDS[(lagna + house - 1) % 12] != planet for planet, house in said):
        return True
    held = {RASHIS.index(p.rashi) for p in chart.planets if _PLANET[p.name].search(sentence)}
    if held and _LAGNA.search(sentence):
        held.add(lagna)
    return bool(held) and not _NOT_AT_BIRTH.search(sentence) and any(place.search(sentence) and sign not in held for sign, place in enumerate(_IN_SIGN))


def names_the_wrong_planet(text: str, dasha: DashaState) -> bool:
    """True when a running planet is hardly named and another one is named all through, as when Rahu is called the Sun.

    Both halves are needed: a right reading names each running planet in its headings and many times under them, and it may well
    speak of the Moon or a house ruler more often than of one of the two.
    """
    count = {planet: len(name.findall(text)) for planet, name in _PLANET.items()}
    lords = {dasha.mahadasha.lord, dasha.antardasha.lord}
    return min(count[lord] for lord in lords) < 3 and max(n for planet, n in count.items() if planet not in lords) >= 6


#: "Next antardasha", "अगला अंतरदाशा", "अगले उपदशा": the reading says what comes next.
_SAYS_NEXT: Final = re.compile(r"\bnext (?:antardasha|sub\W?period)|अगल[ाीे] (?:अं|अन्|उप)", re.I)


def names_the_wrong_next_period(text: str, dasha: DashaState) -> bool:
    """True when the reading speaks of the next Antardasha and its planet is named nowhere. Read live: Jupiter, with invented dates, where
    Mercury comes next."""
    coming = dasha.upcoming_antardashas[0] if dasha.upcoming_antardashas else dasha.next_mahadasha
    return coming is not None and bool(_SAYS_NEXT.search(text)) and not _PLANET[coming.lord].search(text)


def _house_rulers(chart: Chart) -> str:
    lagna = RASHIS.index(chart.lagna_rashi)
    house_of = {p.name: p.house for p in chart.planets}
    rulers = (RASHI_LORDS[(lagna + n) % 12] for n in range(12))
    return ", ".join(f"{n} {lord} (sits in {house_of[lord]})" for n, lord in enumerate(rulers, 1))


def facts_for_prompt(chart: Chart, dasha: DashaState) -> str:
    """The block that goes into the dasha message, under the dasha state. The aspects are houses of THIS chart: told that "every planet
    aspects the 7th house from itself", the model wrote that Rahu and Saturn, in the 4th, aspect the 7th house (read live, 2027-01-01)."""
    maha, antar = dasha.mahadasha, dasha.antardasha
    months = round(antar.years * 12)
    lines = [
        "--- COMPUTED FACTS (state no house ruler, dignity, aspect, friendship or length that is not listed here) ---",
        f"Full length: {maha.lord} Mahadasha {_VIM_YEARS[maha.lord]} years, {antar.lord} Antardasha {months // 12} years {months % 12} months",
        f"House rulers: {_house_rulers(chart)}. Rahu and Ketu rule no house here; call no sign their own.",
        friendship(dasha.mahadasha.lord, dasha.antardasha.lord),
        format_planet_dignity_for_prompt(chart),
        "Houses each planet aspects, and no others: "
        + "; ".join(f"{p.name} {', '.join(map(str, _aspected(p.name, p.house)))}" for p in chart.planets),
    ]
    return "\n".join(line for line in lines if line)
