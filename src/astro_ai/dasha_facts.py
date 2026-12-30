"""What the dasha reading may say about its two period lords, computed (2026-12-30).

`dasha_deep_dive.txt` asks the model to weigh houses, aspects, dignity and the friendship of the two lords, and the message held only the
positions, so it made the rest up. Read live, for a Libra Lagna in Rahu-Saturn: "Saturn rules the 10th from Libra" (the 10th is Cancer, the
Moon's) and "Rahu and Saturn are natural enemies" (`knowledge/grahas.md` 11.1 calls them friendly).
"""
from __future__ import annotations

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
