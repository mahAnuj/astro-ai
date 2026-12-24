"""#1749 (slice 19): /learn/pongal-2027/ states one date and one source, the Sun's entry into Makara against Chennai's
sunset and sunrise, the sunrise-to-sunset definition of a night, two disclosed unsourced sentences (the Tamil reckoning and
the four days by name), one Makar Sankranti listing sentence and nothing else.

The date is NOT retyped here: Thai Pongal is read from `festival_registry` (Drik Panchang, New Delhi, verified 2026-08-07)
and cross-checked against `tests/festival_dates_expected.json`. Drik's dedicated Pongal pages returned 404 on 2026-12-16, so
this slice did not re-read them and prints no second date. The weekdays are computed.

The ingress is `sankranti.sankranti_instant(2027, "Makara")`, re-derived here INDEPENDENTLY from the sidereal Sun's longitude
(`chart._sid_calc_ut`, Lahiri): 2027-01-14 21:10:25 IST, pinned at +/- 2 s.

THE CHENNAI TIMES ARE THE SITE'S OWN FUNCTION, NOT THE PLAN'S. The architect's plan gave 17:59:34 / 06:36:17 / 18:00:07, which
are disc-centre figures. `chart._sunrise_sunset` (the convention /panchang uses: upper limb) gives, for Chennai (13.0827 N
80.2707 E, Asia/Kolkata): Thursday 14 Jan 2027 sunset 18:01:00, Friday 15 Jan sunrise 06:34:52, Friday sunset 18:01:33. The
page prints "about 18:01 IST" and "about 06:35 IST", and these tests pin the function, so a page that uses the same function as /panchang
cannot be flagged and a page that disagrees with it can. The ingress is 3 h 09 min 25 s after Thursday's sunset.

THE SUNSET SENTENCES ARE ABOUT 2027 ONLY. The 2028 ingress is 03:24 IST on 15 January, BEFORE sunrise, and the 2026 ingress is
15:07 IST on 14 January, BEFORE sunset; both are pinned below as controls so the rule is never generalised.

Corpus (src/astro_ai/knowledge/vedic_reference.md): L1786-1787, Rao s4.3, "A day starts at the time of sunrise and ends at
the time of sunset. A night starts at the time of sunset and ends at the time of next day's sunrise." That supports S4 only.
Pongal, Bhogi, Mattu, Kaanum, Thai and Makar Sankranti have 0 hits in knowledge/*.md (data/ absent: against knowledge/*.md
only), so S5 (the Tamil reckoning) and S6 (the four days) are disclosed on the page as unsourced and pinned verbatim here.

The ban list PG_BAN is the architect's OMIT list, class by class (proverb, pot, kolam, Surya, cattle, Pongalo, jaggery, rice,
"Thai" as a month, any Thai Pongal = Makar Sankranti identity, punya kala, a second date, any rite, meaning, dish or custom),
with a positive control for every class and a survivor control for every word the page DOES print. Words the page prints and
that are therefore count-pinned instead of banned: `Makar Sankranti` (heading, S7 and its link), `next day` (S5 only),
`rite`, `custom`, `story`, `meaning`, `good for`.
"""
from __future__ import annotations

import html as _html
import importlib.util
import json
import math
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "pongal-2027"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_EXPECTED = Path(__file__).resolve().parent / "festival_dates_expected.json"
_IST = ZoneInfo("Asia/Kolkata")
_CHENNAI = (13.0827, 80.2707)

# The page's sentences, verbatim (typographic apostrophes, as the page renders them; inline tags removed).
S1 = "Thai Pongal 2027 is on Friday, 15 January 2027 (Drik Panchang, New Delhi)."
S1B = "Drik Panchang is the only almanac this page has read for the date, and it gives the date for New Delhi."
S2 = "This site’s ephemeris puts the Sun’s entry into Makara at about 21:10 IST on Thursday evening."
S3 = ("Thursday’s sunset in Chennai is about 18:01 IST, so the entry is about three hours after it; Friday’s sunrise in "
      "Chennai is about 06:35 IST.")
S4 = ("This site’s reference defines a day as running from sunrise to sunset and a night as running from sunset to the next "
      "sunrise; the entry is therefore in the night that ends at Friday’s sunrise.")
