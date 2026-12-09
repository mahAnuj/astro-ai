"""#1749: /learn/vasant-panchami-2027/ states a date, a source, a computed tithi window and the
finder's reading, and nothing else.

The festival date is NOT retyped here: it is read from `festival_registry` (Drik Panchang, New
Delhi) and cross-checked against `lunar_dates.shukla_tithi_date`, so the registry row and the
ephemeris cannot drift apart. The Panchami start and end are bisected from `chart._tithi_at` and
ROUNDED to the nearest minute (03:18:47 prints as 03:19; truncating would print 03:18 and
contradict the astro-auditor's text). The finder's wedding reading is read from
`muhurat.find_candidates`. The corpus holds no source for the festival itself
(knowledge/vedic_reference.md L3117), so the puja time, any phala and any reason are banned from the
page and its registry entry; template and registry text are scanned separately.

Date source (Drik Panchang, New Delhi (NCT), IST, purnimanta; printed 'Magha, Shukla Panchami'):
Vasant Panchami, Thursday 11 February 2027. Read 2026-12-08 at
https://www.drikpanchang.com/calendars/hindu/hinducalendar.html?geoname-id=1261481&month=2&year=2027
and the year page ...?year=2027. Cross-checked by Swiss Ephemeris (Lahiri, New Delhi).
"""
from __future__ import annotations

import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

SLUG = "vasant-panchami-2027"
SOURCE = "Drik Panchang, New Delhi"
BANNED = re.compile(
    r"punya|auspicious|remed|phala|classically|forenoon|abujha|opens the spring|no fast is required",
    re.IGNORECASE,
)
# Wording the page must not use for a reason, a planet or a deity installation (auditor ruling).
BANNED_REASONS = re.compile(
    r"particularly powerful|mercury|jupiter|panchami lord|pran pratishtha|installation|magha avoid",
    re.IGNORECASE,
)
_TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates" / "learn"
_IST = ZoneInfo("Asia/Kolkata")


def _row(slug: str):
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == slug)


def _iso() -> str:
    return _row("vasant-panchami").dates[2027]


def _day(iso: str) -> str:
    """'Thursday, 11 February 2027' from an ISO date, with no zero-padded day."""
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


def _panchami_bounds() -> tuple[datetime, datetime]:
    """(start, end) of the Shukla Panchami that holds 2027-02-11 sunrise, in IST, by bisection on
    chart._tithi_at (index 3 -> 4 at the start, 4 -> 5 at the end)."""
    from astro_ai import chart

    def idx(t: datetime) -> int:
        return chart._tithi_at(chart.julian_day_utc(t))[0]

    def edge(lo: datetime, hi: datetime, below: int) -> datetime:
        # idx(lo) == below and idx(hi) == below + 1; narrow to a second.
        while (hi - lo).total_seconds() > 1:
            mid = lo + (hi - lo) / 2
            lo, hi = (mid, hi) if idx(mid) == below else (lo, mid)
        return hi

    d = date.fromisoformat(_iso())
    midnight = datetime(d.year, d.month, d.day, tzinfo=_IST)
    start = edge(midnight - timedelta(hours=12), midnight + timedelta(hours=12), 3)
    end = edge(midnight + timedelta(hours=12), midnight + timedelta(hours=48), 4)
    return start, end


def _hhmm(t: datetime) -> str:
    return (t + timedelta(seconds=30)).strftime("%H:%M")


def test_the_registry_row_is_11_february_2027_and_matches_the_ephemeris():
    from astro_ai.lunar_dates import shukla_tithi_date

    assert _iso() == "2027-02-11"
    assert shukla_tithi_date(2027, "Magha", 5, "madhyahna") == date.fromisoformat(_iso())
    assert shukla_tithi_date(2027, "Magha", 5, "sunrise") == date.fromisoformat(_iso())


def test_weekday_is_computed_from_the_date_not_typed():
    assert date.fromisoformat(_iso()).strftime("%A") == "Thursday"


def test_route_is_200_with_the_registry_date_weekday_source_and_speakable_body(client):
    html = _page(client)
    text = _squash(_article_element(html))
    assert _day(_iso()) in text
    assert SOURCE in text
    # The In-short callout carries the date and its source together, so neither can drift apart.
    assert f"{_day(_iso())} (Drik Panchang, New Delhi)" in text
    assert "Magha Shukla Panchami" in text
    # learn_article_base.html wraps the body in <article class="... speakable-body ...">, not a div.
    assert re.search(r'<article[^>]*speakable-body', html)


