"""What the kundli page needs to let a reader press a house and see what is there (redesign, step 5).

Everything here restates the computed chart: which sign a house holds, which planets sit in it, where its ruler stands. The short
lists of what a house or a planet stands for are the "Governs" lines of knowledge/houses.md and the karaka table of knowledge/grahas.md
(section 3), cut to a few plain words. Nothing is predicted and no two facts are joined into a judgement.
"""

from __future__ import annotations

from astro_ai.chart import RASHI_LORDS, RASHIS, Chart, planet_dignities

# (short name, what it stands for) in English and in Hindi. knowledge/houses.md, one section per house.
HOUSES: dict[int, dict[str, tuple[str, str]]] = {
    1: {"en": ("Self", "your body, your nature and the general direction of life"), "hi": ("स्वयं", "शरीर, स्वभाव और जीवन की दिशा")},
    2: {"en": ("Money and family", "savings, the family you grow up in, speech and food"), "hi": ("धन और परिवार", "जमा धन, अपना परिवार, वाणी और भोजन")},
    3: {"en": ("Courage", "younger brothers and sisters, effort, writing and short journeys"), "hi": ("साहस", "छोटे भाई-बहन, मेहनत, लेखन और छोटी यात्राएँ")},
    4: {"en": ("Home", "mother, home and land, vehicles, schooling and peace of mind"), "hi": ("घर", "माता, घर और ज़मीन, वाहन, शिक्षा और मन की शांति")},
    5: {"en": ("Children and learning", "children, higher understanding, love and creative work"), "hi": ("संतान और विद्या", "संतान, गहरी समझ, प्रेम और रचना")},
    6: {"en": ("Daily work", "service, daily health, debts and rivals"), "hi": ("रोज़ का काम", "नौकरी, रोज़ की सेहत, कर्ज़ और विरोधी")},
    7: {"en": ("Marriage", "husband or wife, partners in business and dealing with people"), "hi": ("विवाह", "पति या पत्नी, व्यापार के साझेदार और लोगों से व्यवहार")},
    8: {"en": ("Change", "sudden turns, hidden things, inheritance and your partner's family"), "hi": ("परिवर्तन", "अचानक मोड़, छिपी बातें, विरासत और ससुराल")},
    9: {"en": ("Fortune", "father, teachers, faith, higher study and long journeys"), "hi": ("भाग्य", "पिता, गुरु, धर्म, उच्च शिक्षा और लंबी यात्राएँ")},
    10: {"en": ("Work", "career, standing and what you are known for"), "hi": ("कर्म", "करियर, पद और आपकी पहचान")},
    11: {"en": ("Gains", "income, elder brothers and sisters, friends and wishes"), "hi": ("लाभ", "आय, बड़े भाई-बहन, मित्र और इच्छाएँ")},
    12: {"en": ("Letting go", "spending, foreign places, sleep and freedom of the spirit"), "hi": ("व्यय और मोक्ष", "खर्च, विदेश, नींद और मोक्ष")},
}

# knowledge/grahas.md section 3, the table of what each planet governs.
PLANETS: dict[str, dict[str, str]] = {
    "Sun": {"en": "the self, the father and authority", "hi": "आत्मा, पिता और अधिकार"},
    "Moon": {"en": "the mind, the mother and home", "hi": "मन, माता और घर"},
    "Mars": {"en": "courage, brothers and sisters, and land", "hi": "साहस, भाई-बहन और भूमि"},
    "Mercury": {"en": "speech, intellect and trade", "hi": "वाणी, बुद्धि और व्यापार"},
    "Jupiter": {"en": "knowledge, children and wealth", "hi": "ज्ञान, संतान और धन"},
    "Venus": {"en": "marriage, love and the arts", "hi": "विवाह, प्रेम और कला"},
    "Saturn": {"en": "service, discipline and delay", "hi": "सेवा, अनुशासन और विलंब"},
    "Rahu": {"en": "ambition, foreign matters and unusual paths", "hi": "महत्वाकांक्षा, विदेश और अलग रास्ते"},
    "Ketu": {"en": "detachment and the life of the spirit", "hi": "वैराग्य और अध्यात्म"},
}

# The tags of chart.planet_dignities, and retrograde, as a reader sees them. "good" is drawn green, the rest neutral.
_STATES = {
    "EXALTED": ("good", "Exalted", "उच्च"),
    "OWN SIGN": ("good", "Own sign", "स्वराशि"),
    "DEBILITATED": ("", "Debilitated", "नीच"),
    "COMBUST": ("", "Combust", "अस्त"),
    "RETROGRADE": ("", "Retrograde", "वक्री"),
}


def _sign(label: str) -> int:
    return next(i for i, r in enumerate(RASHIS) if r.split(" ")[0] == label.split(" ")[0])


def houses(chart: Chart) -> list[dict]:
    """The twelve houses in order: sign, planets in it, its ruler and the house the ruler stands in."""
    first = _sign(chart.lagna_rashi)
    at = {p.name: p.house for p in chart.planets}
    out = []
    for n in range(1, 13):
        sign = (first + n - 1) % 12
        ruler = RASHI_LORDS[sign]
        out.append({"n": n, "rashi": RASHIS[sign], "planets": [p.name for p in chart.planets if p.house == n],
                    "ruler": ruler, "ruler_house": at[ruler]})
    return out


def planet_states(chart: Chart) -> dict[str, list[tuple[str, str, str]]]:
    """Planet name -> [(tone, English, Hindi)], from the same dignities the written reading is given."""
    out: dict[str, list[tuple[str, str, str]]] = {p.name: [] for p in chart.planets}
    for planet, tags in planet_dignities(chart):
        out[planet.name] += [_STATES[tag.split(" (")[0]] for tag in tags]
    for p in chart.planets:
        # Rahu and Ketu always move backwards, so saying it of them tells the reader nothing.
        if p.retrograde and p.name not in ("Rahu", "Ketu"):
            out[p.name].append(_STATES["RETROGRADE"])
    return out


def sky(chart: Chart) -> dict:
    """Nine longitudes and the rising point, 0 to 360, for the drawing that folds into the chart (static/js/kundli.js).

    Rounded down to a tenth of a degree: rounded to nearest, a planet at 29.97 would be drawn in the next sign.
    """
    def whole(rashi: str, degrees: float) -> float:
        return int((_sign(rashi) * 30 + degrees % 30) * 10) / 10

    order = ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu")
    by_name = {p.name: p for p in chart.planets}
    return {"pos": [whole(by_name[n].rashi, by_name[n].longitude) for n in order],
            "lag": whole(chart.lagna_rashi, chart.lagna_longitude)}


# The twelve cells of the North Indian chart in its 400 x 400 drawing, house 1 first, as SVG polygon points.
CELLS = (
    "200,2 299,101 200,200 101,101", "2,2 200,2 101,101", "2,2 101,101 2,200", "101,101 200,200 101,299 2,200",
    "2,200 101,299 2,398", "2,398 101,299 200,398", "200,200 299,299 200,398 101,299", "200,398 299,299 398,398",
    "398,398 299,299 398,200", "299,101 398,200 299,299 200,200", "398,200 299,101 398,2", "398,2 299,101 200,2",
)


def page(chart: Chart) -> dict:
    """Everything above under one name, for the template."""
    return {"houses": houses(chart), "house_words": HOUSES, "planet_words": PLANETS, "states": planet_states(chart), "sky": sky(chart), "cells": CELLS}
