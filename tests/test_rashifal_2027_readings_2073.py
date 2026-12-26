"""#2073: the plain readings under each area on /rashifal/2027 are the astro-auditor's pre-approved sentences,
filled only with houses and windows the ephemeris gives.

INDEPENDENCE. tests/test_rashifal_2027_claims.py holds the emitter that printed the page, so a wrong clause in the emitter
can satisfy both that module and the page. This module imports only the ORACLE helpers (`_oracle`, `_windows`,
`_page_windows`, `_dt`, `_same_window`, `_page`, `_plain`, `ZODIAC`) and types everything else a second time from
/tmp/2073-auditor-ruling.md (2026-12-22): the 27 occupation clauses with Raman's verbatim result and its line in
knowledge/vedic_reference.md, the 12 x 12 Saturn and Jupiter aspect table (ruling C, explicit numbers, not the offset
formula), the aspect clauses and add-ons, the overlays, the fixed rest sentence, the summary's counts (ruling F2) and
templates (F3), and the wording lists (W3, W5, W6). It does not import the emitter's `_E1`, `_block` or `_summary`.

WHAT THIS DOES NOT PROVE. `data/` was ABSENT on the runner that wrote this: the 27 clauses are CORRECT against
knowledge/vedic_reference.md section 2A-quater, which this module re-reads by heading, and UNVERIFIED against Raman's book
itself (ruling J). Whether a softened clause is faithful is the auditor's judgement; this module pins that the page says
exactly what was approved and nothing more.
"""
from __future__ import annotations

import datetime
import json
import re
from pathlib import Path

from test_rashifal_2027_claims import (  # noqa: E402  oracle helpers only, never the emitter and never test functions
    ZODIAC, _dt, _oracle, _page, _page_windows, _plain, _same_window, _windows,
)

SLUG = "rashifal-2027"
SRC = Path(__file__).resolve().parent.parent / "src" / "astro_ai"
REF = SRC / "knowledge" / "vedic_reference.md"

# ---------------------------------------------------------------------------- typed from the ruling (E1)
# (clause, Raman's verbatim result, line in vedic_reference.md). The ruling's own table prints Jupiter 2 at line 3195; the
# rows are consecutive, so it is 3194 (3192 + house), and the test below re-reads the file to prove every line number here.
TAIL = "The text points both ways for this position"
E1 = {
    ("Jupiter", 1): (f"travel and some anxiety, and also rewards. {TAIL}", "Travelling and fear, rewards", 3193),
    ("Jupiter", 2): ("profit and gains in money", "profits and gain of money", 3194),
    ("Jupiter", 4): ("money going out, through loss and expenses", "loss of money and expenses", 3196),
    ("Jupiter", 5): ("happiness, the birth of children and pleasure", "happiness, birth of children and pleasure", 3197),
    ("Jupiter", 6): ("sadness and unhappiness", "grief and misery", 3198),
    ("Jupiter", 7): ("good health and good fortune", "good health and fortune", 3199),
    ("Jupiter", 9): (f"access to wealth, and also a risk of losing position and reputation. {TAIL}",
                     "access to wealth and risk of losing position and reputation", 3201),
    ("Jupiter", 10): ("separation, and some loss of health and wealth", "separation, loss of health and wealth", 3202),
    ("Jupiter", 11): ("profit and success in what you take on", "profit and success in undertakings", 3203),
    ("Saturn", 1): ("risk and some loss of money", "Danger and loss of money", 3210),
    ("Saturn", 2): ("sadness and accidents", "sorrow and accidents", 3211),
    ("Saturn", 4): ("expenses, some sickness and worry", "expenses, sickness and worry", 3213),
    ("Saturn", 5): ("sadness and some trouble", "grief and trouble", 3214),
    ("Saturn", 6): ("happiness and access to property", "happiness and access to property", 3215),
    ("Saturn", 7): ("strain on mind and body, and considerable hardship",
                    "mental and physical affliction and great suffering", 3216),
    ("Saturn", 9): ("loss of money, ill-health and misfortune", "loss of money, ill-health and misfortune", 3218),
    ("Saturn", 10): ("loss of wealth", "loss of wealth", 3219),
    ("Saturn", 11): (f"harshness, and also access to money. {TAIL}", "cruelty and access to money", 3220),
    ("nodes", 1): ("ill-health and anxiety", "Sickness and fear", 3236),
    ("nodes", 2): ("loss of wealth, arguments and misunderstandings",
                   "loss of wealth, quarrelling and misunderstandings", 3237),
    ("nodes", 4): ("sickness, risk and sadness", "sickness, danger and sorrow", 3239),
    ("nodes", 5): ("financial loss and worry", "financial loss and worry", 3240),
    ("nodes", 6): ("pleasure and happiness", "pleasure and happiness", 3241),
    ("nodes", 7): ("loss and anxiety", "loss and fear", 3242),
    ("nodes", 9): ("arguments, mental worry and loss", "quarrelling, mental worry and loss", 3244),
    ("nodes", 10): ("ill-will with others", "enmity", 3245),
    ("nodes", 11): ("happiness and gaining money", "happiness and acquisition of money", 3246),
}
MIXED = {("Jupiter", 1), ("Jupiter", 9), ("Saturn", 11)}
FAV = {"Saturn": {3, 6, 11}, "Jupiter": {2, 5, 7, 9, 11}, "nodes": {3, 6, 11}}

