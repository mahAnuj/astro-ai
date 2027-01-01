"""Home, Kundli, Matching and today's Panchang have Hindi addresses of their own (owner, 2026-12-30: "Yes, start both steps").

They were already in Hindi for a reader who had chosen Hindi, at an English address, so Google never saw the Hindi. That no
English word is left in <main> is held by test_hindi_shared_parts.py, test_last_english_parts_in_hindi.py and
test_hindi_panchang_matching.py, whose `?lang=hi` requests now land on these addresses. This file holds the rest: what the page
says it is, where its links and forms go, and that no second calendar opened. No native reader has checked the Hindi.

docs/decisions/2026-12-30-hindi-addresses-for-four-pages.md
"""
from __future__ import annotations

import html
import importlib.util
import json
import re
from pathlib import Path

import pytest

from astro_ai import hindi_pages

PAIRS = {"/": "/hi", "/kundli": "/hi/kundli", "/matching": "/hi/matching", "/panchang": "/hi/panchang"}
MATCH = {"g_name": "", "g_birth_date": "1988-05-14", "g_birth_time": "07:30", "g_birth_place": "Mumbai, India",
         "b_name": "", "b_birth_date": "1990-01-09", "b_birth_time": "09:15", "b_birth_place": "Delhi, India"}

_spec = importlib.util.spec_from_file_location(
    "verify_hindi_surface", Path(__file__).resolve().parents[1] / "scripts" / "verify_hindi_surface.py")
gate = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gate)


def _page(client, path):
    r = client.get(path, follow_redirects=False)
    assert r.status_code == 200, (path, r.status_code, r.headers.get("location"))
    return r.text


def _path(url: str) -> str:
    return re.sub(r"^https?://[^/]+", "", url)


def _alternates(page):
    return [(tag, _path(href)) for tag, href in re.findall(r'<link rel="alternate" hreflang="([^"]*)" href="([^"]*)"', page)]


def _data(page):
    return [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)]


@pytest.fixture
def english_reader(client):
    """Someone who picked English: a Hindi address must still be Hindi for them."""
    client.post("/lang", data={"lang": "en", "next": "/about"}, follow_redirects=False)
    return client


@pytest.mark.parametrize("en,hi", PAIRS.items())
def test_each_hindi_address_is_a_hindi_page_that_names_itself(english_reader, en, hi):
    page = _page(english_reader, hi)
    assert re.search(r'<html[^>]*\blang="hi"', page)
    head = {"title": re.search(r"<title>([^<]*)", page).group(1),
            "description": re.search(r'<meta name="description" content="([^"]*)"', page).group(1),
            "h1": re.sub(r"<[^>]+>", "", re.search(r"<h1\b[^>]*>(.*?)</h1>", page, re.S).group(1))}
    for part, text in head.items():
        text = html.unescape(text)
        assert not re.search(r"[A-Za-z]{2,}", text) and re.search(r"[ऀ-ॿ]{3,}", text), (part, text)
    assert 50 <= len(html.unescape(head["description"])) <= 200
    assert _path(re.search(r'<link rel="canonical" href="([^"]*)', page).group(1)) == hi
    assert _path(re.search(r'<meta property="og:url" content="([^"]*)', page).group(1)) == hi
    assert gate._devanagari_share(gate._visible(gate._region(page, "main"))) >= gate.FLOORS["tool"]


@pytest.mark.parametrize("en,hi", PAIRS.items())
def test_both_languages_carry_the_same_three_tags_with_exact_addresses(client, en, hi):
    want = [("en-IN", en), ("hi-IN", hi), ("x-default", en)]
    assert _alternates(_page(client, en)) == want
    client.cookies.clear()
    assert _alternates(_page(client, hi)) == want


def test_the_sitemap_offers_the_four_and_no_dated_hindi_panchang(client):
    listed = [_path(u) for u in re.findall(r"<loc>([^<]*)</loc>", client.get("/sitemap.xml").text)]
    for hi in PAIRS.values():
        assert listed.count(hi) == 1, hi
    assert [u for u in listed if u.startswith("/hi/panchang/")] == []
    assert len([u for u in listed if re.fullmatch(r"/panchang/\d{4}-\d\d-\d\d", u)]) > 50, "the English days stay"


def test_no_dated_page_has_a_hindi_address(client):
    """A Hindi twin of every date would be a second calendar with no end for crawlers to walk."""
    r = client.get("/hi/panchang/2027-01-15", follow_redirects=False)
    assert r.status_code == 301 and r.headers["location"] == "/panchang/2027-01-15"
    page = _page(client, "/hi/panchang")
    assert re.findall(r'(?:href|formaction)="(/hi/panchang/[^"]*)"', page) == []
    assert re.search(r'(?:href|formaction)="/panchang/\d{4}-', page), "a reader can still go to another day"


