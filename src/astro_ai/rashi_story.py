"""Turn where the slow planets are into a story for one Moon sign, for any stretch of time (owner, 2026-12-26).

    facts (positions) -> meanings (`rashi_story_text.CELL`) -> how they combine (`state_of`, `rank`) -> a story

The story keeps one order: a headline, the year in short with the one idea the rest comes back to, Rahu and Ketu as one pair, work,
money, home, the dates to know (each stretch tied to the one before or after it), what to do, and what it is all based on.
Nothing here names a sign or a year: the caller gives a `Period`, and every sentence is chosen by the
positions in it. A `Sentence` cannot be built without the facts it rests on, and each fact is a position this module
computed, so "why does it say that?" always has an answer.

WHAT IS OURS. The classical table rates one planet in one house. Saying what several positions add up to is our own
reading (docs/decisions/2026-12-26-joined-rashi-story.md); `story()` always ends with the line that says so.

COST. No model call, no storage read. The 2027 page includes the output as files (`scripts/build_rashi_story.py`), so a
visit computes nothing. A monthly or daily story would call `story()` with a shorter `Period`; see the decision file for
what that still needs.
"""
from __future__ import annotations

import html
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from astro_ai.rashi_story_text import (CELL, EFFECT, EN, HI, HOUSE, HOUSE_RULES, MATTER, PAIR, PART, PLANET,
                                       PLANET_RULES, RESULT, SAY, SOFT, STATE)

LANGS = {"en": EN, "hi": HI}
STOP = (".", "।")
SLUGS = ("aries", "taurus", "gemini", "cancer", "leo", "virgo", "libra", "scorpio", "sagittarius", "capricorn",
         "aquarius", "pisces")
PLANETS = ("Saturn", "Jupiter", "Rahu", "Ketu")
MOVERS = ("Saturn", "Jupiter")
# vedic_reference.md section 2A, the same rows chart._GOCHAR_BENEFIC_HOUSES holds (a test compares the two).
GOOD = {"Saturn": frozenset({3, 6, 11}), "Jupiter": frozenset({2, 5, 7, 9, 11}),
        "Rahu": frozenset({3, 6, 11}), "Ketu": frozenset({3, 6, 11})}
# aspects.md: houses a planet looks at, counting its own as the 1st. The nodes' only look falls on each other.
LOOKS = {"Saturn": (3, 7, 10), "Jupiter": (5, 7, 9)}
# Topic -> the houses it is read from, in order of weight (houses.md). Houses 1, 3, 5, 8 and 9 belong to no topic, so a
# planet there is told in the opening or under its date.
TOPICS = (("h_work", (10, 6)), ("h_money", (2, 11, 12)), ("h_home", (4, 7)))
SADE_SATI = (12, 1, 2)
_IST = ZoneInfo("Asia/Kolkata")
_MONTHS = (("January", "जनवरी"), ("February", "फ़रवरी"), ("March", "मार्च"), ("April", "अप्रैल"), ("May", "मई"),
           ("June", "जून"), ("July", "जुलाई"), ("August", "अगस्त"), ("September", "सितंबर"), ("October", "अक्टूबर"),
           ("November", "नवंबर"), ("December", "दिसंबर"))


@dataclass(frozen=True)
class Period:
    """`end` is the first day after the period. `name` is how a sentence calls it ("2027"), `noun` the kind of stretch."""

    start: date
    end: date
    name: tuple[str, str]
    noun: tuple[str, str]
    whole: tuple[str, str]


def year(y: int) -> Period:
    return Period(date(y, 1, 1), date(y + 1, 1, 1), (str(y), str(y)), ("year", "साल"), ("all year", "पूरे साल"))


@dataclass(frozen=True)
class Stay:
    """One planet in one sign, from `start` until the day before `end`, cut to the period."""

    start: date
    end: date
    sign: int


Sky = dict[str, tuple[Stay, ...]]