# The areas' houses and the gloss of each house as the aspect sentences print it (ruling B and the #1978 gloss ruling).
AREAS = (("Career", (10, 6)), ("Money", (2, 11)), ("Marriage and relationships", (7,)), ("Health", (1, 6)),
         ("Family", (2, 4)), ("Luck", (9, 5)))
GLOSS = {1: "body", 2: "wealth, family, speech", 4: "mother", 5: "purva punya", 6: "service, health", 7: "marriage",
         9: "fortune", 10: "profession, career, karma", 11: "income, gains"}

# ---------------------------------------------------------------------------- ruling C: who looks at which house
# planet in house h (row) -> houses it looks at. Saturn: 3rd, 7th, 10th from itself; Jupiter: 5th, 7th, 9th.
SATURN_LOOKS = {1: (3, 7, 10), 2: (4, 8, 11), 3: (5, 9, 12), 4: (1, 6, 10), 5: (2, 7, 11), 6: (3, 8, 12),
                7: (1, 4, 9), 8: (2, 5, 10), 9: (3, 6, 11), 10: (4, 7, 12), 11: (1, 5, 8), 12: (2, 6, 9)}
JUPITER_LOOKS = {1: (5, 7, 9), 2: (6, 8, 10), 3: (7, 9, 11), 4: (8, 10, 12), 5: (1, 9, 11), 6: (2, 10, 12),
                 7: (1, 3, 11), 8: (2, 4, 12), 9: (1, 3, 5), 10: (2, 4, 6), 11: (3, 5, 7), 12: (4, 6, 8)}
LOOKS = {"Saturn": SATURN_LOOKS, "Jupiter": JUPITER_LOOKS}
ASPECT_CLAUSE = {  # (one house, several houses), ruling E2
    "Jupiter": ("Jupiter is the natural benefic; its influence on this house is classically read as supportive",
                "Jupiter is the natural benefic; its influence on these houses is classically read as supportive"),
    "Saturn": ("Saturn stands for discipline and delay; matters of this house can move more slowly",
               "Saturn stands for discipline and delay; matters of these houses can move more slowly"),
}
ADDON = {"Jupiter": {2: "wealth and family", 5: "children", 9: "fortune", 11: "gains"}, "Saturn": {6: "service"}}
E3_J_IN_7 = ("Classical practice counts a Jupiter transit through the 7th house as one of the signs read for marriage, "
             "together with the dasha.")
E3_J_LOOKS_7 = "Classical practice reads Jupiter's gaze on the 7th as supportive of marriage."
E3_S_IN_7 = "A second classical text reads Saturn in the 7th as a time that may put strain on a relationship or marriage."
E4_S_IN_1 = "A second classical text adds that Saturn over the Moon sign may create frustration and low spirits."
S_REST = "At other times of the year none of Saturn, Jupiter, Rahu or Ketu is in or looks at these houses."
FALLBACK_MARKERS = ("The natal chart is the main thing", "in or looks at these houses in 2027")
RULE_SENTENCE = ("A planet occupying or aspecting a rasi in transit influences the matters signified by the houses and "
                 "planets stationed in that rasi in the natal chart.")
CAP = 4

# The eight blocks the ruling (D1) names as one-item blocks; S_REST is true on exactly these.
S_REST_BLOCKS = {("Aries", "Marriage and relationships"), ("Taurus", "Marriage and relationships"),
                 ("Leo", "Marriage and relationships"), ("Sagittarius", "Marriage and relationships"),
                 ("Capricorn", "Career"), ("Capricorn", "Money"), ("Aquarius", "Marriage and relationships"),
                 ("Aquarius", "Luck")}
# The 19 blocks no slow planet occupies (ruling D1): each is filled by an aspect sentence alone.
NO_OCCUPATION = {("Career", s) for s in ("Taurus", "Virgo", "Capricorn")} | {("Money", s) for s in ("Aries", "Capricorn")} | {
    ("Marriage and relationships", s) for s in ("Aries", "Taurus", "Gemini", "Leo", "Scorpio", "Sagittarius")} | {
    ("Health", s) for s in ("Taurus", "Gemini", "Sagittarius")} | {("Family", s) for s in ("Virgo", "Scorpio")} | {
    ("Luck", s) for s in ("Gemini", "Libra", "Aquarius")}

