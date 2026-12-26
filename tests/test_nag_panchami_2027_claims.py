"""#1749 (slice 17): /learn/nag-panchami-2027/ states one date, a source, a computed Panchami window in words, the
sunrise rule that gives Friday, one disclosed Saturday sentence and one disclosed Gujarat sentence, and nothing else.

The date is NOT retyped here: Nag Panchami is read from `festival_registry` (Drik Panchang, New Delhi) and
cross-checked against `tests/festival_dates_expected.json` and `chart._tithi_at`. The weekdays are computed. The
Panchami start and end are bisected from `chart._tithi_at` (0-based index: 3 Chaturthi, 4 Panchami, 5 Shashti, 19 Krishna
Panchami). Measured 2026-12-15 (New Delhi, Lahiri): start Friday 2027-08-06 02:27:56 IST, end Saturday 2027-08-07
00:23:23 IST; sunrises Thursday 05:44:26, Friday 05:45:00, Saturday 05:45:34; Friday's sunset 19:08:53; tithi at those
sunrises 3 / 4 / 5. Exactly one sunrise (Friday's) falls inside the Panchami. The page prints no clock time and no
duration.

ASTRO-AUDITOR RULING 2026-12-15, CLEAR-WITH-DISCLOSURE: sentences S1-S9 (S2b included) are the auditor's, pinned
verbatim here (the page writes the apostrophe as &rsquo;, house style). S1, S7 and S8 each stand alone in a paragraph.
S7 is the Saturday disclosure (no leading connective, no reason word); S8 is the only Gujarat text.

THE GUJARAT DATE. Drik Panchang also prints Sunday 22 August 2027 for Gujarat. That date is Drik's, REPRODUCED for
2026-2028 by the madhyahna resolver in scripts/verify_learn_article_dates.py (tests/test_learn_article_dates_gujarat.py);
it is NOT a result of the sunrise rule and the page never says so: S7's "sunrise rule and no other" governs the New
Delhi date only. The tithi data pinned below (Sunday's sunrise is Krishna Panchami) are measured facts about 22 August.

The ban list NP_BAN is written fresh for this page and is the auditor's FORBIDDEN list, class by class. It is never
loosened: the exact name `Nag Panchami` and the one outbound sentence are removed by counted strips, and the words the
auditor's own sentences print (`rite`, `story`, `minutes`) are count-pinned instead of banned.

Corpus (src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition (L2106-2112), paksha (L2118-2121), Rao
Table 3 (Panchami the 5th and 20th tithi, L2126-2143), the sunrise rule (L2374-2389), amanta against purnimanta
(L2406-2419). The festival, Shravana as a lunar month name, Gujarat and every custom are absent from knowledge/*.md
(data/ absent: against knowledge/*.md only). Raksha Bandhan 2027 is Tuesday 17 August 2027 (the Purnima that closes the
same Shravana bright fortnight); the page prints that date nowhere.
"""
from __future__ import annotations

import html as _html
import importlib.util
import json
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "nag-panchami-2027"
NAME = "Nag Panchami"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_EXPECTED = Path(__file__).resolve().parent / "festival_dates_expected.json"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)

# The auditor's sentences, verbatim (typographic apostrophes, as the page renders them; inline tags removed).
S1 = ("Nag Panchami 2027 is on Friday, 6 August 2027 (Drik Panchang, New Delhi), the Panchami of Shravana’s bright "
      "fortnight.")
S2 = "Drik Panchang prints the day against Shravana, Shukla Panchami."
S2B = "The sunrise rule explained below gives the same Friday."
S3A = "Panchami is the fifth tithi of the waxing, Shukla, fortnight."
S3B = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly "
       "12 degrees.")
S4 = ("A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that "
      "rule the tithi at Thursday’s sunrise is Chaturthi, at Friday’s sunrise it is Panchami, and at Saturday’s "
      "sunrise it is Shashti.")
S5 = ("This site’s ephemeris reads the Panchami as beginning in the early hours of Friday, before sunrise, and ending "
      "in the early hours of Saturday, before sunrise; it is running through all of Friday’s daylight. These times "
      "are computed here, not taken from Drik Panchang; another almanac may differ by a few minutes.")
