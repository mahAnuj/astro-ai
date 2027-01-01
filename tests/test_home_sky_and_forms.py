"""Redesign, step 2: the sky and the coins on the home page, and the rule that a form stays on the first screen.

Owner, 2026-12-29: "Looks good, implement it" and "Make sure form remains above the fold". The pixels are measured in a browser
by scripts/verify_form_fold.py; what is pinned here is what those pixels rest on, and that the sky says what the kundli says.
"""
from __future__ import annotations

import html as html_lib
import importlib.util
import json
import re
import shutil
import subprocess
from datetime import date, datetime, timezone
from pathlib import Path

import pytest

from astro_ai import home_sky
from astro_ai.chart import NAKSHATRAS, RASHIS, compute_chart
from astro_ai.i18n import planet_name, translate

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "src/astro_ai/templates"
SIGNS = ["aries", "taurus", "gemini", "cancer", "leo", "virgo", "libra", "scorpio", "sagittarius", "capricorn", "aquarius", "pisces"]


def _sky(page: str) -> dict:
    return json.loads(html_lib.unescape(re.search(r"data-sky='([^']*)'", page).group(1)))


# ── the sky ─────────────────────────────────────────────────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("day", [date(2026, 12, 29), date(2027, 3, 1), date(2027, 6, 26)])
def test_the_sky_and_the_kundli_put_every_planet_in_the_same_sign(day):
    chart = compute_chart(day.isoformat(), "20:00", "Mumbai, India")
    want = {p.name: RASHIS.index(p.rashi) for p in chart.planets if p.name in home_sky.PLANETS}
    assert len(want) == 9
    assert home_sky.signs(home_sky.evening(day)) == want