def test_panchami_covers_sunrise_and_midday_on_the_festival_day_and_not_the_days_either_side():
    # Delhi's February sunrise is about 07:05 IST and local noon about 12:30, so 06:00 and 13:00 are
    # conservative bounds on either side of both.
    start, end = _panchami_bounds()
    d = date.fromisoformat(_iso())
    day = datetime(d.year, d.month, d.day, tzinfo=_IST)
    assert start.date() == d and start < day + timedelta(hours=6), start
    assert end.date() == d + timedelta(days=1) and end < day + timedelta(hours=30), end
    # On the 11th Panchami covers sunrise and midday; on the 10th it has not begun (start is after
    # the 10th's midday); on the 12th it ended before sunrise.
    assert start > day - timedelta(hours=11), "Panchami began before the 10th's midday"
    assert end > day + timedelta(hours=13), "Panchami ended before midday on the 11th"


def test_the_panchami_start_and_end_on_the_page_are_the_ephemeris_rounded_to_the_minute(client):
    start, end = _panchami_bounds()
    text = _squash(_article_element(_page(client)))
    assert f"about {_hhmm(start)} IST on {_day(start.date().isoformat())}" in text
    # The end's date is not printed (the date-attribution gate reads a second date on the line as a
    # second festival date); its weekday is, and it is computed.
    assert f"about {_hhmm(end)} IST on the following morning, a {end:%A}" in text
    assert end.date() == start.date() + timedelta(days=1)
    # Rounding, not truncation: the end is 03:18:47, which prints as 03:19.
    assert _hhmm(end) != end.strftime("%H:%M"), "the end no longer needs rounding; check the copy"
    assert "computed here, not Drik" in text


def test_the_finder_reading_the_page_quotes_is_the_finders_output(client):
    from astro_ai.muhurat import find_candidates

    c = find_candidates("vivah", "Delhi", date.fromisoformat(_iso()), 1)[0]
    assert c.rating == "avoid"
    assert "panchak" in c.flags
    assert c.nakshatra == "Revati"
    text = _squash(_article_element(_page(client)))
    assert "reads the Moon in Revati" in text
    assert "Panchak nakshatra" in text
    assert "avoid" in text
    # The Moon is not in Revati all day (it enters after midnight), so the page must not say so.
    assert "all day" not in text


def test_the_page_does_not_endorse_a_wedding_or_give_a_puja_time(client):
    text = _squash(_article_element(_page(client)))
    assert "Do not read this page as saying the day suits either" in text
    assert "confirm the tithi, the star and Panchak with your family priest" in text
    # The only mention of a puja window is a negation, twice.
    assert "It gives no time window for the puja" in text
    assert "It does not give a time window for the puja" in text
    assert not re.search(r"\b\d{1,2}[:.]\d{2}\s*(am|pm)\b", text, re.IGNORECASE)


def test_basant_appears_once_as_a_spelling_and_no_year_list_is_printed(client):
    text = _squash(_article_element(_page(client)))
    assert text.count("Basant") == 1
    assert "also spelt Basant Panchami" in text
    # 2028 moves with the reckoning ("sunrise" vs "madhyahna") and no source in knowledge/*.md fixes
    # the rule, so the page carries 2027 only.
    assert "2028" not in text
    assert "2026" not in text


@pytest.mark.parametrize("where", ["template", "registry"])
def test_banned_phrases_are_absent(where, client):
    body = _visible_template_text() if where == "template" else _registry_text()
    assert not BANNED.search(body), BANNED.search(body).group(0)
    assert not BANNED_REASONS.search(body), BANNED_REASONS.search(body).group(0)
    rendered = _squash(_article_element(_page(client)))
    assert not BANNED.search(rendered)
    assert not BANNED_REASONS.search(rendered)


def test_registry_sentences_the_auditor_ruled_out_are_not_reused():
    for banned in ("opens the spring season", "taken as favourable", "No fast is required"):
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


def test_faqs_state_the_registry_date_and_the_wedding_answer_defers_to_the_finder():
    faqs = _article().faqs
    assert _day(_iso()) in faqs[0]["a"]
    wedding = next(f["a"] for f in faqs if "wedding" in f["q"])
    assert wedding.startswith("Not on the strength of this page")
    assert "avoid" in wedding and "priest or your panchang" in wedding


def test_page_links_the_hub_the_wedding_guide_the_panchang_and_the_sibling_date(client):
    html = _article_element(_page(client))
    for href in ("/festivals", "/learn/vivah-muhurat-2027/", "/panchang", "/learn/makar-sankranti-2027/"):
        assert f'href="{href}"' in html


def test_vivah_page_links_to_this_one_on_words():
    src = (_TEMPLATES / "vivah-muhurat-2027.html").read_text(encoding="utf-8")
    assert f'<a href="/learn/{SLUG}/">Basant Panchami</a>' in src


def test_the_festivals_card_links_here(client, monkeypatch):
    from astro_ai.festival_registry import learn_article_for
    from astro_ai.routes import festivals as festivals_route

    assert learn_article_for(_row("vasant-panchami")).slug == SLUG
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 2, 1))
    r = client.get("/festivals")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/" in r.text


def test_sitemap_lists_the_page_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/</loc>" in r.text
    idx = client.get("/learn/")
    assert idx.status_code == 200
    assert f"/learn/{SLUG}/" in idx.text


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