S6 = ("The Panchami began after Thursday’s sunrise, was running at Friday’s, and had ended before Saturday’s; Friday "
      "is the only day on which it is running at sunrise.")
S7 = ("The Panchami also runs into the early hours of Saturday, before Saturday’s sunrise; this page uses the sunrise "
      "rule and no other.")
S8 = ("Drik Panchang also prints Sunday, 22 August 2027 as the date for Gujarat, where it counts the month from new "
      "moon to new moon and gives the day as the fifth tithi of the waning fortnight of Shravana; this page gives the "
      "New Delhi date.")
S9A = ("This site’s calendar follows the amanta month, which opens at the new moon. Some books count the month the "
       "other way, purnimanta, in which a month ends with the end of the waxing fortnight.")
S9B = ("On this site’s reading of the two month-end conventions, the waxing fortnight carries the same month name under both counts, so Shravana Shukla Panchami is the same "
       "day under either; this page follows the amanta count.")
S3 = S3A + " " + S3B
S9 = S9A + " " + S9B
C_HEAD = ("It does not give a clock time or a time window for any rite, and it does not say what the day is good "
          "for or what keeping it achieves. It tells no story of the day. This site has no sourced statement of "
          "any of these, and a time that differs by city is better read from a local panchang than from a general "
          "page.")
C_TAIL = "The date is Drik Panchang’s for New Delhi. The Panchami start and end are this site’s own computation, given in words"
CLOSE = C_HEAD + " " + C_TAIL + ", and the page carries 2027 only."
_FESTIVALS_SENTENCE = "For the other dates this site tracks, see the festivals page."
# The one outbound sentence (dateless; its only digits are the target's own year) and the one inbound sentence on
# the Raksha Bandhan 2027 page. Stripped from the ban scans by COUNT, never by a regex exemption.
_RB_SENTENCE = ('For the Purnima that closes the same bright fortnight, read '
                '<a href="/learn/raksha-bandhan-2027/">Raksha Bandhan 2027</a>.')
_NP_INBOUND = ('For the Panchami of the same bright fortnight, read <a href="/learn/nag-panchami-2027/">'
               'Nag Panchami 2027</a>.')

# The auditor's FORBIDDEN list (2026-12-15), one class per line. Written fresh for this page (see the docstring).
NP_BAN = re.compile(
    # any clock time or duration word (the S5 "a few minutes" is count-pinned apart; "hours" is banned except in the
    # auditor's own "early hours", whose count is pinned), and the begin-day vocabulary
    r"\d:\d\d|(?<!early )\bhours?\b|midnight|sunset|\bnoon|midday|\bgap\b|kshaya|vriddhi|most of|pradosh|an hour"
    # snakes and nagas (the exact name is removed by a counted strip first)
    r"|snake|serpent|cobra|\bnagas?\b|\bnag\b|nag pancham|shesha|sheshnag|ananta|vasuki|takshak|karkotak|kaliya"
    r"|garuda|parikshit|janamejaya|\brahu|\bketu|ka+l+a? sarp|dosh|ashlesha|nakshatra"
    # rites, offerings and customs
    r"|\bmilk|anthill|bamboo|haldi|durva|lotus|worship|\bpuja|pooja|\bfast|offering|\brites\b|ritual|custom|tradition"
    # the monsoon and farming rationale
    r"|monsoon|\brain|flood|\bfields?\b|burrow|digging|plough"
    # Jupiter, the planets and lords
    r"|jupiter|brihaspati|mercury|\blords?\b|planet|\bgraha"
    # deities
    r"|krishna|shiva|vishnu"
    # the other months, the adhika month, other festivals
    r"|bhadrapada|\bonam\b|adhik|intercalary|fifteen days|a fortnight later"
    r"|raksha|janmashtami|ganesh|guru purnima|dattatreya|\bgita\b|diwali|holi\b|devshayani|ekadashi"
    # value words and claims
    r"|auspicious|benefit|\bmerit|remed|blessing|every (almanac|reckoning)|only rule|sunrise rule is the only",
    re.IGNORECASE,
)
_REASON = re.compile(r"because|since|hence|therefore|\bso\b|which makes", re.IGNORECASE)


def _np_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "nag-panchami").dates[2027]


