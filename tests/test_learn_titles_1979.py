"""Ten /learn article titles stay inside the 60-char SERP window, keyword first (#1979).

Defect this guards: these ten articles carried 61-74 character titles, so Google
cut them mid-phrase. They were chosen because each has zero impressions in
measurements/gsc-all.json (2026-11-19..2026-12-16): shortening them cannot confound
a CTR experiment already in flight. Ranking pages are excluded on purpose -- title
edits on them scored MISS in #1072, #1073 and #1075 -- so do not widen this list
without that history in view.

Only `seo_title` changed; the on-page <h1> is still the registry `title`, which the
last test pins so a shortening cannot leak into the visible heading.

The length is read off the RENDERED <title>, never the registry string, so what the
template actually emits is what is counted.
"""
from __future__ import annotations

import html as _html
import re

import pytest

from astro_ai.learn_registry import ARTICLES

LIMIT = 60

# (slug, the primary keyword the title must open with)
CASES = [
    ("ashwini-nakshatra", "Ashwini Nakshatra"),
    ("pitru-dosh", "Pitru Dosh"),
    ("uttara-phalguni-nakshatra", "Uttara Phalguni Nakshatra"),
    ("hasta-nakshatra", "Hasta Nakshatra"),
    ("financial-struggles", "Losing Money"),
    ("ketu-in-vedic-astrology", "Ketu:"),
    ("punarvasu-nakshatra", "Punarvasu Nakshatra"),
    ("griha-pravesh-muhurat-2026-2027", "Griha Pravesh Muhurat 2026-27"),
    ("marriage-delayed", "Why Is My Marriage Delayed"),
    ("ketu-remedies", "Ketu Remedies"),
]


def _get(client, slug: str) -> str:
    resp = client.get(f"/learn/{slug}/")
    assert resp.status_code == 200, f"/learn/{slug}/ returned {resp.status_code}"
    return resp.text


@pytest.mark.parametrize("slug,keyword", CASES)
def test_learn_title_fits_the_serp_window_and_leads_with_its_keyword(client, slug, keyword):
    m = re.search(r"<title>(.*?)</title>", _get(client, slug), re.S)
    assert m, f"/learn/{slug}/: no <title>"
    title = _html.unescape(m.group(1)).strip()
    assert len(title) <= LIMIT, f"{slug}: {len(title)} chars: {title!r}"
    assert title.startswith(keyword), f"{slug}: {title!r}"


@pytest.mark.parametrize("slug,keyword", CASES)
def test_learn_h1_is_still_the_full_registry_title(client, slug, keyword):
    by_slug = {a.slug: a for a in ARTICLES}
    m = re.search(r"<h1[^>]*>(.*?)</h1>", _get(client, slug), re.S)
    assert m, f"/learn/{slug}/: no <h1>"
    h1 = _html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
    assert h1 == by_slug[slug].title, f"{slug}: {h1!r}"
