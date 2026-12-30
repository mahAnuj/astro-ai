"""The generated story for a Moon sign (owner, 2026-12-26; docs/decisions/2026-12-26-joined-rashi-story.md).

What has to stay true: every sentence rests on a position the ephemeris gives, no date on the page is anything but the
day a planet changes sign, nothing is promised or threatened, the twelve stories differ where the sky differs for them,
and the files the page includes are what the code writes. The sky, the dates and the open and demanding stretches are
typed here, so the module's own answer is never compared with itself.
"""
from __future__ import annotations

import functools
import importlib.util
import re
from datetime import date
from itertools import combinations
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "astro_ai"
SIGNS = ["aries", "taurus", "gemini", "cancer", "leo", "virgo", "libra", "scorpio", "sagittarius", "capricorn", "aquarius",
         "pisces"]
MONTHS_EN = ("January February March April May June July August September October November December").split()
MONTHS_HI = "जनवरी फ़रवरी मार्च अप्रैल मई जून जुलाई अगस्त सितंबर अक्टूबर नवंबर दिसंबर".split()
# 2027, typed from the Gochar 2027 guide and recalculated with a second ephemeris (PyEphem) on 2026-12-26.
TURNS_2027 = {(25, 1), (3, 6), (26, 6), (20, 10), (26, 11)}
SKY_2027 = {
    "Saturn": [("pisces", (1, 1)), ("aries", (6, 3)), ("pisces", (10, 20))],
    "Jupiter": [("leo", (1, 1)), ("cancer", (1, 25)), ("leo", (6, 26)), ("virgo", (11, 26))],
    "Rahu": [("capricorn", (1, 1))],
    "Ketu": [("cancer", (1, 1))],
}
# The start of the most open and of the most demanding stretch, read off the 2027 positions by hand for each sign.
BEST_HARD_2027 = {
    "aries": ((10, 20), (6, 3)), "taurus": ((11, 26), (6, 3)), "gemini": ((6, 3), (10, 20)), "cancer": ((6, 26), (6, 3)),
    "leo": ((11, 26), (10, 20)), "virgo": ((1, 25), (10, 20)), "libra": ((10, 20), (6, 3)), "scorpio": ((6, 3), (10, 20)),
    "sagittarius": ((6, 26), (6, 3)), "capricorn": ((1, 25), (6, 26)), "aquarius": ((6, 26), (1, 25)),
    "pisces": ((6, 3), (10, 20)),
}


@functools.lru_cache
def _year(y: int = 2027):
    from astro_ai import rashi_story as rs

    period = rs.year(y)
    return period, rs.sky(period)


@functools.lru_cache
def _stories(y: int = 2027):
    from astro_ai import rashi_story as rs

    period, positions = _year(y)
    return [rs.story(i, positions, period) for i in range(12)]


def _sentences(blocks, *skip):
    return [s for b in blocks if b.kind not in skip for _, ss in b.items for s in ss]


def _dates(text: str, months) -> set[tuple[int, int]]:
    return {(int(d), months.index(m) + 1) for d, m in re.findall(rf"(\d+) ({'|'.join(months)})", text)}


# --------------------------------------------------------------------------- facts and dates

def test_the_sky_of_2027_is_the_one_the_gochar_guide_gives():
    _, positions = _year()
    got = {p: [(SIGNS[s.sign], (s.start.month, s.start.day)) for s in stays] for p, stays in positions.items()}
    assert got == SKY_2027
    for stays in positions.values():
        assert stays[0].start == date(2027, 1, 1) and stays[-1].end == date(2028, 1, 1)
        assert all(a.end == b.start for a, b in zip(stays, stays[1:]))


@pytest.mark.parametrize("y", [2027, 2028])
def test_every_sentence_rests_on_a_position_of_that_sign(y):
    from astro_ai.rashi_story import known_facts

    period, positions = _year(y)
    for i, blocks in enumerate(_stories(y)):
        known = known_facts(i, positions, period)
        used = {f for s in _sentences(blocks) for f in s.facts}
        assert used <= known, (SIGNS[i], used - known)
        # and nothing in the sky is left out: every house a planet visits is told and listed
        assert {f for f in known if ":" in f} <= {f for s in _sentences(blocks, "basis") for f in s.facts}, SIGNS[i]


