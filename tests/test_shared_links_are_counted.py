"""A link we hand to WhatsApp says where the visit came from, with three fixed words and nothing else.

2026-12-30. WhatsApp sends no referrer, so 34 shares in 28 days brought an unknown number of
visits: they were "Direct" in GA4, mixed with bots. docs/decisions/2026-12-30-shared-links-are-counted.md.

What no test here can see: that GA4 files the visit under "Organic Social". Its published rule is
that a medium of exactly `social` does. The first shared visit after the deploy is the proof.
"""
from __future__ import annotations

import json
import re
import subprocess
from html import unescape
from pathlib import Path
from urllib.parse import parse_qs, parse_qsl, urlsplit

import pytest
from test_analytics_ask_location import _config, _run as run_analytics
from test_analytics_share_login_lang import NODE, _node_present  # noqa: F401  the fixture

from astro_ai.share_links import SHARE_MARK, counted_share

TEMPLATES = Path(__file__).resolve().parents[1] / "src" / "astro_ai" / "templates"
#: Typed out on purpose: whoever a link is passed on to can read it.
MARK = [("utm_source", "whatsapp"), ("utm_medium", "social"), ("utm_campaign", "share")]


def shared_urls(html: str) -> list[str]:
    """The address inside the text of every wa.me link, as the person who gets the message sees it."""
    out = []
    for href in re.findall(r'href="(https://wa\.me/[^"]*)"', html):
        text = parse_qs(urlsplit(unescape(href)).query)["text"][0]
        urls = re.findall(r"https?://\S+", text)
        assert len(urls) == 1, text
        out += urls
    return out


def check(url: str, path: str, part: str = "") -> None:
    u = urlsplit(url)
    assert u.path == path, url
    assert parse_qsl(u.query, keep_blank_values=True) == MARK, url
    assert u.fragment == part, url


def test_the_mark_is_three_fixed_words():
    assert parse_qsl(SHARE_MARK) == MARK


@pytest.mark.parametrize("url,want", [
    ("https://s.com/learn/x/", f"https://s.com/learn/x/?{SHARE_MARK}"),
    ("https://s.com/rashifal/2027#leo", f"https://s.com/rashifal/2027?{SHARE_MARK}#leo"),
    ("https://s.com/muhurat?city=1", f"https://s.com/muhurat?city=1&{SHARE_MARK}"),
])
def test_the_mark_goes_in_the_query_and_before_the_hash(url, want):
    assert counted_share(url) == want


def test_a_learn_article_and_the_year_page_share_marked_links(client):
    (article,) = shared_urls(client.get("/learn/sade-sati/").text)
    check(article, "/learn/sade-sati/")
    for path in ("/rashifal/2027", "/hi/rashifal/2027"):
        urls = shared_urls(client.get(path).text)
        assert len(urls) == 12
        for url in urls:
            check(url, path, urlsplit(url).fragment)
        assert len({urlsplit(u).fragment for u in urls} - {""}) == 12, "each opens at its own sign"


@pytest.mark.parametrize("prefix,lang", [("", "en"), ("/hi", "hi")])
def test_a_sign_page_and_its_card_share_marked_links(client, stub_llm, today_iso, rashi_body, prefix, lang):
    from astro_ai import daily_cache

    stub_llm(lambda _n, lang: rashi_body(heading="Aries / Mesha", lang=lang))
    daily_cache.put("rashifal_single", f"aries-{lang}", {"body": ""}, today_iso)
    path = f"{prefix}/rashifal/aries"
    for headers in ({}, {"HX-Rashifal-Fragment": "1"}):
        r = client.get(path, headers=headers)
        assert r.status_code == 200
        (url,) = shared_urls(r.text)
        check(url, path)


def test_every_whatsapp_link_in_a_template_is_marked():
    seen = 0
    for path in sorted(TEMPLATES.rglob("*.html")):
        for tag in re.finditer(r'<a href="https://wa\.me/[^>]*>', path.read_text(encoding="utf-8"), re.S):
            seen += 1
            assert "counted_share(" in tag.group(0), path.name
    assert seen == 4


def test_only_links_that_leave_the_site_are_marked():
    """A mark on a link between our own pages starts a new visit in the middle of the reader's own."""
    for path in sorted(TEMPLATES.rglob("*.html")):
        text = path.read_text(encoding="utf-8")
        assert "utm_" not in text, path.name
        for line in text.splitlines():
            if "counted_share(" in line:
                assert "wa.me" in line or "var homeUrl" in line, (path.name, line.strip())


_DRIVER = r"""
const fs = require('fs'), vm = require('vm');
const spec = JSON.parse(fs.readFileSync(0, 'utf8'));
let click, opened = [];
const el = { style: {}, remove() {} };
const btn = { querySelector: () => null, addEventListener: (_, f) => { click = f; } };
const ctx = {
  setTimeout: () => 0, window: { open: (u) => opened.push(u) },
  document: { querySelectorAll: () => [btn], createElement: () => el, body: { appendChild() {} },
              documentElement: { lang: spec.lang } },
  fetch: () => Promise.resolve({ status: spec.status, json: () => Promise.resolve(spec.data) }),
};
vm.runInNewContext(spec.script, ctx);
click({ preventDefault() {} });
setImmediate(() => process.stdout.write(JSON.stringify(opened)));
"""


def opened_by_the_kundli_button(tmp_path, html, lang, status, data) -> str:
    script = re.search(r"\(function \(\) \{\s*var buttons = document\.querySelectorAll\('\[data-whatsapp-share\]'\).*?"
                       r"\n    \}\)\(\);", html, re.S).group(0)
    driver = tmp_path / "share.js"
    driver.write_text(_DRIVER)
    r = subprocess.run([NODE, str(driver)], capture_output=True, text=True, timeout=30,
                       input=json.dumps({"script": script, "lang": lang, "status": status, "data": data}))
    assert r.returncode == 0, r.stderr
    (wa,) = json.loads(r.stdout)
    (url,) = shared_urls(f'<a href="{wa}">')
    return url


def test_a_shared_kundli_and_the_invite_in_its_place_are_marked(
        client, saved_chart, monkeypatch, tmp_path, _node_present):  # noqa: F811
    from astro_ai.routes import kundli as K

    monkeypatch.setattr(K, "generate_reading", lambda *a, **k: "## Personality\n" + "Body. " * 60)
    saved_chart(name="Asha", birth_date="1990-08-15", birth_time="23:55", birth_place="Varanasi, India")
    html = client.get("/kundli").text
    reading = {"ok": True, "url": "https://shubhagya.com/r/abc123"}
    for lang in ("en", "hi"):
        check(opened_by_the_kundli_button(tmp_path, html, lang, 200, reading), "/r/abc123")
        check(opened_by_the_kundli_button(tmp_path, html, lang, 429, {}), "/")


def test_the_mark_reaches_ga4_from_a_shared_kundli_and_its_id_does_not(tmp_path, _node_present):  # noqa: F811
    loc = _config(run_analytics(tmp_path, f"/r/abc123?{SHARE_MARK}")["initial"])["page_location"]
    assert "abc123" not in loc
    check(loc, "/r/")
