"""PR #1977 (and #1993, the homepage Yearly card) -- the sitewide yearly link reaches the public Rashifal hub, pinned to a date.

For a visitor with no saved chart, and for every crawler, the nav and footer "Horoscope
<year>" link used to be `/?needs_chart=yearly`, the homepage. `deps._public_yearly` now
points it at the public hub for the forecast year (next year from December).

These tests fix today's date instead of asking `_public_yearly` what to expect, so turning
the feature off (`_public_yearly` returning None) fails them. They read the `<a href>`
values of the whole rendered document. Nothing here calls a model or reads storage.
"""
from __future__ import annotations

from collections import Counter
from datetime import date as _real_date
from html.parser import HTMLParser

import pytest
from fastapi.testclient import TestClient

from astro_ai.routes import deps
from astro_ai.session import COOKIE_NAME, _serializer

HUB_EN = "/rashifal/2027"
HUB_HI = "/hi/rashifal/2027"
GATED = "/?needs_chart=yearly"


class _Hrefs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found: list[str] = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and a.get("href"):
            self.found.append(a["href"])


def _hrefs(html: str) -> Counter:
    p = _Hrefs()
    p.feed(html)
    return Counter(p.found)


def _on(monkeypatch, y: int, m: int, d: int) -> None:
    class _Fixed(_real_date):
        @classmethod
        def today(cls):
            return cls(y, m, d)

    monkeypatch.setattr(deps, "date", _Fixed)


def _home_clock(monkeypatch) -> None:
    """Pin the homepage's own IST clock (#2000).

    `_on` patches only `deps.date`. The Rashifal 2027 campaign and the "upcoming" row in
    `routes/home.py` read the real clock through a name imported into `home`, so the
    literal hub counts below would change on the campaign's last day and again in 2028.
    Pinning it keeps those counts about the card, not about the calendar.
    """
    from astro_ai.routes import home

    monkeypatch.setattr(home, "reading_today", lambda: _real_date(2026, 12, 19))


def _client(with_chart: bool) -> TestClient:
    from astro_ai.main import app

    c = TestClient(app, follow_redirects=False)
    if with_chart:
        c.cookies.set(COOKIE_NAME, _serializer().dumps({
            "charts": [{"id": "c1", "name": "Test", "birth_date": "1990-04-15",
                        "birth_time": "07:30", "birth_place": "New Delhi"}],
            "active_id": "c1",
        }))
    return c


def test_no_chart_nav_and_footer_link_the_english_hub_in_december_2026(monkeypatch):
    _on(monkeypatch, 2026, 12, 19)
    r = _client(False).get("/panchang")
    assert r.status_code == 200
    hrefs = _hrefs(r.text)
    assert hrefs[HUB_EN] == 3, hrefs[HUB_EN]  # the header's list under Today + its Menu + footer; /panchang has no other hub link
    assert hrefs[GATED] == 0
    assert "Horoscope 2027" in r.text


def test_no_chart_hindi_nav_and_footer_link_the_hindi_hub(monkeypatch):
    _on(monkeypatch, 2026, 12, 19)
    r = _client(False).get("/hi/rashifal")
    assert r.status_code == 200
    hrefs = _hrefs(r.text)
    assert hrefs[HUB_HI] == 4, hrefs[HUB_HI]  # the grid's own link + the header twice + footer
    assert hrefs[HUB_EN] == 0 and hrefs[GATED] == 0
    assert "राशिफल 2027" in r.text


def test_the_hub_year_holds_through_2027(monkeypatch):
    _on(monkeypatch, 2027, 6, 1)
    hrefs = _hrefs(_client(False).get("/panchang").text)
    assert hrefs[HUB_EN] == 3 and hrefs[GATED] == 0


@pytest.mark.parametrize("today", [(2027, 12, 1), (2030, 3, 1)])
def test_a_year_with_no_hub_falls_back_to_the_gated_link(monkeypatch, today):
    _on(monkeypatch, *today)
    r = _client(False).get("/panchang")
    hrefs = _hrefs(r.text)
    assert hrefs[HUB_EN] == 0
    assert hrefs[GATED] == 2  # nav + footer, as before #1977


def test_a_visitor_with_a_chart_keeps_the_personal_yearly_link(monkeypatch):
    _on(monkeypatch, 2026, 12, 19)
    hrefs = _hrefs(_client(True).get("/panchang").text)
    assert hrefs["/yearly"] == 2
    # the header lists the year for everyone, under Today and in the Menu; the yearly links stay the personal ones
    assert hrefs[HUB_EN] == 2 and hrefs[GATED] == 0


def test_no_chart_homepage_yearly_card_links_the_english_hub_in_december_2026(monkeypatch):
    """#1993: the homepage Yearly card, like the nav and footer, links the public hub.

    The hub's own body link (`learn/rashifal-2027.html`, the "get your own reading" CTA) is
    deliberately left on the chart-gated URL: it is a chart CTA on the hub itself, and
    routing it through `public_yearly` would make the hub link to itself.
    `tests/test_rashifal_2027_claims.py` pins it.
    """
    _on(monkeypatch, 2026, 12, 19)
    _home_clock(monkeypatch)
    r = _client(False).get("/")
    assert r.status_code == 200
    hrefs = _hrefs(r.text)
    # the card + the header twice + footer, plus the campaign's own "see all" link, present because the homepage
    # clock is pinned to 2026-12-19 by `_home_clock` (the "upcoming" row gives way to the campaign),
    # plus the campaign line across the top of the page on laptops
    assert hrefs[HUB_EN] == 6, hrefs[HUB_EN]
    assert hrefs[GATED] == 0, hrefs[GATED]
    assert "Horoscope 2027 &rarr;" in r.text  # the card's own title (the nav/footer text has no arrow)
    assert "through 2027 for each of the 12 Moon signs" in r.text


@pytest.mark.parametrize("today", [(2027, 12, 1), (2030, 3, 1)])
def test_homepage_yearly_card_falls_back_to_the_gated_link_when_no_hub_exists(monkeypatch, today):
    _on(monkeypatch, *today)
    _home_clock(monkeypatch)  # the homepage clock stays at 2026-12-19; only `deps` follows `today`
    r = _client(False).get("/")
    hrefs = _hrefs(r.text)
    # the campaign's "see all" link and its line across the top, both pinned present
    assert hrefs[HUB_EN] == 2, hrefs[HUB_EN]
    assert hrefs[GATED] == 3, hrefs[GATED]  # the card + nav + footer
    assert "Varshaphala" in r.text  # the original card copy


def test_chart_holder_homepage_keeps_the_personal_yearly_card(monkeypatch):
    _on(monkeypatch, 2026, 12, 19)
    _home_clock(monkeypatch)
    r = _client(True).get("/")
    hrefs = _hrefs(r.text)
    assert hrefs["/yearly"] == 3, hrefs["/yearly"]  # the card + nav + footer
    # the header twice, the campaign's "see all" link and its line across the top, pinned present
    assert hrefs[HUB_EN] == 4
    assert hrefs[GATED] == 0
    assert "Horoscope 2026 &rarr;" in r.text  # the card's own title
    assert "Horoscope 2027" not in r.text
