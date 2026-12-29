"""#1920: /rashifal/2027/planets (the table and readings behind the stories on /rashifal/2027) states only houses, verdicts and dates that the ephemeris and the
Gochara table give.

The hub is outside every article-dates gate (`verify_learn_article_dates.py` gate 5 reads only
`gochar-*` files), so this module is the only thing standing between a typo in one of its 12 x 6
table cells and a published wrong date. It is the sibling of tests/test_gochar_2027_claims.py and
imports that module's HELPERS (never its tests), so there is one ephemeris scan and one set of
favourable houses in the repo, not two.

PROVENANCE. The table rows and the 12 sections in the template are the output of

    uv run python tests/test_rashifal_2027_claims.py

run on 2026-12-16 (swisseph 2.10.03, `chart._sid_calc_ut`, Lahiri sidereal, IST), then pasted into
`templates/rashifal_2027_planets.html`. Nothing was typed per cell. The tests below do not call the
emitter: each recomputes the house, the verdict and every change date from the ephemeris through
`_ingresses`/`_house_from` and compares them with what the PAGE says after parsing it, so a defect
in the emitter's wording or in a hand edit made later turns a test red. Three rows (Aries, Leo,
Pisces) are typed here independently, from the astro-auditor table in the #1920 ruling, so a bug
in the shared helpers cannot satisfy both the page and the oracle.

#1978 adds six life-area blocks per sign (a closed fold after each sign's two paragraphs) and a key above them. They quote
house significations and the slow planets' positions and verdicts, and write no per-area forecast. The emitter prints the
folds and the key (`<!-- SECTIONS -->` and `<!-- AREA KEY -->`, run 2026-12-20); the template's h2 and its three intro
paragraphs are typed by hand and pinned word for word below. The tests recompute every block from `_oracle`, hold the
houses, gloss words, key lines and the sign sets with nothing to report as typed copies of the astro-auditor ruling, and
re-read knowledge/houses.md to prove each gloss word is in both houses.md and Rao 7.2.

#1978 (2026-12-21) adds Raman's own per-house result under each block, one frame per (planet, house) placed there, after
the block's first paragraph. The 36 results are typed in `_RAMAN` from knowledge/vedic_reference.md section 2A-quater
(the source of record). `data/` was ABSENT, so nothing was checked against the book: a test re-reads section 2A-quater
by heading and compares it with what the PAGE prints.

What this does NOT catch: the wording tests catch the phrases they name, not every rewording; the
verdict tests read the word next to the named house, so they cannot judge whether a sentence is
wise; the source books in `data/` were not available when this was written, so the favourable
sets are checked against `knowledge/vedic_reference.md` section 2A (by the gochar test) and not
against Raman Ch. XII itself.
"""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from pathlib import Path

import swisseph as swe

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_gochar_2027_claims import (  # noqa: E402  helpers only, never test functions
    CAPRICORN, CANCER, IST, JUPITER_FAVOURABLE, PISCES, RAHU_FAVOURABLE, SATURN_FAVOURABLE, ZODIAC,
    _HARM_STEMS, _PROMISE_STEMS, _UNSOURCED_PHRASES, _article, _article_template, _house_from,
    _ingresses, _page, _registry_text, _sign, _text, _unmatched_dates, _within_a_day, _DATE_RX,
)

SLUG = "rashifal-2027"
PATH = "/rashifal/2027"            # the stories; /learn/rashifal-2027/ redirects here since 2026-12-26
DETAIL = "/rashifal/2027/planets"  # the table and the planet-by-planet readings this file checks
GOCHAR = "gochar-2027-planetary-transits"
SRC = Path(__file__).resolve().parent.parent / "src" / "astro_ai"

SANSKRIT = ["Mesha", "Vrishabha", "Mithuna", "Karka", "Simha", "Kanya", "Tula", "Vrishchika", "Dhanu",
            "Makara", "Kumbha", "Meena"]
_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
           "October", "November", "December"]
_ABBR = {m[:3]: i + 1 for i, m in enumerate(_MONTHS)}
_PHASE_BY_HOUSE = {12: "rising", 1: "peak", 2: "setting"}
_MODERN = {8: "Ashtama Shani", 4: "Kantaka Shani"}


# --------------------------------------------------------------------------- the oracle

def _ord(n: int) -> str:
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def _verdict(house: int, favourable: set[int]) -> str:
    return "favourable" if house in favourable else "unfavourable"


def _stretches(body: int, moon: str) -> list[tuple]:
    """[(start IST date or None for 1 Jan, house from `moon`)] for `body` through 2027, from the ephemeris."""
    first = _sign(swe.julday(2027, 1, 1, 0.0), body)
    out = [(None, _house_from(moon, first))]
    for when, sign in _ingresses(body, 2027, 2028):
        out.append((when.date(), _house_from(moon, sign)))
    return out


def _node_houses(moon: str) -> tuple[int, int]:
    """(Rahu house, Ketu house). The true node does not change sign in 2027 (a gochar test pins that)."""
    rahu = _sign(swe.julday(2027, 6, 1, 0.0), swe.TRUE_NODE)
    return _house_from(moon, rahu), _house_from(moon, (rahu + 6) % 12)


def _windows(stretches: list[tuple]) -> list[tuple]:
    """[(start, end)] dates for each stretch; None at the open ends."""
    starts = [s for s, _ in stretches]
    return [(starts[i], starts[i + 1] if i + 1 < len(starts) else None) for i in range(len(starts))]


def _oracle(moon: str) -> dict:
    return {"Saturn": _stretches(swe.SATURN, moon), "Jupiter": _stretches(swe.JUPITER, moon),
            "nodes": _node_houses(moon)}


def _dt(d) -> datetime:
    return datetime(d.year, d.month, d.day, tzinfo=IST)


# --------------------------------------------------------------------------- the emitter

def _abbr(d) -> str:
    return f"{d.day} {d:%b}"


def _full(d) -> str:
    return f"{d.day} {d:%B}"


def _line(house: int, favourable: set[int], start, flag: str = "") -> str:
    return (f"{_ord(house)} {_verdict(house, favourable)}" + (f" from {_abbr(start)}" if start else "")
            + (f", {flag}" if flag else ""))


def _saturn_flag(house: int) -> str:
    if house in _PHASE_BY_HOUSE:
        return f"Sade Sati {_PHASE_BY_HOUSE[house]} phase"
    if house in _MODERN:
        return f"modern usage: {_MODERN[house]}"
    return ""


def _row_html(i: int, hi_name: str) -> str:
    moon = ZODIAC[i]
    o = _oracle(moon)
    sat = "<br>".join(_line(h, SATURN_FAVOURABLE, s, _saturn_flag(h)) for s, h in o["Saturn"])
    jup = "<br>".join(_line(h, JUPITER_FAVOURABLE, s) for s, h in o["Jupiter"])
    rahu, ketu = o["nodes"]
    nodes = "<br>".join((f"Rahu {_ord(rahu)} {_verdict(rahu, RAHU_FAVOURABLE)}",
                         f"Ketu {_ord(ketu)} {_verdict(ketu, RAHU_FAVOURABLE)}"))
    return (f'      <tr class="border-t border-bhagya-line align-top">\n'
            f'        <th scope="row" class="py-2 pr-3 text-left font-semibold text-bhagya-ink whitespace-nowrap">'
            f'{moon}<br><span class="text-xs font-normal text-bhagya-muted">{SANSKRIT[i]} · {hi_name}</span></th>\n'
            f'        <td class="py-2 pr-3">{sat}</td>\n'
            f'        <td class="py-2 pr-3">{jup}</td>\n'
            f'        <td class="py-2">{nodes}</td>\n'
            f'      </tr>')


def _join(parts: list[str]) -> str:
    if len(parts) <= 2:
        return " and ".join(parts)
    return ", ".join(parts[:-1]) + ", and " + parts[-1]


def _when(wins: list[tuple]) -> str:
    out = []
    for start, end in wins:
        if start is None and end is None:
            out.append("all year")
        elif start is None:
            out.append(f"until {_full(end)}")
        elif end is None:
            out.append(f"from {_full(start)}")
        else:
            out.append(f"from {_full(start)} to {_full(end)}")
    return " and ".join(out)


def _groups(stretches: list[tuple], only: set[int] | None = None) -> dict[int, list[tuple]]:
    """house -> its windows, in order of first appearance; `only` keeps just those houses (the life-area blocks)."""
    groups: dict[int, list[tuple]] = {}
    for win, (_, house) in zip(_windows(stretches), stretches):
        if only is None or house in only:
            groups.setdefault(house, []).append(win)
    return groups


def _verdict_sentence(planet: str, stretches: list[tuple], favourable: set[int], lead: str,
                      only: set[int] | None = None) -> str:
    clauses = [f"{_verdict(h, favourable)} in the {_ord(h)} house ({_when(w)})"
               for h, w in _groups(stretches, only).items()]
    return f"{lead} counts {planet} as {_join(clauses)}."


def _sade_sati_sentence(moon: str, stretches: list[tuple]) -> str:
    parts = []
    for (start, end), (_, house) in zip(_windows(stretches), stretches):
        label = (f"in the {_PHASE_BY_HOUSE[house]} phase of Sade Sati" if house in _PHASE_BY_HOUSE
                 else "outside Sade Sati")
        parts.append(f"{label} {_when([(start, end)])}")
    if all(h not in _PHASE_BY_HOUSE for _, h in stretches):
        return (f"Sade Sati does not apply to {moon} Moons in 2027: Saturn is never in the 12th, 1st or 2nd "
                f"house from the Moon sign.")
    return f"For {moon} Moons, Saturn is {_join(parts)}."


def _modern_sentence(stretches: list[tuple]) -> str:
    for house, name in _MODERN.items():
        wins = [w for w, (_, h) in zip(_windows(stretches), stretches) if h == house]
        if wins:
            return (f" Saturn is {_ord(house)} from the Moon sign {_when(wins)}; modern usage calls that "
                    f"{name}, which is not a classical term.")
    return ""


# #1978: six life areas per sign. Houses are the astro-auditor's ruling (counted from the Moon sign; the 8th and 12th
# are left out of Money on purpose, the 5th and 11th out of Marriage). Gloss words are only those that are in BOTH
# knowledge/houses.md's section for the house and Rao 7.2's row for it; a test re-reads both files to prove it.
_AREAS = (("Career", (10, 6)), ("Money", (2, 11)), ("Marriage and partnerships", (7,)), ("Health", (1, 6)),
          ("Family", (2, 4)), ("Luck", (9, 5)))
_AREA_GLOSS = {
    "Career": {10: ("profession", "career", "karma"), 6: ("service",)},
    "Money": {2: ("wealth",), 11: ("income", "gains")},
    "Marriage and partnerships": {7: ("marriage",)},
    "Health": {1: ("body",), 6: ("health",)},
    "Family": {2: ("family", "speech"), 4: ("mother",)},
    "Luck": {9: ("fortune",), 5: ("purva punya",)},
}
_NUMBER_WORDS = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"]


def _planets(o: dict) -> list[tuple]:
    """(name, stretches, favourable set) in the order the page always uses; the nodes are one stretch all year."""
    rahu, ketu = o["nodes"]
    return [("Saturn", o["Saturn"], SATURN_FAVOURABLE), ("Jupiter", o["Jupiter"], JUPITER_FAVOURABLE),
            ("Rahu", [(None, rahu)], RAHU_FAVOURABLE), ("Ketu", [(None, ketu)], RAHU_FAVOURABLE)]


def _names(names: list[str]) -> str:
    return " and ".join([", ".join(names[:-1]), names[-1]]) if len(names) > 1 else names[0]


# #2073: the heading says "relationships" (the 7th row of vedic_reference.md 5A.2: "Spouse, marital bliss, relationships");
# the internal label stays "Marriage and partnerships" because the Hindi test imports `_AREAS` by that label.
_DISPLAY = {"Marriage and partnerships": "Marriage and relationships"}


def _area_heading(label: str, houses: tuple) -> str:
    return f"{_DISPLAY.get(label, label)} ({' and '.join(_ord(h) for h in houses)} from the Moon sign)"


def _area_paragraph(moon: str, o: dict, houses: tuple) -> str:
    only = set(houses)
    present = [(n, st, fav, _groups(st, only)) for n, st, fav in _planets(o) if _groups(st, only)]
    absent = [n for n, st, _ in _planets(o) if not _groups(st, only)]
    where = " or ".join(_ord(h) for h in houses)
    if not present:
        return (f"For {moon} Moons, none of Saturn, Jupiter, Rahu or Ketu is in the {where} house"
                f"{' from the Moon sign' if len(houses) > 1 else ''} in 2027, so there is nothing to report "
                f"for it. This page tracks only these four planets.")
    placed = []
    for n, _, _, groups in present:
        clauses = _join([f"the {_ord(h)} house {_when(w)}" for h, w in groups.items()])
        placed.append((f"For {moon} Moons, " if not placed else "") + f"{n} is in {clauses}.")
    if absent:
        verb = "is" if len(absent) == 1 else "are"
        where_not = (f"in neither the {_ord(houses[0])} nor the {_ord(houses[1])}" if len(houses) > 1
                     else f"not in the {_ord(houses[0])} house")
        placed.append(f"{_names(absent)} {verb} {where_not} in 2027.")
    rated = [_verdict_sentence(n, st, fav, "The classical Gochara table" if k == 0 else "The same table", only)
             for k, (n, st, fav, _) in enumerate(present)]
    return " ".join(placed + rated)