def test_a_sentence_needs_a_fact_and_both_languages():
    from astro_ai.rashi_story import Sentence

    for text, facts in ((("a", "b"), ()), (("a", ""), ("Saturn:1",)), (("", "b"), ("Saturn:1",))):
        with pytest.raises(ValueError):
            Sentence(text, facts)


def test_every_date_in_a_story_is_a_day_a_planet_changes_sign():
    for i, blocks in enumerate(_stories()):
        for s in _sentences(blocks):
            en, hi = _dates(s.text[0], MONTHS_EN), _dates(s.text[1], MONTHS_HI)
            assert en == hi, (SIGNS[i], s.text)
            assert en <= TURNS_2027, (SIGNS[i], en - TURNS_2027, s.text[0])
        leads = [lead for b in blocks for lead, _ in b.items if lead[0]]
        assert set().union(*(_dates(lead[0], MONTHS_EN) for lead in leads)) == TURNS_2027, SIGNS[i]
        assert [_dates(a, MONTHS_EN) for a, _ in leads] == [_dates(b, MONTHS_HI) for _, b in leads], SIGNS[i]


def test_a_dated_sentence_gives_that_planets_own_dates():
    """Saturn moves on 3 June and 20 October, Jupiter on the other three days: a sentence resting on one planet alone may
    name only that planet's days."""
    own = {"Saturn": {(3, 6), (20, 10)}, "Jupiter": TURNS_2027 - {(3, 6), (20, 10)}, "Rahu": set(), "Ketu": set()}
    seen = 0
    for i, blocks in enumerate(_stories()):
        for s in _sentences(blocks, "head"):
            planets = {re.split(r"[:>]", f)[0] for f in s.facts}
            if len(planets) == 1:
                got = _dates(s.text[0], MONTHS_EN)
                assert got <= own[planets.pop()], (SIGNS[i], s.text[0])
                seen += bool(got)
    assert seen > 50, seen


# --------------------------------------------------------------------------- the rules

def test_the_favourable_houses_are_the_classical_tables():
    from astro_ai.chart import _GOCHAR_BENEFIC_HOUSES
    from astro_ai.rashi_story import GOOD

    assert GOOD == {p: _GOCHAR_BENEFIC_HOUSES[p] for p in GOOD} and set(GOOD) == {"Saturn", "Jupiter", "Rahu", "Ketu"}


def test_each_classical_result_is_the_knowledge_files_own_words():
    from astro_ai.rashi_story_text import RESULT

    text = (SRC / "knowledge" / "vedic_reference.md").read_text(encoding="utf-8")
    body = text[re.search(r"^#### 2A-quater\b", text, re.M).start():]
    for title, key in (("Jupiter", "Jupiter"), ("Saturn", "Saturn"), ("Rahu and Ketu", "nodes")):
        part = re.search(rf"^##### {title}\b[^\n]*\n(.*?)(?=^##### |\Z)", body, re.M | re.S).group(1)
        rows = {int(h): q for h, q in re.findall(r'^\| (\d+) \| "([^"]*)" \|', part, re.M)}
        assert rows == {h: RESULT[key, h][0] for h in range(1, 13)}, key


def test_the_open_and_the_demanding_stretch_are_the_ones_the_positions_give():
    from astro_ai.rashi_story import _best_and_hard, windows

    period, positions = _year()
    for i, slug in enumerate(SIGNS):
        best, hard = _best_and_hard(windows(i, positions, period))
        assert ((best.start.month, best.start.day), (hard.start.month, hard.start.day)) == BEST_HARD_2027[slug], slug
        assert best.house["Saturn"] in (3, 6, 11) or best.house["Jupiter"] in (2, 5, 7, 9, 11), slug
        assert hard.house["Saturn"] not in (3, 6, 11) and hard.house["Jupiter"] not in (2, 5, 7, 9, 11), slug


def test_sade_sati_is_told_to_the_signs_that_have_it():
    whole, part = {"aries", "pisces"}, {"taurus", "aquarius"}
    for slug, blocks in zip(SIGNS, _stories()):
        said = [s.text for s in _sentences(blocks) if "Sade Sati" in s.text[0]]
        assert len(said) == 1 and "साढ़े साती" in said[0][1], slug
        want = "runs all year" if slug in whole else "touches you" if slug in part else "does not touch you"
        assert want in said[0][0], (slug, said[0][0])


