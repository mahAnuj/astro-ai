"""A dasha reading is checked against the chart before anyone sees it. The wrong sentences are the ones read live on 2026-12-30."""
from __future__ import annotations

from datetime import date
from types import SimpleNamespace as N

import pytest

from astro_ai.chart import RASHIS, DashaPeriod, DashaState
from astro_ai.dasha_facts import contradicts_chart, names_the_wrong_planet

SIGNS = {"Sun": 0, "Moon": 8, "Mars": 10, "Mercury": 0, "Jupiter": 2, "Venus": 11, "Saturn": 9, "Rahu": 9, "Ketu": 3}
CHART = N(lagna_rashi=RASHIS[6], planets=[N(name=n, rashi=RASHIS[s], house=(s - 6) % 12 + 1) for n, s in SIGNS.items()])
DASHA = DashaState(DashaPeriod("Rahu", date(2020, 8, 18), date(2038, 8, 18), 18.0),
                   DashaPeriod("Saturn", date(2025, 9, 23), date(2028, 7, 29), 2.85), (), None)


@pytest.mark.parametrize("wrong", [
    "शनि कुम्भ में, चौथे भाव में, आपके घर और परिवार के क्षेत्र को प्रभावित करता है।",
    "राहु यहाँ कुंभ राशि में स्थित है।",
    "Health-wise, the 6th house of ailments is ruled by Venus exalted in Pisces.",
    "Saturn rules the 10th from Libra.",
    "Rahu sits in Aquarius, beside Saturn.",
])
def test_a_sentence_the_chart_contradicts_is_caught(wrong):
    assert contradicts_chart(wrong, CHART)


@pytest.mark.parametrize("right", [
    "राहु आपके चौथे भाव में मकर राशि में स्थित है, जहाँ शनि भी है।",
    "Saturn is the ruler of your 4th house and is in its own sign, Capricorn.",
    "Mercury, placed in Aries in your 7th house of partnerships, will shift the focus.",
    "Rahu sits in your 4th house, in Capricorn and conjunct retrograde Saturn.",
    "The 10th house of career is ruled by the Moon, and Saturn rules your 4th.",
    "Saturn also rules Aquarius, your 5th sign.",
    "शनिवार का दिन और रविवार का दिन, दोनों ठीक हैं।",
    "You may feel settled in Libra season.",
])
def test_a_sentence_the_chart_supports_stays(right):
    assert not contradicts_chart(right, CHART)


def test_a_reading_that_calls_rahu_the_sun_is_caught():
    assert names_the_wrong_planet("आप रवि (राहु) के महादशा में हैं। रवि के भीतर शनि है। रवि और शनि मित्र हैं। रवि गहरा है।", DASHA)
    assert not names_the_wrong_planet("आप राहु महादशा में हैं। राहु के भीतर शनि है। रविवार को शनि और राहु। शनि के बाद बुध।", DASHA)
    assert not names_the_wrong_planet("The day looks steady and kind.", DASHA)


def test_a_reading_of_one_chart_asks_the_larger_model_first():
    """Shuffled, about half of these readings went to the smaller model. The daily rashifal stays shuffled."""
    from astro_ai.providers import PROVIDERS, _larger_model_first

    order = [PROVIDERS["groq20"], PROVIDERS["openai"], PROVIDERS["groq120"]]
    for route in ("natal", "today", "monthly", "yearly", "dasha", "matching", "ask"):
        assert [p.name for p in _larger_model_first(order, route)] == ["groq120", "groq20", "openai"]
    assert _larger_model_first(order, "rashifal_single") == order
