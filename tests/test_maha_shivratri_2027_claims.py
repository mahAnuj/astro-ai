"""#1749: /learn/maha-shivratri-2027/ states a date, a source, a computed Chaturdashi window, which
night is the observance, and nothing else.

The festival date is NOT retyped here: it is read from `festival_registry` (Drik Panchang, New
Delhi) and cross-checked against `lunar_dates.nija_month` (amanta Magha holds it), so the registry
row and the ephemeris cannot drift apart. The Chaturdashi start and end are bisected from
`chart._tithi_at` (0-based index: 27 Trayodashi, 28 Krishna Chaturdashi, 29 Amavasya) and ROUNDED to
the nearest minute (13:46:51 prints as 13:47; truncating would print 13:46). The three-night table
(the 5/6 verdict) is the tithi at the middle of each night between sunset and sunrise. The corpus
holds no source for the festival itself (knowledge/vedic_reference.md L3117), so the puja time,
any phala, any reason, the prahars, the Puranas and the ritual lists are banned from the page and
its registry entry; template and registry text are scanned separately.

Date source (Drik Panchang, New Delhi (NCT), IST, purnimanta; printed 'Phalguna, Krishna
Chaturdashi'): Maha Shivratri, Saturday 6 March 2027. Read 2026-12-09 at
https://www.drikpanchang.com/calendars/hindu/hinducalendar.html?geoname-id=1261481&month=3&year=2027
and the year view ...?year=2027. Drik's own date-time page (Nishita time, Chaturdashi minutes)
could NOT be read (404 on guessed paths), so 12:04 and 13:47 are this repo's ephemeris only and the
page says so. Cross-checked by Swiss Ephemeris (Lahiri, New Delhi).
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

SLUG = "maha-shivratri-2027"
SOURCE = "Drik Panchang, New Delhi"
# Auditor ruling (/tmp/audit-1749-shivratri.md, section 5, FORBIDDEN). `phala(?!g)` so that
# "Phalguna" is not a hit; "nishita kal" so that the single allowed "nishita" (the site's own
# table window) is not either.
BANNED = re.compile(
    r"punya|auspicious|remed|phala(?!g)|classical|puran|parvati|jyotirlinga|prahar|bilva|bel patra"
    r"|jagaran|twelve|greatest|masik|nishita kal|mahamrityunjaya|abhishek|nirjala|shivling|moksha"
    r"|\bboon\b|\bsins\b|\bmerit\b|just before|dark night|darkest",
    re.IGNORECASE,
)
# A planet, a nakshatra or a deity-name reason for the night: none is sourced.
BANNED_REASONS = re.compile(r"saturn|shani|ketu|dhanishta|nakshatra|rudra", re.IGNORECASE)
_TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates" / "learn"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)


def _row(slug: str):
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == slug)


def _iso() -> str:
    return _row("maha-shivratri").dates[2027]


def _day(iso: str) -> str:
    """'Saturday, 6 March 2027' from an ISO date, with no zero-padded day."""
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
    """Template text with Jinja comments removed: the repro comment names the sources and uses
    words ('Nishita time', 'Rao') the page itself must not."""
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


def _chaturdashi_bounds() -> tuple[datetime, datetime]:
    """(start, end) of the Krishna Chaturdashi that holds the festival night, in IST, by bisection
    on chart._tithi_at (index 27 -> 28 at the start, 28 -> 29 at the end), to under a second."""

    def edge(lo: datetime, hi: datetime, below: int) -> datetime:
        # _tithi_idx(lo) == below and _tithi_idx(hi) == below + 1; narrow to a second.
        while (hi - lo).total_seconds() > 1:
            mid = lo + (hi - lo) / 2
            lo, hi = (mid, hi) if _tithi_idx(mid) == below else (lo, mid)
        return hi

    d = date.fromisoformat(_iso())
    midnight = datetime(d.year, d.month, d.day, tzinfo=_IST)
    start = edge(midnight, midnight + timedelta(hours=24), 27)
    end = edge(midnight + timedelta(hours=12), midnight + timedelta(hours=48), 28)
    return start, end


def _night_midpoint(day: date) -> datetime:
    """The middle of the night that BEGINS on `day`: sunset(day) + (next sunrise - sunset) / 2, Delhi.
    The page's one clock time of the night; an approximation made on this site, not a sourced hour."""
    from astro_ai import chart

    _, sunset = chart._sunrise_sunset(day, *_DELHI, _IST)
    sunrise_next, _ = chart._sunrise_sunset(day + timedelta(days=1), *_DELHI, _IST)
    return sunset + (sunrise_next - sunset) / 2


