"""Turn where the slow planets are into a story for one Moon sign, for any stretch of time (owner, 2026-12-26).

    facts (positions) -> meanings (`rashi_story_text.CELL`) -> how they combine (`state_of`, `rank`) -> a story

The story keeps one order: a headline, the year in short, work, money, home, the dates to know, what to do, and what it
is all based on. Nothing here names a sign or a year: the caller gives a `Period`, and every sentence is chosen by the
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

from astro_ai.rashi_story_text import CELL, EN, HI, HOUSE, LOOK, MATTERS, PLANET, RESULT, SAY, SOFT, STATE

LANGS = {"en": EN, "hi": HI}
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
    on = house == 1
    return {"in_house": (f"{'on' if on else 'in'} {en}", f"{hi} में"), "matters": (MATTERS[house], "")}


def _ordinal(n: int) -> str:
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


# --------------------------------------------------------------------------- the story

def story(moon: int, positions: Sky, period: Period) -> list[Block]:
    """The blocks of one sign's story, in reading order, each sentence carrying its facts in both languages."""
    if not 0 <= moon < 12:
        raise ValueError(f"moon sign index out of range: {moon}")
    ws = windows(moon, positions, period)
    best, hard = _best_and_hard(ws)
    told: set[tuple[str, int]] = set()      # positions whose line the reader has already met

    def spans_in(planet: str, house: int):
        return _spans(ws, lambda w: w.house[planet] == house)

    def houses_of(planet: str) -> list[int]:
        return list(dict.fromkeys(w.house[planet] for w in ws))

    def line(planet: str, house: int) -> Sentence:
        told.add((planet, house))
        return Sentence(CELL[planet, house]["line"], (f"{planet}:{house}",))

    def days(planet: str, house: int) -> int:
        return sum((b - a).days for a, b in spans_in(planet, house))

    saturn_long = max(houses_of("Saturn"), key=lambda h: days("Saturn", h))
    blocks: list[Block] = []

    # Headline: Saturn sets the tone, Jupiter's best house gives the turn, with the date it begins.
    lucky = [h for h in houses_of("Jupiter") if good("Jupiter", h)]
    tone = CELL["Saturn", saturn_long]["head"]
    if lucky:
        j = max(lucky, key=lambda h: max((b - a).days for a, b in spans_in("Jupiter", h)))
        a, b = max(spans_in("Jupiter", j), key=lambda s: s[1] - s[0])
        turn = CELL["Jupiter", j]["head"]
        start = a != period.start
        head = (f"{tone[EN]}, with {turn[EN]} {f'from {_day(a, EN)}' if start else _span(a, b, period, EN)}",
                f"{tone[HI]}, {'और' if good('Saturn', saturn_long) else 'पर'} {f'{_day(a, HI)} से' if start else _span(a, b, period, HI)} {turn[HI]}")
        headline = Sentence(head, (f"Saturn:{saturn_long}", f"Jupiter:{j}"))
    else:
        headline = Sentence(tone, (f"Saturn:{saturn_long}",))
    blocks.append(Block("head", ("", ""), ((("", ""), (headline,)),)))

    # The year in short: Saturn's long stay, Sade Sati, and a node no topic below will cover.
    share = days("Saturn", saturn_long) / (period.end - period.start).days
    span = _say("all" if share == 1 else "most" if share > 0.5 else "part", {"noun": period.noun})
    opening = [Sentence(_say("spends", {"span": span, **_place(saturn_long)}), (f"Saturn:{saturn_long}",)),
               line("Saturn", saturn_long)]
    sade = _spans(ws, lambda w: w.house["Saturn"] in SADE_SATI)
    sade_facts = tuple(f"Saturn:{h}" for h in houses_of("Saturn"))
    if sade:
        whole = sade == [(period.start, period.end)]
        opening.append(Sentence(_say("ss_all" if whole else "ss_part", {"when": _when(sade, period)}), sade_facts))
    else:
        opening.append(Sentence(_say("ss_none", {"name": period.name}), sade_facts))
    topic_houses = {h for _, hs in TOPICS for h in hs}
    for node in ("Rahu", "Ketu"):
        opening += [line(node, h) for h in houses_of(node) if h not in topic_houses]
    blocks.append(Block("text", ("", ""), ((("", ""), tuple(opening)),)))

    # Work, money, home: who sits there, then who looks at it.
    for title, houses in TOPICS:
        said: list[Sentence] = []
        for planet in ("Rahu", "Ketu", *MOVERS):
            for h in (h for h in houses_of(planet) if h in houses and (planet, h) not in told):
                spans, sentence = spans_in(planet, h), line(planet, h)
                if spans != [(period.start, period.end)]:
                    when, words = _when(spans, period), sentence.text
                    sentence = Sentence(_say("dated", {"When": (_cap(when[EN]), ""), "when": ("", when[HI]),
                                                       "line": (words[EN][:1].lower() + words[EN][1:], words[HI])}),
                                        sentence.facts)
                said.append(sentence)
        for planet in ("Jupiter", "Saturn"):
            # One look per planet and topic, the one that lasts longest; the weightier house wins a tie.
            looks = [(h, _spans(ws, lambda w: h in looks_at(planet, w.house[planet]))) for h in houses if (planet, h) in LOOK]
            h, spans = max(looks, key=lambda x: sum((b - a).days for a, b in x[1]))
            if spans:
                when = _when(spans, period)
                text = tuple(LOOK[planet, h][lang].format(when=when[lang]) for lang in (EN, HI))
                said.append(Sentence(text, (f"{planet}>{h}",)))
        if not said:
            said.append(Sentence(SAY["quiet"], tuple(f"{p}:{h}" for p in PLANETS for h in houses_of(p))))
        blocks.append(Block("text", SAY[title], ((("", ""), tuple(said)),)))

    # The dates: what moves, what it adds up to, and which stretch is the open or the demanding one.
    rows, last_state = [], ""
    for i, w in enumerate(ws):
        said = []
        for planet in (("Jupiter",) if i == 0 else tuple(p for p in w.moved if p in MOVERS)):
            h = w.house[planet]
            before = [x.house[planet] for x in ws[:i]]
            key = ("starts" if i == 0 else "onto_moon" if (planet, h) == ("Saturn", 1)
                   else "off_moon" if planet == "Saturn" and before[-1] == 1 else "returns" if h in before else "moves")
            said.append(Sentence(_say(key, {"planet": PLANET[planet], "noun": period.noun, **_place(h)}), (f"{planet}:{h}",)))
            if (planet, h) not in told:
                said.append(line(planet, h))
        for node in (p for p in w.moved if p not in MOVERS):
            h = w.house[node]
            said.append(Sentence(_say("moves", {"planet": PLANET[node], **_place(h)}), (f"{node}:{h}",)))
        state, facts = state_of(w)
        if w is hard:
            said.append(Sentence(_say("hard", {"name": period.name}), facts))
            if w.house["Saturn"] != saturn_long:
                said.append(Sentence(CELL["Saturn", w.house["Saturn"]]["do"], (f"Saturn:{w.house['Saturn']}",)))
        elif state != last_state:
            said.append(Sentence(STATE[state], facts))
        if w is best:
            said.append(Sentence(_say("best", {"name": period.name}), facts))
            lift = "Jupiter" if good("Jupiter", w.house["Jupiter"]) else "Saturn"
            if (lift, w.house[lift]) != ("Saturn", saturn_long):
                said.append(Sentence(CELL[lift, w.house[lift]]["do"], (f"{lift}:{w.house[lift]}",)))
        last_state = state
        lead = tuple(_cap(_span(w.start, w.end, period, lang).removeprefix("from " if w.end != period.end else ""))
                     for lang in (EN, HI))
        rows.append((lead, tuple(said)))
    if len(ws) > 1:
        blocks.append(Block("list", SAY["h_dates"], tuple(rows)))

    # What to do: three things, from Saturn's long stay, the nodes' house, and the open stretch.
    todo = [Sentence(CELL["Saturn", saturn_long]["do"], (f"Saturn:{saturn_long}",)),
            Sentence(CELL["Rahu", ws[0].house["Rahu"]]["do"], (f"Rahu:{ws[0].house['Rahu']}",))]
    if best:
        todo.append(Sentence(_say("wait", {"span": _weeks(best, period)}), state_of(best)[1]))
    blocks.append(Block("list", SAY["h_do"], tuple((("", ""), (s,)) for s in todo)))

    # Whose reading it is, and every position it rests on.
    facts = []
    for planet in PLANETS:
        for h in houses_of(planet):
            cell = (planet if planet in MOVERS else "nodes", h)
            facts.append((("", ""), (Sentence(_say("fact_soft" if cell in SOFT else "fact", {
                "planet": PLANET[planet], "nth": (_ordinal(h), str(h)), "when": _when(spans_in(planet, h), period),
                "verdict": SAY["good" if good(planet, h) else "not_good"], "result": RESULT[cell]}), (f"{planet}:{h}",)),)))
    everything = tuple(f"{p}:{h}" for p in PLANETS for h in houses_of(p))
    facts.append((("", ""), (Sentence(SAY["looks_note"], everything),)))
    blocks.append(Block("note", ("", ""), ((("", ""), (Sentence(SAY["ours"], everything),)),)))
    blocks.append(Block("basis", SAY["basis"], tuple(facts)))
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
    """The story as the site shows it; `key` is its anchor on the page ("aries-2027"). Each sentence carries its facts in `data-f`, so a check can read the page itself."""
    n = LANGS[lang]

    def sentences(ss: tuple[Sentence, ...]) -> str:
        return " ".join(f'<span data-f="{html.escape(" ".join(s.facts))}">{html.escape(s.text[n], quote=False)}</span>' for s in ss)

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
                    *("  <li>" + (f"<strong>{lead[n]}:</strong> " if lead[n] else "") + f"{sentences(ss)}</li>" for lead, ss in b.items),
                    "</ul>"]
        else:
            cls = {"head": ' class="font-semibold text-bhagya-ink"', "note": ' class="text-sm text-bhagya-muted"'}.get(b.kind, "")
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
            out.append((f"{lead[n]}: " if lead[n] else "") + " ".join(s.text[n] for s in ss))
    return "\n".join(out)