def _np() -> date:
    return date.fromisoformat(_np_iso())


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
    """(start, end) of the Panchami, in IST, by bisection on chart._tithi_at (index 3 -> 4 at the start, 4 -> 5 at the
    end). Every bracket is asserted before bisecting: Friday 00:00 is index 3 and Friday noon 4 (so the start is
    between them), Saturday 00:00 is 4 and Saturday noon is 5."""
    fri = _np()
    sat = fri + timedelta(days=1)
    assert _tithi_idx(_midnight(fri)) == 3 and _tithi_idx(_noon(fri)) == 4
    assert _tithi_idx(_midnight(sat)) == 4 and _tithi_idx(_noon(sat)) == 5
    return _edge(_midnight(fri), _noon(fri), 3), _edge(_midnight(sat), _noon(sat), 4)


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
        "verify_learn_article_dates_np", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_np"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_np_registry_row_is_6_august_2027_and_the_ephemeris_places_one_sunrise_inside_the_panchami():
    from astro_ai import adhik_maas
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.lunar_dates import nija_month, shukla_tithi_date

    row = next(f for f in FESTIVALS if f.slug == "nag-panchami")
    assert _np_iso() == "2027-08-06" and row.rule == "Shravana Shukla Panchami"
    expected = json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["nag-panchami"]
    assert expected["dates"]["2027"] == _np_iso()
    fri = _np()
    thu, sat = fri - timedelta(days=1), fri + timedelta(days=1)
    assert (thu.strftime("%A"), fri.strftime("%A"), sat.strftime("%A")) == ("Thursday", "Friday", "Saturday")
    assert fri.strftime("%-d %B %Y") == "6 August 2027"
    start, end = _bounds()
    assert start.date() == fri and end.date() == sat
    # The bounds are the bounds: the tithi on either side of each.
    assert _tithi_idx(start - timedelta(seconds=2)) == 3 and _tithi_idx(start + timedelta(seconds=2)) == 4
    assert _tithi_idx(end - timedelta(seconds=2)) == 4 and _tithi_idx(end + timedelta(seconds=2)) == 5
    # "in the early hours of Friday, before sunrise" and "in the early hours of Saturday, before sunrise".
    assert _midnight(fri) + timedelta(hours=2) < start < _midnight(fri) + timedelta(hours=3)
    assert _midnight(sat) < end < _midnight(sat) + timedelta(hours=1)
    assert start < _sun(fri)[0] and end < _sun(sat)[0]
    # "it is running through all of Friday's daylight": it starts before Friday's sunrise and ends after its sunset.
    assert start < _sun(fri)[0] and _sun(fri)[1] < end < _sun(sat)[0]
    # The tithi at each sunrise, and exactly one sunrise instant inside the Panchami (S6's premise).
    assert [_tithi_idx(_sun(d)[0]) for d in (thu, fri, sat)] == [3, 4, 5]
    assert [d for d in (thu, fri, sat) if start <= _sun(d)[0] <= end] == [fri]
    # DATA: noon gives Friday too.
    assert [_tithi_idx(_noon(d)) for d in (thu, fri, sat)] == [3, 4, 5]
    # Controls: Thursday's and Saturday's sunrises are outside the window.
    assert not (start <= _sun(thu)[0] <= end) and not (start <= _sun(sat)[0] <= end)
    # DATA pins, never asserted on the page: no Adhika Shravana, and lunar_dates agrees under both reckonings.
    assert adhik_maas.intercalary_months(2027) == () and adhik_maas.intercalary_months(2028) == ()
    assert shukla_tithi_date(2027, "Shravana", 5) == fri
    assert shukla_tithi_date(2027, "Shravana", 5, "madhyahna") == fri
    # Raksha Bandhan 2027 (the Purnima that closes the same bright fortnight) is 17 August, not 20 August.
    assert shukla_tithi_date(2027, "Shravana", 15) == date(2027, 8, 17)
    rb = next(f for f in FESTIVALS if f.slug == "raksha-bandhan").dates[2027]
    assert rb == "2027-08-17" and date.fromisoformat(rb).strftime("%A") == "Tuesday"
    # Gujarat (S8): Drik's Sunday 22 August 2027 is Krishna Panchami at sunrise, inside amanta Shravana.
    sun = date(2027, 8, 22)
    assert sun.strftime("%A") == "Sunday"
    assert [_tithi_idx(_sun(d)[0]) for d in (sun - timedelta(days=1), sun, sun + timedelta(days=1))] == [18, 19, 20]
    month = nija_month(2027, "Shravana")
    assert (month.start, month.end) == (date(2027, 8, 3), date(2027, 8, 31))
    assert month.start <= fri <= month.end and month.start <= sun <= month.end


