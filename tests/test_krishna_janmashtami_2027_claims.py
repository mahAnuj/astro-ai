"""#1749 (slice 18): /learn/krishna-janmashtami-2027/ states one date, a source, a computed Ashtami window in words, the
sunrise rule that gives Wednesday, one disclosed Tuesday-night sentence, one disclosed other-almanac sentence and the
amanta/purnimanta month-name sentence, and nothing else.

The date is NOT retyped here: Krishna Janmashtami is read from `festival_registry` (Drik Panchang, New Delhi) and
cross-checked against `tests/festival_dates_expected.json` and `chart._tithi_at`. The weekdays are computed. The Ashtami
start and end are bisected from `chart._tithi_at` (0-based index: 21 Saptami, 22 Ashtami, 23 Navami). The measured times
below are the astro-auditor's, re-derived on 2026-12-16 (New Delhi 28.6139 N 77.2090 E, Lahiri) and pinned at +/- 2 s:
start Tuesday 2027-08-24 20:25:10 IST, end Wednesday 2027-08-25 19:20:26 IST; sunrises Tuesday 05:54:44, Wednesday
05:55:15, Thursday 05:55:46; sunsets 18:52:08, 18:51:05, 18:50:01; tithi at those sunrises 21 / 22 / 23. Exactly one
sunrise (Wednesday's) falls inside the Ashtami, which begins 1 h 33 min after Tuesday's sunset and ends 29 min after
Wednesday's. The page prints no clock time and no duration.

ASTRO-AUDITOR RULING 2026-12-16, CLEAR-WITH-DISCLOSURE: sentences S1-S9b and the closing callout are the auditor's,
pinned verbatim here (the page writes the apostrophe as &rsquo;, house style). S1, S7 and S8 each stand alone in a
paragraph. S7 is the Tuesday-night disclosure (no leading connective, no reason word) and the only place the word
"midnight" appears. NO second date is printed: no source can be read for one (Drik's dedicated page returned 404 on seven
URLs), so a Smarta, Vaishnava or ISKCON date is the thing this file bans, not a thing it pins.

The ban list JM_BAN is written fresh for this page and is the auditor's FORBIDDEN list, class by class. It is never
loosened: the exact name `Krishna Janmashtami` and the one outbound sentence are removed by counted strips, and the words
the auditor's own sentences print (`midnight`, `Bhadrapada`, `Shravana`, `window`, `rite`, `story`, `minutes`) are
count-pinned instead of banned.

Corpus (src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition (L2106-2112), paksha (L2118-2121), Rao
Table 3 (Ashtami the 8th and 23rd tithi, L2126-2143; Rao prints Rahu as its lord, not printable), the sunrise rule
(L2374-2389), amanta against purnimanta (L2406-2419). The festival, nishita, Smarta, Mathura, dahi handi and every
custom are absent from knowledge/*.md, and Bhadrapada and Shravana there are nakshatra names, not lunar months
(data/ absent: against knowledge/*.md only). Raksha Bandhan 2027 is Tuesday 17 August 2027; the page prints that date
nowhere.
"""
from __future__ import annotations

import html as _html
import importlib.util
import json
import re
import sys
from datetime import date, datetime, time, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "krishna-janmashtami-2027"
NAME = "Krishna Janmashtami"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_EXPECTED = Path(__file__).resolve().parent / "festival_dates_expected.json"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)

# The auditor's sentences, verbatim (typographic apostrophes, as the page renders them; inline tags removed).
S1 = ("Krishna Janmashtami 2027 is on Wednesday, 25 August 2027 (Drik Panchang, New Delhi), the Ashtami of the waning "
      "fortnight.")
S2 = "Drik Panchang prints the day against Bhadrapada, the eighth tithi of the waning fortnight."
S2B = "The sunrise rule explained below gives the same Wednesday."
S3A = "Ashtami is the eighth tithi of a fortnight; in the waning fortnight it is the 23rd tithi of the lunar month."
S3B = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly "
       "12 degrees.")
S4 = ("A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that "
      "rule the tithi at Tuesday’s sunrise is Saptami, at Wednesday’s sunrise it is Ashtami, and at Thursday’s "
      "sunrise it is Navami.")
S5 = ("This site’s ephemeris reads the Ashtami as beginning on Tuesday evening, after Tuesday’s sunset, and ending on "
      "Wednesday evening, after Wednesday’s sunset; it is running through all of Wednesday’s daylight. These times are "
      "computed here, not taken from Drik Panchang; another almanac may differ by a few minutes.")
S6 = ("The Ashtami began after Tuesday’s sunrise, was running at Wednesday’s, and had ended before Thursday’s; "
      "Wednesday is the only day on which it is running at sunrise.")
S7 = ("On the night that begins on Tuesday evening the Ashtami is running through midnight; on the night that begins on "
      "Wednesday evening it has ended before midnight; this page uses the sunrise rule and no other.")
S8 = ("An almanac that does not use the sunrise rule may print a different day; this page has read Drik Panchang "
      "only, and gives its date for New Delhi.")
S9A = ("This site’s calendar follows the amanta month, which opens at the new moon. Some books count the month the "
       "other way, purnimanta, in which a month ends with the end of the waxing fortnight.")
S9B = ("The waning fortnight does not carry the same month name under the two counts: this site’s calendar names the "
       "day Shravana, the amanta name, and Drik Panchang names the same day Bhadrapada, the purnimanta name; this page "
       "follows the amanta count.")