S5 = ("Tamil almanacs are reported to count a Sun entry into Makara after sunset as starting the new month the next day; "
      "this site’s corpus has no statement of that rule, so it is given here as an almanac convention and not as a sourced "
      "rule, and it is applied to 2027 only.")
S6 = ("The festival is kept over four days, called Bhogi, Thai Pongal, Mattu Pongal and Kaanum Pongal, which fall on "
      "Thursday, Friday, Saturday and Sunday in 2027; this site’s corpus has no statement of the four days or their order, "
      "and no meaning, rite or custom is given here.")
S7 = ("This site lists Makar Sankranti on the same Friday; the ingress and that listing are read on the Makar Sankranti 2027 "
      "page.")
S7_HTML = ('This site lists Makar Sankranti on the same Friday; the ingress and that listing are read on the '
           '<a href="/learn/makar-sankranti-2027/">Makar Sankranti 2027</a> page.')
TIP = ("Sunrise and sunset move a little from city to city, and this page reads them for Chennai. Open the Panchang and use "
       "its Change city box to see sunrise for your city and any date you choose.")
C_HEAD = ("It does not give a clock time for any rite, and it does not say what any day of the festival means, what is done "
          "on it or what the day is good for. It tells no story of the day. This site has no sourced statement of any of "
          "these, and a time that differs by city is better read from a local panchang than from a general page.")
C_TAIL = ("The date is Drik Panchang’s for New Delhi. The Sun’s entry, the sunset and the sunrise are this site’s own "
          "computation, and the page carries 2027 only.")
_FESTIVALS_SENTENCE = "For the other dates this site tracks, see the festivals page."
CLOSE = C_HEAD + " " + C_TAIL + " " + _FESTIVALS_SENTENCE
S2_S3 = S2 + " " + S3
# The one inbound sentence on the Makar Sankranti 2027 page (a dateless own paragraph).
_MS_INBOUND = ('<p>For the four Tamil days and the Tamil sunset reckoning, read <a href="/learn/pongal-2027/">Pongal '
               '2027</a>.</p>')

# The architect's OMIT list, class by class. Written fresh for this page; never loosened.
PG_BAN = re.compile(
    # lore, produce and objects
    r"\bpots?\b|\bclay\b|kolam|rangoli|surya|cattle|\bcows?\b|\boxen\b|\bbulls?\b|pongalo|prover|\bsaying\b|jaggery|\brice\b"
    r"|\bmilk\b|sugarcane|banana|turmeric|harvest|thanksgiving|\bsweets?\b|\bdish|\bfeast|\brecipe|\bboil"
    # the solar half-year and the time words the corpus cannot source
    r"|uttarayan|punya|muhurat|muhurta|auspicious|best time|kaal|pradosh|madhyahna|nishita|brahma|\b(am|pm)\b"
    # "Thai" as a month, and any identity of Thai Pongal with Makar Sankranti
    r"|month of thai|thai month|tamil month|first day of|the month that opens|\bthai\b(?!\s+pongal)"
    r"|same instant|same moment|same festival|one event|one solar|\bidentical|two names|\bidentity|are one\b|is the same as"
    # a second date
    r"|day before|following day|second date|also on|\b1[46] january|\b\d{4}-\d{2}-\d{2}"
    # rites, meanings and customs as content (the page prints `rite`, `custom` and `meaning` only to say it gives none)
    r"|\brites\b|\bcustoms\b|ritual|worship|\bpuja|prayer|offering|prasad|blessing|benefit|\bmerit|remed|phala|classical"
    r"|tradition|\bluck|fortune|prosper"
    # generalising the sunset rule to other years
    r"|every year|each year|\balways\b|\bannual|\busually\b|\bnormally\b|\bgenerally\b|in 2028|in 2026",
    re.IGNORECASE,
)
_MONTHS = re.compile(
    r"\b(February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")


def _pg_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "pongal").dates[2027]


def _pg() -> date:
    return date.fromisoformat(_pg_iso())


def _article():
    from astro_ai.learn_registry import ARTICLES

    return next(a for a in ARTICLES if a.slug == SLUG)


def _squash(html: str) -> str:
    # Inline tags vanish (so "<strong>...</strong>." and "<a>...</a>." keep their punctuation); block tags are a space.
    html = re.sub(r"</?(strong|em|a)\b[^>]*>", "", html)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))


