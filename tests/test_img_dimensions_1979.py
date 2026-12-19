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


def _png_size_at(path: Path) -> tuple[int, int]:
    head = path.read_bytes()[:24]
    assert head[:8] == b"\x89PNG\r\n\x1a\n", path
    return struct.unpack(">II", head[16:24])


def _png_size(slug: str) -> tuple[int, int]:
    return _png_size_at(STATIC / "rashi" / f"{slug}.png")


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


def _svg_viewbox_size(path: Path) -> tuple[int, int]:
    root = re.search(r"<svg\b[^>]*>", path.read_text(encoding="utf-8"), re.S)
    assert root, f"no <svg> root in {path}"
    vb = re.search(r'viewBox="\s*[-\d.]+[ ,]+[-\d.]+[ ,]+([\d.]+)[ ,]+([\d.]+)\s*"', root.group(0))
    assert vb, f"no viewBox on {path}"
    return int(float(vb.group(1))), int(float(vb.group(2)))


def test_learn_index_hero_thumbnails_carry_the_svg_viewbox_size(client):
    # Expectation comes from each SVG on disk, not from the template or registry.
    r = client.get("/learn/")
    assert r.status_code == 200
    tags = re.findall(r'<img\s[^>]*src="/static/learn/[^"]*/hero\.svg"[^>]*>', r.text, re.S)
    linked = set(re.findall(r'/static/learn/[^"\s]*/hero\.svg', r.text))
    assert len(tags) >= 50, f"only {len(tags)} hero <img> on /learn/ - test would be vacuous"
    assert len(tags) == len(linked), (len(tags), len(linked))
    for tag in tags:
        src = re.search(r'src="([^"]+)"', tag).group(1)
        w, h = _svg_viewbox_size(STATIC / src.removeprefix("/static/"))
        assert f'width="{w}"' in tag and f'height="{h}"' in tag, (src, (w, h), tag)


def test_install_banner_icon_carries_the_png_size(client):
    r = client.get("/")
    assert r.status_code == 200
    tag = _img_tag(r.text, "/static/icons/icon-192.png")
    w, h = _png_size_at(STATIC / "icons" / "icon-192.png")
    assert f'width="{w}"' in tag and f'height="{h}"' in tag, (w, h, tag)
