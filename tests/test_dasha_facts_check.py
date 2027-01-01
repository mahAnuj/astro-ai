"""A dasha reading is checked against the chart before anyone sees it. The wrong sentences are the ones read live on 2026-12-30."""
from __future__ import annotations

from dataclasses import replace
from datetime import date
from types import SimpleNamespace as N

import pytest

from astro_ai.chart import RASHIS, DashaPeriod, DashaState
from astro_ai.dasha_facts import contradicts_chart, names_the_wrong_next_period, names_the_wrong_planet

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
    "Saturn sits in Libra.",
    "छठे भाव के स्वामी शुक्र यहाँ बलवान हैं।",
    "शनि आपके दसवें भाव के स्वामी हैं।",
    "Relationships may feel tested; Saturn's aspect to the 7th pushes for honesty.",
    "In relationships, the 7th house is aspect‑ed by Saturn, so partners need clarity.",
    "शनि की दृष्टि सातवें भाव पर है।",
    "Rahu aspects your 8th house.",
    "The planet also aspects the 7th house (your partnership sector), so relationships are being tested.",
    "शनि का ७वें भाव (आपके लग्न के स्वामी शुक्र के साथ) पर भी सार्वभौमिक दृष्टि है।",
    "राहु का स्वामित्व वाला ४था भाव आपके मानसिक दृढ़ता को परखता है।",
    "After Rahu comes Jupiter's Mahadasha, and Jupiter's Mahadasha is a seventeen-year period.",
    "You are walking the middle of the Rahu Mahadasha, a fourteen‑year chapter that began in 2020.",
    "With your Lagna in Libra, Saturn in Aries is weak.",
])
def test_a_sentence_the_chart_contradicts_is_caught(wrong):
    assert contradicts_chart(wrong, CHART, DASHA)


@pytest.mark.parametrize("right", [
    "राहु आपके चौथे भाव में मकर राशि में स्थित है, जहाँ शनि भी है।",
    "Saturn is the ruler of your 4th house and is in its own sign, Capricorn.",
    "Mercury, placed in Aries in your 7th house of partnerships, will shift the focus.",
    "Rahu sits in your 4th house, in Capricorn and conjunct retrograde Saturn.",
    "The 10th house of career is ruled by the Moon, and Saturn rules your 4th.",
    "Saturn also rules Aquarius, your 5th sign.",
    "शनिवार का दिन और रविवार का दिन, दोनों ठीक हैं।",
    "You may feel settled in Libra season.",
    "Your ascendant in Libra gives Saturn a special role as a yogakaraka.",
    "Saturn's rule over your 4th and 5th houses is strong, as your Lagna in Libra shows.",
    "Rahu and Saturn together sit in Capricorn, and your Lagna in Libra makes this the 4th house.",
    "तुला राशि में लग्न होने से शनि आपके लिए शुभ हैं।",
    "छठे भाव के स्वामी गुरु हैं, और शनि 4वें भाव के स्वामी हैं।",
    "शुक्र, चौथे भाव के स्वामी शनि के साथ, सहारा देता है।",
    "Saturn aspects the 7th from itself, as every planet does.",
    "Saturn aspects your 6th house, and the 10th house is aspected by Saturn.",
    "Jupiter also aspects the 1st, and Mars aspects the 7th lord.",
    "शनि की तीसरी दृष्टि छठे भाव पर है।",
    "Saturn is exalted in Libra, so its strength here is notable.",
    "Transiting Saturn in Pisces will test your patience.",
    "शनि तुला राशि में उच्च के होते हैं।",
    "Saturn aspects the 3rd, 7th and 10th houses from itself.",
    "The planet also aspects the 10th house, your career.",
    "शनि की दसवें भाव पर भी दृष्टि है, और शनि का स्वामित्व वाला ४था भाव बलवान है।",
    "The Rahu Mahadasha is an 18-year chapter, and the three-year period of Saturn inside it is the third.",
    "This Mahadasha is an 18-year period.",
    "The remaining eleven-year phase of the Rahu Mahadasha is steadier.",
    "After Rahu comes Jupiter's sixteen-year Mahadasha.",
])
def test_a_sentence_the_chart_supports_stays(right):
    assert not contradicts_chart(right, CHART, DASHA)


def test_a_reading_that_calls_rahu_the_sun_is_caught():
    assert names_the_wrong_planet("आप रवि (राहु) के महादशा में हैं। " + "रवि के भीतर शनि है। रवि और शनि मित्र हैं। " * 3, DASHA)
    assert not names_the_wrong_planet("राहु महादशा में शनि की अंतर्दशा है। " + "रविवार को आराम करें। " * 7, DASHA), "Sunday is not the Sun"


def test_a_right_reading_may_name_another_planet_more_often_than_a_running_one():
    moon = "The Moon is in Sagittarius. Your Moon sign matters. "
    assert not names_the_wrong_planet("Rahu mahadasha. Rahu leads. Rahu asks. Saturn antardasha. " + moon + "The Moon's mind.", DASHA)
    assert not names_the_wrong_planet("Rahu leads. Saturn slows. " * 3 + moon * 4, DASHA)
    assert not names_the_wrong_planet("राहू की महादशा में शनिदेव की अंतर्दशा है। " * 3 + "चंद्र मन है। " * 7, DASHA)
    assert not names_the_wrong_planet("The day looks steady and kind.", DASHA)


def test_a_reading_of_one_chart_asks_the_larger_model_first():
    """Shuffled, about half of these readings went to the smaller model. The daily rashifal stays shuffled."""
    from astro_ai.providers import PROVIDERS, _larger_model_first

    order = [PROVIDERS["groq20"], PROVIDERS["openai"], PROVIDERS["groq120"]]
    for route in ("natal", "today", "monthly", "yearly", "matching", "ask"):
        assert [p.name for p in _larger_model_first(order, route)] == ["groq120", "groq20", "openai"]
    assert _larger_model_first(order, "rashifal_single") == order


def test_only_the_larger_model_writes_a_dasha_reading():
    """The smaller one gave a wrong next period when the larger was busy. The paid provider does not step in for it either."""
    from astro_ai.providers import PROVIDERS, _larger_model_first

    order = [PROVIDERS["groq20"], PROVIDERS["openai"], PROVIDERS["groq120"]]
    assert [p.name for p in _larger_model_first(order, "dasha")] == ["groq120"]
    assert _larger_model_first(order[:2], "dasha") == order[:2], "without the larger model set up, a reading is still written"


def test_a_reading_that_names_the_wrong_next_period_is_caught():
    mercury, jupiter = (DashaPeriod(lord, date(2028, 7, 29), date(2031, 2, 15), 2.55) for lord in ("Mercury", "Jupiter"))
    state = replace(DASHA, upcoming_antardashas=(mercury,), next_mahadasha=jupiter)
    wrong = "शनि अंतरदाशा 2028 में समाप्त होगी। इसके बाद आपका अगला अंतरदाशा बृहस्पति (गुरु) होगा।"
    assert names_the_wrong_next_period(wrong, state) and names_the_wrong_next_period("The next Antardasha is Jupiter's.", state)
    assert not names_the_wrong_next_period(wrong.replace("बृहस्पति (गुरु)", "बुध"), state)
    assert not names_the_wrong_next_period("The day looks steady and kind.", state), "it says nothing of what comes next"
    assert not names_the_wrong_next_period(wrong, replace(state, upcoming_antardashas=())), "then the next Mahadasha opens"
    assert not names_the_wrong_next_period(wrong, DASHA)