def _template_source() -> str:
    return (_TEMPLATES / f"{SLUG}.html").read_text(encoding="utf-8")


def _template_nocomment() -> str:
    """Template source with Jinja comments removed: the repro comment names dates, sources and the words the page
    itself must not print."""
    return re.sub(r"\{#.*?#\}", "", _template_source(), flags=re.S)


def _visible_template_text() -> str:
    return _html.unescape(_squash(_template_nocomment()))


def _page(client) -> str:
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    return r.text


def _article_element(html: str) -> str:
    start = html.index("<article")
    return html[start: html.index("</article>", start)]


def _text(client) -> str:
    return _html.unescape(_squash(_article_element(_page(client))))


def _registry_text() -> str:
    a = _article()
    return " ".join([a.title, a.summary, a.seo_title, a.seo_description, a.llm_summary]
                    + [f["q"] + " " + f["a"] for f in a.faqs]).replace("'", "’")


def _paragraphs(client) -> list[str]:
    return [_html.unescape(_squash(p)).strip()
            for p in re.findall(r"<p>(.*?)</p>", _article_element(_page(client)), flags=re.S)]


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_CHENNAI, _IST)


def _ingress(year: int) -> datetime:
    from astro_ai.sankranti import sankranti_instant

    return sankranti_instant(year, "Makara")


def _sun_longitude(t: datetime) -> float:
    import swisseph as swe

    from astro_ai import chart

    return chart._sid_calc_ut(chart.julian_day_utc(t), swe.SUN)[0][0]


def _hhmm(t: datetime) -> str:
    """The page's own rounding: to the nearest minute."""
    return (t + timedelta(seconds=30)).strftime("%H:%M")


def _near(t: datetime, y: int, mo: int, d: int, h: int, mi: int, s: int) -> bool:
    return abs((t - datetime(y, mo, d, h, mi, s, tzinfo=_IST)).total_seconds()) <= 2


