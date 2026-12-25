"""#2198: the Saturn-in-10th guide answers "which houses does Saturn in the 10th aspect".

Held: `knowledge/aspects.md` (Saturn aspects the 3rd, 7th, 10th from itself; Raman quoted for the 3rd and 10th);
`knowledge/houses.md` (the 12th, 4th and 7th house significations). Nothing held gives an age for this, so none is given.
Every test reads the real rendered route.
"""
from __future__ import annotations

import re

SLUG = "saturn-in-10th-house-career"
ASPECT_H2 = "Which houses does Saturn in the 10th aspect?"

_AGE = re.compile(r"\bage\s*\d|\bages\s*\d|\bby\s+\d\d\b|\byears?\s+old\b|\b\d\d\s*[-–]\s*\d\d\b", re.I)


def _plain(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def _html(client) -> str:
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    return r.text.split('<div class="callout callout-insight">', 1)[1]


def _section(html: str) -> str:
    start = html.index(ASPECT_H2)
    nxt = re.search(r"<h2", html[start + 5 :])
    return html[start : start + 5 + nxt.start()] if nxt else html[start:]


def test_the_aspect_h2_exists_once_and_names_the_12th_4th_7th(client):
    html = _html(client)
    assert html.count(f"<h2>{ASPECT_H2}</h2>") == 1
    body = _plain(_section(html))
    assert "aspects the 12th, 4th and 7th houses" in body
    assert "he does not aspect the 10th house he sits in" in body


def test_the_section_gives_no_age_and_no_harm_claim(client):
    body = _plain(_section(_html(client)))
    assert not _AGE.search(body), _AGE.search(body)
    assert "years" not in body.lower()


def test_the_section_keeps_the_hedge_and_the_raman_quote(client):
    body = _plain(_section(_html(client)))
    assert "is therefore not settled by the placement alone" in body
    assert "As a natural malefic his aspects are bad." in body
    assert "a practitioner's reading, not a rule the sources state" in body


def test_the_section_points_to_the_kundli_planetary_positions(client):
    html = _section(_html(client))
    assert '<a href="/kundli">free Kundli</a>' in html
    assert "Planetary positions" in html
