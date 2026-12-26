"""#1749: /learn/ganga-dussehra-2027/ states one date, a source, a computed Dashami window in words, which
day the Dashami belongs to, two customs and nothing else.

The date is NOT retyped here: Ganga Dussehra is read from `festival_registry` (Drik Panchang, New Delhi)
and cross-checked against `lunar_dates`, `adhik_maas` and `chart._tithi_at`, so the registry row and the
ephemeris cannot drift apart. The weekdays are computed, never typed. The Dashami start and end are
bisected from `chart._tithi_at` (0-based Shukla index: 8 Navami, 9 Dashami, 10 Ekadashi).

NO CLOCK TIME IS PRINTED. Ours rounds to 02:45 / 02:13 and Drik prints 02:43 / 02:11, a two-minute gap on
each edge that would strain the "may differ" sentence the earlier pages rely on. So the page says "the
early hours of Sunday" and "just after 2 am on Monday", and this file pins those WORDS as inequalities
(00:00 <= start < 04:00 on the Sunday; 02:00 < end < 02:30 on the Monday), asserts that no `\\d:\\d\\d` is
on the page and that Drik's 02:43 and 02:11 are absent. Measured instants (astro-auditor, 2026-12-12,
/tmp/plan-ganga-dussehra-2027.md): start Sunday 02:44:33 IST, end Monday 02:12:37 IST, sunrises Saturday
05:22:34, Sunday 05:22:37, Monday 05:22:40, tithi at sunrise 8 / 9 / 10. The Dashami spans exactly one
sunrise (not kshaya, not viddha) and the midday reading agrees (8 / 9 / 10); the midday indices are pinned
here as DATA and are NOT printed (`midday` and `madhyahna` stay banned: madhyahna is not in the corpus).

Windows: at Sunday 00:00 the index is still 8, at Monday 00:00 it is already 9 (the Dashami is running)
and at Tuesday 00:00 it is 10, so the start predicate is `== 8` inside Sunday and the end predicate is
`== 9` inside Monday; the end is on the NEXT civil day, so its weekday is Monday, not the festival's.

Not printed, by design (plan section 2): 2026, 2028 and the adhika month (25 May 2026 sits inside 2026's
own Adhik Jyeshtha per `adhik_maas`, so "adhika is why" cannot be stated); Hasta, Wednesday, 'ten yogas',
'ten sins', any 'most auspicious', remedy or per-person effect, Bihar/Bengal naming, 'hottest stretch'.
`intercalary_months(2027) == ()` is pinned as DATA only. The registry row's own copy (significance,
observance) is unsourced custom, still feeds the daily email and the rashifal prompt, belongs to #1764 and
is NOT reused here.

The corpus holds no source for the festival: bhagirath, arghya, sattu, nirjala, ganga saptami, madhyahna,
descent and `dussehra` as the festival have 0 hits in knowledge/*.md. `data/` was ABSENT on the audit
runner and on this one, so every absence is against knowledge/*.md only, not against the seven books.

Naming: the page always writes the exact name "Ganga Dussehra", never a bare "Dussehra" (the date gate
`verify_learn_article_dates.py` maps the phrase `dussehra` to the autumn festival's date); the count of the
exact name in the body is pinned and every other `dussehra`, `dashahara` and `dasahara` is banned.

Date source (Drik Panchang, New Delhi, IST): Ganga Dussehra, Sunday 13 June 2027, printed against
'Jyeshtha, Shukla Dashami'; Nirjala Ekadashi the Monday after; read 2026-12-12 by the astro-auditor from
WebFetch summaries (no URL was handed over, so none is recorded here). Ganga Saptami (Vaishakha Shukla
Saptami, 2027-05-12 by `lunar_dates`, Drik agrees) is a different observance 32 days earlier, named in one
dateless sentence only. Corpus: Rao Table 3 (knowledge/vedic_reference.md L2123-2147), paksha (L2118-2121),
the 12 degree definition (L2106-2112), the sunrise rule (section 29.6, L2374-2389), amanta against
purnimanta (L2406-2419).
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

SLUG = "ganga-dussehra-2027"
NAME = "Ganga Dussehra"
SOURCE = "Drik Panchang, New Delhi"
# The Ugadi ruling's regexes and the Ram Navami additions, copied verbatim
# (tests/test_vat_savitri_2027_claims.py), with ONE narrowing and no deletion: `krishna` no longer matches
# the paksha and tithi name "Krishna Paksha" / "Krishna Amavasya". This page names neither, so nothing here
# depends on the narrowing; it is carried so the pattern stays identical to the Vat test's.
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
AT_EXTRA = (
    r"|lakshmi|narayan|ganesha|mahabharata|draupadi|vyasa|sudama|treta|matangi|tagore|sattu|banke|bihari"
    r"|patra|purvahna|madhyahna|pradosh|prosper|wealth|fortune|invest|never diminish|inexhaust"
    r"|imperishable|eternal|diminish|parashur|hanuman|daan|charity|gold|jewel|silver|midday|forenoon"
    r"|akshaya"
)
# Slice 8's additions, kept whole. `savitri` is stripped only from the one pinned outbound sentence (it
# carries an anchor tag, so it is cut from the RAW html); `nirjala` only from the one pinned Nirjala
# sentence; `fast\b`, `daan`, `charity`, `midday`, `forenoon` stay banned and the copy avoids them.
VS_EXTRA = (
    r"|satyavan|yama\b|banyan|nirjala|chana|cotton|thread|sindoor|katha|108|circumambul|odd number"
    r"|husband|wife|married|long life|prosper|widow|pativrata|boon|argu|darsha|anvadhan|shivaratri"
    r"|karthigai|darshana|kabir|batuka|vaivaswata|kshaya|vriddhi|viddha|aparahna|parana|savitri"
    r"|fast\b|midday|forenoon|daan|charity|chaturdashi"
)
# The astro-auditor's additions for this page (plan section 1, MUST NOT say). `\bten\b` does not trip
# `tenth` (a control below pins that); `planet` is NOT here, it is in BANNED_REASONS and trips the pinned
# gloss, which is stripped. `saptami` is stripped only inside the pinned Saptami sentence; the exact name
# "Ganga Dussehra" is stripped by count, so a bare `dussehra`, `dashahara` or `dasahara` trips.
GD_EXTRA = (
    r"|hasta|wednesday|ten yogas|\bten\b|\bsins?\b|bihar|bengal|hottest|summer|\bheat\b|monsoon"
    r"|bhagirath|descen|shiva|jata|ancestor|ashes|sagar|tapas|himalay|haridwar|varanasi|kashi|prayag"
    r"|rishikesh|arghya|\blamp|diya|aarti|sherbet|hand fan|real descent|saptami"
    r"|dussehra|dashahara|dasahara|dasara"
)
BANNED = re.compile(_BANNED_UGADI + _BANNED_RAM + HJ_EXTRA + AT_EXTRA + VS_EXTRA + GD_EXTRA, re.IGNORECASE)
BANNED_REASONS = re.compile(
    r"nakshatra|planet|saturn|jupiter|rahu|ketu|venus|\bmars\b|vivah|wedding|marriage|sun in|meena|pisces|mesha|aries",
    re.IGNORECASE,
)
BANNED_CLAIMS = re.compile(
    r"new year|year begins|start of the year|vyapini|best time|good time|rikta|auspicious", re.IGNORECASE
)
_TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates" / "learn"
_STATIC = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "static"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_STANDING = ("These are customs, described as they are kept, and this page makes no claim about "
             "what any of them achieves.")
_CUSTOMS = ("A bath is taken in a river.", "Things are given away.")
_GLOSS = ("Dashami is the tenth tithi of the fortnight. By tradition the name Ganga Dussehra is tied to "
          "that tenth tithi; the word dasha in it is not a planetary period.")
_NIRJALA = "Drik Panchang for New Delhi lists Nirjala Ekadashi on the Monday after."
_SAPTAMI = ("Drik Panchang for New Delhi also lists a Ganga Saptami, a different observance, on the "
            "Saptami of Vaishakha’s bright fortnight, about a month earlier. This page gives the Dashami "
            "date only.")
_REGIONAL = ("If your family or region keeps the day on another date, follow your own panchang; "
             "this page gives the New Delhi date Drik prints.")
_VAT_SENTENCE = ('For the new moon of the previous waning fortnight, read '
                 '<a href="/learn/vat-savitri-2027/">Vat Savitri Vrat 2027</a>.')
# Slice 10's inbound sentence, dateless and digit-free except the page's own year; it does not repeat the
# word "Nirjala" (pinned once above), and the Ekadashi it points at is named only by its page title.
_DE_SENTENCE = ('For the Ekadashi of the Ashadha bright fortnight, about a month later, read '
                '<a href="/learn/devshayani-ekadashi-2027/">Devshayani Ekadashi 2027</a>.')
# Pinned count of the exact festival name in the body: the callout, the first paragraph under the first
# heading and the gloss. The rendered <article> carries the same three (the registry title and FAQ render
# outside it, into the JSON-LD), so a stray fourth mention in the body turns the test red.
_NAME_IN_BODY = 3


def _gd_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "ganga-dussehra").dates[2027]


def _gd() -> date:
    return date.fromisoformat(_gd_iso())


def _day(d: date) -> str:
    """'Sunday, 13 June 2027' from a date, with no zero-padded day."""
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


def _midnight(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, tzinfo=_IST)


def _gd_bounds() -> tuple[datetime, datetime]:
    """(start, end) of the Shukla Dashami that holds the festival day, in IST, by bisection on
    chart._tithi_at (index 8 -> 9 at the start, 9 -> 10 at the end), to under a second.

    The start is inside the FESTIVAL day (Sunday 00:00 .. Monday 00:00, predicate `== 8`) and the end is
    inside the NEXT civil day (Monday 00:00 .. Tuesday 00:00, predicate `== 9`: at Monday 00:00 the Dashami
    is already running). Both brackets are asserted before bisecting."""

    def edge(lo: datetime, hi: datetime, below: int) -> datetime:
        # _tithi_idx(lo) == below and the index at hi is the next one; narrow to a second.
        while (hi - lo).total_seconds() > 1:
            mid = lo + (hi - lo) / 2
            lo, hi = (mid, hi) if _tithi_idx(mid) == below else (lo, mid)
        return hi

    sun0 = _midnight(_gd())
    mon0 = sun0 + timedelta(days=1)
    tue0 = mon0 + timedelta(days=1)
    assert _tithi_idx(sun0) == 8 and _tithi_idx(mon0) == 9 and _tithi_idx(tue0) == 10
    return edge(sun0, mon0, 8), edge(mon0, tue0, 9)


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def _text_strips() -> tuple[str, ...]:
    return (_STANDING, *_CUSTOMS, _GLOSS, _NIRJALA, _SAPTAMI, _REGIONAL)


def _strip_allowed(text: str) -> str:
    """Remove the pinned sentences (standing, two customs, gloss, Nirjala, Saptami, regional) so the banned
    scan sees only what is left; every one is asserted to occur exactly once elsewhere."""
    for allowed in _text_strips():
        text = text.replace(allowed, "")
    return text


def test_gd_registry_row_is_13_june_2027_and_the_ephemeris_agrees():
    from astro_ai import adhik_maas
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.lunar_dates import shukla_tithi_date

    row = next(f for f in FESTIVALS if f.slug == "ganga-dussehra")
    assert _gd_iso() == "2027-06-13"
    assert row.rule == "Jyeshtha Shukla Dashami"
    # The lunar calendar and the registry agree on the day, by both reckonings (data only: the page names
    # neither).
    assert shukla_tithi_date(2027, "Jyeshtha", 10) == _gd()
    assert shukla_tithi_date(2027, "Jyeshtha", 10, "madhyahna") == _gd()
    # No Adhik month in 2027, so Jyeshtha is the nija month under both naming rules. DATA only: 2026 is not
    # printed (25 May 2026 sits inside 2026's own Adhik Jyeshtha, so the page says nothing about it).
    assert adhik_maas.intercalary_months(2027) == ()
    start, end = _gd_bounds()
    assert start.date() == _gd()
    assert end.date() == _gd() + timedelta(days=1)


def test_gd_weekdays_are_computed_from_the_registry_date_not_typed():
    assert _gd().strftime("%A") == "Sunday"
    assert (_gd() - timedelta(days=1)).strftime("%A") == "Saturday"
    assert (_gd() + timedelta(days=1)).strftime("%A") == "Monday"


def test_gd_the_dashami_day_table_is_the_ephemeris():
    # Tithi at each sunrise (the sourced rule: the day a tithi belongs to is the day it is running at
    # sunrise): Saturday 8 (Navami), Sunday 9 (Dashami), Monday 10 (Ekadashi).
    sat, sun, mon = _gd() - timedelta(days=1), _gd(), _gd() + timedelta(days=1)
    assert [_tithi_idx(_sun(d)[0]) for d in (sat, sun, mon)] == [8, 9, 10]
    assert _tithi_idx(_sun(sat)[0]) != 9 and _tithi_idx(_sun(mon)[0]) != 9
    # The midday reading agrees (DATA only: `midday` and `madhyahna` are banned from the page).
    noon = [_tithi_idx(datetime(d.year, d.month, d.day, 12, tzinfo=_IST)) for d in (sat, sun, mon)]
    assert noon == [8, 9, 10]
    # Midnights: the Dashami is NOT running at Sunday 00:00 and already is at Monday 00:00.
    assert [_tithi_idx(_midnight(d)) for d in (sun, mon, mon + timedelta(days=1))] == [8, 9, 10]
    # The inequalities the sunrise rule needs: it began after Saturday's sunrise, is running at Sunday's,
    # and ended before Monday's.
    start, end = _gd_bounds()
    assert start > _sun(sat)[0]
    assert start < _sun(sun)[0] < end
    assert end < _sun(mon)[0]


def test_gd_the_window_words_on_the_page_are_the_ephemeris(client):
    start, end = _gd_bounds()
    text = _text(client)
    # "the early hours of Sunday": 00:00 <= start < 04:00 on the festival day. "just after 2 am on Monday":
    # 02:00 < end < 02:30 on the next day. The WORDS are pinned by the inequalities; no number is printed.
    assert start.date() == _gd() and end.date() == _gd() + timedelta(days=1)
    assert _midnight(_gd()) <= start < _midnight(_gd()) + timedelta(hours=4)
    day1 = _midnight(_gd() + timedelta(days=1))
    assert day1 + timedelta(hours=2) < end < day1 + timedelta(hours=2, minutes=30)
    assert (f"reads the Dashami as beginning in the early hours of {start:%A} and ending just after 2 am "
            f"on {end:%A}.") in text
    assert start.strftime("%A") == "Sunday" and end.strftime("%A") == "Monday"
    assert "computed here, not Drik" in text
    assert "another almanac may differ by a few minutes" in text
    assert "a minute or two" not in text
    # No clock time of any kind: not ours, not Drik's (02:43 and 02:11), not a sunrise, sunset or range.
    assert not re.findall(r"\b\d{1,2}[:.]\d{2}\b", text)
    assert "02:43" not in text and "02:11" not in text and "02:4" not in text and "02:1" not in text
    assert text.count(" 2 am") == 1
    assert len(re.findall(r"\b\d{1,2}\s*(?:am|pm)\b", text, re.IGNORECASE)) == 1
    # (`sunset` itself is in the shared "Sunrise in YOUR city" tip, so only a sunset STATEMENT is banned.)
    for word in ("sunrise at", "sunset at", "sunset is", "sunrise is at", "madhyahna", "midday", "midpoint", "purvahna",
                 "pradosh", "sunday night", "late sunday", "tonight"):
        assert word not in text.lower(), word


def test_gd_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    d = f"{_day(_gd())} (Drik Panchang, New Delhi)"
    assert SOURCE in text
    # The date is stated in two places (the callout and under the first heading); each is pinned on its own,
    # on a line with the WHOLE name "Ganga Dussehra": the date gate attributes a date only to a registry phrase.
    assert text.count(d) == 2
    assert f"{NAME} 2027 is on {d}" in text
    assert f"{NAME} is on {d}" in text
    sat, sun, mon = _gd() - timedelta(days=1), _gd(), _gd() + timedelta(days=1)
    # The tithi at each morning's sunrise, pinned whole: the bare names also occur elsewhere on the page.
    assert (f"the tithi at {sat:%A}’s sunrise is Navami, at {sun:%A}’s sunrise it is Dashami, and at "
            f"{mon:%A}’s sunrise it is Ekadashi") in text
    for phrase in ("the Dashami of Jyeshtha’s bright fortnight", "Jyeshtha, Shukla Dashami", "amanta",
                   "purnimanta", "running at sunrise", "changes by exactly 12 degrees",
                   "a tithi can span two civil days", "The sunrise rule explained below gives the same Sunday",
                   f"{sun:%A} is the only day on which it is running at sunrise",
                   "So the Dashami had begun before Sunday’s sunrise, was running at it, and had ended "
                   "before Monday’s"):
        assert phrase in text, phrase
    # learn_article_base.html wraps the body in <article class="... speakable-body ...">, not a div.
    assert re.search(r'<article[^>]*speakable-body', html)


def test_gd_the_page_gives_no_window_and_no_rule_beyond_the_sunrise_rule(client):
    text = _text(client)
    assert "It gives no time window for any rite" in text
    assert "It does not give a time window for any rite" in text
    assert "it does not say what the day is good for" in text
    assert f"{_gd():%A} is the only day on which it is running at sunrise" in text
    assert not BANNED_CLAIMS.search(text), BANNED_CLAIMS.search(text).group(0)
    assert "the rule is" not in text.lower()
    assert not re.search(r"abhijit|rahu|muhurat|abujha|madhyahna|viddha|kshaya|vriddhi", text, re.IGNORECASE)


def test_gd_only_the_festival_date_and_only_2027_is_printed(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    # A digit date for the neighbours (Nirjala Ekadashi, Ganga Saptami) would fail the date-attribution gate
    # (strict article) and read as a second festival date; an ordinal would evade it on purpose.
    for body in (text, template, _registry_text()):
        for stray in (r"\b12 June", r"\b14 June", r"\b12 May", r"\b25 May", r"\b3 June", r"\b2 June",
                      r"\b15 June", "2026", "2028"):
            assert not re.search(stray, body), stray
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body)
        assert set(re.findall(r"\b(\d{1,2}) (?:May|June|July)\b", body)) == {str(_gd().day)}
        assert set(re.findall(r"\b\d{1,2} (May|June|July)\b", body)) == {"June"}
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2027"}
    # Hasta, Wednesday, the Moon and any nakshatra are not on the page or in the registry entry.
    for body in (text, template, _registry_text()):
        assert not re.search(r"hasta|wednesday|nakshatra|\bmoon in\b", body, re.IGNORECASE)


def test_gd_the_convention_sentence_is_the_shukla_one_and_not_the_vat_one(client):
    text = _text(client)
    for phrase in ("This site’s calendar follows the amanta month, which opens at the new moon.",
                   "in which a month ends with the end of the waxing fortnight",
                   "On this site’s reading of the two month-end conventions, the waxing fortnight carries the same month name under both counts, so Jyeshtha Shukla "
                   "Dashami is the same day under either; this page follows the amanta count."):
        assert phrase in text, phrase
    # The Vat sentence is for a Krishna fortnight and is FALSE here; none of its forms may appear.
    for vat_form in ("name differs", "differs under", "Vaishakha there", "this waning fortnight", "belongs to Jyeshtha",
                     "prints it as Vaishakha"):
        assert vat_form not in text, vat_form
        assert vat_form not in _registry_text(), vat_form
    assert "last day" not in text.lower()
    # "Vaishakha" appears only inside the pinned Saptami sentence.
    assert text.replace(_SAPTAMI, "").count("Vaishakha") == 0


def test_gd_the_gloss_appears_once_says_dasha_is_not_a_planetary_period_and_is_not_a_promise(client):
    text = _text(client)
    assert text.count(_GLOSS) == 1
    assert _html.unescape(_visible_template_text()).count(_GLOSS) == 1
    assert "not a planetary period" in _GLOSS
    # `planet` is on the page exactly there; `ten` and `tenth` are the gloss and the paragraph under
    # "How the date is reckoned", nothing else, and neither is a count of anything.
    assert text.lower().count("planet") == 1
    assert text.lower().count("tenth") == 3
    assert not re.search(r"\bten\b", text.lower())
    assert "planet" not in _registry_text().lower()
    # Positive control: the unstripped gloss trips `planet` (BANNED_REASONS) and nothing in the main list
    # once the exact name is removed, so stripping it hides exactly one word.
    assert BANNED_REASONS.search(_GLOSS).group(0).lower() == "planet"
    assert not BANNED.search(_GLOSS.replace(NAME, "")), BANNED.search(_GLOSS.replace(NAME, ""))
    assert not BANNED_CLAIMS.search(_GLOSS)
    # No promise, no count, no sin, no yoga in the neighbourhood of the gloss.
    for word in ("sin", "yoga", "destroy", "remove", "wash", "merit", "ten of", "purif"):
        assert word not in _GLOSS.lower(), word


def test_gd_the_nirjala_sentence_appears_once_dateless_and_carries_nothing_with_it(client):
    text = _text(client)
    assert _gd().strftime("%A") == "Sunday" and (_gd() + timedelta(days=1)).strftime("%A") == "Monday"
    assert _NIRJALA == "Drik Panchang for New Delhi lists Nirjala Ekadashi on the Monday after."
    assert text.count(_NIRJALA) == 1
    assert _html.unescape(_visible_template_text()).count(_NIRJALA) == 1
    # Named once on the page, inside that sentence, and nowhere in the registry entry.
    assert text.lower().count("nirjala") == 1
    assert _html.unescape(_visible_template_text()).lower().count("nirjala") == 1
    assert "nirjala" not in _registry_text().lower()
    # Dateless, no reason, no fast, no water, no rule.
    assert not re.search(r"\d", _NIRJALA)
    for word in ("fast", "water", "because", "which is why", "rule", "bhima", "pandava", "waterless"):
        assert word not in _NIRJALA.lower(), word
    # Positive control: unstripped, it trips `nirjala` and only that.
    assert BANNED.search(_NIRJALA).group(0).lower() == "nirjala"
    assert not BANNED.search(_NIRJALA.replace("Nirjala", "X"))


def test_gd_the_ganga_saptami_pair_appears_once_dateless_and_is_never_the_real_descent_day(client):
    from astro_ai.lunar_dates import shukla_tithi_date

    text = _text(client)
    assert text.count(_SAPTAMI) == 1
    assert _html.unescape(_visible_template_text()).count(_SAPTAMI) == 1
    assert text.lower().count("saptami") == 2 and text.lower().count("ganga saptami") == 1
    assert "saptami" not in _registry_text().lower()
    assert not re.search(r"\d", _SAPTAMI)
    # "about a month earlier" is true: the Saptami of Vaishakha's bright fortnight is 28 to 35 days before
    # the Dashami of Jyeshtha's, derived here rather than typed (the page prints no digit date for it).
    saptami = shukla_tithi_date(2027, "Vaishakha", 7)
    assert saptami is not None and 28 <= (_gd() - saptami).days <= 35
    for word in ("real", "descent", "origin", "descend", "came down", "first", "true"):
        assert word not in _SAPTAMI.lower(), word
    assert BANNED.search(_SAPTAMI)
    assert not BANNED.search(_SAPTAMI.replace("Saptami", "X").replace(NAME, "").replace("Ganga X", "Ganga"))


def test_gd_the_exact_name_is_used_and_no_other_dussehra_form_is(client):
    text = _text(client)
    template = _html.unescape(_visible_template_text())
    # The date gate maps a bare `dussehra` to the autumn festival's date; the exact name is the longest
    # match for this festival's slug. Count the exact name, then show nothing else is left.
    assert text.count(NAME) == _NAME_IN_BODY
    assert template.count(NAME) == _NAME_IN_BODY
    for body in (text, template, _registry_text()):
        rest = body.replace(NAME, "")
        assert not re.search(r"dussehra|dashahara|dasahara|dasara|vijayadashami|vijaya dashami", rest, re.IGNORECASE)
        assert "autumn" not in rest.lower()
    assert SLUG.startswith("ganga-dussehra-")


def test_gd_the_regional_sentence_is_conditional_and_asserts_no_date_region_or_school(client):
    text = _text(client)
    assert text.count(_REGIONAL) == 1
    for word in ("Andhra", "Tamil", "Kerala", "Bengal", "Bihar", "Braj", "northern", "southern", "western",
                 "Gujarat", "Maharashtra", "south", "north", "Varanasi", "Haridwar"):
        assert word.lower() not in text.lower(), word


def test_gd_customs_are_exactly_two_described_as_customs(client):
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
    # Customs, not rules: no reason, no number, no item, no actor, no hour, no region, no object of a gift.
    words = _html.unescape(_squash(block)).lower()
    for word in ("ten", "arghya", "lamp", "lamps", "diya", "sattu", "sherbet", "fan", "fans", "water", "fruit",
                 "grain", "sesame", "umbrella", "footwear", "ganga", "ganges", "dawn", "midday", "noon",
                 "daan", "charity", "donate", "offer", "offered", "float", "pot", "pots", "sin", "sins",
                 "purify", "wash", "ancestor", "ancestors", "everyone", "must", "should", "times"):
        assert not re.search(rf"\b{word}\b", words), word


def test_gd_banned_phrases_are_absent(client):
    _check_banned("template", client)


def test_gd_banned_phrases_are_absent_in_the_registry_entry(client):
    _check_banned("registry", client)


def _check_banned(where, client):
    # Strip only the pinned sentences (one occurrence each in the template and the rendered article), the
    # exact festival name and the one outbound sentence, never loosen the regex.
    template = _template_source()
    raw = _article_element(_page(client))
    assert template.count(_VAT_SENTENCE) == 1 and raw.count(_VAT_SENTENCE) == 1
    template_text = _html.unescape(_visible_template_text().replace(_VAT_SENTENCE, ""))
    rendered = _html.unescape(_squash(raw.replace(_VAT_SENTENCE, "")))
    for allowed in _text_strips():
        assert template_text.count(allowed) == 1, allowed
        assert rendered.count(allowed) == 1, allowed
    # The exact name is stripped by count, so a stray extra mention cannot hide behind the strip.
    assert template_text.count(NAME) == _NAME_IN_BODY
    assert rendered.count(NAME) == _NAME_IN_BODY
    template_scan = _strip_allowed(template_text).replace(NAME, "")
    rendered_scan = _strip_allowed(rendered).replace(NAME, "")
    registry_scan = _registry_text().replace(NAME, "")
    body = template_scan if where == "template" else registry_scan
    for scanned in (body, rendered_scan):
        assert not BANNED.search(scanned), BANNED.search(scanned).group(0)
        assert not BANNED_REASONS.search(scanned), BANNED_REASONS.search(scanned).group(0)
        assert not BANNED_CLAIMS.search(scanned), BANNED_CLAIMS.search(scanned).group(0)
    # Positive controls: the patterns do scan real text. The month, paksha and tithi names that ARE on the
    # page must not trip them, and the words they would catch are absent because the page is clean, not
    # because the scan is empty.
    for survivor in ("Jyeshtha", "Dashami", "Ekadashi", "Navami"):
        assert survivor in rendered_scan, survivor
        assert not BANNED.search(survivor), survivor
    assert not BANNED.search("Shukla Dashami") and not BANNED.search("the tenth tithi")
    assert BANNED.search("ten lamps") and BANNED.search("ten of things") and BANNED.search("a Bengal custom")
    assert BANNED.search("Ganga Saptami") and BANNED.search("Dussehra") and BANNED.search("the hottest stretch")
    assert BANNED.search("Savitri") and BANNED.search("the Nirjala fast") and BANNED.search("ten sins destroyed")
    assert BANNED.search("a muhurat for the puja") and BANNED.search("madhyahna") and BANNED.search("Hasta")
    assert BANNED.search("Bhagiratha") and BANNED.search("the descent of Ganga") and BANNED.search("arghya")
    assert BANNED_REASONS.search("the nakshatra of the day") and BANNED_CLAIMS.search("the most auspicious day")
    assert BANNED.search("Krishna Pratipada") and BANNED.search("abujha") and BANNED.search("a fast is kept")
    assert "arghya" not in rendered_scan.lower() and "hottest" not in body.lower()


def test_gd_registry_sentences_the_auditor_ruled_out_are_not_reused():
    # The registry row's own copy (tracked in #1764) is UNSOURCED and is not reused here.
    for banned in ("ten of things", "Give away ten", "hottest stretch", "hand fans", "Shiva's hair",
                   "Shiva’s hair", "ancestors' ashes", "ancestors’ ashes", "this is not the autumn",
                   "madhyahna, Dashami prevailing", "share a word and nothing else", "Bhagiratha",
                   "Ten is the number", "Giving is the day's custom", "float a lamp", "sherbet", "sattu"):
        # Visible text only: the repro comment names these terms to record that they were searched for.
        assert banned.lower() not in _html.unescape(_visible_template_text()).lower(), banned
        assert banned.lower() not in _registry_text().lower(), banned


def test_gd_entry_stays_out_of_the_llm_path():
    a = _article()
    assert a.llm_summary == ""
    assert a.qa_status == "unaudited"
    # `topic_summaries_for_chart` skips an article whose `llm_summary` is empty, so the slug never reaches a
    # natal prompt. Pin that guard, so the empty string above is what keeps this page out of it.
    from astro_ai import chart

    src = Path(chart.__file__).read_text(encoding="utf-8")
    assert 'getattr(art, "llm_summary", "")' in src


def test_gd_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
    from astro_ai import llm, storage

    def boom(*a, **k):
        raise AssertionError("the static page must not call an LLM or storage")

    for mod, names in ((storage, ("get", "put", "get_json", "put_json", "update_json", "delete", "_client")),
                       (llm, ("generate_reading", "generate_outlook_reading", "generate_ask_answer",
                              "generate_dasha_deep_dive", "generate_rashifal_for_rashi"))):
        for name in names:
            assert hasattr(mod, name), name
            monkeypatch.setattr(mod, name, boom)
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    assert "Ganga Dussehra 2027" in r.text


def test_gd_seo_copy_is_inside_the_hard_gate():
    a = _article()
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    # The related slugs name real articles; the adjacent festival is the first.
    from astro_ai.learn_registry import get_article

    assert all(get_article(s) is not None for s in a.related)
    assert a.related[0] == "vat-savitri-2027"
    assert "13 June" in a.seo_title and "13 June" in a.seo_description


def test_gd_faqs_state_the_registry_date_and_the_no_window_answer():
    faqs = _article().faqs
    assert _day(_gd()) in faqs[0]["a"]
    assert "Drik Panchang for New Delhi" in faqs[0]["a"] and "Jyeshtha, Shukla Dashami" in faqs[0]["a"]
    assert faqs[1]["a"].startswith(_gd().strftime("%A") + ".")
    start, end = _gd_bounds()
    assert f"begins in the early hours of {start:%A} and ends just after 2 am on {end:%A}" in faqs[1]["a"]
    assert "computed here, not Drik Panchang's" in faqs[1]["a"]
    assert f"running at {_gd():%A}'s sunrise, and at neither {_gd() - timedelta(days=1):%A}'s nor " \
           f"{_gd() + timedelta(days=1):%A}'s" in faqs[1]["a"]
    span = next(f["a"] for f in faqs if f["q"].startswith("Can one Dashami touch two days"))
    assert "a tithi can span two civil days" in span and f"which is {_gd():%A}" in span
    window = next(f["a"] for f in faqs if f["q"].startswith("Does this page give a time window"))
    assert window.startswith("No.")
    for f in faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"nirjala|saptami|navami|ekadashi", both, re.IGNORECASE)
        assert not re.search(r"\b(12|14|2|3|15) June\b|\b12 May\b|\b25 May\b", both)
        assert not re.search(r"\d{1,2}:\d{2}", both)
        assert "2026" not in both and "2028" not in both
        assert not re.search(r"Dussehra", both.replace(NAME, ""))


def test_gd_page_links_the_hub_the_panchang_and_vat_and_nothing_electional(client):
    html = _article_element(_page(client))
    for href in ("/festivals", "/panchang", "/learn/vat-savitri-2027/", "/learn/devshayani-ekadashi-2027/"):
        assert f'href="{href}"' in html
    # The outbound links are on dateless words, each pinned once in the source.
    assert _template_source().count(_VAT_SENTENCE) == 1
    assert not re.search(r"\d", _VAT_SENTENCE.replace("2027", "").replace("-", ""))
    assert _template_source().count(_DE_SENTENCE) == 1
    assert not re.search(r"\d", _DE_SENTENCE.replace("2027", "").replace("-", ""))
    assert "nirjala" not in _DE_SENTENCE.lower()
    # Not an electional or a graha page: no finder, no remedies, no Saturn or Mars page.
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {
        "/festivals", "/panchang", "/learn/vat-savitri-2027/", "/learn/devshayani-ekadashi-2027/"}
    lowered = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "mars", "manglik", "abujha"):
        assert word not in lowered, word


def test_gd_vat_page_links_to_this_one_on_words():
    src = (_TEMPLATES / "vat-savitri-2027.html").read_text(encoding="utf-8")
    sentence = ('For the tenth tithi of the next bright fortnight, read '
                '<a href="/learn/ganga-dussehra-2027/">Ganga Dussehra 2027</a>.')
    assert src.count(sentence) == 1
    assert not re.search(r"\d{1,2} June", sentence)


def test_gd_registry_copy_is_not_reused_by_the_festival_registry_pin():
    # This slice does not edit festival_registry.py (#1764 owns its copy); the row is only READ. Pin that the
    # row's unsourced copy is still the thing the page avoids, so a silent edit there is a deliberate one.
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "ganga-dussehra")
    page = _html.unescape(_visible_template_text()).lower() + " " + _registry_text().lower()
    for field in (row.significance, row.observance):
        for sentence in re.split(r"(?<=[.;])\s+", field):
            assert sentence.lower().strip() and sentence.lower().strip() not in page, sentence


def test_gd_the_page_has_its_hero_on_disk_and_references_it(client):
    hero = _article().hero_image
    assert hero == f"/static/learn/{SLUG}/hero.svg"
    path = _STATIC / hero.removeprefix("/static/")
    assert path.is_file()
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert hero in _page(client)


def test_gd_the_festivals_card_links_here(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "ganga-dussehra")
    assert learn_article_for(row).slug == SLUG
    # The autumn festival has its own slug and must not be linked to this page.
    autumn = next(f for f in FESTIVALS if f.slug == "dussehra")
    assert learn_article_for(autumn) is None or learn_article_for(autumn).slug != SLUG
    # 12 days ahead, as the earlier slices' card tests read it: inside the card's lead window.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _gd() - timedelta(days=12))
    r = client.get("/festivals")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/" in r.text


def test_gd_sitemap_lists_the_page_once_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200
    assert r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200
    assert f"/learn/{SLUG}/" in idx.text


def test_gd_json_ld_blocks_parse_and_one_is_an_article(client):
    html = _page(client)
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