def test_every_story_keeps_the_order_and_says_whose_reading_it_is():
    from astro_ai.rashi_story_text import SAY

    want = [SAY[k][0] for k in ("h_pair", "h_work", "h_money", "h_home", "h_dates", "h_do", "basis")]
    for slug, blocks in zip(SIGNS, _stories()):
        assert blocks[0].kind == "head" and [b.title[0] for b in blocks if b.title[0]] == want, slug
        assert blocks[-2].kind == "note" and blocks[-1].kind == "basis", slug
        en, hi = blocks[-2].items[0][1][0].text
        assert "our reading" in en and "not certainties" in en and "birth chart and dasha come first" in en
        assert "हमारी अपनी व्याख्या" in hi and "पक्की बात नहीं" in hi and "दशा पहले" in hi


# --------------------------------------------------------------------------- the words

def _strings(value):
    if isinstance(value, str):
        yield value
    else:
        for v in (value.values() if isinstance(value, dict) else value):
            yield from _strings(v)


def test_every_planet_has_words_for_every_house():
    from astro_ai import rashi_story_text as t

    for planet in ("Saturn", "Jupiter", "Rahu", "Ketu"):
        for house in range(1, 13):
            cell, kind = t.CELL[planet, house], house in {"Saturn": (3, 6, 11), "Jupiter": (2, 5, 7, 9, 11)}.get(planet, ())
            want = {"Saturn": {"head", "line", "thread", "enter", "back", "tag", "do"} | ({"best"} if kind else set()),
                    "Jupiter": {"enter", "back", "tag", "carry"} | ({"head", "gift", "best"} if kind else set()),
                    "Rahu": {"line", "do"}, "Ketu": {"line"}}[planet]
            assert set(cell) == want, (planet, house, set(cell) ^ want)
            for en, hi in cell.values():
                en, hi = (re.sub(r"\{(?:noun|arrives)\}", "", x) for x in (en, hi))
                assert re.search(r"[a-z]", en) and not re.search(r"[ऀ-ॿ{]", en), (planet, house, en)
                assert re.search(r"[ऀ-ॿ]", hi) and not re.search(r"[A-Za-z{]", hi), (planet, house, hi)
    assert set(t.HOUSE) == set(t.HOUSE_RULES) == set(t.PAIR) == set(t.MATTER) == set(range(1, 13))
    for house, cell in t.PAIR.items():
        assert set(cell) == {"open", "help", "duty"}, house
        for key, (en, hi) in cell.items():
            assert ("{noun}" in en and "{noun}" in hi) if key == "open" else (en.startswith("{When}, ") and hi.startswith("{when} ")), (house, key)


def test_what_a_house_and_a_planet_stand_for_is_in_the_knowledge_files():
    """The words a line is read from, printed under "What this is based on", are Rao's row and the graha's own section."""
    from astro_ai.rashi_story_text import HOUSE_RULES, PLANET_RULES

    houses = (SRC / "knowledge" / "houses.md").read_text(encoding="utf-8")
    rao = houses[houses.index("Rao's twelve houses, verbatim"):]
    for house, (en, _) in HOUSE_RULES.items():
        row = re.search(rf"^\|\s*\**{house}(?:st|nd|rd|th)?\**\s*\|(.*)$", rao, re.M).group(1).lower()
        for word in en.split(", "):
            assert word.lower() in row, (house, word, row)
    grahas = (SRC / "knowledge" / "grahas.md").read_text(encoding="utf-8")
    for planet, (en, _) in PLANET_RULES.items():
        rows = " ".join(re.findall(rf"^.*\b{planet}\b.*$", grahas, re.M)).lower()
        for word in en.split(", "):
            assert word.lower() in rows, (planet, word)


# A story may say what can happen, never that it will, and never a health, money or death outcome.
_BANNED_EN = (r"\bwill\b", r"\bguarantee", r"\bcertain(?:ly)?\b", r"\bsurely\b", r"\bdefinitely\b", r"\bnever\b", r"\balways\b",
              r"\bdeath", r"\bdie[sd]?\b", r"\baccident", r"\bsurger", r"\bdisease", r"\billness", r"\bsick",
              r"\bdivorce", r"\blottery", r"\brich\b", r"\bcrore", r"\bdisaster", r"\bruin", r"\bcurse", r"\bremed(?:y|ies)\b",
              r"\bgemstone", r"\bdoom", r"\bdanger")
