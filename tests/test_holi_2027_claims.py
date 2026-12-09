"""#1749: /learn/holi-2027/ states two dates, a source, a computed Purnima window, which Purnima day
is which, and nothing else.

The dates are NOT retyped here: Holi is read from `festival_registry` (Drik Panchang, New Delhi) and
Holika Dahan is that row minus one day (the registry's own two-day definition; the same derivation
the date gate carries, tests/test_learn_article_dates_holika_dahan.py), cross-checked against
`lunar_dates` and `chart._tithi_at`, so the registry row and the ephemeris cannot drift apart. The
Purnima start and end are bisected from `chart._tithi_at` (0-based index: 13 Shukla Chaturdashi,
14 Purnima, 15 Krishna Pratipada) and ROUNDED to the nearest minute (16:13:49 prints as 16:14;
truncating would print 16:13), and the sunset is rounded the same way (18:32:59 prints 18:33). The
corpus holds no source for the festival itself (holi, holika, dahan, prahlad, braj, rangwali,
gujiya, thandai and harvest are all 0 hits in knowledge/*.md), so any muhurat or time window for the
fire, any rule for choosing the evening, any phala, any reason and every seasonal or divine claim
are banned from the page and its registry entry; template and registry text are scanned separately.

Date source (Drik Panchang, New Delhi (NCT), IST, purnimanta): Holika Dahan, Sunday 21 March 2027,
printed against 'Phalguna, Shukla Purnima'; Holi, Monday 22 March 2027. Read 2026-12-09 (astro-auditor,
/tmp/audit-1749-holi.md) at
https://www.drikpanchang.com/calendars/hindu/hinducalendar.html?geoname-id=1261481&month=3&year=2027
and the year view ...?year=2027. Drik's own Holika Dahan muhurat page could NOT be read (404 on
guessed paths), so 18:22, 18:33 and 16:14 are this repo's ephemeris only (chart._tithi_at, Lahiri,
New Delhi) and the page says so. Cross-checked by Swiss Ephemeris.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

SLUG = "holi-2027"
SOURCE = "Drik Panchang, New Delhi"
# Auditor ruling (/tmp/audit-1749-holi.md, sections 2 and 5, FORBIDDEN). `phala(?!g)` so that
# "Phalguna" is not a hit; `shubh(?!\s*bhagya)` so that the site name in the chrome is not either.
# `abujha` is the #1769 QA note: Holi is not an Abujha date and the page must never suggest one.
BANNED = re.compile(
    r"punya|auspicious|remed|phala(?!g)|classical|puran|abujha|harvest|spring|winter|krishna|braj"
    r"|radha|good over evil|prescribed|bhadra|vishti|punchha|pradosh|shubh(?!\s*bhagya)"
    r"|traditionally|favourable",
    re.IGNORECASE,
)
# A nakshatra, planet or deity-name reason for the date: none is sourced. Raman rejects the Full Moon
# for starting good work, so no wedding or muhurat reading either.
BANNED_REASONS = re.compile(
    r"nakshatra|phalguni|planet|saturn|jupiter|rahu|ketu|venus|\bmars\b|vivah|wedding|marriage",
    re.IGNORECASE,
)
_TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates" / "learn"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_STANDING = ("These are customs, described as they are kept, and this page makes no claim about "
             "what any of them achieves.")
_NO_RULE = ("This page gives no rule for choosing the evening of Holika Dahan: the dates are Drik "
            "Panchang\u2019s for New Delhi, and an almanac that chooses the other evening cannot be "
            "ruled out.")
_SUNSET_FACT = ("So on Sunday the Purnima has begun by sunset, and on Monday it has ended by "
                "sunset; Monday is the day on which it is running at sunrise.")


def _holi_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "holi").dates[2027]


def _holi() -> date:
    return date.fromisoformat(_holi_iso())


def _dahan() -> date:
    # The evening before Holi: the registry's own two-day definition, not an astronomical rule.
    return _holi() - timedelta(days=1)


def _day(d: date) -> str:
    """'Monday, 22 March 2027' from a date, with no zero-padded day."""
    return f"{d:%A}, {d.day} {d:%B %Y}"


def _article():
    from astro_ai.learn_registry import ARTICLES

    return next(a for a in ARTICLES if a.slug == SLUG)


def _squash(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))


def _template_source() -> str:
    return (_TEMPLATES / f"{SLUG}.html").read_text(encoding="utf-8")


def _visible_template_text() -> str:
    """Template text with Jinja comments removed: the repro comment names sources and dates the
    page itself must not print (a single-line comment is removed too, `.*?` with re.S)."""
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


def _text(client) -> str:
    return _html.unescape(_squash(_article_element(_page(client))))


def _registry_text() -> str:
    a = _article()
    return " ".join([a.title, a.summary, a.seo_title, a.seo_description, a.llm_summary]
                    + [f["q"] + " " + f["a"] for f in a.faqs])


def _tithi_idx(t: datetime) -> int:
    from astro_ai import chart

    return chart._tithi_at(chart.julian_day_utc(t))[0]


def _purnima_bounds() -> tuple[datetime, datetime]:
    """(start, end) of the Phalguna Purnima that holds the Dahan evening, in IST, by bisection on
    chart._tithi_at (index 13 -> 14 at the start, 14 -> 15 at the end), to under a second."""

    def edge(lo: datetime, hi: datetime, below: int) -> datetime:
        # _tithi_idx(lo) == below and _tithi_idx(hi) == below + 1; narrow to a second.
        while (hi - lo).total_seconds() > 1:
            mid = lo + (hi - lo) / 2
            lo, hi = (mid, hi) if _tithi_idx(mid) == below else (lo, mid)
        return hi

    d = _dahan()
    midnight = datetime(d.year, d.month, d.day, tzinfo=_IST)
    start = edge(midnight, midnight + timedelta(hours=24), 13)
    end = edge(midnight + timedelta(hours=12), midnight + timedelta(hours=48), 14)
    return start, end


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def _hhmm(t: datetime) -> str:
    return (t + timedelta(seconds=30)).strftime("%H:%M")


def test_the_registry_row_is_22_march_2027_and_the_ephemeris_agrees():
    from astro_ai.lunar_dates import nija_month, shukla_tithi_date

    assert _holi_iso() == "2027-03-22"
    assert _dahan() == date(2027, 3, 21)
    # The Purnima day, by both day-assignment rules the repo carries, is the Holi date.
    assert shukla_tithi_date(2027, "Phalguna", 15, "sunrise") == _holi()
    assert shukla_tithi_date(2027, "Phalguna", 15, "madhyahna") == _holi()
    # Amanta Phalguna holds both days, so "Phalguna Purnima" is the same full moon in either count.
    phalguna = nija_month(2027, "Phalguna")
    assert phalguna is not None and phalguna.start <= _dahan() and _holi() <= phalguna.end
    start, end = _purnima_bounds()
    assert start.date() == _dahan()
    assert end.date() == _holi()


def test_weekdays_are_computed_from_the_registry_date_not_typed():
    assert _holi().strftime("%A") == "Monday"
    assert _dahan().strftime("%A") == "Sunday"


def test_the_purnima_day_table_is_the_ephemeris():
    # Tithi at each sunrise (the sourced rule: the day a tithi belongs to is the day it is running
    # at sunrise): Sunday 13 Chaturdashi, Monday 14 Purnima, Tuesday 15 Pratipada.
    sat, sun, mon = _dahan(), _holi(), _holi() + timedelta(days=1)
    assert _tithi_idx(_sun(sat)[0]) == 13
    assert _tithi_idx(_sun(sun)[0]) == 14
    assert _tithi_idx(_sun(mon)[0]) == 15
    # At sunset: Purnima is running on the Sunday evening and has ended by the Monday evening.
    assert _tithi_idx(_sun(sat)[1]) == 14
    assert _tithi_idx(_sun(sun)[1]) == 15


def test_route_is_200_with_both_dates_weekdays_source_and_speakable_body(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    holi = f"{_day(_holi())} (Drik Panchang, New Delhi)"
    dahan = f"{_day(_dahan())} (Drik Panchang, New Delhi)"
    assert SOURCE in text
    # Each date is stated in two places ("is on" in the callout and under the first heading); each
    # is pinned on its own, because the shared string alone would still pass with one changed.
    assert text.count(holi) == 2
    assert text.count(dahan) == 2
    assert f"Holi 2027 is on {holi}" in text
    assert f"Holi is on {holi}" in text
    assert f"Holika Dahan, the bonfire the evening before, is on {dahan}" in text
    assert f"Holika Dahan is on {dahan}" in text
    # The tithi at each morning's sunrise, pinned whole: the bare names also occur elsewhere on the
    # page, so a swapped tithi in this sentence alone would pass the phrase check below.
    assert ("the tithi at Sunday\u2019s sunrise is Shukla Chaturdashi, at Monday\u2019s sunrise it is "
            "Purnima, and at Tuesday\u2019s sunrise it is Pratipada") in text
    for phrase in ("Phalguna Shukla Purnima", "purnimanta", "amanta", "fifteenth tithi",
                   "Shukla Chaturdashi", "Pratipada", "running at sunrise"):
        assert phrase in text, phrase
    # learn_article_base.html wraps the body in <article class="... speakable-body ...">, not a div.
    assert re.search(r'<article[^>]*speakable-body', html)


def test_the_purnima_start_and_end_on_the_page_are_the_ephemeris_rounded_to_the_minute(client):
    start, end = _purnima_bounds()
    sunset = _sun(_dahan())[1]
    text = _text(client)
    assert f"about {_hhmm(start)} IST on {_day(start.date())}" in text
    # The end's date is not printed (the date-attribution gate reads a second date on the line as a
    # second festival date); its weekday is, and it is computed.
    assert f"about {_hhmm(end)} IST on the following day, a {end:%A}" in text
    assert end.date() == start.date() + timedelta(days=1)
    # Rounding, not truncation: the end is 16:13:49, which prints as 16:14; the sunset is 18:32:59,
    # which prints as 18:33.
    assert _hhmm(end) != end.strftime("%H:%M"), "the end no longer needs rounding; check the copy"
    assert _hhmm(sunset) != sunset.strftime("%H:%M"), "the sunset no longer needs rounding"
    assert f"at about {_hhmm(sunset)} IST" in text
    minutes = round((sunset - start).total_seconds() / 60)
    assert minutes == 11
    assert "about eleven minutes before sunset" in text
    assert "computed here, not Drik" in text
    # The clock times on the page are exactly the three computed ones: no range, no am/pm.
    assert set(re.findall(r"\b\d{1,2}:\d{2}\b", text)) == {_hhmm(start), _hhmm(sunset), _hhmm(end)}
    assert not re.search(r"\b\d{1,2}[:.]\d{2}\s*(am|pm)\b", text, re.IGNORECASE)
    assert not re.search(r"\d{1,2}:\d{2}\s*[-–—]\s*\d{1,2}:\d{2}", text)


def test_the_page_gives_no_window_for_the_fire_and_no_rule_for_choosing_the_evening(client):
    text = _text(client)
    # The only mention of a window is a negation, twice.
    assert "It gives no time window for the fire" in text
    assert "It does not give a time window for the fire or a muhurat" in text
    assert "it does not give a rule for choosing the evening" in text
    assert _NO_RULE in text
    # The tithi-at-sunset FACT is allowed only in the sentence the no-rule sentence follows.
    assert _SUNSET_FACT in text
    assert text.index(_SUNSET_FACT) < text.index(_NO_RULE)
    # Drik lists the fire on the Sunday in 2027 and on the second day in 2026, so any rule that
    # picks the evening from the tithi at sunset, or from "the day after Purnima", is contradicted.
    for rule in (r"day after (the )?(phalguna )?purnima", r"lit on the evening",
                 r"running at sunset", r"muhurat window", r"time window for the fire is",
                 r"after sunset", r"pyre"):
        assert not re.search(rule, text, re.IGNORECASE), rule


def test_neighbouring_days_are_named_by_weekday_only_and_no_year_list_is_printed(client):
    text = _text(client)
    template = _visible_template_text()
    # A digit date for Saturday or Tuesday would fail the date-attribution gate (strict article)
    # and read as a second festival date.
    for body in (text, template, _registry_text()):
        assert not re.search(r"\b(20|23) March\b", body)
    assert "2028" not in text and "2026" not in text
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2027"}
    # Only the two audited dates are ever printed.
    assert set(re.findall(r"\b(\d{1,2}) March\b", text)) == {str(_holi().day), str(_dahan().day)}


def test_holi_customs_are_described_as_customs(client):
    text = _text(client)
    assert _STANDING in text
    # One mention each: the name Rangwali, the food, the story.
    assert len(re.findall(r"rangwali", text, re.IGNORECASE)) == 1
    assert len(re.findall(r"gujiya", text, re.IGNORECASE)) == 1
    assert len(re.findall(r"prahlad", text, re.IGNORECASE)) == 1
    assert "The story told of Prahlad and Holika" in text
    for stem in ("A bonfire is lit in the evening", "offerings of grain and coconut are common",
                 "is for colour, water and visiting", "customary foods"):
        assert stem in text, stem


@pytest.mark.parametrize("where", ["template", "registry"])
def test_holi_banned_phrases_are_absent(where, client):
    body = _visible_template_text() if where == "template" else _registry_text()
    assert not BANNED.search(body), BANNED.search(body).group(0)
    assert not BANNED_REASONS.search(body), BANNED_REASONS.search(body).group(0)
    rendered = _text(client)
    assert not BANNED.search(rendered), BANNED.search(rendered).group(0)
    assert not BANNED_REASONS.search(rendered), BANNED_REASONS.search(rendered).group(0)
    # Positive control: the month name contains "phala" and must NOT trip the pattern.
    assert "Phalguna" in rendered


def test_holi_registry_sentences_the_auditor_ruled_out_are_not_reused():
    for banned in ("victory of good over evil", "arrival of spring", "closes the winter",
                   "in the prescribed window", "traditionally applied", "levelling of age",
                   "the colours belong to", "Some keep a light fast",
                   "day after Phalguna Purnima", "Holika Dahan falls on the Purnima"):
        assert banned not in _template_source()
        assert banned not in _registry_text()


def test_holi_entry_stays_out_of_the_llm_path():
    a = _article()
    assert a.llm_summary == ""
    assert a.qa_status == "unaudited"


def test_seo_copy_is_inside_the_hard_gate():
    a = _article()
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4


def test_faqs_state_the_registry_dates_and_the_muhurat_answer():
    faqs = _article().faqs
    assert _day(_holi()) in faqs[0]["a"]
    dahan = next(f["a"] for f in faqs if f["q"].startswith("When is Holika Dahan"))
    assert _day(_dahan()) in dahan
    muhurat = next(f["a"] for f in faqs if "muhurat" in f["q"])
    assert muhurat.startswith("No.")
    for f in faqs:
        assert not re.search(r"\b(20|23) March\b", f["q"] + " " + f["a"])
        assert "2026" not in f["a"] and "2028" not in f["a"]


def test_holi_page_links_the_hub_the_panchang_and_the_sibling_date(client):
    html = _article_element(_page(client))
    for href in ("/festivals", "/panchang", "/learn/maha-shivratri-2027/"):
        assert f'href="{href}"' in html
    # Not an electional page: no link to the wedding or muhurat finders.
    assert "vivah" not in html.lower()


def test_shivratri_page_links_to_this_one_on_words():
    src = (_TEMPLATES / "maha-shivratri-2027.html").read_text(encoding="utf-8")
    assert f'<a href="/learn/{SLUG}/">Holi 2027</a>' in src


def test_the_festivals_card_links_here(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    holi = next(f for f in FESTIVALS if f.slug == "holi")
    assert learn_article_for(holi).slug == SLUG
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 3, 10))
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
