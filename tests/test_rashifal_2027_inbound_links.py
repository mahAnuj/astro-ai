"""Internal links to /learn/rashifal-2027/ from the two pages that already rank -- #1979 item 2.

`gochar-2026-planetary-transits` is the site's top page by impressions and `sade-sati`
answers the Sade Sati question the hub's table covers for 2027. The owner ruled on
2026-12-21 to link the hub from both now, in the yearly-forecast season, rather than
after the #1600 read on 2026-12-30.

Asserted on the RENDERED page, inside the "Related reading" section only, because
`related_articles()` silently skips a slug it cannot resolve, and because the nav and footer
already link the hub on every page for a visitor with no chart (#1977), so a whole-page or
rest-of-page match would pass without this change.
"""
from __future__ import annotations

import pytest

HREF = 'href="/learn/rashifal-2027/"'


@pytest.mark.parametrize("slug", ["gochar-2026-planetary-transits", "sade-sati"])
def test_the_ranking_pages_link_the_rashifal_2027_hub_under_related_reading(client, slug):
    resp = client.get(f"/learn/{slug}/")
    assert resp.status_code == 200
    assert "Related reading" in resp.text
    section = resp.text.split("Related reading", 1)[1].split("</section>", 1)[0]
    assert HREF in section