# ---------------------------------------------------------------------------- ruling F2 and F3
# Favourable positions among Saturn, Jupiter, Rahu, Ketu in the six periods: 1 Jan | 25 Jan | 3 Jun | 26 Jun | 20 Oct | 26 Nov
F2 = {"Aries": (1, 0, 0, 1, 1, 0), "Taurus": (2, 2, 1, 1, 2, 3), "Gemini": (0, 1, 2, 1, 0, 0),
      "Cancer": (1, 0, 0, 1, 1, 0), "Leo": (1, 1, 1, 1, 1, 2), "Virgo": (1, 2, 2, 1, 1, 1),
      "Libra": (2, 1, 0, 1, 2, 1), "Scorpio": (1, 2, 3, 2, 1, 2), "Sagittarius": (1, 0, 0, 1, 1, 0),
      "Capricorn": (1, 2, 1, 0, 1, 2), "Aquarius": (2, 1, 2, 3, 2, 1), "Pisces": (1, 2, 2, 1, 1, 2)}
PROBES = ((2027, 1, 10), (2027, 4, 1), (2027, 6, 15), (2027, 8, 15), (2027, 11, 5), (2027, 12, 15))  # one inside each period
WORDS = ["none", "one", "two", "three", "four"]
SADE_SATI_SIGNS = {"Aries", "Taurus", "Aquarius", "Pisces"}
SADE_SATI_MIND = "Sade Sati may weigh on the mind; the Moon stands for the mind."
TURNING = "25 January, 3 June, 26 June, 20 October and 26 November"
FIVE_DATES = {"25 January", "3 June", "26 June", "20 October", "26 November"}

# ---------------------------------------------------------------------------- ruling W3, W5, W6
SOURCE_WORDS = ("danger", "grief", "sorrow", "misery", "fear", "affliction", "cruelty", "quarrelling", "enmity",
                "undertakings", "acquisition")   # the softened words: they may appear only inside the Source note
HARM_STEMS = ("bad", "harm", "hurt", "damag", "ruin", "worst", "poor", "difficult", "trouble", "adverse", "inauspicious",
              "unlucky", "misfortune", "obstacle", "suffer", "weaken")
PROMISE_STEMS = ("excellent", "best", "strongest", "bless", "windfall", "lucky", "auspicious", "boon")
FORBIDDEN = (  # W6: remedies, events, body parts, clinical words, superlatives and promises, alarm words
    r"\bgems?\b", r"\bgemstones?\b", r"\bmantras?\b", r"\bfast(?:ing)?\b", r"\bdonat\w*", r"\bpuja\b", r"\bremed\w*",
    r"\bcolou?rs?\b", r"\blucky\b", r"\bpromotion\b", r"\bjob loss\b", r"\bwedding\b", r"\bdivorce\b", r"\bpregnan\w*",
    r"\bsurgery\b", r"\bproperty purchase\b", r"\bdepression\b", r"\bdeath\b", r"\blongevity\b", r"\bheart\b",
    r"\bkidney\w*", r"\bliver\b", r"\bstomach\b", r"\bbones?\b", r"\bknees?\b", r"\bbest\b", r"\bstrongest\b",
    r"\bexcellent\b", r"\bguarantee\w*", r"\bcertain\w*", r"\bdefinitely\b", r"\byou will\b", r"\bdisaster\b",
    r"\bdoom\b", r"\bcatastroph\w*", r"\bcurse\w*", r"\bdangerous\b", r"\bevil\b", r"\bmid-?year\b", r"\bsecond half\b",
    r"\blater in the year\b", r"\bspring\b", r"\bsummer\b", r"\bautumn\b", r"\bmonsoon\b", r"\bkaraka\b",
    r"\bfaster than\b", r"\bunfavourable\b", r"\bfavourable\b", r"\bAshtama\b", r"\bKantaka\b")
MONTH = r"(?:January|February|March|April|May|June|July|August|September|October|November|December)"


# ---------------------------------------------------------------------------- page parsing (typed here, not imported)

_ITEM = re.compile(r'<h4 class="[^"]*">(.*?)</h4>\s*<p>(.*?)</p>(?:\s*(<details class="mb-2">.*?</details>))?', re.S)
_OCC = re.compile(r"^(Saturn|Jupiter|Rahu|Ketu) is in the (\d+)(?:st|nd|rd|th) house from your Moon sign (.*?); the classical "
                  r"text(?:'s single list for Rahu and Ketu)? links that with (.*)\.$")
_ASP = re.compile(r"^(Saturn|Jupiter) also looks at (.*?): (.*)\.$")
_TARGET = re.compile(r"^the (\d+)(?:st|nd|rd|th) house(?: from your Moon sign)? \(([^)]*)\) (.*)$")