_BANNED_HI = ("होगा", "होगी", "होंगे", "मिलेगा", "मिलेगी", "देगा", "देगी", "निश्चित", "ज़रूर", "अवश्य", "गारंटी", "मृत्यु", "मौत", "दुर्घटना",
              "बीमारी", "रोग", "तलाक", "लॉटरी", "करोड़", "रत्न", "उपाय", "अवसाद", "सर्वनाश")


def test_nothing_is_promised_and_nobody_is_frightened():
    from astro_ai import rashi_story_text as t

    # RESULT is the one table left out: it quotes the classical text, under "What this is based on", with the source named.
    ours = " | ".join(x for table in (t.CELL, t.PAIR, t.MATTER, t.EFFECT, t.PART, t.STATE, t.SAY, t.HOUSE, t.HOUSE_RULES,
                                              t.PLANET_RULES) for x in _strings(table))
    assert len(ours) > 20_000, len(ours)
    for rx in _BANNED_EN:
        hit = re.search(rx, ours, re.I)
        assert not hit, f"{hit.group(0)!r} near {ours[max(0, hit.start() - 50):hit.end() + 50]!r}"
    for word in _BANNED_HI:
        hit = re.search(rf"(?<![ऀ-ॿ]){word}(?![ऀ-ॿ])", ours)
        assert not hit, f"{word} near {ours[max(0, hit.start() - 50):hit.end() + 50]!r}"
    # Hindi carries "will" in the verb's ending
    future = re.findall(r"[ऀ-ॿ]*(?:ेगा|ेगी|ेंगे|ेंगी|ोगा|ोगी|ोंगे|एगा|एगी|एँगे)(?![ऀ-ॿ])", ours)
    assert not future, future


def test_the_harshest_classical_lines_are_never_printed():
    from astro_ai.rashi_story_text import RESULT, SOFT

    assert SOFT == {("nodes", 8), ("Saturn", 2), ("Saturn", 7)}
    seen = 0
    for slug, blocks in zip(SIGNS, _stories()):
        text = " ".join(x for s in _sentences(blocks) for x in s.text)
        for cell in SOFT:
            assert not any(q in text for q in RESULT[cell]), (slug, cell)
        seen += text.count("harsh")
    assert seen > 0, "no sign in 2027 meets a softened line, so this test checks nothing"


def test_the_words_belong_to_no_sign_and_no_year():
    """The template serves every sign, year and month, so its own files may name none of them."""
    text = re.sub(r'""".*?"""', "", (SRC / "rashi_story_text.py").read_text(encoding="utf-8"), count=1, flags=re.S)
    text = "\n".join(line.split("  #")[0] for line in text.splitlines() if not line.lstrip().startswith("#"))
    assert not re.search(r"\b20\d\d\b", text)
    for slug in SIGNS:
        assert not re.search(rf"\b{slug}\b", text, re.I), slug
    for name in ("मेष", "वृषभ", "मिथुन", "कर्क", "सिंह", "कन्या", "तुला", "वृश्चिक", "धनु", "मकर", "कुंभ", "कुम्भ", "मीन"):
        assert not re.search(rf"(?<![ऀ-ॿ]){name}(?![ऀ-ॿ])", text), name


# --------------------------------------------------------------------------- twelve different stories

def _reading(blocks, lang=0):
    return [s for s in _sentences(blocks, "note", "basis")]


@pytest.mark.parametrize("lang", [0, 1])
def test_the_twelve_stories_differ_where_the_sky_differs(lang):
    stories = _stories()
    heads = [b[0].items[0][1][0].text[lang] for b in stories]
    assert len(set(heads)) == 12, heads

    def runs(blocks):
        words = re.findall(r"[\wऀ-ॿ]+", " ".join(s.text[lang] for s in _reading(blocks)).lower())
        return {tuple(words[i:i + 4]) for i in range(len(words) - 3)}

    for a, b in combinations(range(12), 2):
        x, y = runs(stories[a]), runs(stories[b])
        shared = len(x & y) / len(x | y)
        assert shared < 0.3, (SIGNS[a], SIGNS[b], round(shared, 2))
        same = {s.text[lang] for s in _reading(stories[a])} & {s.text[lang] for s in _reading(stories[b])}
        assert len(same) <= 0.34 * min(len(_reading(stories[a])), len(_reading(stories[b]))), (SIGNS[a], SIGNS[b], len(same))


