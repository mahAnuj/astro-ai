"""#2436: /moon-sign, the date-only Moon sign finder.

ORACLE: the 205 / 160 one-sign / two-sign split of 2027 is the issue's own measurement; the change
times are checked against a brute-force minute scan through chart._sid_calc_ut (not the bisection
under test). Sade Sati uses a frozen `now`.
"""
from __future__ import annotations

import re
from datetime import date, datetime, time, timedelta, timezone

import pytest
import swisseph as swe

from astro_ai.chart import _sid_calc_ut, julian_day_utc
from astro_ai.moon_sign import (
    IST, moon_sign_for_day, parse_day, parse_time, sade_sati_running,
)

FROZEN = datetime(2027, 1, 5, 6, 0, tzinfo=timezone.utc)   # Saturn in Pisces


def _brute_change(d: date) -> str | None:
    t0 = datetime.combine(d, time(0, 0), tzinfo=IST)
    prev = None
    for m in range(24 * 60):
        when = t0 + timedelta(minutes=m)
        s = int(float(_sid_calc_ut(julian_day_utc(when), swe.MOON)[0][0]) // 30)
        if prev is not None and s != prev:
            return when.strftime("%H:%M")
        prev = s
    return None


def test_2027_splits_into_205_one_sign_days_and_160_two_sign_days():
    one = sum(len(moon_sign_for_day(date(2027, 1, 1) + timedelta(days=i)).signs) == 1
              for i in range(365))
    assert (one, 365 - one) == (205, 160)


@pytest.mark.parametrize("d", [date(2027, 1, 1), date(2027, 1, 3), date(2027, 6, 16)])
def test_change_time_is_within_two_minutes_of_a_minute_scan(d):
    got = moon_sign_for_day(d)
    want = _brute_change(d)
    assert want is not None and got.change_time_ist is not None
    fmt = lambda s: int(s[:2]) * 60 + int(s[3:])
    assert abs(fmt(got.change_time_ist) - fmt(want)) <= 2


def test_a_given_time_picks_the_sign_at_that_instant():
    d = date(2027, 1, 1)
    res = moon_sign_for_day(d)
    assert len(res.signs) == 2
    assert moon_sign_for_day(d, time(0, 0)).sign_at_time == res.signs[0]
    assert moon_sign_for_day(d, time(23, 59)).sign_at_time == res.signs[1]
    assert moon_sign_for_day(d, time(4, 45)).near_change is True
    assert moon_sign_for_day(d, time(12, 0)).near_change is False


def test_sade_sati_follows_saturn_in_pisces():
    running = {i for i in range(12) if sade_sati_running(i, FROZEN)}
    assert running == {10, 11, 0}   # Aquarius, Pisces, Aries; Taurus and Gemini are not


def test_parsers_are_strict():
    assert parse_day("2027-01-01") == date(2027, 1, 1)
    assert parse_day("1850-01-01") is None and parse_day("2101-01-01") is None
    assert parse_day("nonsense") is None
    assert parse_time("") is None and parse_time("07:30") == time(7, 30)
    assert parse_time("25:99") is False and parse_time("abc") is False


# ---- routes ------------------------------------------------------------

def test_get_renders_the_form_and_ignores_the_query_string(client):
    r = client.get("/moon-sign?birth_date=2027-01-01")
    assert r.status_code == 200
    assert 'name="birth_date"' in r.text and 'data-tool="moon_sign"' in r.text
    assert "Your Moon sign" not in r.text
    assert "Lahiri" in r.text and "IST" in r.text


def test_post_a_one_sign_date_names_the_sign_once(client):
    r = client.post("/moon-sign", data={"birth_date": "2027-01-02"})
    assert r.status_code == 200
    assert "Your Moon sign" in r.text
    assert r.text.count("Libra (Tula)") == 1
    assert "/rashifal/libra" in r.text


def test_post_a_change_date_names_both_signs_and_the_ist_time(client):
    r = client.post("/moon-sign", data={"birth_date": "2027-01-01"})
    assert r.status_code == 200
    assert "Virgo (Kanya)" in r.text and "Libra (Tula)" in r.text
    assert "04:48" in r.text and "IST" in r.text


def test_the_result_is_linked_on_and_never_names_a_nakshatra(client):
    r = client.post("/moon-sign", data={"birth_date": "2027-01-02"})
    assert "Nakshatra" not in r.text and "nakshatra" not in r.text
    for href in ("/sade-sati-check", "/kundli"):
        assert href in r.text
    assert "data-subscribe-trigger" in r.text


def test_post_sets_no_cookie(client):
    r = client.post("/moon-sign", data={"birth_date": "2027-01-02"})
    assert "set-cookie" not in {k.lower() for k in r.headers}


@pytest.mark.parametrize("date_s,time_s", [
    ("not-a-date-ZZZ", ""), ("1850-01-01", ""), ("2027-01-01", "bad-time-QQQ"),
])
def test_bad_input_is_a_400_and_is_not_echoed(client, date_s, time_s):
    r = client.post("/moon-sign", data={"birth_date": date_s, "birth_time": time_s})
    assert r.status_code == 400
    for needle in ("ZZZ", "QQQ", "1850"):
        assert needle not in r.text


def test_sitemap_lists_the_page(client):
    assert "/moon-sign" in client.get("/sitemap.xml").text


def test_empty_date_is_the_pages_own_400_not_a_raw_422(client):
    r = client.post("/moon-sign", data={"birth_date": ""})
    assert r.status_code == 400
    assert "text/html" in r.headers["content-type"]


def test_the_convention_note_does_not_call_lahiri_universal(client):
    assert "the one this site uses" in client.get("/moon-sign").text
    assert "the one Vedic astrology uses" not in client.get("/moon-sign").text


def test_change_time_is_never_before_the_moon_has_changed_sign():
    from datetime import date, datetime
    from astro_ai.moon_sign import IST, _sign_at, moon_sign_for_day
    res = moon_sign_for_day(date(2027, 1, 1))
    assert res.change_time_ist
    h, m = map(int, res.change_time_ist.split(":"))
    shown = datetime(2027, 1, 1, h, m, tzinfo=IST)
    assert _sign_at(shown) == res.signs[1]
