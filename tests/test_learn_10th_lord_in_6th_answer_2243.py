"""#2243: the 10th-lord-in-6th guide names the 10th lord and its 6th-house sign for each rising sign near the top.

Pure sign lordship (`knowledge/rashis.md` L78-91): the 10th house is the sign nine on from the rising sign (counting it
as the first), the 6th is five on from it. No placement or outcome claim is in the block on purpose. Every test reads
the real route.

* ORACLE: the twelve pairs are recomputed from `chart.RASHIS` / `chart.RASHI_LORDS` (10th index (i+9) % 12, 6th (i+5) % 12).
* TYPED: five pairs are typed by hand, so an error shared by chart.py and the page cannot satisfy both.
* AGREEMENT: the block must match the page's own by-ascendant list.
"""
from __future__ import annotations

import re

from astro_ai import chart

SLUG = "10th-lord-in-6th-house-career"
ANSWER_H2 = "Which planet is the 10th lord in the 6th house?"
MEANING_H2 = 'What "10th lord in the 6th house" actually means'
ANCHOR = "10th-lord-in-6th-by-ascendant"


def _plain(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def _html(client) -> str:
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    return r.text


def _block(html: str) -> str:
    start = html.index(f"<h2>{ANSWER_H2}</h2>")
    return html[start : html.index(f"<h2>{MEANING_H2}</h2>", start)]


def _pairs(body: str) -> dict[str, tuple[str, str]]:
    m = re.search(r"the sign on the 6th house are: (.*?)\. The by-ascendant notes", body)
    assert m, body
    out = {}
    for part in m.group(1).split("; "):
        m2 = re.fullmatch(r"(\w+)(?: rising)?, (?:the )?(\w+) \((?:6th house )?(\w+)\)", part)
        assert m2, part
        out[m2.group(1)] = (m2.group(2), m2.group(3))
    return out


def test_the_answer_h2_exists_once_between_the_tip_and_the_meaning_h2(client):
    html = _html(client)
    assert html.count(f"<h2>{ANSWER_H2}</h2>") == 1
    tip = html.index("callout-tip")
    answer = html.index(f"<h2>{ANSWER_H2}</h2>")
    meaning = html.index(f"<h2>{MEANING_H2}</h2>")
    assert tip < answer < meaning


def test_the_twelve_pairs_match_the_chart_oracle(client):
    got = _pairs(_plain(_block(_html(client))))
    assert len(got) == 12
    for i, rashi in enumerate(chart.RASHIS):
        sign = rashi.split(" (")[0]
        lord = chart.RASHI_LORDS[(i + 9) % 12]
        sixth = chart.RASHIS[(i + 5) % 12].split(" (")[0]
        assert got[sign] == (lord, sixth), (sign, got[sign], lord, sixth)


def test_pairs_typed_independently(client):
    body = _plain(_block(_html(client)))
    for pair in ("Aries rising, Saturn (6th house Virgo)", "Cancer, Mars (Sagittarius)",
                 "Libra, the Moon (Pisces)", "Scorpio, the Sun (Aries)", "Pisces, Jupiter (Leo)"):
        assert pair in body, pair


def test_the_block_agrees_with_the_by_ascendant_list(client):
    html = _html(client)
    listed = {
        asc: (lord, sixth)
        for asc, lord, sixth in re.findall(
            r"<li><strong>(\w+) ascendant:</strong>\s*(\w+) \(10th lord of \w+\) in the 6th sign (\w+)", html)
    }
    assert len(listed) == 12
    assert _pairs(_plain(_block(html))) == listed


def test_the_block_states_the_rule(client):
    body = _plain(_block(_html(client)))
    assert "the sign nine on from your rising sign" in body
    assert "the 6th house is the sign five on from it" in body


def test_the_answer_links_to_an_anchor_that_exists(client):
    html = _html(client)
    assert f'href="#{ANCHOR}"' in _block(html)
    assert html.count(f'id="{ANCHOR}"') == 1
    assert f'<h2 id="{ANCHOR}">How the placement flavours by ascendant</h2>' in html


def test_the_answer_makes_no_unsourced_claim(client):
    body = _plain(_block(_html(client))).lower()
    for word in ("classical", "rahu", "ketu", "wealth", "delay", "best", "always", "guarantee", "happy",
                 "tends", "exalted", "debilitated", "friend"):
        assert word not in body, word
