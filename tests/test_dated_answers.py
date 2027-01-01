"""The home page, the rashifal pages and the 2027 transits article open with a dated sentence, and it is the site's own arithmetic.

In the 30 days to 2026-12-30 ChatGPT opened the home page about 1,120 times for people and the transits article 327 times, and AI
assistants sent 8 visits. The pages now say in their first lines which day they are about, what holds and until when, with one
reason to come: your own kundli. Every value is recomputed here by another road: a minute-by-minute look at the sky, a published
date, or the panel further down the same page.
"""
from __future__ import annotations

import html
import re
from datetime import date, datetime, timedelta, timezone

import pytest

from astro_ai import chart, dated_answers, day_lines
from astro_ai.i18n import panchang_name, translate
from astro_ai.routes.deps import _pretty_date, _pretty_weekday

SIGNS = ["aries", "taurus", "gemini", "cancer", "leo", "virgo", "libra", "scorpio", "sagittarius", "capricorn", "aquarius", "pisces"]
IST = dated_answers.INDIA


def _said(page: str) -> str:
    """The one dated sentence of the page, as a reader sees it."""
    found = re.findall(r"<p\b[^>]*data-answer-sentence>(.*?)</p>", page, re.S)
    assert len(found) == 1, len(found)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", found[0]))).strip()


def _get(client, path: str) -> str:
    r = client.get(path)
    assert r.status_code == 200, (path, r.status_code)
    return r.text


@pytest.fixture(autouse=True)
def _no_cooldown():
    from astro_ai.routes import rashifal

    rashifal._regen_failures.clear()
    yield
    rashifal._regen_failures.clear()


# --- the figures ----------------------------------------------------------------------------------------------------------

# At 5 PM on 30 December 2026 the Moon has left the nakshatra it was in at sunrise (15:37, the panchang page's own time). At noon
# on the other days it has not, and a sentence that asked at sunrise would read the same.
@pytest.mark.parametrize("day, hour, moved", [
    (date(2026, 12, 30), 12, False), (date(2026, 12, 30), 17, True), (date(2027, 1, 14), 12, False), (date(2027, 6, 21), 12, False), (date(2028, 2, 29), 12, False),
])
def test_the_tithi_and_the_nakshatra_hold_to_the_minute_named_and_not_after(day, hour, moved):
    pan = chart.compute_panchang(chart.compute_chart("2000-01-01", "12:00", "Mumbai, India"), when=chart.rashifal_day_moment(day))
    now = datetime(day.year, day.month, day.day, hour, tzinfo=IST)
    got = dated_answers.day_in_city(pan, now)
    assert got["date"] == day
    at_sunrise = day_lines.LIMBS["nakshatra"](chart.julian_day_utc(pan.sunrise))[1]
    assert (got["nakshatra"].name != at_sunrise) is moved, "the nakshatra now, not the one at sunrise"
    assert (got["tithi"].name, got["tithi"].paksha) == (pan.tithi_name, pan.tithi_paksha), "the page's own tithi, the one at sunrise"
    for limb, held, since in (("tithi", got["tithi"], pan.sunrise), ("nakshatra", got["nakshatra"], now)):
        at = lambda when: day_lines.LIMBS[limb](chart.julian_day_utc(when))[1]  # noqa: E731, B023
        assert since < held.end < since + timedelta(hours=30)
        assert at(held.end - timedelta(minutes=1)) == held.name == at(since)
        assert at(held.end + timedelta(minutes=1)) == held.next_name != held.name
        assert held.end.utcoffset() == timedelta(hours=5, minutes=30), "said on the city's clock"


def test_the_panchang_page_and_the_sentence_end_the_tithi_at_the_same_minute():
    place = chart.compute_chart("2000-01-01", "12:00", "Mumbai, India")
    pan = chart.compute_panchang(place, when=chart.rashifal_day_moment(date(2026, 12, 30)))
    line = day_lines.day_lines(date(2026, 12, 30), place.birth_lat, place.birth_lon, place.birth_tz, pan.sunrise).lines["tithi"][0]
    ours = dated_answers.day_in_city(pan).get("tithi")
    assert (ours.name, f"{ours.end:%d %H:%M}") == (line.name, f"{line.end:%d %H:%M}")


