"""A reader who lands on a Hindi page stays in Hindi on the pages they open next (owner, 2026-12-26).

The owner's words, to "someone who lands on a Hindi page gets the English home page next. Should I fix both next?": "Yes, fix
both". Only the menu's picker used to write the language, and search sends people past the menu, straight to a /hi address.

Each reader here is a new client with its own cookies. Nothing calls a model.
"""
from __future__ import annotations

import re

import pytest

from astro_ai import session

BIRTH = {"name": "", "birth_date": "1990-04-15", "birth_time": "07:30", "birth_place": "New Delhi"}
HINDI = ["/hi/rashifal", "/hi/rashifal/aries", "/hi/rashifal/2027", "/hi/rashifal/2027/planets",
         "/hi", "/hi/kundli", "/hi/matching", "/hi/panchang"]
NEXT = ["/", "/panchang", "/learn/", "/matching", "/rashifal/2027"]


@pytest.fixture
def reader(client, stub_llm):
    stub_llm(lambda _n: "## Aries / Mesha\n" + "आज का दिन शुभ है। " * 60)
    return client


def _lang(client, path: str) -> str:
    r = client.get(path)
    assert r.status_code == 200, (path, r.status_code)
    return re.search(r'<html[^>]*\blang="([^"]*)"', r.text).group(1)


def _cookies(response) -> list[str]:
    return [h for h in response.headers.get_list("set-cookie") if h.startswith(session.COOKIE_NAME + "=")]


@pytest.mark.parametrize("landing", HINDI)
def test_landing_on_a_hindi_page_keeps_the_next_pages_in_hindi(reader, landing):
    assert _lang(reader, landing) == "hi"
    assert {p: _lang(reader, p) for p in NEXT} == dict.fromkeys(NEXT, "hi")


def test_the_old_hindi_address_keeps_hindi_too(reader):
    assert _lang(reader, "/hi/learn/rashifal-2027/") == "hi"   # follows the redirect to /hi/rashifal/2027
    assert _lang(reader, "/") == "hi"


def test_picking_english_wins_and_stays_after_another_hindi_page(reader):
    reader.get("/hi/rashifal")
    r = reader.post("/lang", data={"lang": "en", "next": "/rashifal"}, follow_redirects=False)
    assert (r.status_code, r.headers["location"]) == (303, "/rashifal")
    assert _lang(reader, "/rashifal") == "en"
    again = reader.get("/hi/rashifal/2027")
    assert 'lang="hi"' in again.text and _cookies(again) == [], "a Hindi link shows Hindi and does not undo the choice"
    assert _lang(reader, "/") == "en"


def test_a_picked_hindi_is_not_written_again(reader):
    reader.post("/lang", data={"lang": "hi", "next": "/"})
    assert _cookies(reader.get("/hi/rashifal")) == [], "privacy.html: a visit that only reads does not extend the cookie"


def test_only_the_first_hindi_page_writes_the_cookie(reader):
    assert len(_cookies(reader.get("/hi/rashifal"))) == 1
    assert _cookies(reader.get("/hi/rashifal/2027")) == [] and _cookies(reader.get("/")) == []


def test_a_saved_chart_survives_the_first_hindi_page(reader):
    assert reader.post("/reading", data=BIRTH, follow_redirects=False).status_code == 303
    assert _lang(reader, "/") == "en"
    reader.get("/hi/rashifal")
    page = reader.get("/").text
    assert '<html lang="hi"' in page and "New Delhi" in page


@pytest.mark.parametrize("path", ["/", "/rashifal", "/rashifal/2027", "/panchang", "/muhurat?lang=hi", "/learn/"])
def test_no_other_page_writes_a_language(reader, path):
    """English visitors see no change, and a shared ?lang=hi link stays about the one page it opens."""
    assert _cookies(reader.get(path)) == []
    assert _lang(reader, "/") == "en"


@pytest.mark.parametrize("path,headers,status", [
    ("/hi/rashifal/nonsense", {}, 404), ("/hi/rashifal/aries", {"HX-Rashifal-Fragment": "1"}, 200), ("/hi/muhurat", {}, 301)])
def test_what_is_not_a_hindi_page_writes_nothing(reader, path, headers, status):
    r = reader.get(path, headers=headers, follow_redirects=False)
    assert r.status_code == status and _cookies(r) == []


def test_a_crawler_reads_each_address_in_its_own_language(reader):
    """Search engines keep no cookies: the same addresses, asked for in turn, each answer in their own language."""
    for path, lang in (("/hi/rashifal", "hi"), ("/rashifal", "en"), ("/hi/rashifal/2027", "hi"), ("/rashifal/2027", "en"), ("/", "en"),
                       ("/hi", "hi"), ("/kundli", "en"), ("/hi/kundli", "hi"), ("/matching", "en"), ("/hi/matching", "hi"),
                       ("/panchang", "en"), ("/hi/panchang", "hi")):
        reader.cookies.clear()
        html = reader.get(path).text
        assert re.search(r'<html[^>]*\blang="([^"]*)"', html).group(1) == lang, path
        assert re.search(r'<link rel="canonical" href="([^"]*)', html).group(1).endswith(path), path


def test_no_shared_cache_may_keep_a_page_in_the_readers_language(reader):
    first = reader.get("/hi/rashifal/2027")
    assert _cookies(first) and "no-store" in first.headers["cache-control"] and first.headers["cdn-cache-control"] == "no-store"
    for path in ("/", "/rashifal", "/rashifal/2027", "/panchang", "/learn/", "/learn/sade-sati/", "/matching"):
        r = reader.get(path)
        assert 'lang="hi"' in r.text, path
        assert "public" not in r.headers.get("cache-control", "") and "s-maxage" not in r.headers.get("cache-control", ""), path
