"""Chart-keyed lookup into `knowledge/remedies.md` (#399).

The natal prompt used to carry a nine-planet remedy list on EVERY call, whether
or not the chart had a planet that needed one. This module builds, instead, a
small `--- REMEDY RULES ---` block for only the planets the chart's own PLANET
DIGNITY block flags DEBILITATED or COMBUST — and nothing at all when there are
none. It is the first place runtime code reads `knowledge/`.

WHAT IS READ: remedies.md §5.1 (grain per planet) and §7.1 (deities per planet),
each a markdown table in a local file. No GCS, no dependency, parsed once.

WHAT NEVER REACHES THE MODEL: the book, the author, a chapter or a section mark.
The tables' cells carry them (the Venus grain cell names an author), and
natal.txt bans naming classical texts in prose, so the block is rendered from
the CELLS by `_render` below with every parenthetical stripped — never by
pasting a section. tests/test_knowledge_lookup.py holds a citation-ban regex
over every planet's block.

TWO KNOWN SIMPLIFICATIONS, both deliberate:
  * Keying remedies on DEBILITATED/COMBUST is a house convention. Nothing in
    remedies.md says a flagged planet is the one to remedy.
  * Deities are capped at three per planet, a token policy. The cell can hold
    five (Jupiter), so the block says "traditionally linked deities include",
    never "the deity" — the model is told these are options, not a prescription.

Sections are located by NUMBER PREFIX (`### 5.1`), never by full title: the §7.1
title contains an author's name, and a title match would break on a rename.
"""
from __future__ import annotations

import logging
import re
from collections.abc import Iterable, Sequence
from functools import lru_cache
from pathlib import Path

_log = logging.getLogger(__name__)

_REMEDIES_PATH = Path(__file__).parent / "knowledge" / "remedies.md"

#: Sun..Saturn, the order the old natal.txt remedy list used. The tie-break
#: within a tier — a house rule with no classical basis, but deterministic.
_PLANET_ORDER = ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn")
MAX_PLANETS = 3
MAX_DEITIES = 3

#: §12.1 of remedies.md forbids resolving the Venus cell into a named grain —
#: the source names none. The parsed cell carries the author's name in a
#: parenthetical, so the rendering is fixed here rather than derived.
_VENUS_GRAIN = "a whitish grain"

# Defence in depth for the rule above: if a future edit puts a book, author or
# chapter mark into a table cell itself (not in a parenthetical), the planet's
# line is dropped rather than shipped. "Narasimha" alone is a deity, not a ban.
_CITATION_RE = re.compile(
    r"\b(?:Rao|P\.V\.R\.|Raman|Parashara|BPHS|Phaladeepika|Jataka|Mansagari|"
    r"Chintamani|Chapter)\b|Ch\.|§|\("
)
_PAREN_RE = re.compile(r"\s*\([^)]*\)")


class RemedyTablesError(Exception):
    """remedies.md is missing, empty, or no longer has the tables we read."""


def _read_remedies() -> str:
    """The file's text. Its own function so a test can count the reads."""
    return _REMEDIES_PATH.read_text(encoding="utf-8")


def _section_rows(text: str, number: str) -> dict[str, str]:
    """{planet: cell} for the first markdown table under the `### <number>` heading.

    The section ends at the next heading. `### 5.1` must not also match
    `### 5.10`, hence the trailing whitespace-or-end in the pattern.
    """
    heading = re.compile(rf"^###\s+{re.escape(number)}(?:\s|$)")
    in_section = False
    rows: dict[str, str] = {}
    for line in text.splitlines():
        if heading.match(line):
            in_section = True
            continue
        if in_section and line.startswith("#"):
            break
        if not in_section or not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2 or cells[0] == "Planet" or set(cells[0]) <= {"-", ":", " "}:
            continue
        rows[cells[0]] = cells[1]
    return rows


