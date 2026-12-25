"""#2207: the Mercury remedies guide answers "which god to worship for Mercury" near the top.

Held: `knowledge/remedies.md` §7.1 (Rao's planet-to-deity mapping: Mercury is Vishnu, Narayana, Buddha).
Wednesday is this page's own practice, not stated as Rao's. Every test reads the real rendered route.
"""
from __future__ import annotations

import re

SLUG = "mercury-remedies"
GOD_H2 = "Which god to worship for Mercury?"
WHY_H2 = "Why Mercury remedies matter"


def _plain(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def _html(client) -> str:
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    return r.text


def _block(html: str) -> str:
    start = html.index(f"<h2>{GOD_H2}</h2>")
    return html[start : html.index(f"<h2>{WHY_H2}</h2>", start)]


def test_the_god_h2_exists_once_and_precedes_the_why_h2(client):
    html = _html(client)
    assert html.count(f"<h2>{GOD_H2}</h2>") == 1
    assert html.index(f"<h2>{GOD_H2}</h2>") < html.index(f"<h2>{WHY_H2}</h2>")


def test_the_block_names_the_three_deities(client):
    body = _plain(_block(_html(client)))
    for name in ("Vishnu", "Narayana", "Buddha"):
        assert name in body, name


def test_the_block_links_to_an_anchor_that_exists(client):
    html = _html(client)
    assert 'href="#deity-propitiation-for-mercury"' in _block(html)
    assert 'id="deity-propitiation-for-mercury"' in html


def test_the_dasha_h3_is_retitled(client):
    assert "Mercury Mahadasha remedies (17 years) and Mercury Antardasha" in _html(client)
