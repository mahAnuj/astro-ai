"""#1637: the Mangal, Shukra and Rahu pages lead their search snippet with the searcher's plain words.

Only seo_title and seo_description changed. Every word in them is already on the page: the three
"Classical remedies" H2s, "Strong ... vs weak ...", Malavya Yoga, the Mahadasha H2s and the Rahu
"amplifier of the house it occupies" H2. The page title and H1 stay the literary registry title, and
the Mangal snippet does not reach for dosha cancellation (/learn/manglik-dosh owns it).
"""
from __future__ import annotations

import html as _html_mod
import re

PAGES = {
    "mangal-mars-in-vedic-astrology": (
        "Mangal (Mars) in Vedic Astrology: Meaning and Effects",
        "Mangal (Mars): The Warrior Planet — Energy, Courage, and Manglik",
    ),
    "shukra-venus-in-vedic-astrology": (
        "Shukra (Venus) in Vedic Astrology: Meaning and Effects",
        "Shukra (Venus): Love, Marriage, Comfort, and the Feminine Principle",
    ),
    "rahu-in-vedic-astrology": (
        "Rahu in Vedic Astrology: Meaning, Effects and Remedies",
        "Rahu: The Dragon's Head — Hunger, Obsession, and Foreign Paths",
    ),
}


def _article(slug: str):
    from astro_ai.learn_registry import ARTICLES

    return next(a for a in ARTICLES if a.slug == slug)


def test_seo_titles_and_descriptions_are_pinned_and_within_length():
    for slug, (seo_title, title) in PAGES.items():
        a = _article(slug)
        assert a.seo_title == seo_title
        assert a.title == title
        assert len(a.seo_title) <= 60
        assert 50 <= len(a.seo_description) <= 160
        assert "cancel" not in a.seo_description.lower()


def test_rendered_title_and_description_use_the_snippet_and_h1_is_unchanged(client):
    for slug, (seo_title, title) in PAGES.items():
        r = client.get(f"/learn/{slug}/")
        assert r.status_code == 200
        html = r.text
        page_title = re.search(r"<title>(.*?)</title>", html, re.S).group(1)
        assert _html_mod.unescape(page_title).strip() == seo_title
        desc = re.search(r'<meta name="description" content="([^"]*)"', html).group(1)
        assert _html_mod.unescape(desc) == _article(slug).seo_description
        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S).group(1)
        assert title in _html_mod.unescape(re.sub(r"<[^>]+>", "", h1))
