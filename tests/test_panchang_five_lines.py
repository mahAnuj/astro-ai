"""Redesign, step 4: /panchang says until when. The end times are checked against a published almanac, not against this code.

ALMANAC is what drikpanchang.com prints for New Delhi on nine days of 2026, as transcribed (with each page's address) beside the rows
of scripts/verify_panchang_angas.py. "+1" is a time on the next date.
"""
from __future__ import annotations

import html as html_lib
import json
import math
import re
import shutil
import subprocess
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

from astro_ai import chart, day_lines, festivals
from astro_ai.routes import panchang as route

ROOT = Path(__file__).resolve().parents[1]
DELHI = (28.6139, 77.2090, "Asia/Kolkata")
IST = ZoneInfo("Asia/Kolkata")
ALIAS = {"Ayushmana": "Ayushman", "Garaja": "Gara", "Vanija": "Vanij", "Nagava": "Naga", "Kinstughna": "Kimstughna", "Chatushpada": "Chatushpada"}

ALMANAC = {
    "2026-01-15": {"tithi": [("Dwadashi", "20:16")], "yoga": [("Vriddhi", "20:38")], "karana": [("Taitila", "20:16"), ("Garaja", None)]},
    "2026-02-18": {"tithi": [("Pratipada", "16:57")], "yoga": [("Shiva", "22:45")], "karana": [("Bava", "16:57"), ("Balava", "04:31+1")]},
    "2026-03-19": {"tithi": [("Amavasya", "06:52")], "yoga": [("Shukla", "01:17+1"), ("Brahma", None)],
                   "karana": [("Nagava", "06:52"), ("Kinstughna", "17:55"), ("Bava", None)]},
    "2026-05-20": {"tithi": [("Chaturthi", "11:06")], "yoga": [("Shula", "14:10"), ("Ganda", None)],
                   "karana": [("Vishti", "11:06"), ("Bava", "21:42"), ("Balava", None)]},
    "2026-08-01": {"tithi": [("Tritiya", "23:07")], "yoga": [("Shobhana", "23:23"), ("Atiganda", None)], "karana": [("Vanija", "10:52"), ("Vishti", "23:07")]},
    "2026-09-25": {"tithi": [("Chaturdashi", "23:06")], "yoga": [("Shula", "14:51")], "karana": [("Garaja", "11:17"), ("Vanija", "23:06")]},
    "2026-10-11": {"tithi": [("Pratipada", "21:30")], "yoga": [("Vaidhriti", "21:05"), ("Vishkambha", None)], "karana": [("Kinstughna", "09:21"), ("Bava", "21:30")]},
    "2026-11-08": {"tithi": [("Chaturdashi", "11:27")], "yoga": [("Ayushmana", "03:03+1"), ("Saubhagya", None)],
                   "karana": [("Shakuni", "11:27"), ("Chatushpada", "23:56"), ("Nagava", None)]},
    "2026-11-09": {"tithi": [("Amavasya", "12:31")], "yoga": [("Saubhagya", "02:57+1"), ("Shobhana", None)], "karana": [("Nagava", "12:31"), ("Kinstughna", "01:12+1")]},
}


def _lines(iso: str, place=DELHI) -> day_lines.DayLines:
    lat, lon, tz = place
    day = date.fromisoformat(iso)
    sunrise, _ = chart._sunrise_sunset(day, lat, lon, ZoneInfo(tz))
    return day_lines.day_lines(day, lat, lon, tz, sunrise)


def test_every_end_time_is_the_published_almanacs_to_within_two_minutes():
    checked = 0
    for iso, limbs in ALMANAC.items():
        lines = _lines(iso)
        for limb, rows in limbs.items():
            for part, (name, end) in zip(lines.lines[limb], rows):
                assert part.name == ALIAS.get(name, name), (iso, limb)
                if end:
                    clock, _, plus = end.partition("+")
                    want = datetime.fromisoformat(f"{iso}T{clock}").replace(tzinfo=IST) + timedelta(days=int(plus or 0))
                    assert abs(part.end - want) <= timedelta(minutes=2), (iso, limb, name, part.end, want)
                    checked += 1
    assert checked >= 30


