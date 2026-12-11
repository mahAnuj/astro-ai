"""#1749: /learn/hanuman-jayanti-2027/ states one date, a source, a computed Purnima window, which day the
Purnima belongs to, three customs and nothing else.

The date is NOT retyped here: Hanuman Jayanti is read from `festival_registry` (Drik Panchang, New
Delhi) and cross-checked against `lunar_dates` and `chart._tithi_at`, so the registry row and the
ephemeris cannot drift apart. The weekday is computed, never typed. The Purnima start and end are
bisected from `chart._tithi_at` (0-based index: 12 Trayodashi, 13 Chaturdashi, 14 Purnima, 15 Pratipada of
the waning fortnight) and ROUNDED to the nearest minute. Two of the three clock times the page prints need
the rounding: the START (04:51:51 prints 04:52, truncating would print 04:51) and Tuesday's SUNRISE
(05:50:56 prints 05:51, truncating would print 05:50). The END (03:57:12) prints the same either way, so
this file does not assert a need for rounding on it. The windows differ from the Ram Navami test's: the
Purnima starts in the small hours (inside midnight .. noon) and ends the next night (noon .. noon + 24 h).

Drik's own 03:56 AM ("Purnima upto 03:56 AM, Apr 21") is NOT this repo's 03:57:12 truncated (that would
read 03:57); it is earlier than ours by 1 m 12 s, and Drik end times run about a minute early, so no Drik
clock time is printed and the page says another almanac may differ by a minute or two.

The corpus holds no source for the festival itself (maruti, bajrang, sundarkand, chiranjiv, margazhi,
deeksha and sankranti are all 0 hits in knowledge/*.md; `hanuman` appears there only as the deity listed
for Mars, Rao Table 78, which this page does not use, and `chalisa` only inside remedies). The auditor's
runner and this one had NO books present in data/, so every absence is against knowledge/*.md only, not
against the seven books. So any birth claim, any regional variant, any graha link, any fast or food rule,
any time window for any rite and every divine or moral claim are banned from the page and its registry
entry; template and registry text are scanned separately. `muhurat` appears nowhere on the page, not even
in a denial, and Rikta is not mentioned (auditor ruling, /tmp/audit-1749-hanuman-jayanti.md).

The closing callout also carries a second dateless inbound sentence, to the Akshaya Tritiya 2027 page
(`_AKSHAYA_SENTENCE`, slice 7). `akshaya` is in `_BANNED_RAM`, so exactly that sentence is stripped from the
template and rendered scans, pinned once each, and the regex is not loosened.

Date source (Drik Panchang, New Delhi (NCT), IST): Hanuman Jayanti, Tuesday 20 April 2027, printed against
'Chaitra, Shukla Purnima'. Read 2026-12-10 (astro-auditor, WebFetch summaries, not raw HTML) at
https://www.drikpanchang.com/calendars/hindu/hinducalendar.html?geoname-id=1261481&month=4&year=2027,
the year view ...?geoname-id=1261481&year=2027 and the day page
https://www.drikpanchang.com/panchang/day-panchang.html?geoname-id=1261481&date=20/04/2027. Drik prints
ONE date and names no tradition. Corpus: Rao Table 3 (knowledge/vedic_reference.md L2123-2147), the 12
degree definition (L2106-2112), the sunrise rule (section 29.6, L2374-2389), amanta against purnimanta
(L2406-2419), Rao 1.3.12 on the panchanga (L2079-2097).
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

SLUG = "hanuman-jayanti-2027"
SOURCE = "Drik Panchang, New Delhi"
# The Ugadi ruling's regexes and the Ram Navami additions, copied verbatim
# (tests/test_ram_navami_2027_claims.py), MINUS `hanuman|jayanti` (this page is that festival), then the
# Hanuman Jayanti auditor's additions (/tmp/audit-1749-hanuman-jayanti.md section 3 and the plan), copied
# as HJ_EXTRA. `phala(?!g)` so that "Phalguna" is not a hit; `shubh(?!\s*bhagya)` so that the site name in
# the chrome is not either. `krishna` stays banned: the page says "Pratipada of the waning fortnight".
_BANNED_UGADI = (
    r"punya|auspicious|remed|phala(?!g)|classical|puran|abujha|harvest|spring|winter|krishna|braj"
    r"|radha|good over evil|prescribed|bhadra|vishti|punchha|pradosh|shubh(?!\s*bhagya)"
    r"|traditionally|favourable"
    r"|brahma|creation|creator|cheti|navreh|jhulelal|sindhi|kashmir"
    r"|samvat|samvatsara|vikram|shaka|raudra|plavanga|2084|1949"
    r"|diwali|govardhan|muhurat|muhurta|new beginning|fresh start|holding back"
)
_BANNED_RAM = (
    r"|valmiki|ramayan|ramcharit|tulsi|dasharath|dasaratha|kaushalya|ravan|\bsita\b|lakshman"
    r"|punarvasu|karka|\bcancer\b|lagna|exalt"
    r"|avatar|incarnat|vishnu|dharma|righteous|virtue|steadfast|restraint|keeping one.s word|conquest"
    r"|ayodhya|lalla|tilak|janmabhoomi"
    r"|panakam|kosambari|sundar|balkand|bala kanda|cradle ceremony"
    r"|onion|garlic|vegetarian|sattvic|satvik|break(ing)? (the|a|your) fast|parana|\bsalt\b"
    r"|swaminarayan|vishu|puthandu|pohela|boishakha|baisakhi|vaisakhi|sankranti|solar new year"
    r"|akshaya|bhadli"
    r"|smarta|smartha|vaishnava|iskcon|gaudiya|ramanandi|sampradaya|\bsect\b"
    r"|nine days|nine nights|nine-day|nine-night|ninth day of|last day|final day|culminat|conclud|closes"
    r"|lord of|ruled by|presid|\bsurya\b|raghuvansh|suryavansh|ikshvaku|solar (dynasty|race|line)"
    r"|viddha|best day|good day|lucky|blessed|merit\b|start new|begin new"
)
HJ_EXTRA = (
    r"|maruti|bajrang|anjan|kesari|chiranjiv|chitra|margazhi|deeksha|andhra|telangana|odisha|tamil"
    r"|mangal|\bmars\b|shani|chalisa"
    r"|birth|born|janm|tuesdays|same in every|dibrugarh"
)
BANNED = re.compile(_BANNED_UGADI + _BANNED_RAM + HJ_EXTRA, re.IGNORECASE)
BANNED_REASONS = re.compile(
    r"nakshatra|planet|saturn|jupiter|rahu|ketu|venus|\bmars\b|vivah|wedding|marriage|sun in|meena|pisces|mesha|aries",
    re.IGNORECASE,
)
# Stricter than the audit, never looser: the "new year" claim type, the rules and windows the corpus does
# not hold (`vyapini`, "best time", "good time"), and Rikta, which the auditor keeps off a festival page so
# it cannot read as an electional one.
BANNED_CLAIMS = re.compile(
    r"new year|year begins|start of the year|vyapini|best time|good time|rikta|auspicious", re.IGNORECASE
)
_TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates" / "learn"
_STATIC = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "static"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_STANDING = ("These are customs, described as they are kept, and this page makes no claim about "
             "what any of them achieves.")
# Exactly three customs, each verbatim, and the one conditional regional sentence. They are the only text
# on the page where `hanuman` / `chalisa` may appear beyond the festival's own name, so the banned scan
# removes them (and the standing sentence) first, asserts each occurs once, and scans what is left.
_CUSTOMS = (
    "The day is kept in honour of Hanuman.",
    "The Hanuman Chalisa is read or recited.",
    "A Hanuman temple is visited.",
)
_REGIONAL = ("If your family or region keeps Hanuman’s day on another date, follow your own panchang; "
             "this page gives the New Delhi date Drik prints.")
_NOSPLIT = ("For 2027 Drik Panchang for New Delhi prints one date for it, with no tradition named "
            "beside it; a local panchang for your city is the reference for yours.")
_RAM_SENTENCE = ('For the ninth tithi of the same bright fortnight, read '
                 '<a href="/learn/ram-navami-2027/">Ram Navami 2027</a>.')
_INBOUND = ('For the fifteenth tithi of the same bright fortnight, read '
            '<a href="/learn/hanuman-jayanti-2027/">Hanuman Jayanti 2027</a>.')
# The closing callout's second dateless link, to the next festival (Vaishakha Shukla Tritiya). `akshaya` is in
# _BANNED_RAM, so the banned-phrase scan strips exactly this sentence (never loosening the regex).
_AKSHAYA_SENTENCE = ('For the third tithi of the next bright fortnight, read '
                     '<a href="/learn/akshaya-tritiya-2027/">Akshaya Tritiya 2027</a>.')


def _hj_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "hanuman-jayanti").dates[2027]


def _hj() -> date:
    return date.fromisoformat(_hj_iso())


def _day(d: date) -> str:
    """'Tuesday, 20 April 2027' from a date, with no zero-padded day."""
    return f"{d:%A}, {d.day} {d:%B %Y}"


def _article():
    from astro_ai.learn_registry import ARTICLES

    return next(a for a in ARTICLES if a.slug == SLUG)


def _squash(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))


def _template_source() -> str:
    return (_TEMPLATES / f"{SLUG}.html").read_text(encoding="utf-8")


def _visible_template_text() -> str:
    """Template text with Jinja comments removed: the repro comment names sources, dates and the
    words Drik uses that the page itself must not print (`.*?` with re.S removes a multi-line comment)."""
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
    """(start, end) of the Chaitra Shukla Purnima that holds the festival day, in IST, by bisection on
    chart._tithi_at (index 13 -> 14 at the start, 14 -> 15 at the end), to under a second.

    The windows are NOT the Ram Navami test's: the start is in the small hours of the festival day
    (midnight .. noon), the end is in the small hours of the next day (noon .. noon + 24 h)."""

    def edge(lo: datetime, hi: datetime, below: int) -> datetime:
        # _tithi_idx(lo) == below and the index at hi is the next one; narrow to a second.
        while (hi - lo).total_seconds() > 1:
            mid = lo + (hi - lo) / 2
            lo, hi = (mid, hi) if _tithi_idx(mid) == below else (lo, mid)
        return hi

    d = _hj()
    midnight = datetime(d.year, d.month, d.day, tzinfo=_IST)
    assert _tithi_idx(midnight) == 13 and _tithi_idx(midnight + timedelta(hours=12)) == 14
    assert _tithi_idx(midnight + timedelta(hours=36)) == 15
    start = edge(midnight, midnight + timedelta(hours=12), 13)
    end = edge(midnight + timedelta(hours=12), midnight + timedelta(hours=36), 14)
    return start, end


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def _hhmm(t: datetime) -> str:
    return (t + timedelta(seconds=30)).strftime("%H:%M")


def test_hj_registry_row_is_20_april_2027_and_the_ephemeris_agrees():
    from astro_ai.lunar_dates import nija_month, shukla_tithi_date

    assert _hj_iso() == "2027-04-20"
    # The Purnima day, by both day-assignment rules the repo carries, is the registry date.
    assert shukla_tithi_date(2027, "Chaitra", 15, "sunrise") == _hj()
    assert shukla_tithi_date(2027, "Chaitra", 15, "madhyahna") == _hj()
    chaitra = nija_month(2027, "Chaitra")
    assert chaitra is not None and chaitra.start <= _hj() <= chaitra.end
    start, end = _purnima_bounds()
    assert start.date() == _hj()
    assert end.date() == _hj() + timedelta(days=1)


def test_hj_weekdays_are_computed_from_the_registry_date_not_typed():
    assert _hj().strftime("%A") == "Tuesday"
    assert (_hj() - timedelta(days=1)).strftime("%A") == "Monday"
    assert (_hj() + timedelta(days=1)).strftime("%A") == "Wednesday"


def test_hj_the_purnima_day_table_is_the_ephemeris():
    # Tithi at each sunrise (the sourced rule: the day a tithi belongs to is the day it is running at
    # sunrise): Monday 12 (Trayodashi), Tuesday 14 (Purnima), Wednesday 15 (Pratipada of the waning
    # fortnight). Chaturdashi (13) is never the tithi at a sunrise this week.
    mon, tue, wed = _hj() - timedelta(days=1), _hj(), _hj() + timedelta(days=1)
    assert [_tithi_idx(_sun(d)[0]) for d in (mon, tue, wed)] == [12, 14, 15]
    # Purnima (14) is not running at Monday's or Wednesday's sunrise, and is at Tuesday's.
    assert _tithi_idx(_sun(mon)[0]) != 14 and _tithi_idx(_sun(wed)[0]) != 14
    assert _tithi_idx(_sun(tue)[0]) == 14
    # It began before Tuesday's sunrise and ended before Wednesday's: the page's own sentence.
    start, end = _purnima_bounds()
    assert start < _sun(tue)[0] and end < _sun(wed)[0] and end > _sun(tue)[1]


def test_hj_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    d = f"{_day(_hj())} (Drik Panchang, New Delhi)"
    assert SOURCE in text
    # The date is stated in two places (the callout and under the first heading); each is pinned on
    # its own, because the shared string alone would still pass with one changed.
    assert text.count(d) == 2
    assert f"Hanuman Jayanti 2027 is on {d}" in text
    assert f"Hanuman Jayanti is on {d}" in text
    # The tithi at each morning's sunrise, pinned whole: the bare names also occur elsewhere on the
    # page, so a swapped tithi in this sentence alone would pass the phrase check below.
    assert ("the tithi at Monday’s sunrise is Trayodashi, at Tuesday’s sunrise it is "
            "Purnima, and at Wednesday’s sunrise it is Pratipada of the waning fortnight") in text
    for phrase in ("Chaitra, Shukla Purnima", "amanta", "purnimanta", "running at sunrise",
                   "fifteenth tithi of the waxing, Shukla, fortnight",
                   "changes by exactly 12 degrees", "a tithi can span two civil days",
                   "Tuesday is the only day on which it is running at sunrise"):
        assert phrase in text, phrase
    # learn_article_base.html wraps the body in <article class="... speakable-body ...">, not a div.
    assert re.search(r'<article[^>]*speakable-body', html)


def test_hj_purnima_start_end_and_sunrise_on_the_page_are_the_ephemeris_rounded_to_the_minute(client):
    start, end = _purnima_bounds()
    sunrise = _sun(_hj())[0]
    text = _text(client)
    # The end's date is not printed (the date-attribution gate reads a second digit date on the line as
    # a second festival date); its weekday is, and it is computed.
    assert (f"reads the Purnima as beginning at about {_hhmm(start)} IST on {start:%A} and ending at "
            f"about {_hhmm(end)} IST on {end:%A}, with {sunrise:%A}’s sunrise at about "
            f"{_hhmm(sunrise)} IST") in text
    # Rounding, not truncation: TWO of the three need it. The start is 04:51:51 (prints 04:52) and the
    # sunrise is 05:50:56 (prints 05:51); truncating with %H:%M would print 04:51 and 05:50. The end
    # (03:57:12) prints the same either way, so no need for rounding is asserted of it.
    assert _hhmm(start) != start.strftime("%H:%M"), "the start no longer needs rounding"
    assert _hhmm(sunrise) != sunrise.strftime("%H:%M"), "the sunrise no longer needs rounding"
    assert (_hhmm(start), _hhmm(sunrise), _hhmm(end)) == ("04:52", "05:51", "03:57")
    assert "computed here, not Drik" in text
    assert "another almanac may differ by a minute or two" in text
    # The clock times on the page are exactly the three computed ones: no range, no am/pm. Drik's own
    # 03:56 AM is not printed, because it is not our end truncated (it is a minute early) and printing
    # both would set two times for one instant side by side.
    assert set(re.findall(r"\b\d{1,2}:\d{2}\b", text)) == {_hhmm(start), _hhmm(sunrise), _hhmm(end)}
    assert len(re.findall(r"\b\d{1,2}:\d{2}\b", text)) == 3
    assert "03:56" not in text and _hhmm(end) != "03:56"
    assert not re.search(r"\b\d{1,2}[:.]\d{2}\s*(am|pm)\b", text, re.IGNORECASE)
    assert not re.search(r"\d{1,2}:\d{2}\s*[-–—]\s*\d{1,2}:\d{2}", text)
    # No midpoint, sunset time, madhyahna or "full moon at HH:MM": the exact full moon is the END of
    # Purnima (180 degrees), not its start, and the registry window is sunrise. (The Sunrise-in-YOUR-city
    # callout names "sunrise and sunset" for the Panchang tool, which is not a time.)
    for word in ("madhyahna", "midpoint", "sunset at", "sunset is", "full moon at"):
        assert word not in text, word


def test_hj_the_page_gives_no_window_and_no_rule_beyond_the_sunrise_rule(client):
    text = _text(client)
    assert "It gives no time window for any rite" in text
    assert "It does not give a time window for any rite" in text
    assert "it does not say what the day is good for" in text
    # The sunrise rule is the only selection rule, and it picks exactly one day.
    assert "Tuesday is the only day on which it is running at sunrise" in text
    assert not BANNED_CLAIMS.search(text), BANNED_CLAIMS.search(text).group(0)
    assert "the rule is" not in text.lower()
    # Abhijit and Rahu Kaal are not a part of this page (and not a denial of one either).
    assert "abhijit" not in text.lower() and "rahu" not in text.lower()


def test_hj_neighbouring_days_are_named_by_weekday_only_and_no_year_list_is_printed(client):
    text = _text(client)
    template = _visible_template_text()
    # A digit date for Monday or Wednesday would fail the date-attribution gate (strict article) and
    # read as a second festival date; an ordinal would evade it on purpose. 7 April is Ugadi's date in
    # the registry: a dated line naming no festival FAILS Gate 3, so the amanta month is described with
    # no date at all.
    for body in (text, template, _registry_text()):
        assert not re.search(r"\b(19|21|7) April\b", body)
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body)
    assert "2028" not in text and "2026" not in text
    assert "2028" not in template and "2026" not in template
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2027"}
    # Only the audited date is ever printed.
    assert set(re.findall(r"\b(\d{1,2}) April\b", text)) == {str(_hj().day)}


def test_hj_one_date_sentence_names_no_tradition(client):
    text = _text(client)
    assert text.count(_NOSPLIT) == 1
    for word in ("Smarta", "Vaishnava", "ISKCON", "sampradaya", "Janmotsava", "Chitra"):
        assert word not in text, word
    # Only New Delhi is a place on this page, and no city is said to share the sunrise tithi.
    assert "Dibrugarh" not in text and "same in every" not in text
    assert text.count("New Delhi") >= 2


def test_hj_the_regional_sentence_is_conditional_and_asserts_no_date_region_or_school(client):
    text = _text(client)
    assert text.count(_REGIONAL) == 1
    for word in ("Margazhi", "Amavasya", "Andhra", "Telangana", "Odisha", "Tamil", "deeksha", "forty",
                 "Kerala", "Karnataka", "northern", "southern", "western"):
        assert word.lower() not in text.lower(), word


def test_hj_customs_are_exactly_three_described_as_customs(client):
    html = _article_element(_page(client))
    text = _html.unescape(_squash(html))
    assert _STANDING in text
    for custom in _CUSTOMS:
        assert custom in text, custom
        assert text.count(custom) == 1, custom
    # Three customs and no fourth: count the bullets of the "how the day is kept" block only.
    block = html.split("How the day is kept", 1)[1].split("callout-classic", 1)[0]
    assert block.count("<li>") == 3
    items = [_html.unescape(re.sub(r"\s+", " ", i)).strip() for i in re.findall(r"<li>(.*?)</li>", block, flags=re.S)]
    assert tuple(items) == _CUSTOMS
    # Customs, not rules: no hour, no fast, no food, no reason.
    for word in ("fast", "offer", "sindoor", "laddoo", "boondi", "fruit", "brahmacharya", "Sundarkand",
                 "Abhijit", "Rikta"):
        assert word.lower() not in block.lower(), word


def _strip_allowed(text: str) -> str:
    """Remove the one place each of `hanuman` / `chalisa` may appear (the three customs, the regional
    sentence), leaving the festival name, which the regex no longer carries."""
    for allowed in _CUSTOMS + (_STANDING, _REGIONAL):
        text = text.replace(allowed, "")
    return text


@pytest.mark.parametrize("where", ["template", "registry"])
def test_hj_banned_phrases_are_absent(where, client):
    # Strip only the pinned inbound sentence (one occurrence in the template and one in the rendered
    # article), never the regex: `akshaya` must not occur anywhere else.
    assert _template_source().count(_AKSHAYA_SENTENCE) == 1
    body = (_visible_template_text().replace(_AKSHAYA_SENTENCE, "") if where == "template"
            else _registry_text())
    body = _strip_allowed(_html.unescape(body))
    assert not BANNED.search(body), BANNED.search(body).group(0)
    assert not BANNED_REASONS.search(body), BANNED_REASONS.search(body).group(0)
    assert not BANNED_CLAIMS.search(body), BANNED_CLAIMS.search(body).group(0)
    raw = _article_element(_page(client))
    assert raw.count(_AKSHAYA_SENTENCE) == 1
    rendered = _strip_allowed(_html.unescape(_squash(raw.replace(_AKSHAYA_SENTENCE, ""))))
    assert "akshaya" not in rendered.lower() and "akshaya" not in body.lower()
    assert not BANNED.search(rendered), BANNED.search(rendered).group(0)
    assert not BANNED_REASONS.search(rendered), BANNED_REASONS.search(rendered).group(0)
    # Outside the festival's own name, the customs and the regional sentence, the deity is not named.
    for scanned in (body, rendered):
        assert "hanuman" not in scanned.lower().replace("hanuman jayanti", ""), scanned
    # Positive controls: the patterns do scan real text. The month name and the festival name must not
    # trip them, and the words they would catch are absent because the page is clean, not because the
    # scan is empty.
    assert "Chaitra" in rendered and "Hanuman Jayanti" in rendered
    assert "Purnima" in _registry_text()
    assert BANNED.search("a muhurat for the puja") and BANNED_REASONS.search("the nakshatra of the day")
    assert BANNED.search("the birth of Hanuman") and BANNED.search("the Hanuman Chalisa")
    assert BANNED.search("Krishna Pratipada") and BANNED.search("Chitra Pournami")
    assert BANNED_CLAIMS.search("Purnima is a Rikta tithi")
    assert "rikta" not in rendered.lower() and "rikta" not in body.lower()


def test_hj_registry_sentences_the_auditor_ruled_out_are_not_reused():
    for banned in ("Birth of Hanuman", "celebrates the appearance of Hanuman", "chiranjivis",
                   "relief from the harder transits of Mangal", "Southern and western traditions",
                   "northern custom", "Sundarkand", "Bajrang Baan", "chameli", "boondi", "Hanuman Janmotsava",
                   "Chitra Nakshatra", "Chitra Pournami", "Margazhi", "Anjana"):
        # Visible text only: the repro comment names these terms to record that they were searched for.
        assert banned not in _visible_template_text()
        assert banned not in _registry_text()


def test_hj_entry_stays_out_of_the_llm_path():
    a = _article()
    assert a.llm_summary == ""
    assert a.qa_status == "unaudited"


def test_hj_seo_copy_is_inside_the_hard_gate():
    a = _article()
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    # The related slugs name real articles (the hub graph test would catch one that does not, but not
    # which entry it came from).
    from astro_ai.learn_registry import get_article

    assert all(get_article(s) is not None for s in a.related)


def test_hj_faqs_state_the_registry_date_and_the_no_window_answer():
    faqs = _article().faqs
    assert _day(_hj()) in faqs[0]["a"]
    assert faqs[1]["a"].startswith(_hj().strftime("%A"))
    start, end = _purnima_bounds()
    assert f"at about {_hhmm(start)} IST on {start:%A}" in faqs[1]["a"]
    assert f"at about {_hhmm(end)} IST on {end:%A}" in faqs[1]["a"]
    assert "computed here, not Drik Panchang's" in faqs[1]["a"]
    one_date = next(f["a"] for f in faqs if f["q"].startswith("Does Drik Panchang print more than one date"))
    assert ("prints one date for Hanuman Jayanti in 2027, with no tradition named beside it; a local "
            "panchang for your city is the reference for yours") in one_date
    window = next(f["a"] for f in faqs if f["q"].startswith("Does this page give a time window"))
    assert window.startswith("No.")
    for f in faqs:
        assert not re.search(r"\b(19|21|7) April\b", f["q"] + " " + f["a"])
        assert "2026" not in f["a"] and "2028" not in f["a"]


def test_hj_page_links_the_hub_the_panchang_and_the_ram_page_and_nothing_electional(client):
    html = _article_element(_page(client))
    for href in ("/festivals", "/panchang", "/learn/ram-navami-2027/", "/learn/akshaya-tritiya-2027/"):
        assert f'href="{href}"' in html
    # The closing link is on dateless words, the same shape as Ram -> Ugadi.
    assert _RAM_SENTENCE in _template_source()
    assert not re.search(r"\d", _RAM_SENTENCE.replace("2027", "").replace("-", ""))
    # Not an electional or a graha page: no finder, no remedies, no Saturn or Mars page.
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {
        "/festivals", "/panchang", "/learn/ram-navami-2027/", "/learn/akshaya-tritiya-2027/"}
    lowered = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "mars", "manglik"):
        assert word not in lowered, word


def test_hj_page_links_akshaya_on_words():
    src = _template_source()
    assert src.count(_AKSHAYA_SENTENCE) == 1
    # Dateless, so the date-attribution gate has nothing to attribute (the Ram sentence is the precedent).
    assert not re.search(r"\d{1,2} (April|May)", _AKSHAYA_SENTENCE)
    # The Ram sentence, then this one, are the tail of the closing paragraph.
    assert src.split(_RAM_SENTENCE, 1)[1].lstrip().startswith(_AKSHAYA_SENTENCE)


def test_hj_ram_page_links_to_this_one_on_words():
    src = (_TEMPLATES / "ram-navami-2027.html").read_text(encoding="utf-8")
    assert src.count(_INBOUND) == 1
    # The appended sentence must not disturb what the Ram page's own tests pin: no digit date.
    assert not re.search(r"\d{1,2} April", _INBOUND)


def test_hj_the_page_has_its_hero_on_disk_and_references_it(client):
    hero = _article().hero_image
    assert hero == f"/static/learn/{SLUG}/hero.svg"
    assert (_STATIC / hero.removeprefix("/static/")).is_file()
    assert hero in _page(client)


def test_hj_the_festivals_card_links_here(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "hanuman-jayanti")
    assert learn_article_for(row).slug == SLUG
    # 12 days ahead, as the Ugadi and Ram card tests read it: inside the card's lead window.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _hj() - timedelta(days=12))
    r = client.get("/festivals")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/" in r.text


def test_hj_sitemap_lists_the_page_once_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200
    assert r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200
    assert f"/learn/{SLUG}/" in idx.text


def test_hj_json_ld_blocks_parse_and_one_is_an_article(client):
    html = _page(client)
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
