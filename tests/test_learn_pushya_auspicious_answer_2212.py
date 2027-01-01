"""#2212: the Pushya guide answers "is Pushya nakshatra auspicious" near the top.

Held: `knowledge/vedic_reference.md` L1676-1677 (Pushya most auspicious; Saturn rules it; Brihaspati is
its deity). Weddings and exceptions are deliberately not in the block. Every test reads the real route.
"""
from __future__ import annotations

import re

SLUG = "pushya-nakshatra"
ANSWER_H2 = "Is Pushya nakshatra auspicious?"
NEXT_H2 = "Is Pushya masam the same as Pushya nakshatra?"
GLANCE_H2 = "Pushya at a glance"
ANCHOR = "why-pushya-is-called-the-most-auspicious"


def _plain(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def _html(client) -> str:
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    return r.text


def _block(html: str) -> str:
    start = html.index(f"<h2>{ANSWER_H2}</h2>")
    return html[start : html.index(f"<h2>{NEXT_H2}</h2>", start)]


def test_the_answer_h2_exists_once_and_precedes_the_glance_h2(client):
    html = _html(client)
    assert html.count(f"<h2>{ANSWER_H2}</h2>") == 1
    assert html.index(f"<h2>{ANSWER_H2}</h2>") < html.index(f"<h2>{GLANCE_H2}</h2>")


def test_the_block_states_the_sourced_claims(client):
    body = _plain(_block(_html(client)))
    for term in ("most auspicious", "Saturn", "Brihaspati"):
        assert term in body, term


def test_the_block_links_to_an_anchor_that_exists(client):
    html = _html(client)
    assert f'href="#{ANCHOR}"' in _block(html)
    assert f'id="{ANCHOR}"' in html


def test_the_block_makes_no_unsourced_claim(client):
    body = _plain(_block(_html(client))).lower()
    assert "wedding" not in body
    assert "masam" not in body
