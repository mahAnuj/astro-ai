"""#2431: the Pushya guide says Pushya masam is not Pushya nakshatra, and gives no rule by month name."""
from __future__ import annotations

import re

SLUG = "pushya-nakshatra"
H2 = "Is Pushya masam the same as Pushya nakshatra?"
NEXT_H2 = "Pushya at a glance"


def _html(client) -> str:
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    return r.text


def _block(html: str) -> str:
    start = html.index(f"<h2>{H2}</h2>")
    return html[start : html.index(f"<h2>{NEXT_H2}</h2>", start)]


def test_h2_once_and_after_the_auspicious_answer(client):
    html = _html(client)
    assert html.count(f"<h2>{H2}</h2>") == 1
    assert html.index("<h2>Is Pushya nakshatra auspicious?</h2>") < html.index(f"<h2>{H2}</h2>") < html.index(f"<h2>{NEXT_H2}</h2>")


def test_block_says_different_and_links_the_finder(client):
    block = _block(_html(client))
    assert "different" in block
    assert 'href="/muhurat/griha-pravesh"' in block


def test_block_has_no_verdict_words(client):
    body = re.sub(r"<[^>]+>", " ", _block(_html(client))).lower()
    for w in ("good", "auspicious", "avoid", "inauspicious", "wedding", "pausha"):
        assert w not in body, w


def test_unsourced_top_muhurta_claim_is_gone(client):
    html = _html(client)
    assert "top gruha pravesh" not in html
    # muhurat.py EVENT_RULES griha_pravesh and vedic_reference 29.13 do not list Pushya
    assert "favourable-star list" not in html