def test_a_planet_line_is_shared_only_by_signs_with_that_planet_in_that_house():
    """The same words about one planet can stand on two signs' pages only when it visits the same house for both."""
    from astro_ai.rashi_story import known_facts
    from astro_ai.rashi_story_text import CELL

    period, positions = _year()
    known = [known_facts(i, positions, period) for i in range(12)]
    said = [" ".join(s.text[0] for s in _reading(blocks)) for blocks in _stories()]
    for (planet, house), cell in CELL.items():
        lines = [cell[k][0].removeprefix("{arrives}, ") for k in ("line", "enter", "back") if k in cell]
        for i, text in enumerate(said):
            told = any(line.replace("{noun}", "year") in text for line in lines)
            assert told == (f"{planet}:{house}" in known[i]), (SIGNS[i], planet, house)


# --------------------------------------------------------------------------- told, not listed (owner's own test, 2026-12-26)

@pytest.mark.parametrize("y", [2027, 2028])
@pytest.mark.parametrize("lang", [0, 1])
def test_no_sentence_comes_twice_in_one_story(lang, y):
    for slug, blocks in zip(SIGNS, _stories(y)):
        said = [x for s in _reading(blocks) for x in re.split(r"(?<=[.।]) ", s.text[lang])]
        assert len(said) > 25, slug
        assert len(set(said)) == len(said), (slug, sorted({x for x in said if said.count(x) > 1}))


def test_a_story_names_the_place_and_keeps_the_planets_looks_for_the_fold():
    for slug, blocks in zip(SIGNS, _stories()):
        en, hi = (" ".join(s.text[n] for s in _reading(blocks)) for n in (0, 1))
        assert not re.search(r"\b(?:Rahu|Ketu|Saturn|Jupiter) here\b|\blooks? at (?:it|them|the \d)|\baspect", en), slug
        assert "यहाँ" not in hi and "दृष्टि" not in hi, slug
        fold = " ".join(s.text[0] for s in _sentences(blocks[-1:]))
        assert "From there it looks at" in fold and "stands for" in fold, slug


def test_the_topics_say_how_the_year_goes_and_leave_the_dates_to_the_list():
    for slug, blocks in zip(SIGNS, _stories()):
        topics = [b for b in blocks if b.title[0] in ("Work and name", "Money", "Home and relationships")]
        assert len(topics) == 3, slug
        for b in topics:
            said = _sentences([b])
            assert 1 <= len(said) <= 4, (slug, b.title[0], len(said))
            assert not any(_dates(s.text[0], MONTHS_EN) or _dates(s.text[1], MONTHS_HI) for s in said), (slug, b.title[0])


def test_the_part_of_the_year_is_said_as_the_calendar_has_it():
    from astro_ai.rashi_story import _part

    period, _ = _year()
    d = functools.partial(date, 2027)
    end = date(2028, 1, 1)
    for spans, want in (([(d(1, 1), end)], "all"), ([(d(1, 1), d(6, 3)), (d(10, 20), end)], "most"), ([(d(1, 1), d(1, 25))], "start"),
                        ([(d(1, 25), d(6, 26))], "first"), ([(d(6, 3), d(10, 20))], "middle"), ([(d(6, 26), d(11, 26))], "second"),
                        ([(d(11, 26), end)], "end"), ([(d(1, 1), d(1, 25)), (d(6, 26), d(11, 26))], "second")):
        assert _part(spans, period) == want, (spans, want)


# --------------------------------------------------------------------------- one story, not separate notes (owner, 2026-12-30)