@dataclass(frozen=True)
class Sentence:
    text: tuple[str, str]
    facts: tuple[str, ...]

    def __post_init__(self):
        if not self.facts:
            raise ValueError(f"a sentence with no fact behind it: {self.text[EN]!r}")
        if not all(self.text):
            raise ValueError(f"a sentence missing one language: {self.text!r}")


@dataclass(frozen=True)
class Block:
    """`title` is empty for running text. `lead` is a bold opening (a date range) for one list item."""

    kind: str
    title: tuple[str, str]
    items: tuple[tuple[tuple[str, str], tuple[Sentence, ...]], ...]


# --------------------------------------------------------------------------- the sky

def sky(period: Period) -> Sky:
    """Where each slow planet is through `period`: Lahiri sidereal, true node, Indian dates, as the whole site reckons."""
    import swisseph as swe

    from astro_ai.chart import _sid_calc_ut

    bodies = {"Saturn": swe.SATURN, "Jupiter": swe.JUPITER, "Rahu": swe.TRUE_NODE}

    def sign(when: datetime, body: int) -> int:
        utc = when.astimezone(ZoneInfo("UTC"))
        jd = swe.julday(utc.year, utc.month, utc.day, utc.hour + utc.minute / 60)
        return int(_sid_calc_ut(jd, body)[0][0] // 30) % 12

    def midnight(d: date) -> datetime:
        return datetime(d.year, d.month, d.day, tzinfo=_IST)

    out: Sky = {}
    for name, body in bodies.items():
        stays, start, here, d = [], period.start, sign(midnight(period.start), body), period.start
        while d < period.end:
            nxt = d + timedelta(days=1)
            there = sign(midnight(nxt), body)
            # The planet changed sign during day `d`, so the new stay is dated `d`, as every date on the site is.
            if there != here and nxt < period.end:
                if start < d:       # a change on the opening day leaves no stay behind it
                    stays.append(Stay(start, d, here))
                start, here = d, there
            d = nxt
        out[name] = tuple([*stays, Stay(start, period.end, here)])
    out["Ketu"] = tuple(Stay(s.start, s.end, (s.sign + 6) % 12) for s in out["Rahu"])
    return out


# --------------------------------------------------------------------------- facts for one Moon sign

@dataclass(frozen=True)
class Window:
    """A stretch in which no slow planet changes house. `moved` names the planets that changed as it began."""

    start: date
    end: date
    house: dict[str, int]
    moved: tuple[str, ...]


def house_from(moon: int, sign: int) -> int:
    return (sign - moon) % 12 + 1


def looks_at(planet: str, house: int) -> tuple[int, ...]:
    return tuple((house - 1 + n - 1) % 12 + 1 for n in LOOKS.get(planet, ()))


def windows(moon: int, positions: Sky, period: Period) -> list[Window]:
    cuts = sorted({s.start for stays in positions.values() for s in stays} | {period.start})
    out: list[Window] = []
    for start, end in zip(cuts, [*cuts[1:], period.end]):
        house = {p: house_from(moon, next(s.sign for s in positions[p] if s.start <= start < s.end)) for p in PLANETS}
        moved = tuple(p for p in PLANETS if out and out[-1].house[p] != house[p])
        out.append(Window(start, end, house, moved))
    return out


def good(planet: str, house: int) -> bool:
    return house in GOOD[planet]


def state_of(w: Window) -> tuple[str, tuple[str, ...]]:
    """What Saturn and Jupiter add up to, and the facts that say so."""
    s, j = w.house["Saturn"], w.house["Jupiter"]
    facts = (f"Saturn:{s}", f"Jupiter:{j}")
    if good("Saturn", s) and good("Jupiter", j):
        return "both_good", facts
    if good("Saturn", s):
        return "saturn_good", facts
    if good("Jupiter", j):
        if s in looks_at("Jupiter", j):
            return "jupiter_good_relief", (*facts, f"Jupiter>{s}")
        return "jupiter_good", facts
    if s in looks_at("Jupiter", j):
        return "relief_saturn", (*facts, f"Jupiter>{s}")
    if 1 in looks_at("Jupiter", j):
        return "relief_moon", (*facts, "Jupiter>1")
    return "both_hard", facts


def rank(w: Window) -> int:
    """Orders the stretches of ONE sign against each other; never printed and never compared between signs.

    Two for each of Saturn and Jupiter in a house the table favours, one for each node, one more where Jupiter looks at
    the Moon sign or at Saturn (aspects.md: "significantly protected"), one less while Saturn is on the Moon sign, which
    stands for the mind (vedic_reference.md section 2.7.1)."""
    s, j = w.house["Saturn"], w.house["Jupiter"]
    looked = looks_at("Jupiter", j)
    return (2 * good("Saturn", s) + 2 * good("Jupiter", j) + good("Rahu", w.house["Rahu"]) + good("Ketu", w.house["Ketu"])
            + (1 in looked or s in looked) - (s == 1))


def _best_and_hard(ws: list[Window]) -> tuple[Window | None, Window | None]:
    """The most open and the most demanding stretch: the longest one when several rank the same. Either is left out when
    the positions do not earn the word: an open stretch needs Saturn or Jupiter well placed, a demanding one neither."""
    def longest(value):
        return max((w for w in ws if rank(w) == value), key=lambda w: (w.end - w.start, w.start))

    ranks = {rank(w) for w in ws}
    if len(ranks) < 2:
        return None, None
    best, hard = longest(max(ranks)), longest(min(ranks))
    open_enough = good("Saturn", best.house["Saturn"]) or good("Jupiter", best.house["Jupiter"])
    hard_enough = not (good("Saturn", hard.house["Saturn"]) or good("Jupiter", hard.house["Jupiter"]))
    return (best if open_enough else None), (hard if hard_enough else None)


def _spans(ws: list[Window], test) -> list[tuple[date, date]]:
    """The stretches in which `test(window)` holds, neighbours joined."""
    out: list[tuple[date, date]] = []
    for w in ws:
        if test(w):
            if out and out[-1][1] == w.start:
                out[-1] = (out[-1][0], w.end)
            else:
                out.append((w.start, w.end))
    return out


# --------------------------------------------------------------------------- saying dates and houses

def _day(d: date, lang: int) -> str:
    return f"{d.day} {_MONTHS[d.month - 1][lang]}"


def _span(start: date, end: date, period: Period, lang: int) -> str:
    if start == period.start and end == period.end:
        return period.whole[lang]
    if start == period.start:
        return (f"until {_day(end, EN)}", f"{_day(end, HI)} तक")[lang]
    if end == period.end:
        return (f"from {_day(start, EN)}", f"{_day(start, HI)} से")[lang]
    return (f"from {_day(start, EN)} to {_day(end, EN)}", f"{_day(start, HI)} से {_day(end, HI)} तक")[lang]


def _when(spans: list[tuple[date, date]], period: Period) -> tuple[str, str]:
    en, hi = ([_span(a, b, period, lang) for a, b in spans] for lang in (EN, HI))
    return (" and ".join(en) if len(en) < 3 else f"{', '.join(en[:-1])} and {en[-1]}",
            " और ".join(hi) if len(hi) < 3 else f"{', '.join(hi[:-1])} और {hi[-1]}")


def _weeks(w: Window, period: Period) -> tuple[str, str]:
    if w.start == period.start:
        return f"the weeks before {_day(w.end, EN)}", f"{_day(w.end, HI)} से पहले के हफ़्तों"
    if w.end == period.end:
        return f"the weeks after {_day(w.start, EN)}", f"{_day(w.start, HI)} के बाद के हफ़्तों"
    return f"{_day(w.start, EN)} to {_day(w.end, EN)}", f"{_day(w.start, HI)} से {_day(w.end, HI)} के समय"


def _cap(text: str) -> str:
    return text[:1].upper() + text[1:]


def _say(key: str, both: dict[str, tuple[str, str]] | None = None) -> tuple[str, str]:
    """Fill a phrase of SAY (or a pair given as is) in both languages from {slot: (english, hindi)}."""
    pair = SAY[key]
    return tuple(pair[lang].format(**{k: v[lang] for k, v in (both or {}).items()}) for lang in (EN, HI))  # type: ignore[return-value]


def _place(house: int) -> dict[str, tuple[str, str]]:
    en, hi = HOUSE[house]
    return {"in_house": (f"{'on' if house == 1 else 'in'} {en}", f"{hi} में"),
            "into": (f"{'onto' if house == 1 else 'into'} {en}", "")}


def _fill(pair: tuple[str, str], both: dict[str, tuple[str, str]]) -> tuple[str, str]:
    return tuple(pair[lang].format(**{k: v[lang] for k, v in both.items()}) for lang in (EN, HI))  # type: ignore[return-value]


def _days(spans: list[tuple[date, date]]) -> int:
    return sum((b - a).days for a, b in spans)


def _part(spans: list[tuple[date, date]], period: Period) -> str:
    """When, as a listener says it: the key of PART for the stretch that lasts longest."""
    total = (period.end - period.start).days
    share = _days(spans) / total
    if share > 0.97:
        return "all"
    if share >= 0.6:
        return "most"
    a, b = max(spans, key=lambda s: s[1] - s[0])
    start, end = (a - period.start).days / total, (b - period.start).days / total
    return "start" if end <= 0.2 else "end" if start >= 0.8 else "first" if end <= 0.55 else "second" if start >= 0.45 else "middle"


def _part_words(spans: list[tuple[date, date]], period: Period) -> tuple[str, str]:
    """PART as it sits in an EFFECT clause: after it in English, before it in Hindi. "Mainly" when a shorter stretch exists
    besides the one named."""
    key = _part(spans, period)
    en, hi = _fill(PART[key], {"noun": period.noun})
    if len(spans) > 1 and key not in ("all", "most"):
        en, hi = _fill(SAY["mainly"], {"part": (en, hi)})
        return en, f"{hi} "
    return f" {en}", f"{hi} "


def _parts_words(spans: list[tuple[date, date]], period: Period) -> dict[str, tuple[str, str]]:
    """Each stretch in PART words, "in the first half and again towards the end": as is, and to open an English sentence."""
    keys = list(dict.fromkeys(_part([s], period) for s in spans))
    words = _fill(PART[keys[0]], {"noun": period.noun})
    for key in keys[1:]:
        words = _say("again", {"one": words, "two": _fill(PART[key], {"noun": period.noun})})
    return {"when": words, "When": (_cap(words[EN]), words[HI])}


def _ordinal(n: int) -> str:
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def _link(planet: str, ws: list[Window], i: int, period: Period) -> Sentence | None:
    """What ties the stretch that begins with `planet` moving to another one: the day it comes back to the house it left, or,
    when Jupiter simply goes on, what the stretch before brings into this one. A return says so itself (`back`)."""
    left, now = ws[i - 1].house[planet], ws[i].house[planet]
    if now in [w.house[planet] for w in ws[:i]]:
        return None
    facts = (f"{planet}:{left}", f"{planet}:{now}")
    back = next((w for w in ws[i:] if w.house[planet] == left), None)
    if back:
        key = f"{planet}_back" + ("_good" if good(planet, left) else "_both" if planet == "Jupiter" and not good(planet, now) else "")
        return Sentence(_say(key, {"matter": MATTER[left], "day": (_day(back.start, EN), _day(back.start, HI))}), facts)
    if planet == "Jupiter" and now == left % 12 + 1:
        return Sentence(CELL[planet, now]["carry"], facts)
    return None


# --------------------------------------------------------------------------- the story

def story(moon: int, positions: Sky, period: Period) -> list[Block]:
    """The blocks of one sign's story, in reading order, each sentence carrying its facts in both languages.

    One idea runs through it: the `thread` of Saturn's longest stay. The opening states it, the topic it belongs to says
    so, the stretch in which Saturn comes back picks it up, and the advice begins with it."""
    if not 0 <= moon < 12:
        raise ValueError(f"moon sign index out of range: {moon}")
    ws = windows(moon, positions, period)
    best, hard = _best_and_hard(ws)
    noun = {"noun": period.noun}

    def spans_in(planet: str, house: int):
        return _spans(ws, lambda w: w.house[planet] == house)

    def houses_of(planet: str) -> list[int]:
        return list(dict.fromkeys(w.house[planet] for w in ws))

    def words(planet: str, house: int, key: str) -> Sentence:
        return Sentence(_fill(CELL[planet, house][key], noun), (f"{planet}:{house}",))

    saturn_long = max(houses_of("Saturn"), key=lambda h: _days(spans_in("Saturn", h)))
    saturn_fact = (f"Saturn:{saturn_long}",)
    everything = tuple(f"{p}:{h}" for p in PLANETS for h in houses_of(p))
    blocks: list[Block] = []

    # Headline: Saturn sets the tone, Jupiter's best house gives the turn, with the date it begins.
    lucky = [h for h in houses_of("Jupiter") if good("Jupiter", h)]
    tone = words("Saturn", saturn_long, "head").text
    light: Sentence | None = None
    if lucky:
        j = max(lucky, key=lambda h: max((b - a).days for a, b in spans_in("Jupiter", h)))
        spans = spans_in("Jupiter", j)
        a, b = max(spans, key=lambda s: s[1] - s[0])
        turn = CELL["Jupiter", j]["head"]
        when = ((f"from {_day(a, EN)}", f"{_day(a, HI)} से") if a != period.start else
                (_span(a, b, period, EN), _span(a, b, period, HI)))
        kind = good("Saturn", saturn_long)
        headline = Sentence((f"{tone[EN]}, with {turn[EN]} {when[EN]}",
                             f"{tone[HI]}, {'और' if kind else 'पर'} {when[HI]} {turn[HI]}"), (*saturn_fact, f"Jupiter:{j}"))
        again = a != spans[0][0]
        light = Sentence(_say(f"{'more' if kind else 'light'}_{'returns' if again else 'comes'}",
                              {"when": when, "gift": CELL["Jupiter", j]["gift"]}), (*saturn_fact, f"Jupiter:{j}"))
    else:
        headline = Sentence(tone, saturn_fact)
    blocks.append(Block("head", ("", ""), ((("", ""), (headline,)),)))

    # The year in short: Saturn's long stay, the thread, Sade Sati; then a node no topic below covers, and the lighter side.
    share = _days(spans_in("Saturn", saturn_long)) / (period.end - period.start).days
    span = _say("all" if share == 1 else "most" if share > 0.5 else "part", noun)
    opening = [Sentence(_say("spends_moon" if saturn_long == 1 else "spends", {"span": span, **_place(saturn_long)}), saturn_fact),
               words("Saturn", saturn_long, "line"), words("Saturn", saturn_long, "thread")]
    sade = _spans(ws, lambda w: w.house["Saturn"] in SADE_SATI)
    sade_facts = tuple(f"Saturn:{h}" for h in houses_of("Saturn"))
    if sade:
        whole = sade == [(period.start, period.end)]
        opening.append(Sentence(_say("ss_all" if whole else "ss_part", {"when": _when(sade, period)}), sade_facts))
    else:
        opening.append(Sentence(_say("ss_none", {"name": period.name}), sade_facts))
    first = ws[0].house
    blocks.append(Block("text", ("", ""), ((("", ""), tuple(opening)),)))
    if light:
        blocks.append(Block("text", ("", ""), ((("", ""), (light,)),)))

    # Rahu and Ketu, one pair: what each side brings, then when Jupiter supports Rahu's side and when Saturn adds duty to it.
    r, k = first["Rahu"], first["Ketu"]
    nodes = (f"Rahu:{r}", f"Ketu:{k}")
    pair = [Sentence(_fill(PAIR[r]["open"], noun), nodes), words("Rahu", r, "line"),
            Sentence(_say("opposite", {"line": words("Ketu", k, "line").text}), nodes)]
    on_rahu = {p: _spans(ws, lambda w, p=p: w.house["Rahu"] == r and r in looks_at(p, w.house[p])) for p in MOVERS}
    for planet, key in (("Jupiter", "help"), ("Saturn", "duty")):
        if on_rahu[planet]:
            pair.append(Sentence(_fill(PAIR[r][key], _parts_words(on_rahu[planet], period)), (f"{planet}>{r}", f"Rahu:{r}")))
    blocks.append(Block("text", SAY["h_pair"], ((("", ""), tuple(pair)),)))

    # Work, money, home: how that part of life goes over the whole stretch. No dates: the list below has them.
    rested = False

    def untouched(houses: tuple[int, ...]) -> float:
        """The share of the period in which Saturn and Jupiter neither sit in these houses nor look at them."""
        free = _spans(ws, lambda w: not any(w.house[p] == h or h in looks_at(p, w.house[p])
                                            for p in MOVERS for h in houses if any(k[:2] == (p, h) for k in EFFECT)))
        return _days(free) / (period.end - period.start).days

    for title, houses in TOPICS:
        def effects(planet: str, tone_: str) -> tuple[int, list[tuple[date, date]], tuple[str, ...]] | None:
            """The longest effect of this kind on one of the topic's houses: from inside it, or by looking at it."""
            found = []
            for h in houses:
                if (planet, h, tone_) not in EFFECT:
                    continue
                inside = "help" if good(planet, h) else "strain"
                from_afar = "help" if planet == "Jupiter" else "strain"

                def holds(w: Window) -> bool:
                    here = w.house[planet] == h
                    return here and inside == tone_ or not here and h in looks_at(planet, w.house[planet]) and from_afar == tone_

                spans = _spans(ws, holds)
                if spans:
                    facts = tuple(dict.fromkeys(f"{planet}:{h}" if w.house[planet] == h else f"{planet}>{h}" for w in ws if holds(w)))
                    found.append((h, spans, facts))
            return max(found, key=lambda x: _days(x[1])) if found else None

        def clause(planet: str, tone_: str, hit) -> tuple[str, str]:
            return _fill(EFFECT[planet, hit[0], tone_], {"part": _part_words(hit[1], period)})

        said: list[Sentence] = []
        heart = saturn_long in houses
        if heart:
            said.append(Sentence(_say("heart_good" if good("Saturn", saturn_long) else "heart", noun), saturn_fact))
        s_help, s_strain = effects("Saturn", "help"), effects("Saturn", "strain")
        saturn = max((x for x in ((s_help, "help"), (s_strain, "strain")) if x[0]), key=lambda x: _days(x[0][1]), default=None)
        j_help, j_strain = effects("Jupiter", "help"), effects("Jupiter", "strain")

        def joined(key: str, **both) -> tuple[str, str]:
            en, hi = _say(key, both)
            return _cap(en), hi

        if saturn and j_help:
            hit, tone_ = saturn
            one, facts = clause("Saturn", tone_, hit), (*hit[2], *j_help[2])
            if tone_ == "strain" and hit[0] == j_help[0]:
                said.append(Sentence(joined("eases", a=one, part=_part_words(j_help[1], period)), facts))
            else:
                said.append(Sentence(joined("but" if tone_ == "strain" else "and", a=one, b=clause("Jupiter", "help", j_help)), facts))
        elif j_help and j_strain and _part(j_help[1], period) == _part(j_strain[1], period):
            said.append(Sentence(joined("though", a=clause("Jupiter", "help", j_help),
                                        b=_fill(EFFECT["Jupiter", j_strain[0], "strain"], {"part": ("", "")})),
                                 (*j_help[2], *j_strain[2])))
            j_strain = None
        elif saturn or j_help:
            planet, tone_, hit = ("Saturn", saturn[1], saturn[0]) if saturn else ("Jupiter", "help", j_help)
            said.append(Sentence(joined("alone", a=clause(planet, tone_, hit)), hit[2]))
        if j_strain:
            said.append(Sentence(joined("alone", a=clause("Jupiter", "strain", j_strain)), j_strain[2]))
        if not said and {r, k} & set(houses):
            said.append(Sentence(SAY["told_above"], nodes))
        elif not said:
            said.append(Sentence(_say("quiet", noun), everything))
        elif len(said) == 1 and not rested and untouched(houses) >= 0.3:
            said.append(Sentence(_say("rest", noun), everything))
            rested = True
        blocks.append(Block("text", SAY[title], ((("", ""), tuple(said)),)))

    # The dates: what each stretch may feel like and what to do in it. Its name in a few words follows the dates.
    rows, used = [], set()
    for i, w in enumerate(ws):
        said = []
        movers = ("Jupiter",) if i == 0 else tuple(p for p in w.moved if p in MOVERS)
        for planet in movers:
            h = w.house[planet]
            before = [x.house[planet] for x in ws[:i]]
            if planet == "Saturn" and before[-1] == 1:
                said.append(Sentence(SAY["off_moon"], ("Saturn:1",)))
            place = {"planet": PLANET[planet], **_place(h), **noun}
            said.append(words(planet, h, "back") if h in before else
                        Sentence(_fill(CELL[planet, h]["enter"], {"arrives": _say("starts" if i == 0 else "moves", place), **noun}),
                                 (f"{planet}:{h}",)))
        for node in (p for p in w.moved if p not in MOVERS):
            line = words(node, w.house[node], "line")
            said.append(Sentence(_say("node_moves", {"line": line.text}), line.facts))
        state, facts = state_of(w)
        # What keeps the best stretch open is often a planet that has not just moved: say what it is good for.
        lift = next((p for p in ("Jupiter", "Saturn") if w is best and good(p, w.house[p]) and p not in movers), None)
        if lift and not any(good(p, w.house[p]) for p in movers):
            said.insert(1 if movers == ("Saturn",) and len(said) > 1 else 0, words(lift, w.house[lift], "best"))
        elif w is hard:
            said.append(Sentence(SAY["hard_relief" if state == "relief_saturn" else "hard"], facts))
        else:
            n = next((n for n in range(len(STATE[state])) if (state, n) not in used), None)
            if n is not None:
                used.add((state, n))
                said.append(Sentence(STATE[state][n], facts))
        said += [link for planet in movers if i and (link := _link(planet, ws, i, period))]
        tag = (SAY["tag_best"] if w is best else SAY["tag_hard"] if w is hard else
               CELL[movers[-1], w.house[movers[-1]]]["tag"] if movers else ("", ""))
        lead = tuple(_cap(_span(w.start, w.end, period, lang).removeprefix("from " if w.end != period.end else ""))
                     + (f": {tag[lang]}" if tag[lang] else "") for lang in (EN, HI))
        rows.append((lead, tuple(said)))
    if len(ws) > 1:
        blocks.append(Block("list", SAY["h_dates"], tuple(rows)))

    # What to do: three things, from Saturn's long stay, the nodes' houses, and the open stretch.
    todo = [words("Saturn", saturn_long, "do"), words("Rahu", first["Rahu"], "do")]
    if best:
        todo.append(Sentence(_say("wait", {"span": _weeks(best, period)}), state_of(best)[1]))
    blocks.append(Block("list", SAY["h_do"], tuple((("", ""), (s,)) for s in todo)))

    # Whose reading it is, and every position it rests on, with where the planets look.
    basis = [(("", ""), tuple(Sentence(_say("stands_for", {"planet": PLANET[p], "rules": PLANET_RULES[p]}),
                                       tuple(f"{p}:{h}" for h in houses_of(p))) for p in PLANETS))]
    for planet in PLANETS:
        for h in houses_of(planet):
            cell = (planet if planet in MOVERS else "nodes", h)
            row = [Sentence(_say("fact_soft" if cell in SOFT else "fact", {
                "planet": PLANET[planet], "nth": (_ordinal(h), str(h)), "when": _when(spans_in(planet, h), period),
                "rules": HOUSE_RULES[h], "verdict": SAY["good" if good(planet, h) else "not_good"], "result": RESULT[cell]}), (f"{planet}:{h}",))]
            seen = sorted(looks_at(planet, h))
            if seen:
                row.append(Sentence(_say("fact_looks", {k: (_ordinal(x), str(x)) for k, x in zip("abc", seen)}),
                                    tuple(f"{planet}>{x}" for x in seen)))
            basis.append((("", ""), tuple(row)))
    basis.append((("", ""), (Sentence(SAY["pair_note"], nodes), *(
        Sentence(_say("pair_look", {"planet": PLANET[p], "when": _when(on_rahu[p], period)}), (f"{p}>{r}", f"Rahu:{r}"))
        for p in ("Jupiter", "Saturn") if on_rahu[p]))))
    basis.append((("", ""), (Sentence(SAY["looks_note"], everything),)))
    blocks.append(Block("note", ("", ""), ((("", ""), (Sentence(SAY["ours"], everything),)),)))
    blocks.append(Block("basis", SAY["basis"], tuple(basis)))
    return blocks


def known_facts(moon: int, positions: Sky, period: Period) -> set[str]:
    """Every fact id a sentence may cite: "Saturn:12" for a position, "Jupiter>10" for a look."""
    out = set()
    for w in windows(moon, positions, period):
        out |= {f"{p}:{h}" for p, h in w.house.items()}
        out |= {f"{p}>{h}" for p in MOVERS for h in looks_at(p, w.house[p])}
    return out


# --------------------------------------------------------------------------- HTML

_H4 = "font-semibold text-bhagya-ink mt-4 mb-1"
_SUMMARY = "cursor-pointer py-2 font-semibold text-bhagya-ink"


def to_html(blocks: list[Block], lang: str, key: str) -> str:
    """The story as the site shows it; `key` is its anchor on the page ("aries-2027"). The facts stay in
    `story()`, where the tests read them; the reader finds them in words under "What this is based on"."""
    n = LANGS[lang]

    def sentences(ss: tuple[Sentence, ...]) -> str:
        return html.escape(" ".join(s.text[n] for s in ss), quote=False)

    out = [f'<div class="rashi-story scroll-mt-20" id="{key}" lang="{lang}">']
    for b in blocks:
        if b.kind == "basis":
            out += ['<details class="mb-2">', f'<summary class="{_SUMMARY}">{b.title[n]}</summary>', "<ul>",
                    *(f"  <li>{sentences(ss)}</li>" for _, ss in b.items), "</ul>", "</details>"]
            continue
        if b.title[n]:
            out.append(f'<h4 class="{_H4}">{b.title[n]}</h4>')
        if b.kind == "list":
            out += ['<ul class="list-disc pl-6 space-y-2">',
                    *("  <li>" + (f"<strong>{lead[n]}{STOP[n]}</strong> " if lead[n] else "") + f"{sentences(ss)}</li>" for lead, ss in b.items),
                    "</ul>"]
        else:
            cls = {"head": ' class="font-semibold text-bhagya-ink"', "note": ' class="text-base text-bhagya-muted"'}.get(b.kind, "")
            out.append(f"<p{cls}>{sentences(b.items[0][1])}</p>")
    return "\n".join([*out, "</div>"]) + "\n"


def plain(blocks: list[Block], lang: str) -> str:
    """The story as plain text (samples, the similarity check, a message)."""
    n = LANGS[lang]
    out = []
    for b in blocks:
        if b.title[n]:
            out.append(b.title[n])
        for lead, ss in b.items:
            out.append((f"{lead[n]}{STOP[n]} " if lead[n] else "") + " ".join(s.text[n] for s in ss))
    return "\n".join(out)
