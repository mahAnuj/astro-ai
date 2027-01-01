"""Crawlers are pointed at the panchang days within a year of today, and a person can open any day the site has.

Measured over the 30 days to 2026-12-30: 32,585 of 82,149 outside page loads were `/panchang/{date}` pages for years nobody
searches for (96% of what Claude's crawler read here), because every page linked to the day before, the day after and a whole
month, from 1900 to 2100.

The robots.txt rules are read here the way RFC 9309 says a crawler reads them (longest match wins, an Allow wins a tie), and
again by a reader that stops at the first rule that matches, as some older ones do.
"""
from __future__ import annotations

import re
from datetime import date, timedelta

import pytest

from astro_ai import panchang_window as window

TODAY = date(2026, 12, 30)
TURNS = [TODAY, date(2026, 12, 31), date(2027, 1, 1), date(2027, 2, 28), date(2028, 2, 29), date(2027, 7, 31)]


def _day(n: int, today: date = TODAY) -> date:
    return today + timedelta(days=n)


def test_the_window_is_a_year_either_side_and_no_more():
    assert all(window.in_window(_day(n), TODAY) for n in (-365, -1, 0, 1, 365))
    assert not any(window.in_window(_day(n), TODAY) for n in (-366, 366, -5000, 6000))


@pytest.mark.parametrize("today", TURNS)
def test_robots_allows_every_linked_day_whatever_the_date_is(today):
    """Also for a copy of robots.txt that is a week old: its months still hold every day linked by then."""
    months = window.robots_months(today)
    assert months == sorted(set(months)) and 25 <= len(months) <= 26, months
    for later in range(8):
        for n in (-365, 0, 365):
            assert _day(n + later, today).strftime("%Y-%m") in months or n == -365, (today, later, n)
    assert _day(-365, today).strftime("%Y-%m") in months
    assert _day(-430, today).strftime("%Y-%m") not in months and _day(430, today).strftime("%Y-%m") not in months


def _rules(client) -> list[tuple[bool, str]]:
    text = client.get("/robots.txt").text
    assert text.count("User-agent:") == 1
    return [(kind == "Allow", path) for kind, path in re.findall(r"^(Allow|Disallow): (\S+)$", text, re.M)]


def _longest(rules, path: str) -> bool:
    hits = [(len(p), allow) for allow, p in rules if path.startswith(p)]
    return max(hits)[1] if hits else True


def _first(rules, path: str) -> bool:
    return next((allow for allow, p in rules if path.startswith(p)), True)


@pytest.mark.parametrize("reads", [_longest, _first])
def test_robots_closes_the_far_days_and_nothing_a_reader_searches_for(client, reads):
    from astro_ai.chart import reading_today

    rules, today = _rules(client), reading_today()
    near = [f"/panchang/{today + timedelta(days=n)}" for n in (-365, -30, 0, 1, 59, 365)]
    wanted = ["/", "/hi/", "/panchang", "/panchang?city=Delhi", "/panchang?lang=hi", f"/panchang/{today}?city=Delhi", f"/panchang/{today}?lang=hi",
              "/rashifal", "/rashifal/aries", "/hi/rashifal", "/rashifal/2027", "/hi/rashifal/2027", "/festivals", "/muhurat",
              "/learn/gochar-2027-planetary-transits/", "/kundli", "/matching", "/sitemap.xml"]
    for path in near + wanted:
        assert reads(rules, path), path
    for path in ("/panchang/2043-05-17", "/panchang/1990-05-14", "/panchang/2100-12-31", "/panchang/2043-05-17?lang=hi", "/admin/ops", "/r/abc"):
        assert not reads(rules, path), path


def test_every_panchang_address_in_the_sitemap_is_open_to_crawlers(client):
    rules = _rules(client)
    listed = re.findall(r"<loc>https?://[^/]+(/panchang[^<]*)</loc>", client.get("/sitemap.xml").text)
    assert len(listed) > 90
    assert [p for p in listed if not _longest(rules, p)] == []


def _links(page: str) -> list[str]:
    """Every dated panchang address a crawler can take from the page: from a link, or from its head."""
    return re.findall(r'href="[^"]*/panchang/(\d{4}-\d\d-\d\d)', page)


def _buttons(page: str) -> list[str]:
    return re.findall(r'<button type="submit" form="pan-far-days" formaction="/panchang/(\d{4}-\d\d-\d\d)"', page)


@pytest.mark.parametrize("lang", ["en", "hi"])
@pytest.mark.parametrize("iso", ["1990-05-14", "2043-05-17", "2100-12-01"])
def test_a_far_day_opens_for_a_person_and_offers_a_crawler_no_other_day(client, iso, lang):
    r = client.get(f"/panchang/{iso}?lang={lang}")
    assert r.status_code == 200 and "data-answer-sentence" in r.text
    assert set(_links(r.text)) <= {iso}, "only the page's own address may stand in its head"
    day = date.fromisoformat(iso)
    steps = _buttons(r.text)
    assert steps[:2] == [str(day - timedelta(days=1)), str(day + timedelta(days=1))]
    month = [d for d in steps[2:] if d[:7] == iso[:7]]
    assert len(month) == len(steps) - 2 and len(set(month)) >= 28, "the month's days are still there to press"
    assert '<form id="pan-far-days" method="get" hx-boost="false"></form>' in r.text
    assert f'href="{"/hi" if lang == "hi" else ""}/panchang"' in r.text, "the way back to today is a link"


def test_near_days_stay_links_and_the_edge_is_where_they_stop(client):
    from astro_ai.chart import reading_today

    today = reading_today()
    page = client.get("/panchang").text
    assert {str(today - timedelta(days=1)), str(today + timedelta(days=1))} <= set(_links(page))
    assert _buttons(page) == [] and "pan-far-days" not in page

    for sign in (-1, 1):
        edge = today + timedelta(days=365 * sign)
        inside, outside = str(edge - timedelta(days=sign)), str(edge + timedelta(days=sign))
        page = client.get(f"/panchang/{edge}").text
        assert inside in _links(page) and inside not in _buttons(page)
        assert outside in _buttons(page) and outside not in _links(page)
        assert all(window.in_window(date.fromisoformat(d), today) for d in _links(page))
        assert not any(window.in_window(date.fromisoformat(d), today) for d in _buttons(page))


def test_every_day_from_1900_to_2100_still_opens_by_its_address(client):
    for iso in ("1900-01-01", "1947-08-15", "2100-12-31"):
        assert client.get(f"/panchang/{iso}").status_code == 200, iso
    for iso in ("1899-12-31", "2101-01-01"):
        assert client.get(f"/panchang/{iso}").status_code == 400, iso
