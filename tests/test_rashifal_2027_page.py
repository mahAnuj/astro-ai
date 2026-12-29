"""Rashifal 2027 is a Rashifal page with its own header menu and a home page campaign (owner, 2026-12-26).

The owner's words: "why not create a new page when hovering over rashifal in header as rashifal daily and rashifal 2027. I don't
think it should be a learn page", and "we should also show a campaign on home page to see 2027 rashifal".
docs/decisions/2026-12-26-rashifal-2027-page.md. What the page SAYS is checked by the test_rashifal_2027_* files and by
test_rashi_story.py; the redirects and the language tags by test_hindi_urls.py. This file checks where the page lives, how a
reader gets to it, and that the campaign goes away by itself.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "src" / "astro_ai" / "templates"
EN, HI = "/rashifal/2027", "/hi/rashifal/2027"
SIGNS = ["aries", "taurus", "gemini", "cancer", "leo", "virgo", "libra", "scorpio", "sagittarius", "capricorn", "aquarius",
         "pisces"]


def _get(client, path: str) -> str:
    r = client.get(path, follow_redirects=False)
    assert r.status_code == 200, (path, r.status_code, r.headers.get("location"))
    return r.text


def _main(html: str) -> str:
    return re.search(r"<main\b.*?</main>", html, re.S).group(0)


def _pin_deps(monkeypatch, y: int, m: int, d: int) -> None:
    from astro_ai.routes import deps

    class _Pinned(date):
        @classmethod
        def today(cls):
            return cls(y, m, d)

    monkeypatch.setattr(deps, "date", _Pinned)


# ---------------------------------------------------------------------------------------------- the page and its address
@pytest.mark.parametrize("path", [EN, HI])
def test_the_signs_come_first_then_the_stories_then_the_detail(client, path):
    """The owner, 2026-12-26: "the actual content is burried too low in the page"."""
    main = _main(_get(client, path))
    grid = [main.index(f'href="#{s}"') for s in SIGNS]
    stories = [main.index(f'<section id="{s}"') for s in SIGNS]
    assert grid == sorted(grid) and stories == sorted(stories) and grid[-1] < stories[0] < stories[-1] < main.index("/planets")
    # before the signs: the title, one line and nothing else
    before = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", main[:grid[0]])).strip()
    assert len(before) <= 80, before
    # and nothing between them and the first story but the heading a screen reader needs and the line on why the dates are shared
    between = re.sub(r"<style>.*?</style>", "", main[main.index("</nav>"):stories[0]], flags=re.S)
    line = re.search(r'<p class="mb-4 text-sm text-bhagya-muted">(.*?)</p>', between, re.S)
    assert line and len(line.group(1)) <= 180, between
    between = between.replace(line.group(0), "")
    assert len(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", between)).strip()) <= 45, between
    for gone in ("<table", "callout", "rashi-detail"):
        assert gone not in main, gone


@pytest.mark.parametrize("path", [EN, HI])
def test_one_story_shows_at_a_time_and_all_twelve_are_in_the_html(client, path):
    main = _main(_get(client, path))
    assert "<script" not in main.split("</article>")[0], "the page chooses a story by its address, without a script"
    css = re.search(r"@supports selector\(:has\(:target\)\) \{(.*?)\n  \}\n</style>", main, re.S).group(1)
    closed = ".rashi-sign:not(:target, :has(:target))"
    assert f".rashi-year:has(:target) > {closed} {{ display: none; }}" in css, "the other eleven step aside"
    assert f"{closed} > .rashi-story > :not(:first-child) {{ display: none; }}" in css, "unpicked, a sign shows its first line"
    outside = main.split("@supports")[0] + main.split("</style>", 1)[1]
    assert "display: none" not in outside and not re.search(r"<(?:section|div|p|ul)\b[^>]*\shidden\b", outside), "without :has() every story is in full"
    assert main.count('<div class="rashi-story ') == 12
    for s in SIGNS:   # the picked sign is marked in the grid, also through the ids the first Hindi links used
        assert f'body:has(#{s}:target, #{s}-2027:target) .rashi-year-grid a[href="#{s}"]' in css, s


@pytest.mark.parametrize("path", [EN, HI])
def test_a_story_opens_below_its_heading_and_its_paragraphs_do_not_run_together(client, path):
    """Seen on the live Hindi page on a phone: the tile hid the sign's name under the header, and two paragraphs had no gap."""
    main = _main(_get(client, path))
    assert re.search(r"\.rashi-sign \{[^}]*scroll-margin-top: 4\.5rem;", main) and ".rashi-story { scroll-margin-top: 8rem; }" in main
    assert ".rashi-story > p { margin: 0 0 1rem; }" in main
    assert len(re.findall(r'<div class="rashi-story [^"]*"[^>]*>\s*<p[^>]*>.*?</p>\s*<p>', main, re.S)) == 12


