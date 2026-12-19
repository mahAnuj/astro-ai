"""Intrinsic width/height on the rashi grid and learn hero images — #1979.

Missing dimensions let the browser reserve no box, so the page shifts when the
image arrives (CLS). The twelve rashi silhouettes have different aspects (Virgo
673x901, Gemini 899x587), so a square hint would clip the tall ones; each slug
must carry its own real size, read here from the PNG IHDR rather than copied
from the template so the two cannot drift together.
"""
from __future__ import annotations

import re
import struct
from pathlib import Path

import pytest

STATIC = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "static"
SLUGS = [
    "aries", "taurus", "gemini", "cancer", "leo", "virgo",
    "libra", "scorpio", "sagittarius", "capricorn", "aquarius", "pisces",
]
ARTICLE = "/learn/rahu-mahadasha-ketu-antardasha/"


def _png_size(slug: str) -> tuple[int, int]:
    head = (STATIC / "rashi" / f"{slug}.png").read_bytes()[:24]
    assert head[:8] == b"\x89PNG\r\n\x1a\n", slug
    return struct.unpack(">II", head[16:24])


def _img_tag(html: str, src: str) -> str:
    m = re.search(r'<img\s[^>]*src="%s"[^>]*>' % re.escape(src), html, re.S)
    assert m, f"no <img src={src}> in page"
    return m.group(0)


@pytest.mark.parametrize("path", ["/rashifal", "/hi/rashifal"])
def test_rashi_grid_images_carry_real_png_dimensions(client, path):
    r = client.get(path)
    assert r.status_code == 200
    for slug in SLUGS:
        w, h = _png_size(slug)
        tag = _img_tag(r.text, f"/static/rashi/{slug}.png")
        assert f'width="{w}"' in tag, (path, slug, tag)
        assert f'height="{h}"' in tag, (path, slug, tag)


def test_rashi_dimensions_are_not_one_square_hint():
    # Guards the premise: if the PNGs ever became uniform this test is moot.
    sizes = {_png_size(s) for s in SLUGS}
    assert len(sizes) == 12


def test_learn_hero_img_has_dimensions_and_stays_decorative(client):
    html = client.get(ARTICLE).text
    m = re.search(r'<img\s[^>]*src="/static/learn/[^"]*hero\.svg"[^>]*>', html)
    assert m, "no hero <img> on the learn article"
    tag = m.group(0)
    assert 'width="320"' in tag and 'height="320"' in tag, tag
    assert 'alt=""' in tag, tag


def test_every_learn_hero_svg_is_320_square():
    heroes = sorted((STATIC / "learn").glob("*/hero.svg"))
    assert heroes, "no hero.svg files found"
    bad = [
        p.parent.name for p in heroes
        if 'viewBox="0 0 320 320"' not in p.read_text(encoding="utf-8")
    ]
    assert not bad, f"hero.svg without viewBox 0 0 320 320: {bad}"
