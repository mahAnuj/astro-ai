"""#1920: /learn/rashifal-2027/ states only houses, verdicts and dates that the ephemeris and the
Gochara table give.

The hub is outside every article-dates gate (`verify_learn_article_dates.py` gate 5 reads only
`gochar-*` files), so this module is the only thing standing between a typo in one of its 12 x 6
table cells and a published wrong date. It is the sibling of tests/test_gochar_2027_claims.py and
imports that module's HELPERS (never its tests), so there is one ephemeris scan and one set of
favourable houses in the repo, not two.

PROVENANCE. The table rows and the 12 sections in the template are the output of

    uv run python tests/test_rashifal_2027_claims.py

run on 2026-12-16 (swisseph 2.10.03, `chart._sid_calc_ut`, Lahiri sidereal, IST), then pasted into
`templates/learn/rashifal-2027.html`. Nothing was typed per cell. The tests below do not call the
emitter: each recomputes the house, the verdict and every change date from the ephemeris through
`_ingresses`/`_house_from` and compares them with what the PAGE says after parsing it, so a defect
in the emitter's wording or in a hand edit made later turns a test red. Three rows (Aries, Leo,
Pisces) are typed here independently, from the astro-auditor table in the #1920 ruling, so a bug
in the shared helpers cannot satisfy both the page and the oracle.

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
        if start is None:
            out.append(f"until {_full(end)}")
        elif end is None:
            out.append(f"from {_full(start)}")
        else:
            out.append(f"from {_full(start)} to {_full(end)}")
    return " and ".join(out)


def _verdict_sentence(planet: str, stretches: list[tuple], favourable: set[int], lead: str) -> str:
    groups: dict[int, list[tuple]] = {}
    for win, (_, house) in zip(_windows(stretches), stretches):
        groups.setdefault(house, []).append(win)
    clauses = [f"{_verdict(h, favourable)} in the {_ord(h)} house ({_when(w)})" for h, w in groups.items()]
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


def _section_html(i: int, hi_name: str) -> str:
    moon = ZODIAC[i]
    o = _oracle(moon)
    rahu, ketu = o["nodes"]
    p1 = _sade_sati_sentence(moon, o["Saturn"]) + _modern_sentence(o["Saturn"])
    p2 = (_verdict_sentence("Saturn", o["Saturn"], SATURN_FAVOURABLE, "The classical Gochara table") + " "
          + _verdict_sentence("Jupiter", o["Jupiter"], JUPITER_FAVOURABLE, "The same table") + " "
          + f"Rahu sits in Capricorn, the {_ord(rahu)} house from the Moon sign, and Ketu in Cancer, the "
            f"{_ord(ketu)}, all year (true node); the same table counts Rahu as "
            f"{_verdict(rahu, RAHU_FAVOURABLE)} and Ketu as {_verdict(ketu, RAHU_FAVOURABLE)}.")
    return f"<h3>{moon} / {SANSKRIT[i]} / {hi_name}</h3>\n<p>{p1}</p>\n<p>{p2}</p>"


def _hindi(i: int) -> str:
    from astro_ai.i18n import translate

    return translate("hi", f"rashi_name_{ZODIAC[i].lower()}")


def _main() -> None:
    print("<!-- TABLE ROWS -->")
    print("\n".join(_row_html(i, _hindi(i)) for i in range(12)))
    print("<!-- SECTIONS -->")
    print("\n\n".join(_section_html(i, _hindi(i)) for i in range(12)))


# --------------------------------------------------------------------------- page parsing

def _html(client) -> str:
    r = client.get(f"/learn/{SLUG}/")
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
    found = re.findall(r"<h3>(\w+) / (\w+) / ([^<]+)</h3>\s*<p>(.*?)</p>\s*<p>(.*?)</p>", page, re.S)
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
    reg = _registry_text(SLUG)
    for label, body in (("page", text), ("registry", reg)):
        for phrase in _UNSOURCED_PHRASES:
            assert phrase not in body, f"{label}: unsourced wording {phrase!r}"
        for rx in _BANNED:
            hit = re.search(rx, body, re.I)
            assert not hit, f"{label}: banned wording {hit.group(0)!r}"
    # The verdict is always the classical table's, never the page's: any sentence with the word names it.
    for moon, (p1, p2) in _sections(page).items():
        for sentence in re.split(r"(?<=[.!?]) ", f"{p1} {p2}"):
            if re.search(r"favourable", sentence):
                assert re.search(r"(?:classical Gochara|same) table counts", sentence), f"{moon}: {sentence!r}"
    # Same rule as the gochar page: a clause the table calls favourable carries no harm word, and an
    # unfavourable one no promise word. On the hub the clauses are the section sentences.
    for moon, (_, p2) in _sections(page).items():
        for m in re.finditer(r"\b(favourable|unfavourable) in the \d+\w\w house \([^)]*\)", p2):
            stems = _HARM_STEMS if m.group(1) == "favourable" else _PROMISE_STEMS
            for stem in stems:
                assert not re.search(rf"\b{stem}", m.group(0).lower()), (moon, m.group(0))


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
    # one contextual link to the gochar guide in the intro and one in "Where to go next", not twelve
    assert page.count(f'href="/learn/{GOCHAR}/"') == 2, page.count(f'href="/learn/{GOCHAR}/"')
    assert len(re.findall(r"<h3>", page)) == 12 and "<h2>The 12 Moon signs at a glance</h2>" in page
    a = _article(SLUG)
    assert a.title.startswith("Rashifal 2027") and a.category == "Concepts"
    assert len(a.seo_title) <= 60, len(a.seo_title)
    assert 100 <= len(a.seo_description) <= 160, len(a.seo_description)
    assert "Lahiri" in a.seo_description
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg" and (SRC / "static" / "learn" / SLUG / "hero.svg").is_file()
    from astro_ai.learn_registry import ARTICLES

    assert set(a.related) <= {x.slug for x in ARTICLES}, set(a.related) - {x.slug for x in ARTICLES}
    assert GOCHAR in a.related and len(a.faqs) == 3
    assert a.llm_summary == "" and SLUG not in (SRC / "chart.py").read_text(encoding="utf-8")
    ld = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]
    types = {d.get("@type") for d in ld}
    assert {"Article", "FAQPage"} <= types, types
    article = next(d for d in ld if d.get("@type") == "Article")
    assert f"/static/learn/{SLUG}/hero.svg" in json.dumps(article["image"])
    assert re.search(r"<lastmod>", client.get("/sitemap.xml").text) and f"/learn/{SLUG}/" in client.get("/sitemap.xml").text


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
    assert body.count(f'href="/learn/{SLUG}/"') == 1, "one contextual link from the gochar guide"


def test_rashifal_grid_links_the_hub_in_english_only(client, monkeypatch):
    """Each grid links its OWN language's hub (#1926): the Hindi hub exists now, so the Hindi grid links it,
    and never the English one. The name is kept: a mutation row names it. `/learn/rashifal-2027/` is a
    substring of `/hi/learn/rashifal-2027/`, so every count here is on the whole quoted href."""
    # The nav and footer also link the forecast year's hub for a no-chart visitor (rank audit
    # 2026-12, deps._public_yearly): two more hrefs while that year is 2027. Date pinned to
    # December 2026 and the count a literal (1 grid + nav + footer), never read back from
    # deps._public_yearly: a feature switched off would then expect its own absence.
    from astro_ai.routes import deps
    import datetime

    class _Dec2026(datetime.date):
        @classmethod
        def today(cls):
            return cls(2026, 12, 19)

    monkeypatch.setattr(deps, "date", _Dec2026)
    n = 3
    en = client.get("/rashifal")
    assert en.status_code == 200 and en.text.count(f'href="/learn/{SLUG}/"') == n
    assert f'href="/hi/learn/{SLUG}/"' not in en.text
    hi = client.get("/hi/rashifal")
    assert hi.status_code == 200 and hi.text.count(f'href="/hi/learn/{SLUG}/"') == n
    assert f'href="/learn/{SLUG}/"' not in hi.text


if __name__ == "__main__":
    _main()