def test_a_planet_at_the_end_of_a_sign_is_not_pushed_into_the_next():
    """Rounding to the nearest tenth writes 29.96 as 30.0. The Moon crosses a sign every two or three days, so on many days a
    minute can be found where that would name the wrong sign."""
    before = datetime(2026, 12, 29, tzinfo=timezone.utc)
    for minute in range(0, 24 * 60):
        at = before.replace(hour=minute // 60, minute=minute % 60)
        lon = home_sky.now(at)[1]
        exact = home_sky._sid_calc_ut(home_sky.swe.julday(at.year, at.month, at.day, at.hour + at.minute / 60), home_sky.swe.MOON)[0][0]
        assert int(lon // 30) == int(exact // 30), at
        assert home_sky.moon([0.0, lon])["nakshatra"] == NAKSHATRAS[int(exact * 27 // 360)] or exact % (360 / 27) < 0.1


@pytest.mark.parametrize("lang", ["en", "hi"])
def test_the_page_carries_91_days_and_its_words_say_what_the_first_one_shows(client, lang):
    page = client.get(f"/?lang={lang}").text
    sky = _sky(page)
    assert len(sky["days"]) == 91 and all(len(d) == 8 and all(0 <= v < 360 for v in d) for d in sky["days"])
    assert sky["names"] == [planet_name(p, lang) for p in home_sky.PLANETS]
    assert sky["signs"] == [translate(lang, f"rashi_name_{s}") for s in SIGNS]
    line = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", re.search(r"<p data-sky-line.*?</p>", page, re.S).group(0)))
    for i, planet in ((1, "Moon"), (0, "Sun"), (4, "Jupiter")):
        said = translate(lang, "home_sky_in").replace("{planet}", planet_name(planet, lang)).replace("{sign}", sky["signs"][int(sky["days"][0][i] // 30)])
        assert said in line, (said, line)


def test_the_band_at_the_top_names_the_same_moon_as_the_sky(client):
    """The band's own copy is solved once a day; the Moon can change sign after that (seen 2026-12-29: Virgo above, Leo below)."""
    page = client.get("/").text
    band = page[page.index('aria-label="Today\'s Panchang"'):page.index('<main id="main-content"')]
    assert f"&middot; {RASHIS[int(_sky(page)['days'][0][1] // 30)].split(' ')[0]}</span>" in band


def test_a_broken_sky_costs_the_picture_and_not_the_page(client, monkeypatch):
    monkeypatch.setattr(home_sky, "now", lambda: 1 / 0)
    r = client.get("/")
    assert r.status_code == 200 and "data-sky=" not in r.text and 'id="kundli-form"' in r.text


def test_the_evenings_are_worked_out_once_a_day(monkeypatch):
    home_sky._cache.clear()
    calls = []
    monkeypatch.setattr(home_sky, "evening", lambda d: calls.append(d) or [0.0] * 8)
    home_sky.evenings(date(2027, 1, 1)), home_sky.evenings(date(2027, 1, 1))
    assert len(calls) == home_sky.DAYS - 1
    home_sky.evenings(date(2027, 1, 2))
    assert list(home_sky._cache) == [date(2027, 1, 2)], "yesterday's table is dropped"
    home_sky._cache.clear()


_NODE = r"""
const fs = require('fs'); eval(fs.readFileSync(process.argv[2], 'utf8'));
const {days, names, you, sizes} = JSON.parse(fs.readFileSync(0, 'utf8')), out = [];
const over = (a, b) => Math.max(0, (a[2] + b[2]) / 2 - Math.abs(a[0] - b[0])) * Math.max(0, (a[3] + b[3]) / 2 - Math.abs(a[1] - b[1]));
for (const [w, h] of sizes) {
  let fs_ = 16;
  const c = {set font(v) { fs_ = parseFloat(v.split(' ')[1]) }, measureText: t => ({width: [...t].length * fs_ * .56})};
  const s = {m: 0, asp: 1.34, up: .18, names, you, font: 'Hind'}, turn = Sky.calm(c, w, h, {...s, pos: days[0]});
  days.forEach((pos, d) => {
    const r = Sky.draw(c, w, h, {...s, pos, turn, dry: 1}), size = Math.max(12.5, Math.min(16, w / 26));
    const L = r.L.map(l => [l[1][0], l[1][1], l[4], size * .8, l[0]]);
    L.forEach((a, i) => {
      if (a[0] - a[2] / 2 < 0 || a[0] + a[2] / 2 > w || a[1] < 0 || a[1] > h) out.push([w, d, a[4], 'off the picture']);
      L.forEach((b, j) => { if (i < j && over(a, b) > 4) out.push([w, d, a[4], b[4], 'names overlap']) });
      r.G.forEach(g => { if (g[1] != a[4] && over(a, [g[2], g[3], g[4] * .6, g[4] * .6]) > 12) out.push([w, d, a[4], g[1], 'name on a planet']) });
    });
  });
}
console.log(JSON.stringify(out));
"""


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
@pytest.mark.parametrize("lang", ["en", "hi"])
def test_no_name_covers_another_name_or_another_planet_on_any_evening(tmp_path, lang):
    """Mercury sat on "You" and the Sun on Mercury in the first drawing. Checked for every evening of the slider, starting from
    three days of the year, at a small phone's width and a computer's."""
    script = tmp_path / "crowd.js"
    script.write_text(_NODE, encoding="utf-8")
    names = [planet_name(p, lang) for p in home_sky.PLANETS]
    for start in (date(2026, 12, 29), date(2027, 4, 20), date(2027, 8, 30)):
        days = [d + [(d[7] + 180) % 360] for d in home_sky.evenings(start)]
        got = subprocess.run(["node", str(script), str(ROOT / "src/astro_ai/static/js/sky.js")], text=True, capture_output=True, check=True,
                             input=json.dumps({"days": days, "names": names, "you": translate(lang, "home_sky_you"),
                                               "sizes": [[328, 197], [650, 390]]}))
        assert json.loads(got.stdout) == [], start


def test_the_sky_respects_a_visitor_who_asked_for_less_motion():
    js = (ROOT / "src/astro_ai/static/js/sky.js").read_text(encoding="utf-8")
    assert "prefers-reduced-motion: reduce" in js and "if(still()){paint()}else{" in js


# ── the coins ───────────────────────────────────────────────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("lang,prefix", [("en", ""), ("hi", "/hi")])
def test_every_coin_opens_its_own_sign_in_the_readers_language(client, lang, prefix):
    page = client.get(f"/?lang={lang}").text
    links = re.findall(r'<a href="([^"]*)" data-cta="rashi-coin"', page)
    assert links == [f"{prefix}/rashifal/{s}" for s in SIGNS]


# ── the form first ──────────────────────────────────────────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("lang", ["en", "hi"])
def test_on_the_home_page_the_form_comes_first_then_2027_then_the_sky(client, lang):
    page = client.get(f"/?lang={lang}").text
    order = [page.index(x) for x in ('id="kundli-form"', 'class="campaign-2027', "<h1 ", "data-sky-box", 'id="home-coins-heading"')]
    assert order == sorted(order)


def test_no_field_takes_the_focus_by_itself():
    """On a phone it opens the keyboard over half the page before the visitor has seen it."""
    bad = [str(p.relative_to(TEMPLATES)) for p in TEMPLATES.rglob("*.html")
           if re.search(r"<(?:input|textarea|select)\b[^>]*\sautofocus", re.sub(r"\{#.*?#\}", "", p.read_text(encoding="utf-8"), flags=re.S))]
    assert bad == []


def test_above_the_form_a_phone_shows_one_short_band_and_nothing_else(client):
    page = client.get("/").text
    band = page[page.index('aria-label="Today\'s Panchang"'):page.index('<main id="main-content"')]
    rows = re.findall(r'<div class="([^"]*items-center[^"]*min-w-0[^"]*)">', band)
    shown = [r for r in rows if not r.startswith("hidden sm:flex")]
    assert len(rows) == 6 and len(shown) == 2, rows
    rashifal = client.get("/rashifal").text
    assert "hidden sm:flex items-center gap-1" not in rashifal, "only the home page shortens it"


def test_what_the_short_band_leaves_out_is_further_down(client):
    page = client.get("/").text
    today = page[page.index('id="home-today-heading"'):]
    for word in ("Sunrise", "Abhijit", "Rahu Kaal", "Sunset", "Tithi", "Moon"):
        assert word in today[:today.index("</section>")], word


def _gate():
    spec = importlib.util.spec_from_file_location("verify_form_fold", ROOT / "scripts/verify_form_fold.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_browser_check_can_fail():
    good = {"bottom": 500, "fold": 576, "focus": "", "scrolled": 0, "wide": False, "small": []}
    judge = _gate().judge
    assert judge(good) == []
    for change in ({"bottom": 577}, {"focus": "name"}, {"scrolled": 40}, {"wide": True}, {"small": ["name"]}):
        assert len(judge({**good, **change})) == 1, change
    assert judge({"error": "no form"}) == ["no form"]


def test_the_browser_check_opens_every_page_whose_job_is_a_form():
    paths = {p for p, _, _ in _gate().PAGES}
    assert paths == {"/", "/kundli", "/matching", "/numerology", "/ask", "/panchang", "/muhurat", "/manglik-check", "/sade-sati-check",
                     "/kaal-sarp-check", "/numerology/compatibility", "/moon-sign"}
    assert (360, 640) in _gate().SCREENS and min(h for w, h in _gate().SCREENS if w > 1000) <= 641