def test_rahu_and_ketu_are_told_as_one_pair_with_the_help_and_the_duty_the_sky_gives():
    """2027, read off the positions by hand: Rahu is in Capricorn all year. Jupiter looks at it from Cancer (its 7th, 25 January to
    26 June) and from Virgo (its 5th, from 26 November); Saturn from Aries (its 10th, 3 June to 20 October)."""
    from astro_ai.rashi_story_text import CELL, PAIR

    openers = set()
    for i, (slug, blocks) in enumerate(zip(SIGNS, _stories())):
        rahu, ketu = (9 - i) % 12 + 1, (3 - i) % 12 + 1
        said = _sentences([b for b in blocks if b.title[0] == "Two things to balance"])
        assert [s.facts for s in said] == [(f"Rahu:{rahu}", f"Ketu:{ketu}"), (f"Rahu:{rahu}",), (f"Rahu:{rahu}", f"Ketu:{ketu}"),
                                           (f"Jupiter>{rahu}", f"Rahu:{rahu}"), (f"Saturn>{rahu}", f"Rahu:{rahu}")], slug
        assert said[0].text[0] == PAIR[rahu]["open"][0].replace("{noun}", "year"), slug
        assert said[2].text == (f"Exactly opposite, {CELL['Ketu', ketu]['line'][0]}", f"ठीक सामने, {CELL['Ketu', ketu]['line'][1]}"), slug
        assert said[3].text[0].startswith("In the first half and again towards the end, "), (slug, said[3].text[0])
        assert said[3].text[1].startswith("साल के पहले हिस्से में और फिर साल के आख़िर में "), (slug, said[3].text[1])
        assert said[4].text[0].startswith("In the middle of the year, ") and said[4].text[1].startswith("साल के बीच में "), slug
        fold = " ".join(s.text[0] for s in _sentences(blocks[-1:]))
        assert "Jupiter looks at Rahu from 25 January to 26 June and from 26 November." in fold, slug
        assert "Saturn looks at Rahu from 3 June to 20 October." in fold, slug
        # told once: the topics below no longer repeat either line
        rest = " ".join(s.text[0] for b in blocks if b.title[0] != "Two things to balance" and b.kind == "text" for s in _sentences([b]))
        assert "Rahu" not in rest and "Ketu" not in rest, slug
        openers.add(said[0].text)
    assert len(openers) == 12


def test_each_stretch_is_tied_to_the_one_it_comes_from_or_goes_back_to():
    """Jupiter steps back on 25 January and returns on 26 June, Saturn moves on 3 June and goes back on 20 October, and on
    26 November Jupiter goes on: the first two name the day of the return, the last says what it brings along."""
    from astro_ai.rashi_story_text import CELL, MATTER

    for i, (slug, blocks) in enumerate(zip(SIGNS, _stories())):
        rows = [ss for b in blocks if b.title[0] == "Dates to know" for _, ss in b.items]
        assert len(rows) == 6, slug
        january, june, november = rows[1][-1], rows[2][-1], rows[5][-1]
        leo, pisces = (4 - i) % 12 + 1, (11 - i) % 12 + 1
        assert "26 June" in january.text[0] and MATTER[leo][0] in january.text[0] and MATTER[leo][1] in january.text[1], (slug, january.text)
        assert "20 October" in june.text[0] and MATTER[pisces][0] in june.text[0] and MATTER[pisces][1] in june.text[1], (slug, june.text)
        assert november.text == CELL["Jupiter", leo % 12 + 1]["carry"], slug
        assert ("only a pause" in january.text[0]) == (leo in (2, 5, 7, 9, 11)), slug
        assert ("repay your effort" in june.text[0]) == (pisces in (3, 6, 11)), slug
        assert not any("goes back on" in s.text[0] or "ask for care again" in s.text[0] for row in rows[3:] for s in row), slug
        carried = {CELL["Jupiter", h]["carry"] for h in range(1, 13)}
        assert not any(s.text in carried for row in rows[:5] for s in row), slug      # a planet that is back says so itself


# --------------------------------------------------------------------------- any stretch of time

def test_a_month_works_as_well_as_a_year():
    from astro_ai import rashi_story as rs

    june = rs.Period(date(2027, 6, 1), date(2027, 7, 1), ("June 2027", "जून 2027"), ("month", "महीने"), ("all month", "पूरे महीने"))
    quiet = rs.Period(date(2027, 3, 1), date(2027, 4, 1), ("March 2027", "मार्च 2027"), ("month", "महीने"), ("all month", "पूरे महीने"))
    opens = rs.Period(date(2027, 6, 3), date(2027, 6, 20), ("mid June", "मध्य जून"), ("fortnight", "पखवाड़े"), ("all through", "पूरे समय"))
    sky_june, sky_quiet, sky_opens = rs.sky(june), rs.sky(quiet), rs.sky(opens)
    assert [(s.start.day, SIGNS[s.sign]) for s in sky_june["Saturn"]] == [(1, "pisces"), (3, "aries")]
    # Saturn changes sign on the opening day: one stay, no empty one in front of it
    assert [(s.start.day, SIGNS[s.sign]) for s in sky_opens["Saturn"]] == [(3, "aries")]
    for i in range(12):
        blocks = rs.story(i, sky_june, june)
        text = rs.plain(blocks, "en")
        assert _dates(text, MONTHS_EN) == {(3, 6), (26, 6)}, SIGNS[i]
        assert "2027" not in text or "June 2027" in text
        assert " year" not in re.sub(r"What this is based on.*", "", text, flags=re.S), (SIGNS[i], text)
        still = rs.story(i, sky_quiet, quiet)
        assert not _dates(rs.plain(still, "en"), MONTHS_EN), SIGNS[i]
        assert not any(b.title[0] == "Dates to know" for b in still)