@pytest.mark.parametrize("path,words", [
    (EN, ("All 12 signs share the same dates", "Jupiter and Saturn", "same day for everyone", "house", "counted from your Moon sign")),
    (HI, ("तारीख़ें एक जैसी हैं", "गुरु और शनि", "सबके लिए एक ही दिन", "भाव", "चंद्र राशि से गिनकर")),
])
def test_the_page_says_why_every_sign_has_the_same_dates_and_it_is_true(client, path, words):
    """The owner, 2026-12-26: "the dates mentioned are same in all rashis. I hope that is grounded in rules and not copy paste error"."""
    main = _main(_get(client, path))
    line = main[main.index("</nav>"):main.index('<section id="aries"')].split("</h2>")[1]
    assert all(w in line for w in words), line
    dates, houses = {}, {}
    for s, body in zip(SIGNS, re.split(r'<section id="[a-z]+" class="rashi-sign"', main)[1:]):
        dates[s] = tuple(re.findall(r"\d+ [^\s:,<]+", " ".join(re.findall(r"<li><strong>(.*?)</strong>", body))))
        houses[s] = tuple(re.findall(r"(\d+)[a-z]{2} house from your Moon sign" if path == EN else r"भाव (\d+) में", body))
    assert len(set(dates.values())) == 1 and len(set(dates["aries"])) == 5, "the line promises one set of dates"
    assert len(set(houses.values())) == 12 and all(houses.values()), "and a different set of houses for each sign"


@pytest.mark.parametrize("path,en", [(EN, True), (HI, False)])
def test_the_dates_in_the_fold_are_the_ephemeris_moves(client, path, en):
    from test_rashifal_2027_claims import ZODIAC, _oracle

    from astro_ai.i18n import translate

    months = {1: "जनवरी", 6: "जून", 10: "अक्टूबर", 11: "नवंबर"}
    aries = _oracle("Aries")   # counted from Aries, house n is sign n
    moves = sorted((when, planet, ZODIAC[house - 1]) for planet in ("Saturn", "Jupiter")
                   for when, house in aries[planet] if when)
    fold = re.search(r'<details class="mb-2">\s*<summary[^>]*>[^<]*2027[^<]*</summary>\s*<ul[^>]*>(.*?)</ul>',
                     _main(_get(client, path)).split('id="pisces-2027"')[1], re.S)
    lines = [re.sub(r"\s+", " ", x).strip() for x in re.findall(r"<li>(.*?)</li>", fold.group(1), re.S)]
    assert len(moves) == 5 and len(lines) == 6
    for (when, planet, sign), line in zip(moves, lines):
        if en:
            assert line.startswith(f"{when.day} {when:%B}: {planet} ") and re.search(rf"\b{sign}\b", line), (when, planet, sign, line)
        else:
            name = {"Saturn": "शनि", "Jupiter": "गुरु"}[planet]
            assert line.startswith(f"{when.day} {months[when.month]}: ") and name in line, (when, planet, line)
            assert translate("hi", f"rashi_name_{sign.lower()}") in line, (sign, line)
    rahu, ketu = (ZODIAC[h - 1] for h in aries["nodes"])
    want = (f"Rahu is in {rahu} and Ketu in {ketu}" if en else
            f"राहु {translate('hi', 'rashi_name_' + rahu.lower())} राशि में और केतु {translate('hi', 'rashi_name_' + ketu.lower())} राशि में")
    assert want in lines[-1], lines[-1]


