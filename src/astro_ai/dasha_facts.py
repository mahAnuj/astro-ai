"""What the dasha reading may say about its two period lords, computed (2026-12-30).

`dasha_deep_dive.txt` asks the model to weigh houses, aspects, dignity and the friendship of the two lords, and the message held only the
positions, so it made the rest up. Read live, for a Libra Lagna in Rahu-Saturn: "Saturn rules the 10th from Libra" (the 10th is Cancer, the
Moon's) and "Rahu and Saturn are natural enemies" (`knowledge/grahas.md` 11.1 calls them friendly).
"""
from __future__ import annotations

import re
from typing import Final

from astro_ai.chart import (
    RASHI_LORDS,
    RASHIS,
    Chart,
    DashaState,
    format_aspects_for_prompt,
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
    "Sun": "Sun|Surya|Ravi|सूर्य|रवि", "Moon": "Moon|Chandra|चंद्र|चन्द्र|चंद्रमा|चन्द्रमा", "Mars": "Mars|Mangal|मंगल",
    "Mercury": "Mercury|Budh|Budha|बुध", "Jupiter": "Jupiter|Guru|Brihaspati|गुरु|बृहस्पति", "Venus": "Venus|Shukra|शुक्र",
    "Saturn": "Saturn|Shani|शनि", "Rahu": "Rahu|राहु", "Ketu": "Ketu|केतु"}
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
_LAGNA: Final = re.compile(r"\b(?:lagna|ascendant|rising)\b|लग्न", re.I)
_RULES: Final = re.compile(rf"\b({_ANY_PLANET}) (?:also )?rules (?:the|your) (\d{{1,2}})(?:st|nd|rd|th)\b")
_RULED: Final = re.compile(rf"\b(\d{{1,2}})(?:st|nd|rd|th) house\b[^.;]{{0,40}}?\bruled by ({_ANY_PLANET})\b")


def contradicts_chart(sentence: str, chart: Chart) -> bool:
    """True of a sentence that puts the planets it names in a sign none of them is in, or gives a house the wrong ruler. A sentence that
    names the Lagna may name its sign too: "your Lagna in Libra makes this Saturn's house"."""
    lagna = RASHIS.index(chart.lagna_rashi)
    said = [(planet, int(house)) for planet, house in _RULES.findall(sentence)]
    said += [(planet, int(house)) for house, planet in _RULED.findall(sentence)]
    if any(1 <= house <= 12 and RASHI_LORDS[(lagna + house - 1) % 12] != planet for planet, house in said):
        return True
    held = {RASHIS.index(p.rashi) for p in chart.planets if _PLANET[p.name].search(sentence)}
    if held and _LAGNA.search(sentence):
        held.add(lagna)
    return bool(held) and any(place.search(sentence) and sign not in held for sign, place in enumerate(_IN_SIGN))


def names_the_wrong_planet(text: str, dasha: DashaState) -> bool:
    """True when a running planet is hardly named and another one is named all through, as when Rahu is called the Sun.

    Both halves are needed: a right reading names each running planet in its headings and many times under them, and it may well
    speak of the Moon or a house ruler more often than of one of the two.
    """
    count = {planet: len(name.findall(text)) for planet, name in _PLANET.items()}
    lords = {dasha.mahadasha.lord, dasha.antardasha.lord}
    return min(count[lord] for lord in lords) < 3 and max(n for planet, n in count.items() if planet not in lords) >= 6


def _house_rulers(chart: Chart) -> str:
    lagna = RASHIS.index(chart.lagna_rashi)
    house_of = {p.name: p.house for p in chart.planets}
    rulers = (RASHI_LORDS[(lagna + n) % 12] for n in range(12))
    return ", ".join(f"{n} {lord} (sits in {house_of[lord]})" for n, lord in enumerate(rulers, 1))


def facts_for_prompt(chart: Chart, dasha: DashaState) -> str:
    """The block that goes into the dasha message, under the dasha state."""
    lines = [
        "--- COMPUTED FACTS (state no house ruler, dignity, aspect or friendship that is not listed here; every planet also aspects "
        "the 7th house from itself) ---",
        f"House rulers: {_house_rulers(chart)}",
        friendship(dasha.mahadasha.lord, dasha.antardasha.lord),
        format_planet_dignity_for_prompt(chart),
        format_aspects_for_prompt(chart),
    ]
    return "\n".join(line for line in lines if line)