S3 = S3A + " " + S3B
S9 = S9A + " " + S9B
C_HEAD = ("It does not give a clock time or a time window for any rite, and it does not say what the day is good "
          "for or what keeping it achieves. It tells no story of the day. This site has no sourced statement of "
          "any of these, and a time that differs by city is better read from a local panchang than from a general "
          "page.")
C_TAIL = ("The date is Drik Panchang’s for New Delhi. The Ashtami start and end are this site’s own computation, "
          "given in words")
CLOSE = C_HEAD + " " + C_TAIL + ", and the page carries 2027 only."
_FESTIVALS_SENTENCE = "For the other dates this site tracks, see the festivals page."
# The one outbound sentence (dateless; its only digits are the target's own year) and the one inbound sentence on the
# Ganesh Chaturthi 2027 page. Stripped from the ban scans by COUNT, never by a regex exemption.
_RB_SENTENCE = ('For an earlier festival of the same year, read '
                '<a href="/learn/raksha-bandhan-2027/">Raksha Bandhan 2027</a>.')
_JM_INBOUND = ('For an earlier festival of the same year, read <a href="/learn/krishna-janmashtami-2027/">'
               'Krishna Janmashtami 2027</a>.')

# The auditor's FORBIDDEN list (2026-12-16), one class per line. Written fresh for this page (see the docstring).
JM_BAN = re.compile(
    # a second date and any school or reckoning that would carry one
    r"following day|next day|smart[ah]a?\b|vaishnav|iskcon|gaudiya|sampradaya|householder|\bsects?\b|tradition"
    # a rule that decides the festival
    r"|nishita|mahanishita|nisheetha|midnight window|midnight birth|fixed by|decides|the rule is|\bmust\b"
    r"|should be observed|is required"
    # nakshatras and the Moon in a star
    r"|rohini|nakshatra|krittika|mrigashira"
    # lore and deity (the exact name is removed by a counted strip first)
    r"|krishna|vishnu|avatar|incarnation|devaki|vasudeva|kansa|yashoda|\bnanda\b|radha|gokul|vrindavan|mathura|dwarka"
    r"|flute|peacock|butter|makhan|\binfants?\b|\bchild|cradle|\bidols?\b|\bbirth|\bborn\b|bhagavata|bhagavad|\bgita\b"
    r"|dharma|human form|conquest"
    # rites, fasts and offerings
    r"|\bpuja|pooja|vrat|\bfast|upavasa|nirjala|phalahar|panchamrit|bhajan|aarti|kirtan|prasad|panjiri|dhaniya|mishri"
    r"|\bdahi\b|\bhandi\b|\bpots?\b|pyramid|grains|vegetable|parana|\bsing\b|decorate|\bswing|jhula"
    # hour and muhurta claims (`midnight`, `window`, `minutes` are count-pinned apart)
    r"|\d:\d\d|muhurat|muhurta|auspicious|best time|kaal|pradosh|madhyahna|midday|\bnoon|\bgap\b|kshaya|vriddhi"
    r"|longest|\bhours?\b|an hour|seconds?\b"
    # lords and planets
    r"|\brahu|lord of|\blords?\b|saturn|jupiter|planet|\bgraha|transit"
    # other festivals (the Raksha Bandhan sentence is removed by a counted strip first)
    r"|raksha|ganesh|nag panchami|kajari|hartalika|\bonam\b|ekadashi|guru purnima|diwali|devshayani"
    # value words and the registry's own unconfirmed claims
    r"|benefit|\bmerit|remed|blessing|every almanac|all almanacs|most almanacs|often publish two days"
    r"|both are correct"
    # the adhika month, the other month spellings and the paksha spelled as a name
    r"|adhik|intercalary|\bbhadra\b|vishti|krishna paksha|krishna ashtami",
    re.IGNORECASE,
)
_REASON = re.compile(r"because|since|hence|therefore|\bso\b|which makes", re.IGNORECASE)
_MONTHS = re.compile(r"\b(January|February|March|April|May|June|July|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")


def _jm_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "krishna-janmashtami").dates[2027]


def _jm() -> date:
    return date.fromisoformat(_jm_iso())


def _article():
    from astro_ai.learn_registry import ARTICLES

    return next(a for a in ARTICLES if a.slug == SLUG)


def _squash(html: str) -> str:
    # Inline tags vanish (so "<strong>...</strong>," and "<a>...</a>." keep their punctuation); block tags are a space.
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


def _tithi_idx(t: datetime) -> int:
    from astro_ai import chart

    return chart._tithi_at(chart.julian_day_utc(t))[0]


def _midnight(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, tzinfo=_IST)


def _noon(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, 12, tzinfo=_IST)


def _edge(lo: datetime, hi: datetime, below: int) -> datetime:
    """The instant the index leaves `below`, to under a second; the caller has asserted the brackets."""
    while (hi - lo).total_seconds() > 1:
        mid = lo + (hi - lo) / 2
        lo, hi = (mid, hi) if _tithi_idx(mid) == below else (lo, mid)
    return hi


def _sun(day: date) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *_DELHI, _IST)


