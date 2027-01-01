"""Today's reading leads on to the same sign's 2027 story (docs/decisions/2026-12-28-today-to-2027-step.md).

A tap on a sign opens that sign's page, and the page offers the same sign's 2027 twice: above the reading and after it, where the
headline is the published story's own first line.
"""
from __future__ import annotations

import html
import pathlib
import re

import pytest

STORIES = pathlib.Path(__file__).resolve().parents[1] / "src/astro_ai/templates/rashi_story/2027"
PAGES = [("en", "", "/rashifal/2027"), ("hi", "/hi", "/hi/rashifal/2027")]


@pytest.fixture(autouse=True)
def _no_cooldown():
    from astro_ai.routes import rashifal

    rashifal._regen_failures.clear()
    yield
    rashifal._regen_failures.clear()


def _text(fragment: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", fragment)).split())


@pytest.mark.parametrize("lang, prefix, hub", PAGES)
@pytest.mark.parametrize("slug", ["aries", "pisces"])
def test_the_reading_carries_the_signs_own_year(client, stub_llm, rashi_body, lang, prefix, hub, slug):
    stub_llm(lambda _n, lang: rashi_body(heading="Aries / Mesha", lang=lang))
    r = client.get(f"{prefix}/rashifal/{slug}")
    assert r.status_code == 200
    steps = re.findall(r'<a\b[^>]*\bhref="([^"]*)"[^>]*\bdata-cta="rashifal-2027"[^>]*>(.*?)</a>', r.text, re.S)
    assert [href for href, _ in steps] == [f"{hub}#{slug}"] * 2, "both are counted, both open this sign"
    headline = _text((STORIES / f"{slug}.{lang}.html").read_text(encoding="utf-8").split("</p>")[0])
    assert headline and headline in _text(steps[1][1])


@pytest.mark.parametrize("lang, prefix, hub", PAGES)
def test_a_tap_opens_the_signs_page(client, stub_llm, lang, prefix, hub):
    page = client.get(f"{prefix}/rashifal").text
    tiles = re.findall(r'<div class="rashi-card" data-rashi="([a-z]+)">\s*<a href="([^"]*)"', page)
    assert len(tiles) == 12
    assert all(href == f"{prefix}/rashifal/{slug}" for slug, href in tiles), tiles


def test_the_step_comes_right_after_the_reading_and_before_the_planet_notes(client, stub_llm, rashi_body):
    stub_llm(lambda _n, lang: rashi_body(heading="Aries / Mesha", lang=lang))
    page = client.get("/hi/rashifal/aries").text
    first, last = (m.start() for m in re.finditer(r'data-cta="rashifal-2027"', page))
    # The panel by its heading: the sentence above the reading names Chandra Bala too (2026-12-30).
    assert first < page.index('class="speakable-body') < last < page.index("आज की गणना")
