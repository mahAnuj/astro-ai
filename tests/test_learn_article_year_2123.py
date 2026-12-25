"""The festival card links the article whose slug year matches the date it prints (#2123).

Defect this guards: `learn_article_for` returned the first slug match whatever year the
card showed, so after 28 October 2027 `/festivals` printed 17 October 2028 and linked the
2027-only `narak-chaturdashi-2027`. The same held for every festival with a year-suffixed
page. Measured before the fix, linked articles whose slug year differed from the printed
date year: 0 / 2 / 13 / 25 at the four horizons below.
"""
from __future__ import annotations

import re
from datetime import date

import pytest

from astro_ai import festival_registry as fr

HORIZONS = [date(2026, 12, 24), date(2027, 5, 1), date(2027, 10, 1), date(2028, 4, 20)]
_YEAR = re.compile(r"-(20\d\d)(?=-|$)")


def _fest(slug: str):
    return next(f for f in fr.FESTIVALS if f.slug == slug)


@pytest.mark.parametrize("horizon", HORIZONS)
def test_no_card_links_an_article_of_another_year_than_its_date(horizon):
    """The metric from the issue: a card never links a page for a different year."""
    mismatches = []
    for fest_date, fest in fr.upcoming(horizon):
        article = fr.learn_article_for(fest, fest_date)
        if article is None:
            continue
        years = _YEAR.findall(article.slug)
        if years and str(fest_date.year) not in years:
            mismatches.append((fest.slug, fest_date.isoformat(), article.slug))
    assert mismatches == []


@pytest.mark.parametrize("horizon", HORIZONS)
def test_next_with_articles_obeys_the_same_rule(horizon):
    for fest_date, _fest_row, article in fr.next_with_articles(horizon, n=50):
        years = _YEAR.findall(article.slug)
        assert not years or str(fest_date.year) in years


def test_narak_chaturdashi_2028_has_no_link():
    assert fr.learn_article_for(_fest("narak-chaturdashi"), date(2028, 10, 17)) is None


def test_without_a_date_the_first_slug_match_still_wins():
    """Callers with no date keep the old behaviour."""
    assert fr.learn_article_for(_fest("narak-chaturdashi")).slug == "narak-chaturdashi-2027"


def test_the_matching_year_is_chosen():
    assert fr.learn_article_for(_fest("karva-chauth"), date(2027, 10, 17)).slug == "karva-chauth-2027"
    assert fr.learn_article_for(_fest("diwali"), date(2027, 10, 29)).slug == "diwali-2027"


def test_a_span_slug_is_eligible_in_both_years(monkeypatch):
    """`-2026-2027` carries two years; either one qualifies it."""
    from types import SimpleNamespace

    from astro_ai import learn_registry

    monkeypatch.setattr(
        learn_registry, "all_articles", lambda: [SimpleNamespace(slug="zz-fest-2026-2027")]
    )
    fest = SimpleNamespace(slug="zz-fest")
    assert fr.learn_article_for(fest, date(2026, 5, 1)).slug == "zz-fest-2026-2027"
    assert fr.learn_article_for(fest, date(2027, 5, 1)).slug == "zz-fest-2026-2027"
    assert fr.learn_article_for(fest, date(2028, 5, 1)) is None


def _articles(monkeypatch, *slugs):
    from types import SimpleNamespace

    from astro_ai import learn_registry

    monkeypatch.setattr(
        learn_registry, "all_articles", lambda: [SimpleNamespace(slug=s) for s in slugs]
    )
    return SimpleNamespace(slug="zz-fest")


def test_exact_year_beats_a_year_less_article_listed_first(monkeypatch):
    """#2142: the year-less page is a fallback, never the winner over the printed year."""
    fest = _articles(monkeypatch, "zz-fest", "zz-fest-2027")
    assert fr.learn_article_for(fest, date(2027, 5, 1)).slug == "zz-fest-2027"


def test_a_year_less_article_is_the_fallback_when_no_year_matches(monkeypatch):
    fest = _articles(monkeypatch, "zz-fest", "zz-fest-2026")
    assert fr.learn_article_for(fest, date(2028, 5, 1)).slug == "zz-fest"


def test_without_a_date_the_first_listed_article_wins_even_if_year_less(monkeypatch):
    fest = _articles(monkeypatch, "zz-fest-2026", "zz-fest")
    assert fr.learn_article_for(fest, None).slug == "zz-fest-2026"