@pytest.mark.parametrize("path,other", [(EN, HI), (HI, EN)])
def test_the_positions_and_sources_have_their_own_page_that_search_engines_skip(client, path, other):
    assert f'href="{path}/planets"' in _main(_get(client, path))
    html = _get(client, f"{path}/planets")
    assert '<meta name="robots" content="noindex, follow">' in html
    main = _main(html)
    assert main.count("<table") == 1 and f'href="{path}"' in main and f'href="{other}/planets"' in main
    assert 'class="rashi-story' not in main, "the stories stay on one page"
    assert "/planets<" not in client.get("/sitemap.xml").text


@pytest.mark.parametrize("path", [EN, HI])
def test_every_sign_tile_has_its_own_small_picture_with_its_real_size(client, path):
    import struct

    main = _main(_get(client, path))
    for s in SIGNS:
        blob = (ROOT / "src/astro_ai/static/rashi/thumb" / f"{s}.webp").read_bytes()
        assert blob[:4] == b"RIFF" and blob[8:12] == b"WEBP" and len(blob) < 8000, s
        assert blob[12:16] == b"VP8X", s
        w, h = (1 + struct.unpack("<I", blob[i:i + 3] + b"\0")[0] for i in (24, 27))
        assert f'src="/static/rashi/thumb/{s}.webp" width="{w}" height="{h}" alt=""' in main, (s, w, h)


