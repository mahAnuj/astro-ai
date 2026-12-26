"""#2238: the Jupiter-in-10th guide answers "which houses does Jupiter in the 10th house aspect" near the top.

Held: `knowledge/aspects.md` L96-101 (Jupiter aspects the 5th, 7th and 9th houses from itself). Counting the
10th house as the first, those fall on the 2nd, 4th and 6th. No result claim (wealth, protection) is in the
block on purpose. Every test reads the real route.
"""
from __future__ import annotations

import re

SLUG = "jupiter-in-10th-house-career"
ANSWER_H2 = "Which houses does Jupiter in the 10th house aspect?"
OLD_H2 = "Which houses does Jupiter in the 10th aspect?"
NEXT_H2 = 'What "Jupiter in the 10th house" actually means'
ANCHOR = "which-houses-does-jupiter-in-the-10th-aspect"


def _plain(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def _html(client) -> str:
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    return r.text


def _block(html: str) -> str:
    start = html.index(f"<h2>{ANSWER_H2}</h2>")
    return html[start : html.index(f"<h2>{NEXT_H2}</h2>", start)]


def test_the_answer_h2_exists_once_after_the_tip_and_before_the_first_body_h2(client):
    html = _html(client)
    assert html.count(f"<h2>{ANSWER_H2}</h2>") == 1
    insight = html.index("callout-insight")
    tip = html.index("callout-tip")
    answer = html.index(f"<h2>{ANSWER_H2}</h2>")
    nxt = html.index(f"<h2>{NEXT_H2}</h2>")
    assert insight < tip < answer < nxt
    assert len(re.findall(rf"<h2[^>]*>{re.escape(OLD_H2)}</h2>", html)) == 1


def test_the_block_names_the_2nd_4th_6th_and_the_5th_7th_9th(client):
    body = _plain(_block(_html(client)))
    assert "aspects the 2nd, 4th and 6th houses" in body
    assert "5th, 7th and 9th" in body


def test_the_block_says_the_7th_and_10th_are_not_aspected(client):
    body = _plain(_block(_html(client)))
    assert "does not aspect the 7th house or the 10th house itself" in body


def test_the_jupiter_10th_answer_links_to_an_anchor_that_exists(client):
    html = _html(client)
    assert f'href="#{ANCHOR}"' in _block(html)
    assert f'id="{ANCHOR}"' in html


def test_the_jupiter_10th_answer_makes_no_unsourced_claim(client):
    body = _plain(_block(_html(client))).lower()
    for word in ("wealth", "career", "protect", "beneficial", "hamsa", "always", "guarantee"):
        assert word not in body, word