def _ord(n: int) -> str:
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def _sections(client) -> dict[str, dict]:
    """Moon sign -> {'p1': text, 'summary': text, 'summary_h4': text, 'blocks': {area: (readings, details html)}}."""
    page = _page(client, SLUG)
    out = {}
    for chunk in re.split(r'(?=<h3 id="[a-z]+" class="scroll-mt-20">)', page)[1:]:
        moon = re.match(r'<h3 id="[a-z]+" class="scroll-mt-20">(\w+) /', chunk).group(1)
        p1 = _plain(re.search(r"</h3>\s*<p>(.*?)</p>", chunk, re.S).group(1))
        items = _ITEM.findall(chunk)[:7]
        assert len(items) == 7 and items[0][2] == "", moon
        out[moon] = {"p1": p1, "summary_h4": _plain(items[0][0]), "summary": _plain(items[0][1]),
                     "blocks": {a: (_plain(p), d) for (a, _), (_, p, d) in zip(AREAS, items[1:])},
                     "headings": [_plain(h) for h, _, _ in items[1:]]}
    assert list(out) == ZODIAC
    return out


def _items(readings: str) -> list[str]:
    """One item per sentence the ruling counts; the mixed cells' tail belongs to its own occupation sentence."""
    return re.split(r"(?<=\.) (?=[A-Z])", readings.replace(f" {TAIL}.", ""))


def _dated(wins: list[tuple]) -> list[tuple]:
    return [(_dt(a) if a else None, _dt(b) if b else None) for a, b in wins]


def _same(a: list[tuple], b: list[tuple]) -> bool:
    return len(a) == len(b) and all(_same_window(x, y) for x, y in zip(a, b))


def _when_windows(when: str) -> list[tuple]:
    return [(None, None)] if when == "all year" else _page_windows(when)


def _expected(moon: str, label: str, houses: tuple) -> dict:
    """What the sky says for one block, from the oracle and the typed tables only: occupation items in the page's planet
    order (Saturn, Jupiter, Rahu, Ketu), each (key, planet, house, windows), and aspect items per aspecting planet."""
    o = _oracle(moon)
    occupation, aspects = [], {}
    for planet in ("Saturn", "Jupiter"):
        grouped: dict[int, list] = {}
        for win, (_, h) in zip(_windows(o[planet]), o[planet]):
            if h in houses:
                grouped.setdefault(h, []).append(win)
        occupation += [(planet, planet, h, w) for h, w in grouped.items()]
        looks: dict[int, list] = {}
        for win, (_, h) in zip(_windows(o[planet]), o[planet]):
            for t in LOOKS[planet][h]:
                if t in houses:
                    looks.setdefault(t, []).append(win)
        if looks:
            aspects[planet] = dict(sorted(looks.items()))
    rahu, ketu = o["nodes"]
    for name, h in (("Rahu", rahu), ("Ketu", ketu)):
        if h in houses:
            occupation.append(("nodes", name, h, [(None, None)]))
    return {"occupation": occupation, "aspects": aspects, "jupiter": o["Jupiter"], "saturn": o["Saturn"]}


def _year_covered(wins: list[tuple]) -> bool:
    days = set()
    for a, b in wins:
        lo = a.timetuple().tm_yday if a else 1
        hi = b.timetuple().tm_yday - 1 if b else 365
        days.update(range(lo, hi + 1))
    return len(days) == 365


def _overlay(moon: str, label: str, exp: dict) -> str:
    """The overlay the ruling allows for this block before the cap, first condition wins (E3 order), else ''."""
    if label == "Marriage and relationships":
        if any(h == 7 for _, h in exp["jupiter"]):
            return E3_J_IN_7
        if 7 in exp["aspects"].get("Jupiter", {}):
            return E3_J_LOOKS_7
        if any(h == 7 for _, h in exp["saturn"]):
            return E3_S_IN_7
    if label == "Health" and any(h == 1 for _, h in exp["saturn"]):
        return E4_S_IN_1
    return ""


def _every_block(client):
    secs = _sections(client)
    for moon in ZODIAC:
        for label, houses in AREAS:
            readings, details = secs[moon]["blocks"][label]
            yield moon, label, houses, readings, details, _expected(moon, label, houses)


# ---------------------------------------------------------------------------- tests

