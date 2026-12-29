"""Redesign, step 5: the sky that folds into the kundli, the houses a reader can press, and the nine planets as rows.

Everything these parts print is the computed chart said again, so the tests compare them with the chart and with the knowledge files.
"""
from __future__ import annotations

import html as html_lib
import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

from astro_ai import chart_view
from astro_ai.chart import RASHI_LORDS, RASHIS, compute_chart, planet_dignities

ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE = ROOT / "src/astro_ai/knowledge"
NATAL = "## Personality\n" + "The chart favours patient, deliberate work this season. " * 10 + "\n\n## Career\n" + "Steady work suits you. " * 20 + "\n"
BIRTHS = [("1990-05-14", "06:20"), ("1978-11-02", "23:41"), ("2003-01-30", "13:05"), ("1964-08-19", "03:12")]


@pytest.fixture
def pages(client, saved_chart, stub_llm):
    stub_llm(NATAL)
    saved_chart()
    return {lang: client.get(f"/kundli?lang={lang}").text for lang in ("en", "hi")}


def test_each_house_names_its_sign_its_planets_and_its_ruler():
    for day, clock in BIRTHS:
        chart = compute_chart(day, clock, "Mumbai")
        rows = chart_view.houses(chart)
        assert [r["n"] for r in rows] == list(range(1, 13)) and rows[0]["rashi"] == chart.lagna_rashi
        assert sorted(n for r in rows for n in r["planets"]) == sorted(p.name for p in chart.planets)
        for p in chart.planets:
            assert rows[p.house - 1]["rashi"] == p.rashi and p.name in rows[p.house - 1]["planets"]
        for r in rows:
            assert r["ruler"] == RASHI_LORDS[RASHIS.index(r["rashi"])]
            assert r["ruler"] in rows[r["ruler_house"] - 1]["planets"]