def _bounds() -> tuple[datetime, datetime]:
    """(start, end) of the Ashtami, in IST, by bisection on chart._tithi_at (index 21 -> 22 at the start, 22 -> 23 at
    the end). Every bracket is asserted before bisecting: Tuesday noon is index 21 and Wednesday 00:00 is 22 (so the
    start is between them), Wednesday noon is 22 and Thursday 00:00 is 23."""
    wed = _jm()
    tue, thu = wed - timedelta(days=1), wed + timedelta(days=1)
    assert _tithi_idx(_noon(tue)) == 21 and _tithi_idx(_midnight(wed)) == 22
    assert _tithi_idx(_noon(wed)) == 22 and _tithi_idx(_midnight(thu)) == 23
    return _edge(_noon(tue), _midnight(wed), 21), _edge(_noon(wed), _midnight(thu), 22)


def _night_midpoint(day: date) -> datetime:
    """The midpoint between `day`'s sunset and the next sunrise."""
    sunset = _sun(day)[1]
    sunrise = _sun(day + timedelta(days=1))[0]
    return sunset + (sunrise - sunset) / 2


def _moon_longitude(t: datetime) -> float:
    import swisseph as swe

    from astro_ai import chart

    return chart._sid_calc_ut(chart.julian_day_utc(t), swe.MOON)[0][0]


def _moon_crosses(lo: datetime, hi: datetime, degrees: float) -> datetime:
    """The instant the sidereal Moon passes `degrees` (rising through it), to under a second."""
    assert _moon_longitude(lo) < degrees < _moon_longitude(hi)
    while (hi - lo).total_seconds() > 1:
        mid = lo + (hi - lo) / 2
        lo, hi = (mid, hi) if _moon_longitude(mid) < degrees else (lo, mid)
    return hi


def _scan_text(rendered: str) -> str:
    """Rendered or template text with the exact name removed by a COUNTED match (once, in S1), so a stray extra
    mention cannot hide behind the strip."""
    assert rendered.count(NAME) == 1
    return rendered.replace(NAME, "")


def _strip_rb(raw: str) -> str:
    """Remove the Raksha Bandhan outbound sentence by COUNT (exactly one), before squashing."""
    assert raw.count(_RB_SENTENCE) == 1
    return raw.replace(_RB_SENTENCE, "")


