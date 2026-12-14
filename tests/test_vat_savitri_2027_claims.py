"""#1749: /learn/vat-savitri-2027/ states one date, a source, a computed Amavasya window, which day the
Amavasya belongs to, two customs and nothing else.

The date is NOT retyped here: Vat Savitri Vrat is read from `festival_registry` (Drik Panchang, New
Delhi) and cross-checked against `lunar_dates`, `adhik_maas` and `chart._tithi_at`, so the registry row and
the ephemeris cannot drift apart. The weekdays are computed, never typed. The Amavasya start and end are
bisected from `chart._tithi_at` (0-based index: 27 Trayodashi, 28 Chaturdashi, 29 Amavasya, 0 Pratipada;
Amavasya wraps from 29 to 0, never to 30) and ROUNDED to the nearest minute.

The windows are NOT slice 7's. Here the START is on the festival day (inside Friday 00:00 .. Saturday
00:00) and the END is on the NEXT civil day (inside Saturday 00:00 .. Sunday 00:00), so the END weekday
is Saturday, not the festival weekday. At Saturday 00:00 the index is still 29; at Saturday's sunrise it is
0; at Sunday 00:00 it is already 1, so the end predicate is `== 29`, never `!= 0`. Measured instants
(astro-auditor, 2026-12-11, /tmp/audit-1749-vat-savitri.md): start Friday 04:05:39 IST, end Saturday
01:10:22 IST, sunrises Thursday 05:23:12, Friday 05:23:03, Saturday 05:22:54, tithi at sunrise 27 / 29 / 0.
The START is the one that NEEDS rounding: it prints 04:06, truncating would print 04:05.

Drik's own printed times are 04:05 and 01:09, each a minute EARLIER than the ones this page prints. So no
Drik clock time is printed, this file pins that 04:05 and 01:09 are absent, and the page says another
almanac may differ by a minute or two. The disclaimer is therefore load-bearing. No SUNRISE clock time is
printed either (Saturday's 05:22:54 rounds and truncates differently); the sunrise rule is pinned as
inequalities between the sunrises and the computed start and end.

`Chaturdashi` has no sunrise of its own (it begins Thursday after sunrise and ends Friday before it), so
it is never named as a day's tithi and is banned from the page. The words kshaya, vriddhi and viddha are
unsourced in knowledge/*.md and are banned.

The corpus holds no source for the festival itself: savitri, satyavan, `vat`, nirjala, cotton, thread,
chana, sindoor, shani jayanti, vat purnima, darsha and anvadhan have 0 hits in knowledge/*.md, and the only
banyan hit is Rohini's nakshatra symbol. `data/` was ABSENT on the audit runner and on this one, so every
absence is against knowledge/*.md only, not against the seven books. So any story, reason, rite detail,
region, benefit and time window is banned from the page and its registry entry; template and registry
text are scanned separately. `muhurat` appears nowhere on the page, not even in a denial.

Slice 9 (Ganga Dussehra 2027) appended one dateless sentence to this page's closing callout, after the
Akshaya one (`_GANGA_SENTENCE`); it is pinned once, in position, with no digit date, and its link is added
to the href set. Nothing in the banned scan was loosened for it: it trips no regex, so it is not stripped.

Date source (Drik Panchang, New Delhi (NCT), IST, geoname-id 1261481): Vat Savitri Vrat, Friday 4 June 2027,
printed against 'Jyeshtha, Krishna Amavasya'; Shani Jayanti the same day. Read 2026-12-11 (astro-auditor,
WebFetch summaries, not raw HTML) at
https://www.drikpanchang.com/panchang/day-panchang.html?geoname-id=1261481&date=04/06/2027,
https://www.drikpanchang.com/calendars/hindu/hinducalendar.html?geoname-id=1261481&month=6&year=2027 and
https://www.drikpanchang.com/festivals/shani-jayanti/shani-jayanti-date-time.html?geoname-id=1261481&year=2027.
Corpus: Rao Table 3 (knowledge/vedic_reference.md L2123-2147), the 12 degree definition (L2106-2112), the
sunrise rule (section 29.6, L2374-2389), amanta against purnimanta (L2406-2419).
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

SLUG = "vat-savitri-2027"
NAME = "Vat Savitri Vrat"
SOURCE = "Drik Panchang, New Delhi"
# The Ugadi ruling's regexes and the Ram Navami additions, copied verbatim
# (tests/test_akshaya_tritiya_2027_claims.py), with ONE narrowing and no deletion: `krishna` no longer
# matches the paksha and tithi name "Krishna Paksha" / "Krishna Amavasya" (sourced, Rao Table 3 and the
# paksha rule L2118-2121). `krishna Pratipada`, `Krishna Janmashtami` and every other use still trip it.
_BANNED_UGADI = (
    r"punya|auspicious|remed|phala(?!g)|classical|puran|abujha|harvest|spring|winter"
    r"|krishna(?!\s+(paksha|amavasya)\b)|braj"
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
    r"|bhadli"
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
# Slice 7's additions, kept whole (a ban is never dropped), plus `akshaya`, which Akshaya's own test had to
# remove because that page is the festival. Here the one sentence that names it is pinned and stripped.
AT_EXTRA = (
    r"|lakshmi|narayan|ganesha|mahabharata|draupadi|vyasa|sudama|treta|matangi|tagore|sattu|banke|bihari"
    r"|patra|purvahna|madhyahna|pradosh|prosper|wealth|fortune|invest|never diminish|inexhaust"
    r"|imperishable|eternal|diminish|parashur|hanuman|daan|charity|gold|jewel|silver|midday|forenoon"
    r"|akshaya"
)
# The astro-auditor's additions for this page (/tmp/audit-1749-vat-savitri.md section 4.3) plus
# `chaturdashi` (it has no sunrise of its own, so it is never a day's tithi). `fast` and `banyan` appear
# only inside the pinned customs and the pinned gloss, `savitri` only inside the festival's exact name,
# `shani` only inside the pinned Shani sentence: all stripped before every scan.
VS_EXTRA = (
    r"|satyavan|yama\b|banyan|nirjala|chana|cotton|thread|sindoor|katha|108|circumambul|odd number"
    r"|husband|wife|married|long life|prosper|widow|pativrata|boon|argu|darsha|anvadhan|shivaratri"
    r"|karthigai|darshana|kabir|batuka|vaivaswata|kshaya|vriddhi|viddha|aparahna|parana|savitri"
    r"|fast\b|midday|forenoon|daan|charity|chaturdashi"
)
BANNED = re.compile(_BANNED_UGADI + _BANNED_RAM + HJ_EXTRA + AT_EXTRA + VS_EXTRA, re.IGNORECASE)
BANNED_REASONS = re.compile(
    r"nakshatra|planet|saturn|jupiter|rahu|ketu|venus|\bmars\b|vivah|wedding|marriage|sun in|meena|pisces|mesha|aries",
    re.IGNORECASE,
)
# Stricter than the audit, never looser: the "new year" claim type, the rules and windows the corpus does
# not hold (`vyapini`, "best time", "good time"), and Rikta.
BANNED_CLAIMS = re.compile(
    r"new year|year begins|start of the year|vyapini|best time|good time|rikta|auspicious", re.IGNORECASE
)
_TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates" / "learn"
_STATIC = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "static"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_STANDING = ("These are customs, described as they are kept, and this page makes no claim about "
             "what any of them achieves.")
_CUSTOMS = ("A fast is kept.", "A banyan tree is circled.")
_GLOSS = "Vat is the word for the banyan tree."
_PURNIMA = ("Drik Panchang for New Delhi also lists a Vat Purnima Vrat on the Jyeshtha Purnima, about a "
            "fortnight later. This page gives the Amavasya date only.")
_REGIONAL = ("If your family or region keeps the day on another date, follow your own panchang; "
             "this page gives the New Delhi date Drik prints.")
_AKSHAYA_SENTENCE = ('For the third tithi of the previous bright fortnight, read '
                     '<a href="/learn/akshaya-tritiya-2027/">Akshaya Tritiya 2027</a>.')
_GANGA_SENTENCE = ('For the tenth tithi of the next bright fortnight, read '
                   '<a href="/learn/ganga-dussehra-2027/">Ganga Dussehra 2027</a>.')
# Pinned count of the exact festival name in the body: the callout and the first paragraph under the first
# heading. The rendered <article> carries the same two (the registry title and FAQ render outside it, into
# the JSON-LD), so a stray third mention in the body turns the test red.
_NAME_IN_BODY = 2


def _shani_sentence() -> str:
    return f"Drik Panchang for New Delhi also lists Shani Jayanti on this {_vs():%A}."


def _vs_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "vat-savitri").dates[2027]


def _vs() -> date:
    return date.fromisoformat(_vs_iso())


def _day(d: date) -> str:
    """'Friday, 4 June 2027' from a date, with no zero-padded day."""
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


def _vs_bounds() -> tuple[datetime, datetime]:
    """(start, end) of the Krishna Amavasya that holds the festival day, in IST, by bisection on
    chart._tithi_at (index 28 -> 29 at the start, 29 -> 0 at the end), to under a second.

    The windows are NOT slice 7's: the start is on the FESTIVAL day (Friday 00:00 .. Saturday 00:00) and
    the end is on the NEXT civil day (Saturday 00:00 .. Sunday 00:00). At Sunday 00:00 the index is already
    1, so the end predicate is `== 29` (still Amavasya), never `!= 0`."""

    def edge(lo: datetime, hi: datetime, below: int) -> datetime:
        # _tithi_idx(lo) == below and the index at hi is the next one; narrow to a second.
        while (hi - lo).total_seconds() > 1:
            mid = lo + (hi - lo) / 2
            lo, hi = (mid, hi) if _tithi_idx(mid) == below else (lo, mid)
        return hi

    d = _vs()
    fri0 = datetime(d.year, d.month, d.day, tzinfo=_IST)
    sat0 = fri0 + timedelta(days=1)
    sun0 = sat0 + timedelta(days=1)
    assert _tithi_idx(fri0) == 28 and _tithi_idx(sat0) == 29 and _tithi_idx(sun0) == 1
    start = edge(fri0, sat0, 28)
    end = edge(sat0, sun0, 29)
    return start, end


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def _hhmm(t: datetime) -> str:
    return (t + timedelta(seconds=30)).strftime("%H:%M")


def _text_strips() -> tuple[str, ...]:
    # A function, not a constant: the Shani sentence names the computed weekday.
    return (_STANDING, *_CUSTOMS, _GLOSS, _shani_sentence(), _PURNIMA, _REGIONAL)


def _strip_allowed(text: str) -> str:
    """Remove the pinned sentences (standing, two customs, gloss, Shani, Purnima, regional) so the banned
    scan sees only what is left; every one is asserted to occur exactly once elsewhere."""
    for allowed in _text_strips():
        text = text.replace(allowed, "")
    return text


def test_vs_registry_row_is_4_june_2027_and_the_ephemeris_agrees():
    from astro_ai import adhik_maas
    from astro_ai.lunar_dates import nija_month

    assert _vs_iso() == "2027-06-04"
    # No Adhik month in 2027, so Vaishakha and Jyeshtha 2027 are the nija months and the names are
    # unambiguous under both naming rules.
    assert adhik_maas.intercalary_months(2027) == ()
    # The amanta Vaishakha lunation ENDS on the festival day: the day is amanta Vaishakha Amavasya, which
    # is purnimanta Jyeshtha Krishna Amavasya.
    vaishakha = nija_month(2027, "Vaishakha")
    assert vaishakha is not None and vaishakha.end == _vs()
    # The amanta trap: the amanta Jyeshtha month STARTS the next day, so a reader who looks up "Jyeshtha
    # Amavasya" by an amanta calendar lands on 4 July, not here.
    jyeshtha = nija_month(2027, "Jyeshtha")
    assert jyeshtha is not None and jyeshtha.start == _vs() + timedelta(days=1)
    start, end = _vs_bounds()
    assert start.date() == _vs()
    assert end.date() == _vs() + timedelta(days=1)


def test_vs_weekdays_are_computed_from_the_registry_date_not_typed():
    assert _vs().strftime("%A") == "Friday"
    assert (_vs() - timedelta(days=1)).strftime("%A") == "Thursday"
    assert (_vs() + timedelta(days=1)).strftime("%A") == "Saturday"


def test_vs_the_amavasya_day_table_is_the_ephemeris():
    # Tithi at each sunrise (the sourced rule: the day a tithi belongs to is the day it is running at
    # sunrise): Thursday 27 (Trayodashi), Friday 29 (Amavasya), Saturday 0 (Pratipada).
    thu, fri, sat = _vs() - timedelta(days=1), _vs(), _vs() + timedelta(days=1)
    assert [_tithi_idx(_sun(d)[0]) for d in (thu, fri, sat)] == [27, 29, 0]
    assert _tithi_idx(_sun(thu)[0]) != 29 and _tithi_idx(_sun(sat)[0]) != 29
    assert _tithi_idx(_sun(fri)[0]) == 29
    # The inequalities the sunrise rule needs, and the only sunrise facts pinned (no sunrise time is
    # printed): it began after Thursday's sunrise, it is running at Friday's, it ended before Saturday's.
    start, end = _vs_bounds()
    assert start > _sun(thu)[0]
    assert start < _sun(fri)[0] < end
    assert end < _sun(sat)[0]


def test_vs_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    d = f"{_day(_vs())} (Drik Panchang, New Delhi)"
    assert SOURCE in text
    # The date is stated in two places (the callout and under the first heading); each is pinned on
    # its own, because the shared string alone would still pass with one changed. Each is on a line with
    # the WHOLE name "Vat Savitri Vrat": the date gate attributes a date only to a registry phrase.
    assert text.count(d) == 2
    assert f"{NAME} 2027 is on {d}" in text
    assert f"{NAME} is on {d}" in text
    thu, fri, sat = _vs() - timedelta(days=1), _vs(), _vs() + timedelta(days=1)
    # The tithi at each morning's sunrise, pinned whole: the bare names also occur elsewhere on the
    # page, so a swapped tithi in this sentence alone would pass the phrase check below.
    assert (f"the tithi at {thu:%A}’s sunrise is Trayodashi, at {fri:%A}’s sunrise it is Amavasya, and at "
            f"{sat:%A}’s sunrise it is Pratipada") in text
    for phrase in ("Jyeshtha, Krishna Amavasya", "amanta", "purnimanta", "running at sunrise",
                   "thirtieth tithi", "changes by exactly 12 degrees", "a tithi can span two civil days",
                   f"{fri:%A} is the only day on which it is running at sunrise"):
        assert phrase in text, phrase
    # learn_article_base.html wraps the body in <article class="... speakable-body ...">, not a div.
    assert re.search(r'<article[^>]*speakable-body', html)


def test_vs_amavasya_start_and_end_on_the_page_are_the_ephemeris_rounded_to_the_minute(client):
    start, end = _vs_bounds()
    text = _text(client)
    # The end's date is not printed (the date-attribution gate reads a second digit date on the line as a
    # second festival date); its weekday is, and it is computed: the end is on the SATURDAY.
    assert (f"reads the Amavasya as beginning at about {_hhmm(start)} IST on {start:%A} and ending at "
            f"about {_hhmm(end)} IST on {end:%A}.") in text
    assert start.strftime("%A") == "Friday" and end.strftime("%A") == "Saturday"
    # Rounding, not truncation, for the START: 04:05:39 prints 04:06, truncating with %H:%M would print
    # 04:05, which is also what Drik prints, so the two must not be confused. The end (01:10:22) prints
    # the same either way.
    assert _hhmm(start) != start.strftime("%H:%M"), "the start no longer needs rounding"
    assert (_hhmm(start), _hhmm(end)) == ("04:06", "01:10")
    assert "computed here, not Drik" in text
    assert "another almanac may differ by a minute or two" in text
    # The clock times on the page are exactly the two computed ones: no range, no am/pm, no Drik time
    # (04:05 and 01:09 are Drik's printed values, not ours), no sunrise time.
    assert set(re.findall(r"\b\d{1,2}:\d{2}\b", text)) == {_hhmm(start), _hhmm(end)}
    assert len(re.findall(r"\b\d{1,2}:\d{2}\b", text)) == 2
    assert "04:05" not in text and "01:09" not in text
    assert "05:2" not in text
    assert not re.search(r"\b\d{1,2}[:.]\d{2}\s*(am|pm)\b", text, re.IGNORECASE)
    assert not re.search(r"\d{1,2}:\d{2}\s*[-–—]\s*\d{1,2}:\d{2}", text)
    for word in ("madhyahna", "midday", "midpoint", "sunset at", "sunset is", "purvahna", "pradosh",
                 "friday night", "late friday"):
        assert word not in text.lower(), word


def test_vs_the_page_gives_no_window_and_no_rule_beyond_the_sunrise_rule(client):
    text = _text(client)
    assert "It gives no time window for any rite" in text
    assert "It does not give a time window for any rite" in text
    assert "it does not say what the day is good for" in text
    # The sunrise rule is the only selection rule, and it picks exactly one day.
    assert f"{_vs():%A} is the only day on which it is running at sunrise" in text
    assert not BANNED_CLAIMS.search(text), BANNED_CLAIMS.search(text).group(0)
    assert "the rule is" not in text.lower()
    # Abhijit, Rahu Kaal, muhurat and abujha are not a part of this page (and not a denial of one either).
    assert not re.search(r"abhijit|rahu|muhurat|abujha", text, re.IGNORECASE)


def test_vs_only_the_festival_date_and_only_2027_is_printed(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    # A digit date for the neighbouring days, for the Vat Purnima Purnima or for the amanta Jyeshtha
    # Amavasya would fail the date-attribution gate (strict article) and read as a second festival date;
    # an ordinal would evade it on purpose.
    for body in (text, template, _registry_text()):
        assert not re.search(r"\b(3|5|18|19) June\b", body)
        assert not re.search(r"\b4 July\b", body)
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body)
        assert "2028" not in body and "2026" not in body
        assert set(re.findall(r"\b(\d{1,2}) (?:May|June|July)\b", body)) == {str(_vs().day)}
        assert set(re.findall(r"\b\d{1,2} (May|June|July)\b", body)) == {"June"}
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2027"}


def test_vs_the_shani_sentence_appears_once_dateless_and_carries_nothing_with_it(client):
    text = _text(client)
    shani = _shani_sentence()
    assert _vs().strftime("%A") == "Friday"
    assert shani == "Drik Panchang for New Delhi also lists Shani Jayanti on this Friday."
    assert text.count(shani) == 1
    assert _html.unescape(_visible_template_text()).count(shani) == 1
    # "Shani" and "Saturn" are on the page exactly where the sentence is, and nowhere in the registry
    # entry (the FAQ array renders into the page's JSON-LD and visible FAQ).
    assert text.lower().count("shani") == 1
    assert _html.unescape(_visible_template_text()).lower().count("shani") == 1
    assert "shani" not in _registry_text().lower()
    assert "saturn" not in text.lower() and "saturn" not in _registry_text().lower()
    assert "shani-saturn" not in _template_source()
    # No digit date, no birth, no rule, no claim about a graha.
    assert not re.search(r"\d", shani)
    for word in ("birth", "born", "janm", "saturn", "remed", "oil", "sade", "pradosh", "rule"):
        assert word not in shani.lower(), word
    # Positive control: the pinned sentence WOULD trip the scan (on `shani`, and only on it) if it were
    # not stripped first.
    assert BANNED.search(shani).group(0).lower() == "shani"
    assert not BANNED.search(shani.replace("Shani", "X"))


def test_vs_the_vat_purnima_sentence_appears_once_dateless_and_names_no_region(client):
    text = _text(client)
    assert text.count(_PURNIMA) == 1
    assert _html.unescape(_visible_template_text()).count(_PURNIMA) == 1
    # The Purnima is named once on the page, inside that sentence, and nowhere in the registry entry.
    assert text.count("Vat Purnima") == 1
    assert "Vat Purnima" not in _registry_text()
    # No digit date (Gate 3 has no source for it and the Purnima spans two sunrises), no region.
    assert not re.search(r"\d", _PURNIMA)
    for word in ("Maharashtra", "Gujarat", "south", "north", "Braj", "same vrat", "same rite"):
        assert word.lower() not in _PURNIMA.lower(), word


def test_vs_the_convention_sentence_says_the_month_name_differs_under_the_two_counts(client):
    text = _text(client)
    for phrase in ("This page follows the purnimanta month name (Jyeshtha), the sunrise rule and New Delhi.",
                   "Under the purnimanta count, in which a month ends with the end of the waxing fortnight, "
                   "this waning fortnight belongs to Jyeshtha.",
                   "Under the amanta count, which opens a month at the new moon, the same Amavasya ends the "
                   "month of Vaishakha, and Drik Panchang prints it as Vaishakha there.",
                   "The day is the same under both counts."):
        assert phrase in text, phrase
    # Slice 7's sentence is FALSE for this fortnight (Jyeshtha under purnimanta, Vaishakha under amanta).
    assert "carries the same month name under both counts" not in text
    assert "carries the same month name under both counts" not in _registry_text()
    assert "last day" not in text.lower()


def test_vs_the_gloss_appears_once_and_banyan_is_nowhere_else(client):
    text = _text(client)
    assert text.count(_GLOSS) == 1
    assert _html.unescape(_visible_template_text()).count(_GLOSS) == 1
    # `banyan` occurs in the gloss and in the one custom, and nowhere else.
    assert text.lower().count("banyan") == 2
    assert _html.unescape(_visible_template_text()).lower().count("banyan") == 2
    assert "banyan" not in text.replace(_GLOSS, "").replace(_CUSTOMS[1], "").lower()
    assert "banyan" not in _registry_text().lower()


def test_vs_the_regional_sentence_is_conditional_and_asserts_no_date_region_or_school(client):
    text = _text(client)
    assert text.count(_REGIONAL) == 1
    for word in ("Andhra", "Tamil", "Kerala", "Bengal", "Braj", "northern", "southern", "western",
                 "Marwari", "Gujarat", "Maharashtra", "south", "north"):
        assert word.lower() not in text.lower(), word


def test_vs_customs_are_exactly_two_described_as_customs(client):
    html = _article_element(_page(client))
    text = _html.unescape(_squash(html))
    assert text.count(_STANDING) == 1
    for custom in _CUSTOMS:
        assert text.count(custom) == 1, custom
    # Two customs and no third: count the bullets of the "how the day is kept" block only.
    block = html.split("How the day is kept", 1)[1].split("callout-classic", 1)[0]
    assert block.count("<li>") == 2
    items = [_html.unescape(re.sub(r"\s+", " ", i)).strip() for i in re.findall(r"<li>(.*?)</li>", block, flags=re.S)]
    assert tuple(items) == _CUSTOMS
    # Customs, not rules: no reason, no number, no item, no actor, no hour, no region. `fast` and
    # `banyan` are the customs' own words, so they are not in this list.
    words = _html.unescape(_squash(block)).lower()
    for word in ("offer", "daan", "donat", "charity", "water", "curd", "sattu", "umbrella", "footwear",
                 "fan", "lakshmi", "tulsi", "jewel", "silver", "invest", "begin", "wedding", "wealth",
                 "thread", "cotton", "chana", "mango", "fruit", "nirjala", "sindoor", "katha", "circuit",
                 "108", "odd", "times", "husband", "wife", "women", "married"):
        assert not re.search(rf"\b{word}\b", words), word


def test_vs_the_inbound_sentence_is_dateless_and_the_only_place_akshaya_is_named():
    src = _template_source()
    assert src.count(_AKSHAYA_SENTENCE) == 1
    assert not re.search(r"\d", _AKSHAYA_SENTENCE.replace("2027", "").replace("-", ""))
    assert not re.search(r"\d{1,2} (May|June)", _AKSHAYA_SENTENCE)
    assert "akshaya" not in _visible_template_text().replace(_AKSHAYA_SENTENCE, "").lower()
    assert "akshaya" not in _registry_text().lower()


@pytest.mark.parametrize("where", ["template", "registry"])
def test_vs_banned_phrases_are_absent(where, client):
    # Strip only the pinned sentences (one occurrence each in the template and the rendered article), the
    # exact festival name and the one inbound sentence, never loosen the regex.
    template = _template_source()
    raw = _article_element(_page(client))
    assert template.count(_AKSHAYA_SENTENCE) == 1 and raw.count(_AKSHAYA_SENTENCE) == 1
    template_text = _html.unescape(_visible_template_text().replace(_AKSHAYA_SENTENCE, ""))
    rendered = _html.unescape(_squash(raw.replace(_AKSHAYA_SENTENCE, "")))
    for allowed in _text_strips():
        assert template_text.count(allowed) == 1, allowed
        assert rendered.count(allowed) == 1, allowed
    # `savitri` is banned everywhere except inside the festival's exact name; the count is pinned so a
    # stray extra mention (a bare "Savitri", a story) cannot hide behind the strip.
    assert template_text.count(NAME) == _NAME_IN_BODY
    assert rendered.count(NAME) == _NAME_IN_BODY
    template_scan = _strip_allowed(template_text).replace(NAME, "")
    rendered_scan = _strip_allowed(rendered).replace(NAME, "")
    registry_scan = _registry_text().replace(NAME, "")
    body = template_scan if where == "template" else registry_scan
    rendered = rendered_scan
    assert not BANNED.search(body), BANNED.search(body).group(0)
    assert not BANNED_REASONS.search(body), BANNED_REASONS.search(body).group(0)
    assert not BANNED_CLAIMS.search(body), BANNED_CLAIMS.search(body).group(0)
    assert not BANNED.search(rendered), BANNED.search(rendered).group(0)
    assert not BANNED_REASONS.search(rendered), BANNED_REASONS.search(rendered).group(0)
    assert not BANNED_CLAIMS.search(rendered), BANNED_CLAIMS.search(rendered).group(0)
    # Positive controls: the patterns do scan real text. The month names, the paksha name and the tithi
    # name must not trip them, and the words they would catch are absent because the page is clean, not
    # because the scan is empty.
    for survivor in ("Vaishakha", "Jyeshtha", "Amavasya"):
        assert survivor in rendered, survivor
    assert not BANNED.search("Jyeshtha, Krishna Amavasya") and not BANNED.search("Krishna Paksha")
    assert not BANNED.search("the last tithi of the waning fortnight")
    assert not BANNED.search("Vaishakha") and not BANNED.search("Jyeshtha")
    assert BANNED.search("Krishna Pratipada") and BANNED.search("Krishna Janmashtami")
    assert BANNED.search("Savitri and Satyavan") and BANNED.search("Vat Savitri")
    assert BANNED.search("last day of Vaishakha")
    assert BANNED.search("a muhurat for the puja") and BANNED_REASONS.search("the nakshatra of the day")
    assert BANNED.search("Chaturdashi") and BANNED.search("kshaya tithi") and BANNED.search("abujha")
    assert BANNED.search("the Akshaya Patra") and BANNED.search("a fast is kept")
    assert BANNED_CLAIMS.search("Amavasya is a Rikta tithi")
    assert "rikta" not in rendered.lower() and "rikta" not in body.lower()


def test_vs_registry_sentences_the_auditor_ruled_out_are_not_reused():
    # The registry row's own copy (tracked in #1764) is UNSOURCED and is not reused here.
    for banned in ("Married women", "argued her husband", "outlives", "nirjala", "108", "raw cotton thread",
                   "soaked black chana", "North India keeps", "Maharashtra", "much of the south",
                   "the tradition allows", "sunrise, Amavasya prevailing", "Satyavan", "Yama",
                   "sindoor", "katha", "Panchak", "abujha", "griha pravesh", "wedding"):
        # Visible text only: the repro comment names these terms to record that they were searched for.
        assert banned not in _html.unescape(_visible_template_text()), banned
        assert banned not in _registry_text(), banned


def test_vs_entry_stays_out_of_the_llm_path():
    a = _article()
    assert a.llm_summary == ""
    assert a.qa_status == "unaudited"


def test_vs_seo_copy_is_inside_the_hard_gate():
    a = _article()
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    # The related slugs name real articles (the hub graph test would catch one that does not, but not
    # which entry it came from); the adjacent festival is the first.
    from astro_ai.learn_registry import get_article

    assert all(get_article(s) is not None for s in a.related)
    assert a.related[0] == "akshaya-tritiya-2027"


def test_vs_faqs_state_the_registry_date_and_the_no_window_answer():
    faqs = _article().faqs
    assert _day(_vs()) in faqs[0]["a"]
    assert faqs[1]["a"].startswith(_vs().strftime("%A"))
    start, end = _vs_bounds()
    assert f"at about {_hhmm(start)} IST on {start:%A}" in faqs[1]["a"]
    assert f"at about {_hhmm(end)} IST on {end:%A}" in faqs[1]["a"]
    assert "computed here, not Drik Panchang's" in faqs[1]["a"]
    span = next(f["a"] for f in faqs if f["q"].startswith("Can one Amavasya touch two days"))
    assert "a tithi can span two civil days" in span and f"which is {_vs():%A}" in span
    window = next(f["a"] for f in faqs if f["q"].startswith("Does this page give a time window"))
    assert window.startswith("No.")
    for f in faqs:
        both = f["q"] + " " + f["a"]
        assert "Shani" not in both and "Purnima" not in both
        assert not re.search(r"Savitri(?! Vrat)", both)
        assert not re.search(r"\b(3|5|18|19) June\b|\b4 July\b", both)
        assert "2026" not in both and "2028" not in both


def test_vs_page_links_the_hub_the_panchang_and_akshaya_and_nothing_electional(client):
    html = _article_element(_page(client))
    for href in ("/festivals", "/panchang", "/learn/akshaya-tritiya-2027/", "/learn/ganga-dussehra-2027/"):
        assert f'href="{href}"' in html
    # The closing link is on dateless words, the same shape as Akshaya -> Hanuman.
    assert _AKSHAYA_SENTENCE in _template_source()
    # Not an electional or a graha page: no finder, no remedies, no Saturn or Mars page.
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {
        "/festivals", "/panchang", "/learn/akshaya-tritiya-2027/", "/learn/ganga-dussehra-2027/"}
    lowered = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "mars", "manglik", "abujha"):
        assert word not in lowered, word


def test_vs_akshaya_page_links_to_this_one_on_words():
    src = (_TEMPLATES / "akshaya-tritiya-2027.html").read_text(encoding="utf-8")
    sentence = ('For the new moon of the next waning fortnight, read '
                '<a href="/learn/vat-savitri-2027/">Vat Savitri Vrat 2027</a>.')
    assert src.count(sentence) == 1
    # The appended sentence must not disturb what the Akshaya page's own tests pin: no digit date.
    assert not re.search(r"\d{1,2} (May|June)", sentence)


def test_vs_page_links_ganga_dussehra_on_words():
    src = _template_source()
    assert src.count(_GANGA_SENTENCE) == 1
    # Same paragraph, directly after the Akshaya sentence, so the closing callout reads in date order.
    assert f"{_AKSHAYA_SENTENCE} {_GANGA_SENTENCE}</p>" in src
    # Dateless: no digit but the year in the link text, and no digit date for the next fortnight.
    assert not re.search(r"\d", _GANGA_SENTENCE.replace("2027", "").replace("-", ""))
    assert not re.search(r"\d{1,2} June", _GANGA_SENTENCE)


def test_vs_the_page_has_its_hero_on_disk_and_references_it(client):
    hero = _article().hero_image
    assert hero == f"/static/learn/{SLUG}/hero.svg"
    assert (_STATIC / hero.removeprefix("/static/")).is_file()
    assert hero in _page(client)


def test_vs_the_festivals_card_links_here(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "vat-savitri")
    assert learn_article_for(row).slug == SLUG
    # 12 days ahead, as the Ugadi, Ram, Hanuman and Akshaya card tests read it: inside the card's lead window.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _vs() - timedelta(days=12))
    r = client.get("/festivals")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/" in r.text


def test_vs_sitemap_lists_the_page_once_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200
    assert r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200
    assert f"/learn/{SLUG}/" in idx.text


def test_vs_json_ld_blocks_parse_and_one_is_an_article(client):
    html = _page(client)
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
