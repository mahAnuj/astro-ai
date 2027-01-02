"""What the dasha page says of a chart is computed, and its words are the ones in `knowledge/` (2026-12-30, 2027-01-01)."""
from __future__ import annotations

import re
from dataclasses import replace
from datetime import date
from pathlib import Path
from types import SimpleNamespace as N

from astro_ai.chart import RASHI_LORDS, RASHIS, DashaPeriod, DashaState
from astro_ai.dasha_facts import HOUSE_IS_FOR, STANDS_FOR, _the, facts_for_prompt, friendship, page_facts

KNOWLEDGE = Path(__file__).resolve().parents[1] / "src/astro_ai/knowledge"
GRAHAS = (KNOWLEDGE / "grahas.md").read_text(encoding="utf-8")
TABLE = GRAHAS.split(
    "### 11.1 Natural (Naisargika) friendships", 1)[1].split("### 11.2", 1)[0]


def test_every_friendship_is_the_one_in_the_source():
    rows = {m[0]: m[1:] for m in re.findall(r"^\| (\w+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", TABLE, re.M) if m[0] != "Planet"}
    assert len(rows) == 7
    for a, columns in rows.items():
        for names, word in zip(columns, ("a friend", "an enemy", "neutral")):
            for b in re.findall(r"[A-Z]\w+", names):
                said = f"{_the(a)} counts {_the(b)} {word}"
                assert said in friendship(a, b) and said in friendship(b, a)
    assert "friendly with Venus and Saturn; enemies of\nSun, Moon, Mars; neutral with others" in TABLE
    for node in ("Rahu", "Ketu"):
        for others, word in ((("Venus", "Saturn"), "friends"), (("Sun", "Moon", "Mars"), "enemies"), (("Mercury", "Jupiter"), "neutral")):
            for other in others:
                assert f"{node} and {_the(other)} are by nature {word}" in friendship(node, other) == friendship(other, node)
    assert friendship("Saturn", "Saturn") == "" and "no friendship or enmity" in friendship("Rahu", "Ketu")


#: A Libra Lagna in Rahu-Saturn: the made-up chart whose live readings gave houses the wrong rulers.
SIGNS = {"Sun": 1, "Moon": 8, "Mars": 10, "Mercury": 0, "Jupiter": 2, "Venus": 11, "Saturn": 9, "Rahu": 9, "Ketu": 3}


def _chart(signs: dict[str, int], lagna: int = 6) -> N:
    return N(lagna_rashi=RASHIS[lagna], planets=[
        N(name=n, rashi=RASHIS[s], house=(s - lagna) % 12 + 1, longitude=15.0, retrograde=False) for n, s in signs.items()])


CHART = _chart(SIGNS)
MERCURY = DashaPeriod("Mercury", date(2028, 7, 29), date(2031, 2, 15), 2.55)
DASHA = DashaState(DashaPeriod("Rahu", date(2020, 8, 18), date(2038, 8, 18), 18.0), DashaPeriod("Saturn", date(2025, 9, 23), date(2028, 7, 29), 2.85),
                   (MERCURY,), DashaPeriod("Jupiter", date(2038, 8, 18), date(2054, 8, 18), 16.0))


def test_each_house_and_planet_stands_for_what_the_source_says():
    houses = (KNOWLEDGE / "houses.md").read_text(encoding="utf-8")
    parts = re.split(r"^## (\d+)(?:st|nd|rd|th) House", houses, flags=re.M)
    governs = {int(n): text.split("**Governs:**", 1)[1].split("**Karakas", 1)[0] for n, text in zip(parts[1::2], parts[2::2])}
    assert set(HOUSE_IS_FOR) == set(governs) == set(range(1, 13))
    for n, (source, english, hindi) in HOUSE_IS_FOR.items():
        assert all(word in governs[n] for word in source), (n, source)
        assert english and hindi
    section = GRAHAS.split("## 3. Main governance", 1)[1].split("## 4.", 1)[0]
    rows = dict(re.findall(r"^\| (\w+) \| ([^|]+) \|$", section, re.M))
    for planet, words in STANDS_FOR.items():
        assert all(word in rows[planet].lower() for word in words.split(", ")), planet


def test_the_page_says_where_each_running_planet_is_and_what_it_rules():
    english, hindi = ([facts for _, facts in page_facts(CHART, DASHA, lang)] for lang in ("en", "hi"))
    assert english[1] == ("In your birth chart Rahu is in Capricorn, your 4th house (mother, home, property and vehicles). Saturn is in that house too. "
                          "Rahu aspects your 10th house (career, status and recognition)."), "Rahu rules no house here"
    assert "That is its own sign, where a planet is at home. Rahu is in that house too. Saturn rules your 4th house" in english[2]
    assert "and your 5th house (children, intellect and love). Saturn aspects your 1st house" in english[2]
    assert "your 6th house" in english[2] and "your 10th house" in english[2]
    assert hindi[1].startswith("राहु मकर राशि में है, यानी आपके चौथे भाव (माता, घर, संपत्ति और वाहन) में। शनि भी उसी भाव में है।")
    assert "शनि आपके चौथे भाव (माता, घर, संपत्ति और वाहन) और पाँचवें भाव (संतान, बुद्धि और प्रेम) का स्वामी है।" in hindi[2]
    assert "आपकी जन्म कुंडली" not in "".join(hindi), "the page label is said again in every sentence"
    assert not re.search(r"[A-Za-z]", "".join(hindi)), "an English word on the Hindi page"


