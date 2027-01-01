"""The homepage "Coming up" strip links the next dated festival pages (#1905).

Defect this guards: `/learn/makar-sankranti-2027/` was "Discovered - currently not
indexed" and the 2026 Gita and Dattatreya Jayanti pages were unknown to Google, because
the only inbound link was `/festivals`. The homepage is the page Google fetches daily, so
`index` now lists the next three festivals that have an article, read from
`festival_registry`, never typed.

Every expectation below is computed from `festival_registry.next_with_articles(
reading_today())`, so a festival passing is not a test edit. The IST-day pin freezes the
clock between 00:00 and 05:30 IST, when the server's UTC date is still yesterday (#798).
"""
from __future__ import annotations

import html
import re
from datetime import date, datetime, timedelta, timezone

import pytest

from astro_ai import festival_registry
from astro_ai.chart import reading_today


def _strip(text: str) -> str:
    """The strip's own markup, so a link elsewhere on the page cannot satisfy a check."""
    m = re.search(
        r'<section[^>]*aria-labelledby="coming-up-heading".*?</section>', text, re.S
    )
    assert m, "no coming-up strip on the page"
    return m.group(0)


def _has_strip(text: str) -> bool:
    return 'aria-labelledby="coming-up-heading"' in text


HUB = "/rashifal/2027"


def _has_hub_row(text: str) -> bool:
    """The #1920 row as the strip draws it: the hub's link with its date straight after. Neither the bare link
    (the nav and footer carry it) nor the bare date (the day's own line prints it on 1 January) is the row."""
    return bool(re.search(rf'<a href="{HUB}"[^>]*>[^<]*</a>\s*<time datetime="2027-01-01"', text))


def _festival_links(strip: str) -> list[str]:
    """The strip's /learn links less the #1920 Rashifal 2027 row, which is not a festival."""
    return [h for h in re.findall(r'<a href="(/learn/[^"]+)"', strip) if h != HUB]


def _expected():
    rows = festival_registry.next_with_articles(reading_today())
    assert rows, "the registry has no upcoming festival with an article to pin"
    return rows


def test_home_links_the_next_festival_pages_with_registry_dates(client):
    rows = _expected()
    resp = client.get("/")
    assert resp.status_code == 200
    strip = _strip(resp.text)
    for fest_date, _fest, article in rows:
        assert f'href="/learn/{article.slug}/"' in strip
        assert f'datetime="{fest_date.isoformat()}"' in strip
    # #1920: one non-festival row, the Rashifal 2027 page, rides the strip through 2027 except while the campaign runs.
    from astro_ai.routes.home import RASHIFAL_2027_CAMPAIGN_LAST_DAY

    hub_row = RASHIFAL_2027_CAMPAIGN_LAST_DAY < reading_today() and reading_today().year <= 2027
    assert len(re.findall(r"<li\b", strip)) == len(rows) + (1 if hub_row else 0)


def test_home_strip_hrefs_are_also_linked_from_festivals(client):
    """Anti-disagreement pin: a link on `/` that `/festivals` does not publish would
    send Google to a page the site itself does not list as upcoming."""
    rows = _expected()
    festivals = client.get("/festivals")
    assert festivals.status_code == 200
    for _d, _f, article in rows:
        assert f'href="/learn/{article.slug}/"' in festivals.text


def test_home_strip_has_no_duplicate_links(client):
    strip = _strip(client.get("/").text)
    hrefs = re.findall(r'<a href="(/learn/[^"]+)"', strip)
    assert hrefs, "strip has no links"
    assert len(hrefs) == len(set(hrefs)), hrefs


def test_home_strip_is_capped_at_three(client):
    strip = _strip(client.get("/").text)
    assert len(_festival_links(strip)) == 3


def test_home_is_200_without_a_strip_when_the_registry_raises(client, monkeypatch):
    def _boom(*a, **kw):
        raise RuntimeError("registry broke")

    monkeypatch.setattr(festival_registry, "upcoming", _boom)
    resp = client.get("/")
    assert resp.status_code == 200
    assert not _has_strip(resp.text)


def test_home_is_200_without_a_strip_when_nothing_is_upcoming(client, monkeypatch):
    monkeypatch.setattr(festival_registry, "upcoming", lambda *a, **kw: [])
    resp = client.get("/")
    assert resp.status_code == 200
    assert not _has_strip(resp.text)


def test_home_skips_a_festival_with_no_article(client, monkeypatch):
    """The strip exists to link pages, so an article-less festival is skipped, not shown
    bare, and the next one fills its place."""
    rows = _expected()
    first_slug = rows[0][1].slug
    real = festival_registry.learn_article_for
    monkeypatch.setattr(
        festival_registry, "learn_article_for",
        lambda fest, *a, **kw: None if fest.slug == first_slug else real(fest, *a, **kw),
    )
    strip = _strip(client.get("/").text)
    assert f'href="/learn/{rows[0][2].slug}/"' not in strip
    assert f'href="/learn/{rows[1][2].slug}/"' in strip
    assert len(_festival_links(strip)) == 3