# #1978 (2026-12-21): Raman's own per-house result for each planet, copied from knowledge/vedic_reference.md section
# 2A-quater (the source of record; pp. 98-100 of the book, `-raw` extraction). Typed here, punctuation as printed, with
# J-12 read as "affliction" per that section's OCR repairs. `data/` is ABSENT on the loop's runners, so nothing here was
# checked against the book itself: a test re-reads section 2A-quater by heading and compares. The three lists are
# Jupiter, Saturn and ONE list for Rahu and Ketu together (Raman prints no separate Ketu results).
_RAMAN = {
    "Jupiter": {1: "Travelling and fear, rewards", 2: "profits and gain of money", 3: "obstacles, ill-health",
                4: "loss of money and expenses", 5: "happiness, birth of children and pleasure",
                6: "grief and misery", 7: "good health and fortune", 8: "danger and dissatisfaction",
                9: "access to wealth and risk of losing position and reputation",
                10: "separation, loss of health and wealth", 11: "profit and success in undertakings",
                12: "affliction and unexpected troubles and mental worry"},
    "Saturn": {1: "Danger and loss of money", 2: "sorrow and accidents", 3: "gain and prosperity",
               4: "expenses, sickness and worry", 5: "grief and trouble", 6: "happiness and access to property",
               7: "mental and physical affliction and great suffering", 8: "fear, bad reputation and worry",
               9: "loss of money, ill-health and misfortune", 10: "loss of wealth", 11: "cruelty and access to money",
               12: "danger, worry and financial strain"},
    "nodes": {1: "Sickness and fear", 2: "loss of wealth, quarrelling and misunderstandings", 3: "happiness and good finances",
              4: "sickness, danger and sorrow", 5: "financial loss and worry", 6: "pleasure and happiness",
              7: "loss and fear", 8: "danger to life", 9: "quarrelling, mental worry and loss", 10: "enmity",
              11: "happiness and acquisition of money", 12: "expenses and danger"},
}
# The three rows where section 2A-quater says the printed result and the table's verdict disagree (notes J-1, J-9, S-11).
_RAMAN_MIXED = {("Jupiter", 1), ("Jupiter", 9), ("Saturn", 11)}
_RAMAN_TAIL = "It gives one result for the whole house, not one per area."


def _house_gloss(house: int) -> str:
    """One frame serves every area that reads this house, so its gloss is the ordered union of those areas' words
    (house 2: wealth under Money, then family and speech under Family). No second gloss table."""
    words: list[str] = []
    for label, _ in _AREAS:
        words += [w for w in _AREA_GLOSS[label].get(house, ()) if w not in words]
    return ", ".join(words)


def _raman_frame(planet: str, house: int) -> str:
    """`planet` is Saturn, Jupiter or "nodes". Never names which node, and never adds a reading: the quote is Raman's."""
    quote, gloss = _RAMAN[planet][house], _house_gloss(house)
    if planet == "nodes":
        frame = f'The classical text\'s single list for Rahu and Ketu gives, for the {_ord(house)} house ({gloss}), "{quote}". {_RAMAN_TAIL}'
    else:
        frame = f'The classical text\'s result for {planet} in the {_ord(house)} house ({gloss}) is "{quote}". {_RAMAN_TAIL}'
    if (planet, house) in _RAMAN_MIXED:
        fav = {"Saturn": SATURN_FAVOURABLE, "Jupiter": JUPITER_FAVOURABLE}[planet]
        frame += (f" The classical Gochara table counts this position as {_verdict(house, fav)}, but the result the "
                  f"same text prints for it points both ways; this page does not reconcile the two.")
    return f"<p>{frame}</p>"


def _raman_frames(o: dict, houses: tuple) -> list[str]:
    """One frame per (planet, house) placed in the area's houses, in the page's planet order. Saturn in the 10th for
    two windows is ONE frame. Under every area that reads the house: nothing is filtered to a 'relevant' area."""
    only, out, nodes = set(houses), [], 0
    for name, stretches, _ in _planets(o):
        for house in _groups(stretches, only):
            nodes += name in ("Rahu", "Ketu")
            out.append(_raman_frame("nodes" if name in ("Rahu", "Ketu") else name, house))
    assert nodes <= 1, "both nodes in one block: the frame would have to say which is which"
    return out


# #2073: plain life-area readings. Every sentence below is one of the astro-auditor's pre-approved forms (/tmp/2073-auditor-
# ruling.md sections E1-E4, F3, A4), typed here and filled only with houses and windows from `_oracle`. The 27 occupation
# clauses are Raman's per-house result (the `_RAMAN` strings above) put through the ruling's closed softening map and
# nothing else. `data/` was ABSENT: the clauses are CORRECT as held in knowledge/vedic_reference.md section 2A-quater and
# UNVERIFIED against the book. The three mixed cells (Jupiter 1, Jupiter 9, Saturn 11) carry both halves and the fixed tail.
_MIXED_TAIL = "The text points both ways for this position"
_E1 = {
    ("Jupiter", 1): f"travel and some anxiety, and also rewards. {_MIXED_TAIL}",
    ("Jupiter", 2): "profit and gains in money",
    ("Jupiter", 4): "money going out, through loss and expenses",
    ("Jupiter", 5): "happiness, the birth of children and pleasure",
    ("Jupiter", 6): "sadness and unhappiness",
    ("Jupiter", 7): "good health and good fortune",
    ("Jupiter", 9): f"access to wealth, and also a risk of losing position and reputation. {_MIXED_TAIL}",
    ("Jupiter", 10): "separation, and some loss of health and wealth",
    ("Jupiter", 11): "profit and success in what you take on",
    ("Saturn", 1): "risk and some loss of money",
    ("Saturn", 2): "sadness and accidents",
    ("Saturn", 4): "expenses, some sickness and worry",
    ("Saturn", 5): "sadness and some trouble",
    ("Saturn", 6): "happiness and access to property",
    ("Saturn", 7): "strain on mind and body, and considerable hardship",
    ("Saturn", 9): "loss of money, ill-health and misfortune",
    ("Saturn", 10): "loss of wealth",
    ("Saturn", 11): f"harshness, and also access to money. {_MIXED_TAIL}",
    ("nodes", 1): "ill-health and anxiety",
    ("nodes", 2): "loss of wealth, arguments and misunderstandings",
    ("nodes", 4): "sickness, risk and sadness",
    ("nodes", 5): "financial loss and worry",
    ("nodes", 6): "pleasure and happiness",
    ("nodes", 7): "loss and anxiety",
    ("nodes", 9): "arguments, mental worry and loss",
    ("nodes", 10): "ill-will with others",
    ("nodes", 11): "happiness and gaining money",
}
# Saturn aspects its 3rd, 7th and 10th and Jupiter its 5th, 7th and 9th (aspects.md), counting its own house as the 1st,
# so the offsets are one less. Rahu and Ketu are left out: their only aspect, the 7th, lands on the other node's house,
# which that node already occupies (ruling A2b). The corpus line aspects.md L128-130 (Saturn in the 12th) is WRONG
# (it gives the 2nd, 6th and 9th) and is not used.
_ASPECT_OFFSETS = {"Saturn": (2, 6, 9), "Jupiter": (4, 6, 8)}
_E2_CLAUSE = {  # (one house, several houses)
    "Jupiter": ("Jupiter is the natural benefic; its influence on this house is classically read as supportive",
                "Jupiter is the natural benefic; its influence on these houses is classically read as supportive"),
    "Saturn": ("Saturn stands for discipline and delay; matters of this house can move more slowly",
               "Saturn stands for discipline and delay; matters of these houses can move more slowly"),
}
# Ruling A3: the one-clause karaka add-on, only where the aspecting planet is a sourced karaka of the aspected house.
_E2_ADDON = {"Jupiter": {2: "wealth and family", 5: "children", 9: "fortune", 11: "gains"}, "Saturn": {6: "service"}}
_E3_JUPITER_IN_7 = ("Classical practice counts a Jupiter transit through the 7th house as one of the signs read for "
                    "marriage, together with the dasha.")
_E3_JUPITER_LOOKS_AT_7 = "Classical practice reads Jupiter's gaze on the 7th as supportive of marriage."
_E3_SATURN_IN_7 = ("A second classical text reads Saturn in the 7th as a time that may put strain on a relationship or "
                   "marriage.")
_E4_SATURN_IN_1 = "A second classical text adds that Saturn over the Moon sign may create frustration and low spirits."
# #2073 (Hindi slice): the overlays are keyed by id so the Hindi emitter can render the SAME choice of overlay through its
# own table; the English text is unchanged and `_block` below is the English renderer over `_block_items`.
_OVERLAY_TEXT = {"E3_JUPITER_IN_7": _E3_JUPITER_IN_7, "E3_JUPITER_LOOKS_AT_7": _E3_JUPITER_LOOKS_AT_7,
                 "E3_SATURN_IN_7": _E3_SATURN_IN_7, "E4_SATURN_IN_1": _E4_SATURN_IN_1}
_S_REST = "At other times of the year none of Saturn, Jupiter, Rahu or Ketu is in or looks at these houses."
_FALLBACK = ("None of Saturn, Jupiter, Rahu or Ketu is in or looks at these houses in 2027. The natal chart is the main "
             "thing; transits show when it plays out.")
# vedic_reference.md section 25.3 (Rao), the first sentence of the master transit rule, as that file holds it.
_TRANSIT_RULE = ("A planet occupying or aspecting a rasi in transit influences the matters signified by the houses and "
                 "planets stationed in that rasi in the natal chart.")
_RULE_LINE = f"A second classical text's rule for transits: \"{_TRANSIT_RULE}\""
_MAX_SENTENCES = 4


def _occupation_sentence(key: str, house: int, when: str, node: str = "") -> str:
    clause = _E1[(key, house)]
    if key == "nodes":
        return (f"{node} is in the {_ord(house)} house from your Moon sign all year; the classical text's single list "
                f"for Rahu and Ketu links that with {clause}.")
    return f"{key} is in the {_ord(house)} house from your Moon sign {when}; the classical text links that with {clause}."


def _aspect_targets(planet: str, house: int) -> list[int]:
    return sorted(((house - 1 + k) % 12) + 1 for k in _ASPECT_OFFSETS[planet])


def _aspect_windows(planet: str, stretches: list[tuple], only: set[int]) -> dict[int, list[tuple]]:
    """target house (inside the area) -> windows in which `planet` looks at it, from the aspecting house's window."""
    out: dict[int, list[tuple]] = {}
    last: dict[int, int] = {}
    for idx, (win, (_, house)) in enumerate(zip(_windows(stretches), stretches)):
        for t in _aspect_targets(planet, house):
            if t in only:
                # Two consecutive stretches hitting one target would need a merged window; the offset sets make that
                # impossible (shifted by one house they are disjoint), and this proves it on the data.
                assert last.get(t) != idx - 1, ("adjacent windows on one target", planet, t)
                last[t] = idx
                out.setdefault(t, []).append(win)
    return dict(sorted(out.items()))


def _aspect_sentence(planet: str, targets: dict[int, list[tuple]]) -> str:
    parts = [f"the {_ord(t)} house" + (" from your Moon sign" if k == 0 else "") + f" ({_house_gloss(t)}) {_when(w)}"
             for k, (t, w) in enumerate(targets.items())]
    many = len(targets) > 1
    addons = [(t, _E2_ADDON[planet][t]) for t in targets if t in _E2_ADDON[planet]]
    clause = _E2_CLAUSE[planet][1 if many else 0]
    if addons:
        stood = (" and ".join(f"{x} (the {_ord(t)} house)" for t, x in addons) if many else addons[0][1])
        clause += f", and {planet} also stands for {stood}"
    # A colon, not a full stop, between the two halves: the ruling's frame has ". " there, which would print two
    # sentences per aspect and push most blocks past the four the issue allows.
    return f"{planet} also looks at {', and '.join(parts)}: {clause}."


def _covers_year(windows: list[tuple]) -> bool:
    """True when the union of the windows is the whole of 2027 (open ends are the year's bounds)."""
    days = set()
    for start, end in windows:
        lo = start.timetuple().tm_yday if start else 1
        hi = end.timetuple().tm_yday - 1 if end else 365
        days.update(range(lo, hi + 1))
    return len(days) == 365