def test_the_typed_aspect_table_is_the_offset_rule_and_the_clauses_are_in_vedic_reference():
    """Ruling C's table equals 'the 3rd, 7th, 10th (Saturn) and 5th, 7th, 9th (Jupiter) from its own house'; and every
    occupation clause's verbatim result, verdict and line number is what knowledge/vedic_reference.md section 2A-quater
    holds, re-read by heading (the line check trips a corpus edit)."""
    for planet, offsets in (("Saturn", (2, 6, 9)), ("Jupiter", (4, 6, 8))):
        for h in range(1, 13):
            assert LOOKS[planet][h] == tuple(sorted(((h - 1 + k) % 12) + 1 for k in offsets)), (planet, h)
    lines = REF.read_text(encoding="utf-8").split("\n")
    start = next(i for i, x in enumerate(lines) if x.startswith("#### 2A-quater"))
    for title, key in (("Jupiter", "Jupiter"), ("Saturn", "Saturn"), ("Rahu and Ketu", "nodes")):
        head = next(i for i in range(start, len(lines)) if lines[i].startswith(f"##### {title}"))
        end = next(i for i in range(head + 1, len(lines)) if lines[i].startswith("##### "))
        rows = {}
        for i in range(head, end):
            m = re.match(r'^\| (\d+) \| "([^"]*)" \| (benefic|malefic) \| ([^|]*) \|$', lines[i])
            if m:
                rows[int(m.group(1))] = (m.group(2), m.group(3), "mixed" in m.group(4), i + 1)
        assert sorted(rows) == list(range(1, 13)), (key, sorted(rows))
        for (k, h), (clause, quote, line) in E1.items():
            if k != key:
                continue
            got_quote, verdict, mixed, got_line = rows[h]
            assert (got_quote, got_line) == (quote, line), (k, h, got_quote, got_line)
            assert (verdict == "benefic") == (h in FAV[k]), (k, h)
            assert mixed == ((k, h) in MIXED), (k, h)
            assert clause.endswith(TAIL) == mixed
    assert len(E1) == 27 and {h for _, h in E1} == {1, 2, 4, 5, 6, 7, 9, 10, 11}


def _occupation_text(name: str, key: str, house: int, when: str, clause: str) -> str:
    if key == "nodes":
        return (f"{name} is in the {_ord(house)} house from your Moon sign all year; the classical text's single list for "
                f"Rahu and Ketu links that with {clause}.")
    return f"{name} is in the {_ord(house)} house from your Moon sign {when}; the classical text links that with {clause}."


def test_every_occupation_sentence_matches_the_oracle_and_the_typed_clause(client):
    seen: dict[tuple, int] = {}
    want_count: dict[tuple, int] = {}
    for moon, label, houses, readings, _, exp in _every_block(client):
        got = [m for m in (_OCC.match(x) for x in _items(readings)) if m]
        assert len(got) == len(exp["occupation"]), (moon, label, readings)
        for m, (key, name, house, wins) in zip(got, exp["occupation"]):
            assert (m.group(1), int(m.group(2))) == (name, house), (moon, label, m.group(0))
            assert _same(_when_windows(m.group(3)), _dated(wins)), (moon, label, m.group(3), wins)
            # the whole approved sentence, tail and all, is in the paragraph exactly as typed
            sentence = _occupation_text(name, key, house, m.group(3), E1[(key, house)][0])
            assert sentence in readings, (moon, label, sentence)
            assert m.group(0) == sentence.replace(f" {TAIL}.", ""), (moon, label, m.group(0))
            seen[(key, house)] = seen.get((key, house), 0) + 1
        for key, _, house, _ in exp["occupation"]:
            want_count[(key, house)] = want_count.get((key, house), 0) + 1
    assert seen == want_count and set(seen) == set(E1), sorted(set(E1) ^ set(seen))
    assert all(n >= 2 for n in seen.values()), seen    # ruling D1: all 27 cells occur at least twice


def test_every_aspect_sentence_targets_come_from_the_typed_table(client):
    pairs = set()
    for moon, label, houses, readings, _, exp in _every_block(client):
        items = _items(readings)
        got = {}
        for x in items:
            m = _ASP.match(x)
            if m:
                assert m.group(1) not in got, (moon, label, "two aspect sentences for one planet")
                got[m.group(1)] = m
        assert list(got) == list(exp["aspects"]), (moon, label, list(got), list(exp["aspects"]))
        for planet, m in got.items():
            body, clause = m.group(2), m.group(3)
            targets = {}
            for part in re.split(r", and (?=the \d+\w\w house)", body):
                t = _TARGET.match(part)
                assert t, (moon, label, part)
                targets[int(t.group(1))] = (t.group(2), _when_windows(t.group(3)))
            want = exp["aspects"][planet]
            assert list(targets) == list(want) == sorted(want), (moon, label, planet, list(targets), list(want))
            for t, wins in want.items():
                assert targets[t][0] == GLOSS[t], (moon, label, t, targets[t][0])
                assert _same(targets[t][1], _dated(wins)), (moon, label, planet, t, targets[t][1], wins)
                pairs.add((planet, t))
            many = len(want) > 1
            base = ASPECT_CLAUSE[planet][1 if many else 0]
            addons = [(t, ADDON[planet][t]) for t in want if t in ADDON[planet]]
            if not addons:
                assert clause == base, (moon, label, clause)
            elif many:
                said = " and ".join(f"{x} (the {_ord(t)} house)" for t, x in addons)
                assert clause == f"{base}, and {planet} also stands for {said}", (moon, label, clause)
            else:
                assert clause == f"{base}, and {planet} also stands for {addons[0][1]}", (moon, label, clause)
            # E2: an aspect sentence carries no verdict, no result noun and no date but its windows
            for banned in ("favourable", "protect", "soften", "blessing", "strongest", "almost always", "relief", "will"):
                assert banned not in m.group(0), (moon, label, banned)
            # the aspected house's own result is not used: no occupation clause appears in an aspect sentence
            for clause_text, _, _ in E1.values():
                assert clause_text not in m.group(0), (moon, label, clause_text)
    assert len(pairs) == 18, sorted(pairs)    # ruling D1: all 18 aspect pairs occur
    assert {t for _, t in pairs} == {1, 2, 4, 5, 6, 7, 9, 10, 11}