def test_np_page_states_each_auditor_sentence_once_and_s1_s7_and_s8_stand_alone(client):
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
    assert closing[0] == (CLOSE + " " + _FESTIVALS_SENTENCE + " For the Purnima that closes the same bright fortnight, "
                          "read Raksha Bandhan 2027.")
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph would not count.
    assert (S7 + " More.") not in paragraphs and (S8 + " More.") not in paragraphs and ("So " + S7) not in paragraphs
    assert "12 degrees" in text and "a tithi can span two civil days" in text


def test_np_the_saturday_and_gujarat_sentences_carry_no_reason_and_no_sunset(client):
    text = _text(client)
    # Saturday is named in S4, S5, S6 and the disclosure S7 (five times: S7 names it twice); Thursday in S4 and S6 only.
    assert text.count("Saturday") == S4.count("Saturday") + S5.count("Saturday") + S6.count("Saturday") \
        + S7.count("Saturday") == 5
    assert text.count("Thursday") == S4.count("Thursday") + S6.count("Thursday") == 2
    # The auditor's rule: no reason word in ANY sentence naming Thursday or Saturday (no carve-out: S6 has no "So").
    sentences = [s for s in re.split(r"(?<=[.])\s+", text) if "Saturday" in s or "Thursday" in s]
    # S4 (its second sentence), S5 (its first), S6 and S7.
    assert len(sentences) == 4
    for s in sentences:
        assert not _REASON.search(s), s
    # The only "so" on the page is S9b's, which names neither day; S8 names Sunday, not Saturday.
    assert len(re.findall(r"\bso\b", text, re.IGNORECASE)) == 1 and re.search(r"\bso\b", S9B)
    assert "Saturday" not in S8 and "Thursday" not in S8
    # No sunset, noon, midnight, midday, and never "after sunset" or a night start.
    for word in ("sunset", "after sunset", "midnight", "noon", "midday", "pradosh", "evening"):
        assert word not in text.lower(), word
    assert not re.search(r"\bnight\b", text.lower())
    # "hours" appears only as the auditor's "early hours" (three times); any other use is a duration.
    assert len(re.findall(r"\bhours?\b", text)) == text.count("early hours") == 3
    assert text.count("daylight") == 1 and S5.count("daylight") == 1
    assert text.count("early hours") == 3 and S5.count("early hours") == 2 and S7.count("early hours") == 1
    assert not re.search(r"sunrise rule[^.]*Gujarat|Gujarat[^.]*sunrise rule", text)
    assert not re.search(r"sunrise rule[^.]*Saturday", text.replace(S7, ""))
    # S7's "sunrise rule and no other" governs the New Delhi date; S8 is the only Gujarat text.
    assert text.count("Gujarat") == 1 and S8.count("Gujarat") == 1
    # Controls: the patterns catch what the auditor forbids.
    assert _REASON.search("The Panchami also runs into Saturday because it is early.")
    assert _REASON.search("So the Panchami ends on Saturday.") and _REASON.search("which makes Saturday")
    assert re.search(r"sunrise rule[^.]*Gujarat", "the sunrise rule gives Gujarat the day")


