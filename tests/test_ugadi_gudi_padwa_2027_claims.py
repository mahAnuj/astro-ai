"""#1749: /learn/ugadi-gudi-padwa-2027/ states one date, a source, a computed Pratipada window, which
day the Pratipada belongs to, and nothing else.

The date is NOT retyped here: Ugadi / Gudi Padwa is read from `festival_registry` (Drik Panchang,
New Delhi) and cross-checked against `lunar_dates` and `chart._tithi_at`, so the registry row and the
ephemeris cannot drift apart. The weekday is computed, never typed. The Pratipada start and end are
bisected from `chart._tithi_at` (0-based index: 29 Amavasya, 0 Shukla Pratipada, 1 Dwitiya; the index
WRAPS 29 -> 0 at the start) and ROUNDED to the nearest minute. Only the sunrise needs the rounding:
06:04:49 prints as 06:05 (truncating would print 06:04); the start (05:21:09) and the end (04:29:04)
print the same either way, so this file does not assert a need for rounding on them.

The corpus holds no source for the festival itself (ugadi, gudi, padwa, pachadi, neem, nutan, navratri,
samvat and samvatsara are all 0 hits in knowledge/*.md; the auditor's runner had no data/, so every
absence is against knowledge/*.md only). So any time window for the gudi or any rite, any rule beyond
the sunrise rule (`vyapini` is 0 hits), any year name or number, any "new year" claim, any phala, any
reason and every divine or seasonal claim are banned from the page and its registry entry; template and
registry text are scanned separately. `muhurat` and `nakshatra` appear nowhere on the page, not even in
a denial (auditor ruling, /tmp/audit-1749-ugadi.md section 5).

Date source (Drik Panchang, New Delhi (NCT), IST): Ugadi and Gudi Padwa, Wednesday 7 April 2027, printed
against 'Chaitra, Shukla Pratipada' (the monthly view also printed Chaitra Navratri). Read 2026-12-10
(astro-auditor) at
https://www.drikpanchang.com/calendars/hindu/hinducalendar.html?geoname-id=1261481&month=4&year=2027
and the year view ...?year=2027. The Drik strings in the audit are WebFetch summaries, not raw HTML.
Drik's day page printed only the end of the Pratipada (04:28 on 8 April); its start was NOT read, so
05:21, 06:05 and 04:29 are this repo's ephemeris only (chart._tithi_at, Lahiri, New Delhi) and the
page says so. Corpus: Rao Table 3 (knowledge/vedic_reference.md L2123-2147), the sunrise rule (section
29.6, L2374-2386), purnimanta against amanta (L2406-2419), Rao 1.3.12 on the panchanga (L2079-2097).
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

SLUG = "ugadi-gudi-padwa-2027"
SOURCE = "Drik Panchang, New Delhi"
# Auditor ruling (/tmp/audit-1749-ugadi.md section 5), copied verbatim. `phala(?!g)` so that
# "Phalguna" is not a hit; `shubh(?!\s*bhagya)` so that the site name in the chrome is not either.
BANNED = re.compile(
    r"punya|auspicious|remed|phala(?!g)|classical|puran|abujha|harvest|spring|winter|krishna|braj"
    r"|radha|good over evil|prescribed|bhadra|vishti|punchha|pradosh|shubh(?!\s*bhagya)"
    r"|traditionally|favourable"
    r"|brahma|creation|creator|cheti|navreh|jhulelal|sindhi|kashmir"
    r"|samvat|samvatsara|vikram|shaka|raudra|plavanga|2084|1949"
    r"|diwali|govardhan|muhurat|muhurta|new beginning|fresh start|holding back",
    re.IGNORECASE,
)
BANNED_REASONS = re.compile(
    r"nakshatra|planet|saturn|jupiter|rahu|ketu|venus|\bmars\b|vivah|wedding|marriage|sun in|meena|pisces|mesha|aries",
    re.IGNORECASE,
)
# Stricter than the audit, never looser: the "universal new-year" claim type is not a word in the
# audit regex, and `vyapini` / "best time" are rules and windows the corpus does not hold.
BANNED_CLAIMS = re.compile(r"new year|year begins|start of the year|vyapini|best time", re.IGNORECASE)
_TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates" / "learn"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_STANDING = ("These are customs, described as they are kept, and this page makes no claim about "
             "what any of them achieves.")
_NAVRATRI = ("Drik Panchang lists Chaitra Navratri on the same day. This page makes no further claim "
             "about it.")


def _ugadi_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "ugadi-gudi-padwa").dates[2027]


def _ugadi() -> date:
    return date.fromisoformat(_ugadi_iso())


def _day(d: date) -> str:
    """'Wednesday, 7 April 2027' from a date, with no zero-padded day."""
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


def _pratipada_bounds() -> tuple[datetime, datetime]:
    """(start, end) of the Chaitra Shukla Pratipada that holds the festival day, in IST, by
    bisection on chart._tithi_at (index 29 -> 0 at the start, 0 -> 1 at the end), to under a
    second."""

    def edge(lo: datetime, hi: datetime, below: int) -> datetime:
        # _tithi_idx(lo) == below and the index at hi is the next one; narrow to a second. The
        # test is `== below` only, so it works across the 29 -> 0 wrap unchanged.
        while (hi - lo).total_seconds() > 1:
            mid = lo + (hi - lo) / 2
            lo, hi = (mid, hi) if _tithi_idx(mid) == below else (lo, mid)
        return hi

    d = _ugadi()
    midnight = datetime(d.year, d.month, d.day, tzinfo=_IST)
    start = edge(midnight, midnight + timedelta(hours=24), 29)
    end = edge(midnight + timedelta(hours=12), midnight + timedelta(hours=48), 0)
    return start, end


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def _hhmm(t: datetime) -> str:
    return (t + timedelta(seconds=30)).strftime("%H:%M")


def test_ugadi_registry_row_is_7_april_2027_and_the_ephemeris_agrees():
    from astro_ai.lunar_dates import nija_month, shukla_tithi_date

    assert _ugadi_iso() == "2027-04-07"
    # The Pratipada day, by both day-assignment rules the repo carries, is the registry date.
    assert shukla_tithi_date(2027, "Chaitra", 1, "sunrise") == _ugadi()
    assert shukla_tithi_date(2027, "Chaitra", 1, "madhyahna") == _ugadi()
    chaitra = nija_month(2027, "Chaitra")
    assert chaitra is not None and chaitra.start <= _ugadi() <= chaitra.end
    start, end = _pratipada_bounds()
    assert start.date() == _ugadi()
    assert end.date() == _ugadi() + timedelta(days=1)


def test_ugadi_weekdays_are_computed_from_the_registry_date_not_typed():
    assert _ugadi().strftime("%A") == "Wednesday"
    assert (_ugadi() - timedelta(days=1)).strftime("%A") == "Tuesday"
    assert (_ugadi() + timedelta(days=1)).strftime("%A") == "Thursday"


def test_ugadi_the_pratipada_day_table_is_the_ephemeris():
    # Tithi at each sunrise (the sourced rule: the day a tithi belongs to is the day it is running
    # at sunrise): Tuesday 29 Amavasya, Wednesday 0 Pratipada, Thursday 1 Dwitiya.
    tue, wed, thu = _ugadi() - timedelta(days=1), _ugadi(), _ugadi() + timedelta(days=1)
    assert _tithi_idx(_sun(tue)[0]) == 29
    assert _tithi_idx(_sun(wed)[0]) == 0
    assert _tithi_idx(_sun(thu)[0]) == 1
    assert _tithi_idx(_sun(tue)[1]) == 29
    assert _tithi_idx(_sun(wed)[1]) == 0
    assert _tithi_idx(_sun(thu)[1]) == 1


def test_ugadi_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    d = f"{_day(_ugadi())} (Drik Panchang, New Delhi)"
    assert SOURCE in text
    # The date is stated in two places (the callout and under the first heading); each is pinned on
    # its own, because the shared string alone would still pass with one changed.
    assert text.count(d) == 2
    assert f"Ugadi and Gudi Padwa 2027 are on {d}" in text
    assert f"Ugadi and Gudi Padwa are on {d}" in text
    # The tithi at each morning's sunrise, pinned whole: the bare names also occur elsewhere on the
    # page, so a swapped tithi in this sentence alone would pass the phrase check below.
    assert ("the tithi at Tuesday’s sunrise is Amavasya, at Wednesday’s sunrise it is "
            "Pratipada, and at Thursday’s sunrise it is Dwitiya") in text
    for phrase in ("Chaitra, Shukla Pratipada", "amanta", "purnimanta", "running at sunrise",
                   "five limbs"):
        assert phrase in text, phrase
    # Drik's own label, printed once, unglossed, attributed to Drik.
    assert text.count("Nutan Varsh Prarambha") == 1
    # learn_article_base.html wraps the body in <article class="... speakable-body ...">, not a div.
    assert re.search(r'<article[^>]*speakable-body', html)


def test_ugadi_pratipada_start_and_end_on_the_page_are_the_ephemeris_rounded_to_the_minute(client):
    start, end = _pratipada_bounds()
    sunrise = _sun(_ugadi())[0]
    text = _text(client)
    assert f"about {_hhmm(start)} IST on {_day(start.date())}" in text
    # The end's date is not printed (the date-attribution gate reads a second date on the line as a
    # second festival date); its weekday is, and it is computed.
    assert f"about {_hhmm(end)} IST on the following day, a {end:%A}" in text
    assert end.date() == start.date() + timedelta(days=1)
    # Rounding, not truncation: the sunrise is 06:04:49, which prints as 06:05. The start and the end
    # print the same rounded or truncated, so no need for rounding is asserted of them.
    assert _hhmm(sunrise) != sunrise.strftime("%H:%M"), "the sunrise no longer needs rounding"
    assert f"sunrise at about {_hhmm(sunrise)} IST" in text
    minutes = round((sunrise - start).total_seconds() / 60)
    assert minutes == 44
    assert "about forty-four minutes before sunrise" in text
    assert "computed here, not Drik" in text
    # The clock times on the page are exactly the three computed ones: no range, no am/pm.
    assert set(re.findall(r"\b\d{1,2}:\d{2}\b", text)) == {_hhmm(start), _hhmm(sunrise), _hhmm(end)}
    assert not re.search(r"\b\d{1,2}[:.]\d{2}\s*(am|pm)\b", text, re.IGNORECASE)
    assert not re.search(r"\d{1,2}:\d{2}\s*[-–—]\s*\d{1,2}:\d{2}", text)


def test_ugadi_the_page_gives_no_window_and_no_rule_beyond_the_sunrise_rule(client):
    text = _text(client)
    assert "It gives no time window for the gudi" in text
    assert "It does not give a time window for raising the gudi, for the pachadi or for any rite" in text
    assert "It does not say which day begins a year" in text
    assert "it gives no name or number for the year" in text
    # The sunrise rule is the only selection rule, and it picks exactly one day.
    assert "Wednesday is the only day on which it is running at sunrise" in text
    assert not BANNED_CLAIMS.search(text), BANNED_CLAIMS.search(text).group(0)


def test_ugadi_neighbouring_days_are_named_by_weekday_only_and_no_year_list_is_printed(client):
    text = _text(client)
    template = _visible_template_text()
    # A digit date for Tuesday or Thursday would fail the date-attribution gate (strict article)
    # and read as a second festival date.
    for body in (text, template, _registry_text()):
        assert not re.search(r"\b(6|8) April\b", body)
    assert "2028" not in text and "2026" not in text
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2027"}
    # Only the audited date is ever printed.
    assert set(re.findall(r"\b(\d{1,2}) April\b", text)) == {str(_ugadi().day)}


def test_ugadi_navratri_sentence_is_dateless_and_exact(client):
    # Measured hazard: a dated Navratri line FAILS Gate 1 against the Sharad `Navratri (begins)` row.
    html = _article_element(_page(client))
    assert _NAVRATRI in _html.unescape(_squash(html))
    para = next(p for p in re.findall(r"<p>(.*?)</p>", html, flags=re.S) if "Navratri" in p)
    para = _html.unescape(re.sub(r"\s+", " ", para)).strip()
    assert para == _NAVRATRI
    assert not re.search(r"\d", para)
    assert len(re.findall(r"Navratri", _html.unescape(_squash(html)))) == 1


def test_ugadi_customs_are_described_as_customs(client):
    text = _text(client)
    assert _STANDING in text
    assert len(re.findall(r"ugadi pachadi", text, re.IGNORECASE)) == 1
    assert len(re.findall(r"panchanga shravanam", text, re.IGNORECASE)) == 1
    for stem in ("A gudi, a pole hung with cloth", "An oil bath and new clothes are common",
                 "Ugadi is the name used in Andhra Pradesh, Telangana and Karnataka"):
        assert stem in text, stem
    # The panchanga is defined by its five limbs and their start and end times, and the limbs are
    # not listed (`nakshatra` is one of them and is banned on a festival page).
    assert "which lists five limbs of the day with the times each begins and ends" in text
    for limb in ("nakshatra", "yoga", "karana", "vaara", "vara "):
        assert limb not in text.lower(), limb


@pytest.mark.parametrize("where", ["template", "registry"])
def test_ugadi_banned_phrases_are_absent(where, client):
    body = _visible_template_text() if where == "template" else _registry_text()
    assert not BANNED.search(body), BANNED.search(body).group(0)
    assert not BANNED_REASONS.search(body), BANNED_REASONS.search(body).group(0)
    rendered = _text(client)
    assert not BANNED.search(rendered), BANNED.search(rendered).group(0)
    assert not BANNED_REASONS.search(rendered), BANNED_REASONS.search(rendered).group(0)
    # Positive controls: the patterns do scan real text. The month name must not trip them, and the
    # words they would catch are absent because the page is clean, not because the scan is empty.
    assert "Chaitra" in rendered
    assert "Pratipada" in _registry_text()
    assert BANNED.search("a muhurat for the gudi") and BANNED_REASONS.search("the nakshatra of the day")


def test_ugadi_registry_sentences_the_auditor_ruled_out_are_not_reused():
    for banned in ("Lunar new year in the Deccan", "taste the six flavours of what is coming",
                   "six things a year brings", "begin whatever you have been holding back",
                   "regional almanac custom also lists it as an abujha",
                   "Brahma is held to have begun creation", "north India largely reckons from Diwali",
                   "Cheti Chand", "Navreh"):
        assert banned not in _template_source()
        assert banned not in _registry_text()


def test_ugadi_entry_stays_out_of_the_llm_path():
    a = _article()
    assert a.llm_summary == ""
    assert a.qa_status == "unaudited"


def test_ugadi_seo_copy_is_inside_the_hard_gate():
    a = _article()
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4


def test_ugadi_faqs_state_the_registry_date_and_the_no_window_answer():
    faqs = _article().faqs
    assert _day(_ugadi()) in faqs[0]["a"]
    assert faqs[1]["a"].startswith(_ugadi().strftime("%A"))
    window = next(f["a"] for f in faqs if f["q"].startswith("Does this page give a time window"))
    assert window.startswith("No.")
    for f in faqs:
        assert not re.search(r"\b(6|8) April\b", f["q"] + " " + f["a"])
        assert "2026" not in f["a"] and "2028" not in f["a"]


def test_ugadi_page_links_the_hub_the_panchang_and_the_sibling_date(client):
    html = _article_element(_page(client))
    for href in ("/festivals", "/panchang", "/learn/holi-2027/"):
        assert f'href="{href}"' in html
    # Not an electional page: no link to the wedding or muhurat finders.
    assert "vivah" not in html.lower()


def test_ugadi_holi_page_links_to_this_one_on_words():
    src = (_TEMPLATES / "holi-2027.html").read_text(encoding="utf-8")
    assert f'<a href="/learn/{SLUG}/">Ugadi and Gudi Padwa 2027</a>' in src


def test_ugadi_the_festivals_card_links_here(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "ugadi-gudi-padwa")
    assert learn_article_for(row).slug == SLUG
    # 12 days ahead, as Holi's card test reads it: inside the card's lead window.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _ugadi() - timedelta(days=12))
    r = client.get("/festivals")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/" in r.text


def test_ugadi_sitemap_lists_the_page_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/</loc>" in r.text
    idx = client.get("/learn/")
    assert idx.status_code == 200
    assert f"/learn/{SLUG}/" in idx.text


def test_ugadi_json_ld_blocks_parse_and_one_is_an_article(client):
    html = _page(client)
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