def _alpha(path: Path) -> list[bytes]:
    """The alpha channel of an 8-bit RGBA PNG, row by row, with the standard library only."""
    import struct
    import zlib

    blob, pos, idat = path.read_bytes(), 8, b""
    while pos < len(blob):
        size, kind = struct.unpack(">I4s", blob[pos:pos + 8])
        data = blob[pos + 8:pos + 8 + size]
        if kind == b"IHDR":
            w, h, depth, color, _, _, interlace = struct.unpack(">IIBBBBB", data)
            assert (depth, color, interlace) == (8, 6, 0), path
        idat += data if kind == b"IDAT" else b""
        pos += size + 12
    raw, stride, prev, rows = zlib.decompress(idat), w * 4, bytearray(w * 4), []
    for y in range(h):
        f, line = raw[y * (stride + 1)], bytearray(raw[y * (stride + 1) + 1:(y + 1) * (stride + 1)])
        for i in range(stride):
            a, b, c = (line[i - 4] if i > 3 else 0), prev[i], (prev[i - 4] if i > 3 else 0)
            pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
            line[i] = (line[i] + (0, a, b, (a + b) // 2, a if pa <= pb and pa <= pc else b if pb <= pc else c)[f]) & 255
        rows.append(bytes(line[3::4]))
        prev = line
    return rows


@pytest.mark.parametrize("sign,x0,x1,first", [("libra", 0, 687, 100), ("sagittarius", 380, 430, 60)])
def test_two_signs_carry_no_scrap_of_the_picture_above_them(sign, x0, x1, first):
    """Both pictures were cut from one sheet with a scrap of the row above left in, seen as a stray mark in the sign picker."""
    import struct

    static = ROOT / "src/astro_ai/static/rashi"
    alpha = _alpha(static / f"{sign}.png")
    assert not any(any(row[x0:x1]) for row in alpha[:first]), "nothing above the drawing"
    ys = [y for y, row in enumerate(alpha) if max(row) > 8]
    xs = [x for x in range(len(alpha[0])) if any(row[x] > 8 for row in alpha)]
    blob = (static / "thumb" / f"{sign}.webp").read_bytes()
    w, h = (1 + struct.unpack("<I", blob[i:i + 3] + b"\0")[0] for i in (24, 27))
    assert abs(h - w * (ys[-1] - ys[0] + 1) / (xs[-1] - xs[0] + 1)) <= 1, "the small copy is cut to the drawing"


def test_it_is_not_a_learn_page_any_more(client):
    from astro_ai import learn_registry

    index = _main(_get(client, "/learn/"))
    assert "rashifal-2027" not in index and EN not in index
    assert index.count('href="/learn/sade-sati/"') >= 1, "the index still lists the articles"
    assert "rashifal-2027" not in {a.slug for a in learn_registry.learn_articles()}
    assert [a.slug for a in learn_registry.all_articles() if a.path] == ["rashifal-2027"]
    crumbs = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', _get(client, EN), re.S)]
    trail = [c for c in crumbs if c.get("@type") == "BreadcrumbList"]
    assert len(trail) == 1
    assert [i["name"] for i in trail[0]["itemListElement"]] == ["Home", "Rashifal", "Rashifal 2027"]
    assert trail[0]["itemListElement"][2]["item"].endswith(EN)


def test_nothing_on_the_site_links_the_old_address(client):
    """A link to a redirect costs the reader a hop and tells Google the old address still counts."""
    bad = [f"{p.relative_to(TEMPLATES)}: {m}" for p in TEMPLATES.rglob("*.html")
           for m in re.findall(r'(?:href|url)[^"\']*["\'][^"\']*/learn/rashifal-2027[^"\']*', p.read_text(encoding="utf-8"))]
    assert not bad, bad
    xml = _get(client, "/sitemap.xml")
    assert "learn/rashifal-2027" not in xml
    assert len(re.findall(r"<loc>[^<]*/rashifal/2027</loc>", xml)) == 2, "one entry per language"
    for page in (EN, HI, "/", "/rashifal", "/hi/rashifal", "/learn/sade-sati/", "/learn/gochar-2026-planetary-transits/",
                 "/learn/gochar-2027-planetary-transits/"):
        html = _get(client, page)
        assert not re.search(r"(?<!/static)/learn/rashifal-2027", html), page   # the hero image keeps its folder
        assert f'href="{EN}"' in html or f'href="{HI}"' in html, page


# ------------------------------------------------------------------------------------------------------ the header menu
def _nav(html: str) -> str:
    return html.split('aria-label="Main"', 1)[1].split("</nav>", 1)[0]


def _menu(html: str) -> list[tuple[str, str]]:
    """[(href, label)] of the list under Today."""
    panel = _nav(html).split('id="nav-rashifal-menu"', 1)[1].split("</div>", 1)[0]
    return [(h, " ".join(re.sub(r"<[^>]+>", " ", t).split())) for h, t in re.findall(r'<a href="([^"]*)"[^>]*>(.*?)</a>', panel, re.S)]


@pytest.mark.parametrize("page,daily,entries", [
    ("/panchang", "/rashifal", [("/rashifal", "Daily Rashifal"), (EN, "Rashifal 2027"), ("/panchang", "Panchang Today")]),
    (EN, "/rashifal", [("/rashifal", "Daily Rashifal"), (EN, "Rashifal 2027"), ("/panchang", "Panchang Today")]),
    (HI, "/hi/rashifal", [("/hi/rashifal", "आज का राशिफल"), (HI, "राशिफल 2027"), ("/panchang", "आज का पंचांग")]),
])
def test_rashifal_in_the_header_opens_to_daily_and_the_year(client, monkeypatch, page, daily, entries):
    _pin_deps(monkeypatch, 2026, 12, 26)
    html = _get(client, page)
    assert _menu(html) == entries
    group = _nav(html).split("data-nav-hover", 1)[1].split('id="nav-rashifal-menu"', 1)[0]
    # the word itself is a plain link to the daily page, and a real button beside it opens the menu
    assert re.search(rf'<a href="{daily}"[^>]*>(?:Today|आज)</a>', group), group
    button = re.search(r"<button\b[^>]*>", group).group(0)
    for want in ('type="button"', "nav-dropdown-trigger", 'aria-expanded="false"', 'aria-controls="nav-rashifal-menu"',
                 'aria-label="'):
        assert want in button, (want, button)


def test_the_year_is_listed_once_in_the_header(client, monkeypatch):
    """Once under Today and once in the Menu panel, which is all a phone has."""
    _pin_deps(monkeypatch, 2026, 12, 26)
    nav = _nav(_get(client, "/panchang"))
    row, menu = nav.split('id="nav-menu"', 1)
    for where, part in (("the list under Today", row), ("the Menu panel", menu)):
        assert part.count(f'href="{EN}"') == 1, where
    assert "Horoscope 2027" not in nav and "needs_chart=yearly" not in nav


def test_the_menu_panel_holds_every_page_the_header_links(client, monkeypatch):
    """The Menu is the whole site on a phone: a page in the header's row and missing from it cannot be reached there."""
    _pin_deps(monkeypatch, 2026, 12, 26)
    for page in ("/panchang", HI):
        row, menu = _nav(_get(client, page)).split('id="nav-menu"', 1)
        links = lambda part: set(re.findall(r'<a href="([^"]*)"', part)) - {"/"}  # noqa: E731
        assert links(row) <= links(menu), links(row) - links(menu)
        for tool in ("/festivals", "/muhurat", "/manglik-check", "/sade-sati-check", "/kaal-sarp-check", "/dasha", "/numerology"):
            assert tool in links(menu), tool


def test_a_year_without_a_page_leaves_a_plain_rashifal_link(client, monkeypatch):
    _pin_deps(monkeypatch, 2030, 6, 15)
    nav = _nav(_get(client, "/panchang"))
    assert "nav-rashifal-menu" not in nav and nav.count('href="/rashifal"') == 2   # the word in the row, and the Menu
    assert 'href="/?needs_chart=yearly"' in nav, "the yearly link is back in the Menu"


_NAV_DRIVER = r"""
const fs = require('fs'), vm = require('vm');
const { script, hover, steps } = JSON.parse(fs.readFileSync(0, 'utf8'));
let timers = [];
function node(cls) {
  const on = {}, attrs = {}, classes = new Set(cls || []);
  return { on, attrs, style: {}, kids: [],
    classList: { add: c => classes.add(c), remove: c => classes.delete(c), contains: c => classes.has(c),
                 toggle: c => classes.has(c) ? classes.delete(c) : classes.add(c) },
    addEventListener: (t, f) => (on[t] = on[t] || []).push(f),
    setAttribute: (k, v) => { attrs[k] = v; }, getAttribute: k => (k in attrs ? attrs[k] : null), hasAttribute: k => k in attrs,
    contains(n) { return n === this || this.kids.some(k => k.contains && k.contains(n)); } };
}
const word = node(), trigger = node(), chev = node(), entry = node(), panel = node(['md:hidden']), wrap = node(), outside = node();
trigger.focus = () => { doc.activeElement = trigger; };
panel.kids = [entry]; trigger.attrs['aria-expanded'] = 'false';
wrap.kids = [word, trigger, panel]; wrap.attrs['data-nav-hover'] = '';
wrap.querySelector = s => ({ '.nav-dropdown-trigger': trigger, '.nav-dropdown-menu': panel, '.nav-dropdown-chev': chev })[s];
const doc = node();
doc.getElementById = () => null; doc.querySelectorAll = s => s === '[data-nav-dropdown]' ? [wrap] : []; doc.activeElement = outside;
const ctx = { document: doc, window: { matchMedia: q => ({ matches: q.includes('hover') && hover }) },
  setTimeout: f => { timers.push(f); return timers.length; }, clearTimeout: i => { if (i) timers[i - 1] = null; } };
vm.createContext(ctx); vm.runInContext(script, ctx);
const fire = (n, t, e) => (n.on[t] || []).forEach(f => f(Object.assign({ stopPropagation() {} }, e)));
const isOpen = () => !panel.classList.contains('md:hidden');
const act = {
  enter: () => fire(wrap, 'mouseenter'), leave: () => fire(wrap, 'mouseleave'),
  wait: () => { const t = timers; timers = []; t.forEach(f => f && f()); },
  press: () => fire(trigger, 'click', { target: trigger }),
  focusEntry: () => { doc.activeElement = entry; },
  tabOut: () => fire(wrap, 'focusout', { relatedTarget: outside }),
  tabWithin: () => fire(wrap, 'focusout', { relatedTarget: entry }),
  escape: () => fire(doc, 'keydown', { key: 'Escape' }),
};
const seen = steps.map(s => { act[s](); return isOpen(); });
process.stdout.write(JSON.stringify({ seen, expanded: trigger.attrs['aria-expanded'], focusOnTrigger: doc.activeElement === trigger }));
"""


def _node(tmp_path, driver: str, data: dict) -> str:
    node = shutil.which("node")
    if node is None:
        if os.environ.get("CI"):
            pytest.fail("node is missing under CI, so the menu's behaviour is not checked at all")
        pytest.skip("no node on this box; CI installs it")
    script = re.findall(r"<script>(.*?)</script>", (TEMPLATES / "_nav.html").read_text(encoding="utf-8"), re.S)
    assert len(script) == 1
    (tmp_path / "nav.js").write_text(driver)
    r = subprocess.run([node, str(tmp_path / "nav.js")], text=True, capture_output=True, timeout=30,
                       input=json.dumps({"script": script[0], **data}))
    assert r.returncode == 0, r.stderr
    return r.stdout


def _drive(tmp_path, steps: list[str], hover=True) -> dict:
    return json.loads(_node(tmp_path, _NAV_DRIVER, {"hover": hover, "steps": steps}))


@pytest.mark.parametrize("steps,seen", [
    (["enter", "leave", "wait"], [True, True, False]),             # opens on hover, closes a moment after leaving
    (["enter", "leave", "enter", "wait"], [True, True, True, True]),   # crossing the gap to the panel keeps it open
    (["enter", "press", "leave", "wait", "press"], [True, True, True, True, False]),   # a click after hover pins it, never shuts it
    (["press", "tabWithin", "tabOut"], [True, True, False]),       # the keyboard: open, move into the entries, leave
])
def test_the_menu_with_a_mouse_and_with_a_keyboard(tmp_path, steps, seen):
    out = _drive(tmp_path, steps)
    assert out["seen"] == seen
    assert out["expanded"] == ("true" if seen[-1] else "false"), "a screen reader hears the same state"


def test_escape_closes_the_menu_and_gives_the_focus_back(tmp_path):
    out = _drive(tmp_path, ["press", "focusEntry", "escape"])
    assert out == {"seen": [True, True, False], "expanded": "false", "focusOnTrigger": True}


def test_on_a_phone_the_menu_opens_and_closes_by_tap_and_never_by_hover(tmp_path):
    out = _drive(tmp_path, ["enter", "press", "press"], hover=False)
    assert out["seen"] == [False, True, False] and out["expanded"] == "false"
    # a wide touch screen fires mouseenter on a tap: that alone must not open it
    assert _drive(tmp_path, ["enter", "press"], hover=False)["seen"] == [False, True]


_MENU_DRIVER = r"""
const fs = require('fs'), vm = require('vm');
const { script, steps } = JSON.parse(fs.readFileSync(0, 'utf8'));
function node(cls) {
  const on = {}, attrs = {}, classes = new Set(cls || []);
  return { on, attrs, style: {}, kids: [],
    classList: { contains: c => classes.has(c), toggle: (c, f) => { f ? classes.add(c) : classes.delete(c); } },
    addEventListener: (t, f) => (on[t] = on[t] || []).push(f), setAttribute: (k, v) => { attrs[k] = v; },
    contains(n) { return n === this || this.kids.some(k => k.contains && k.contains(n)); } };
}
const btn = node(), link = node(), menu = node(['hidden']), open = node(), shut = node(['hidden']), outside = node(), doc = node();
menu.kids = [link]; btn.focus = () => { doc.activeElement = btn; }; doc.activeElement = btn;
doc.getElementById = id => ({ 'nav-toggle': btn, 'nav-menu': menu, 'nav-icon-open': open, 'nav-icon-close': shut })[id];
doc.querySelectorAll = () => [];
vm.runInNewContext(script, { document: doc, window: {} });
const fire = (n, t, e) => (n.on[t] || []).forEach(f => f(e));
const click = target => { fire(target, 'click', { target }); fire(doc, 'click', { target }); };   // as it bubbles
const act = { tap: () => click(btn), tapLink: () => click(link), tapPage: () => click(outside),
  tabIn: () => { doc.activeElement = link; }, tabOut: () => fire(menu, 'focusout', { relatedTarget: outside }),
  escape: () => fire(doc, 'keydown', { key: 'Escape' }) };
const seen = steps.map(s => { act[s](); return !menu.classList.contains('hidden'); });
process.stdout.write(JSON.stringify({ seen, expanded: btn.attrs['aria-expanded'], cross: !shut.classList.contains('hidden'),
  focusOnButton: doc.activeElement === btn }));
"""


@pytest.mark.parametrize("steps,seen", [
    (["tap", "tap"], [True, False]),
    (["tap", "tapLink", "tapPage"], [True, True, False]),     # a tap inside keeps it, a tap on the page closes it
    (["tap", "tabIn", "tabOut"], [True, True, False]),
    (["tap", "tabIn", "escape"], [True, True, False]),
])
def test_the_menu_panel_opens_and_closes(tmp_path, steps, seen):
    out = json.loads(_node(tmp_path, _MENU_DRIVER, {"steps": steps}))
    assert out["seen"] == seen
    assert out["expanded"] == "false" and out["cross"] is False, "the button says what the panel is"
    if steps[-1] == "escape":
        assert out["focusOnButton"], "Escape gives the keyboard its place back"


def _verify_contrast():
    """scripts/ is not a package, so the gate's own arithmetic is loaded by path (as test_ops_cycle_page.py does)."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("verify_contrast_menu", ROOT / "scripts" / "verify_contrast.py")
    vc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(vc)
    return vc


_NAV_WORDS = [("nav_group_today", "Today", "आज"), ("nav_group_chart", "My chart", "मेरी कुंडली"),
              ("nav_group_marriage", "Marriage", "विवाह"), ("nav_group_marriage_dates", "Marriage and dates", "विवाह और मुहूर्त"),
              ("nav_group_ask_learn", "Ask and learn", "पूछें और सीखें"), ("nav_menu", "Menu", "सूची"),
              ("nav_sign_in", "Sign in", "साइन इन")]


@pytest.mark.parametrize("page,col", [(EN, 1), (HI, 2)])
def test_the_header_words_are_the_same_in_each_language(client, monkeypatch, page, col):
    """The header's own words live in i18n.py. A typo in a value passes the symmetry test, which sees keys and not words."""
    from astro_ai.routes.deps import templates

    monkeypatch.setitem(templates.env.globals, "google_client_id", "test-client")   # "Sign in" shows only where sign-in is set up
    nav = _nav(_get(client, page))
    lang = "en" if col == 1 else "hi"
    for row in _NAV_WORDS:
        want = row[col]
        assert f">{want}<" in nav or f'"{want}"' in nav, f"{want!r} is not in the {lang} header"


def test_the_menu_entries_can_be_read_on_a_phone(client):
    """Seen on the live site once: the entries kept a dark text on a dark header. The panel brings its own ground."""
    nav = _nav(_get(client, EN))
    vc = _verify_contrast()
    colours = vc.config_bhagya_colours()
    panel = re.search(r'<div id="nav-menu"\s+class="([^"]*)"', nav).group(1).split()
    assert {"hidden", "overflow-y-auto"} <= set(panel), panel
    grounds = [c for c in panel if c.startswith("bg-bhagya-")]
    assert len(grounds) == 1 and grounds[0] in colours, f"the panel needs one ground the palette knows: {panel}"
    ground = colours[grounds[0]]
    entries = re.findall(r'<a href="[^"]*"[^>]*class="([^"]*)"', nav.split('id="nav-menu"', 1)[1])
    assert len(entries) >= 15
    for cls in entries:
        assert "min-h-[44px]" in cls, cls
        # Un-prefixed only: a hover: or dark: variant is a different state, and `text-white` or a loose hex would be
        # invisible to the palette, so the entry must name a bhagya colour for the measure below to see it.
        text = [c for c in cls.split() if c.startswith("text-bhagya-")]
        assert len(text) == 1 and text[0] in colours, f"an entry needs one palette text colour: {cls}"
        ratio = vc.contrast_ratio(colours[text[0]], ground)
        assert ratio >= vc.AA_NORMAL, f"{text[0]} on {grounds[0]} is {ratio:.2f}:1, under {vc.AA_NORMAL}: {cls}"


# --------------------------------------------------------------------------------------------- the home page campaign
def _campaign(html: str) -> str | None:
    m = re.search(r'<section class="campaign-2027.*?</section>', html, re.S)
    return m.group(0) if m else None


def _home_on(client, monkeypatch, day: date, query: str = "") -> str:
    from astro_ai.routes import home

    monkeypatch.setattr(home, "reading_today", lambda: day)
    return _get(client, "/" + query)


@pytest.mark.parametrize("query,page,heading", [
    ("", EN, "Your 2027 Rashifal is here"), ("?lang=hi", HI, "आपका राशिफल 2027 आ गया है")])
def test_the_campaign_opens_each_sign_on_its_own_story(client, monkeypatch, query, page, heading):
    html = _home_on(client, monkeypatch, date(2026, 12, 26), query)
    box = _campaign(html)
    assert box and heading in box
    links = re.findall(r'<a href="([^"]*)"', box)
    assert links == [f"{page}#{s}" for s in SIGNS] + [page]
    assert len(re.findall(r"<a\b[^>]*\bdata-cta=", box)) == 13, "every tap on it is counted"
    target = _get(client, page)
    for link in links[:-1]:
        assert target.count(f'id="{link.split("#")[1]}"') == 1, link


@pytest.mark.parametrize("query,page,words", [
    ("", EN, "Your 2027 Rashifal is here"), ("?lang=hi", HI, "आपका राशिफल 2027 आ गया है")])
def test_a_laptop_gets_one_line_at_the_top_that_moves_nothing(client, monkeypatch, query, page, words):
    html = _home_on(client, monkeypatch, date(2027, 1, 31), query)
    line = re.search(r'<p class="campaign-line .*?</p>', html, re.S).group(0)
    assert words in line and re.findall(r'<a href="([^"]*)" data-cta="rashifal-2027"', line) == [page]
    # it lies over the hero's empty top padding (64px from 1024px): out of the flow, so the form does not move
    css = re.search(r"\.campaign-line \{ display: none; \}\s*@media \(min-width: 1024px\) \{ (.*?) \}\n", html).group(1)
    assert css == ".campaign-line { display: block; position: absolute; top: 0; left: 0; right: 0; }"
    hero = html[html.index("<!-- HERO"):html.index(line)]
    assert re.search(r'<section class="relative [^"]*overflow-hidden', hero) and "<form" not in hero
    grid = re.search(r'<div class="([^"]*lg:grid-cols-\[minmax\(0,1fr\)_410px\][^"]*)"', html[html.index(line):]).group(1)
    assert "lg:pt-16" in grid.split(), "the padding the line lies in: 64px, and the line is about 41px tall"
    assert "campaign-line" not in _home_on(client, monkeypatch, date(2027, 2, 1), query), "it ends with the campaign"


def test_the_campaign_sits_under_the_form_and_loads_nothing(client, monkeypatch):
    """The form's button is the page's main action and ends 44px above a phone's fold (#195): nothing goes above it."""
    html = _home_on(client, monkeypatch, date(2026, 12, 26))
    box = _campaign(html)
    assert html.index('id="kundli-form"') < html.index("Get my free Kundli instantly") < html.index(box) < html.index("<h1")
    assert "<img" not in box and "<script" not in box and "url(" not in box
    assert not re.search(r"\b(hurry|last chance|only \d+|days? left|ends|don't miss)\b", box, re.I)


def test_the_campaign_stops_by_itself_after_its_last_day_in_india(client, monkeypatch):
    from astro_ai.routes import home

    assert home.RASHIFAL_2027_CAMPAIGN_LAST_DAY == date(2027, 1, 31)
    assert _campaign(_home_on(client, monkeypatch, date(2027, 1, 31)))
    assert _campaign(_home_on(client, monkeypatch, date(2027, 2, 1))) is None


def test_the_last_day_is_counted_in_indian_time(client, monkeypatch):
    from astro_ai import chart

    def at(instant):
        class _Frozen(datetime):
            @classmethod
            def now(cls, tz=None):
                return instant.astimezone(tz) if tz else instant.replace(tzinfo=None)

        monkeypatch.setattr(chart, "datetime", _Frozen)
        return _campaign(_get(client, "/"))

    midnight_ist = datetime(2027, 1, 31, 18, 30, tzinfo=timezone.utc)   # 1 February, 00:00 in India
    assert at(midnight_ist - timedelta(minutes=1)) and at(midnight_ist) is None


def test_the_home_page_says_it_once_while_the_campaign_runs(client, monkeypatch):
    html = _home_on(client, monkeypatch, date(2026, 12, 26))
    strip = re.search(r'aria-labelledby="coming-up-heading".*?</section>', html, re.S)
    assert strip and "/rashifal/2027" not in strip.group(0), "the Coming up row gives way to the campaign"