def test_np_only_6_and_22_august_and_2027_and_no_clock_time_or_duration_is_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert not re.search(r"\bAugust \d{1,2}\b", body), where
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        assert not re.search(r"\d:\d\d", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b\d+\s*(minutes?|hours?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"(?<!early )\bhours?\b|an hour|about \d|\b17\b|\b20 August|\b2[0-9]:", body, re.IGNORECASE), where
        assert not re.search(r"fifteen days|a fortnight later|02:27|00:23|2:27|12:22", body), where
    assert set(re.findall(r"\b(\d{1,2}) August\b", text)) == {"6", "22"}
    assert set(re.findall(r"\b(\d{1,2}) August\b", template)) == {"6", "22"}
    assert set(re.findall(r"\b(\d{1,2}) August\b", registry)) == {"6"}
    # 22 August occurs only inside S8, once, and 6 August only in S1 (and the registry's own copies).
    assert text.count("22 August") == 1 and S8.count("22 August") == 1
    assert text.count("6 August") == 1 and S1.count("6 August") == 1
    assert "22 August" not in registry and "Gujarat" not in registry
    # "a few minutes" is S5's own caveat, the only quantity word of time, and it carries no digit.
    assert text.count("a few minutes") == 1 and template.count("a few minutes") == 1
    assert len(re.findall(r"\bminutes?\b", text)) == 1 and len(re.findall(r"\bminutes?\b", registry)) == 1
    # The numbers on the page: the day, the Gujarat day, the year and the 12 degrees. "fifth" is spelled, so no 5.
    assert set(re.findall(r"\d+", text)) == {"6", "22", "2027", "12"}
    # Controls.
    assert re.search(r"\d:\d\d", "begins at 02:27") and re.search(r"\b\d+\s*(minutes?|hours?)\b", "about 22 hours")
    assert re.search(r"about \d", "about 22 hours") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 6 am", re.IGNORECASE)
    assert set(re.findall(r"\b(\d{1,2}) August\b", "6 August and 17 August")) == {"6", "17"}


def test_np_the_exact_name_and_the_month_and_the_words_are_counted(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template)):
        assert body.count(NAME) == 1, where
        assert "Nagpanchami" not in body and "Naag" not in body and "Nag Pancham " not in body, where
        # The exact counts the final page produces, pinned exactly (not <=): S1/S2/S8/S9b for the month, etc.
        assert body.count("Shravana") == 4, where
        assert body.count("Panchami") == 10, where
        assert body.count("Shukla") == 3, where
        assert body.count("amanta") == 2 and body.count("purnimanta") == 1, where
        assert body.count("sunrise") == 13, where
        assert body.count("daylight") == 1 and body.count("early hours") == 3, where
        assert body.count("Gujarat") == 1, where
        assert body.count("Delhi") == body.count("New Delhi") == 3, where
    assert text.count("Shravana") == S1.count("Shravana") + S2.count("Shravana") + S8.count("Shravana") \
        + S9B.count("Shravana") == 4
    assert text.count("Shukla") == S2.count("Shukla") + S3A.count("Shukla") + S9B.count("Shukla") == 3
    # Registry entry: the month is named only inside FAQ 1 (S1 and S2), never in the title, summary or SEO fields.
    a = _article()
    assert registry.count("Shravana") == 2 and a.faqs[0]["a"].count("Shravana") == 2
    for field in (a.title, a.summary, a.seo_title, a.seo_description, a.faqs[0]["q"], a.faqs[1]["q"], a.faqs[2]["q"]):
        assert "Shravana" not in field
    assert "Gujarat" not in registry and "Gujarat" not in " ".join(f["a"] for f in a.faqs)
    for body in (text, template, registry):
        assert body.count("Delhi") == body.count("New Delhi") >= 1
    assert SLUG.startswith("nag-panchami-")


