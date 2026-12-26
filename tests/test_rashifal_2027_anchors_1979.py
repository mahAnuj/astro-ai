"""#1979 slice 4: the twelve per-sign anchors on both yearly hubs, the English jump list, and the link from each
daily sign page to its own sign's anchor.

Where the expected values come from (none of them is the template under test):
  * SLUGS, a typed literal, pinned to `llm.RASHI_CANONICAL_SLUGS` and to the sign order of the claims test.
  * ZODIAC and SANSKRIT from tests/test_rashifal_2027_claims.py (the same list the emitter and the ephemeris
    tests use), and the Hindi name from `i18n.translate("hi", "rashi_name_<slug>")`.
  * typed copies of the headings and registry strings today, so an edit to a title or heading is red here
    (the #1072-#1075 pattern: an anchor change that "tidied" a heading).
The FAQ tests are in tests/test_rashifal_2027_hi_claims.py, next to the ephemeris helpers they need.
"""
import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rashi_story_strip import strip_stories  # noqa: E402
from test_rashifal_2027_claims import SANSKRIT, SLUG, ZODIAC, _article, _plain  # noqa: E402  helpers only

SLUGS = ["aries", "taurus", "gemini", "cancer", "leo", "virgo", "libra", "scorpio", "sagittarius", "capricorn",
         "aquarius", "pisces"]
EN_HUB = "/rashifal/2027"
HI_HUB = "/hi/rashifal/2027"

# typed copies of today's headings and registry strings: nothing here is read from the template
H2_TEXTS = [   # the stories lead since 2026-12-26 (docs/decisions/2026-12-26-rashifal-2027-page.md)
    "Rashifal 2027 for each Moon sign",
    "The detail behind the stories",
    "The 12 Moon signs at a glance",
    "How to read the table",
    "Sade Sati in 2027 at a glance",
    "Six life areas, read from the Moon sign",
    "A personal reading needs your full chart",
    "Where to go next",
]
TITLE = "Rashifal 2027: the year ahead for each Moon sign"
SEO_TITLE = "Rashifal 2027 by Moon Sign and Life Area: Sade Sati"
SEO_DESCRIPTION = ("Rashifal 2027 by Moon sign on the Lahiri reckoning: the house each slow planet is in, six life areas "
                   "read from the Moon, Sade Sati and the Gochara verdict.")


def _hindi(slug: str) -> str:
    from astro_ai.i18n import translate

    return translate("hi", f"rashi_name_{slug}")


def _en_hub(client) -> str:
    r = client.get(EN_HUB)
    assert r.status_code == 200
    return strip_stories(r.text)


def _hi_hub(client) -> str:
    r = client.get(HI_HUB)
    assert r.status_code == 200
    return strip_stories(r.text)


def _h3s(page: str) -> list[tuple[str, str]]:
    return re.findall(r'<h3\b[^>]*\bid="([^"]*)"[^>]*>(.*?)</h3>', page, re.S)


def _main(page: str) -> str:
    return re.search(r"<main\b[^>]*>(.*?)</main>", page, re.S).group(1)


def test_the_typed_slug_list_is_the_codebase_slug_list_and_the_zodiac():
    from astro_ai.llm import RASHI_CANONICAL_SLUGS

    assert SLUGS == list(RASHI_CANONICAL_SLUGS)
    assert SLUGS == [z.lower() for z in ZODIAC]


def test_english_h3_ids_are_the_twelve_slugs_in_order_each_on_its_own_sign(client):
    page = _en_hub(client)
    found = _h3s(page)
    assert [i for i, _ in found] == SLUGS
    # the sticky nav is 57-65px: a target without `scroll-mt-20` lands under it
    assert len(re.findall(r'<h3 id="[a-z]+" class="scroll-mt-20">', page)) == 12
    for n, (anchor, text) in enumerate(found):
        english, sanskrit, hindi = (x.strip() for x in text.split(" / "))
        assert english.lower() == anchor, (anchor, text)
        assert english == ZODIAC[n] and sanskrit == SANSKRIT[n] and hindi == _hindi(SLUGS[n]), (n, text)


def test_every_id_on_the_english_hub_is_unique(client):
    ids = re.findall(r'\bid="([^"]*)"', _en_hub(client))
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    assert not dupes, dupes
    for s in SLUGS:
        assert ids.count(s) == 1, s