def _gate():
    spec = importlib.util.spec_from_file_location(
        "verify_learn_article_dates_pg", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_pg"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_pg_registry_row_the_weekdays_the_ingress_and_the_chennai_times_are_the_functions_output():
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "pongal")
    assert _pg_iso() == "2027-01-15" and row.rule.startswith("solar")
    assert json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["pongal"]["dates"]["2027"] == _pg_iso()
    fri = _pg()
    thu, sat, sun = fri - timedelta(days=1), fri + timedelta(days=1), fri + timedelta(days=2)
    # S6's weekdays, computed: Bhogi Thursday, Thai Pongal Friday, Mattu Saturday, Kaanum Sunday.
    assert [d.strftime("%A") for d in (thu, fri, sat, sun)] == ["Thursday", "Friday", "Saturday", "Sunday"]
    assert fri.strftime("%-d %B %Y") == "15 January 2027"
    # The ingress, re-derived from the sidereal Sun's longitude: it crosses 270 degrees (Makara) at the instant.
    t = _ingress(2027)
    assert _near(t, 2027, 1, 14, 21, 10, 25)
    assert _sun_longitude(t - timedelta(seconds=2)) < 270.0 <= _sun_longitude(t + timedelta(seconds=2))
    assert t.date() == thu and t.strftime("%A") == "Thursday"
    # The site's own Chennai sunsets and sunrise (chart._sunrise_sunset, the /panchang convention), to the second.
    sunset_thu, sunrise_fri, sunset_fri = _sun(thu)[1], _sun(fri)[0], _sun(fri)[1]
    assert _near(sunset_thu, 2027, 1, 14, 18, 1, 0)
    assert _near(sunrise_fri, 2027, 1, 15, 6, 34, 52)
    assert _near(sunset_fri, 2027, 1, 15, 18, 1, 33)
    # What the page prints is those times rounded to the minute, and the ingress rounded to the minute.
    assert (_hhmm(t), _hhmm(sunset_thu), _hhmm(sunrise_fri)) == ("21:10", "18:01", "06:35")
    assert f"about {_hhmm(t)} IST" in S2 and f"about {_hhmm(sunset_thu)} IST" in S3 and f"about {_hhmm(sunrise_fri)} IST" in S3
    # S3: the entry is "about three hours" after Thursday's sunset (3 h 09 min 25 s), and S4: it is in the night that
    # starts at Thursday's sunset and ends at Friday's sunrise.
    assert timedelta(hours=3) < t - sunset_thu < timedelta(hours=3, minutes=30)
    assert sunset_thu < t < sunrise_fri
    # Controls, the rule is NOT general: 2028's ingress is 03:24 IST on 15 January, before that day's sunrise, and 2026's is
    # 15:07 IST on 14 January, before that day's sunset. Both are why S5 says "applied to 2027 only".
    t28, t26 = _ingress(2028), _ingress(2026)
    assert _near(t28, 2028, 1, 15, 3, 24, 2) and t28 < _sun(date(2028, 1, 15))[0]
    assert _near(t26, 2026, 1, 14, 15, 7, 20) and t26 < _sun(date(2026, 1, 14))[1]
    # Disc-centre control: the plan's superseded 17:59 / 06:36 would print differently from this function.
    assert (_hhmm(sunset_thu), _hhmm(sunrise_fri)) != ("18:00", "06:36")
    # The corpus line S4 rests on, as printed (L1786-1787).
    ref = (_ROOT / "src/astro_ai/knowledge/vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "A day starts at the time of sunrise and ends at the time of sunset." in ref[1785]
    assert ref[1786].startswith("> starts at the time of sunset and ends at the time of next day's sunrise.")


def test_pg_page_states_each_sentence_once_and_the_standalone_ones_stand_alone(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    template = _visible_template_text()
    assert re.search(r'<article[^>]*speakable-body', html)
    named = (("S1", S1), ("S1b", S1B), ("S2", S2), ("S3", S3), ("S4", S4), ("S5", S5), ("S6", S6), ("S7", S7),
             ("tip", TIP), ("close", CLOSE))
    for name, sentence in named:
        assert text.count(sentence) == 1, name
        assert template.count(sentence) == 1, name
    paragraphs = _paragraphs(client)
    # S1, S1b, S2+S3, S4, S5, S6, S7, the tip and the closing callout are each the WHOLE text of their own paragraph.
    for name, whole in (("S1", S1), ("S1b", S1B), ("S2+S3", S2_S3), ("S4", S4), ("S5", S5), ("S6", S6), ("S7", S7),
                        ("tip", TIP), ("close", CLOSE)):
        assert paragraphs.count(whole) == 1, name
    # S5 and S6 stand alone: neither is merged into a neighbour, so a disclosure cannot hide inside another sentence.
    assert not any(S5 in p and p != S5 for p in paragraphs) and not any(S6 in p and p != S6 for p in paragraphs)
    assert not any(S4 in p and p != S4 for p in paragraphs) and not any(S7 in p and p != S7 for p in paragraphs)
    # Order: S1, S1b, S2, S3, S4, S5, S6, S7, closing callout.
    order = [text.index(s) for s in (S1, S1B, S2, S3, S4, S5, S6, S7, CLOSE)]
    assert order == sorted(order)
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph would not count.
    assert (S5 + " More.") not in paragraphs and (S6 + " More.") not in paragraphs and ("So " + S5) not in paragraphs
    # S1 is on ONE physical line, the only line with a month and day, and names Drik Panchang alone: no Makar Sankranti,
    # no second source, so the date gate (which attributes a date by its source line first) reads one source.
    lines = [ln for ln in _template_nocomment().splitlines() if "January" in ln]
    assert len(lines) == 1 and lines[0].strip() == (
        '<p>Thai Pongal 2027 is on <strong>Friday, 15 January 2027 (Drik Panchang, New Delhi)</strong>.</p>')
    assert "Makar" not in lines[0] and "Sankranti" not in lines[0] and "Chennai" not in lines[0]
    # The date gate reads the page as a strict one-source page: Drik's date is the registry's, with no source added.
    gate = _gate()
    assert gate.is_strict(Path(f"{SLUG}.html"))
    assert gate.SOURCES["pongal"].date_for(2027) == _pg() and gate.SOURCES["thai pongal"].date_for(2027) == _pg()
    assert isinstance(gate.SOURCES["pongal"], gate.RegistrySource)
    assert isinstance(gate.SOURCES["thai pongal"], gate.RegistrySource)
    # S7 carries no identity word: it says the page LISTS the same Friday, never that the two are one event.
    assert S7.startswith("This site lists") and not re.search(r"same instant|same festival|one event|one solar|identical", S7)
    assert "because" not in S7.lower() and not re.search(r"\d", S7.replace("2027", ""))


def test_pg_only_15_january_and_2027_and_the_three_clock_times_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        assert set(re.findall(r"\b(\d{1,2}) January\b", body)) == {"15"}, where
        assert not _MONTHS.search(body), where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        # The only clock times are the three the functions give, each ONCE, each followed by IST.
        assert sorted(re.findall(r"\b\d{2}:\d{2}\b", body)) == ["06:35", "18:01", "21:10"], where
        assert len(re.findall(r"\b\d{2}:\d{2} IST\b", body)) == 3, where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(minutes?|hours?|seconds?)\b", body, re.IGNORECASE), where
        # No other date number: the numbers on the page are the day, the year and the three clock times.
        assert set(re.findall(r"\d+", body)) == {"15", "2027", "21", "10", "18", "01", "06", "35"}, where
        # Only the four weekdays S2 to S6 name.
        assert {d for d in _WEEKDAYS if d in body} == {"Thursday", "Friday", "Saturday", "Sunday"} \
            or where == "registry", where
    assert {d for d in _WEEKDAYS if d in registry} == {"Thursday", "Friday"}
    # "15 January" once on the page, in S1 only, and the one month name is January.
    assert text.count("15 January") == 1 == S1.count("15 January") and template.count("15 January") == 1
    assert text.count("January") == 1 and template.count("January") == 1
    # Saturday and Sunday are S6's alone; Bhogi and the two other days print no month-day.
    for body in (text, template):
        assert body.count("Saturday") == 1 == S6.count("Saturday") and body.count("Sunday") == 1 == S6.count("Sunday")
        assert body.count("Thursday") == S2.count("Thursday") + S3.count("Thursday") + S6.count("Thursday") == 3
        # Friday: S1, S3, S4, S6, S7 and the heading "Makar Sankranti on the same Friday".
        assert body.count("Friday") == sum(s.count("Friday") for s in (S1, S3, S4, S6, S7)) + 1 == 6
        assert body.count("Bhogi") == 1 and body.count("Mattu") == 1 and body.count("Kaanum") == 1
        assert not re.search(r"(Bhogi|Mattu|Kaanum)[^.;]{0,40}\d", body)
    # Controls: the patterns catch what they forbid.
    assert re.search(r"\b\d{2}:\d{2}\b", "at 06:36 IST") and re.search(r"\b(\d{1,2}) January\b", "14 January")
    assert set(re.findall(r"\b(\d{1,2}) January\b", "15 January and 14 January")) == {"15", "14"}
    assert _MONTHS.search("in March") and not _MONTHS.search("15 January")
    assert sorted(re.findall(r"\b\d{2}:\d{2}\b", "21:10 18:00 06:35")) != ["06:35", "18:01", "21:10"]


def test_pg_the_names_the_unsourced_words_and_the_one_next_day_are_counted(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template)):
        assert body.count("Thai Pongal") == 2 == S1.count("Thai Pongal") + S6.count("Thai Pongal"), where
        assert body.count("Pongal") == 4, where  # S1, then S6's Thai, Mattu and Kaanum Pongal
        assert body.count("Thai") == 2, where
        # Tamil: S5 and the heading "The Tamil reckoning".
        assert body.count("Tamil") == 2 == S5.count("Tamil") + 1, where
        assert body.count("Makara") == 2 == S2.count("Makara") + S5.count("Makara"), where
        # Makar Sankranti: the heading, S7 and S7's own link text (the plan allows it nowhere else, and never on S1's line).
        assert body.count("Makar Sankranti") == 3 and S7.count("Makar Sankranti") == 2, where
        assert body.count("next day") == 1 == S5.count("next day"), where
        # The three disclosures say what they are: unsourced, a convention, no meaning given.
        assert body.count("sourced rule") == 1 and body.count("almanac convention") == 1, where
        assert body.count("this site’s corpus has no statement") == 2, where
        assert body.count("2027 only") == 2 == S5.count("2027 only") + C_TAIL.count("2027 only"), where
        assert body.count("rite") == 2 and body.count("custom") == 1 and body.count("story") == 1, where
        assert body.count("meaning") == 1 and body.count("means") == 1 and body.count("good for") == 1, where
        assert body.count("clock time") == 1 and body.count("Chennai") == 3, where
        assert body.count("Drik Panchang") == 3, where
        assert body.count("Delhi") == body.count("New Delhi") == 3, where
        assert body.count("night") == 2 == S4.count("night"), where
        # sunrise and sunset are counted from the sentences that carry them (S3, S4, the tip, the closing callout).
        assert body.count("sunrise") == 6 == sum(x.count("sunrise") for x in (S3, S4, TIP, C_TAIL)), where
        assert body.count("sunset") == 7 == sum(x.count("sunset") for x in (S3, S4, S5, TIP, C_TAIL)) + 1, where
    # Registry: the weekdays and clock times live in the FAQ answers only, never in a title, summary or SEO field.
    a = _article()
    for field in (a.title, a.summary, a.seo_title, a.seo_description, a.faqs[0]["q"], a.faqs[1]["q"], a.faqs[2]["q"]):
        assert not re.search(r"\d:\d\d|Thursday|Saturday|Sunday|Bhogi|Mattu|Kaanum|Sankranti", field), field
    # The summary may name Makara and Chennai (it says what the page states); no other field does.
    for field in (a.title, a.seo_title, a.seo_description, a.faqs[0]["q"], a.faqs[2]["q"]):
        assert not re.search(r"Chennai|Makar", field), field
    assert "Sankranti" not in registry and "Bhogi" not in registry and "Mattu" not in registry and "Kaanum" not in registry
    assert registry.count("next day") == 1
    # Control: a stray extra "next day" fails the count rather than hiding.
    assert (text + " the next day").count("next day") == 2 != 1


def test_pg_banned_words_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        found = PG_BAN.search(body)
        assert not found, (where, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
    # The Jinja comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    assert "clay pot" in _template_source() and "clay pot" not in rendered
    # Survivor controls: the words the page DOES print are not caught by the ban.
    for survivor in ("Thai Pongal", "Mattu Pongal", "Kaanum Pongal", "Bhogi", "Makar Sankranti", "Makara", "Tamil almanacs",
                     "ephemeris", "sunrise", "sunset", "night", "Chennai", "IST", "clock time", "rite", "custom", "story",
                     "meaning", "good for", "festivals", "almanac convention", "sourced rule", "next day", "Drik Panchang",
                     "New Delhi", "2027", "Thursday", "Friday", "Saturday", "Sunday", "the new month", "panchang"):
        assert not PG_BAN.search(survivor), survivor
        assert survivor in (rendered + " " + registry), survivor
    # Positive controls: each class of the OMIT list is caught.
    for written in ("a clay pot", "a pot", "kolam", "rangoli", "Surya", "the cattle", "a cow", "Pongalo Pongal", "a proverb",
                    "a saying", "jaggery", "new rice", "milk", "sugarcane", "banana leaf", "turmeric", "the harvest",
                    "thanksgiving", "a sweet", "a dish", "a feast", "a recipe", "it boils over", "Uttarayana", "punya kala",
                    "muhurat", "muhurta", "auspicious", "best time", "kaal", "pradosh", "madhyahna", "Nishita",
                    "Brahma", "at 6 am", "at 9 pm", "the month of Thai", "the Thai month", "a Tamil month",
                    "the first day of Thai", "the month that opens", "Thai marks", "same instant", "same moment",
                    "same festival", "one event", "one solar event", "identical", "two names", "an identity",
                    "they are one", "is the same as", "the day before", "the following day", "a second date",
                    "also on", "14 January", "16 January", "2027-01-14", "the rites", "customs", "ritual", "worship",
                    "a puja", "prayer", "an offering", "prasad", "a blessing", "a benefit", "merit", "remedy", "phala",
                    "classical", "tradition", "luck", "fortune", "prosperity", "every year", "each year", "always",
                    "annual", "usually", "normally", "generally", "in 2028", "in 2026"):
        assert PG_BAN.search(written), written
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "price", "spotted", "cowl", "amazing", "bullet", "spotless"):
        assert not PG_BAN.search(safe), safe


def test_pg_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert a.seo_title == "Pongal 2027: Thai Pongal Date, 15 January"
    assert a.seo_description == ("Thai Pongal 2027 is on Friday, 15 January (Drik Panchang, New Delhi). The Sun's entry, the "
                                 "Tamil sunset reckoning and the four days.")
    assert a.title == "Pongal 2027: Date, the Four Tamil Days and the Tamil Sunset Reckoning"
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    assert a.related == ("makar-sankranti-2027", "vivah-muhurat-2027", "gochar-2027-planetary-transits")
    assert all(get_article(s) is not None for s in a.related)
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    assert a.summary == ("Thai Pongal 2027 is on Friday, 15 January 2027 (Drik Panchang, New Delhi). This page states the "
                         "date, the Sun's entry into Makara against Chennai's sunset and sunrise, and the four days by "
                         "name, with no clock time for any rite.")
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert q1["q"] == "When is Thai Pongal in 2027?"
    assert q2["q"] == "When does the Sun enter Makara in 2027, and is that before or after sunset?"
    assert q3["q"] == "What does this page not give?"
    # The FAQ answers are the page's sentences concatenated verbatim, so no unreviewed sentence enters JSON-LD.
    assert q1["a"] == S1.replace("’", "'")
    assert q2["a"] == " ".join((S2, S3, S4, S5)).replace("’", "'")
    assert q3["a"] == (C_HEAD + " " + C_TAIL).replace("’", "'")
    for f in a.faqs:
        assert "2026" not in f["a"] and "2028" not in f["a"] and "Pongalo" not in f["a"]
    # No FAQ answer is a duplicate of another article's.
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not any(f["a"] in others for f in a.faqs)
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence.
    row = next(f for f in FESTIVALS if f.slug == "pongal")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    # The row was 13 sentences before #1953 removed its unsourced custom lines; it is 5 now (the split also cuts at
    # ";"). The count only guards a vacuous loop, so it is pinned exactly rather than lowered to a floor: the
    # per-sentence absence check above is the protection, and a row that grows must be re-read against the page.
    assert n_sentences == 5, n_sentences
    for word in ("pongalo", "kolam", "jaggery", "surya", "thanksgiving", "sugarcane", "garlanded", "uttarayana"):
        assert word not in page, word
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert [x.slug for x in ARTICLES if x.slug.startswith("pongal")] == [SLUG]


def test_pg_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Pongal 2027" in r.text


def test_pg_makar_sankranti_page_links_to_this_one_and_the_edge_reaches_the_sitemap_and_index(client):
    src = (_TEMPLATES / "makar-sankranti-2027.html").read_text(encoding="utf-8")
    assert src.count(_MS_INBOUND) == 1
    assert src.count(f'href="/learn/{SLUG}/"') == 1
    # The inbound sentence is dateless (only the target's own year), carries no reason, and sits in its own paragraph.
    assert not re.search(r"\d", _MS_INBOUND.replace("2027", "").replace("-", ""))
    assert "because" not in _MS_INBOUND.lower() and "same" not in _MS_INBOUND.lower()
    # The header is sync_learn_lastmod.py's to write and every edit to the host page moves it (#1953 did), so
    # only its presence on the first line is pinned here, not a date that the next copy fix would break.
    assert re.match(r"\{# lastmod: \d{4}-\d{2}-\d{2} #\}", src)
    host = client.get("/learn/makar-sankranti-2027/")
    assert host.status_code == 200 and f'href="/learn/{SLUG}/"' in host.text
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text
    # The page is in the related list of the host's own registry entry? No: only the new page names the host.
    assert "makar-sankranti-2027" in _article().related


def test_pg_the_festivals_card_links_here_and_the_year_blind_shadow_is_pinned(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "pongal")
    assert learn_article_for(row).slug == SLUG
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2026, 12, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text
    # A SHADOW, recorded and pinned (docs/decisions/2026-12-16-1749-pongal-2027.md): `learn_article_for` matches by slug
    # prefix only, so once 2027's Pongal has passed the card carries the 2028 date and still links THIS page, which carries
    # 2027 only. 2026 and 2028 are the rows' own dates; a change to the shadow is a red test.
    assert row.dates[2026] == "2026-01-14" and row.dates[2028] == "2028-01-15"
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 12, 20))
    r = client.get("/festivals")
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert r.status_code == 200 and f"/learn/{SLUG}/" not in r.text


