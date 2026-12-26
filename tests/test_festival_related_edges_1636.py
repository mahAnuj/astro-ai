"""#1636 slice 2: Sharad Purnima 2027, Karva Chauth 2027 and Chhath Puja 2027 get inbound links from indexed hosts.

Measured 2026-12-26 (measurements/index-status.json): all three read "URL is unknown to Google", and the only pages linking
them were themselves not indexed. Diwali 2027 and Dussehra 2027 are "Submitted and indexed", so each gets the targets
appended to its `related=` tuple. A card is the page title and category only: no prose, date or reason is added, and the
host's `<article>` is untouched. Links give a crawl path; they do not make Google index a page, and this file does not
claim they do.

Asserted on the RENDERED page, because `related_articles()` silently drops a slug it cannot resolve: a typo still
renders and still passes a registry-only check. The rows that break each pin are in
scripts/mutations/2026_12_26_1636_related_edges.py.
"""
import re

import pytest

from astro_ai.learn_registry import get_article

# (indexed host, target). Pattern: tests/test_learn_stalled_four_inbound_links_1690.py.
EDGES = [
    ("diwali-2027", "sharad-purnima-2027"),
    ("diwali-2027", "karva-chauth-2027"),
    ("diwali-2027", "chhath-puja-2027"),
    ("dussehra-2027", "sharad-purnima-2027"),
    ("dussehra-2027", "karva-chauth-2027"),
]
TARGETS = ("sharad-purnima-2027", "karva-chauth-2027", "chhath-puja-2027")
# "Submitted and indexed" in measurements/index-status.json on 2026-12-26. Pinned here, not read at test time: that file
# is regenerated and never ships.
INDEXED_HOSTS = ("diwali-2027", "dussehra-2027")
# The cards each host listed before this slice; they stay first so the pages they point at keep their inbound edge.
ORIGINAL = {
    "diwali-2027": ("ganesh-chaturthi-2027", "raksha-bandhan-2027", "vivah-muhurat-2027"),
    "dussehra-2027": ("navratri-2027", "diwali-2027", "vivah-muhurat-2027", "onam-2027"),
}


def _article(html: str) -> str:
    start = html.index("<article")
    return html[start:html.index("</article>", start)]


@pytest.mark.parametrize("host,target", EDGES)
def test_host_page_lists_the_target_once_under_related_reading(client, host, target):
    resp = client.get(f"/learn/{host}/")
    assert resp.status_code == 200
    assert "Related reading" in resp.text
    tail = resp.text.split("Related reading", 1)[1]
    href = f'href="/learn/{target}/"'
    assert href in tail
    assert tail.count(href) == 1


def test_every_target_has_at_least_one_indexed_host():
    for target in TARGETS:
        hosts = [h for h, t in EDGES if t == target and h in INDEXED_HOSTS]
        assert hosts, target


@pytest.mark.parametrize("target", TARGETS)
def test_target_page_is_live_and_self_canonical(client, target):
    r = client.get(f"/learn/{target}/")
    assert r.status_code == 200
    assert f'<link rel="canonical" href="https://shubhagya.com/learn/{target}/"' in r.text


@pytest.mark.parametrize("host", sorted(ORIGINAL))
def test_original_cards_stay_first_and_the_new_ones_are_appended(host):
    a = get_article(host)
    n = len(ORIGINAL[host])
    assert a.related[:n] == ORIGINAL[host]
    assert a.related[n:] == tuple(t for h, t in EDGES if h == host)


@pytest.mark.parametrize("host,target", EDGES)
def test_the_edge_lives_only_in_the_related_block_not_the_article(client, host, target):
    body = _article(client.get(f"/learn/{host}/").text)
    assert f"/learn/{target}/" not in body
    assert not re.search(r"sharad|karva|chhath", body, flags=re.I)