def test_every_house_gets_the_ruler_of_its_sign():
    for lagna in range(12):
        chart = _chart(SIGNS, lagna)
        for planet in RASHI_LORDS:
            state = replace(DASHA, antardasha=replace(DASHA.antardasha, lord=planet))
            said = re.search(rf"{planet} rules (.*?)\.(?: |$)", page_facts(chart, state)[2][1]).group(1)
            right = [n + 1 for n in range(12) if RASHI_LORDS[(lagna + n) % 12] == planet]
            assert [int(n) for n in re.findall(r"your (\d+)", said)] == right, (lagna, planet)


def test_dignity_is_said_as_the_source_has_it():
    def said(planet, sign, lang="en", **other):
        chart = _chart({**SIGNS, planet: sign, **other})
        return page_facts(chart, replace(DASHA, antardasha=replace(DASHA.antardasha, lord=planet)), lang)[2][1]

    assert "exalted" in said("Saturn", 6) and "debilitated" in said("Saturn", 0) and "own sign" in said("Saturn", 10)
    assert "उच्च" in said("Saturn", 6, "hi") and "नीच" in said("Saturn", 0, "hi")
    assert not re.search(r"exalted|debilitated|own sign|combust", said("Saturn", 2))
    assert "combust" in said("Venus", 1, Sun=1) and "अस्त" in said("Venus", 1, "hi", Sun=1)


def test_the_two_planets_are_read_together():
    def said(a, b, **signs):
        state = replace(DASHA, mahadasha=replace(DASHA.mahadasha, lord=a), antardasha=replace(DASHA.antardasha, lord=b))
        return page_facts(_chart({**SIGNS, **signs}), state)[3][1]

    assert said("Rahu", "Saturn") == ("Rahu and Saturn are by nature friends (traditions vary on Rahu and Ketu). "
                                      "They sit together in your 4th house (mother, home, property and vehicles).")
    assert said("Rahu", "Ketu").endswith("Each aspects the other.")
    assert said("Mars", "Venus", Mars=10, Venus=5).endswith("Mars aspects Venus."), "the 8th from Mars, and Venus aspects only its 7th"
    assert said("Venus", "Mars", Mars=10, Venus=5).endswith("Mars aspects Venus.")
    assert said("Mercury", "Saturn", Mercury=0, Saturn=8).endswith("Neither aspects the other.")
    assert said("Sun", "Sun") == "The Sun rules both the Mahadasha and the Antardasha."
    same = replace(DASHA, mahadasha=replace(DASHA.mahadasha, lord="Sun"), antardasha=replace(DASHA.antardasha, lord="Sun"))
    assert page_facts(CHART, same)[2][1].startswith("The Sun rules this Antardasha too")


def test_the_dates_and_what_comes_next_are_the_computed_ones():
    now, ahead = page_facts(CHART, DASHA)[0][1], page_facts(CHART, DASHA)[4][1]
    assert "A full Rahu Mahadasha lasts 18 years. Yours runs from 18 August 2020 to 18 August 2038." in now
    assert "the Saturn Antardasha, from 23 September 2025 to 29 July 2028." in now
    assert "The Mercury Antardasha follows, until 15 February 2031. In your birth chart Mercury is in Aries, your 7th house" in ahead
    assert "the Jupiter Mahadasha then runs for 16 years." in ahead
    last = page_facts(CHART, replace(DASHA, upcoming_antardashas=()))[4][1]
    assert "the last Antardasha of the Rahu Mahadasha" in last and "opens with the Antardasha of Jupiter itself. In your birth chart Jupiter is in Gemini" in last
    born_in_it = page_facts(CHART, replace(DASHA, sequence=(DASHA.mahadasha,), active_index=0))[0][1]
    assert "It was already running when you were born, and it ends on 18 August 2038." in born_in_it and "Yours runs" not in born_in_it
    assert "15 फ़रवरी 2031 तक" in page_facts(CHART, DASHA, "hi")[4][1]


def test_the_model_is_given_what_the_page_says_and_no_more_of_the_chart():
    message = facts_for_prompt(CHART, DASHA)
    assert all(f"{title}: {facts}" in message for title, facts in page_facts(CHART, DASHA))
    assert "Jupiter: knowledge, happiness, children, wisdom, wealth" in message and "Venus:" not in message
    assert "a planet other than Rahu and Saturn (in The road ahead also Jupiter and Mercury)" in message
    assert "Nakshatra" not in message and "Sagittarius" not in message, "a planet that is not running"
