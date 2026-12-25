"""#1749: /learn/akshaya-tritiya-2027/ states one date, a source, a computed Tritiya window, which day the
Tritiya belongs to, two customs and nothing else.

The date is NOT retyped here: Akshaya Tritiya is read from `festival_registry` (Drik Panchang, New
Delhi) and cross-checked against `lunar_dates` and `chart._tithi_at`, so the registry row and the
ephemeris cannot drift apart. The weekdays are computed, never typed. The Tritiya start and end are
bisected from `chart._tithi_at` (0-based index: 1 Dwitiya, 2 Tritiya, 3 Chaturthi) and ROUNDED to the
nearest minute. The windows differ from the Ram Navami and Hanuman Jayanti tests': the Tritiya starts
in the Saturday late morning (inside Saturday 00:00 .. Sunday 00:00) and ends the next morning (inside
Sunday 00:00 .. Monday 00:00). Measured instants (astro-auditor, 2026-12-10, /tmp/audit-1749-akshaya-tritiya.md):
start Saturday 11:43:17 IST (rounding and truncation agree), end Sunday 09:03:44 IST. The END is the one
that NEEDS rounding: it prints 09:04, truncating would print 09:03.

Drik's own 09:03 AM ("Shukla Tritiya upto 09:03 AM", day page below) is NOT this repo's 09:03:44
truncated; ours PRINTS 09:04, a minute LATER than Drik's printed value. So no Drik clock time is printed,
this file pins that 09:03 and 11:42 are absent, and the page says another almanac may differ by a minute
or two. The disclaimer is therefore load-bearing. No SUNRISE clock time is printed either: Sunday's
05:34:26 is 4 s from the 05:35 rounding boundary and Drik prints 05:35, so the sunrise rule is pinned as
inequalities between the sunrises and the computed start and end, not as a time.

The madhyahna reckoning is deliberately NOT asserted: `lunar_dates` returns 9 May under "madhyahna" only
by its fall-back to the sunrise day (the tithi at the midday instant is Tritiya on the Saturday), so
asserting it would pin a fluke. The one sourced rule, the sunrise rule, is the only one the page states.

The corpus holds no source for the festival itself (the one hit for the name is vedic_reference.md
section 29.14, which records the term ABSENT from all four held books). The auditor's and this runner had
NO books present in data/, so every absence is against knowledge/*.md only, not against the seven books.
So any reason, Puranic story, gift list, region, time window and every divine or moral claim are banned
from the page and its registry entry; template and registry text are scanned separately. `muhurat` appears
nowhere on the page, not even in a denial, and Rikta is not mentioned.

Date source (Drik Panchang, New Delhi (NCT), IST, geoname-id 1261481): Akshaya Tritiya, Sunday 9 May 2027,
printed against 'Vaishakha, Shukla Tritiya'. Read 2026-12-10 (astro-auditor, WebFetch summaries, not raw
HTML) at
https://www.drikpanchang.com/panchang/day-panchang.html?geoname-id=1261481&date=09/05/2027 and
https://www.drikpanchang.com/calendars/hindu/hinducalendar.html?geoname-id=1261481&month=5&year=2027.
Corpus: Rao Table 3 (knowledge/vedic_reference.md L2123-2147), the 12 degree definition (L2106-2112), the
sunrise rule (section 29.6, L2374-2389), amanta against purnimanta (L2406-2419).

Slice 8 (Vat Savitri Vrat 2027) appended one dateless sentence to this page's closing callout, after the
Hanuman one (`_VAT_SENTENCE`); it is pinned once, in position, with no digit date, and its link is added
to the href set. Nothing in the banned scan was loosened for it: it trips no regex, so it is not stripped.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

SLUG = "akshaya-tritiya-2027"
SOURCE = "Drik Panchang, New Delhi"
# The Ugadi ruling's regexes and the Ram Navami additions, copied verbatim
# (tests/test_hanuman_jayanti_2027_claims.py), MINUS `akshaya` (this page is that festival). `bhadli` is
# kept on its own: it is unrelated and dropping it would loosen a ban for no reason. `jayanti` is NOT
# banned (Ram's list never carried `hanuman|jayanti` here), so the pinned Parashurama Jayanti sentence is
# allowed; `parashur` and `hanuman` are banned in AT_EXTRA and only the pinned sentences are stripped.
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
# The astro-auditor's additions for this page (/tmp/audit-1749-akshaya-tritiya.md section 6): Drik's other
# 9 May entries and the registry row's unsourced claims. `diminish`, `parashur`, `hanuman` and `gold`
# appear on the page only inside pinned sentences that are stripped before every scan.
AT_EXTRA = (
    r"|lakshmi|narayan|ganesha|mahabharata|draupadi|vyasa|sudama|treta|matangi|tagore|sattu|banke|bihari"
    r"|patra|purvahna|madhyahna|pradosh|prosper|wealth|fortune|invest|never diminish|inexhaust"
    r"|imperishable|eternal|diminish|parashur|hanuman|daan|charity|gold|jewel|silver|midday|forenoon"
)
BANNED = re.compile(_BANNED_UGADI + _BANNED_RAM + HJ_EXTRA + AT_EXTRA, re.IGNORECASE)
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
# Exactly two customs, each verbatim, the one gloss, the one split sentence, and the one conditional
# regional sentence. They are the only text on the page where `gold` / `diminish` / `parashur` may appear
# beyond the festival's own name, so the banned scan removes them first, asserts each occurs once, and
# scans what is left.
_CUSTOMS = ("Gifts are given.", "Gold is bought.")
_GLOSS = "The name Akshaya is usually translated “undiminishing”."
_SPLIT = ("Drik Panchang for New Delhi lists Parashurama Jayanti on the Saturday before and Akshaya "
          "Tritiya on this Sunday.")
_REGIONAL = ("If your family or region keeps the day on another date, follow your own panchang; "
             "this page gives the New Delhi date Drik prints.")
_HANUMAN_SENTENCE = ('For the fifteenth tithi of the previous bright fortnight, read '
                     '<a href="/learn/hanuman-jayanti-2027/">Hanuman Jayanti 2027</a>.')
_INBOUND = ('For the third tithi of the next bright fortnight, read '
            '<a href="/learn/akshaya-tritiya-2027/">Akshaya Tritiya 2027</a>.')
_VAT_SENTENCE = ('For the new moon of the next waning fortnight, read '
                 '<a href="/learn/vat-savitri-2027/">Vat Savitri Vrat 2027</a>.')
_TEXT_STRIPS = (_STANDING, *_CUSTOMS, _GLOSS, _SPLIT, _REGIONAL)


def _at_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "akshaya-tritiya").dates[2027]


def _at() -> date:
    return date.fromisoformat(_at_iso())


def _day(d: date) -> str:
    """'Sunday, 9 May 2027' from a date, with no zero-padded day."""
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


def _tritiya_bounds() -> tuple[datetime, datetime]:
    """(start, end) of the Vaishakha Shukla Tritiya that holds the festival day, in IST, by bisection on
    chart._tithi_at (index 1 -> 2 at the start, 2 -> 3 at the end), to under a second.

    The windows are NOT the Ram or Hanuman tests': the start is on the SATURDAY before the festival day
    (Saturday 00:00 .. Sunday 00:00), the end is on the festival day (Sunday 00:00 .. Monday 00:00)."""

    def edge(lo: datetime, hi: datetime, below: int) -> datetime:
        # _tithi_idx(lo) == below and the index at hi is the next one; narrow to a second.
        while (hi - lo).total_seconds() > 1:
            mid = lo + (hi - lo) / 2
            lo, hi = (mid, hi) if _tithi_idx(mid) == below else (lo, mid)
        return hi

    d = _at()
    sat0 = datetime(d.year, d.month, d.day, tzinfo=_IST) - timedelta(days=1)
    sun0 = sat0 + timedelta(days=1)
    mon0 = sun0 + timedelta(days=1)
    assert _tithi_idx(sat0) == 1 and _tithi_idx(sun0) == 2 and _tithi_idx(mon0) == 3
    start = edge(sat0, sun0, 1)
    end = edge(sun0, mon0, 2)
    return start, end


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def _hhmm(t: datetime) -> str:
    return (t + timedelta(seconds=30)).strftime("%H:%M")


def _strip_allowed(text: str) -> str:
    """Remove the pinned sentences (standing, two customs, gloss, split, regional) so the banned scan
    sees only what is left; every one is asserted to occur exactly once elsewhere."""
    for allowed in _TEXT_STRIPS:
        text = text.replace(allowed, "")
    return text


def test_at_registry_row_is_9_may_2027_and_the_ephemeris_agrees():
    from astro_ai.lunar_dates import nija_month, shukla_tithi_date

    assert _at_iso() == "2027-05-09"
    # The Tritiya day, by the sourced sunrise rule the repo carries, is the registry date. The "madhyahna"
    # reckoning is NOT asserted: it returns this date only by its fall-back (module docstring).
    assert shukla_tithi_date(2027, "Vaishakha", 3, "sunrise") == _at()
    vaishakha = nija_month(2027, "Vaishakha")
    assert vaishakha is not None and vaishakha.start <= _at() <= vaishakha.end
    start, end = _tritiya_bounds()
    assert start.date() == _at() - timedelta(days=1)
    assert end.date() == _at()


def test_at_weekdays_are_computed_from_the_registry_date_not_typed():
    assert _at().strftime("%A") == "Sunday"
    assert (_at() - timedelta(days=1)).strftime("%A") == "Saturday"
    assert (_at() + timedelta(days=1)).strftime("%A") == "Monday"


def test_at_the_tritiya_day_table_is_the_ephemeris():
    # Tithi at each sunrise (the sourced rule: the day a tithi belongs to is the day it is running at
    # sunrise): Saturday 1 (Dwitiya), Sunday 2 (Tritiya), Monday 3 (Chaturthi).
    sat, sun, mon = _at() - timedelta(days=1), _at(), _at() + timedelta(days=1)
    assert [_tithi_idx(_sun(d)[0]) for d in (sat, sun, mon)] == [1, 2, 3]
    assert _tithi_idx(_sun(sat)[0]) != 2 and _tithi_idx(_sun(mon)[0]) != 2
    assert _tithi_idx(_sun(sun)[0]) == 2
    # The inequalities the sunrise rule needs, and the only sunrise facts pinned (no sunrise time is
    # printed): it began after Saturday's sunrise, it is running at Sunday's, and it ended before Monday's.
    start, end = _tritiya_bounds()
    assert start > _sun(sat)[0]
    assert start < _sun(sun)[0] < end
    assert end < _sun(mon)[0]


def test_at_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    d = f"{_day(_at())} (Drik Panchang, New Delhi)"
    assert SOURCE in text
    # The date is stated in two places (the callout and under the first heading); each is pinned on
    # its own, because the shared string alone would still pass with one changed.
    assert text.count(d) == 2
    assert f"Akshaya Tritiya 2027 is on {d}" in text
    assert f"Akshaya Tritiya is on {d}" in text
    sat, sun, mon = _at() - timedelta(days=1), _at(), _at() + timedelta(days=1)
    # The tithi at each morning's sunrise, pinned whole: the bare names also occur elsewhere on the
    # page, so a swapped tithi in this sentence alone would pass the phrase check below.
    assert (f"the tithi at {sat:%A}’s sunrise is Dwitiya, at {sun:%A}’s sunrise it is Tritiya, and at "
            f"{mon:%A}’s sunrise it is Chaturthi") in text
    for phrase in ("Vaishakha, Shukla Tritiya", "amanta", "purnimanta", "running at sunrise",
                   "third tithi of the waxing, Shukla, fortnight",
                   "changes by exactly 12 degrees", "a tithi can span two civil days",
                   "On this site’s reading of the two month-end conventions, the waxing fortnight carries the same month name under both counts",
                   f"{sun:%A} is the only day on which it is running at sunrise"):
        assert phrase in text, phrase
    # learn_article_base.html wraps the body in <article class="... speakable-body ...">, not a div.
    assert re.search(r'<article[^>]*speakable-body', html)


def test_at_tritiya_start_and_end_on_the_page_are_the_ephemeris_rounded_to_the_minute(client):
    start, end = _tritiya_bounds()
    text = _text(client)
    # The end's date is not printed (the date-attribution gate reads a second digit date on the line as
    # a second festival date); its weekday is, and it is computed.
    assert (f"reads the Tritiya as beginning at about {_hhmm(start)} IST on {start:%A} and ending at "
            f"about {_hhmm(end)} IST on {end:%A}.") in text
    # Rounding, not truncation, for the END: 09:03:44 prints 09:04, truncating with %H:%M would print
    # 09:03, which is also what Drik prints, so the two must not be confused. The start (11:43:17) prints
    # the same either way, so no need for rounding is asserted of it.
    assert _hhmm(end) != end.strftime("%H:%M"), "the end no longer needs rounding"
    assert (_hhmm(start), _hhmm(end)) == ("11:43", "09:04")
    assert "computed here, not Drik" in text
    assert "another almanac may differ by a minute or two" in text
    # The clock times on the page are exactly the two computed ones: no range, no am/pm, no Drik time
    # (09:03 and 11:42 are Drik's printed values, not ours), no sunrise time.
    assert set(re.findall(r"\b\d{1,2}:\d{2}\b", text)) == {_hhmm(start), _hhmm(end)}
    assert len(re.findall(r"\b\d{1,2}:\d{2}\b", text)) == 2
    assert "09:03" not in text and "11:42" not in text
    assert "05:3" not in text and "05:4" not in text
    assert not re.search(r"\b\d{1,2}[:.]\d{2}\s*(am|pm)\b", text, re.IGNORECASE)
    assert not re.search(r"\d{1,2}:\d{2}\s*[-–—]\s*\d{1,2}:\d{2}", text)
    for word in ("madhyahna", "midday", "midpoint", "sunset at", "sunset is", "purvahna", "pradosh"):
        assert word not in text.lower(), word


def test_at_the_page_gives_no_window_and_no_rule_beyond_the_sunrise_rule(client):
    text = _text(client)
    assert "It gives no time window for any rite" in text
    assert "It does not give a time window for any rite" in text
    assert "it does not say what the day is good for" in text
    # The sunrise rule is the only selection rule, and it picks exactly one day.
    assert f"{_at():%A} is the only day on which it is running at sunrise" in text
    assert not BANNED_CLAIMS.search(text), BANNED_CLAIMS.search(text).group(0)
    assert "the rule is" not in text.lower()
    # Abhijit and Rahu Kaal are not a part of this page (and not a denial of one either).
    assert not re.search(r"abhijit|rahu", text, re.IGNORECASE)


def test_at_neighbouring_days_are_named_by_weekday_only_and_only_2027_is_printed(client):
    text = _text(client)
    template = _visible_template_text()
    # A digit date for Saturday or Monday would fail the date-attribution gate (strict article) and
    # read as a second festival date; an ordinal would evade it on purpose.
    for body in (text, template, _registry_text()):
        assert not re.search(r"\b(7|8|10) May\b", body)
        assert not re.search(r"\b4 June\b", body)
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body)
        assert "2028" not in body and "2026" not in body
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2027"}
    # Only the audited date is ever printed.
    for body in (text, template, _registry_text()):
        assert set(re.findall(r"\b(\d{1,2}) May\b", body)) == {str(_at().day)}


def test_at_the_split_sentence_appears_once_and_carries_nothing_with_it(client):
    text = _text(client)
    assert text.count(_SPLIT) == 1
    assert _visible_template_text().count(_SPLIT) == 1
    # "Parashurama" is on the page exactly once, inside that sentence, and nowhere in the registry
    # entry (the FAQ array renders into the page's JSON-LD and visible FAQ).
    assert text.count("Parashurama") == 1
    assert "Parashurama" not in _registry_text()
    # No digit date on the sentence (Gate 3: no registry row for Parashurama), no rule, no claim.
    assert not re.search(r"\d", _SPLIT)
    for word in ("pradosh", "avatar", "vishnu", "birth", "born", "appear", "incarnat", "rule", "classical"):
        assert word not in _SPLIT.lower(), word


def test_at_the_gloss_appears_once_and_diminish_is_nowhere_else(client):
    text = _text(client)
    assert text.count(_GLOSS) == 1
    assert _html.unescape(_visible_template_text()).count(_GLOSS) == 1
    assert "diminish" not in text.replace(_GLOSS, "").lower()
    assert "diminish" not in _html.unescape(_visible_template_text()).replace(_GLOSS, "").lower()
    assert "diminish" not in _registry_text().lower()


def test_at_the_regional_sentence_is_conditional_and_asserts_no_date_region_or_school(client):
    text = _text(client)
    assert text.count(_REGIONAL) == 1
    for word in ("Andhra", "Tamil", "Kerala", "Bengal", "Braj", "northern", "southern", "western",
                 "Marwari", "Gujarat"):
        assert word.lower() not in text.lower(), word


def test_at_customs_are_exactly_two_described_as_customs(client):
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
    # Customs, not rules: no list of items, no reason, no hour, no region.
    words = _html.unescape(_squash(block)).lower()
    for word in ("fast", "offer", "daan", "donat", "charity", "water", "curd", "sattu", "umbrella",
                 "footwear", "fan", "lakshmi", "tulsi", "jewel", "silver", "invest", "begin", "wedding",
                 "wealth"):
        assert not re.search(rf"\b{word}\b", words), word


@pytest.mark.parametrize("where", ["template", "registry"])
def test_at_banned_phrases_are_absent(where, client):
    # Strip only the pinned sentences (one occurrence each in the template and the rendered article),
    # never loosen the regex: `parashur`, `hanuman`, `gold` and `diminish` occur nowhere else.
    template = _template_source()
    raw = _article_element(_page(client))
    assert template.count(_HANUMAN_SENTENCE) == 1 and raw.count(_HANUMAN_SENTENCE) == 1
    template_text = _html.unescape(_visible_template_text().replace(_HANUMAN_SENTENCE, ""))
    rendered = _html.unescape(_squash(raw.replace(_HANUMAN_SENTENCE, "")))
    for allowed in _TEXT_STRIPS:
        assert template_text.count(allowed) == 1, allowed
        assert rendered.count(allowed) == 1, allowed
    body = _strip_allowed(template_text) if where == "template" else _registry_text()
    rendered = _strip_allowed(rendered)
    assert not BANNED.search(body), BANNED.search(body).group(0)
    assert not BANNED_REASONS.search(body), BANNED_REASONS.search(body).group(0)
    assert not BANNED_CLAIMS.search(body), BANNED_CLAIMS.search(body).group(0)
    assert not BANNED.search(rendered), BANNED.search(rendered).group(0)
    assert not BANNED_REASONS.search(rendered), BANNED_REASONS.search(rendered).group(0)
    assert not BANNED_CLAIMS.search(rendered), BANNED_CLAIMS.search(rendered).group(0)
    # Positive controls: the patterns do scan real text. The month name and the festival name must not
    # trip them, and the words they would catch are absent because the page is clean, not because the
    # scan is empty.
    assert "Vaishakha" in rendered and "Akshaya Tritiya" in rendered
    assert "Tritiya" in _registry_text()
    assert not BANNED.search("Vaishakha Shukla Tritiya")
    assert not BANNED.search("Jayanti")
    assert BANNED.search("a muhurat for the puja") and BANNED_REASONS.search("the nakshatra of the day")
    assert BANNED.search("Krishna Pratipada") and BANNED.search("the Akshaya Patra")
    assert BANNED.search("Treta Yuga") and BANNED.search("abujha") and BANNED.search("pradosh")
    # The pinned split sentence WOULD trip the scan (on `parashur`, and only on it) if it were not
    # stripped first.
    assert BANNED.search(_SPLIT).group(0).lower() == "parashur"
    assert not BANNED.search(_SPLIT.replace("Parashurama", "X"))
    assert BANNED_CLAIMS.search("Tritiya is a Rikta tithi")
    assert "rikta" not in rendered.lower() and "rikta" not in body.lower()


def test_at_registry_sentences_the_auditor_ruled_out_are_not_reused():
    for banned in ("never to diminish", "abujha", "Panchak", "Sun's exaltation", "exaltation", "Aries",
                   "Puranas", "Parashurama's appearance", "Vyasa", "Mahabharata", "Akshaya Patra",
                   "Draupadi", "Sudama", "classical instruction", "commercial custom", "Daan is the",
                   "sattu", "umbrella", "Lakshmi-Narayana", "tulsi", "yellow flowers", "Banke Bihari",
                   "Braj", "griha pravesh", "wedding", "sunrise to madhyahna", "Treta Yuga", "Matangi",
                   "Tagore", "Sankarshana", "Vaishakha Snan"):
        # Visible text only: the repro comment names these terms to record that they were searched for.
        assert banned not in _visible_template_text()
        assert banned not in _registry_text()


def test_at_entry_stays_out_of_the_llm_path():
    a = _article()
    assert a.llm_summary == ""
    assert a.qa_status == "unaudited"


def test_at_seo_copy_is_inside_the_hard_gate():
    a = _article()
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    # The related slugs name real articles (the hub graph test would catch one that does not, but not
    # which entry it came from); the adjacent festival is the first.
    from astro_ai.learn_registry import get_article

    assert all(get_article(s) is not None for s in a.related)
    assert a.related[0] == "hanuman-jayanti-2027"


def test_at_faqs_state_the_registry_date_and_the_no_window_answer():
    faqs = _article().faqs
    assert _day(_at()) in faqs[0]["a"]
    assert faqs[1]["a"].startswith(_at().strftime("%A"))
    start, end = _tritiya_bounds()
    assert f"at about {_hhmm(start)} IST on {start:%A}" in faqs[1]["a"]
    assert f"at about {_hhmm(end)} IST on {end:%A}" in faqs[1]["a"]
    assert "computed here, not Drik Panchang's" in faqs[1]["a"]
    span = next(f["a"] for f in faqs if f["q"].startswith("Can one Tritiya touch two days"))
    assert "a tithi can span two civil days" in span and f"which is {_at():%A}" in span
    window = next(f["a"] for f in faqs if f["q"].startswith("Does this page give a time window"))
    assert window.startswith("No.")
    for f in faqs:
        both = f["q"] + " " + f["a"]
        assert "Parashurama" not in both
        assert not re.search(r"\b(7|8|10) May\b", both)
        assert "2026" not in both and "2028" not in both


def test_at_page_links_the_hub_the_panchang_and_hanuman_and_nothing_electional(client):
    html = _article_element(_page(client))
    for href in ("/festivals", "/panchang", "/learn/hanuman-jayanti-2027/", "/learn/vat-savitri-2027/"):
        assert f'href="{href}"' in html
    # The closing link is on dateless words, the same shape as Hanuman -> Ram.
    assert _HANUMAN_SENTENCE in _template_source()
    assert not re.search(r"\d", _HANUMAN_SENTENCE.replace("2027", "").replace("-", ""))
    # Not an electional or a graha page: no finder, no remedies, no Saturn or Mars page.
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {
        "/festivals", "/panchang", "/learn/hanuman-jayanti-2027/", "/learn/vat-savitri-2027/"}
    lowered = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "mars", "manglik", "abujha"):
        assert word not in lowered, word


def test_at_hanuman_page_links_to_this_one_on_words():
    src = (_TEMPLATES / "hanuman-jayanti-2027.html").read_text(encoding="utf-8")
    assert src.count(_INBOUND) == 1
    # The appended sentence must not disturb what the Hanuman page's own tests pin: no digit date.
    assert not re.search(r"\d{1,2} (April|May)", _INBOUND)


def test_at_page_links_vat_savitri_on_words():
    src = _template_source()
    assert src.count(_VAT_SENTENCE) == 1
    # Same paragraph, directly after the Hanuman sentence, so the closing callout reads in date order.
    assert f"{_HANUMAN_SENTENCE} {_VAT_SENTENCE}</p>" in src
    # Dateless: no digit but the year in the link text, and no digit date for a neighbouring fortnight.
    assert not re.search(r"\d", _VAT_SENTENCE.replace("2027", "").replace("-", ""))
    assert not re.search(r"\d{1,2} (May|June)", _VAT_SENTENCE)


def test_at_the_page_has_its_hero_on_disk_and_references_it(client):
    hero = _article().hero_image
    assert hero == f"/static/learn/{SLUG}/hero.svg"
    assert (_STATIC / hero.removeprefix("/static/")).is_file()
    assert hero in _page(client)


def test_at_the_festivals_card_links_here(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "akshaya-tritiya")
    assert learn_article_for(row).slug == SLUG
    # 12 days ahead, as the Ugadi, Ram and Hanuman card tests read it: inside the card's lead window.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _at() - timedelta(days=12))
    r = client.get("/festivals")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/" in r.text


def test_at_sitemap_lists_the_page_once_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200
    assert r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200
    assert f"/learn/{SLUG}/" in idx.text


def test_at_json_ld_blocks_parse_and_one_is_an_article(client):
    html = _page(client)
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