def test_home_strip_in_hindi_carries_the_registry_hindi_name(client):
    first = _expected()[0][1]
    resp = client.get("/?lang=hi")
    assert resp.status_code == 200
    assert first.name_hi, "registry row has no Hindi name to pin"
    assert first.name_hi in html.unescape(_strip(resp.text))


# --- the Rashifal 2027 hub row (#1920) ---------------------------------------


def _after_the_campaign(monkeypatch):
    """The row gives way to the home page campaign, which links the same page higher up, so look at a day after it."""
    from astro_ai.routes import home as home_route

    rows = _expected()
    day = home_route.RASHIFAL_2027_CAMPAIGN_LAST_DAY + timedelta(days=1)
    monkeypatch.setattr(home_route, "reading_today", lambda: day)
    monkeypatch.setattr(festival_registry, "next_with_articles", lambda _d: rows)


def test_home_strip_carries_the_rashifal_2027_hub_row_with_its_date_and_name(client, monkeypatch):
    _after_the_campaign(monkeypatch)
    strip = _strip(client.get("/").text)
    assert f'<a href="{HUB}"' in strip
    assert _has_hub_row(strip)
    assert "Rashifal 2027" in strip
    hi = _strip(client.get("/?lang=hi").text)
    assert f'<a href="/hi{HUB}"' in hi and "राशिफल 2027" in html.unescape(hi)


def test_home_strip_dates_stay_in_order_until_the_hub_day(client):
    strip = _strip(client.get("/").text)
    days = re.findall(r'datetime="(\d{4}-\d{2}-\d{2})"', strip)
    assert days == sorted(days), days


@pytest.mark.parametrize("today,present", [(date(2027, 1, 31), False), (date(2027, 2, 1), True),
                                           (date(2027, 6, 1), True), (date(2028, 1, 1), False)])
def test_home_strip_hub_row_is_there_through_2027_and_gone_in_2028(client, monkeypatch, today, present):
    from astro_ai.routes import home as home_route

    rows = _expected()
    monkeypatch.setattr(home_route, "reading_today", lambda: today)
    # keep festival rows regardless of the frozen year so the strip itself exists on every parameter
    monkeypatch.setattr(festival_registry, "next_with_articles", lambda _d: rows)
    resp = client.get("/")
    assert resp.status_code == 200
    strip = _strip(resp.text)
    assert (f'href="{HUB}"' in strip) is present
    assert len(_festival_links(strip)) == 3


def test_home_has_no_hub_row_when_there_is_no_strip_and_is_200(client, monkeypatch):
    """Festivals gone means no strip at all; a lone hub row would hide that."""
    monkeypatch.setattr(festival_registry, "next_with_articles", lambda _d: [])
    resp = client.get("/")
    assert resp.status_code == 200
    # The nav and footer link the hub sitewide (rank audit 2026-12), so look for the
    # strip's own hub row, link and date together, not for the bare href.
    assert not _has_strip(resp.text) and not _has_hub_row(resp.text)


# --- the IST day, not the server's UTC date (#798) ----------------------------


def _freeze(monkeypatch, instant: datetime) -> None:
    from astro_ai import chart
    from astro_ai.routes import home as home_route

    class _Frozen(datetime):
        @classmethod
        def now(cls, tz=None):
            return instant.astimezone(tz) if tz else instant.replace(tzinfo=None)

    class _FrozenDate(date):
        @classmethod
        def today(cls):
            # The server's zone is UTC on Cloud Run: the instant's UTC date.
            return instant.astimezone(timezone.utc).date()

    monkeypatch.setattr(chart, "datetime", _Frozen)
    # home.py binds `date` at import; a route reading date.today() sees the UTC day.
    monkeypatch.setattr(home_route, "date", _FrozenDate)


def test_home_strip_starts_on_the_ist_day_not_the_utc_date(client, monkeypatch):
    # Anchor on a registry festival date D, then freeze at D 23:00 UTC, which is
    # D+1 04:30 IST. The UTC date is still D, so a route reading it would list the
    # festival on D; the IST day is D+1, so the strip must start after it.
    anchor = next(
        d for d, f in festival_registry.upcoming(date(2026, 12, 1))
        if festival_registry.learn_article_for(f, d) is not None  # date-aware (#2123): a 2027-only page is no anchor for a 2026 date
    )
    _freeze(monkeypatch, datetime(anchor.year, anchor.month, anchor.day, 23, 0, tzinfo=timezone.utc))
    ist_day = anchor + timedelta(days=1)
    assert reading_today() == ist_day, "the clock freeze did not reach reading_today"

    expected = festival_registry.next_with_articles(ist_day)
    stale = festival_registry.next_with_articles(anchor)
    assert expected[0][0] != stale[0][0], "anchor does not distinguish the two days"

    strip = _strip(client.get("/").text)
    first_date, _fest, first_article = expected[0]
    assert f'datetime="{first_date.isoformat()}"' in strip
    assert f'href="/learn/{first_article.slug}/"' in strip
    assert f'datetime="{anchor.isoformat()}"' not in strip, "listed a festival already past in IST"
    # First link in the strip is the IST day's first festival.
    assert re.findall(r'<a href="(/learn/[^"]+)"', strip)[0] == f"/learn/{first_article.slug}/"