def _gate():
    spec = importlib.util.spec_from_file_location(
        "verify_learn_article_dates_jm", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_jm"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_jm_registry_row_is_25_august_2027_and_the_ephemeris_places_one_sunrise_inside_the_ashtami():
    from astro_ai import adhik_maas
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.lunar_dates import nija_month

    row = next(f for f in FESTIVALS if f.slug == "krishna-janmashtami")
    assert _jm_iso() == "2027-08-25" and row.rule == "Bhadrapada Krishna Ashtami"
    expected = json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["krishna-janmashtami"]
    assert expected["dates"]["2027"] == _jm_iso()
    wed = _jm()
    tue, thu = wed - timedelta(days=1), wed + timedelta(days=1)
    assert (tue.strftime("%A"), wed.strftime("%A"), thu.strftime("%A")) == ("Tuesday", "Wednesday", "Thursday")
    assert wed.strftime("%-d %B %Y") == "25 August 2027"
    start, end = _bounds()
    assert start.date() == tue and end.date() == wed
    # The bounds are the bounds: the tithi on either side of each, at +/- 2 s.
    assert _tithi_idx(start - timedelta(seconds=2)) == 21 and _tithi_idx(start + timedelta(seconds=2)) == 22
    assert _tithi_idx(end - timedelta(seconds=2)) == 22 and _tithi_idx(end + timedelta(seconds=2)) == 23
    # The auditor's measured bisection times (2026-12-16), pinned at +/- 2 s: chart._tithi_at, New Delhi, Lahiri.
    assert abs((start - datetime(2027, 8, 24, 20, 25, 10, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 8, 25, 19, 20, 26, tzinfo=_IST)).total_seconds()) <= 2
    # S5's words: it begins on Tuesday evening, AFTER Tuesday's sunset, and ends on Wednesday evening, AFTER
    # Wednesday's sunset; it covers all of Wednesday's daylight.
    assert _sun(tue)[1] < start < _midnight(wed)
    assert _sun(wed)[1] < end < _midnight(thu)
    assert start < _sun(wed)[0] and _sun(wed)[1] < end
    # The margins are wider than "a few minutes" (S5's caveat): 1 h 33 min and 29 min.
    assert timedelta(minutes=90) < start - _sun(tue)[1] < timedelta(minutes=96)
    assert timedelta(minutes=28) < end - _sun(wed)[1] < timedelta(minutes=31)
    # The tithi at each sunrise (S4), and exactly one sunrise instant inside the Ashtami (S6's premise).
    assert [_tithi_idx(_sun(d)[0]) for d in (tue, wed, thu)] == [21, 22, 23]
    assert [d for d in (tue, wed, thu) if start <= _sun(d)[0] <= end] == [wed]
    # The auditor's sunrise and sunset clock times, as data only (never printed).
    assert [_sun(d)[0].strftime("%H:%M:%S") for d in (tue, wed, thu)] == ["05:54:44", "05:55:15", "05:55:46"]
    assert [_sun(d)[1].strftime("%H:%M:%S") for d in (tue, wed, thu)] == ["18:52:08", "18:51:05", "18:50:01"]
    # DATA: noon gives Wednesday too (the sunrise rule and the noon reading agree).
    assert [_tithi_idx(_noon(d)) for d in (tue, wed, thu)] == [21, 22, 23]
    # Controls: Tuesday's and Thursday's sunrises are outside the Ashtami.
    assert not (start <= _sun(tue)[0] <= end) and not (start <= _sun(thu)[0] <= end)
    # S7's facts, measured and never printed as a rule: Ashtami is running at clock midnight, and at the midpoint of
    # the night, that begins on Tuesday evening, and has ended before both on the night that begins on Wednesday.
    assert _tithi_idx(_midnight(wed)) == 22 and _tithi_idx(_midnight(thu)) == 23
    assert _tithi_idx(_night_midpoint(tue)) == 22 and _tithi_idx(_night_midpoint(wed)) == 23
    assert _midnight(wed) < _night_midpoint(tue) < _midnight(wed) + timedelta(hours=1)
    assert _midnight(thu) < _night_midpoint(wed) < _midnight(thu) + timedelta(hours=1)
    # Control: the night before (begins Monday) holds no Ashtami, so the Tuesday-night sentence is not vacuous.
    assert _tithi_idx(_midnight(tue)) == 21 and _tithi_idx(_night_midpoint(tue - timedelta(days=1))) == 21
    # DATA pins, never asserted on the page: no Adhika month in 2027 or 2028, and 25 August is in amanta Shravana
    # (S9b), which Drik prints as the purnimanta name Bhadrapada.
    assert adhik_maas.intercalary_months(2027) == () and adhik_maas.intercalary_months(2028) == ()
    month = nija_month(2027, "Shravana")
    assert (month.start, month.end) == (date(2027, 8, 3), date(2027, 8, 31))
    assert month.start <= wed <= month.end
    # DATA only, never printed (its tie to the festival is not in the corpus): the Moon is in Rohini from Wednesday
    # 12:28:16 to Thursday 11:42:41 (sidereal 40 to 53 deg 20'), and at the Tuesday-night midpoint it is not.
    rohini_in = _moon_crosses(datetime.combine(wed, time(6), _IST), datetime.combine(wed, time(18), _IST), 40.0)
    rohini_out = _moon_crosses(datetime.combine(thu, time(6), _IST), datetime.combine(thu, time(18), _IST),
                               40.0 + 40.0 / 3)
    assert abs((rohini_in - datetime(2027, 8, 25, 12, 28, 16, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((rohini_out - datetime(2027, 8, 26, 11, 42, 41, tzinfo=_IST)).total_seconds()) <= 2
    assert _moon_longitude(_night_midpoint(tue)) < 40.0
    assert 40.0 < _moon_longitude(_night_midpoint(wed)) < 40.0 + 40.0 / 3


def test_jm_page_states_each_auditor_sentence_once_and_s1_s7_and_s8_stand_alone(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    template = _visible_template_text()
    assert re.search(r'<article[^>]*speakable-body', html)
    for name, sentence in (("S1", S1), ("S2", S2), ("S2b", S2B), ("S3a", S3A), ("S3b", S3B), ("S4", S4), ("S5", S5),
                           ("S6", S6), ("S7", S7), ("S8", S8), ("S9a", S9A), ("S9b", S9B)):
        assert text.count(sentence) == 1, name
        assert template.count(sentence) == 1, name
    paragraphs = [_html.unescape(_squash(p)).strip() for p in re.findall(r"<p>(.*?)</p>", _article_element(html),
                                                                       flags=re.S)]
    # S1, S7 and S8 are the WHOLE text of their own paragraph, S7 with no leading connective.
    assert paragraphs.count(S1) == 1 and paragraphs.count(S7) == 1 and paragraphs.count(S8) == 1
    assert not S7.startswith(("So ", "And ", "But ", "Because ", "Since ", "Therefore ", "Also "))
    for name, sentence in (("S2", S2), ("S2b", S2B), ("S3", S3), ("S4", S4), ("S5", S5), ("S6", S6), ("S9", S9)):
        assert paragraphs.count(sentence) == 1, name
    # S7 is neither merged into S6's paragraph nor into S8's.
    assert not any(S6 in p and S7 in p for p in paragraphs) and not any(S7 in p and S8 in p for p in paragraphs)
    # Order of the reckoning: S4 < S5 < S6 < S7 < S8 < S9a.
    assert [text.index(s) for s in (S4, S5, S6, S7, S8, S9A)] == sorted(text.index(s) for s in (S4, S5, S6, S7, S8, S9A))
    assert text.index(S1) < text.index(S2) < text.index(S2B) < text.index(S3A) < text.index(S4)
    # The closing callout: the no-give block, the festivals sentence, then the Raksha sentence, in that order.
    closing = [p for p in paragraphs if p.startswith("It does not give a clock time")]
    assert len(closing) == 1
    assert closing[0] == (CLOSE + " " + _FESTIVALS_SENTENCE + " For an earlier festival of the same year, "
                          "read Raksha Bandhan 2027.")
    # S1 is the whole of its paragraph, on ONE physical line carrying the date and no other festival name (the date
    # gate attributes a date by its source line first, then its block).
    lines = [ln for ln in _template_nocomment().splitlines() if "25 August" in ln]
    assert len(lines) == 1 and lines[0].strip() == (
        '<p>Krishna Janmashtami 2027 is on <strong>Wednesday, 25 August 2027 (Drik Panchang, New Delhi)</strong>, '
        'the Ashtami of the waning fortnight.</p>')
    assert "Raksha" not in lines[0] and "Ganesh" not in lines[0]
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph would not count.
    assert (S7 + " More.") not in paragraphs and (S8 + " More.") not in paragraphs and ("So " + S7) not in paragraphs
    assert "12 degrees" in text and "a tithi can span two civil days" in text
    # The date gate reads the page as a strict one-source page: Drik's date is the registry's, with no source added.
    gate = _gate()
    assert gate.is_strict(Path(f"{SLUG}.html"))
    assert gate.SOURCES["krishna janmashtami"].date_for(2027) == _jm()
    assert gate.SOURCES["janmashtami"].date_for(2027) == _jm()
    # No source was added or computed for this page: both keys resolve to the festival registry itself.
    assert isinstance(gate.SOURCES["krishna janmashtami"], gate.RegistrySource)
    assert isinstance(gate.SOURCES["janmashtami"], gate.RegistrySource)


def test_jm_no_sentence_naming_tuesday_or_thursday_carries_a_reason_and_the_page_has_none(client):
    text = _text(client)
    # Tuesday is named in S4, S5 (twice), S6 and the disclosure S7; Thursday in S4 and S6 only.
    assert text.count("Tuesday") == S4.count("Tuesday") + S5.count("Tuesday") + S6.count("Tuesday") \
        + S7.count("Tuesday") == 5
    assert text.count("Thursday") == S4.count("Thursday") + S6.count("Thursday") == 2
    # The auditor's rule: no reason word in ANY sentence naming Tuesday or Thursday (no carve-out: S6 has no "So").
    sentences = [s for s in re.split(r"(?<=[.])\s+", text) if "Tuesday" in s or "Thursday" in s]
    # S4 (its second sentence), S5 (its first), S6 and S7.
    assert len(sentences) == 4
    for s in sentences:
        assert not _REASON.search(s), s
    # And none anywhere on the page, the template or the registry entry (S9b carries none: it has no "so").
    assert not _REASON.search(text)
    assert not _REASON.search(_visible_template_text())
    assert not _REASON.search(_registry_text())
    # Sunrise rule: S7 and S8 name it and no school; S2b, S4 and S6 are the ones that say it decides the day.
    assert text.count("sunrise rule") == 3 and S2B.count("sunrise rule") + S7.count("sunrise rule") \
        + S8.count("sunrise rule") == 3
    # Controls: the pattern catches what the auditor forbids.
    assert _REASON.search("The Ashtami runs through Tuesday night because it began early.")
    assert _REASON.search("So the Ashtami ends on Thursday.") and _REASON.search("which makes Tuesday")
    assert _REASON.search("since Tuesday") and _REASON.search("hence Thursday") and _REASON.search("therefore")


def test_jm_only_25_august_and_2027_and_the_four_numbers_and_no_clock_time_or_duration_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert not re.search(r"\bAugust \d{1,2}\b", body), where
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        assert not re.search(r"\d:\d\d", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b\d+\s*(minutes?|hours?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\bhours?\b|an hour|about \d|\b17\b|\b24\b|\b26\b|\b2[0-9]:", body, re.IGNORECASE), where
        assert not _MONTHS.search(body), where
        assert not re.search(r"22 hours|following day|next day|20:25|19:20|8:25|7:20", body), where
        # Weekdays: only the three the auditor allows.
        assert {d for d in _WEEKDAYS if d in body} == {"Tuesday", "Wednesday", "Thursday"}, where
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b(\d{1,2}) August\b", body)) == {"25"}, where
    # The one August: S1 only, on the page; the registry carries it in its own summary, SEO fields and FAQ 1.
    assert text.count("August") == 1 and S1.count("August") == 1
    assert text.count("25 August") == 1 and template.count("25 August") == 1
    # "a few minutes" is S5's own caveat, the only quantity word of time, and it carries no digit.
    assert text.count("a few minutes") == 1 and template.count("a few minutes") == 1
    assert len(re.findall(r"\bminutes?\b", text)) == 1 and len(re.findall(r"\bminutes?\b", registry)) == 1
    # The numbers on the page: the day, the year, the 23rd tithi and the 12 degrees. "eighth" is spelled, so no 8.
    assert set(re.findall(r"\d+", text)) == {"25", "2027", "23", "12"}
    assert set(re.findall(r"\d+", template)) == {"25", "2027", "23", "12"}
    assert set(re.findall(r"\d+", registry)) == {"25", "2027"}
    # Controls.
    assert re.search(r"\d:\d\d", "begins at 20:25") and re.search(r"\b\d+\s*(minutes?|hours?)\b", "about 22 hours")
    assert re.search(r"about \d", "about 22 hours") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 8 pm", re.IGNORECASE)
    assert set(re.findall(r"\b(\d{1,2}) August\b", "25 August and 24 August")) == {"25", "24"}
    assert _MONTHS.search("17 September") and _MONTHS.search("in July") and not _MONTHS.search("25 August")


def test_jm_the_exact_name_and_the_month_names_and_the_words_are_counted(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template)):
        assert body.count(NAME) == 1, where
        assert body.count("Krishna") == 1 and body.count("Janmashtami") == 1, where
        # The exact counts the final page produces, pinned exactly (not <=).
        assert body.count("Bhadrapada") == 2 and body.count("Shravana") == 1, where
        assert body.count("Ashtami") == 7 and body.count("Saptami") == 1 and body.count("Navami") == 1, where
        assert body.count("waning fortnight") == 4 and body.count("fortnight") == 6, where
        assert body.count("amanta") == 3 and body.count("purnimanta") == 2, where
        assert body.count("sunrise") == 11 and body.count("sunset") == 2 and body.count("evening") == 4, where
        assert body.count("daylight") == 1, where
        assert body.count("Delhi") == body.count("New Delhi") == 3, where
        assert body.count("clock time") == 2 and body.count("window") == 1, where
        assert body.count("Raksha Bandhan") == 1, where
        assert body.count("rite") == 1 and body.count("story") == 1, where
        # "midnight" is S7's alone, exactly twice, and "night" is S7's alone too (no night anywhere else).
        assert body.count("midnight") == 2 == S7.count("midnight"), where
        assert body.replace(S7, "").count("midnight") == 0, where
        assert len(re.findall(r"\bnight\b", body)) == len(re.findall(r"\bnight\b", S7)) == 2, where
    assert text.count("Bhadrapada") == S2.count("Bhadrapada") + S9B.count("Bhadrapada") == 2
    assert text.count("Shravana") == S9B.count("Shravana") == 1
    assert text.count("Krishna") == S1.count("Krishna") == 1
    # Registry entry: the month names appear only in the FAQ answers (S1, S2), never in a title, summary or SEO field.
    a = _article()
    assert registry.count("Krishna") == 6 and registry.count("Bhadrapada") == 1 and registry.count("Shravana") == 0
    assert registry.count("midnight") == 2 == S7.count("midnight") and a.faqs[1]["a"].count("midnight") == 2
    assert a.faqs[0]["a"].count("Bhadrapada") == 1
    for field in (a.title, a.summary, a.seo_title, a.seo_description, a.faqs[0]["q"], a.faqs[1]["q"], a.faqs[2]["q"]):
        assert "Bhadrapada" not in field and "Shravana" not in field and "midnight" not in field
    for body in (text, template, registry):
        assert body.count("Delhi") == body.count("New Delhi") >= 1
    # The paksha is "the waning fortnight" everywhere, never the name Drik's label carries.
    for body in (text, template, registry):
        assert not re.search(r"Krishna (paksha|Ashtami)|Krishna Paksha", body)
    assert SLUG.startswith("krishna-janmashtami-")
    # Control: a stray extra "midnight" would fail the count rather than hide.
    assert (text + " at midnight").count("midnight") == 3 != 2


def test_jm_banned_words_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _scan_text(_html.unescape(_squash(_strip_rb(_article_element(_page(client))))))
    template = _scan_text(_html.unescape(_squash(_strip_rb(_template_nocomment()))))
    registry = _registry_text()
    assert registry.count(NAME) == 6
    registry = registry.replace(NAME, "")
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        found = JM_BAN.search(body)
        assert not found, (where, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
    # Survivor controls: the words the page DOES print are not caught by the ban.
    for survivor in ("Ashtami", "Saptami", "Navami", "Bhadrapada", "Shravana", "Tuesday", "Wednesday", "Thursday",
                     "evening", "sunset", "sunrise", "daylight", "ephemeris", "amanta", "purnimanta", "Moon", "Sun",
                     "Drik Panchang", "New Delhi", "waning fortnight", "sunrise rule", "a few minutes", "uses",
                     "midnight", "window", "rite", "story", "clock time", "time window", "good for", "achieves",
                     "new moon", "waxing fortnight", "festivals", "2027", "12 degrees", "longitudes", "civil days"):
        assert not JM_BAN.search(survivor), survivor
        assert survivor in (rendered + " " + registry), survivor
    # Positive controls: each class of the auditor's FORBIDDEN list is caught.
    for written in ("the following day", "next day", "Smarta", "Smartha", "Vaishnava", "Vaishnav", "ISKCON", "Gaudiya",
                    "sampradaya", "a householder", "a sect", "tradition", "nishita", "Mahanishita", "nisheetha",
                    "midnight window", "midnight birth", "fixed by", "decides", "the rule is", "must", "should be observed",
                    "is required", "Rohini", "nakshatra", "Krittika", "Mrigashira", "Krishna", "Vishnu", "an avatar",
                    "incarnation", "Devaki", "Vasudeva", "Kansa", "Yashoda", "Nanda", "Radha", "Gokul", "Vrindavan",
                    "Mathura", "Dwarka", "a flute", "peacock", "butter", "makhan", "an infant", "a child", "cradle",
                    "an idol", "the birth", "was born", "Bhagavata", "Bhagavad", "the Gita", "dharma", "human form",
                    "conquest", "a puja", "pooja", "vrat", "a fast", "fasting", "upavasa", "nirjala", "phalahar",
                    "panchamrit", "bhajan", "aarti", "kirtan", "prasad", "panjiri", "dhaniya", "mishri", "dahi",
                    "handi", "a pot", "human pyramid", "grains", "vegetable", "parana", "to sing", "decorate", "swing",
                    "jhula", "at 20:25", "muhurat", "muhurta", "auspicious", "best time", "kaal", "pradosh", "madhyahna",
                    "midday", "at noon", "a gap", "kshaya", "vriddhi", "longest", "2 hours", "an hour", "seconds",
                    "Rahu", "lord of", "the lord", "Saturn", "Jupiter", "a planet", "graha", "transit", "Raksha Bandhan",
                    "Ganesh Chaturthi", "Nag Panchami", "Kajari Teej", "Hartalika", "Onam", "Aja Ekadashi", "Guru Purnima",
                    "Diwali", "Devshayani", "a benefit", "merit", "a remedy", "a blessing", "every almanac",
                    "all almanacs", "most almanacs", "often publish two days", "both are correct", "Adhika Shravana",
                    "intercalary", "Bhadra", "Vishti", "Krishna paksha", "Krishna Ashtami"):
        assert JM_BAN.search(written), written
    # `\b` bounds keep the substring hazards from false positives: the page's own words must not trip them.
    for safe in ("potential", "single", "consistent", "sector", "borne", "handing", "afternoon", "mustard", "bornite"):
        assert not JM_BAN.search(safe), safe
    # The name strip is counted: a second mention fails the count rather than hiding behind the strip.
    try:
        _scan_text(f"{NAME} and {NAME} again")
    except AssertionError:
        pass
    else:
        raise AssertionError("a second mention of the name must fail the counted strip")
    # So is the Raksha strip: a second copy of the sentence fails rather than hiding behind the strip.
    try:
        _strip_rb(_RB_SENTENCE + " " + _RB_SENTENCE)
    except AssertionError:
        pass
    else:
        raise AssertionError("a second copy of the Raksha sentence must fail the counted strip")


def test_jm_s5_s6_and_s7_carry_the_pins_that_keep_the_evening_claim_true(client):
    text = _text(client)
    # S5 names evening and sunset, and the margins measured above are wider than "a few minutes".
    assert "after Tuesday’s sunset" in S5 and "after Wednesday’s sunset" in S5
    assert text.count("after Tuesday’s sunset") == 1 and text.count("after Wednesday’s sunset") == 1
    assert "Tuesday evening" in S5 and "Wednesday evening" in S5
    assert not re.search(r"\d", S5) and "most of" not in S5 and "hours" not in S5 and "early hours" not in text
    assert text.count("a few minutes") == 1 and S5.count("a few minutes") == 1
    # "it is running through all of Wednesday's daylight": once, in S5.
    assert text.count("daylight") == 1 == S5.count("daylight")
    # S6 starts "The Ashtami began" (no "So"); S7 starts "On the night" (no connective), and neither has a digit.
    assert S6.startswith("The Ashtami began") and S7.startswith("On the night")
    assert not re.search(r"\d", S6) and not re.search(r"\d", S7)
    assert not S6.startswith(("So ", "And ", "But ")) and not S7.startswith(("So ", "And ", "But "))
    # S7's claim is the two-night disclosure and the sunrise rule, and S8 names no school and no date.
    assert S7.count("Tuesday") == 1 and S7.count("Wednesday") == 1 and "Thursday" not in S7
    assert not re.search(r"\d", S8) and not re.search(r"Smarta|Vaishnava|ISKCON|Gujarat", S8)
    assert "Drik Panchang only" in S8 and "may print a different day" in S8
    # S9b carries no digit and no date; it names the amanta and the purnimanta name.
    assert not re.search(r"\d", S9B) and "August" not in S9B
    # Controls: the wrong words are not on the page.
    for wrong in ("early hours", "before sunrise", "most of", "hours", "at sunset", "after sunset", "Smarta"):
        assert wrong not in text, wrong


def test_jm_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert a.seo_title == "Krishna Janmashtami 2027: Date, 25 August"
    assert a.seo_description == ("Krishna Janmashtami 2027 is on Wednesday, 25 August (Drik Panchang, New Delhi), the "
                                 "Ashtami of the waning fortnight. How the date is reckoned.")
    assert a.title == "Krishna Janmashtami 2027: Date, How It Is Reckoned, Which Day"
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    assert a.related == ("raksha-bandhan-2027", "ganesh-chaturthi-2027", "vivah-muhurat-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    assert a.summary == ("Krishna Janmashtami 2027 is on Wednesday, 25 August 2027 (Drik Panchang, New Delhi), against "
                         "an Ashtami. This page states the date, how it is reckoned, and which day the Ashtami belongs "
                         "to, with no clock time and no time window.")
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert q1["q"] == "When is Krishna Janmashtami in 2027?"
    assert q2["q"] == "Which day is the Ashtami day in 2027, Tuesday, Wednesday or Thursday?"
    assert q3["q"] == "What does this page not give?"
    # The FAQ answers are the auditor's sentences concatenated verbatim, so no unaudited sentence enters JSON-LD.
    assert q1["a"] == (S1 + " " + S2).replace("’", "'")
    # Q2 carries S7 as well (the Tuesday-night disclosure): a rich result that answers a question naming Tuesday must
    # not hide the one caveat that matters.
    assert q2["a"] == (S4 + " " + S5 + " " + S6 + " " + S7).replace("’", "'")
    assert q3["a"] == (C_HEAD + " " + C_TAIL + ".").replace("’", "'")
    assert q3["a"].startswith("It does not give a clock time or a time window for any rite")
    for f in a.faqs:
        assert "2026" not in f["a"] and "2028" not in f["a"] and "Rohini" not in f["a"] and "Smarta" not in f["a"]
    # No FAQ answer is a duplicate of another article's.
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not any(f["a"] in others for f in a.faqs)
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence. `observance_window` is
    # deliberately not in this loop: it is the single token "nishita (midnight)", pinned by the word list below.
    row = next(f for f in FESTIVALS if f.slug == "krishna-janmashtami")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    assert n_sentences >= 8
    for word in ("makhan", "dhaniya", "panjiri", "bhagavata", "nishita", "smarta", "vaishnava"):
        assert word not in page, word
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert [x.slug for x in ARTICLES if x.slug.startswith("krishna-janmashtami")] == [SLUG]


def test_jm_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Krishna Janmashtami 2027" in r.text


def test_jm_ganesh_page_links_to_this_one_and_the_edge_reaches_the_sitemap_and_index(client):
    src = (_TEMPLATES / "ganesh-chaturthi-2027.html").read_text(encoding="utf-8")
    assert src.count(_JM_INBOUND) == 1
    assert src.count(f'href="/learn/{SLUG}/"') == 1
    assert src.count("Krishna Janmashtami") == 1
    assert not re.search(r"\d", _JM_INBOUND.replace("2027", "").replace("-", ""))
    assert "because" not in _JM_INBOUND.lower()
    visible = _html.unescape(_squash(re.sub(r"\{#.*?#\}", "", src, flags=re.S)))
    # The host keeps its own claims: its name count and its one September date (4), and it prints no August date.
    assert visible.count("Ganesh Chaturthi") == 2
    assert set(re.findall(r"\b(\d{1,2}) September\b", visible)) == {"4"}
    assert "August" not in visible
    host = client.get("/learn/ganesh-chaturthi-2027/")
    assert host.status_code == 200 and f'href="/learn/{SLUG}/"' in host.text
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text
    # The page itself never links Ganesh in its body (that would print or imply a September date); only the
    # related-reading cards, which carry a category and a title and sit outside <article>, name it.
    assert "ganesh" not in _article_element(_page(client)).lower()


def test_jm_the_festivals_card_links_here_and_the_year_blind_shadow_is_pinned(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for, window_end
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "krishna-janmashtami")
    assert learn_article_for(row).slug == SLUG
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 3, 1))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text
    # The card enters the window on 2027-02-01 and carries the registry's own (unsourced, #1764) copy above the link.
    assert window_end(date(2027, 1, 31)) < _jm() <= window_end(date(2027, 2, 1))
    # A SHADOW, recorded and pinned (docs/decisions/2026-12-16-1749-krishna-janmashtami-2027.md): `learn_article_for`
    # matches by slug prefix only, so from 2028-02-01 to 2028-08-13 the card carries the 2028 date and still links THIS
    # page, which carries 2027 only. A change to the shadow is a red test.
    assert row.dates[2028] == "2028-08-13" and row.dates[2026] == "2026-09-04"
    assert window_end(date(2028, 1, 31)) < date(2028, 8, 13) <= window_end(date(2028, 2, 1))
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 3, 1))
    r = client.get("/festivals")
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert r.status_code == 200 and f"/learn/{SLUG}/" not in r.text


def test_jm_the_hero_is_abstract_fourteen_ticks_and_one_gold_eighth(client):
    import math

    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg and 'id="title-jm27"' in svg
    assert "<text" not in svg and "<image" not in svg
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("snake", "serpent", "coil", "wave", "lotus", "flame", "lamp", "moon", "crescent", "figure", "text",
                 "image", "animal", "planet", "flute", "peacock", "feather", "cradle", "face", "deity"):
        assert word not in visible, word
    plain = re.search(r"<!-- Fourteen ticks -->\s*<g[^>]*>(.*?)</g>", svg, flags=re.S)
    eighth = re.search(r"<!-- The eighth tick -->\s*(<path [^>]*/>)", svg, flags=re.S)
    assert plain and eighth
    assert len(re.findall(r"<path ", plain.group(1))) == 14 and 'stroke="#C8A44D"' in eighth.group(1)
    assert 'stroke-width="4"' in eighth.group(1) and "#C8A44D" not in plain.group(1)
    assert svg.count('stroke="#C8A44D"') == 2  # the disc rim and the one gold tick; no second gold tick.

    # Geometry, derived rather than typed: fifteen ticks at 24 degrees apart (clockwise from the top), the EIGHTH
    # (index 7, 168 degrees) the long gold one, so the plain group holds the other fourteen angles.
    def tick(d: str) -> tuple[float, float]:
        x1, y1, x2, y2 = map(float, re.findall(r"-?\d+\.?\d*", d))
        angle = math.degrees(math.atan2(x1 - 160, 160 - y1)) % 360
        return angle, math.hypot(x2 - x1, y2 - y1)

    plain_ticks = [tick(d) for d in re.findall(r'<path d="([^"]+)"', plain.group(1))]
    gold_angle, gold_len = tick(re.search(r'd="([^"]+)"', eighth.group(1)).group(1))
    assert abs(gold_angle - 7 * 24) < 0.5
    assert sorted(round(a / 24) for a, _ in plain_ticks) == [k for k in range(15) if k != 7]
    assert all(abs(a - round(a / 24) * 24) < 0.5 for a, _ in plain_ticks)
    assert all(length < gold_len for _, length in plain_ticks)
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)


def test_jm_body_links_exactly_the_hub_the_panchang_and_raksha_and_nothing_electional(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang", "/learn/raksha-bandhan-2027/"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 1
    # The Raksha sentence is pinned once in the source and carries no digit but the target's own year.
    assert _template_source().count(_RB_SENTENCE) == 1
    assert not re.search(r"\d", _RB_SENTENCE.replace("2027", "").replace("-", ""))
    assert "because" not in _RB_SENTENCE.lower() and "17 August" not in _RB_SENTENCE
    assert _html.unescape(_squash(html)).count("Raksha Bandhan") == 1
    # No Ganesh link, no electional or graha page: the auditor forbids bridging.
    low = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "jupiter", "manglik", "abujha", "griha", "wedding", "ganesh"):
        assert word not in low, word