def _n_sentences(sentences: list[str]) -> int:
    """The ruling's count: one per occupation or aspect item, one per overlay. The fixed mixed-cell tail ("The text
    points both ways for this position.") belongs to its own occupation sentence, so it is not counted twice."""
    return len(sentences)


def _block_items(moon: str, o: dict, label: str, houses: tuple, omitted: list | None = None) -> dict:
    """The choice of one (sign, area), with no wording: `items` is ("occ", key, house, windows, node) per occupation in
    planet order, ("asp", planet, {target: windows}) per aspecting planet, then ("overlay", id) and ("rest",) when they
    apply. The overlay priority, the four-sentence cap and the rest rule live here once, for the English renderer
    (`_block`) and the Hindi one (tests/test_rashifal_2027_hi_claims.py)."""
    only = set(houses)
    items: list[tuple] = []
    windows: list[tuple] = []
    for name, stretches, _ in _planets(o):
        for house, wins in _groups(stretches, only).items():
            key = "nodes" if name in ("Rahu", "Ketu") else name
            items.append(("occ", key, house, wins, name))
            windows += wins
    aspect_items = 0
    for planet in ("Saturn", "Jupiter"):
        targets = _aspect_windows(planet, o[planet], only)
        if targets:
            items.append(("asp", planet, targets))
            aspect_items += 1
            windows += [w for ws in targets.values() for w in ws]
    n_items = len(items)
    # An overlay is a second classical text's reading of a position the block already names; it never replaces a sentence.
    jup, sat = o["Jupiter"], o["Saturn"]
    overlay = ""
    if label == "Marriage and partnerships":
        if any(h == 7 for _, h in jup):
            overlay = "E3_JUPITER_IN_7"
        elif 7 in _aspect_windows("Jupiter", jup, {7}):
            overlay = "E3_JUPITER_LOOKS_AT_7"
        elif any(h == 7 for _, h in sat):
            overlay = "E3_SATURN_IN_7"
        # A block that fits two overlay conditions keeps the first; the others are listed so the PR can say so.
        extra = [t for t, c in (("Jupiter in 7th", any(h == 7 for _, h in jup)),
                                ("Jupiter looks at 7th", 7 in _aspect_windows("Jupiter", jup, {7})),
                                ("Saturn in 7th", any(h == 7 for _, h in sat))) if c]
        if len(extra) > 1 and omitted is not None:
            omitted.append((moon, label, f"second overlay not printed: {extra}"))
    elif label == "Health" and any(h == 1 for _, h in sat):
        overlay = "E4_SATURN_IN_1"
    if overlay:
        if _n_sentences(items + [("overlay", overlay)]) > _MAX_SENTENCES:
            if omitted is not None:
                omitted.append((moon, label, _OVERLAY_TEXT[overlay]))
            overlay = ""
        else:
            items.append(("overlay", overlay))
    rest = False
    if n_items < 2 and n_items:
        # "At other times" is only true while no item lasts the whole year, so prove it from the windows.
        assert not _covers_year(windows) and all(w != (None, None) for w in windows), (moon, label)
        items.append(("rest",))
        rest = True
    if not items:
        # Never reached on the 2027 data (0 of 72, ruling D1); a future year that reaches it fails loudly here.
        raise AssertionError(f"{moon} {label}: no reading, would fall back to: {_FALLBACK}")
    assert _n_sentences(items) <= _MAX_SENTENCES, (moon, label, items)
    return {"items": items, "rule": bool(aspect_items or overlay), "rest": rest, "aspects": aspect_items,
            "overlay": overlay}


def _render_item(item: tuple) -> str:
    kind = item[0]
    if kind == "occ":
        return _occupation_sentence(item[1], item[2], _when(item[3]), item[4])
    if kind == "asp":
        return _aspect_sentence(item[1], item[2])
    if kind == "overlay":
        return _OVERLAY_TEXT[item[1]]
    return _S_REST


def _block(moon: str, o: dict, label: str, houses: tuple, omitted: list | None = None) -> dict:
    """The readings of one (sign, area): the sentences, and whether any needs the transit-rule line in its Source."""
    b = _block_items(moon, o, label, houses, omitted)
    return {"sentences": [_render_item(i) for i in b["items"]], "rule": b["rule"], "rest": b["rest"],
            "aspects": b["aspects"], "overlay": _OVERLAY_TEXT[b["overlay"]] if b["overlay"] else ""}


def _source_fold(o: dict, houses: tuple, rule: bool) -> str:
    inner = list(_raman_frames(o, houses))
    if rule:
        inner.append(f"<p>{_RULE_LINE}</p>")
    return "\n".join(['<details class="mb-2">',
                      '<summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">Source</summary>',
                      *inner, "</details>"])


def _area_block(moon: str, o: dict, label: str, houses: tuple, omitted: list | None = None) -> str:
    b = _block(moon, o, label, houses, omitted)
    return "\n".join([f'<h4 class="font-semibold text-bhagya-ink mt-4 mb-1">{_area_heading(label, houses)}</h4>',
                      f"<p>{' '.join(b['sentences'])}</p>", _source_fold(o, houses, b["rule"])])


def _favourable_count(o: dict, last: bool) -> int:
    """How many of Saturn, Jupiter, Rahu and Ketu the table counts favourable at 1 January (or after 26 November)."""
    idx = -1 if last else 0
    rahu, ketu = o["nodes"]
    return ((o["Saturn"][idx][1] in SATURN_FAVOURABLE) + (o["Jupiter"][idx][1] in JUPITER_FAVOURABLE)
            + (rahu in RAHU_FAVOURABLE) + (ketu in RAHU_FAVOURABLE))


def _count_phrase(k: int) -> str:
    return "none" if k == 0 else _NUMBER_WORDS[k]


_SADE_SATI_MIND = " Sade Sati may weigh on the mind; the Moon stands for the mind."


def _summary_facts(moon: str, o: dict) -> dict:
    """What the four summary sentences say, with no wording: the two favourable counts, Jupiter's four stretches and the
    verdict changes between them as (start, from, to), Saturn's stretches, and the nodes' houses. Shared by the English
    `_summary_parts` and the Hindi summary."""
    jup = o["Jupiter"]
    assert len(jup) == 4, "the Jupiter sentence is written for three moves"
    changes = [(jup[k][0], _verdict(jup[k - 1][1], JUPITER_FAVOURABLE), _verdict(jup[k][1], JUPITER_FAVOURABLE))
               for k in range(1, 4) if _verdict(jup[k - 1][1], JUPITER_FAVOURABLE) != _verdict(jup[k][1], JUPITER_FAVOURABLE)]
    dates = sorted({s for body in ("Saturn", "Jupiter") for s, _ in o[body] if s})
    assert [f"{d.day} {d:%B}" for d in dates] == ["25 January", "3 June", "26 June", "20 October", "26 November"], dates
    rahu, ketu = o["nodes"]
    return {"k0": _favourable_count(o, False), "k5": _favourable_count(o, True), "jup": jup, "changes": changes,
            "saturn": o["Saturn"], "sade_sati": any(h in _PHASE_BY_HOUSE for _, h in o["Saturn"]),
            "rahu": rahu, "ketu": ketu}


def _summary_parts(moon: str, o: dict) -> list[str]:
    """The four F3 sentences. S3 is the existing Sade Sati sentence unchanged, plus one fixed sentence on four signs."""
    f = _summary_facts(moon, o)
    k0, k5, jup, changes = f["k0"], f["k5"], f["jup"], f["changes"]
    verb = "is in a house" if k0 == 1 else "are in houses"
    s1 = (f"Of Saturn, Jupiter, Rahu and Ketu, {_count_phrase(k0)} {verb} the classical table counts as favourable from "
          f"your Moon sign when 2027 begins, and {_count_phrase(k5)} when it ends; this counts the table's verdicts "
          f"and is not a score.")
    where = (f"from the {_ord(jup[0][1])} house to the {_ord(jup[1][1])} on {_full(jup[1][0])}, to the "
             f"{_ord(jup[2][1])} on {_full(jup[2][0])} and to the {_ord(jup[3][1])} on {_full(jup[3][0])}")
    if changes:
        count = ", ".join(f"from {a} to {b} on {_full(d)}" for d, a, b in changes[:-1])
        last = f"from {changes[-1][1]} to {changes[-1][2]} on {_full(changes[-1][0])}"
        count = f"{count} and {last}" if count else last
        tail = f"; the table's count of it changes {count}."
    else:
        tail = f"; the table's count of it stays {_verdict(jup[0][1], JUPITER_FAVOURABLE)}."
    s2 = (f"Counted from your Moon sign, Jupiter, which the classical texts read for the year's influence, moves "
          f"{where}{tail}")
    s3 = _sade_sati_sentence(moon, f["saturn"])
    if f["sade_sati"]:
        s3 += _SADE_SATI_MIND
    s4 = (f"The turning points are 25 January, 3 June, 26 June, 20 October and 26 November, when Jupiter or Saturn "
          f"changes house; Rahu is in the {_ord(f['rahu'])} house from your Moon sign and Ketu in the {_ord(f['ketu'])} all year.")
    return [s1, s2, s3, s4]


def _summary(moon: str, o: dict) -> str:
    s1, s2, s3, s4 = _summary_parts(moon, o)
    return (f'<h4 class="font-semibold text-bhagya-ink mt-4 mb-1">Your 2027 as {'an' if moon[0] in 'AEIOU' else 'a'} {moon} Moon</h4>\n'
            f"<p>{s1} {s2} {s3} {s4}</p>")


def _key_line(label: str, houses: tuple) -> str:
    gloss = _AREA_GLOSS[label]
    first, *rest = houses
    shown = _DISPLAY.get(label, label)
    line = (f"{shown} {'are' if shown.endswith(('partnerships', 'relationships')) else 'is'} read from the "
            f"{_ord(first)} house counted from the Moon sign ({', '.join(gloss[first])})")
    for h in rest:
        line += f" and the {_ord(h)} ({', '.join(gloss[h])})"
    return line + "."


def _area_key_html() -> str:
    items = "\n".join(f"  <li>{_key_line(label, houses)}</li>" for label, houses in _AREAS)
    return f"<ul>\n{items}\n</ul>"


def _section_html(i: int, hi_name: str, omitted: list | None = None) -> str:
    moon = ZODIAC[i]
    o = _oracle(moon)
    rahu, ketu = o["nodes"]
    p1 = _sade_sati_sentence(moon, o["Saturn"]) + _modern_sentence(o["Saturn"])
    p2 = (_verdict_sentence("Saturn", o["Saturn"], SATURN_FAVOURABLE, "The classical Gochara table") + " "
          + _verdict_sentence("Jupiter", o["Jupiter"], JUPITER_FAVOURABLE, "The same table") + " "
          + f"Rahu sits in Capricorn, the {_ord(rahu)} house from the Moon sign, and Ketu in Cancer, the "
            f"{_ord(ketu)}, all year (true node); the same table counts Rahu as "
            f"{_verdict(rahu, RAHU_FAVOURABLE)} and Ketu as {_verdict(ketu, RAHU_FAVOURABLE)}.")
    blocks = "\n".join(_area_block(moon, o, label, houses, omitted) for label, houses in _AREAS)
    return (f"<h3 id=\"{moon.lower()}\" class=\"scroll-mt-20\">{moon} / {SANSKRIT[i]} / {hi_name}</h3>\n<p>{p1}</p>\n"
            f"<p>{p2}</p>\n{_summary(moon, o)}\n{blocks}")


def _hindi(i: int) -> str:
    from astro_ai.i18n import translate

    return translate("hi", f"rashi_name_{ZODIAC[i].lower()}")


def _main() -> None:
    print("<!-- TABLE ROWS -->")
    print("\n".join(_row_html(i, _hindi(i)) for i in range(12)))
    print("<!-- SECTIONS -->")
    omitted: list = []
    print("\n\n".join(_section_html(i, _hindi(i), omitted) for i in range(12)))
    for moon, label, what in omitted:
        print(f"OMITTED overlay: {moon} / {label}: {what}", file=sys.stderr)
    print("<!-- AREA KEY -->")
    print(_area_key_html())


# --------------------------------------------------------------------------- page parsing

def _html(client) -> str:
    r = client.get(DETAIL)
    assert r.status_code == 200, r.status_code
    return r.text