# The dates are tests/test_gochar_2027_claims.py's, scanned from the ephemeris hour by hour on 2026-11-17.
@pytest.mark.parametrize("today, signs, retrograde, coming", [
    (date(2026, 12, 30), "leo pisces capricorn cancer", {"Jupiter"}, ("Jupiter", "cancer", date(2027, 1, 25))),
    (date(2027, 1, 26), "cancer pisces capricorn cancer", {"Jupiter"}, ("Saturn", "aries", date(2027, 6, 3))),
    (date(2027, 6, 4), "cancer aries capricorn cancer", set(), ("Jupiter", "leo", date(2027, 6, 26))),
    (date(2027, 9, 1), "leo aries capricorn cancer", {"Saturn"}, ("Saturn", "pisces", date(2027, 10, 20))),
    (date(2027, 10, 21), "leo pisces capricorn cancer", {"Saturn"}, ("Jupiter", "virgo", date(2027, 11, 26))),
])
def test_the_slow_planets_stand_where_the_scan_put_them(today, signs, retrograde, coming):
    sky = dated_answers.slow_planets(today)
    assert [p["name"] for p in sky["planets"]] == ["Jupiter", "Saturn", "Rahu", "Ketu"]
    assert " ".join(SIGNS[p["sign"]] for p in sky["planets"]) == signs
    assert {p["name"] for p in sky["planets"] if p["retrograde"]} == retrograde
    assert (sky["next"]["name"], SIGNS[sky["next"]["sign"]], sky["next"]["date"]) == coming


# --- the pages ------------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("lang", ["en", "hi"])
def test_the_home_page_dates_its_panchang_and_says_until_when(client, lang):
    page = _get(client, f"/?lang={lang}")
    said, today = _said(page), chart.local_today("Asia/Kolkata")
    pan = chart.compute_panchang(chart.compute_chart("2000-01-01", "12:00", "Mumbai, India"))
    facts = dated_answers.day_in_city(pan)
    for value in (_pretty_date(today.isoformat(), lang), _pretty_weekday(today, lang), panchang_name("Mumbai", lang), panchang_name(pan.tithi_name, lang),
                  panchang_name(facts["tithi"].next_name, lang), f"{facts['tithi'].end:%H:%M}", panchang_name(facts["nakshatra"].name, lang),
                  f"{facts['nakshatra'].end:%H:%M}", f"{pan.rahu_kaal_start:%H:%M}", f"{pan.rahu_kaal_end:%H:%M}"):
        assert value in said, (value, said)
    assert "{" not in said
    strip = page[:page.index('id="main-content"')]
    assert f'<time datetime="{today}">{_pretty_date(today.isoformat(), lang)}</time>' in strip, "the band under the header names the day"
    assert f'href="{"/hi" if lang == "hi" else ""}/kundli" data-cta="home-day-kundli"' in page


def test_the_home_page_stands_when_the_times_cannot_be_worked_out(client, monkeypatch):
    def broken(*_a, **_k):
        raise RuntimeError("no ephemeris")

    monkeypatch.setattr(dated_answers, "day_in_city", broken)
    page = _get(client, "/?lang=en")
    assert "data-answer-sentence" not in page and 'id="home-today-heading"' in page


