"""The model writes what a dasha period means, and the site what the chart says: a sentence of the model's that states the chart is taken
out, right or wrong (2027-01-01). The wrong sentences are the ones read live between 2026-12-30 and 2027-01-01."""
from __future__ import annotations

from datetime import date

import pytest

from astro_ai.chart import DashaPeriod, DashaState
from astro_ai.dasha_facts import PARTS, says_a_chart_fact

DASHA = DashaState(DashaPeriod("Rahu", date(2020, 8, 18), date(2038, 8, 18), 18.0),
                   DashaPeriod("Saturn", date(2025, 9, 23), date(2028, 7, 29), 2.85),
                   (DashaPeriod("Mercury", date(2028, 7, 29), date(2031, 2, 15), 2.55),),
                   DashaPeriod("Jupiter", date(2038, 8, 18), date(2054, 8, 18), 16.0))
BACKDROP, AHEAD = 1, PARTS - 1


@pytest.mark.parametrize("said", [
    # Wrong, and read live. The first two went past the check that looked for wrong sentences.
    "Mercury, the ruler of your 2nd house, asks for honest speech.",
    "Venus, the ruler of your 1st house, is kind.",
    "शनि कुम्भ में, चौथे भाव में, आपके घर और परिवार के क्षेत्र को प्रभावित करता है।",
    "राहु यहाँ कुंभ राशि में स्थित है।",
    "Health-wise, the 6th house of ailments is ruled by Venus exalted in Pisces.",
    "Rahu sits in Aquarius, beside Saturn.",
    "छठे भाव के स्वामी शुक्र यहाँ बलवान हैं।",
    "शनि आपके दसवें भाव के स्वामी हैं।",
    "Relationships may feel tested; Saturn's aspect to the 7th pushes for honesty.",
    "The planet also aspects your partnership sector, so relationships are being tested.",
    "शनि की दृष्टि सातवें भाव पर है।",
    "शनि का ७वें भाव (आपके लग्न के स्वामी शुक्र के साथ) पर भी सार्वभौमिक दृष्टि है।",
    "राहु का स्वामित्व वाला ४था भाव आपके मानसिक दृढ़ता को परखता है।",
    "You are walking the middle of the Rahu Mahadasha, a fourteen\u2011year chapter that began in 2020.",
    "Rahu and Saturn are natural enemies, so this pairing is tense.",
    "आप रवि के महादशा में हैं।",
    # Right, and the page has already said it.
    "राहु आपके चौथे भाव में मकर राशि में स्थित है, जहाँ शनि भी है।",
    "Saturn is the ruler of your 4th house and is in its own sign, Capricorn.",
    "The Rahu Mahadasha is an 18-year chapter.",
    # One way at a time.
    "Your fourth house is busy.", "The house of career wakes up.", "Capricorn teaches patience.", "Your Lagna is steady.", "आपका लग्न मज़बूत है।",
    "Something ends in July.", "जुलाई तक सब बदलेगा।", "This chapter lasts eighteen years.", "It stays this way until 2038.", "यह दौर दो साल और चलेगा।", "You are past the middle of this period.",
    "Saturn is strong, so work goes well.", "Saturn rules your home and children.", "शनि यहाँ बलवान है।", "बुध मन को शांत रखता है।", "Mars brings heat.",
    "The two planets are friends.", "राहु और शनि शत्रु हैं।", "The planet is placed well.",
    "The Saturn Mahadasha shapes you.", "The **Saturn**\u202fMahadasha shapes you.", "शनि की महादशा चल रही है।", "The Antardasha lord, Rahu, is restless.", "अंतर्दशा के स्वामी राहु अब साथ हैं।",
])
def test_a_sentence_that_states_the_chart_is_taken_out(said):
    assert says_a_chart_fact(said, DASHA, BACKDROP)


