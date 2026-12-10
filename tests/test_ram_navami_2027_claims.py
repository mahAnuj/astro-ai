"""#1749: /learn/ram-navami-2027/ states one date, a source, a computed Navami window, which day the
Navami belongs to, and nothing else.

The date is NOT retyped here: Ram Navami is read from `festival_registry` (Drik Panchang, New Delhi)
and cross-checked against `lunar_dates` and `chart._tithi_at`, so the registry row and the ephemeris
cannot drift apart. The weekday is computed, never typed. The Navami start and end are bisected from
`chart._tithi_at` (0-based index: 7 Ashtami, 8 Shukla Navami, 9 Dashami) and ROUNDED to the nearest
minute. Of the four clock times the page prints, only the MIDPOINT of Thursday's daylight needs the
rounding: 12:21:32 prints as 12:22 (truncating would print 12:21); the Navami start (15:24:17), the
end (13:21:24) and the sunrise (05:56:06) print the same either way, so this file does not assert a
need for rounding on them.

The corpus holds no source for the festival itself (ram navami, ramayan, valmiki, ramcharit, madhyahna,
smarta, panakam, sundarkand, ayodhya and navratri are all 0 hits in knowledge/*.md; the auditor's runner
had no data/, so every absence is against knowledge/*.md only). So any time window for any rite, any
rule beyond the sunrise rule, any Smarta / Vaishnava / ISKCON claim, any scripture content, any fasting
rule and every divine or moral claim are banned from the page and its registry entry; template and
registry text are scanned separately. `muhurat` appears nowhere on the page, not even in a denial, and
Rikta is not mentioned (auditor ruling, /tmp/audit-1749-ram-navami.md sections 3 to 5).

Date source (Drik Panchang, New Delhi (NCT), IST): Rama Navami, Thursday 15 April 2027, printed against
'Chaitra, Shukla Navami'. Read 2026-12-10 (astro-auditor) at
https://www.drikpanchang.com/calendars/hindu/hinducalendar.html?geoname-id=1261481&month=4&year=2027,
the year view ...?geoname-id=1261481&year=2027 and the day page for 15/04/2027. The Drik strings in the
audit are WebFetch summaries, not raw HTML. Drik prints ONE unqualified Rama Navami entry for 2027 but a
Smarta and an ISKCON entry for 2026 and for 2028; that is why the page carries one 2027-only sentence
saying Drik prints one date and asserts no tradition. Drik's day page printed 'Navami upto 01:20 PM' and
'Madhyahna 12:21 PM'; the 12:21 PM is this repo's 12:21:32 truncated, but the 01:20 PM is NOT the 13:21:24
truncated (that would read 01:21 PM): Drik's end time is earlier than ours, and Drik end times run about
a minute early (Correction 2026-12-10, found in the Hanuman Jayanti slice), so neither is printed. Corpus: Rao Table 3 (knowledge/vedic_reference.md L2123-2147), the 12 degree
definition (L2106-2112), the sunrise rule (section 29.6, L2374-2389), amanta against purnimanta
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

SLUG = "ram-navami-2027"
SOURCE = "Drik Panchang, New Delhi"
# The Ugadi ruling's regexes, copied verbatim (tests/test_ugadi_gudi_padwa_2027_claims.py), then the Ram
# Navami auditor's additions (/tmp/audit-1749-ram-navami.md section 4), copied verbatim as RAM_EXTRA.
# `phala(?!g)` so that "Phalguna" is not a hit; `shubh(?!\s*bhagya)` so that the site name in the chrome
# is not either.
_BANNED_UGADI = (
    r"punya|auspicious|remed|phala(?!g)|classical|puran|abujha|harvest|spring|winter|krishna|braj"
    r"|radha|good over evil|prescribed|bhadra|vishti|punchha|pradosh|shubh(?!\s*bhagya)"
    r"|traditionally|favourable"
    r"|brahma|creation|creator|cheti|navreh|jhulelal|sindhi|kashmir"
    r"|samvat|samvatsara|vikram|shaka|raudra|plavanga|2084|1949"
    r"|diwali|govardhan|muhurat|muhurta|new beginning|fresh start|holding back"
)
RAM_EXTRA = (
    r"|valmiki|ramayan|ramcharit|tulsi|dasharath|dasaratha|kaushalya|ravan|\bsita\b|lakshman"
    r"|punarvasu|karka|\bcancer\b|lagna|exalt"
    r"|avatar|incarnat|vishnu|dharma|righteous|virtue|steadfast|restraint|keeping one.s word|conquest"
    r"|ayodhya|lalla|tilak|janmabhoomi"
    r"|panakam|kosambari|sundar|balkand|bala kanda|cradle ceremony"
    r"|onion|garlic|vegetarian|sattvic|satvik|break(ing)? (the|a|your) fast|parana|\bsalt\b"
    r"|swaminarayan|vishu|puthandu|pohela|boishakha|baisakhi|vaisakhi|sankranti|solar new year"
    r"|hanuman|jayanti|akshaya|bhadli"
    r"|smarta|smartha|vaishnava|iskcon|gaudiya|ramanandi|sampradaya|\bsect\b"
    r"|nine days|nine nights|nine-day|nine-night|ninth day of|last day|final day|culminat|conclud|closes"
    r"|lord of|ruled by|presid|\bsurya\b|raghuvansh|suryavansh|ikshvaku|solar (dynasty|race|line)"
    r"|viddha|best day|good day|lucky|blessed|merit\b|start new|begin new"
)
BANNED = re.compile(_BANNED_UGADI + RAM_EXTRA, re.IGNORECASE)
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
_NAVRATRI = ("Drik Panchang lists Chaitra Navratri from the Pratipada day. This page makes no further "
             "claim about it.")
_NOSPLIT = ("For 2027 Drik Panchang for New Delhi prints one date for Ram Navami, with no tradition "
            "named beside it; a local panchang for your city is the reference for yours.")
_MIDDAY = ("This site’s festival table names the observance window madhyahna (midday). Taking the "
           "midpoint between sunrise and sunset as an approximation made on this site, not a sourced "
           "hour, that point falls at about {mid} IST on Thursday, and Navami is still running at it "
           "and ends about an hour later.")
# The one sentence on this page that may name Hanuman: the inbound link to the next slice. RAM_EXTRA bans
# `hanuman|jayanti` (the festival is out of scope for THIS page), so the banned-phrase scan removes exactly
# this constant sentence first, asserts it occurs once, and then scans what is left with the regex unchanged.
_HANUMAN_SENTENCE = (
    'For the fifteenth tithi of the same bright fortnight, read '
    '<a href="/learn/hanuman-jayanti-2027/">Hanuman Jayanti 2027</a>.'
)
_CUSTOMS = (
    "The day is kept as the birthday of Rama.",
    "Many keep a fast through the day.",
    "The story of Rama is read or heard.",
    "A Rama temple is visited; in some homes and temples a cradle is rocked.",
)


def _ram_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "ram-navami").dates[2027]


def _ram() -> date:
    return date.fromisoformat(_ram_iso())


def _day(d: date) -> str:
    """'Thursday, 15 April 2027' from a date, with no zero-padded day."""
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


def _navami_bounds() -> tuple[datetime, datetime]:
    """(start, end) of the Chaitra Shukla Navami that holds the festival day, in IST, by bisection on
    chart._tithi_at (index 7 -> 8 at the start, 8 -> 9 at the end), to under a second."""

    def edge(lo: datetime, hi: datetime, below: int) -> datetime:
        # _tithi_idx(lo) == below and the index at hi is the next one; narrow to a second.
        while (hi - lo).total_seconds() > 1:
            mid = lo + (hi - lo) / 2
            lo, hi = (mid, hi) if _tithi_idx(mid) == below else (lo, mid)
        return hi

    d = _ram()
    midnight = datetime(d.year, d.month, d.day, tzinfo=_IST)
    start = edge(midnight - timedelta(hours=24), midnight, 7)
    end = edge(midnight, midnight + timedelta(hours=24), 8)
    return start, end


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def _midpoint(day: date) -> datetime:
    rise, sset = _sun(day)
    return rise + (sset - rise) / 2


def _hhmm(t: datetime) -> str:
    return (t + timedelta(seconds=30)).strftime("%H:%M")


def test_ram_registry_row_is_15_april_2027_and_the_ephemeris_agrees():
    from astro_ai.lunar_dates import nija_month, shukla_tithi_date

    assert _ram_iso() == "2027-04-15"
    # The Navami day, by both day-assignment rules the repo carries, is the registry date.
    assert shukla_tithi_date(2027, "Chaitra", 9, "sunrise") == _ram()
    assert shukla_tithi_date(2027, "Chaitra", 9, "madhyahna") == _ram()
    chaitra = nija_month(2027, "Chaitra")
    assert chaitra is not None and chaitra.start <= _ram() <= chaitra.end
    start, end = _navami_bounds()
    assert start.date() == _ram() - timedelta(days=1)
    assert end.date() == _ram()


def test_ram_weekdays_are_computed_from_the_registry_date_not_typed():
    assert _ram().strftime("%A") == "Thursday"
    assert (_ram() - timedelta(days=1)).strftime("%A") == "Wednesday"
    assert (_ram() + timedelta(days=1)).strftime("%A") == "Friday"


def test_ram_the_navami_day_table_is_the_ephemeris():
    # Tithi at each sunrise (the sourced rule: the day a tithi belongs to is the day it is running at
    # sunrise): Wednesday 7 Ashtami, Thursday 8 Navami, Friday 9 Dashami.
    wed, thu, fri = _ram() - timedelta(days=1), _ram(), _ram() + timedelta(days=1)
    assert _tithi_idx(_sun(wed)[0]) == 7
    assert _tithi_idx(_sun(thu)[0]) == 8
    assert _tithi_idx(_sun(fri)[0]) == 9
    # Midpoint of the daylight: Navami is running at Thursday's, not at Wednesday's or Friday's.
    assert _tithi_idx(_midpoint(wed)) == 7
    assert _tithi_idx(_midpoint(thu)) == 8
    assert _tithi_idx(_midpoint(fri)) == 10
    # Wednesday's SUNSET already reads Navami (it began that afternoon). That is why Wednesday has the
    # Navami only as an evening, and why the page never prints a sunset: a reading of the tithi at
    # sunset is the only rule that would name Wednesday, and it is not the rule the page states.
    assert _tithi_idx(_sun(wed)[1]) == 8


def test_ram_pratipada_to_navami_is_eight_days_and_one_tithi_per_sunrise():
    from astro_ai.lunar_dates import shukla_tithi_date

    pratipada = shukla_tithi_date(2027, "Chaitra", 1, "sunrise")
    assert pratipada == date(2027, 4, 7)
    # "The ninth sunrise day, counting the Pratipada day as the first": eight days after it, one tithi
    # at each sunrise from 0 to 8, none repeated and none skipped.
    assert (_ram() - pratipada).days == 8
    assert [_tithi_idx(_sun(pratipada + timedelta(days=i))[0]) for i in range(9)] == list(range(9))


def test_ram_route_is_200_with_the_date_weekday_source_and_speakable_body(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    d = f"{_day(_ram())} (Drik Panchang, New Delhi)"
    assert SOURCE in text
    # The date is stated in two places (the callout and under the first heading); each is pinned on
    # its own, because the shared string alone would still pass with one changed.
    assert text.count(d) == 2
    assert f"Ram Navami 2027 is on {d}" in text
    assert f"Ram Navami is on {d}" in text
    # The tithi at each morning's sunrise, pinned whole: the bare names also occur elsewhere on the
    # page, so a swapped tithi in this sentence alone would pass the phrase check below.
    assert ("the tithi at Wednesday’s sunrise is Ashtami, at Thursday’s sunrise it is "
            "Navami, and at Friday’s sunrise it is Dashami") in text
    for phrase in ("Chaitra, Shukla Navami", "amanta", "running at sunrise", "ninth tithi",
                   "changes by exactly 12 degrees", "a tithi can span two civil days",
                   "the Navami day is the ninth sunrise day",
                   "with none repeated and none skipped"):
        assert phrase in text, phrase
    # learn_article_base.html wraps the body in <article class="... speakable-body ...">, not a div.
    assert re.search(r'<article[^>]*speakable-body', html)


def test_ram_navami_start_and_end_on_the_page_are_the_ephemeris_rounded_to_the_minute(client):
    start, end = _navami_bounds()
    sunrise = _sun(_ram())[0]
    mid = _midpoint(_ram())
    text = _text(client)
    # The start's and the end's dates are not printed (the date-attribution gate reads a second digit
    # date on the line as a second festival date); their weekdays are, and they are computed.
    assert f"beginning at about {_hhmm(start)} IST on {start:%A}" in text
    assert f"ending at about {_hhmm(end)} IST on {end:%A}" in text
    assert f"Thursday’s sunrise at about {_hhmm(sunrise)} IST" in text
    # Rounding, not truncation: the midpoint is 12:21:32, which prints as 12:22. The start, the end and
    # the sunrise print the same rounded or truncated, so no need for rounding is asserted of them.
    assert _hhmm(mid) != mid.strftime("%H:%M"), "the midpoint no longer needs rounding"
    assert _MIDDAY.format(mid=_hhmm(mid)) in text
    assert round((end - mid).total_seconds() / 60) == 60
    assert text.count("madhyahna") == 1
    assert "computed here, not Drik" in text
    # The clock times on the page are exactly the four computed ones: no range, no am/pm. Drik's own
    # 01:20 PM and 12:21 PM are not printed.
    assert set(re.findall(r"\b\d{1,2}:\d{2}\b", text)) == {
        _hhmm(start), _hhmm(sunrise), _hhmm(mid), _hhmm(end)}
    assert not re.search(r"\b\d{1,2}[:.]\d{2}\s*(am|pm)\b", text, re.IGNORECASE)
    assert not re.search(r"\d{1,2}:\d{2}\s*[-–—]\s*\d{1,2}:\d{2}", text)


def test_ram_the_page_gives_no_window_and_no_rule_beyond_the_sunrise_rule(client):
    text = _text(client)
    assert "It gives no time window for any rite" in text
    assert "It does not give a time window for any rite" in text
    assert "it does not say what the day is good for" in text
    # The sunrise rule is the only selection rule, and it picks exactly one day.
    assert ("Thursday is the only day on which it is running at sunrise") in text
    assert not BANNED_CLAIMS.search(text), BANNED_CLAIMS.search(text).group(0)
    # The midday sentence is an approximation made on this site, never a rule.
    assert "fixed by midday" not in text and "the rule is" not in text.lower()


def test_ram_neighbouring_days_are_named_by_weekday_only_and_no_year_list_is_printed(client):
    text = _text(client)
    template = _visible_template_text()
    # A digit date for Wednesday or Friday would fail the date-attribution gate (strict article) and
    # read as a second festival date; an ordinal ("the 14th") would pass it on purpose-evading grounds.
    for body in (text, template, _registry_text()):
        assert not re.search(r"\b(14|16) April\b", body)
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body)
    assert "2028" not in text and "2026" not in text
    assert set(re.findall(r"\b20\d\d\b", text)) == {"2027"}
    # Only the audited date is ever printed.
    assert set(re.findall(r"\b(\d{1,2}) April\b", text)) == {str(_ram().day)}


def test_ram_navratri_sentence_is_dateless_and_exact(client):
    # Measured hazard: a dated Navratri line FAILS Gate 3 ("ambiguous") against the Sharad
    # `Navratri (begins)` row.
    html = _article_element(_page(client))
    assert _NAVRATRI in _html.unescape(_squash(html))
    para = next(p for p in re.findall(r"<p>(.*?)</p>", html, flags=re.S) if "Navratri" in p)
    para = _html.unescape(re.sub(r"\s+", " ", para)).strip()
    assert para == _NAVRATRI
    assert not re.search(r"\d", para)
    assert len(re.findall(r"Navratri", _html.unescape(_squash(html)))) == 1


def test_ram_one_date_sentence_names_no_tradition(client):
    text = _text(client)
    assert text.count(_NOSPLIT) == 1
    for word in ("Smarta", "Vaishnava", "ISKCON", "sampradaya"):
        assert word not in text, word


def test_ram_the_drik_spelling_only_ever_sits_on_a_dateless_sentence(client):
    # The date gate does not know "Rama Navami" (the registry name is "Ram Navami"), so a dated
    # "Rama Navami" line FAILS Gate 3. Beside a date the page writes "Ram Navami".
    text = _text(client)
    sentences = [s for s in re.split(r"(?<=\.)\s+", text) if "Rama Navami" in s]
    assert sentences, "the Drik spelling is no longer printed"
    for s in sentences:
        assert not re.search(r"\d", s), s


def test_ram_customs_are_described_as_customs(client):
    html = _article_element(_page(client))
    text = _html.unescape(_squash(html))
    assert _STANDING in text
    for custom in _CUSTOMS:
        assert custom in text, custom
    assert text.count("birthday of Rama") == 1
    assert "marks the birth" not in text
    # Four customs and no fifth: count the bullets of the "how the day is kept" block only.
    block = html.split("How the day is kept", 1)[1].split("callout-classic", 1)[0]
    assert block.count("<li>") == 4


@pytest.mark.parametrize("where", ["template", "registry"])
def test_ram_banned_phrases_are_absent(where, client):
    # Strip only the pinned inbound sentence (one occurrence, in the template and in the rendered
    # article), never loosen the regex: `hanuman` must not occur anywhere else.
    assert _template_source().count(_HANUMAN_SENTENCE) == 1
    body = (_visible_template_text().replace(_HANUMAN_SENTENCE, "") if where == "template"
            else _registry_text())
    assert not BANNED.search(body), BANNED.search(body).group(0)
    assert not BANNED_REASONS.search(body), BANNED_REASONS.search(body).group(0)
    assert not BANNED_CLAIMS.search(body), BANNED_CLAIMS.search(body).group(0)
    raw = _article_element(_page(client))
    assert raw.count(_HANUMAN_SENTENCE) == 1
    rendered = _html.unescape(_squash(raw.replace(_HANUMAN_SENTENCE, "")))
    assert "hanuman" not in rendered.lower() and "hanuman" not in body.lower()
    assert not BANNED.search(rendered), BANNED.search(rendered).group(0)
    assert not BANNED_REASONS.search(rendered), BANNED_REASONS.search(rendered).group(0)
    # Positive controls: the patterns do scan real text. The month name and the festival name must not
    # trip them, and the words they would catch are absent because the page is clean, not because the
    # scan is empty.
    assert "Chaitra" in rendered and "Ram Navami" in rendered
    assert "Navami" in _registry_text()
    assert BANNED.search("a muhurat for the puja") and BANNED_REASONS.search("the nakshatra of the day")
    assert BANNED.search("the Smarta day") and BANNED.search("closes the Navratri")
    assert BANNED_CLAIMS.search("Navami is a Rikta tithi")
    assert "rikta" not in rendered.lower() and "rikta" not in body.lower()


def test_ram_registry_sentences_the_auditor_ruled_out_are_not_reused():
    for banned in ("closes the Chaitra Navratri that begins nine days earlier",
                   "which is why this festival is fixed by midday",
                   "dharma taking human form", "Grains, onion and garlic", "panakam", "Sundarkand",
                   "surya tilak", "phalahar", "Balkand", "Ram Lalla", "marks the birth of Rama"):
        # Visible text only: the repro comment names these terms to record that they were searched for.
        assert banned not in _visible_template_text()
        assert banned not in _registry_text()


def test_ram_entry_stays_out_of_the_llm_path():
    a = _article()
    assert a.llm_summary == ""
    assert a.qa_status == "unaudited"


def test_ram_seo_copy_is_inside_the_hard_gate():
    a = _article()
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    # The related slugs name real articles (the hub graph test would catch one that does not, but not
    # which entry it came from).
    from astro_ai.learn_registry import get_article

    assert all(get_article(s) is not None for s in a.related)


def test_ram_faqs_state_the_registry_date_and_the_no_window_answer():
    faqs = _article().faqs
    assert _day(_ram()) in faqs[0]["a"]
    assert faqs[1]["a"].startswith(_ram().strftime("%A"))
    one_date = next(f["a"] for f in faqs if f["q"].startswith("Does Drik Panchang print more than one date"))
    assert ("prints one date for Ram Navami in 2027, with no tradition named beside it; a local "
            "panchang for your city is the reference for yours") in one_date
    window = next(f["a"] for f in faqs if f["q"].startswith("Does this page give a time window"))
    assert window.startswith("No.")
    for f in faqs:
        assert not re.search(r"\b(14|16) April\b", f["q"] + " " + f["a"])
        assert "2026" not in f["a"] and "2028" not in f["a"]


def test_ram_page_links_the_hub_the_panchang_and_the_sibling_date(client):
    html = _article_element(_page(client))
    for href in ("/festivals", "/panchang", "/learn/ugadi-gudi-padwa-2027/"):
        assert f'href="{href}"' in html
    # Not an electional page: Navami is a Rikta tithi, so a link to the wedding or time-window finders
    # would read as electional. No such link, and no wedding word at all.
    assert "vivah" not in html.lower() and "muhurat" not in html.lower()


def test_ram_ugadi_page_links_to_this_one_on_words():
    src = (_TEMPLATES / "ugadi-gudi-padwa-2027.html").read_text(encoding="utf-8")
    sentence = (f'For the ninth tithi of the same bright fortnight, read '
                f'<a href="/learn/{SLUG}/">Ram Navami 2027</a>.')
    assert sentence in src
    # The appended sentence must not disturb what the Ugadi page's own tests pin: no digit date and
    # no second Navratri on it.
    assert not re.search(r"\d{1,2} April", sentence) and "Navratri" not in sentence


def test_ram_page_links_hanuman_on_words():
    src = _template_source()
    assert _HANUMAN_SENTENCE in src
    # Dateless and one sentence, like the Ugadi -> Ram link: no digit date, so it adds no claim for the
    # date gate to attribute.
    assert not re.search(r"\d{1,2} April", _HANUMAN_SENTENCE)
    tail = src.split("see the <a href=\"/festivals\">festivals page</a>.", 1)[1]
    assert tail.lstrip().startswith(_HANUMAN_SENTENCE)


def test_ram_the_page_has_its_hero_on_disk_and_references_it(client):
    hero = _article().hero_image
    assert hero == f"/static/learn/{SLUG}/hero.svg"
    assert (_STATIC / hero.removeprefix("/static/")).is_file()
    assert hero in _page(client)


def test_ram_the_festivals_card_links_here(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "ram-navami")
    assert learn_article_for(row).slug == SLUG
    # 12 days ahead, as the Ugadi card test reads it: inside the card's lead window.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: _ram() - timedelta(days=12))
    r = client.get("/festivals")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/" in r.text


def test_ram_sitemap_lists_the_page_and_the_learn_index_carries_it(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200
    assert f"/learn/{SLUG}/</loc>" in r.text
    idx = client.get("/learn/")
    assert idx.status_code == 200
    assert f"/learn/{SLUG}/" in idx.text


def test_ram_json_ld_blocks_parse_and_one_is_an_article(client):
    html = _page(client)
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S)
    assert blocks
    types = []
    for b in blocks:
        data = json.loads(b)
        for node in (data if isinstance(data, list) else [data]):
            types.append(node.get("@type"))
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