@lru_cache(maxsize=1)
def _tables() -> tuple[dict[str, str], dict[str, str]]:
    """(grain cells, deity cells), parsed once. Raises RemedyTablesError.

    lru_cache does not cache an exception, so a failure is retried — and
    re-logged — on the next call rather than sticking until a restart.
    """
    try:
        text = _read_remedies()
    except (OSError, ValueError) as exc:  # ValueError: UnicodeDecodeError on non-UTF-8 bytes
        raise RemedyTablesError(f"cannot read {_REMEDIES_PATH.name}: {exc}") from exc
    grains = _section_rows(text, "5.1")
    deities = _section_rows(text, "7.1")
    if not grains or not deities:
        raise RemedyTablesError(
            f"{_REMEDIES_PATH.name} parsed to {len(grains)} grain rows (§5.1) and "
            f"{len(deities)} deity rows (§7.1); the layout this reads has changed"
        )
    return grains, deities


def _strip(cell: str) -> str:
    return _PAREN_RE.sub("", cell).strip()


def grain_for(planet: str) -> str | None:
    """The grain to name for `planet`, or None (Ketu has no §5.1 row)."""
    cell = _tables()[0].get(planet)
    if cell is None:
        return None
    if planet == "Venus":
        return _VENUS_GRAIN
    grain = _strip(cell)
    # Lower-cased: it is rendered mid-sentence, and the prompt tells the model
    # to name it exactly as the block gives it.
    return grain[:1].lower() + grain[1:] if grain else None


def deities_for(planet: str) -> list[str]:
    """Up to MAX_DEITIES deities for `planet`, in table order."""
    cell = _tables()[1].get(planet, "")
    names = [_strip(n) for n in cell.split(",")]
    return [n for n in names if n][:MAX_DEITIES]


def _is_weak(tags: Sequence[str]) -> str | None:
    """"DEBILITATED", "COMBUST" or None, testing by TOKEN.

    The COMBUST tag is "COMBUST (7.3° from Sun)" and a planet can carry both
    (they are joined with " — "), so neither equality nor a single `in` on the
    joined string is right. Debilitated wins when both are present: the planet
    is counted once, in the stronger tier.
    """
    tokens = {t.split(" (")[0].strip() for t in tags}
    if "DEBILITATED" in tokens:
        return "DEBILITATED"
    if "COMBUST" in tokens:
        return "COMBUST"
    return None


def select_planets(dignities: Iterable[tuple[str, Sequence[str]]]) -> list[str]:
    """The planets to give a remedy line, at most MAX_PLANETS.

    Debilitated first, then combust, then Sun..Saturn inside each tier. 7 of
    300 seeded charts have four weak planets, so the cap does bite, rarely.
    """
    tier = {"DEBILITATED": 0, "COMBUST": 1}
    weak = []
    for name, tags in dignities:
        kind = _is_weak(tags)
        if kind is not None and name in _PLANET_ORDER:
            weak.append((tier[kind], _PLANET_ORDER.index(name), name))
    return [name for _, _, name in sorted(weak)][:MAX_PLANETS]


def _render(planet: str) -> str:
    parts = []
    grain = grain_for(planet)
    if grain:
        parts.append(f"grain: {grain}")
    deities = deities_for(planet)
    if deities:
        parts.append("traditionally linked deities include " + ", ".join(deities))
    line = f"- {planet}: " + "; ".join(parts) if parts else ""
    if _CITATION_RE.search(line):
        _log.error("remedy line for %s carries a citation mark, dropped: %r", planet, line)
        return ""
    return line


def remedy_rules_for(dignities: Iterable[tuple[str, Sequence[str]]]) -> str:
    """The `--- REMEDY RULES ---` block for this chart, or "".

    `dignities` is (planet name, dignity tags) for the chart, as
    chart.planet_dignities yields them. "" means "no block": no planet is
    flagged, or remedies.md could not be read. The second is logged at ERROR
    and never raised — this is on the /kundli request path, and a reading
    with no remedy line is better than no reading.
    """
    planets = select_planets(dignities)
    if not planets:
        return ""
    try:
        _tables()
    except RemedyTablesError as exc:
        _log.error("remedy rules unavailable, natal reading goes out without them: %s", exc)
        return ""
    lines = [line for line in (_render(p) for p in planets) if line]
    if not lines:
        return ""
    return "--- REMEDY RULES ---\n" + "\n".join(lines)