def test_the_19_empty_blocks_are_filled_by_aspect_only_and_zero_use_the_fallback(client):
    none_occupied = set()
    for moon, label, houses, readings, _, exp in _every_block(client):
        assert readings.strip(), (moon, label)
        for marker in FALLBACK_MARKERS:
            assert marker not in readings, (moon, label, marker)
        if not exp["occupation"]:
            none_occupied.add((label, moon))
            items = _items(readings)
            assert exp["aspects"] and _ASP.match(items[0]), (moon, label, readings)
            assert not any(_OCC.match(x) for x in items), (moon, label)
    assert none_occupied == NO_OCCUPATION and len(none_occupied) == 19
    assert sum(1 for _ in _every_block(client)) == 72


def test_s_rest_is_on_exactly_the_eight_blocks_where_no_item_lasts_all_year(client):
    on_page = set()
    for moon, label, houses, readings, _, exp in _every_block(client):
        n_items = len(exp["occupation"]) + len(exp["aspects"])
        wins = [w for _, _, _, ws in exp["occupation"] for w in ws] + [w for t in exp["aspects"].values()
                                                                        for ws in t.values() for w in ws]
        has = S_REST in readings
        assert readings.count(S_REST) <= 1
        assert has == (n_items == 1), (moon, label, n_items)
        if has:
            on_page.add((moon, label))
            # true by recomputation: nothing lasts all year, so "at other times" there is a time with nothing
            assert not _year_covered(wins), (moon, label)
            assert all(w != (None, None) for w in wins), (moon, label)
    assert on_page == S_REST_BLOCKS and len(on_page) == 8


def test_overlays_only_where_their_condition_holds_and_every_block_has_two_to_four_sentences(client):
    printed, capped = 0, []
    for moon, label, houses, readings, _, exp in _every_block(client):
        items = _items(readings)
        assert 2 <= len(items) <= CAP, (moon, label, len(items), readings)
        n_core = len(exp["occupation"]) + len(exp["aspects"])
        want = _overlay(moon, label, exp)
        present = [o for o in (E3_J_IN_7, E3_J_LOOKS_7, E3_S_IN_7, E4_S_IN_1) if o in items]
        if want and n_core + 1 <= CAP:
            assert present == [want], (moon, label, present, want)
            printed += 1
        else:
            # no condition, or the cap: an overlay replaces nothing and never makes a fifth sentence
            assert present == [], (moon, label, present)
            if want:
                capped.append((moon, label))
    assert capped == [("Aries", "Health")], capped
    assert printed == 11, printed   # Marriage: 7 Jupiter-gaze + 3 Jupiter-in-7th; Health: Pisces (Aries is capped)


def _fav_count(moon: str, probe: tuple) -> int:
    o = _oracle(moon)
    day = datetime.date(*probe)
    out = 0
    for planet in ("Saturn", "Jupiter"):
        house = [h for s, h in o[planet] if s is None or s <= day][-1]
        out += house in FAV[planet]
    rahu, ketu = o["nodes"]
    return out + (rahu in FAV["nodes"]) + (ketu in FAV["nodes"])


