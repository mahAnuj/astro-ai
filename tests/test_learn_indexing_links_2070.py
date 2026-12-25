"""Five /learn pages are "Crawled - currently not indexed" and need in-body links from
INDEXED, ranking articles (#2070).

`measurements/index-status.json` (2026-12-25) lists venus-remedies, ashwini-nakshatra,
dhana-yoga-wealth-combinations, second-marriage-yoga-kundli and
love-vs-arranged-marriage-kundli. Three already had links, but from pages that are
themselves not indexed, which passes a crawler nothing. Nothing fails when such a link is
edited away, so the pinned sources are rendered, not grepped in the template.
"""
from __future__ import annotations

import pytest

from test_learn_inbound_links import _body_article_links

EXPECTED = {
    "venus-remedies": {"shukra-venus-in-vedic-astrology", "marriage-mahadasha-timing"},
    "ashwini-nakshatra": {"vimshottari-dasha-explained", "bharani-nakshatra", "rohini-nakshatra"},
    "dhana-yoga-wealth-combinations": {"gajakesari-yoga", "panch-mahapurush-yoga"},
    "second-marriage-yoga-kundli": {"marriage-mahadasha-timing", "marriage-timing-kundli"},
    "love-vs-arranged-marriage-kundli": {"marriage-mahadasha-timing", "marriage-timing-kundli"},
}

# Themselves "Crawled - currently not indexed" or otherwise unindexed: a link from one of
# these is the situation #2070 started from, not a fix for it.
NOT_INDEXED_SOURCES = {
    "2nd-lord-placement-wealth-guide",
    "11th-lord-placement-gains-guide",
    "financial-struggles",
}

PAIRS = [(src, target) for target, srcs in sorted(EXPECTED.items()) for src in sorted(srcs)]


@pytest.mark.parametrize("src,target", PAIRS)
def test_an_indexed_page_links_the_target_in_its_rendered_body(client, src, target):
    response = client.get(f"/learn/{src}/")
    assert response.status_code == 200, (src, response.status_code)
    assert target in _body_article_links(response.text), f"/learn/{src}/ no longer links /learn/{target}/"


def test_every_target_is_pinned_from_at_least_two_sources():
    assert all(len(srcs) >= 2 for srcs in EXPECTED.values())


def test_no_pinned_source_is_itself_not_indexed():
    pinned = set().union(*EXPECTED.values())
    assert not (pinned & NOT_INDEXED_SOURCES)
    assert not (pinned & set(EXPECTED)), "a target counted as another target's source"