@pytest.mark.parametrize("lang, prefix", [("en", ""), ("hi", "/hi")])
def test_a_signs_page_opens_with_its_day_and_the_panel_agrees(client, stub_llm, rashi_body, lang, prefix):
    stub_llm(lambda _n, lang: rashi_body(heading="Aries / Mesha", lang=lang))
    today = chart.reading_today()
    moons = set()
    for i, slug in enumerate(SIGNS):
        page = _get(client, f"{prefix}/rashifal/{slug}")
        said = _said(page)
        assert _pretty_date(today.isoformat(), lang) in said and _pretty_weekday(today, lang) in said and "{" not in said
        house = int(re.search(r"\(Moon in house (\d+)\)|\(चंद्रमा (\d+)वें भाव में\)", page).group(1 if lang == "en" else 2))
        moon = translate(lang, f"rashi_name_{SIGNS[(i + house - 1) % 12]}")
        moons.add(moon)
        assert moon in said and translate(lang, f"rashi_name_{slug}") in said
        strong = house in {1, 3, 6, 7, 10, 11}   # knowledge/vedic_reference.md 2A, the Moon's row
        assert translate(lang, "rashifal_day_strong" if strong else "rashifal_day_weak") in said
        first, last = (m.start() for m in re.finditer(r'data-cta="rashifal-2027"', page))
        own = page.index(html.escape(translate(lang, "home_day_own_link"), quote=False))
        assert first < page.index("data-answer-sentence") < page.index('class="speakable-body') < last < own, "the 2027 step keeps its places"
    assert len(moons) == 1, "one Moon for all twelve signs"


@pytest.mark.parametrize("lang, prefix", [("en", ""), ("hi", "/hi")])
def test_the_hub_names_the_six_signs_the_moon_is_strong_for(client, stub_llm, lang, prefix):
    page = _get(client, f"{prefix}/rashifal")
    said, today = _said(page), chart.reading_today()
    natal = chart.compute_chart("2000-01-01", "12:00", chart.RASHIFAL_REFERENCE_PLACE)
    sky = chart.compute_transit_snapshot(natal, when=chart.rashifal_day_moment(today))
    moon = next(chart.RASHIS.index(p.rashi) for p in sky.planets if p.name == "Moon")
    strong = [translate(lang, f"rashi_name_{s}") for i, s in enumerate(SIGNS) if (moon - i) % 12 + 1 in {1, 3, 6, 7, 10, 11}]
    assert len(strong) == 6 and ", ".join(strong) in said
    assert _pretty_date(today.isoformat(), lang) in said and translate(lang, f"rashi_name_{SIGNS[moon]}") in said and "{" not in said


def test_the_transits_article_opens_with_where_the_planets_are_today(client):
    page = _get(client, "/learn/gochar-2027-planetary-transits/")
    said, sky = _said(page), dated_answers.slow_planets()
    assert said.startswith(f"On {_pretty_date(chart.reading_today().isoformat())} Jupiter is in {translate('en', 'rashi_name_' + SIGNS[sky['planets'][0]['sign']])}")
    assert f"on {_pretty_date(sky['next']['date'].isoformat())}." in said
    assert page.index("data-answer-sentence") < page.index("<h1") < page.index("<article"), "first, and outside the article's pinned dates"
    assert 'href="/kundli"' in page[page.index("data-answer-sentence"):page.index("<h1")]


def test_the_transits_article_stands_when_the_sky_cannot_be_worked_out(client, monkeypatch):
    def broken(*_a, **_k):
        raise RuntimeError("no ephemeris")

    monkeypatch.setattr(dated_answers, "slow_planets", broken)
    page = _get(client, "/learn/gochar-2027-planetary-transits/")
    assert "data-answer-sentence" not in page and "<h1" in page and "<article" in page


def test_no_language_is_missing_a_value():
    slots = lambda s: set(re.findall(r"\{(\w+)\}", s))  # noqa: E731
    for key in ("home_day_sentence", "home_day_own", "rashifal_day_sentence", "rashifal_own", "rashifal_grid_day"):
        assert slots(translate("en", key)) == slots(translate("hi", key)), key


def test_a_day_with_no_ordinary_daylight_gets_no_sentence():
    pan = chart.compute_panchang(chart.compute_chart("2000-01-01", "12:00", "Mumbai, India"))
    import dataclasses

    assert dated_answers.day_in_city(dataclasses.replace(pan, daylight_ordinary=False)) is None
    assert dated_answers.day_in_city(None) is None
    assert dated_answers.day_in_city(pan, datetime(2026, 12, 30, 6, 30, tzinfo=timezone.utc))["nakshatra"].end.tzinfo is not None