# ---------------------------------------------------------------- Moon Gochara
#
# The Moon's per-house transit result, for the DAILY Rashifal (§2A-quinquies).
#
# WHY THIS EXISTS. `_gochara_block` told the model only a verdict -- "Moon in
# your 1st: favourable" -- and never what the Moon DOES there. The other eight
# grahas move a few times a year, so twelve readings were written from a set of
# facts that barely changed: measured for Aries over 15-21 Dec 2026, the area
# counts, the tone and the remedy were identical for seven days. The Moon
# crosses a house in about 2¼ days and is the only per-house result in Raman's
# chapter that makes today differ from yesterday.
#
# READ FROM THE FILE, NOT HARD-CODED (#399's rule). The table is the source of
# truth; a copy in Python is a second one, and the two drift. `remedies.md` is
# read the same way directly above.
#
# WHAT NEVER REACHES THE MODEL: the book, the author, the chapter. The caller
# renders the RESULT PHRASE only, and `_CITATION_RE` below is the same defence
# in depth the remedy block uses -- a row that somehow gained a citation is
# dropped rather than shipped.
_REFERENCE_PATH = Path(__file__).parent / "knowledge" / "vedic_reference.md"

#: The Moon's sub-table inside §2A-quinquies. Matched on the PLANET NAME, which
#: is the one part of that heading that cannot be renamed into something else --
#: unlike §7.1 above, whose title carries an author's name. The page and line
#: numbers in the rest of the heading are deliberately not matched: a re-extract
#: would change them and must not break this.
_MOON_HEADING = re.compile(r"^#####\s+The Moon\b")
_QUINQUIES_HEADING = re.compile(r"^####\s+2A-quinquies(?:\s|\.|$)")


def _read_reference() -> str:
    """The file's text. Its own function so a test can stub or count the reads."""
    return _REFERENCE_PATH.read_text(encoding="utf-8")


@lru_cache(maxsize=1)
def _moon_gochara_results() -> dict[int, str]:
    """{house 1-12: Raman's result phrase}. {} if the table cannot be read.

    FAILS CLOSED, AND FAILS QUIET. Every caller is a prompt builder, and a
    reading must never fail over a line that enriches it. An empty dict makes
    the caller drop its line, which is the designed degradation.

    ALL TWELVE OR NOTHING. A partial parse is the dangerous outcome: it would
    silently stop varying the reading for some rashis and not others, which
    looks like a model mood rather than a bug. If the table does not yield
    exactly houses 1..12 it is treated as unreadable.
    """
    try:
        text = _read_reference()
    except (OSError, ValueError) as exc:  # ValueError: a non-UTF-8 reference file
        _log.warning("moon gochara: cannot read %s: %s", _REFERENCE_PATH.name, exc)
        return {}

    rows: dict[int, str] = {}
    in_appendix = in_moon = False
    for line in text.splitlines():
        if _QUINQUIES_HEADING.match(line):
            in_appendix = True
            continue
        if in_appendix and _MOON_HEADING.match(line):
            in_moon = True
            continue
        if in_moon:
            # The Moon's table ends at the next heading of ANY level.
            if line.startswith("#"):
                break
            if not line.lstrip().startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 2 or not cells[0].isdigit():
                continue  # header row, or the |---| rule
            house = int(cells[0])
            result = cells[1].strip().strip('"').strip()
            if not result or _CITATION_RE.search(result):
                continue
            rows[house] = result

    if set(rows) != set(range(1, 13)):
        _log.warning(
            "moon gochara: §2A-quinquies yielded houses %s, not 1-12; "
            "the layout this reads has changed", sorted(rows))
        return {}
    return rows


def moon_gochara_result(house: int) -> str | None:
    """Raman's result for the Moon in `house` counted from the janma rashi.

    None when the house is out of range or the table is unreadable — the caller
    drops its prompt line and the reading goes out without it.
    """
    if not isinstance(house, int) or isinstance(house, bool) or not 1 <= house <= 12:
        return None
    return _moon_gochara_results().get(house)
