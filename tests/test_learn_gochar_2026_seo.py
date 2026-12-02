"""/learn/gochar-2026-planetary-transits/ title and meta description — #1600.

The page's old description opened with a bare "2026". The new pair names the year,
Jupiter, Saturn, Rahu and "Moon Sign". This pins what a later edit can silently undo:

  * the length bounds (the template appends no site suffix, so seo_title IS the <title>;
    the description bound is measured after html.unescape, as a crawler sees it);
  * the year and the three planets in the title, and "Moon Sign";
  * no dates in either string (they go stale first) and none of the phase names Arambha /
    Madhya / Uttara, which knowledge/SOURCES.md records as UNSOURCED;
  * the rendered page actually carries both strings;
  * the summary and the rendered Article JSON-LD description carry no month name and no
    "late November" (#1605).
"""
from __future__ import annotations

import html
import json
import re

import pytest

from astro_ai.learn_registry import get_article

SLUG = "gochar-2026-planetary-transits"
UNSOURCED_PHASE_NAMES = ("arambha", "madhya", "uttara")
_MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
_MON3 = "Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec"
_DATE = re.compile(
    rf"\b\d{{1,2}}\s+(?:{_MONTHS}|{_MON3})\b"
    rf"|\b(?:{_MONTHS}|{_MON3})\s+\d{{1,2}}\b"
    r"|\b\d{4}-\d{2}-\d{2}\b",
    re.I,
)


@pytest.fixture(scope="module")
def article():
    art = get_article(SLUG)
    assert art is not None
    return art


def test_title_length_and_terms(article):
    t = article.seo_title
    assert 0 < len(t) <= 60, f"{len(t)} chars: {t!r}"
    for term in ("2026", "Moon Sign", "Jupiter", "Saturn", "Rahu"):
        assert term in t, f"{term} missing from {t!r}"


def test_description_length(article):
    d = html.unescape(article.seo_description)
    assert 50 <= len(d) <= 160, f"{len(d)} chars: {d!r}"


@pytest.mark.parametrize("field", ["seo_title", "seo_description"])
def test_no_dates_and_no_unsourced_phase_names(article, field):
    text = getattr(article, field)
    low = text.lower()
    for name in UNSOURCED_PHASE_NAMES:
        assert name not in low, f"{name} in {field}: SOURCES.md records it UNSOURCED"
    assert not _DATE.search(text), f"date literal in {field}: {text!r}"


def test_rendered_page_carries_both_strings(client, article):
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    title = re.search(r"<title>(.*?)</title>", r.text, re.S).group(1).strip()
    desc = re.search(r'<meta name="description" content="(.*?)">', r.text, re.S).group(1)
    assert html.unescape(title) == article.seo_title
    assert html.unescape(desc) == article.seo_description


_MONTH_NAME = re.compile(rf"\b(?:{_MONTHS})\b")


def test_summary_has_no_dates(article):
    # #1605: the summary is the Article JSON-LD description and the lede, and named
    # "June 2026" and "late November" after both had passed.
    s = article.summary
    assert not _MONTH_NAME.search(s), f"month name in summary: {s!r}"
    assert "late November" not in s, f"'late November' in summary: {s!r}"
    assert not _DATE.search(s), f"date literal in summary: {s!r}"


def test_rendered_jsonld_description_is_the_summary_and_undated(client, article):
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    blocks = re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', r.text, re.S
    )
    assert blocks, "no JSON-LD blocks rendered"
    arts = [d for d in map(json.loads, blocks) if isinstance(d, dict) and d.get("@type") == "Article"]
    assert len(arts) == 1, f"expected one Article JSON-LD block, got {len(arts)}"
    desc = arts[0]["description"]
    assert desc == article.summary
    assert not _MONTH_NAME.search(desc), f"month name in JSON-LD description: {desc!r}"
    assert "late November" not in desc