def test_summary_has_four_sentences_with_counts_from_the_tables(client):
    secs = _sections(client)
    for i, moon in enumerate(ZODIAC):
        assert tuple(_fav_count(moon, p) for p in PROBES) == F2[moon], (moon, "F2 differs from the ephemeris")
        o = _oracle(moon)
        k0, k5 = F2[moon][0], F2[moon][-1]
        s1 = (f"Of Saturn, Jupiter, Rahu and Ketu, {WORDS[k0]} {'is in a house' if k0 == 1 else 'are in houses'} the "
              f"classical table counts as favourable from your Moon sign when 2027 begins, and {WORDS[k5]} when it ends; "
              f"this counts the table's verdicts and is not a score.")
        jup = o["Jupiter"]
        assert jup[0][0] is None and all(abs((st - datetime.date.fromisoformat(d)).days) <= 1 for (st, _), d in zip(
            jup[1:], ("2027-01-25", "2027-06-26", "2027-11-26"))), jup
        h = [x for _, x in jup]
        moves = (f"moves from the {_ord(h[0])} house to the {_ord(h[1])} on 25 January, to the {_ord(h[2])} on 26 June and "
                 f"to the {_ord(h[3])} on 26 November")
        verdicts = ["favourable" if x in FAV["Jupiter"] else "unfavourable" for x in h]
        changes = [(a, b, d) for a, b, d in zip(verdicts, verdicts[1:], ("25 January", "26 June", "26 November")) if a != b]
        if changes:
            parts = [f"from {a} to {b} on {d}" for a, b, d in changes]
            tail = "; the table's count of it changes " + (", ".join(parts[:-1]) + " and " + parts[-1] if len(parts) > 1 else parts[0]) + "."
        else:
            tail = f"; the table's count of it stays {verdicts[0]}."
        s2 = (f"Counted from your Moon sign, Jupiter, which the classical texts read for the year's influence, {moves}{tail}")
        first = re.match(r"^(.*?\.)(?: Saturn is \d|$)", secs[moon]["p1"]).group(1)
        s3 = first + (f" {SADE_SATI_MIND}" if moon in SADE_SATI_SIGNS else "")
        assert (moon in SADE_SATI_SIGNS) == any(x in (12, 1, 2) for _, x in o["Saturn"]), moon
        rahu_house, ketu_house = ((9 - i) % 12) + 1, ((3 - i) % 12) + 1      # Rahu in Capricorn (index 9), Ketu in Cancer (3)
        assert o["nodes"] == (rahu_house, ketu_house), moon
        s4 = (f"The turning points are {TURNING}, when Jupiter or Saturn changes house; Rahu is in the {_ord(rahu_house)} "
              f"house from your Moon sign and Ketu in the {_ord(ketu_house)} all year.")
        assert secs[moon]["summary_h4"] == f"Your 2027 as {'an' if moon[0] in 'AEIOU' else 'a'} {moon} Moon", moon
        assert secs[moon]["summary"] == " ".join([s1, s2, s3, s4]), (moon, secs[moon]["summary"])
        assert "forecast" not in secs[moon]["summary_h4"].lower()
    assert sum(1 for m in ZODIAC if m in SADE_SATI_SIGNS) == 4


def test_source_fold_quotes_are_raman_and_the_rule_line_is_verbatim(client):
    ref = REF.read_text(encoding="utf-8")
    quote = re.search(r'\*"(A planet occupying or aspecting a rasi in transit influences .*?)"\*', ref).group(1)
    assert quote.startswith(RULE_SENTENCE), quote
    rule_line = f"A second classical text's rule for transits: \"{RULE_SENTENCE}\""
    n_rule = 0
    for moon, label, houses, readings, details, exp in _every_block(client):
        assert details.startswith('<details class="mb-2">\n<summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">'
                                  'Source</summary>\n') and details.endswith("</details>"), (moon, label)
        assert "open" not in details.split(">")[0]
        paras = [_plain(p) for p in re.findall(r"<p>(.*?)</p>", details, re.S)]
        has_rule = rule_line in paras
        items = _items(readings)
        wants_rule = any(_ASP.match(x) for x in items) or any(x in (E3_J_IN_7, E3_J_LOOKS_7, E3_S_IN_7, E4_S_IN_1)
                                                               for x in items)
        assert has_rule == wants_rule and paras.count(rule_line) <= 1, (moon, label)
        n_rule += has_rule
        frames = [p for p in paras if p != rule_line]
        want = [(key, house) for key, _, house, _ in exp["occupation"]]
        # one frame per (list, house) placed: Saturn in the 10th for two windows is ONE frame
        assert len(frames) == len(dict.fromkeys(want)), (moon, label, frames)
        for frame, (key, house) in zip(frames, dict.fromkeys(want)):
            assert f'"{E1[(key, house)][1]}"' in frame, (moon, label, key, house, frame)
            assert ("points both ways" in frame) == ((key, house) in MIXED), (moon, label, frame)
    assert n_rule > 0


def test_three_typed_blocks_equal_the_plain_english_text(client):
    """Aries Money (aspect only, Jupiter with two targets and add-ons), Gemini Marriage (aspect only, two planets, overlay)
    and Capricorn Marriage (two occupations and the Jupiter-in-the-7th overlay), typed letter for letter from the rulings
    and the ephemeris table, independent of every helper."""
    secs = _sections(client)
    assert secs["Aries"]["blocks"]["Money"][0] == (
        "Saturn also looks at the 2nd house from your Moon sign (wealth, family, speech) until 3 June and from 20 October: "
        "Saturn stands for discipline and delay; matters of this house can move more slowly. Jupiter also looks at the 2nd "
        "house from your Moon sign (wealth, family, speech) from 26 November, and the 11th house (income, gains) until 25 "
        "January and from 26 June to 26 November: Jupiter is the natural benefic; its influence on these houses is "
        "classically read as supportive, and Jupiter also stands for wealth and family (the 2nd house) and gains (the 11th "
        "house).")
    assert secs["Gemini"]["blocks"]["Marriage and relationships"][0] == (
        "Saturn also looks at the 7th house from your Moon sign (marriage) until 3 June and from 20 October: Saturn stands "
        "for discipline and delay; matters of this house can move more slowly. Jupiter also looks at the 7th house from "
        "your Moon sign (marriage) until 25 January and from 26 June to 26 November: Jupiter is the natural benefic; its "
        "influence on this house is classically read as supportive. Classical practice reads Jupiter's gaze on the 7th as "
        "supportive of marriage.")
    assert secs["Capricorn"]["blocks"]["Marriage and relationships"][0] == (
        "Jupiter is in the 7th house from your Moon sign from 25 January to 26 June; the classical text links that with "
        "good health and good fortune. Ketu is in the 7th house from your Moon sign all year; the classical text's single "
        "list for Rahu and Ketu links that with loss and anxiety. Classical practice counts a Jupiter transit through the "
        "7th house as one of the signs read for marriage, together with the dasha.")