def _plain(fragment: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", fragment)).strip()


def _table(page: str) -> dict[str, dict]:
    """English sign -> {'names': (sanskrit, hindi), 'Saturn': [line, ...], 'Jupiter': [...], 'nodes': [...]}."""
    body = re.search(r"<tbody>(.*?)</tbody>", page, re.S)
    assert body, "no <tbody> in the hub table"
    out = {}
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", body.group(1), re.S):
        th = re.search(r'<th scope="row"[^>]*>(\w+)<br>\s*<span[^>]*>(\w+) · ([^<]+)</span></th>', tr)
        assert th, tr[:120]
        cells = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
        assert len(cells) == 3, (th.group(1), len(cells))
        split = lambda c: [_plain(x) for x in re.split(r"<br\s*/?>", c)]  # noqa: E731
        out[th.group(1)] = {"names": (th.group(2), th.group(3).strip()), "Saturn": split(cells[0]),
                            "Jupiter": split(cells[1]), "nodes": split(cells[2])}
    return out


_LINE = re.compile(r"^(\d+)(?:st|nd|rd|th) (favourable|unfavourable)(?: from (\d{1,2}) ([A-Z][a-z]{2}))?(?:, (.*))?$")


def _parse_line(line: str) -> dict:
    m = _LINE.match(line)
    assert m, f"table line not in the pinned grammar: {line!r}"
    start = None
    if m.group(3):
        start = datetime(2027, _ABBR[m.group(4)], int(m.group(3)), tzinfo=IST)
    return {"house": int(m.group(1)), "verdict": m.group(2), "start": start, "flag": m.group(5)}


def _sections(page: str) -> dict[str, tuple[str, str]]:
    """English sign -> (first <p> text, second <p> text) for the 12 `<h3>X / Y / Z</h3>` blocks."""
    found = re.findall(r"<h3 id=\"[a-z]+\" class=\"scroll-mt-20\">(\w+) / (\w+) / ([^<]+)</h3>\s*<p>(.*?)</p>\s*<p>(.*?)</p>", page, re.S)
    assert [f[0] for f in found] == ZODIAC, [f[0] for f in found]
    return {f[0]: (_plain(f[3]), _plain(f[4])) for f in found}


def _expand(text: str) -> str:
    """Table dates are abbreviated ('25 Jan'); the shared date check reads full month names."""
    return re.sub(r"\b(\d{1,2}) (Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b",
                  lambda m: f"{m.group(1)} {_MONTHS[_ABBR[m.group(2)] - 1]}", text)


# --------------------------------------------------------------------------- the table

def test_table_has_twelve_rows_in_zodiac_order_with_the_i18n_names(client):
    from astro_ai.i18n import translate

    table = _table(_page(client, SLUG))
    assert list(table) == ZODIAC
    gochar = (SRC / "templates" / "learn" / f"{GOCHAR}.html").read_text(encoding="utf-8")
    sanskrit = dict(re.findall(r"<h3>(\w+) / (\w+)</h3>", gochar))
    assert sanskrit == {z: s for z, s in zip(ZODIAC, SANSKRIT)}, sanskrit
    for sign in ZODIAC:
        key = f"rashi_name_{sign.lower()}"
        assert translate("en", key) == sign
        assert table[sign]["names"] == (sanskrit[sign], translate("hi", key)), (sign, table[sign]["names"])


def _check_planet(moon: str, planet: str, lines: list[str], favourable: set[int]):
    want = _oracle(moon)[planet]
    got = [_parse_line(x) for x in lines]
    assert len(got) == len(want), f"{moon} {planet}: {len(got)} stretches on the page, {len(want)} in the sky"
    for g, (start, house) in zip(got, want):
        assert g["house"] == house, f"{moon} {planet}: page {g['house']}th, ephemeris {house}th"
        assert g["verdict"] == _verdict(house, favourable), f"{moon} {planet} {house}th: {g['verdict']}"
        if start is None:
            assert g["start"] is None, f"{moon} {planet}: first stretch carries a date"
        else:
            assert g["start"] is not None and _within_a_day(g["start"], _dt(start)), (
                f"{moon} {planet}: page {g['start']}, ephemeris {start}")


def test_every_saturn_and_jupiter_period_matches_the_ephemeris(client):
    """12 signs x (3 Saturn + 4 Jupiter) stretches: house, verdict and each change date (+-1 day)."""
    table = _table(_page(client, SLUG))
    for moon in ZODIAC:
        _check_planet(moon, "Saturn", table[moon]["Saturn"], SATURN_FAVOURABLE)
        _check_planet(moon, "Jupiter", table[moon]["Jupiter"], JUPITER_FAVOURABLE)
    # The six periods the table is built on: five boundaries, three Jupiter and two Saturn.
    assert len(_ingresses(swe.JUPITER, 2027, 2028)) == 3 and len(_ingresses(swe.SATURN, 2027, 2028)) == 2


def test_rahu_ketu_cells_are_capricorn_and_cancer_houses_with_table_verdicts(client):
    rahu_sign = _sign(swe.julday(2027, 6, 1, 0.0), swe.TRUE_NODE)
    assert rahu_sign == CAPRICORN and (rahu_sign + 6) % 12 == CANCER
    assert not _ingresses(swe.TRUE_NODE, 2027, 2028), "the true node changes sign in 2027 after all"
    table = _table(_page(client, SLUG))
    for moon in ZODIAC:
        rahu = _house_from(moon, CAPRICORN)
        ketu = _house_from(moon, CANCER)
        assert table[moon]["nodes"] == [f"Rahu {_ord(rahu)} {_verdict(rahu, RAHU_FAVOURABLE)}",
                                        f"Ketu {_ord(ketu)} {_verdict(ketu, RAHU_FAVOURABLE)}"], moon


def test_sade_sati_and_modern_flags_follow_saturns_house(client):
    page = _page(client, SLUG)
    table = _table(page)
    for moon in ZODIAC:
        for line in table[moon]["Saturn"]:
            g = _parse_line(line)
            h = g["house"]
            if h in _PHASE_BY_HOUSE:
                assert g["flag"] == f"Sade Sati {_PHASE_BY_HOUSE[h]} phase", (moon, line)
            elif h in _MODERN:
                assert g["flag"] == f"modern usage: {_MODERN[h]}", (moon, line)
            else:
                assert g["flag"] is None, f"{moon}: flag on a {h}th-house stretch: {line!r}"
        for line in table[moon]["Jupiter"]:
            assert _parse_line(line)["flag"] is None, (moon, line)
    text = _text(page)
    for old in ("Arambha", "Madhya", "Uttara", "Madhyam"):
        assert old not in text, f"unsourced Sade Sati phase name {old!r} on the page"
    # Ashtama and Kantaka are modern usage; no sentence may name either without saying so.
    for sentence in re.split(r"(?<=[.!?]) ", text):
        if re.search(r"Ashtama|Kantaka", sentence):
            assert "modern usage" in sentence, f"modern name presented as classical: {sentence!r}"
    for line in (x for rows in table.values() for x in rows["Saturn"]):
        if "Ashtama" in line or "Kantaka" in line:
            assert "modern usage" in line, line


def test_three_typed_rows_equal_the_auditor_table(client):
    """Aries, Leo, Pisces typed from the astro-auditor ruling on #1920, independent of every helper."""
    table = _table(_page(client, SLUG))
    typed = {
        "Aries": {
            "Saturn": ["12th unfavourable, Sade Sati rising phase",
                       "1st unfavourable from 3 Jun, Sade Sati peak phase",
                       "12th unfavourable from 20 Oct, Sade Sati rising phase"],
            "Jupiter": ["5th favourable", "4th unfavourable from 25 Jan", "5th favourable from 26 Jun",
                        "6th unfavourable from 26 Nov"],
            "nodes": ["Rahu 10th unfavourable", "Ketu 4th unfavourable"]},
        "Leo": {
            "Saturn": ["8th unfavourable, modern usage: Ashtama Shani", "9th unfavourable from 3 Jun",
                       "8th unfavourable from 20 Oct, modern usage: Ashtama Shani"],
            "Jupiter": ["1st unfavourable", "12th unfavourable from 25 Jan", "1st unfavourable from 26 Jun",
                        "2nd favourable from 26 Nov"],
            "nodes": ["Rahu 6th favourable", "Ketu 12th unfavourable"]},
        "Pisces": {
            "Saturn": ["1st unfavourable, Sade Sati peak phase",
                       "2nd unfavourable from 3 Jun, Sade Sati setting phase",
                       "1st unfavourable from 20 Oct, Sade Sati peak phase"],
            "Jupiter": ["6th unfavourable", "5th favourable from 25 Jan", "6th unfavourable from 26 Jun",
                        "7th favourable from 26 Nov"],
            "nodes": ["Rahu 11th favourable", "Ketu 5th unfavourable"]},
    }
    for moon, rows in typed.items():
        for key, lines in rows.items():
            assert table[moon][key] == lines, f"{moon} {key}: {table[moon][key]} != {lines}"


# --------------------------------------------------------------------------- the 12 sections

_WINDOW_ITEM = re.compile(r"until (\d{1,2} \w+)|from (\d{1,2} \w+) to (\d{1,2} \w+)|from (\d{1,2} \w+)")


def _page_windows(when: str) -> list[tuple]:
    out = []
    for m in _WINDOW_ITEM.finditer(when):
        d = lambda s: _dt(datetime.strptime(f"{s} 2027", "%d %B %Y"))  # noqa: E731
        if m.group(1):
            out.append((None, d(m.group(1))))
        elif m.group(2):
            out.append((d(m.group(2)), d(m.group(3))))
        else:
            out.append((d(m.group(4)), None))
    return out


def _same_window(a: tuple, b: tuple) -> bool:
    return all((x is None) == (y is None) and (x is None or _within_a_day(x, y)) for x, y in zip(a, b))


def test_each_section_states_the_houses_verdicts_and_windows_the_ephemeris_gives(client):
    for moon, (p1, p2) in _sections(_page(client, SLUG)).items():
        o = _oracle(moon)
        for planet, fav in (("Saturn", SATURN_FAVOURABLE), ("Jupiter", JUPITER_FAVOURABLE)):
            m = re.search(rf"counts {planet} as ([^.]*)\.", p2)
            assert m, f"{moon}: no {planet} verdict sentence"
            clauses = re.findall(r"(favourable|unfavourable) in the (\d+)(?:st|nd|rd|th) house \(([^)]*)\)", m.group(1))
            want: dict[int, list] = {}
            for win, (_, house) in zip(_windows(o[planet]), o[planet]):
                want.setdefault(house, []).append(win)
            assert [int(c[1]) for c in clauses] == list(want), (moon, planet, clauses)
            for verdict, house, when in clauses:
                assert verdict == _verdict(int(house), fav), (moon, planet, house, verdict)
                got = _page_windows(when)
                assert len(got) == len(want[int(house)]) and all(
                    _same_window(g, w) for g, w in zip(got, [(_dt(a) if a else None, _dt(b) if b else None)
                                                           for a, b in want[int(house)]])), (moon, planet, house, when)
        rahu, ketu = o["nodes"]
        m = re.search(r"Rahu sits in Capricorn, the (\d+)\w\w house from the Moon sign, and Ketu in Cancer, the "
                      r"(\d+)\w\w, all year \(true node\); the same table counts Rahu as (\w+) and "
                      r"Ketu as (\w+)\.", p2)
        assert m, f"{moon}: Rahu/Ketu sentence not in the pinned shape"
        assert (int(m.group(1)), int(m.group(2))) == (rahu, ketu), (moon, m.groups())
        assert (m.group(3), m.group(4)) == (_verdict(rahu, RAHU_FAVOURABLE), _verdict(ketu, RAHU_FAVOURABLE))


def test_each_section_names_the_sade_sati_phase_in_each_saturn_stretch(client):
    for moon, (p1, _) in _sections(_page(client, SLUG)).items():
        sat = _oracle(moon)["Saturn"]
        phases = [_PHASE_BY_HOUSE.get(h) for _, h in sat]
        if not any(phases):
            assert p1.startswith(f"Sade Sati does not apply to {moon} Moons in 2027"), (moon, p1)
            continue
        m = re.match(rf"For {moon} Moons, Saturn is (.*?)\.(?: Saturn is|$)", p1)
        assert m, (moon, p1)
        said = re.findall(r"in the (rising|peak|setting) phase of Sade Sati|(outside Sade Sati)", m.group(1))
        assert [a or None for a, _ in said] == phases, f"{moon}: page {said}, Saturn's houses give {phases}"
        # the dates in the sentence are the two Saturn ingresses, each named at the end of one stretch and the start of the next
        days = [_dt(w.date()) for w, _ in _ingresses(swe.SATURN, 2027, 2028)]
        found = [_dt(datetime.strptime(f"{x} 2027", "%d %B %Y"))
                 for x in re.findall(r"\d{1,2} (?:%s)" % "|".join(_MONTHS), m.group(1))]
        want_days = [days[0], days[0], days[1], days[1]]
        assert len(found) == 4 and all(_within_a_day(f, w) for f, w in zip(found, want_days)), (moon, found)
        modern = re.search(r"Saturn is (\d+)\w\w from the Moon sign (.*?); modern usage calls that (\w+ \w+), "
                           r"which is not a classical term\.", p1)
        houses = {h for _, h in sat}
        for house, name in _MODERN.items():
            assert (name in p1) == (house in houses), (moon, name)
        if modern:
            assert modern.group(3) in _MODERN.values()


def test_sections_without_sade_sati_or_modern_names_say_so_plainly(client):
    for moon, (p1, _) in _sections(_page(client, SLUG)).items():
        houses = {h for _, h in _oracle(moon)["Saturn"]}
        if not houses & set(_PHASE_BY_HOUSE):
            assert "does not apply" in p1, (moon, p1)
        if not houses & set(_MODERN):
            assert "modern usage" not in p1, (moon, p1)


# --------------------------------------------------------------------------- #1978 / #2073: six life areas per sign

# Typed here a second time, from the astro-auditor ruling on #1978 (not from the emitter's `_AREAS`), so a wrong
# house in the emitter cannot satisfy both the page and this module.
_AUDITOR_AREAS = (("Career", (10, 6)), ("Money", (2, 11)), ("Marriage and partnerships", (7,)),
                  ("Health", (1, 6)), ("Family", (2, 4)), ("Luck", (9, 5)))
# The gloss each house may carry: only words in BOTH knowledge/houses.md's section for the house and Rao 7.2's row.
_AUDITOR_GLOSS = {"Career": {10: ("profession", "career", "karma"), 6: ("service",)},
                  "Money": {2: ("wealth",), 11: ("income", "gains")},
                  "Marriage and partnerships": {7: ("marriage",)},
                  "Health": {1: ("body",), 6: ("health",)},
                  "Family": {2: ("family", "speech"), 4: ("mother",)},
                  "Luck": {9: ("fortune",), 5: ("purva punya",)}}
# One spelling, two books: houses.md writes purva-punya, Rao 7.2 writes poorvapunya. The only alias allowed.
_GLOSS_ALIAS = {"purva punya": "poorvapunya"}
# Signs with no slow planet IN the area's houses, from the ruling's measured table (Sec 4). #2073: every one of these 19
# blocks is now filled by an aspect sentence, so this set is the blocks that carry NO occupation sentence.
_AUDITOR_EMPTY = {"Career": {"Taurus", "Virgo", "Capricorn"}, "Money": {"Aries", "Capricorn"},
                  "Marriage and partnerships": {"Aries", "Taurus", "Gemini", "Leo", "Scorpio", "Sagittarius"},
                  "Health": {"Taurus", "Gemini", "Sagittarius"}, "Family": {"Virgo", "Scorpio"},
                  "Luck": {"Gemini", "Libra", "Aquarius"}}
_KEY_LINES = (
    "Career is read from the 10th house counted from the Moon sign (profession, career, karma) and the 6th (service).",
    "Money is read from the 2nd house counted from the Moon sign (wealth) and the 11th (income, gains).",
    "Marriage and relationships are read from the 7th house counted from the Moon sign (marriage).",
    "Health is read from the 1st house counted from the Moon sign (body) and the 6th (health).",
    "Family is read from the 2nd house counted from the Moon sign (family, speech) and the 4th (mother).",
    "Luck is read from the 9th house counted from the Moon sign (fortune) and the 5th (purva punya).",
)
# #2073: the hand-typed paragraphs of the page, pinned word for word and once each. The old `_INTRO` pins ("a closed fold
# for the six life areas", "not a forecast", "nothing to report") described a page that no longer exists.
_INTRO_PARA = (
    "Each area is read from the house or houses the classical texts assign to it, counted from your Moon sign, not "
    "from the Lagna in a kundli. Under each area, the sentences say which of Saturn, Jupiter, Rahu and Ketu is in or "
    "looks at those houses in 2027, and when that changes; the table above rates each position, and the two "
    "paragraphs under each sign's heading repeat those ratings. Open Source under an area to read the classical "
    "text's own words.")
_SCOPE_PARA = (
    "The natal chart and the dasha come first, and this page uses only the Moon sign. Only Saturn, Jupiter, Rahu and "
    "Ketu are tracked: the classical table also rates the other five planets, which are not used here.")
# The "How to read this page" callout (ruling W8); `_plain` leaves a space before the closing punctuation of a link.
_TOP_NOTE = (
    "This is a general reading by Moon sign, not a personal one. It follows Saturn, Jupiter, Rahu and Ketu, counted "
    "as houses from your Moon sign; your birth chart and your dasha come first in a real reading, and the table is a "
    "first approximation. Each area below says what the classical texts link with the houses it reads, and the "
    "Source note under it gives the text's own words. Your own year, read against your saved chart, is in your "
    "12-month outlook.")
_AUDITOR_RULE_LINE = ("A second classical text's rule for transits: \"A planet occupying or aspecting a rasi in transit "
                      "influences the matters signified by the houses and planets stationed in that rasi in the natal "
                      "chart.\"")
_SOURCE_SUMMARY = '<summary class="cursor-pointer py-2 font-semibold text-bhagya-ink">Source</summary>'
_NUMS = {"no": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8}
_PLANETS_FAV = {"Saturn": SATURN_FAVOURABLE, "Jupiter": JUPITER_FAVOURABLE, "Rahu": RAHU_FAVOURABLE,
                "Ketu": RAHU_FAVOURABLE}
_SECTION_SPLIT = re.compile(r'(?=<h3 id="[a-z]+" class="scroll-mt-20">)')
_AREA_ITEM = re.compile(r'<h4 class="[^"]*">(.*?)</h4>\s*<p>(.*?)</p>(?:\s*(<details class="mb-2">.*?</details>))?', re.S)
_AREA_WORDS = re.compile(r"\b(?:career|money|marriage|partnerships?|health|family|luck|profession|karma|service|"
                         r"wealth|income|gains|body|speech|mother|fortune|purva punya)\b", re.I)
_OCCUPATION = re.compile(r"^(Saturn|Jupiter|Rahu|Ketu) is in the (\d+)\w\w house from your Moon sign (.*?); the classical "
                         r"text(?:'s single list for Rahu and Ketu)? links that with (.*)\.$")
_ASPECT = re.compile(r"^(Saturn|Jupiter) also looks at ")
# The mixed cells' fixed tail, typed here a second time (the ruling's E1). It is part of ITS occupation sentence, so a
# block's sentence count does not count it twice.
_MIXED_TAIL_TEXT = "The text points both ways for this position."


def _heading(label: str, houses: tuple) -> str:
    name = "Marriage and relationships" if label == "Marriage and partnerships" else label
    return f"{name} ({' and '.join(_ord(h) for h in houses)} from the Moon sign)"


def _areas(page: str) -> dict[str, dict]:
    """Moon sign -> {'summary': (h4, text), 'blocks': [(h4 text, readings text, <details> html), ...]}: the summary and
    the six area blocks that follow each sign's two data paragraphs."""
    out = {}
    for chunk in _SECTION_SPLIT.split(page)[1:]:
        moon = re.match(r'<h3 id="[a-z]+" class="scroll-mt-20">(\w+) /', chunk).group(1)
        items = _AREA_ITEM.findall(chunk)
        assert len(items) >= 7, (moon, len(items))
        assert items[0][2] == "", (moon, "the summary carries no Source note")
        out[moon] = {"summary": (_plain(items[0][0]), _plain(items[0][1])),
                     "blocks": [(_plain(h), _plain(p), d) for h, p, d in items[1:7]]}
    assert list(out) == ZODIAC, list(out)
    return out


def _legacy_en_folds() -> dict[str, dict]:
    """The English blocks as they stood before #2073 (one paragraph per area in the placement-and-verdict grammar),
    rebuilt from the oracle with `_area_paragraph`. The Hindi page still says exactly this in Hindi, so its subset test
    compares against these and not against English prose that no longer has that shape. Same shape the old `_folds` had."""
    return {moon: {"blocks": [(_area_heading(label, houses), _area_paragraph(moon, _oracle(moon), houses))
                              for label, houses in _AREAS]} for moon in ZODIAC}


def _area_segment(page: str) -> str:
    """The hand-typed intro plus emitted key: from the life-area h2 to the per-sign h2."""
    a = page.index("<h2>Six life areas, read from the Moon sign</h2>")
    return page[a: page.index("<h2>Rashifal 2027 for each Moon sign</h2>")]


def _life_area_region(page: str) -> str:
    """Everything the life-area work wrote: the intro and key, then the twelve sections to the next h2."""
    a = page.index("<h2>Six life areas, read from the Moon sign</h2>")
    b = page.index("<h2>Rashifal 2027 for each Moon sign</h2>")
    return page[a: page.index("<h2", b + 10)]


def _windows_of(when: str) -> list[tuple]:
    return [(None, None)] if when == "all year" else _page_windows(when)


def _expected_area(moon: str, houses: tuple) -> dict[str, list[tuple]]:
    """planet -> [(house, [(start, end), ...])] restricted to `houses`, straight from the ephemeris oracle."""
    o = _oracle(moon)
    rahu, ketu = o["nodes"]
    out = {}
    for planet, stretches in (("Saturn", o["Saturn"]), ("Jupiter", o["Jupiter"]), ("Rahu", [(None, rahu)]),
                              ("Ketu", [(None, ketu)])):
        grouped: dict[int, list] = {}
        for win, (_, house) in zip(_windows(stretches), stretches):
            if house in houses:
                grouped.setdefault(house, []).append((_dt(win[0]) if win[0] else None, _dt(win[1]) if win[1] else None))
        if grouped:
            out[planet] = list(grouped.items())
    return out


def _parse_area(moon: str, text: str) -> dict:
    """The LEGACY placement-and-verdict paragraph (pre-#2073 English, and still the grammar of the Hindi blocks' English
    counterpart) -> placements, verdicts, the absent planets and any nothing-sentence."""
    got = {"placed": {}, "verdicts": {}, "absent": None, "nothing": False, "leads": []}
    for sentence in re.split(r"(?<=\.) (?=[A-Z])", text):
        if re.match(rf"For {moon} Moons, none of Saturn, Jupiter, Rahu or Ketu is in the ", sentence):
            assert re.search(r" in 2027, so there is nothing to report for it\.$", sentence), sentence
            got["nothing"] = sentence
        elif sentence == "This page tracks only these four planets.":
            got["tracks"] = True
        elif m := re.match(rf"(?:For {moon} Moons, )?(Saturn|Jupiter|Rahu|Ketu) is in (?!neither)(.*)\.$", sentence):
            clauses = re.split(r" and (?=the \d+\w\w house)", m.group(2))
            parsed = []
            for c in clauses:
                cm = re.match(r"the (\d+)\w\w house (.*)$", c)
                assert cm, (moon, sentence)
                parsed.append((int(cm.group(1)), _windows_of(cm.group(2))))
            got["placed"][m.group(1)] = parsed
        elif m := re.match(r"(.+?) (?:is|are) (?:in neither the (\d+)\w\w nor the (\d+)\w\w|not in the (\d+)\w\w "
                           r"house) in 2027\.$", sentence):
            got["absent"] = (set(re.split(r", | and ", m.group(1))), [int(x) for x in m.groups()[1:] if x])
        elif m := re.match(r"The (classical Gochara|same) table counts (Saturn|Jupiter|Rahu|Ketu) as (.*)\.$", sentence):
            got["leads"].append(m.group(1))
            got["verdicts"][m.group(2)] = [
                (v, int(h), _windows_of(w)) for v, h, w in re.findall(
                    r"(favourable|unfavourable) in the (\d+)\w\w house \(([^)]*)\)", m.group(3))]
        else:
            raise AssertionError(f"{moon}: sentence not in the pinned grammar: {sentence!r}")
    return got


def _items_of(readings: str) -> list[str]:
    """A readings paragraph as the ruling counts it: one item per occupation, aspect or overlay sentence; the mixed
    cells' fixed tail belongs to its own occupation sentence."""
    return re.split(r"(?<=\.) (?=[A-Z])", readings.replace(f" {_MIXED_TAIL_TEXT}", ""))


def test_area_blocks_are_six_per_sign_in_order_after_the_two_paragraphs(client):
    page = _page(client, SLUG)
    areas = _areas(page)
    # 12 summaries + 72 area headings; 72 Source notes, every one closed (no `open`), one per area and none per sign
    assert page.count("<h4") == 84 and len(re.findall(r'<h3 id="[a-z]+" class="scroll-mt-20">', page)) == 12
    assert page.count("<details") == 72 and page.count('<details class="mb-2">') == 72 and "<details open" not in page
    # each sign's summary sits straight after its own two paragraphs, so no area heading precedes it
    after = re.findall(r"<h3 id=\"[a-z]+\" class=\"scroll-mt-20\">(\w+) / \w+ / [^<]+</h3>\s*<p>.*?</p>\s*<p>.*?</p>\s*"
                       r"<h4 class=\"[^\"]*\">Your 2027 as an? \1 Moon</h4>", page, re.S)
    assert after == ZODIAC, after
    for moon, a in areas.items():
        assert a["summary"][0] == f"Your 2027 as {'an' if moon[0] in 'AEIOU' else 'a'} {moon} Moon", moon
        assert [h for h, _, _ in a["blocks"]] == [_heading(label, houses) for label, houses in _AUDITOR_AREAS], moon
        for h, _, details in a["blocks"]:
            assert details.startswith(f'<details class="mb-2">\n{_SOURCE_SUMMARY}\n'), (moon, h)
    # no second table or scroller was added for the areas (the mobile-table test pins the first one)
    assert page.count("<table") == 1 and page.count("md:hidden") == 1 and page.count('<div class="overflow-x-auto"') == 1
    assert _AUDITOR_AREAS == _AREAS, "the emitter's houses differ from the auditor's"


def test_typed_area_blocks_equal_the_auditor_table(client):
    """Gemini Career (one planet in the area, two stretches), Gemini Family (Jupiter in BOTH houses, Ketu all year) and
    Aries Marriage (no planet in the house, one aspect window and the fixed rest sentence), typed in plain English from
    the ruling's ephemeris table and independent of every helper."""
    areas = _areas(_page(client, SLUG))
    gemini = {h: p for h, p, _ in areas["Gemini"]["blocks"]}
    assert gemini[_heading("Career", (10, 6))] == (
        "Saturn is in the 10th house from your Moon sign until 3 June and from 20 October; the classical text links that "
        "with loss of wealth. Jupiter also looks at the 6th house from your Moon sign (service, health) from 25 January "
        "to 26 June, and the 10th house (profession, career, karma) from 25 January to 26 June and from 26 November: "
        "Jupiter is the natural benefic; its influence on these houses is classically read as supportive.")
    assert gemini[_heading("Family", (2, 4))] == (
        "Jupiter is in the 2nd house from your Moon sign from 25 January to 26 June; the classical text links that with "
        "profit and gains in money. Jupiter is in the 4th house from your Moon sign from 26 November; the classical text "
        "links that with money going out, through loss and expenses. Ketu is in the 2nd house from your Moon sign all "
        "year; the classical text's single list for Rahu and Ketu links that with loss of wealth, arguments and "
        "misunderstandings. Saturn also looks at the 4th house from your Moon sign (mother) until 3 June and from 20 "
        "October: Saturn stands for discipline and delay; matters of this house can move more slowly.")
    aries = {h: p for h, p, _ in areas["Aries"]["blocks"]}
    assert aries[_heading("Marriage and partnerships", (7,))] == (
        "Saturn also looks at the 7th house from your Moon sign (marriage) from 3 June to 20 October: Saturn stands for "
        "discipline and delay; matters of this house can move more slowly. At other times of the year none of Saturn, "
        "Jupiter, Rahu or Ketu is in or looks at these houses.")


def test_nothing_to_report_for_exactly_the_signs_with_no_slow_planet_in_the_areas_houses(client):
    """The name is kept (the test-count floor and the mutation rows track it) but the page no longer says "nothing to
    report": the 19 blocks with no slow planet IN the area's houses are still exactly the auditor's set, and each is now
    filled by an aspect sentence. The phrase itself is asserted absent, and no block is empty."""
    page = _page(client, SLUG)
    text = _text(page)
    assert text.count("nothing to report") == 0 and text.count("not a forecast") == 0
    areas = _areas(page)
    for k, (label, houses) in enumerate(_AUDITOR_AREAS):
        no_occupation = set()
        for moon in ZODIAC:
            items = _items_of(areas[moon]["blocks"][k][1])
            assert 2 <= len(items) <= 4, (moon, label, items)
            if not any(_OCCUPATION.match(x) for x in items):
                no_occupation.add(moon)
                assert _ASPECT.match(items[0]), (moon, label, items)
        from_sky = {m for m in ZODIAC if not _expected_area(m, houses)}
        assert no_occupation == from_sky == _AUDITOR_EMPTY[label], (label, no_occupation, from_sky)
    assert sum(len(v) for v in _AUDITOR_EMPTY.values()) == 19


def test_every_area_placement_and_verdict_is_recomputed_from_the_ephemeris(client):
    """Every 'X is in the Nth house ... (window)' sentence of every block is the ephemeris's own placement, and the one
    place a block still carries a verdict, a mixed cell's Source sentence, is the table's. (The full sentence-by-sentence
    comparison against typed clauses is tests/test_rashifal_2027_readings_2073.py.)"""
    page = _page(client, SLUG)
    areas = _areas(page)
    placements = 0
    for moon in ZODIAC:
        for (label, houses), (_, text, _) in zip(_AUDITOR_AREAS, areas[moon]["blocks"]):
            want = _expected_area(moon, houses)
            got: dict[str, list] = {}
            for item in _items_of(text):
                m = _OCCUPATION.match(item)
                if m:
                    got.setdefault(m.group(1), []).append((int(m.group(2)), _windows_of(m.group(3))))
            assert list(got) == list(want), (moon, label, list(got), list(want))
            for planet, groups in want.items():
                assert [h for h, _ in got[planet]] == [h for h, _ in groups], (moon, label, planet)
                for (h, wins), (ph, pwins) in zip(groups, got[planet]):
                    assert len(pwins) == len(wins) and all(_same_window(a, b) for a, b in zip(pwins, wins)), (
                        moon, label, planet, h, pwins, wins)
                    placements += 1
    # one placement, one Source frame: 77 on the page (a planet in one house for two windows is one of each)
    assert placements == sum(len(fr) for blocks in _page_frames(page).values() for fr in blocks) == 77, placements
    for blocks in _page_frames(page).values():
        for frames in blocks:
            for kind, house, _, _, mixed in frames:
                if mixed:
                    assert mixed == _verdict(house, _FRAME_FAV[kind]), (kind, house, mixed)


def _house_sources() -> tuple[dict[int, str], dict[int, str]]:
    text = (SRC / "knowledge" / "houses.md").read_text(encoding="utf-8")
    lines = text.split("\n")
    sections = {}
    for idx, line in enumerate(lines):
        m = re.match(r"## (\d+)(?:st|nd|rd|th) House", line)
        if m:
            end = next(j for j in range(idx + 1, len(lines)) if lines[j].startswith("## "))
            sections[int(m.group(1))] = "\n".join(lines[idx:end]).lower().replace("-", " ")
    rao_text = text[text.index("### Rao's twelve houses, verbatim"):text.index("**Rao's \"houses from houses\" rule**")]
    rao = {int(m.group(1)): m.group(2).lower().replace("*", "")
           for m in re.finditer(r"^\| (\d+)(?:st|nd|rd|th) \| (.*) \|$", rao_text, re.M)}
    assert sorted(sections) == list(range(1, 13)) and sorted(rao) == list(range(1, 13)), (sorted(sections), sorted(rao))
    return sections, rao


def test_area_glosses_are_in_both_houses_md_and_rao_7_2(client):
    page = _page(client, SLUG)
    sections, rao = _house_sources()
    for house, words in ((h, ws) for area in _AUDITOR_GLOSS.values() for h, ws in area.items()):
        for w in words:
            assert re.search(rf"\b{w}\b", sections[house]), f"{w!r} is not in houses.md's {house}th section"
            assert re.search(rf"\b{_GLOSS_ALIAS.get(w, w)}\b", rao[house]), f"{w!r} is not in Rao 7.2's {house}th row"
    # the page's key says exactly those words and no others
    segment = _area_segment(page)
    items = [_plain(x) for x in re.findall(r"<li>(.*?)</li>", segment, re.S)]
    assert items == list(_KEY_LINES), items
    for (label, houses), line in zip(_AUDITOR_AREAS, items):
        assert [int(x) for x in re.findall(r"(\d+)(?:st|nd|rd|th)", line)] == list(houses), line
        said = [w for group in re.findall(r"\(([^)]*)\)", line) for w in group.split(", ")]
        assert said == [w for h in houses for w in _AUDITOR_GLOSS[label][h]], (label, said)
    # every fixed string appears once on the page, and none of the barred wordings appear outside the approved strings
    text = _text(page)
    for fixed in (*_KEY_LINES, _INTRO_PARA, _SCOPE_PARA):
        assert text.count(fixed) == 1, (text.count(fixed), fixed)
    # "relationships" is allowed in the 12 headings, the key line and the approved Saturn-in-the-7th sentence only
    new = _strip_area_strings(_text(_life_area_region(page)))
    for rx in (r"\bdebts?\b", r"\billness\b", r"\bwindfall\b", r"\brelationships?\b", r"\blove\b", r"\bdiseases?\b",
               r"\bassets\b", r"\blife partner\b", r"\bstatus\b"):
        assert not re.search(rx, new, re.I), rx


def test_no_area_or_gloss_word_in_any_per_sign_paragraph(client):
    """Each area and gloss word may be said only by a heading, a key line, a Raman frame or one of the approved reading
    sentences (each asserted to occur exactly as often as the oracle says). Anything else naming an area trips."""
    rest = _strip_area_strings(_text(_life_area_region(_page(client, SLUG))))
    hit = _AREA_WORDS.search(rest)
    assert not hit, f"{hit.group(0)!r} outside the approved strings: ...{rest[max(0, hit.start() - 80): hit.end() + 80]}..."


def _approved_sentences() -> dict[str, int]:
    """Every approved reading and summary sentence with the number of times the page must carry it, built from the
    oracle through the emitter's own sentence builders. The independent check that those builders say what the auditor
    approved is tests/test_rashifal_2027_readings_2073.py, which types them a second time."""
    counts: dict[str, int] = {}
    for moon in ZODIAC:
        o = _oracle(moon)
        for label, houses in _AREAS:
            for s in _block(moon, o, label, houses)["sentences"]:
                counts[s] = counts.get(s, 0) + 1
        s1, s2, _, s4 = _summary_parts(moon, o)
        for s in (s1, s2, s4):
            counts[s] = counts.get(s, 0) + 1
    counts[_SADE_SATI_MIND.strip()] = 4
    return counts


_AREA_STRINGS = {s: 12 for s in (_heading(label, houses) for label, houses in _AUDITOR_AREAS)}
_AREA_STRINGS.update({line: 1 for line in _KEY_LINES})


def _strip_area_strings(text: str) -> str:
    """Remove the exact strings that must name an area or a gloss word (headings, key lines), the exact Raman frames
    (they quote his words and the house gloss) and the approved reading and summary sentences, each asserted to occur
    exactly as often as it should first. Longest first, so a clause never leaves half of a longer sentence behind. The
    banned-word regexes are NOT loosened: any other 'Career', or a sentence that differs from the approved one by one
    letter, still trips them."""
    strings = {**_AREA_STRINGS, **_frame_strings(), **_approved_sentences()}
    for string in sorted(strings, key=len, reverse=True):
        assert text.count(string) == strings[string], (text.count(string), strings[string], string)
        text = text.replace(string, " ")
    return text


# --------------------------------------------------------------------------- #1978: Raman's per-house results

# Typed here a second time, from the astro-auditor ruling (2026-12-21), not from the emitter's `_RAMAN_MIXED`.
_AUDITOR_MIXED = {("Jupiter", 1): "unfavourable", ("Jupiter", 9): "favourable", ("Saturn", 11): "favourable"}
# One frame serves every area that reads its house, so its gloss is the ordered union of the auditor's gloss words.
_FRAME_GLOSS = {1: ("body",), 2: ("wealth", "family", "speech"), 4: ("mother",), 5: ("purva punya",),
                6: ("service", "health"), 7: ("marriage",), 9: ("fortune",), 10: ("profession", "career", "karma"),
                11: ("income", "gains")}
_FRAME_FAV = {"Saturn": SATURN_FAVOURABLE, "Jupiter": JUPITER_FAVOURABLE, "nodes": RAHU_FAVOURABLE}
_RK_DECL = ("This page uses the classical text's single list for Rahu and Ketu together. Another text reads Ketu like "
            "Mars; the Ketu wording here follows the first text only.")
_FRAME_TAIL = "It gives one result for the whole house, not one per area."
_FRAME_RX = re.compile(
    r"^The classical text's (?:result for (Saturn|Jupiter) in the|single list for Rahu and Ketu gives, for the) "
    r"(\d+)\w\w house \(([^)]*)\)(?: is |, )\"([^\"]*)\"\. " + re.escape(_FRAME_TAIL)
    + r"(?: The classical Gochara table counts this position as (favourable|unfavourable), but the result the same "
      r"text prints for it points both ways; this page does not reconcile the two\.)?$")


def _raman_md() -> tuple[dict[str, dict[int, str]], dict[str, dict[int, str]], dict[str, set[int]]]:
    """(quotes, table verdicts, mixed houses) re-read from knowledge/vedic_reference.md section 2A-quater by HEADING,
    never by line number: that file is appended to and its line numbers are cited elsewhere."""
    text = (SRC / "knowledge" / "vedic_reference.md").read_text(encoding="utf-8")
    start = re.search(r"^#### 2A-quater\b", text, re.M).start()
    body = text[start: start + re.search(r"^##### OCR repairs", text[start:], re.M).start()]
    quotes, verdicts, mixed = {}, {}, {}
    for title, key in (("Jupiter", "Jupiter"), ("Saturn", "Saturn"), ("Rahu and Ketu", "nodes")):
        sec = re.search(rf"^##### {title}\b[^\n]*\n(.*?)(?=^##### |\Z)", body, re.M | re.S).group(1)
        rows = re.findall(r'^\| (\d+) \| "([^"]*)" \| (benefic|malefic) \| ([^|]*) \|$', sec, re.M)
        assert [int(r[0]) for r in rows] == list(range(1, 13)), (key, [r[0] for r in rows])
        quotes[key] = {int(h): q for h, q, _, _ in rows}
        verdicts[key] = {int(h): v for h, _, v, _ in rows}
        mixed[key] = {int(h) for h, _, _, a in rows if "mixed" in a}
    return quotes, verdicts, mixed


def _frame_kind(planet: str) -> str:
    return "nodes" if planet in ("Rahu", "Ketu") else planet


def _expected_frames(moon: str, houses: tuple) -> list[tuple[str, int]]:
    return [(_frame_kind(p), h) for p, groups in _expected_area(moon, houses).items() for h, _ in groups]


def _frame_text(kind: str, house: int, quote: str) -> str:
    """The frame sentence without its mixed sentence, built here from the typed gloss and the md quote."""
    gloss = ", ".join(_FRAME_GLOSS[house])
    if kind == "nodes":
        return f"The classical text's single list for Rahu and Ketu gives, for the {_ord(house)} house ({gloss}), \"{quote}\". {_FRAME_TAIL}"
    return f"The classical text's result for {kind} in the {_ord(house)} house ({gloss}) is \"{quote}\". {_FRAME_TAIL}"


def _frame_strings() -> dict[str, int]:
    """Every exact frame sentence (mixed sentence excluded) with the number of blocks that must carry it, from the
    oracle and the md table: what the wording test may strip, and nothing looser."""
    quotes = _raman_md()[0]
    counts: dict[tuple, int] = {}
    for moon in ZODIAC:
        for _, houses in _AUDITOR_AREAS:
            for key in _expected_frames(moon, houses):
                counts[key] = counts.get(key, 0) + 1
    return {_frame_text(k, h, quotes[k][h]): n for (k, h), n in counts.items()}


def _page_frames(page: str) -> dict[str, list[list[tuple]]]:
    """Moon sign -> six blocks, each the list of its Source-note frames as (kind, house, gloss, quote, mixed verdict or
    None). Every <p> in a Source note is either the one transit-rule line or an exact frame."""
    out = {}
    for moon, a in _areas(page).items():
        blocks = []
        for _, _, details in a["blocks"]:
            frames = []
            for p in re.findall(r"<p>(.*?)</p>", details, re.S):
                text = _plain(p)
                if text == _AUDITOR_RULE_LINE:
                    continue
                m = _FRAME_RX.match(text)
                assert m, f"{moon}: Source paragraph is neither a Raman frame nor the transit rule: {text!r}"
                kind = m.group(1) or "nodes"
                frames.append((kind, int(m.group(2)), m.group(3), m.group(4), m.group(5)))
            blocks.append(frames)
        out[moon] = blocks
    assert list(out) == ZODIAC and all(len(b) == 6 for b in out.values())
    return out


def test_raman_table_equals_vedic_reference_2a_quater(client):
    """Source of record: knowledge/vedic_reference.md section 2A-quater. `data/` was absent when this was written, so
    this proves the page equals that section, NOT the book."""
    quotes, verdicts, mixed = _raman_md()
    assert sum(len(v) for v in quotes.values()) == 36
    for key, fav in _FRAME_FAV.items():
        for house, v in verdicts[key].items():
            assert (v == "benefic") == (house in fav), (key, house, v)
    # The three rows where the book's result and the table's verdict disagree, typed from the ruling a second time.
    assert {(k, h) for k, hs in mixed.items() for h in hs} == set(_AUDITOR_MIXED) == _RAMAN_MIXED
    assert _RAMAN == quotes, "the emitter's typed table (`_RAMAN`, `_RAMAN_MIXED`) differs from section 2A-quater"
    seen: set[tuple] = set()
    for blocks in _page_frames(_page(client, SLUG)).values():
        for frames in blocks:
            for kind, house, _, quote, _ in frames:
                assert quote == quotes[kind][house], (kind, house, quote)
                seen.add((kind, house))
    # houses 3, 8 and 12 are in no area, so exactly nine houses x three lists are ever printed
    assert seen == {(k, h) for k in quotes for h in _FRAME_GLOSS}, sorted(seen)


def test_every_block_prints_ramans_result_for_each_placed_planet_house_under_every_area_with_that_house(client):
    quotes, _, mixed = _raman_md()
    got = _page_frames(_page(client, SLUG))
    total = nonempty = 0
    where: dict[tuple, set[str]] = {}
    for moon in ZODIAC:
        for k, (label, houses) in enumerate(_AUDITOR_AREAS):
            want = [(kind, h, quotes[kind][h], _verdict(h, _FRAME_FAV[kind]) if h in mixed[kind] else None)
                    for kind, h in _expected_frames(moon, houses)]
            have = [(kind, h, quote, mv) for kind, h, _, quote, mv in got[moon][k]]
            assert have == want, (moon, label, have, want)
            total += len(have)
            nonempty += bool(have)
            for kind, h, *_ in have:
                where.setdefault((kind, h), set()).add(label)
    assert (total, nonempty) == (77, 53), (total, nonempty)
    # Not filtered to a "relevant" area: the 2nd-house frame is under BOTH Money and Family, the 6th under BOTH Career
    # and Health, for at least one sign each (so this cannot pass vacuously).
    assert any({"Money", "Family"} <= where.get((k, 2), set()) for k in quotes)
    assert any({"Career", "Health"} <= where.get((k, 6), set()) for k in quotes)
    for moon, blocks in got.items():
        for k, (label, _) in enumerate(_AUDITOR_AREAS):
            if label in _AUDITOR_EMPTY and moon in _AUDITOR_EMPTY[label]:
                assert blocks[k] == [], (moon, label)


def test_mixed_sentence_is_on_exactly_jupiter_1_jupiter_9_saturn_11(client):
    got = _page_frames(_page(client, SLUG))
    n = 0
    for moon, blocks in got.items():
        for frames in blocks:
            for kind, house, _, _, mv in frames:
                assert mv == _AUDITOR_MIXED.get((kind, house)), (moon, kind, house, mv)
                n += mv is not None
    assert n == 8, n
    text = _text(_page(client, SLUG))
    # 8 in the Source notes (the existing frame sentence) and 8 in the readings (the cell's own fixed tail), on the same
    # eight blocks: a mixed frame is always under a mixed reading
    assert text.count("points both ways") == 16 and text.count(_MIXED_TAIL_TEXT) == 8
    readings = [(m, k) for m, a in _areas(_page(client, SLUG)).items() for k, (_, r, _) in enumerate(a["blocks"])
                if _MIXED_TAIL_TEXT in r]
    frames = [(m, k) for m, blocks in got.items() for k, fr in enumerate(blocks) if any(x[4] for x in fr)]
    assert readings == frames, (readings, frames)
    assert not re.search(r"\b(?:net|average|overall)\b", " ".join(re.findall(r"The classical Gochara table counts this position[^.]*\.[^.]*\.", text)), re.I)


def test_frame_gloss_is_the_ordered_union_of_the_auditor_gloss(client):
    for kind_house in {(k, h) for blocks in _page_frames(_page(client, SLUG)).values() for fr in blocks for k, h, *_ in fr}:
        assert kind_house[1] in _FRAME_GLOSS
    # the typed union is itself derived from the auditor's per-area gloss, in area order, so the two cannot drift
    for house, words in _FRAME_GLOSS.items():
        union: list[str] = []
        for label, _ in _AUDITOR_AREAS:
            union += [w for w in _AUDITOR_GLOSS[label].get(house, ()) if w not in union]
        assert tuple(union) == words, (house, union, words)
    for moon, blocks in _page_frames(_page(client, SLUG)).items():
        for frames in blocks:
            for kind, house, gloss, *_ in frames:
                assert gloss == ", ".join(_FRAME_GLOSS[house]), (moon, kind, house, gloss)


_RAMAN_BAN = (r"\byou will\b", r"\bwill\b", r"\bexpect\w*", r"\bis sure\b", r"\bcertainly\b", r"\bdefinitely\b",
              r"\bguarantee\w*", r"\bthis means\b", r"\bthis year you\b",
              r"\byour (?:career|money|marriage|partnerships?|health|family|luck)\b", r"\b(?:good|bad) for\b",
              r"\boverall\b", r"\bmixed year\b", r"\bbest\b", r"\bworst\b", r"\binvest\w*", r"\bavoid\w*",
              r"\bgood time to\b", r"\bshould\b", r"\bbecause\b", r"\btherefore\b", r"\bso\b")


def test_raman_paragraphs_have_no_banned_or_area_wording_outside_the_exact_frames(client):
    page = _page(client, SLUG)
    quotes = _raman_md()[0]
    # the hand-typed paragraphs are pinned by exact string (once) and checked against the same list as the frames
    text = _text(page)
    for fixed in (_INTRO_PARA, _SCOPE_PARA, _RK_DECL):
        assert text.count(fixed) == 1, fixed
    note = re.search(r'<div class="callout-label">How to read this page</div>\s*<p>(.*?)</p>', page, re.S)
    assert note and re.sub(r" ([.,;:])", r"\1", _plain(note.group(1))) == _TOP_NOTE, note and _plain(note.group(1))
    checked = [_INTRO_PARA, _SCOPE_PARA, _RK_DECL, _TOP_NOTE, _AUDITOR_RULE_LINE]
    for moon, a in _areas(page).items():
        for _, _, details in a["blocks"]:
            for p in re.findall(r"<p>(.*?)</p>", details, re.S):
                text = _plain(p)
                if text == _AUDITOR_RULE_LINE:
                    continue
                m = _FRAME_RX.match(text)
                frame = _frame_text(m.group(1) or "nodes", int(m.group(2)), quotes[m.group(1) or "nodes"][int(m.group(2))])
                assert text.startswith(frame), (moon, text)   # the exact frame, stripped; only a mixed sentence can remain
                checked.append(text[len(frame):])
    # the only remainders are the eight mixed sentences: one per (sign, area) that places Jupiter 1, Jupiter 9 or Saturn 11
    n_mixed = sum(key in _AUDITOR_MIXED for moon in ZODIAC for _, houses in _AUDITOR_AREAS
                  for key in _expected_frames(moon, houses))
    assert n_mixed == 8 and sum(1 for t in checked[5:] if t.strip()) == n_mixed
    for text in checked:
        for rx in _RAMAN_BAN:
            assert not re.search(rx, text, re.I), (rx, text)
        assert not _AREA_WORDS.search(text), text


def test_rahu_ketu_declaration_once_and_ketu_is_never_a_subject(client):
    page = _page(client, SLUG)
    text = _text(page)
    assert text.count(_RK_DECL) == 1
    # "single list for Rahu and Ketu gives" has the LIST as its subject; the lookbehind exempts exactly that, so a
    # bare "Ketu gives ..." (Ketu as the doer, which the classical text never says) still trips.
    assert not re.search(r"(?<!Rahu and )\bKetu (?:brings|gives|causes|results)\b|\bRahu gives\b|gives results", text)
    frames = [(k, h) for blocks in _page_frames(page).values() for fr in blocks for k, h, *_ in fr]
    assert any(k == "nodes" for k, _ in frames)
    for p in re.findall(r"<p>(The classical text's single list for Rahu and Ketu.*?)</p>", page, re.S):
        assert p.count("Rahu") == 1 and p.count("Ketu") == 1 and "Rahu and Ketu" in p, p


def test_page_names_no_author_book_chapter_or_page_for_the_quotes(client):
    text = _text(_page(client, SLUG))
    for rx in (r"\bRaman\b", r"\bRao\b", r"\bBV\b", r"\bChapter\b", r"\bCh\. ?XII\b", r"\bpp?\. ?\d", r"Astrology for Beginners"):
        assert not re.search(rx, text), rx


# --------------------------------------------------------------------------- dates, FAQ, wording

def _sade_sati_signs() -> dict[str, list[int]]:
    return {m: [h for _, h in _oracle(m)["Saturn"]] for m in ZODIAC
            if set(h for _, h in _oracle(m)["Saturn"]) & set(_PHASE_BY_HOUSE)}


def test_every_dated_claim_is_an_ephemeris_event(client):
    """A date anywhere on the hub, in its table, FAQs, summary or meta names a real ingress or station."""
    for label, text, floor in (("page", _expand(_text(_page(client, SLUG))), 100),
                               ("registry", _registry_text(SLUG), 4)):
        assert len(_DATE_RX.findall(text)) >= floor, (label, len(_DATE_RX.findall(text)))
        assert not _unmatched_dates(text), f"{label}: dates no ephemeris event supports: {_unmatched_dates(text)}"


def test_faq_sade_sati_answer_lists_exactly_the_computed_signs():
    faq = {f["q"]: f["a"] for f in _article(SLUG).faqs}
    answer = faq["Which Moon signs are in Sade Sati in 2027?"]
    expected = set(_sade_sati_signs())
    assert expected == {"Aries", "Taurus", "Pisces", "Aquarius"}, expected
    assert {z for z in ZODIAC if re.search(rf"\b{z}\b", answer)} == expected, answer
    # Taurus is the one that is in it for only part of the year: the answer must give its window.
    assert re.search(r"Taurus Moons from 3 June to 20 October", answer), answer
    assert re.search(r"Aquarius Moons are outside it from 3 June to 20 October", answer), answer
    assert [h for _, h in _oracle("Taurus")["Saturn"]] == [11, 12, 11]
    assert [h for _, h in _oracle("Aquarius")["Saturn"]] == [2, 3, 2]
    nodes = faq["Where are Rahu and Ketu in 2027?"]
    assert "Capricorn" in nodes and "Cancer" in nodes and "true node" in nodes and "mean node" in nodes
    assert "5 December 2026" in nodes and "24 May 2028" in nodes and "25 November 2026" in nodes
    me = faq["Which Moon sign am I?"]
    assert "Janma Rashi" in me and "Sun sign" in me and "about every two and a quarter days" in me


def test_the_page_pins_who_is_in_sade_sati_in_one_sentence(client):
    text = _text(_page(client, SLUG))
    m = re.search(r"Four Moon signs are in Sade Sati at some point in 2027: ([^.]*)\.", text)
    assert m, "the Sade Sati glance sentence is missing"
    assert {z for z in ZODIAC if re.search(rf"\b{z}\b", m.group(1))} == set(_sade_sati_signs())
    assert "Taurus Moons from 3 June to 20 October" in m.group(1)


_BANNED = (r"\blucky\b", r"\bluckiest\b", r"\bgems?\b", r"\bgemstones?\b", r"\bremed(?:y|ies)\b", r"\bcareers?\b",
           r"\blove\b", r"\bmoney\b", r"\bwealth\b", r"\bhealth\b", r"\bexams?\b", r"\bpredict\w*", r"\bvedha\b",
           r"\bashtakavarga score", r"\d\s*%", r"\bintens\w*", r"\bsevere\b", r"\bseverity\b", r"\bharsh\b", r"\bworst\b",
           r"\bgood year\b", r"\bbad year\b", r"\bauspicious\b", r"\binauspicious\b", r"\bunlucky\b", r"\bblessed\b",
           r"\bgolden\b", r"\bmuhurat\b", r"\bmantra\b", r"\bpuja\b", r"\bbest\b", r"\bstrongest\b",
           r"\bexcellent\b", r"\bluckiest\b", r"\bbenevolent\b", r"\bguarantee\w*")


def test_wording_no_unsourced_phrase_superlative_or_harm_promise_stem(client):
    page = _page(client, SLUG)
    text = _text(page)
    # The registry entry describes the stories page since 2026-12-26, and a story does have a money part (owner's ruling,
    # docs/decisions/2026-12-26-joined-rashi-story.md), so that one phrase is taken out by its exact words, twice.
    topics = "work, money, home and relationships"
    reg = _registry_text(SLUG)
    assert reg.count(topics) == 2, reg.count(topics)
    reg = reg.replace(topics, " ")
    for label, body in (("page", _strip_area_strings(text)), ("registry", reg)):
        for phrase in _UNSOURCED_PHRASES:
            assert phrase not in body, f"{label}: unsourced wording {phrase!r}"
        for rx in _BANNED:
            hit = re.search(rx, body, re.I)
            assert not hit, f"{label}: banned wording {hit.group(0)!r}"
    # The verdict is always the classical table's, never the page's: any sentence with the word names it. The readings
    # never say it (an occupation sentence carries the text's result, an aspect sentence no verdict); the only other
    # sentences that do are the summary's first two (F3), which count the table's verdicts and are stripped by exact
    # string, asserted once each, before the rule runs.
    areas = _areas(page)
    for moon, (p1, p2) in _sections(page).items():
        summary = areas[moon]["summary"][1]
        for fixed in _summary_parts(moon, _oracle(moon))[:2]:
            assert summary.count(fixed) == 1, (moon, fixed)
            summary = summary.replace(fixed, " ")
        paragraphs = [p1, p2, summary] + [r for _, r, _ in areas[moon]["blocks"]]
        for sentence in re.split(r"(?<=[.!?]) ", " ".join(paragraphs)):
            if re.search(r"favourable", sentence):
                assert re.search(r"(?:classical Gochara|same) table counts", sentence), f"{moon}: {sentence!r}"
    # Same rule as the gochar page: a clause the table calls favourable carries no harm word, and an
    # unfavourable one no promise word. On the hub the clauses are the section sentences.
    for moon, (_, p2) in _sections(page).items():
        for m in re.finditer(r"\b(favourable|unfavourable) in the \d+\w\w house \([^)]*\)", p2):
            stems = _HARM_STEMS if m.group(1) == "favourable" else _PROMISE_STEMS
            for stem in stems:
                assert not re.search(rf"\b{stem}", m.group(0).lower()), (moon, m.group(0))
    # The life-area text (#1978, #2073) makes no event or area claim beyond the approved sentences: the table rates a
    # house, never an area. These bans run on the WHOLE region, approved sentences included (none of them says any of
    # this), plus the top note. "your 10th" would count from the Lagna, so it is barred everywhere.
    new = _plain(_life_area_region(page))
    # the summary's first two sentences say "from favourable to unfavourable": the table's own count. Signs with the same
    # positions share a sentence, so the expected count is the number of signs that carry it.
    fixed_s = [x for moon in ZODIAC for x in _summary_parts(moon, _oracle(moon))[:2]]
    for fixed in sorted(set(fixed_s), key=len, reverse=True):
        assert new.count(fixed) == fixed_s.count(fixed), (fixed, new.count(fixed), fixed_s.count(fixed))
        new = new.replace(fixed, " ")
    note = re.search(r'<div class="callout-label">How to read this page</div>\s*<p>(.*?)</p>', page, re.S)
    assert note, "the 'How to read this page' note is missing"
    new += " " + _plain(note.group(1))   # the PAGE's note, not the typed copy: a typed copy cannot catch a template edit
    # ("ill-will" is the approved plain word for Raman's "enmity" in the nodes' 10th: the one hyphenated "will".)
    for rx in (r"(?<!ill-)\bwill\b", r"\blikely\b", r"\bexpect\w*", r"\bbrings?\b", r"\bhelps?\b", r"\bboosts?\b",
               r"\bgood for\b", r"\bbad for\b", r"\btwo of\b", r"\bmixed\b", r"\bbalanced\b",
               r"(?:un)?favourable (?:for|to|on)\b", r"\bprotect\w*", r"\bimprov\w*", r"\bforecast\w*",
               r"\bnothing to report\b"):
        hit = re.search(rx, new, re.I)
        assert not hit, f"life-area text: barred wording {hit.group(0)!r}"
    # The regex is unchanged; its one new hit is the twelve summary headings ("Your 2027 as a ... Moon": \d+ matches "20"
    # and \w\w "27"), removed here by their exact text, asserted 12 times.
    heading = r"Your 2027 as an? (?:%s) Moon" % "|".join(ZODIAC)
    assert len(re.findall(heading, text)) == 12
    assert not re.search(r"\byour \d+\w\w\b", re.sub(heading, " ", text), re.I), "a house counted from 'your' Lagna"


# --------------------------------------------------------------------------- registry, links, JSON-LD

def test_convention_and_links_and_registry_wiring(client):
    html = _html(client)
    page = _page(client, SLUG)
    text = _text(page)
    for needle in ("Lahiri (sidereal)", "Indian Standard Time", "Swiss Ephemeris", "true node", "Janma Rashi",
                   "first approximation", "Ashtakavarga", "In short"):
        assert needle in text, f"missing: {needle!r}"
    # /yearly 303s for a visitor with no saved chart, so the template goes through `chart_href` (#1546):
    # this client has no chart, so the link the page carries is the destination `/` with the chart prompt.
    for href in (f"/learn/{GOCHAR}/", "/kundli", "/?needs_chart=yearly", "/learn/sade-sati/", "/sade-sati-check"):
        assert f'href="{href}"' in page, f"missing link {href}"
    assert 'href="/yearly"' not in page, "a bare /yearly link redirects for a visitor with no chart (#1546)"
    # #2082: the href loop above is satisfied by the "How to read this page" callout alone, so the closing section's
    # own link to the personal 12-month outlook is pinned where it sits, under "A personal reading needs your full chart"
    closing = re.search(r"<h2>A personal reading needs your full chart</h2>\s*<p>(.*?)</p>", page, re.S)
    assert closing and 'href="/?needs_chart=yearly">12-month outlook</a>' in closing.group(1), closing and closing.group(1)
    # one contextual link to the gochar guide in the intro and one in "Where to go next", not twelve
    assert page.count(f'href="/learn/{GOCHAR}/"') == 2, page.count(f'href="/learn/{GOCHAR}/"')
    assert len(re.findall(r'<h3 id="[a-z]+" class="scroll-mt-20">', page)) == 12 and "<h2>The 12 Moon signs at a glance</h2>" in page
    a = _article(SLUG)
    assert a.title.startswith("Rashifal 2027") and a.category == "Rashifal"
    assert len(a.seo_title) <= 60, len(a.seo_title)
    assert 100 <= len(a.seo_description) <= 160, len(a.seo_description)
    assert "Lahiri" in a.summary and "Moon sign" in a.seo_description
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg" and (SRC / "static" / "learn" / SLUG / "hero.svg").is_file()
    from astro_ai.learn_registry import ARTICLES

    assert set(a.related) <= {x.slug for x in ARTICLES}, set(a.related) - {x.slug for x in ARTICLES}
    assert GOCHAR in a.related and len(a.faqs) == 3
    assert a.llm_summary == "" and SLUG not in (SRC / "chart.py").read_text(encoding="utf-8")
    ld = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]
    # the structured data belongs to the page people are sent to, not to this one, which is noindex
    assert not {"Article", "FAQPage"} & {d.get("@type") for d in ld} and '<meta name="robots" content="noindex, follow">' in html
    ld = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', client.get(PATH).text, re.S)]
    types = {d.get("@type") for d in ld}
    assert {"Article", "FAQPage"} <= types, types
    article = next(d for d in ld if d.get("@type") == "Article")
    assert f"/static/learn/{SLUG}/hero.svg" in json.dumps(article["image"])
    assert re.search(r"<lastmod>", client.get("/sitemap.xml").text) and f"{PATH}</loc>" in client.get("/sitemap.xml").text


