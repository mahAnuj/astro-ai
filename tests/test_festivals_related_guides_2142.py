"""The /festivals "Related" guides never link a year the page does not print (#2142).

Defect this guards: festivals_index.html hardcoded `karva-chauth-2026` and
`diwali-muhurat-2026`, so they showed on every date. The block now takes the link
from the festival's own card row, which `learn_article_for` picks for the printed year.
"""
from __future__ import annotations

import re
from datetime import date

import pytest

from astro_ai.routes import festivals as festivals_route

_YEAR_HREF = re.compile(r'href="/learn/([a-z0-9-]+-(20\d\d)(?:-20\d\d)*)/"')
# The Vivah Muhurat card is a deliberate hardcoded link that prints no date of its own,
# so it has no printed year to disagree with; out of scope for #2142.
# rashifal-2027 is the sitewide yearly hub (deps._PUBLIC_YEARLY_HUBS), linked from the shared
# chrome whatever the page prints; it is not a festival guide.
_EXEMPT = {"vivah-muhurat-2027", "rashifal-2027"}


def _get(client, monkeypatch, day: date) -> str:
    monkeypatch.setattr(festivals_route, "reading_today", lambda: day)
    r = client.get("/festivals")
    assert r.status_code == 200
    return r.text


def test_the_2027_guides_are_linked_when_the_cards_print_2027(client, monkeypatch):
    html = _get(client, monkeypatch, date(2027, 9, 1))
    assert 'href="/learn/diwali-2027/"' in html
    assert 'href="/learn/karva-chauth-2027/"' in html
    assert "The five days of Diwali and the puja window for each" in html


def test_no_guide_is_linked_when_no_article_covers_the_printed_year(client, monkeypatch):
    html = _get(client, monkeypatch, date(2026, 12, 25))
    assert "/learn/diwali-muhurat-2026/" not in html
    assert "/learn/karva-chauth-2026/" not in html
    assert "/learn/diwali-2027/" not in html
    assert "/learn/karva-chauth-2027/" not in html


def test_a_festival_row_with_no_article_for_its_printed_year_makes_no_guide_card(client, monkeypatch):
    # 2028-04-20: both festivals print an October 2028 date (registry rows exist) but only 2026/2027 pages do.
    html = _get(client, monkeypatch, date(2028, 4, 20))
    assert "7 October 2028" in html and "17 October 2028" in html
    assert "Related" in html
    assert "puja window for each" not in html
    assert "moon sighting and the fast" not in html
    assert 'href="None"' not in html


@pytest.mark.parametrize("day", [date(2026, 12, 24), date(2027, 5, 1), date(2027, 10, 1), date(2028, 4, 20)])
def test_every_year_suffixed_learn_link_has_a_printed_date_in_that_year(client, monkeypatch, day):
    html = _get(client, monkeypatch, day)
    printed = {int(y) for y in re.findall(r'datetime="(20\d\d)-\d\d-\d\d"', html)}
    printed |= {int(y) for y in re.findall(r"\d{1,2} [A-Z][a-z]+ (20\d\d)", html)}
    assert printed
    bad = [
        slug for slug, _y in _YEAR_HREF.findall(html)
        if slug not in _EXEMPT
        and not any(str(y) in re.findall(r"20\d\d", slug) for y in printed)
    ]
    assert bad == []