def test_a_year_in_which_rahu_and_ketu_move_tells_both_houses():
    """Rahu enters Sagittarius and Ketu Gemini on 24 May 2028 (the Gochar 2027 guide's own answer)."""
    from astro_ai import rashi_story as rs

    _, positions = _year(2028)
    assert [(SIGNS[s.sign], s.start) for s in positions["Rahu"]] == [("capricorn", date(2028, 1, 1)), ("sagittarius", date(2028, 5, 24))]
    text = rs.plain(_stories(2028)[0], "en")
    assert "24 May" in text and "Rahu" in text.split("24 May", 1)[1]


# --------------------------------------------------------------------------- the page

def _builder():
    spec = importlib.util.spec_from_file_location("build_rashi_story", ROOT / "scripts" / "build_rashi_story.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_included_files_are_what_the_code_writes_today():
    want = _builder().files(2027)
    folder = SRC / "templates" / "rashi_story" / "2027"
    assert sorted(folder.iterdir()) == sorted(want) and len(want) == 24
    stale = [p.name for p, text in want.items() if p.read_text(encoding="utf-8") != text]
    assert not stale, f"run `uv run python scripts/build_rashi_story.py 2027`: {stale}"


_HUBS = {"en": "/rashifal/2027", "hi": "/hi/rashifal/2027"}


@pytest.mark.parametrize("lang", ["en", "hi"])
def test_each_sign_on_the_page_opens_with_its_own_story(client, lang):
    from astro_ai.i18n import translate

    html = client.get(_HUBS[lang]).text
    rows = re.findall(r'<section id="([a-z]+)" class="rashi-sign"[^>]*>\s*<h3\b[^>]*><a href="#([a-z]+)">(.*?)</a></h3>\s*'
                      r'<div class="rashi-story scroll-mt-20" id="([a-z]+)-2027" lang="(\w+)">', html, re.S)
    assert [r[0] for r in rows] == [r[1] for r in rows] == [r[3] for r in rows] == SIGNS and {r[4] for r in rows} == {lang}
    for slug, _, heading, *_ in rows:
        assert heading.strip().startswith(slug.capitalize() if lang == "en" else translate("hi", f"rashi_name_{slug}")), (heading, slug)
    assert "{%" not in html and "{{" not in html.split("<article")[1].split("</article>")[0]


def test_the_hindi_page_takes_a_reader_to_their_own_story(client):
    html = client.get(_HUBS["hi"]).text
    grid = re.search(r'<nav id="signs".*?</nav>', html, re.S).group(0)
    assert re.findall(r'<a href="#([a-z]+)"', grid) == SIGNS
    assert html.index(grid) < html.index('<section id="aries"'), "the sign grid comes before the stories"
    for slug in SIGNS:
        assert html.count(f'id="{slug}"') == html.count(f'id="{slug}-2027"') == 1, slug


def test_the_strip_refuses_a_page_that_lost_a_story():
    """The twelve stories come from twelve files. A missing one is an error on the first render, never a sign with no story."""
    from jinja2 import TemplateNotFound

    from astro_ai.routes.deps import templates

    page = {"lang": "en", "h1": "", "path": "", "daily": "", "dates": (), "signs": {"aries": "Mesha"}}
    stories = templates.env.get_template("_rashifal_year_stories.html")
    assert 'id="aries-2027"' in stories.render(year_page=page, site_url="")
    with pytest.raises(TemplateNotFound):
        stories.render(year_page={**page, "signs": {"ophiuchus": ""}}, site_url="")
