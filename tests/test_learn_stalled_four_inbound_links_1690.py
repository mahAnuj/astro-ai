"""Four /learn pages that Search Console reports as "crawled, not indexed" get more
inbound links from pages that are indexed — #1690.

The four are pushya-nakshatra, santan-prapti-children-in-kundli,
chandra-moon-in-vedic-astrology and jupiter-remedies. Measured 2026-12-04: none is thin
(1203 to 3182 words, 5-6 FAQs each), and santan-prapti had no inbound link from any article
(only templates/kundli_landing.html), pushya two (one of them not indexed itself). Whether more
links change anything is NOT established — the cause of "crawled, not indexed" is unknown. This
file pins the links so a later registry edit cannot silently remove them; it does not claim they
restore indexing.

Each link is a slug appended to a source article's `related=` tuple, rendered as "Related
reading". Asserted on the RENDERED page, because `related_articles()` silently skips a slug it
cannot resolve: a typo still renders a page and still passes a registry-only check.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from astro_ai.learn_registry import ARTICLES, get_article

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "src" / "astro_ai" / "templates"

# (source, target). Every source body already discusses the target topic (checked by grep on
# the template, 2026-12-04); no prose was added.
LINKS = [
    ("krittika-nakshatra", "pushya-nakshatra"),
    ("chitra-nakshatra", "pushya-nakshatra"),
    ("guru-jupiter-in-vedic-astrology", "santan-prapti-children-in-kundli"),
    ("pitru-dosh", "santan-prapti-children-in-kundli"),
    ("jupiter-remedies", "santan-prapti-children-in-kundli"),
    ("vimshottari-dasha-explained", "chandra-moon-in-vedic-astrology"),
    ("kundali-matching-ashtakoot-guna-milan", "chandra-moon-in-vedic-astrology"),
]
FOUR = (
    "pushya-nakshatra",
    "santan-prapti-children-in-kundli",
    "chandra-moon-in-vedic-astrology",
    "jupiter-remedies",
)
LEARN_HREF = re.compile(r"/learn/([a-z0-9][a-z0-9-]*)")


def test_the_four_pages_and_every_link_source_resolve():
    for slug in FOUR + tuple(s for s, _ in LINKS):
        assert get_article(slug) is not None, slug


@pytest.mark.parametrize("source,target", LINKS)
def test_source_page_links_the_target_under_related_reading(client, source, target):
    resp = client.get(f"/learn/{source}/")
    assert resp.status_code == 200
    href = f'href="/learn/{target}/"'
    assert "Related reading" in resp.text
    assert href in resp.text.split("Related reading", 1)[1]


def _article_sources(target: str) -> set[str]:
    """Distinct /learn articles that link `target`: a registry `related` entry or an
    /learn/<target> href in that article's own template. kundli_landing.html is not an article."""
    out = {a.slug for a in ARTICLES if a.slug != target and target in a.related}
    for path in (TEMPLATES / "learn").glob("*.html"):
        if path.stem == target:
            continue
        if any(m == target for m in LEARN_HREF.findall(path.read_text(encoding="utf-8"))):
            out.add(path.stem)
    return out


def test_santan_prapti_has_an_inbound_link_from_an_article():
    assert len(_article_sources("santan-prapti-children-in-kundli")) >= 3


def test_pushya_has_at_least_three_distinct_article_sources():
    assert len(_article_sources("pushya-nakshatra")) >= 3


def test_chandra_moon_keeps_its_inbound_links():
    # 9 distinct article sources measured on 2026-12-04 before this change; two were added.
    assert len(_article_sources("chandra-moon-in-vedic-astrology")) >= 11