def test_the_hero_gradient_ids_are_not_shared_with_a_sibling_hero():
    svg = (SRC / "static" / "learn" / SLUG / "hero.svg").read_text(encoding="utf-8")
    ids = re.findall(r'id="([^"]+)"', svg)
    assert ids and all(i.endswith("-r27") for i in ids), ids
    for other in (SRC / "static" / "learn").glob("*/hero.svg"):
        if other.parent.name != SLUG:
            assert not set(ids) & set(re.findall(r'id="([^"]+)"', other.read_text(encoding="utf-8"))), other


# --------------------------------------------------------------------------- inbound links (AC4)

def test_gochar_2027_page_and_registry_link_the_hub(client):
    assert SLUG in _article(GOCHAR).related
    body = _page(client, GOCHAR)
    assert body.count(f'href="{PATH}"') == 1, "one contextual link from the gochar guide"


def test_rashifal_grid_links_the_hub_in_english_only(client, monkeypatch):
    """Each grid links its OWN language's hub (#1926): the Hindi hub exists now, so the Hindi grid links it,
    and never the English one. The name is kept: a mutation row names it. `/rashifal/2027` is a
    substring of `/hi/rashifal/2027`, so every count here is on the whole quoted href."""
    # The nav and footer also link the forecast year's hub for a no-chart visitor (rank audit
    # 2026-12, deps._public_yearly): two more hrefs while that year is 2027. Date pinned to
    # December 2026 and the count a literal (1 grid + the header's list under Today + its Menu panel + footer), never read back from
    # deps._public_yearly: a feature switched off would then expect its own absence.
    from astro_ai.routes import deps
    import datetime

    class _Dec2026(datetime.date):
        @classmethod
        def today(cls):
            return cls(2026, 12, 19)

    monkeypatch.setattr(deps, "date", _Dec2026)
    n = 4
    en = client.get("/rashifal")
    assert en.status_code == 200 and en.text.count(f'href="{PATH}"') == n
    assert f'href="/hi{PATH}"' not in en.text
    hi = client.get("/hi/rashifal")
    assert hi.status_code == 200 and hi.text.count(f'href="/hi{PATH}"') == n
    assert f'href="{PATH}"' not in hi.text


if __name__ == "__main__":
    _main()