def test_np_banned_words_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _scan_text(_html.unescape(_squash(_strip_rb(_article_element(_page(client))))))
    template = _scan_text(_html.unescape(_squash(_strip_rb(_template_nocomment()))))
    registry = _registry_text()
    assert registry.count(NAME) == 6
    registry = registry.replace(NAME, "")
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        found = NP_BAN.search(body)
        assert not found, (where, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
    # `rite` and `story` are printed once each, inside the closing block (which says what the page does NOT give).
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        assert len(re.findall(r"\brite\b", body)) == 1 and len(re.findall(r"\bstory\b", body)) == 1, where
    # Survivor controls: the words the page DOES print are not caught by the ban.
    for survivor in ("Panchami", "Shravana", "Shukla", "Chaturthi", "Shashti", "Friday", "Thursday", "Saturday",
                     "Sunday", "Moon", "Sun", "amanta", "purnimanta", "waning fortnight", "Drik Panchang", "New Delhi",
                     "Gujarat", "festivals", "2027", "daylight", "early hours", "ephemeris", "new moon", "rite",
                     "story", "clock time", "time window", "good for", "achieves", "sunrise rule", "a few minutes"):
        assert not NP_BAN.search(survivor), survivor
        assert survivor in (rendered + " " + registry), survivor
    # Positive controls: each class of the auditor's FORBIDDEN list is caught.
    for written in ("at 02:27", "26 hours", "an hour", "after 3 hours", "at sunset", "midnight", "at noon", "midday", "a gap", "kshaya",
                    "vriddhi", "most of Friday", "pradosh", "a snake", "snakes", "the serpent", "a cobra", "the Nagas",
                    "Naga", "Nag", "Nag Pancham", "Shesha", "Sheshnag", "Ananta", "Vasuki", "Takshaka", "Karkotaka",
                    "Kaliya", "Garuda", "Parikshit", "Janamejaya", "Rahu", "Ketu", "Kaal Sarp", "Kala Sarpa",
                    "a dosha", "Ashlesha", "nakshatra", "milk", "an anthill", "bamboo", "haldi", "durva", "lotus",
                    "worship", "a puja", "pooja", "a fast", "fasting", "an offering", "the rites", "a ritual",
                    "a custom", "tradition", "the monsoon", "rain", "a flood", "the fields", "a burrow", "digging",
                    "ploughing", "Jupiter", "Brihaspati", "Mercury", "the lord of", "a planet", "graha", "Krishna",
                    "Shiva", "Vishnu", "Bhadrapada", "Onam", "Adhika Shravana", "intercalary", "fifteen days",
                    "a fortnight later", "Raksha Bandhan", "Janmashtami", "Ganesh Chaturthi", "Guru Purnima",
                    "Dattatreya Jayanti", "Gita Jayanti", "Diwali", "Holi", "Devshayani", "Ekadashi", "auspicious",
                    "a benefit", "merit", "a remedy", "a blessing", "every almanac agrees", "the only rule"):
        assert NP_BAN.search(written), written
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


def test_np_body_links_exactly_the_hub_the_panchang_and_raksha_and_nothing_electional(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang", "/learn/raksha-bandhan-2027/"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 1
    # The Raksha sentence is pinned once in the source and carries no digit but the target's own year.
    assert _template_source().count(_RB_SENTENCE) == 1
    assert not re.search(r"\d", _RB_SENTENCE.replace("2027", "").replace("-", ""))
    assert "because" not in _RB_SENTENCE.lower() and "17 August" not in _RB_SENTENCE
    assert _html.unescape(_squash(html)).count("Raksha Bandhan") == 1
    # No Gujarat link, no kaal-sarp or naga page: the auditor forbids bridging.
    low = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "jupiter", "manglik", "abujha", "griha", "wedding", "kaal",
                 "sarp", "gujarat/"):
        assert word not in low, word


def test_np_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert a.seo_title == "Nag Panchami 2027: Date, 6 August"
    assert "Drik Panchang, New Delhi" in a.seo_description and "6 August" in a.seo_description
    assert a.title == "Nag Panchami 2027: Date, How It Is Reckoned, Which Day"
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    assert a.related == ("raksha-bandhan-2027", "guru-purnima-2027", "vivah-muhurat-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    assert a.summary == ("Nag Panchami 2027 is on Friday, 6 August 2027 (Drik Panchang, New Delhi), against a Panchami. "
                         "This page states the date, how it is reckoned, and which day the Panchami belongs to, with "
                         "no clock time and no time window.")
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert q1["q"] == "When is Nag Panchami in 2027?"
    assert q2["q"] == "Which day is the Panchami day in 2027, Thursday, Friday or Saturday?"
    assert q3["q"] == "What does this page not give?"
    # The FAQ answers are the auditor's sentences concatenated verbatim, so no unaudited sentence enters JSON-LD.
    assert q1["a"] == (S1 + " " + S2).replace("’", "'")
    assert q2["a"] == (S4 + " " + S5 + " " + S6).replace("’", "'")
    assert q3["a"] == (C_HEAD + " " + C_TAIL + ".").replace("’", "'")
    assert q3["a"].startswith("It does not give a clock time or a time window for any rite")
    for f in a.faqs:
        assert "2026" not in f["a"] and "2028" not in f["a"] and "Jupiter" not in f["a"] and "Gujarat" not in f["a"]
    # No FAQ answer is a duplicate of another article's.
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not any(f["a"] in others for f in a.faqs)
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence. `observance_window` is
    # deliberately not in this loop: it is the single word "sunrise", a substring of the page.
    row = next(f for f in FESTIVALS if f.slug == "nag-panchami")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    assert n_sentences >= 8
    for word in ("kaliya", "takshaka", "anthill", "haldi", "durva", "kheer", "monsoon", "naga"):
        assert word not in page, word
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert [x.slug for x in ARTICLES if x.slug.startswith("nag-panchami")] == [SLUG]


def test_np_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Nag Panchami 2027" in r.text


def test_np_raksha_page_links_to_this_one_and_the_edge_reaches_the_sitemap_and_index(client):
    src = (_TEMPLATES / "raksha-bandhan-2027.html").read_text(encoding="utf-8")
    assert src.count(_NP_INBOUND) == 1
    assert src.count(f'href="/learn/{SLUG}/"') == 1
    assert src.count("Nag Panchami") == 1
    assert not re.search(r"\d", _NP_INBOUND.replace("2027", "").replace("-", ""))
    assert "because" not in _NP_INBOUND.lower()
    visible = _html.unescape(_squash(re.sub(r"\{#.*?#\}", "", src, flags=re.S)))
    # The host keeps its own claims: its name count, its Monday sentence and its one August date (17, not 20).
    assert visible.count("Raksha Bandhan") == 2
    assert set(re.findall(r"\b(\d{1,2}) August\b", visible)) == {"17"}
    host = client.get("/learn/raksha-bandhan-2027/")
    assert host.status_code == 200 and f'href="/learn/{SLUG}/"' in host.text
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text


def test_np_the_festivals_card_links_here_and_the_year_blind_shadow_is_pinned(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "nag-panchami")
    assert learn_article_for(row).slug == SLUG
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 3, 1))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text
    # A SHADOW, recorded and pinned (docs/decisions/2026-12-15-1749-nag-panchami-2027.md): `learn_article_for`
    # matches by slug prefix only, so from 2028-01-01 to 2028-07-26 the card carries the 2028 date and still links THIS
    # page, which carries 2027 only. A change to the shadow is a red test.
    assert row.dates[2028] == "2028-07-26" and row.dates[2026] == "2026-08-17"
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 2, 1))
    r = client.get("/festivals")
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert r.status_code == 200 and f"/learn/{SLUG}/" not in r.text