def test_mixed_cells_carry_both_halves_and_the_fixed_tail_and_no_verdict_tone(client):
    n = 0
    for moon, label, houses, readings, _, exp in _every_block(client):
        for key, name, house, wins in exp["occupation"]:
            if (key, house) in MIXED:
                n += 1
                clause = E1[(key, house)][0]
                assert clause in readings and clause.endswith(TAIL), (moon, label, key, house)
                for tone in ("mostly", "on balance", "but overall", "needs care", "net ", "on the whole"):
                    assert tone not in readings, (moon, label, tone)
    assert n == 8
    # one result, one sentence, favourable cells carry no harm stem and unfavourable cells no promise stem (W5)
    for key, house in set(E1) - MIXED:
        clause = E1[(key, house)][0].lower()
        stems = HARM_STEMS if house in FAV[key] else PROMISE_STEMS
        for stem in stems:
            assert not re.search(rf"\b{stem}", clause), (key, house, stem)


def test_no_remedy_event_or_date_outside_the_five(client):
    secs = _sections(client)
    for moon, label, houses, readings, _, exp in _every_block(client):
        text = readings
        for rx in FORBIDDEN:
            assert not re.search(rx, text, re.I), (moon, label, rx)
        for word in SOURCE_WORDS:
            assert word not in text.lower(), (moon, label, word)   # softened words live only inside the Source note
        dates = set(re.findall(rf"\b\d{{1,2}} {MONTH}\b", text))
        assert dates <= FIVE_DATES, (moon, label, dates - FIVE_DATES)
        assert not re.search(r"\b20(?:2[0-9]|3[0-9])\b", text), (moon, label)
        # an event noun only inside the cell whose printed result carries it
        for noun, clause in (("accident", "sadness and accidents"), ("travel", "travel and some anxiety"),
                             ("property", "access to property")):
            for x in _items(readings):
                if noun in x:
                    assert clause in x, (moon, label, noun, x)
    for moon, sec in secs.items():
        dates = set(re.findall(rf"\b\d{{1,2}} {MONTH}\b", sec["summary"]))
        assert dates <= FIVE_DATES, (moon, dates - FIVE_DATES)
        for rx in (r"\bgems?\b", r"\bmantras?\b", r"\bremed\w*", r"\bmid-?year\b", r"\bbest\b", r"\bdangerous\b",
                   r"\byou will\b", r"\bdefinitely\b"):
            assert not re.search(rx, sec["summary"], re.I), (moon, rx)


def test_rahu_ketu_declaration_survives_and_the_page_data_is_untouched(client):
    page = _page(client, SLUG)
    text = _plain(page)
    decl = ("This page uses the classical text's single list for Rahu and Ketu together. Another text reads Ketu like "
            "Mars; the Ketu wording here follows the first text only.")
    assert text.count(decl) == 1
    assert text.count("nothing to report") == 0 and text.count("not a forecast") == 0
    # the twelve section anchors, the table and the two data paragraphs per sign are the ones the anchors test pins
    assert re.findall(r'<h3 id="([a-z]+)" class="scroll-mt-20">', page) == [z.lower() for z in ZODIAC]
    whole = client.get("/rashifal/2027").text   # the sign grid sits above <article>, which is what _page returns
    for z in ZODIAC:
        assert f'href="#{z.lower()}"' in whole
    assert page.count("<table") == 1 and page.count("<tr") >= 13
    secs = _sections(client)
    for moon in ZODIAC:
        assert secs[moon]["headings"] == [
            "Career (10th and 6th from the Moon sign)", "Money (2nd and 11th from the Moon sign)",
            "Marriage and relationships (7th from the Moon sign)", "Health (1st and 6th from the Moon sign)",
            "Family (2nd and 4th from the Moon sign)", "Luck (9th and 5th from the Moon sign)"], moon
    # the JSON-LD still parses: Article and FAQPage, and neither carries the retired phrases
    html = client.get("/rashifal/2027").text
    ld = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]
    assert {"Article", "FAQPage"} <= {d.get("@type") for d in ld}
    blob = json.dumps(ld)
    assert "nothing to report" not in blob and "not a forecast" not in blob
