"""The two columns of the home page's first section end together, whoever looks at it.

Owner, 2026-12-30, with a picture of his own home page: "also check how is hero section having this empty space". The pixels are
measured in a browser by scripts/verify_empty_columns.py; what is pinned here is the arrangement they rest on.
"""
from __future__ import annotations

import importlib.util
import re
from datetime import date
from pathlib import Path

import pytest

from astro_ai.routes import home

ROOT = Path(__file__).resolve().parents[1]
BIRTH = {"name": "Asha", "birth_date": "1990-05-14", "birth_time": "06:20", "birth_place": "Mumbai"}
INTRO = 'href="/about" class="hover:text-bhagya-turmeric"'      # a link in the introduction and nowhere else


def _hero(client, lang="en", charts=0) -> str:
    for n in range(charts):
        client.post("/reading", data={**BIRTH, "birth_date": f"1990-05-{n + 1:02d}"}, follow_redirects=False)
    page = client.get(f"/?lang={lang}").text
    hero = page[page.index('class="hero-grid'):]
    return hero[:hero.index("ज्योतिषं नयनम्")]


def _left(hero: str) -> str:
    return re.search(r'<div class="(md:order-1 [^"]*)"', hero).group(1)


@pytest.mark.parametrize("lang", ["en", "hi"])
def test_with_a_saved_chart_the_2027_card_is_a_band_under_both_columns(client, lang):
    hero = _hero(client, lang, charts=1)
    assert 'class="campaign-2027 campaign-wide ' in hero and "row-span" not in _left(hero)
    assert re.search(r"min-width: 768px\)\s*\{ \.campaign-wide \{ grid-column: 1 / -1; \}", hero)


@pytest.mark.parametrize("lang", ["en", "hi"])
def test_without_a_chart_the_2027_card_fills_the_column_under_the_short_form(client, lang):
    hero = _hero(client, lang)
    assert 'class="campaign-2027 border' in hero and "md:row-span-2" in _left(hero)


@pytest.mark.parametrize("charts", [0, 1])
def test_the_introduction_moves_under_the_form_only_when_nothing_else_stands_there(client, monkeypatch, charts):
    """After the campaign's last day a new visitor's form would stand beside a left column twice as tall."""
    monkeypatch.setattr(home, "RASHIFAL_2027_CAMPAIGN_LAST_DAY", date(2000, 1, 1))
    hero = _hero(client, charts=charts)
    assert "campaign-2027" not in hero and hero.count(INTRO) == 1
    under_form = hero.find('<div class="md:order-3 md:col-start-2 min-w-0">')
    assert (under_form > 0) == (charts == 0)
    assert (0 < under_form < hero.index(INTRO)) == (charts == 0)


def test_the_introduction_is_said_once_while_the_campaign_runs(client):
    assert _hero(client).count(INTRO) == 1 and _hero(client, charts=1).count(INTRO) == 1


def _gate():
    spec = importlib.util.spec_from_file_location("verify_empty_columns", ROOT / "scripts/verify_empty_columns.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_browser_check_can_fail_and_looks_as_every_kind_of_visitor():
    gate = _gate()
    column = {"column": 1, "columns": 2, "empty": gate.LIMIT, "from": 900, "tall": 1500, "grid": "hero-grid"}
    assert gate.judge([column]) == []
    assert len(gate.judge([{**column, "empty": gate.LIMIT + 1}])) == 1
    assert {n for _, n, path in gate.VIEWS if path == "/"} == {0, 1, 3, 9, 10} and gate.LIMIT <= 280
    assert {n for _, n, _ in gate.AFTER_CAMPAIGN} >= {0, 1}


def test_the_browser_check_measures_a_page_that_stands_still():
    """A kundli's tiles start at opacity 0; measured in that first moment, their column read as empty (#2396)."""
    source = (ROOT / "scripts/verify_empty_columns.py").read_text()
    assert source.index("page.evaluate(STAND_STILL)") < source.index("page.evaluate(MEASURE)")
    script = _gate().STAND_STILL
    assert "document.getAnimations()" in script and "a.finish()" in script and "Number.isFinite" in script