def test_np_the_hero_is_abstract_fourteen_ticks_and_one_gold_fifth(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg and 'id="title-np27"' in svg
    assert "<text" not in svg and "<image" not in svg
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("snake", "serpent", "coil", "hood", "wave", "milk", "lotus", "flame", "moon", "figure", "text",
                 "image", "animal", "planet", "lamp"):
        assert word not in visible, word
    plain = re.search(r"<!-- Fourteen ticks -->\s*<g[^>]*>(.*?)</g>", svg, flags=re.S)
    fifth = re.search(r"<!-- The fifth tick -->\s*(<path [^>]*/>)", svg, flags=re.S)
    assert plain and fifth
    assert len(re.findall(r"<path ", plain.group(1))) == 14 and 'stroke="#C8A44D"' in fifth.group(1)
    assert 'stroke-width="4"' in fifth.group(1) and "#C8A44D" not in plain.group(1)
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)


def test_np_the_gujarat_sentence_sits_on_one_physical_line_for_the_date_gate():
    # The gate attributes a date by its source line first, then its block: S8 must be on ONE physical line carrying
    # `for Gujarat` and no other source phrase, so the Gujarat ComputedSource (not the registry's 6 August) applies.
    lines = [ln for ln in _template_nocomment().splitlines() if "22 August" in ln]
    assert len(lines) == 1 and "for Gujarat" in lines[0] and "Nag Panchami" not in lines[0]
    assert S8.replace("’", "&rsquo;") in lines[0] or S8 in _html.unescape(lines[0])
    gate = _gate()
    assert gate.SOURCES["for gujarat"].date_for(2027) == date(2027, 8, 22)
    assert gate.SOURCES["nag panchami"].date_for(2027) == date(2027, 8, 6)
