"""#1639: /learn/makar-sankranti-2027/ states a date, a source and a convention, and nothing else.

The festival date is NOT retyped here: it is read from `festival_registry` (Drik Panchang, New Delhi)
and the page, its registry entry and the weekday are compared against it. The Sun's ingress is read
from `sankranti.sankranti_instant`, because in 2027 it falls the previous evening and the page says
so. The corpus holds no source for a time window or a phala for the day, so those words are banned
from the page and its registry entry (template and registry text are scanned separately, so a
phrase added to either one turns the test red).
"""
from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path

import pytest

SLUG = "makar-sankranti-2027"
SOURCE = "Drik Panchang, New Delhi"
BANNED = re.compile(r"punya|auspicious|remed|phala|classically", re.IGNORECASE)
_TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates" / "learn"


def _row(slug: str):
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == slug)


def _day(iso: str) -> str:
    """'Friday, 15 January 2027' from an ISO date, with no zero-padded day."""
    d = date.fromisoformat(iso)
    return f"{d:%A}, {d.day} {d:%B %Y}"


def _article():
    from astro_ai.learn_registry import ARTICLES

    return next(a for a in ARTICLES if a.slug == SLUG)


def _squash(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))


def _template_source() -> str:
    return (_TEMPLATES / f"{SLUG}.html").read_text(encoding="utf-8")


def _visible_template_text() -> str:
    """Template text with Jinja comments removed: the repro comment names the sources and may use
    words the page itself must not."""
    return re.sub(r"\{#.*?#\}", "", _template_source(), flags=re.S)


def _page(client) -> str:
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    return r.text


def _article_element(html: str) -> str:
    """The <article> only: the chrome around it carries site-wide JSON-LD and nav text that are not
    claims about this festival."""
    start = html.index("<article")
    return html[start: html.index("</article>", start)]


def _registry_text() -> str:
    a = _article()
    return " ".join([a.title, a.summary, a.seo_title, a.seo_description, a.llm_summary]
                    + [f["q"] + " " + f["a"] for f in a.faqs])


def test_the_festival_rows_this_page_is_about_say_the_same_solar_day():
    assert _row("makar-sankranti").dates[2027] == _row("pongal").dates[2027]


def test_route_is_200_with_the_registry_date_weekday_source_and_speakable_body(client):
    iso = _row("makar-sankranti").dates[2027]
    html = _page(client)
    text = _squash(_article_element(html))
    assert _day(iso) in text
    assert SOURCE in text
    # The In-short callout carries the date and its source together, so neither can drift apart.
    assert f"{_day(iso)} (Drik Panchang, New Delhi)" in text
    assert "Pongal" in text
    assert "solar" in text
    # learn_article_base.html wraps the body in <article class="... speakable-body ...">, not a div.
    assert re.search(r'<article[^>]*speakable-body', html)


def test_weekday_is_computed_from_the_date_not_typed():
    assert date.fromisoformat(_row("makar-sankranti").dates[2027]).strftime("%A") == "Friday"


def test_every_date_in_the_year_list_is_the_registry_row_for_that_year(client):
    text = _squash(_page(client))
    for year in (2026, 2027, 2028):
        iso = _row("makar-sankranti").dates[year]
        assert _day(iso) in text, f"{year}: page does not state {_day(iso)}"
        assert _row("pongal").dates[year] == iso


def test_the_ingress_clock_times_are_the_ephemeris_output_and_2027_is_the_previous_evening(client):
    from astro_ai.sankranti import sankranti_instant

    text = _squash(_page(client))
    for year in (2026, 2027, 2028):
        t = sankranti_instant(year, "Makara")
        assert f"ingress about {t:%H:%M} IST" in text, f"{year}: ingress {t:%H:%M} IST not in the year list"
    t27 = sankranti_instant(2027, "Makara")
    festival = date.fromisoformat(_row("makar-sankranti").dates[2027])
    assert t27.date() < festival, "the 2027 ingress is no longer the day before; the copy must change"
    assert "the previous evening" in text


def test_the_page_states_the_2027_ingress_as_the_evening_before_the_festival(client):
    # The issue text said the festival falls on the civil day of the ingress. For 2027 it does not.
    text = _squash(_page(client))
    assert "21:10 IST the evening before" in text


def test_the_page_does_not_promise_a_why_it_declines_to_give_or_pin_the_date_to_one_place(client):
    # #1646: the In-short callout promised "why the Sun's ingress is computed for the evening before"
    # and the page then says it states no such rule; the date also moves 14 -> 15 -> 15 January.
    text = _squash(_article_element(_page(client)))
    assert "why the Sun" not in text
    assert "same place in the Gregorian calendar" not in text


@pytest.mark.parametrize("where", ["template", "registry"])
def test_banned_phrases_are_absent(where, client):
    body = _visible_template_text() if where == "template" else _registry_text()
    assert not BANNED.search(body), BANNED.search(body).group(0)
    assert not BANNED.search(_squash(_article_element(_page(client))))


def test_registry_sentences_the_architect_banned_are_not_reused():
    for banned in ("is held to carry further", "Auspicious for new starts"):
        assert banned not in _template_source()
        assert banned not in _registry_text()


def test_the_entry_stays_out_of_the_llm_path():
    a = _article()
    assert a.llm_summary == ""
    assert a.qa_status == "unaudited"


def test_seo_copy_is_inside_the_hard_gate():
    import html as _h

    a = _article()
    assert 50 <= len(_h.unescape(a.seo_description)) <= 160
    assert len(_h.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4


def test_faqs_state_the_registry_date():
    iso = _row("makar-sankranti").dates[2027]
    first = _article().faqs[0]["a"]
    assert _day(iso) in first


def test_page_links_the_festivals_hub_and_the_two_neighbours(client):
    # The article element only: the related-articles cards below it already link both neighbours.
    html = _article_element(_page(client))
    for href in ("/festivals", "/learn/vivah-muhurat-2027/", "/learn/gochar-2027-planetary-transits/"):
        assert f'href="{href}"' in html


def test_vivah_page_links_to_this_one_on_words():
    src = (_TEMPLATES / "vivah-muhurat-2027.html").read_text(encoding="utf-8")
    assert f'<a href="/learn/{SLUG}/">Makar Sankranti</a>' in src


def test_the_festivals_card_links_here(client, monkeypatch):
    from astro_ai.festival_registry import learn_article_for
    from astro_ai.routes import festivals as festivals_route

    assert learn_article_for(_row("makar-sankranti")).slug == SLUG
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2026, 12, 1))
    r = client.get("/festivals")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/" in r.text


def test_sitemap_lists_the_page(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/</loc>" in r.text


def test_json_ld_blocks_parse_and_one_is_an_article(client):
    html = _page(client)
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