def test_the_folding_sky_holds_the_same_signs_as_the_chart():
    order = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]
    for day, clock in BIRTHS:
        chart = compute_chart(day, clock, "Mumbai")
        sky, by = chart_view.sky(chart), {p.name: p for p in chart.planets}
        assert [RASHIS[int(d // 30)] for d in sky["pos"]] == [by[n].rashi for n in order]
        assert RASHIS[int(sky["lag"] // 30)] == chart.lagna_rashi
        assert abs(sky["pos"][7] - sky["pos"][8]) == pytest.approx(180, abs=0.11)


def test_the_marks_beside_a_planet_are_the_ones_the_reading_is_given():
    for day, clock in BIRTHS:
        chart = compute_chart(day, clock, "Mumbai")
        states = chart_view.planet_states(chart)
        for planet, tags in planet_dignities(chart):
            shown = [en.upper() for _, en, _ in states[planet.name] if en != "Retrograde"]
            assert shown == [t.split(" (")[0] for t in tags], planet.name
        assert states["Rahu"] == states["Ketu"] == []          # always backwards, so it says nothing of them
        assert all(("Retrograde" in [en for _, en, _ in states[p.name]]) == p.retrograde for p in chart.planets if p.name not in ("Rahu", "Ketu"))


def test_what_a_house_and_a_planet_stand_for_comes_from_the_knowledge_files():
    """The words that carry each short list stand in that house's own section, or in that planet's row of the karaka table."""
    text = (KNOWLEDGE / "houses.md").read_text(encoding="utf-8").lower()
    sections = {int(n): body for n, body in re.findall(r"^## (\d+)(?:st|nd|rd|th) house(.*?)(?=^## |\Z)", text, re.S | re.M)}
    said = {1: ("body", "personality", "direction"), 2: ("saved money", "family", "speech", "food"), 3: ("younger siblings", "courage", "writing", "short\njourneys"),
            4: ("mother", "home", "vehicles", "education"), 5: ("children", "love affairs", "higher intellect"), 6: ("service", "daily health", "debts", "enemies"),
            7: ("spouse", "partnerships", "public"), 8: ("sudden", "hidden things", "inheritances", "in-laws"), 9: ("father", "teachers", "religion", "higher learning", "long-distance travel"),
            10: ("career", "status", "recognition"), 11: ("gains", "elder siblings", "friend", "wishes"), 12: ("expenditure", "foreign", "sleep", "moksha")}
    for n, words in said.items():
        assert all(w in sections[n] for w in words), (n, [w for w in words if w not in sections[n]])
    table = dict(re.findall(r"^\| (\w+) \| ([^|]+) \|$", (KNOWLEDGE / "grahas.md").read_text(encoding="utf-8").split("## 3. Main governance")[1].split("## 4.")[0], re.M))
    carries = {"Sun": "authority", "Moon": "mother", "Mars": "land", "Mercury": "Speech", "Jupiter": "children", "Venus": "marriage", "Saturn": "discipline", "Rahu": "Ambition", "Ketu": "Detachment"}
    for name, word in carries.items():
        assert word in table[name] and word.lower() in chart_view.PLANETS[name]["en"], name


def test_no_house_is_described_with_a_frightening_word():
    for words in chart_view.HOUSES.values():
        assert not re.search(r"death|enem|disease|illness|loss|evil|accident", " ".join(words["en"]), re.I)
        assert not re.search(r"मृत्यु|शत्रु|रोग|हानि|दुर्घटना", " ".join(words["hi"]))


def test_every_house_can_be_pressed_on_the_chart_and_under_it(pages):
    for lang, page in pages.items():
        cells = re.findall(r'<polygon points="([^"]+)" data-house="(\d+)" role="button" tabindex="0"[^>]*aria-label="([^"]+)"', re.sub(r"\s+", " ", page))
        assert [int(n) for _, n, _ in cells] == list(range(1, 13)) and len({p for p, _, _ in cells}) == 12
        assert re.findall(r'<button type="button" data-house="(\d+)"', page) == [str(n) for n in range(1, 13)]
        panels = re.findall(r'data-house-panel="(\d+)"( hidden)?', page)
        assert [p for p, hidden in panels if not hidden] == ["1"] and len(panels) == 12


def test_the_cells_cover_the_chart_once():
    def area(points):
        xy = [tuple(map(float, p.split(","))) for p in points.split()]
        return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(xy, [*xy[1:], xy[0]]))) / 2
    assert sum(map(area, chart_view.CELLS)) == pytest.approx(396 * 396)
    # House 1 is the diamond at the top, and the count runs to the left as on every North Indian chart.
    middle = [tuple(sum(float(p.split(",")[i]) for p in c.split()) / len(c.split()) for i in (0, 1)) for c in chart_view.CELLS]
    assert middle[0] == pytest.approx((200, 101), abs=1) and middle[3][0] < 110 and middle[6][1] > 290 and middle[9][0] > 290


def test_the_rows_hold_every_value_the_table_had(pages):
    chart = compute_chart("1990-05-14", "06:20", "Mumbai")
    page = pages["en"]
    rows = page[page.index("data-planet-rows"):]
    assert len(re.findall(r"<span data-pada>", rows)) == 9 and len(re.findall(r"House</strong>|House \d+</strong>", rows)) >= 9
    assert rows.count("/static/planets/") >= 9 and len(chart.planets) == 9


def test_the_sky_says_what_it_shows_and_is_left_out_of_print(pages):
    for page in pages.values():
        box = page[page.index("data-kundli-sky='"):]
        data = json.loads(html_lib.unescape(re.match(r"data-kundli-sky='([^']*)'", box).group(1)))
        assert len(data["pos"]) == len(data["names"]) == 9 and all(0 <= d < 360 for d in [*data["pos"], data["lag"]])
        assert re.findall(r'data-fold="(\d)" aria-pressed="(\w+)" disabled', box) == [("0", "true"), ("1", "false"), ("2", "false")]
        assert re.findall(r'data-fold-line="(\d)"( hidden)?', box) == [("0", ""), ("1", " hidden"), ("2", " hidden")]
        assert 'no-print" data-kundli-sky' in page and "<style>@media (scripting:none){[data-kundli-sky]{display:none}}</style>" in page


def test_a_yogas_source_is_always_on_the_page():
    """It used to appear only under a mouse pointer, so nobody on a phone ever saw it."""
    base = (ROOT / "src/astro_ai/templates/base.html").read_text(encoding="utf-8")
    assert "yoga-source" not in base
    assert 'class="yoga-source ' in (ROOT / "src/astro_ai/templates/result.html").read_text(encoding="utf-8")


def test_the_row_of_links_only_points_at_what_is_on_the_page(pages):
    for page in pages.values():
        nav = page[page.index('aria-label="' + ("इस पृष्ठ पर" if 'lang="hi"' in page[:400] else "On this page")):]
        for target in re.findall(r'href="#([a-z]+)"', nav[:nav.index("</nav>")]):
            assert page.count(f'id="{target}"') == 1, target


@pytest.mark.skipif(not shutil.which("node"), reason="needs node")
def test_a_visitor_who_asked_for_less_motion_gets_the_kundli_at_once_and_others_see_it_fold():
    """kundli.js in a small stand-in for a page: how many frames are drawn after a press, and where the drawing ends."""
    js = (ROOT / "src/astro_ai/static/js/kundli.js").read_text(encoding="utf-8")
    page = """
    const seen=[],frames=[];let now=0;const calmly=%s;
    const el=(a={})=>({a,hidden:false,disabled:true,style:{},on:{},getAttribute(k){return this.a[k]},setAttribute(k,v){this.a[k]=v},addEventListener(t,f){this.on[t]=f},append(){},getBoundingClientRect:()=>({width:300}),tagName:'BUTTON'});
    const steps=[0,1,2].map(n=>el({'data-fold':String(n)})),lines=[0,1,2].map(n=>el({'data-fold-line':String(n)})),place=el();
    const box=el({'data-kundli-sky':JSON.stringify({pos:[0],lag:5,names:['Sun'],you:'You',coins:'c',globes:'g'})});
    box.querySelector=()=>place;box.querySelectorAll=q=>q=='[data-fold]'?steps:lines;
    globalThis.window={Sky:{draw:(p,w,h,s)=>seen.push(s.m)}};globalThis.devicePixelRatio=1;globalThis.performance={now:()=>now};
    globalThis.matchMedia=()=>({matches:calmly});globalThis.requestAnimationFrame=f=>frames.push(f);
    globalThis.Image=function(){setTimeout(()=>this.onload())};
    globalThis.document={querySelectorAll:q=>q=='[data-kundli-sky]'?[box]:[],createElement:()=>Object.assign(el(),{isConnected:true,getContext:()=>({setTransform(){}})})};
    %s
    setTimeout(()=>{const before=seen.length;steps[2].on.click();while(frames.length){now+=100;frames.shift()(now)}
      console.log(JSON.stringify({drawn:seen.length-before,end:seen[seen.length-1],pressed:steps.map(s=>s.a['aria-pressed']),shown:lines.map(l=>!l.hidden)}))},50);
    """
    def run(calmly):
        return json.loads(subprocess.run(["node", "-e", page % (calmly, js)], capture_output=True, text=True, check=True).stdout)
    still, moving = run("true"), run("false")
    assert still["drawn"] == 1 and moving["drawn"] > 20
    for r in (still, moving):
        assert r["end"] == 2 and r["pressed"] == ["false", "false", "true"] and r["shown"] == [False, False, True]


def test_no_template_hides_anything_with_a_style_inside_noscript():
    """htmx parses the page it swaps in with scripting off, so a <style> inside <noscript> is a live one there. It hid the sky from
    every reader who had just sent the birth form, while a reload of the same page showed it."""
    bad = [p.name for p in (ROOT / "src/astro_ai/templates").rglob("*.html")
           if re.search(r"<noscript>(?:(?!</noscript>).)*<style", re.sub(r"\{#.*?#\}", "", p.read_text(encoding="utf-8"), flags=re.S), re.S)]
    assert bad == []