def test_the_parts_of_a_line_join_and_fill_the_day():
    for n in range(0, 365, 7):
        lines = _lines((date(2026, 1, 1) + timedelta(days=n)).isoformat())
        for limb, parts in lines.lines.items():
            assert parts[0].start is None and parts[0].left == 0, limb
            assert all(a.end == b.start for a, b in zip(parts, parts[1:])), limb
            assert sum(p.width for p in parts) == pytest.approx(100, abs=0.05) and parts[-1].end >= lines.finish, limb
            assert len(parts) <= 4


def test_a_day_when_the_clocks_change_keeps_real_time():
    """New York, 8 March 2026: sunrise to sunrise is about 24 hours though the clock jumps one."""
    lines = _lines("2026-03-07", (40.7128, -74.0060, "America/New_York"))
    assert abs((lines.finish.timestamp() - lines.begin.timestamp()) - 86400) < 300
    assert lines.finish.hour == lines.begin.hour + 1
    total = lines.finish.timestamp() - lines.begin.timestamp()
    for part in (p for parts in lines.lines.values() for p in parts[1:]):
        assert part.left == pytest.approx((part.start.timestamp() - lines.begin.timestamp()) / total * 100, abs=0.05)


def test_the_page_prints_the_end_times_and_the_date_of_one_after_midnight(client):
    page = client.get("/panchang/2026-12-29").text
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", page))
    assert "Krishna Shashti until 13:25" in text                                     # the first line of the page
    assert "until 13:25, then Vishti until 00:55 on 30 Dec, then Bava until 12:36 on 30 Dec" in text
    assert "until 15:43, then Uttara Phalguni until 15:37 on 30 Dec" in text
    assert re.search(r"Bhadra \(avoid\) 13:25 — 00:55 on 30 Dec", text)
    hindi = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", client.get("/panchang/2026-12-29?lang=hi").text))
    assert "कृष्ण षष्ठी 13:25 तक" in hindi and "13:25 तक, फिर 00:55 (30 दिसंबर) तक विष्टि" in hindi


def test_a_day_without_vishti_has_no_bhadra_box(client):
    assert not any(p.name == "Vishti" for p in _lines("2026-01-15").lines["karana"])
    assert "Bhadra (avoid)" not in client.get("/panchang/2026-01-15").text


def test_only_todays_page_has_a_mark_for_now(client):
    today = client.get("/panchang").text
    assert "data-lines=" not in client.get("/panchang/2026-01-15").text
    # Before sunrise the civil day has begun and the lines have not: no mark then either.
    if "data-lines=" in today:
        begin, finish = map(int, re.search(r'data-lines="(\d+),(\d+)"', today).groups())
        assert 23 * 3600 < finish - begin < 25 * 3600 and today.count("data-now ") == 5


def test_good_hours_are_green_and_hours_to_avoid_are_not(client):
    """The table used to compare with a word the code never says ("auspicious"), so the good hours were grey like the neutral one."""
    page = client.get("/panchang/2026-12-29").text
    table = page[page.index("<tbody>"):page.index("</tbody>")]
    rows = dict(re.findall(r'font-semibold">(\w+)</td>.*?(bg-[\w-]+) text', table, re.S))
    assert {n for n, c in rows.items() if c == "bg-emerald-100"} == {"Labh", "Amrit", "Shubh"}
    assert {n for n, c in rows.items() if c == "bg-amber-50"} == {"Rog", "Kaal", "Udveg"} and rows["Chal"] == "bg-bhagya-wash"
    # The words above and below the table rate Udveg the way the table does.
    assert "<strong>Rog / Kaal / Udveg</strong> avoid; <strong>Chal</strong> neutral" in page
    assert "Rog / Kaal / Udveg (avoid), Chal (neutral)" in page


def _area(path: str) -> float:
    """How much of a unit Moon at the origin a dark path covers, from its two arcs."""
    _, left_right, rx, bulge = re.match(r"M(\S+) \S+A1 1 0 0 ([01]) \S+ \S+A(\S+) 1 0 0 ([01])", path).groups()
    half, ellipse = math.pi / 2, math.pi / 2 * float(rx)
    return half + ellipse if left_right == bulge else half - ellipse


def test_the_moon_is_dark_when_new_whole_when_full_and_lit_on_the_right_while_it_grows():
    share = {a: _area(day_lines.moon_dark(a, 0, 0, 1)) / math.pi for a in (1, 60, 90, 120, 179, 181, 240, 270, 300, 359)}
    assert share[1] > 0.99 and share[359] > 0.99 and share[179] < 0.01 and share[181] < 0.01
    for angle, dark in share.items():
        assert dark == pytest.approx((1 + math.cos(math.radians(angle))) / 2, abs=0.006), angle
    # The dark edge runs down the left while the Moon grows (sweep 0) and down the right while it shrinks.
    assert "A1 1 0 0 0 0 1A" in day_lines.moon_dark(60, 0, 0, 1) and "A1 1 0 0 1 0 1A" in day_lines.moon_dark(300, 0, 0, 1)