@pytest.mark.parametrize("hi", ["/hi/kundli", "/hi/matching", "/hi/panchang", "/hi/rashifal"])
def test_the_page_data_names_the_hindi_addresses(client, hi):
    data = _data(_page(client, hi))
    (crumbs,) = [d["itemListElement"] for d in data if d.get("@type") == "BreadcrumbList"]
    assert [_path(c["item"]) for c in crumbs] == ["/hi", hi]
    assert all(re.search(r"[ऀ-ॿ]", c["name"]) for c in crumbs)
    for tool in (d for d in data if d.get("@type") == "SoftwareApplication"):
        assert _path(tool["url"]) == hi and re.search(r"[ऀ-ॿ]", tool["description"])


def test_hindi_by_choice_at_an_english_address_still_says_it_is_that_address(client):
    """The page a crawler could never see must not claim another page's identity either (QA F7 on #124)."""
    client.post("/lang", data={"lang": "hi", "next": "/about"}, follow_redirects=False)
    for en in ("/kundli", "/matching", "/panchang"):
        page = _page(client, en)
        assert re.search(r'<html[^>]*\blang="hi"', page)
        assert _path(re.search(r'<link rel="canonical" href="([^"]*)', page).group(1)) == en
        (crumbs,) = [d["itemListElement"] for d in _data(page) if d.get("@type") == "BreadcrumbList"]
        assert [_path(c["item"]) for c in crumbs] == ["/", en]


@pytest.mark.parametrize("hi", [*PAIRS.values(), "/hi/rashifal", "/hi/rashifal/2027"])
def test_a_hindi_page_links_the_hindi_address_of_every_page_that_has_one(client, hi):
    """Header, menu, bottom bar, footer and the text: no link sends a Hindi reader, or Google, to an English twin.

    The header's own Today link on an unprefixed page is not in this: here every page is served under /hi.
    """
    page = _page(client, hi)
    links = {html.unescape(u).split("#")[0] for u in re.findall(r'<a\b[^>]*?href="(/[^"]*)"', page)}
    strays = sorted(u for u in links if u and not u.startswith("/hi") and "?" not in u and hindi_pages.hindi_url(u))
    assert strays == []
    assert {"/hi", "/hi/kundli", "/hi/matching", "/hi/panchang", "/hi/rashifal"} <= links


@pytest.mark.parametrize("en", [*PAIRS, "/rashifal", "/learn/"])
def test_an_english_page_links_no_hindi_address(client, en):
    assert re.findall(r'<a\b[^>]*?href="(/hi(?:/[^"]*)?)"', _page(client, en)) == []


def test_the_hindi_matching_form_gives_a_hindi_result(english_reader, stub_llm):
    stub_llm("## कुल मेल\n" + "यह रिश्ता धैर्य से बढ़ता है। " * 60)
    assert '<form method="post" action="/hi/matching" id="matching-form"' in _page(english_reader, "/hi/matching")
    r = english_reader.post("/hi/matching", data=MATCH)
    assert r.status_code == 200 and re.search(r'<html[^>]*\blang="hi"', r.text)
    assert "36 में से" in r.text and '<a href="/hi/matching"' in r.text
    r = english_reader.post("/matching", data=MATCH)
    assert r.status_code == 200 and re.search(r'<html[^>]*\blang="en"', r.text), "the English form keeps its own language"


def test_the_hindi_panchang_changes_city_in_hindi(english_reader):
    assert '<form method="get" action="/hi/panchang"' in _page(english_reader, "/hi/panchang")
    page = _page(english_reader, "/hi/panchang?city=Pune")
    assert re.search(r'<html[^>]*\blang="hi"', page) and 'value="Pune"' in page
    assert _path(re.search(r'<link rel="canonical" href="([^"]*)', page).group(1)) == "/hi/panchang"


def test_the_hindi_home_says_which_tool_asked_for_a_chart(client):
    r = client.get("/?needs_chart=ask&lang=hi", follow_redirects=False)
    assert r.status_code == 301 and r.headers["location"] == "/hi?needs_chart=ask"
    assert "के लिए पहले आपका जन्म विवरण चाहिए" in _page(client, "/hi?needs_chart=ask")


def test_a_saved_chart_opens_at_the_hindi_address(english_reader, saved_chart, monkeypatch):
    from astro_ai.routes import kundli as K

    monkeypatch.setattr(K, "generate_reading", lambda *a, **k: "## स्वभाव\n" + "यह शांत स्वभाव है। " * 60)
    saved_chart(birth_place="Mumbai, India")
    page = _page(english_reader, "/hi/kundli")
    assert re.search(r'<html[^>]*\blang="hi"', page) and "data-whatsapp-share" in page