def _hhmm(t: datetime) -> str:
    return (t + timedelta(seconds=30)).strftime("%H:%M")


def test_the_registry_row_is_6_march_2027_and_the_ephemeris_agrees():
    from astro_ai.lunar_dates import nija_month

    assert _iso() == "2027-03-06"
    start, end = _chaturdashi_bounds()
    assert start.date() == date(2027, 3, 6)
    assert end.date() == date(2027, 3, 7)
    # Amanta Magha holds the date, so "Phalguna (purnimanta) = Magha (amanta)" is checked, not typed.
    magha = nija_month(2027, "Magha")
    assert magha is not None and magha.start <= date.fromisoformat(_iso()) <= magha.end


def test_weekday_is_computed_from_the_date_not_typed():
    assert date.fromisoformat(_iso()).strftime("%A") == "Saturday"


def test_route_is_200_with_the_registry_date_weekday_source_and_speakable_body(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    assert _day(_iso()) in text
    assert SOURCE in text
    # The In-short callout carries the date and its source together, so neither can drift apart.
    assert f"{_day(_iso())} (Drik Panchang, New Delhi)" in text
    # Two places state it ("falls on" in the callout, "is on" under the first heading); each is pinned
    # on its own, because the shared string alone would still pass with one of them changed.
    assert f"falls on {_day(_iso())} (Drik Panchang, New Delhi)" in text
    assert f"is on {_day(_iso())} (Drik Panchang, New Delhi)" in text
    for phrase in ("Phalguna, Krishna Chaturdashi", "Magha Krishna Chaturdashi", "purnimanta",
                   "amanta", "fourteenth tithi"):
        assert phrase in text, phrase
    # learn_article_base.html wraps the body in <article class="... speakable-body ...">, not a div.
    assert re.search(r'<article[^>]*speakable-body', html)


def test_chaturdashi_runs_across_the_saturday_evening_and_the_night_and_not_the_nights_either_side():
    # The 5/6 verdict: the tithi at the middle of the night is Trayodashi (27) on the Friday night,
    # Chaturdashi (28) on the Saturday night and Amavasya (29) on the Sunday night.
    assert _tithi_idx(_night_midpoint(date(2027, 3, 5))) == 27
    assert _tithi_idx(_night_midpoint(date(2027, 3, 6))) == 28
    assert _tithi_idx(_night_midpoint(date(2027, 3, 7))) == 29
    start, end = _chaturdashi_bounds()
    assert start < _night_midpoint(date(2027, 3, 6)) < end
    # It begins on the Saturday, after the Friday night's middle, not before it.
    assert start > _night_midpoint(date(2027, 3, 5))
    # ... and has ended before the Sunday night's middle.
    assert end < _night_midpoint(date(2027, 3, 7))


def test_the_chaturdashi_start_and_end_on_the_page_are_the_ephemeris_rounded_to_the_minute(client):
    start, end = _chaturdashi_bounds()
    text = _text(client)
    assert f"about {_hhmm(start)} IST on {_day(start.date().isoformat())}" in text
    # The end's date is not printed (the date-attribution gate reads a second date on the line as a
    # second festival date); its weekday is, and it is computed.
    assert f"about {_hhmm(end)} IST on the following day, a {end:%A}" in text
    assert end.date() == start.date() + timedelta(days=1)
    # Rounding, not truncation: the end is 13:46:51, which prints as 13:47.
    assert _hhmm(end) != end.strftime("%H:%M"), "the end no longer needs rounding; check the copy"
    assert "computed here, not Drik" in text


def test_the_night_midpoint_on_the_page_is_the_ephemeris_and_is_labelled_an_approximation(client):
    text = _text(client)
    mid = _hhmm(_night_midpoint(date(2027, 3, 6)))
    assert f"about {mid} IST" in text
    assert "an approximation made on this site, not a sourced hour" in text
    # The one allowed "nishita" is in the sentence that defines the table's window, and that sentence
    # also carries the midpoint and the label.
    assert text.lower().count("nishita") == 1
    sentence = next(s for s in text.split(". ") if "nishita" in s.lower())
    assert mid in sentence
    assert "an approximation made on this site, not a sourced hour" in sentence
    assert text.count(mid) == 1
    # A single instant, never a window.
    assert not re.search(r"\d{1,2}:\d{2}\s*[-–—]\s*\d{1,2}:\d{2}", text)
    assert not re.search(r"\d{1,2}:\d{2} (?:IST )?(?:to|until|and) \d{1,2}:\d{2}", text)


def test_the_page_says_the_night_of_saturday_into_sunday_and_names_the_neighbour_nights_by_weekday(client):
    text = _text(client)
    d = date.fromisoformat(_iso())
    nxt = d + timedelta(days=1)
    assert f"the night of {d:%A}, {d.day} {d:%B}, running into {nxt:%A}" in text
    # Amavasya also appears in the reckoning paragraph, so the neighbour-night sentences are pinned
    # whole, not by the bare tithi names.
    assert "on the Friday night before it, the tithi is Trayodashi" in text
    assert "on the Sunday night after it, it is Amavasya" in text
    # The nishita hours are after midnight, so the civil date of "midnight" is the 7th; the page names
    # the evening on which the night begins and never "midnight on 6 March".
    assert not re.search(r"midnight on (saturday|6)", text, re.IGNORECASE)
    assert "midnight on 6 March" not in text
    # A digit date for a neighbouring night would fail the date-attribution gate (strict article) and
    # read as a second festival date.
    assert not re.search(r"\b(5|7|8) March\b", text)


def test_the_page_gives_no_puja_window(client):
    text = _text(client)
    # The only mention of a puja window is a negation, twice.
    assert "It gives no time window for the puja" in text
    assert "It does not give a time window for the puja" in text
    assert not re.search(r"\b\d{1,2}[:.]\d{2}\s*(am|pm)\b", text, re.IGNORECASE)
    assert "nishita kal" not in text.lower()


def test_customs_are_described_as_customs(client):
    text = _text(client)
    assert ("These are customs, described as they are kept, and this page makes no claim about "
            "what any of them achieves.") in text
    assert "Om Namah Shivaya" in text
    for stem in ("kept as the night of Shiva", "keep a fast", "all-night vigil", "is chanted"):
        assert stem in text, stem


def test_no_spelling_variant_is_stated_twice_and_no_year_list_is_printed(client):
    text = _text(client)
    # The page carries no alternative spelling today; if one is added it must appear once.
    for variant in ("Mahashivratri", "Shivaratri", "Maha Shivaratri"):
        assert text.count(variant) <= 1, variant
    # 2026 and 2028 dates were not audited, so the page carries 2027 only.
    assert "2028" not in text
    assert "2026" not in text
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2027"}


@pytest.mark.parametrize("where", ["template", "registry"])
def test_banned_phrases_are_absent(where, client):
    body = _visible_template_text() if where == "template" else _registry_text()
    assert not BANNED.search(body), BANNED.search(body).group(0)
    assert not BANNED_REASONS.search(body), BANNED_REASONS.search(body).group(0)
    rendered = _text(client)
    assert not BANNED.search(rendered), BANNED.search(rendered).group(0)
    assert not BANNED_REASONS.search(rendered), BANNED_REASONS.search(rendered).group(0)
    # Positive control: the month name contains "phala" and must NOT trip the pattern.
    assert "Phalguna" in rendered


def test_registry_sentences_the_auditor_ruled_out_are_not_reused():
    for banned in ("greatest of the twelve", "dark night just before the new moon",
                   "classical framing", "stay awake for the four prahar", "held most valuable",
                   "the Puranas tie"):
        assert banned not in _template_source()
        assert banned not in _registry_text()


def test_the_entry_stays_out_of_the_llm_path():
    a = _article()
    assert a.llm_summary == ""
    assert a.qa_status == "unaudited"


def test_seo_copy_is_inside_the_hard_gate():
    a = _article()
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4


def test_faqs_state_the_registry_date_and_the_night_answer():
    faqs = _article().faqs
    assert _day(_iso()) in faqs[0]["a"]
    night = next(f["a"] for f in faqs if f["q"].startswith("Which night"))
    assert "Friday night" in night and "Sunday night" in night
    puja = next(f["a"] for f in faqs if "puja time" in f["q"])
    assert puja.startswith("No.")
    for f in faqs:
        assert not re.search(r"\b(5|7|8) March\b", f["q"] + " " + f["a"])


def test_page_links_the_hub_the_panchang_and_the_sibling_date(client):
    html = _article_element(_page(client))
    for href in ("/festivals", "/panchang", "/learn/vasant-panchami-2027/"):
        assert f'href="{href}"' in html


def test_vasant_page_links_to_this_one_on_words():
    src = (_TEMPLATES / "vasant-panchami-2027.html").read_text(encoding="utf-8")
    assert f'<a href="/learn/{SLUG}/">Maha Shivratri 2027</a>' in src


def test_the_festivals_card_links_here(client, monkeypatch):
    from astro_ai.festival_registry import learn_article_for
    from astro_ai.routes import festivals as festivals_route

    assert learn_article_for(_row("maha-shivratri")).slug == SLUG
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 2, 20))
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