@pytest.mark.parametrize("meaning", [
    "This is a season of building, and your home asks for patience.",
    "Saturn asks you to keep clear rules.",
    "Rahu stirs ambition, while Saturn slows it down and asks for steady work.",
    "Saturn rewards those who finish what they begin.",
    "Saturn slows every aspect of your work.",
    "Friends and family may feel distant.",
    "You may feel it most in the middle of a busy day.",
    "The Rahu Mahadasha is a restless chapter, and the Saturn Antardasha gives it discipline.",
    "As the Mahadasha lord, Rahu keeps you hungry for more.",
    "Read our Rahu Mahadasha career guide → /learn/rahu-mahadasha-career-problems/",
    "राहु की महादशा आपको आगे बढ़ने की चाह देती है, और शनि की अंतर्दशा अनुशासन सिखाती है।",
    "आर्थिक स्थिति धीरे-धीरे सुधरती है।",
    "महादशा के स्वामी राहु महत्वाकांक्षा बढ़ाते हैं।",
    "शनि की सीख यह है कि अस्त-व्यस्त दिनचर्या को सँभालें।",
    "शनिवार का दिन और रविवार का दिन, दोनों ठीक हैं।",
    "सेवा के भाव से काम करें।",
    "इन दोनों के बीच संतुलन रखना ही इस दौर की सीख है।",
])
def test_a_sentence_about_the_meaning_stays(meaning):
    assert not says_a_chart_fact(meaning, DASHA, BACKDROP)


def test_the_last_part_may_speak_of_the_planets_that_come_next_and_only_in_their_place():
    """Read live: Jupiter, with invented dates, where Mercury comes next."""
    for right in ("The Mercury Antardasha brings lighter talk and trade.", "The next Antardasha, Mercury's, turns you toward people.",
                  "After that the Jupiter Mahadasha opens a wiser chapter.", "अगली अंतर्दशा बुध की है, जो संवाद बढ़ाती है।"):
        assert not says_a_chart_fact(right, DASHA, AHEAD), right
        assert says_a_chart_fact(right, DASHA, BACKDROP), right
    for wrong in ("The Jupiter Antardasha comes next.", "The next Antardasha is Jupiter's.", "The Mercury Mahadasha follows.",
                  "अगली अंतर्दशा गुरु की है।", "The Moon calms you."):
        assert says_a_chart_fact(wrong, DASHA, AHEAD), wrong


def _write(monkeypatch, *replies: str) -> tuple[str, list]:
    """Run the real function with the model answering `replies` in turn. Returns (the reading, what was sent)."""
    from types import SimpleNamespace

    from astro_ai import llm

    sent: list = []
    monkeypatch.setattr(llm, "_system_prompt", lambda path, lang: "S")
    monkeypatch.setattr(llm, "facts_for_prompt", lambda chart, dasha: "F")
    monkeypatch.setattr(llm.providers, "chat", lambda messages, route=None, **k: (sent.append((messages, route)), replies[len(sent) - 1])[1])
    return llm.generate_dasha_deep_dive(SimpleNamespace(), DASHA, None, "en"), sent


KIND = "This is a season of steady building. " * 5
GOOD = "".join(f"## Part {n}\n{KIND}\n\n" for n in range(PARTS))
THIN = "".join(f"## Part {n}\n{'Saturn rules your 9th house. ' * 8}\n\n" for n in range(PARTS))


@pytest.mark.parametrize("before,after", [("", "## What to do now\n- Give time to others"), ("## Remedies for you\n- Give time to others\n\n", "")])
def test_a_reading_about_the_meaning_is_asked_for_once(monkeypatch, before, after):
    """The system prompt still asks for remedies. They go wherever they stand, under any title, and the five parts keep their places."""
    text, sent = _write(monkeypatch, before + GOOD.replace("## Part 2\n", "## Part 2\nSaturn rules your 9th house. ") + after)
    assert len(sent) == 1 and sent[0][1] == "dasha"
    assert text.count("## ") == PARTS and text.count("steady building") == 5 * PARTS
    assert "9th house" not in text and "Give time" not in text


def test_a_reading_that_only_repeats_the_chart_is_asked_for_once_more(monkeypatch):
    text, sent = _write(monkeypatch, THIN, GOOD)
    assert len(sent) == 2 and "9th house" not in text and text.count("steady building") == 5 * PARTS


def test_the_better_of_two_tries_is_kept(monkeypatch):
    four = GOOD.replace(f"## Part 4\n{KIND}", "## Part 4\nMars is strong.")
    text, sent = _write(monkeypatch, four, THIN)
    assert len(sent) == 2 and text.count("steady building") == 5 * (PARTS - 1) and "Mars" not in text
    assert text.count("## ") == PARTS, "an empty part keeps its place, so the next one does not move under its facts"


@pytest.mark.parametrize("bad", [THIN, GOOD.split("## Part 4")[0]], ids=["nothing but the chart", "not the five parts"])
def test_nothing_is_kept_when_two_tries_hold_too_little(monkeypatch, bad):
    from astro_ai.llm import NoReadingLeft

    with pytest.raises(NoReadingLeft):
        _write(monkeypatch, bad, bad)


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