@pytest.mark.skipif(not shutil.which("node"), reason="needs node")
def test_the_slider_draws_the_same_moon_as_the_page():
    js = (ROOT / "src/astro_ai/static/js/panchang.js").read_text(encoding="utf-8")
    body = js[js.index("function dark("):js.index("function moon(")]
    angles = [6 + 12 * i for i in range(30)]
    out = json.loads(subprocess.run(["node", "-e", f"{body};console.log(JSON.stringify({angles}.map(a=>dark(a,100,100,97))))"],
                                    capture_output=True, text=True, check=True).stdout)
    assert out == [day_lines.moon_dark(a, 100, 100, 97) for a in angles]


def test_the_month_marks_the_festival_days_and_the_full_moon(client):
    month = route._month(date(2026, 12, 29), "Asia/Kolkata", "hi")
    days = [d for w in month["weeks"] for d in w if d]
    assert month["title"] == "दिसंबर 2026" and [d["day"] for d in days] == list(range(1, 32))
    assert {d["day"] for d in days if d["festival"]} == {d.day for n in range(31) if festivals.festivals_for_date(d := date(2026, 12, 1) + timedelta(days=n))}
    assert max(days, key=lambda d: -abs(d["angle"] - 180))["day"] in (23, 24)       # Purnima on 23 December 2026
    page = client.get("/panchang/2026-12-29").text
    # A link, or a button once December 2026 is more than a year away (panchang_window.py).
    assert len(re.findall(r'(?:href|formaction)="/panchang/2026-12-\d\d" class="block min-h', page)) == 31
    assert page.count('aria-current="date"') == 1


def test_the_moon_slider_names_the_thirty_tithis_in_both_languages(client):
    for lang, first in (("en", "Shukla Pratipada"), ("hi", "शुक्ल प्रतिपदा")):
        page = client.get(f"/panchang/2026-01-15?lang={lang}").text
        moon = json.loads(html_lib.unescape(re.search(r"data-moon='([^']*)'", page).group(1)))
        assert len(set(moon["names"])) == 30 and moon["names"][0] == first and moon["angle"] == pytest.approx(_lines("2026-01-15", (19.076, 72.8777, "Asia/Kolkata")).angle, abs=0.2)


def test_the_moons_picture_is_lit_on_the_side_that_is_lit(client):
    """The picture's own light comes from the left. A waxing Moon is lit on the right: without the turn its bright edge is drawn dark."""
    waxing, waning = (client.get(f"/panchang/{d}?lang=en").text for d in ("2027-01-15", "2026-01-15"))
    assert '<image data-moon-face' in waxing and '<image data-moon-face' in waning
    assert 'transform="matrix(-1 0 0 1 200 0)"' in waxing and 'transform="matrix(-1 0 0 1 200 0)"' not in waning
    js = (ROOT / "src/astro_ai/static/js/panchang.js").read_text(encoding="utf-8")
    assert "if (angle < 180) face.setAttribute('transform', 'matrix(-1 0 0 1 200 0)'); else face.removeAttribute('transform');" in js


def test_a_polar_day_keeps_its_lines_and_draws_no_hours(client, monkeypatch):
    monkeypatch.setattr(chart, "geocode_place", lambda place: (69.6492, 18.9553, "Europe/Oslo"))
    page = client.get("/panchang/2026-05-17", params={"city": "Tromso"}).text
    assert "No ordinary sunrise-to-sunset day" in page and "Five limbs, five lines" in page
    assert "Choghadiya — 8 daytime windows" not in page and "Sunrise / Sunset" not in page


def test_the_festivals_ahead_are_on_todays_page_and_not_on_a_dated_one(client):
    assert "Festivals coming up" in client.get("/panchang").text
    assert "Festivals coming up" not in client.get("/panchang/2027-11-03").text
    rows = route._coming_up(date(2027, 10, 26), "en")
    assert [r["iso"] for r in rows] == ["2027-10-27", "2027-10-28", "2027-10-29"] and rows[0]["name"].startswith("Dhanteras")