def test_jump_list_links_each_sign_once_in_order_and_every_target_resolves(client):
    page = _en_hub(client)
    navs = re.findall(r'<nav\b[^>]*aria-label="Jump to a Moon sign[^"]*"[^>]*>(.*?)</nav>', page, re.S)
    assert len(navs) == 1, len(navs)
    links = re.findall(r'<a\b[^>]*\bhref="([^"]*)"[^>]*>(.*?)</a>', navs[0], re.S)
    assert [h for h, _ in links] == [f"#{s}" for s in SLUGS]
    assert [_plain(t) for _, t in links] == [f"{z} {SANSKRIT[i]}" for i, z in enumerate(ZODIAC)]
    ids = re.findall(r'\bid="([^"]*)"', page)
    for href, _ in links:
        assert ids.count(href[1:]) == 1, f"{href} has no single target on the page"
    at = page.index(navs[0])
    assert at < page.index("<h2>The 12 Moon signs at a glance</h2>") and at < page.index('<h3 id="aries"')


def test_no_heading_or_title_text_was_edited(client):
    page = _en_hub(client)
    assert re.findall(r"<h2>(.*?)</h2>", page) == H2_TEXTS  # the article's own h2s are the attribute-less ones
    assert [t for _, t in _h3s(page)] == [f"{z} / {SANSKRIT[i]} / {_hindi(SLUGS[i])}" for i, z in enumerate(ZODIAC)]
    a = _article(SLUG)
    assert (a.title, a.seo_title, a.seo_description) == (TITLE, SEO_TITLE, SEO_DESCRIPTION)


def test_hindi_row_ids_are_the_twelve_slugs_each_on_its_own_row(client):
    page = _hi_hub(client)
    main = _main(page)
    rows = re.findall(r'<tr id="([^"]*)"[^>]*>(.*?)</tr>', main, re.S)
    assert len(re.findall(r"<tr\b[^>]*\bid=", main)) == 12
    assert [i for i, _ in rows] == SLUGS
    assert all("scroll-mt-20" in re.search(rf'<tr id="{i}"[^>]*>', main).group(0) for i in SLUGS), "sticky-nav offset"
    for n, (anchor, tr) in enumerate(rows):
        th = re.search(r'<th scope="row"[^>]*>\s*([^<]+?)\s*<br>\s*<span[^>]*>(\w+) · (\w+)</span>', tr)
        assert th, tr[:120]
        assert (th.group(1), th.group(2), th.group(3)) == (_hindi(SLUGS[n]), ZODIAC[n], SANSKRIT[n])
        assert th.group(2).lower() == anchor
    ids = re.findall(r'\bid="([^"]*)"', page)
    for s in SLUGS:
        assert ids.count(s) == 1, s
    # the Hindi sign grid links the stories (#aries-2027), whose ids are not the table rows' ids
    assert not re.search(r'<nav\b[^>]*aria-label="(?!Breadcrumb)', main)
    assert not re.search(r'<a\b[^>]*href="#[a-z]+"', main)


@pytest.mark.parametrize("slug", SLUGS)
@pytest.mark.parametrize("lang", ["en", "hi"])
def test_sign_page_links_its_own_sign_in_its_own_language(client, stub_llm, rashi_body, slug, lang):
    stub_llm(lambda _n: rashi_body(heading="Aries / Mesha"))
    prefix, hub = ("", EN_HUB) if lang == "en" else ("/hi", HI_HUB)
    r = client.get(f"{prefix}/rashifal/{slug}")
    assert r.status_code == 200
    links = re.findall(r'<a\b([^>]*\bhref="[^"]*rashifal/2027#[^"]*"[^>]*)>(.*?)</a>', r.text, re.S)
    assert len(links) == 1, links
    attrs, text = links[0]
    # the story, not the table row: on the Hindi page the row keeps the bare slug as its id
    target = slug if lang == "en" else f"{slug}-2027"
    assert re.search(r'\bhref="([^"]*)"', attrs).group(1) == f"{hub}#{target}"
    assert 'hx-boost="false"' in attrs
    n = SLUGS.index(slug)
    assert (ZODIAC[n] if lang == "en" else _hindi(slug)) in _plain(text)
    hub_page = client.get(hub).text
    assert re.findall(r'\bid="([^"]*)"', hub_page).count(target) == 1, "the link's target exists, once"
    tag = "h3" if lang == "en" else "div"
    assert re.search(rf'<{tag}\b[^>]*\bid="{target}"', hub_page), tag


def test_alias_url_links_the_canonical_fragment(client, stub_llm, rashi_body):
    stub_llm(lambda _n: rashi_body(heading="Aries / Mesha"))
    r = client.get("/rashifal/mesha")
    assert r.status_code == 200
    assert f'href="{EN_HUB}#aries"' in r.text and "#mesha" not in r.text


def test_each_language_links_only_its_own_hub_fragment(client, stub_llm, rashi_body):
    stub_llm(lambda _n: rashi_body(heading="Aries / Mesha"))
    en = client.get("/rashifal/leo").text
    hi = client.get("/hi/rashifal/leo").text
    assert f"{HI_HUB}#" not in en
    assert f'"{EN_HUB}#' not in hi and f"{EN_HUB}#" not in hi.replace(HI_HUB, "")
