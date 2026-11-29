"""Internal links to /learn/gochar-2027-planetary-transits/ — #1606.

The 2027 page was live and indexed-unknown with one inbound link on the whole site
(a sentence inside the gochar-2026 body), while the pages that already rank for
Saturn and Jupiter transit queries linked to it zero times. Two mechanisms:

  * a `hero_extra` pointer above the <h1> of the 2026 article, so the 2027 edition is
    on the first screen rather than under the fold;
  * the registry `related=` tuple of four pages, rendered as "Related reading".

Everything is asserted on the RENDERED page, because `related_articles()` silently
skips a slug it cannot resolve: a typo in a `related` tuple still renders a page and
still passes a registry-only check.
"""
from __future__ import annotations

import pytest

from astro_ai.learn_registry import get_article

NEW = "gochar-2027-planetary-transits"
HREF = f'href="/learn/{NEW}/"'


def test_the_2026_hero_points_at_the_2027_edition_above_the_title(client):
    text = client.get("/learn/gochar-2026-planetary-transits/").text
    assert HREF in text
    assert text.index("<header") < text.index(HREF) < text.index("<h1")


@pytest.mark.parametrize("slug", [
    "career-during-sade-sati",
    "saturn-in-10th-house-career",
    "rahu-in-vedic-astrology",
    "guru-jupiter-in-vedic-astrology",
])
def test_the_four_ranking_pages_link_the_2027_edition_under_related_reading(client, slug):
    text = client.get(f"/learn/{slug}/").text
    assert HREF in text
    assert "Related reading" in text
    assert HREF in text.split("Related reading", 1)[1]


# Delete this test once the analyst windows on these three pages close
# (2026-12-04, 2026-12-14, 2026-12-17): until then a link added here would
# confound the before/after read.
@pytest.mark.parametrize("slug", [
    "sade-sati",
    "jupiter-in-10th-house-career",
    "debilitated-sun-career",
])
def test_pages_with_an_open_analyst_window_do_not_link_the_2027_edition(client, slug):
    article = get_article(slug)
    assert article is not None
    assert NEW not in article.related
    # The registry tuple is only one way in: a hand-written <a> in the body would link
    # the page just the same, so assert on the rendered HTML. Prefix, not HREF, so a
    # link without the trailing slash or with a query string is caught too.
    resp = client.get(f"/learn/{slug}/")
    assert resp.status_code == 200
    assert 'href="/learn/gochar-2027' not in resp.text


def test_the_2027_article_exists_and_does_not_relate_to_itself():
    article = get_article(NEW)
    assert article is not None
    assert NEW not in article.related