def test_pg_the_hero_is_abstract_four_ticks_and_one_gold_second(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg and 'id="title-pg27"' in svg
    assert "<text" not in svg and "<image" not in svg
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("pot", "kolam", "cattle", "cow", "horn", "sun", "flame", "lamp", "face", "figure", "leaf", "sugarcane",
                 "rice", "grain", "text", "image", "animal", "deity", "wave"):
        assert not re.search(rf"\b{word}\b", visible), word
    plain = re.search(r"<!-- Three short ticks[^>]*-->\s*<g[^>]*>(.*?)</g>", svg, flags=re.S)
    second = re.search(r"<!-- The second tick -->\s*(<path [^>]*/>)", svg, flags=re.S)
    assert plain and second
    assert len(re.findall(r"<path ", plain.group(1))) == 3 and 'stroke="#C8A44D"' in second.group(1)
    assert 'stroke-width="4"' in second.group(1) and "#C8A44D" not in plain.group(1)
    assert svg.count('stroke="#C8A44D"') == 2  # the disc rim and the one gold tick; no second gold tick.

    # Geometry, derived rather than typed: four ticks 90 degrees apart (clockwise from the top), the SECOND (90 degrees)
    # the long gold one, so the plain group holds the other three angles.
    def tick(d: str) -> tuple[float, float]:
        x1, y1, x2, y2 = map(float, re.findall(r"-?\d+\.?\d*", d))
        return math.degrees(math.atan2(x1 - 160, 160 - y1)) % 360, math.hypot(x2 - x1, y2 - y1)

    plain_ticks = [tick(d) for d in re.findall(r'<path d="([^"]+)"', plain.group(1))]
    gold_angle, gold_len = tick(re.search(r'd="([^"]+)"', second.group(1)).group(1))
    assert abs(gold_angle - 90) < 0.5
    assert sorted(round(a / 90) % 4 for a, _ in plain_ticks) == [0, 2, 3]
    assert all(abs(a - round(a / 90) * 90) < 0.5 for a, _ in plain_ticks)
    assert all(length < gold_len for _, length in plain_ticks)
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)


