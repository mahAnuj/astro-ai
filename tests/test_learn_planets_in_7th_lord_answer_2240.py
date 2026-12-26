"""#2240: the planets-in-7th guide names the 7th house lord for each rising sign near the top.

Pure sign lordship (`knowledge/rashis.md` L78-91): the 7th house is the sign six on from the rising sign and its
ruler is the 7th lord. No placement or outcome claim is in the block on purpose. Every test reads the real route.

* ORACLE: the twelve pairs are recomputed from `chart.RASHIS` / `chart.RASHI_LORDS` (index (i+6) % 12).
* TYPED: five pairs are typed by hand, so an error shared by chart.py and the page cannot satisfy both.
"""
from __future__ import annotations

import re

from astro_ai import chart

SLUG = "planets-in-7th-house-marriage"
GUIDE = "7th-lord-placement-marriage-guide"
ANSWER_H2 = "Which planet is the 7th house lord?"
NEXT_H2 = "Framing — the 7th house as the mirror of self"
ANCHOR = "your-7th-lord-by-ascendant"


def _plain(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def _html(client, slug: str = SLUG) -> str:
    r = client.get(f"/learn/{slug}/")
    assert r.status_code == 200
    return r.text


def _block(html: str) -> str:
    start = html.index(f"<h2>{ANSWER_H2}</h2>")
    return html[start : html.index(f"<h2>{NEXT_H2}</h2>", start)]


def _pairs(body: str) -> dict[str, str]:
    m = re.search(r"the 7th lord is: (.*?)\. The full table", body)
    assert m, body
    out = {}
    for part in m.group(1).split("; "):
        sign, lord = part.split(", ", 1)
        out[sign.replace(" rising", "")] = lord.removeprefix("the ")
    return out


def test_the_answer_h2_exists_once_after_the_tip_and_before_framing(client):
    html = _html(client)
    assert html.count(f"<h2>{ANSWER_H2}</h2>") == 1
    insight = html.index("callout-insight")
    tip = html.index("callout-tip")
    answer = html.index(f"<h2>{ANSWER_H2}</h2>")
    nxt = html.index(f"<h2>{NEXT_H2}</h2>")
    assert insight < tip < answer < nxt


def test_the_twelve_pairs_match_the_chart_oracle(client):
    got = _pairs(_plain(_block(_html(client))))
    assert len(got) == 12
    for i, rashi in enumerate(chart.RASHIS):
        sign = rashi.split(" (")[0]
        lord = chart.RASHI_LORDS[(i + 6) % 12]
        assert got[sign] == lord, (sign, got[sign], lord)


def test_five_pairs_typed_independently(client):
    body = _plain(_block(_html(client)))
    for pair in ("Aries rising, Venus", "Taurus, Mars", "Leo, Saturn",
                 "Sagittarius, Mercury", "Capricorn, the Moon"):
        assert pair in body, pair


def test_the_block_states_the_rule(client):
    body = _plain(_block(_html(client)))
    assert "the sign opposite your rising sign" in body


def test_the_answer_links_to_an_anchor_that_exists(client):
    block = _block(_html(client))
    assert f'href="/learn/{GUIDE}/#{ANCHOR}"' in block
    assert _html(client, GUIDE).count(f'id="{ANCHOR}"') == 1


def test_the_answer_makes_no_unsourced_claim(client):
    body = _plain(_block(_html(client))).lower()
    for word in ("classical", "rahu", "ketu", "wealth", "delay", "best", "always", "guarantee", "happy", "tends"):
        assert word not in body, word