def test_pg_body_links_exactly_the_hub_the_panchang_and_makar_sankranti_and_nothing_electional(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang", "/learn/makar-sankranti-2027/"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 1
    # S7 is the one place the Makar Sankranti link sits, once in the source and once rendered.
    assert _template_source().count('<a href="/learn/makar-sankranti-2027/">Makar Sankranti 2027</a>') == 1
    assert html.count(S7_HTML) == 1
    # No electional or graha page: the page is a date and a reckoning, never a "good for" list.
    low = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "jupiter", "manglik", "abujha", "griha", "wedding", "ganesh",
                 "uttarayan", "gochar"):
        assert word not in low, word


def test_pg_vivah_page_links_here_once_on_words(client):
    # The inbound edge from the 2027 vivah page (#1636): one link, in the Makar Sankranti entry, on words. The sentence text
    # is NOT pinned, so a later wording fix does not break this; only what must stay true of any wording is.
    # Jinja comments out first: the host keeps a note beside the sentence, and it is not a rendered word.
    src = re.sub(r"\{#.*?#\}", "", (_TEMPLATES / "vivah-muhurat-2027.html").read_text(encoding="utf-8"), flags=re.S)
    href = f'href="/learn/{SLUG}/"'
    assert src.count(href) == 1
    m = re.search(r'([^.]*<a ' + re.escape(href) + r'>[^<]+</a>[^.<]*\.)', src)
    assert m, "the Pongal link is not inside a sentence"
    sentence = _html.unescape(_squash(m.group(1)))
    # Dateless (only the target's own year), no reason given and no identity claimed.
    assert not re.search(r"\d", sentence.replace("2027", ""))
    assert "because" not in sentence.lower() and "same" not in sentence.lower()
    # Control: the sentence pattern would catch a digit, a "because" or a "same".
    assert re.search(r"\d", "read on 15 January".replace("2027", ""))
    # Rendered: the link reaches the page inside the article body, once, on words.
    r = client.get("/learn/vivah-muhurat-2027/")
    assert r.status_code == 200
    body = _article_element(r.text)
    assert body.count(href) == 1
    assert re.search(r'<a ' + re.escape(href) + r'>[^<]+</a>', body)
