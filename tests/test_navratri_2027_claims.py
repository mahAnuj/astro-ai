"""#1749 (slice 20): /learn/navratri-2027/ states one date and one source, how the Pratipada is reckoned, why the sunrise
rule does not give the date (no sunrise falls within the Pratipada), the amanta/purnimanta convention, two dateless
neighbour names, and nothing else.

The date is NOT retyped here: Navratri is read from `festival_registry` (Drik Panchang, New Delhi, read 2026-12-18 by the
astro-auditor from WebFetch summaries; the day page was also read in raw HTML by qa and re-fetched by the
backend-engineer on 2026-12-18) and cross-checked against `tests/festival_dates_expected.json`,
`adhik_maas` and `lunar_dates`. The weekdays are computed. Drik's day page for 30/09/2027 reads "Amavasya upto 08:05 AM"
then "Pratipada upto 05:34 AM, Oct 01", Paksha "Krishna Paksha", Chandramasa "Ashwina - Purnimanta" and "Bhadrapada -
Amanta", sunrise 06:13, festivals "Navratri Begins" and "Ghatasthapana". It does NOT print "Shukla" against the day (the word
is only image alt text and a script variable), so the page never says Drik prints Ashwina or Shukla. Drik's own
Ghatasthapana page for 2027 does print a muhurat (08:05 AM to 10:12 AM) and says it "falls on Amavasya Tithi due to
skipped Pratipada"; this slice's page gives no time window for any rite, so it prints NO clock time.

The Pratipada instants are this site's own function, bisected from `chart._tithi_at` (0-based index: 28 Krishna
Chaturdashi, 29 Amavasya, 0 Shukla Pratipada, 1 Dwitiya), New Delhi, 1 s: Amavasya Wed 2027-09-29 10:55:41 IST -> Thu
2027-09-30 08:06:06 IST; Pratipada Thu 08:06:06 -> Fri 2027-10-01 05:35:41 IST (21 h 29 m 35 s). Sunrises (chart._sunrise_sunset,
the convention /panchang uses) Wed 06:12:37, Thu 06:13:08, Fri 06:13:40; Thursday sunset 18:09:01. The tithi at those
three sunrises is 28 / 29 / 1: index 0 (Pratipada) is at NO sunrise from 28 September to 2 October. Drik's end times
are one to two minutes EARLIER than the site's, so "another almanac may differ by a few minutes" holds. The page prints
the window in WORDS ("Thursday morning, after sunrise"; "early on Friday morning, before sunrise") and this file pins
the words as inequalities against the ephemeris (exact instants only once, at +/- 2 s, in one test).

THE SUNRISE-RULE SENTENCES ARE ABOUT 2027 ONLY. In 2026 the Pratipada runs Sat 10 Oct 21:20:07 -> Sun 11 Oct 21:31:35 and
is the sunrise tithi on Sun 11 Oct (registry 2026-10-11); in 2028 it runs Mon 18 Sep 23:53:48 -> Tue 19 Sep 20:00:34 and is
the sunrise tithi on Tue 19 Sep (registry 2028-09-19). Both are pinned below as controls so the rule is never generalised;
the page prints neither year. (The architect's plan says the 2026 start is "Fri 9 Oct"; the function gives Saturday 10
October, as a 21:20 start to a 21:31 end could not span 48 hours. The template's source comment now agrees. The page is
unaffected.)

Corpus (src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition L2108-2112; paksha L2118-2121; Rao Table 3,
Pratipada the first Shukla tithi, L2127-2144; the sunrise rule L2379-2384 ("a Tithi may span 2 civil days"); amanta
against purnimanta L2406-2419; a day runs from sunrise to sunset L1786-1787 (Rao s4.3). Navratri, Ghatasthapana, Ashwina,
Sharad, Dussehra and Mahalaya have 0 hits in knowledge/*.md (data/ was absent: against knowledge/*.md only), so the page
gives the festival's date as Drik Panchang's and claims no rule of its own for it. (Rao's "pick the civil day where, at the
time of sunrise, the Tithi has already occurred", L2383-2384, is ambiguous for 2027, so S9 says only that counting the
tithi running at sunrise gives the Pratipada to no day, and says nothing about what the reference lacks.) The ban list below is the architect's
OMIT list, class by class, each class with a positive control and each word the page DOES print with a survivor control.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "navratri-2027"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_EXPECTED = Path(__file__).resolve().parent / "festival_dates_expected.json"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)

# The page's sentences, verbatim (typographic apostrophes, as the page renders them; inline tags removed).
S1 = "Navratri 2027 begins on Thursday, 30 September 2027 (Drik Panchang, New Delhi), the Pratipada of Ashwina’s bright fortnight."
S1B = "This page gives the date, how it is reckoned, and why the sunrise rule does not give it."
S2 = "It gives no clock time and no time window for any rite, because this site has no sourced window to give."
TIP = ("A tithi starts and ends at a clock time, and sunrise moves a little from city to city. Open the Panchang and use "
       "its Change city box to see sunrise and sunset for your city and any date you choose.")
S3 = "Navratri begins on Thursday, 30 September 2027 (Drik Panchang, New Delhi), in IST."
S3B = "That is the date this site’s festival calendar and its festivals page carry."
S4 = "Drik Panchang lists Navratri as beginning on this day, and prints the Pratipada as running into early Friday morning."
# The retired S4 (and the registry FAQ 1 clause), false: Drik's day page prints "Krishna Paksha" and "Ashwina - Purnimanta" / "Bhadrapada -
# Amanta", and no visible "Shukla" against the day, so Drik does not print "Ashwina, Shukla Pratipada" for 30 September 2027.
_OLD_S4 = "Drik Panchang prints the day against Ashwina, Shukla Pratipada."
_OLD_FAQ1 = "against Ashwina, Shukla Pratipada"
S5 = "The sunrise rule explained below does not give this date, so this page cites Drik Panchang for it and states no rule of its own."
S6 = "Pratipada is the first tithi of the waxing, Shukla, fortnight."
S6B = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly "
       "12 degrees.")
S7 = "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
S7B = ("By that rule the tithi at Wednesday’s sunrise is Chaturdashi, at Thursday’s sunrise it is Amavasya, and at "
       "Friday’s sunrise it is Dwitiya.")
S8 = ("This site’s ephemeris reads the Pratipada as beginning on Thursday morning, after sunrise, and ending early on "
      "Friday morning, before sunrise.")
S8B = "These times are computed here, not taken from Drik Panchang; another almanac may differ by a few minutes."
S9 = "So no sunrise falls within the Pratipada, and counting the tithi that is running at sunrise gives it to no day."
S9B = "This page does not choose a day by a rule of its own."
# The first drafts of S9B and S10B, retired because they overstated: knowledge/vedic_reference.md L2383-2384 quotes Rao,
# "pick the civil day where, at the time of sunrise, the Tithi has already occurred", which read literally for 2027 points
# to Friday, so "this site's reference has no rule" was false; and the Pratipada begins at 08:06, after the 06:13 sunrise,
# so it is not "running through" Thursday's daytime.
_OLD_S9B = "has no rule for a tithi"
_OLD_S10B = "running through Thursday"
S10 = "This site’s reference defines a day as running from sunrise to sunset."
S10B = ("The Pratipada begins within Thursday’s daytime and has ended before Friday’s sunrise, so Thursday is the "
        "only day whose daytime it touches.")
S10C = "This page does not say what rule Drik Panchang applies."
S11A = "This site’s calendar follows the amanta month, which opens at the new moon."
S11B = ("Some books count the month the other way, purnimanta, in which a month ends with the end of the waxing "
        "fortnight.")
S11C = ("On this site’s reading of the two month-end conventions, the waxing fortnight carries the same month name under both counts, so Ashwina Shukla Pratipada is the same "
        "day under either; this page follows the amanta count.")
S12 = "Mahalaya Amavasya comes before this day, and Dussehra comes after it; this page gives no date for either."
C_A = ("It does not give a clock time or a time window for any rite, and it does not say what the day is good for or "
       "what keeping it achieves.")
C_B = "It tells no story of the day."
C_C = "It does not say which hours of Thursday suit any rite."
C_D = ("This site has no sourced statement of any of these, and a time that differs by city is better read from a "
       "local panchang than from a general page.")
C_E = "The date is Drik Panchang’s for New Delhi."
C_F = "The Pratipada start and end are this site’s own computation, given in words, and the page carries 2027 only."
C_G = "For the other dates this site tracks, see the festivals page."
CLOSE = " ".join((C_A, C_B, C_C, C_D, C_E, C_F, C_G))
# The paragraphs of the <article>, in order: nothing else is a <p>. Each is the WHOLE text of its own paragraph.
PARAS = [
    " ".join((S1, S1B)), S2, TIP, " ".join((S3, S3B)), S4, S5, " ".join((S6, S6B)), " ".join((S7, S7B)),
    " ".join((S8, S8B)), " ".join((S9, S9B)), " ".join((S10, S10B, S10C)), " ".join((S11A, S11B, S11C)), S12, CLOSE,
]
HEADINGS = ["The date, and where it comes from", "How the date is reckoned", "The days around it"]
SENTENCES = (S1, S1B, S2, S3, S3B, S4, S5, S6, S6B, S7, S7B, S8, S8B, S9, S9B, S10, S10B, S10C, S11A, S11B, S11C, S12,
             C_A, C_B, C_C, C_D, C_E, C_F, C_G)
# The one inbound sentence on the Diwali 2027 page: dateless, digit-free but for the target's own year, no reason given.
_DW_HOST = ('For the first tithi of Ashwina&rsquo;s bright fortnight, read '
            '<a href="/learn/navratri-2027/">Navratri 2027</a>.')

_MONTHS = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# The architect's OMIT list, class by class. Written fresh for this page; never loosened. Each class: (regex,
# positive controls it must catch). Words the page DOES print are in _SURVIVORS and must trip none of them.
NV_CLASSES = {
    # the names and lore of the festival and its rites (all absent from knowledge/*.md)
    "lore": (
        r"ghatasthapana|ghata\b|\bdurga|\bdevi\b|goddess|\bnine\b|\bnav\s?durga|shailaputri|brahmacharini|chandraghanta"
        r"|kushmanda|skandamata|katyayani|kalaratri|mahagauri|siddhidatri|kalash|barley|jowar|\bgarba|dandiya|kanya"
        r"|pujan|\bfast|\bvrat|saptashati|chalisa|\brama\b|\bravan|mahishasur|\bshakti|\bpot\b|jyot|akhand|\bsown\b"
        r"|sprout|\bgrain|kuttu|singhara|sendha|onion|garlic|\bpaath|\bavatar|\bepic|\blegend|\bmyth",
        ("Ghatasthapana", "Durga", "the Devi", "the Goddess", "nine nights", "nine forms", "Navdurga", "Shailaputri",
         "Brahmacharini", "Chandraghanta", "Kushmanda", "Skandamata", "Katyayani", "Kalaratri", "Mahagauri",
         "Siddhidatri", "the kalash", "barley", "jowar", "garba", "dandiya", "kanya pujan", "a fast", "the vrat",
         "Saptashati", "Chalisa", "Rama", "Ravana", "Mahishasura", "Shakti", "a clay pot", "akhand jyot", "sown grain",
         "sprouts", "kuttu flour", "singhara", "sendha namak", "onion", "garlic", "the paath", "an avatar", "the epic",
         "a legend", "a myth"),
    ),
    # dates, times and the calendar beyond the one date
    "dates_times": (
        r"muhurat|muhurta|\bmuhurt|abhijit|chaughadiya|\blagna|pradosh|madhyahna|aparahna|brahma|rahu|\bkaal\b|\bdawn\b"
        r"|\b\d{1,2}[:.]\d{2}\b|\b\d{1,2}\s?(?:am|pm)\b|\bnoon\b|midnight|midday|forenoon|afternoon|evening|\bnights?\b"
        r"|an hour|half an hour|\b\d+\s*(?:minutes?|hours?|seconds?)\b|\bwindow time"
        r"|sharad|shardiya|chaitra|vasant|basant|\bgupt|ashtami|navami|dashami|saptami|\bsaptam|autumn|winter|spring"
        r"|pitru|pitr[i ]|shraddh|shradh|tarpan|ancestor|sarva|\bmahalaya at|\bmahalaya on"
        r"|\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}(?:st|nd|rd|th)\b|\boct(?:ober)?\b|\bnov(?:ember)?\b|\bsept\b"
        r"|\b(?!30\b)\d{1,2}\s+september|\bseptember\s+(?!2027\b)\d"
        r"|auspicious|best time|good time|lucky|favourable|\bshubh(?!\s*bhagya)",
        ("a muhurat", "muhurta", "Abhijit", "chaughadiya", "the lagna", "pradosh", "madhyahna", "aparahna", "Brahma muhurta",
         "Rahu", "kaal", "Mahalaya at dawn", "at dawn", "begins at 08:06", "ends at 5.35", "at 8 am", "at 5 pm", "at noon",
         "at midnight", "at midday", "forenoon", "in the afternoon", "in the evening", "nine nights", "about an hour",
         "half an hour", "21 hours", "3 minutes", "Sharad Navratri", "Shardiya", "Chaitra", "Vasant", "Basant Navratri",
         "Gupt Navratri", "Ashtami", "Navami", "Dashami", "Saptami", "Saptam", "autumn", "winter", "spring", "Pitru Paksha",
         "Sarva Pitru Amavasya", "shraddha", "tarpan", "ancestors", "Mahalaya on", "2027-09-30", "30th", "1st", "October",
         "9 October", "7 October", "8 October", "10 October", "1 October", "29 September", "28 September", "2 September",
         "September 29", "Oct 1", "Nov 3", "Sept 30", "auspicious", "best time", "good time", "lucky", "favourable",
         "shubh"),
    ),
    # the Ganga, anywhere
    "ganga": (r"gang[ae]|\bganga", ("Ganga", "the Ganges", "Gangaa", "Ganga Dussehra")),
    # reckoning claims the page must not make: the Pratipada at sunrise, or the sunrise rule giving this date
    "reckoning": (
        r"pratipada[^.]{0,40}\b(?:at|by) (?:the |\w+[’']s )?sunrise"
        r"|sunrise rule (?:gives|says|puts|places|assigns|selects|picks|makes|names|chooses|yields|would give|is clear|"
        r"decides|settles)"
        r"|(?<!rule )drik panchang (?:uses|applies|follows|takes|counts|reckons|goes|rule is|applies the)"
        r"|\bkshaya|vriddhi|viddha|vyapini|\budaya|\bthe rule is\b|the rule says"
        r"|every year|each year|\balways\b|\bannual|\busually\b|\bnormally\b|\bgenerally\b|in 2026|in 2028|2026|2028"
        r"|\bsince the pratipada|therefore thursday|so friday|pratipada belongs to|belongs to (?:thursday|friday)"
        r"|\bhas already occurred|\balready occurred",
        ("Pratipada at sunrise", "the Pratipada is running at sunrise", "Pratipada by Friday’s sunrise",
         "the Pratipada at Thursday’s sunrise", "the sunrise rule gives Thursday", "the sunrise rule says Friday",
         "the sunrise rule would give Thursday", "the sunrise rule decides", "Drik Panchang applies the sunrise rule",
         "Drik Panchang uses the udaya tithi", "Drik Panchang follows a rule", "kshaya", "vriddhi", "viddha",
         "vyapini", "udaya tithi", "the rule is", "the rule says", "every year", "each year", "always", "annual",
         "usually", "normally", "generally", "in 2026", "in 2028", "2026", "2028", "Pratipada belongs to Thursday",
         "belongs to Friday", "the Tithi has already occurred"),
    ),
}
NV_BAN = re.compile("|".join(f"(?:{rx})" for rx, _ in NV_CLASSES.values()), re.IGNORECASE)
# Words the page DOES print: not caught by any class, and each printed (page or registry entry).
_SURVIVORS = (
    "Navratri", "Pratipada", "Ashwina", "Shukla", "Amavasya", "Chaturdashi", "Dwitiya", "Dussehra", "Mahalaya", "Thursday",
    "Wednesday", "Friday", "tithi", "amanta", "purnimanta", "sunrise", "sunset", "Drik Panchang", "IST", "ephemeris",
    "rite", "story", "good for", "festival", "calendar", "Change city", "fortnight", "waxing", "12 degrees", "Moon",
    "30 September 2027", "daytime", "morning", "after sunrise", "before sunrise", "no sunrise falls", "no rule", "window",
    "the same day under either", "does not give", "does not say what rule Drik Panchang applies", "New Delhi",
    "clock time", "panchang", "bright fortnight", "civil days", "the new moon",
)
# Class names the architect banned and the page must not carry in any form (lower-case substrings of the page).
_NAMES_ABSENT = ("ghatasthapana", "saptashati", "dandiya", "garba", "kanya", "singhara", "sendha", "kuttu", "durga",
                 "navami", "ashtami", "sharad", "chaitra", "ganga", "kalash", "barley", "devi", "goddess")


def _nv_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "navratri").dates[2027]


def _nv() -> date:
    return date.fromisoformat(_nv_iso())


def _day(d: date) -> str:
    """'Thursday, 30 September 2027' from a date, with no zero-padded day."""
    return f"{d:%A}, {d.day} {d:%B %Y}"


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


def _paragraphs(client) -> list[str]:
    return [_html.unescape(_squash(p)).strip()
            for p in re.findall(r"<p>(.*?)</p>", _article_element(_page(client)), flags=re.S)]


def _registry_text() -> str:
    a = _article()
    return " ".join([a.title, a.summary, a.seo_title, a.seo_description, a.llm_summary]
                    + [f["q"] + " " + f["a"] for f in a.faqs]).replace("'", "’")


def _tithi(t: datetime) -> tuple[int, str]:
    from astro_ai import chart

    idx, name, _paksha, _sig = chart._tithi_at(chart.julian_day_utc(t))
    return idx, name


def _idx(t: datetime) -> int:
    return _tithi(t)[0]


def _midnight(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, tzinfo=_IST)


def _noon(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, 12, tzinfo=_IST)


def _sun(day: date, where=_DELHI) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *where, _IST)


def _first_false(inside: datetime, outside: datetime) -> datetime:
    """Bisect to under a second between an instant where the Pratipada (index 0) is running and one where it is not;
    returns the first instant it is not (when `outside` is later) or the first where it is (when `outside` is earlier)."""
    lo, hi = inside, outside
    while abs((hi - lo).total_seconds()) > 1:
        mid = lo + (hi - lo) / 2
        lo, hi = (mid, hi) if _idx(mid) == 0 else (lo, mid)
    return hi if outside > inside else lo


def _pratipada(inside: datetime) -> tuple[datetime, datetime]:
    """(start, end) of the Pratipada (index 0) that holds `inside`, in IST, bisected on chart._tithi_at. The brackets
    are found by stepping out an hour at a time (a tithi is under 27 h), never typed."""
    assert _idx(inside) == 0
    before, after = inside, inside
    for _ in range(30):
        before -= timedelta(hours=1)
        if _idx(before) != 0:
            break
    for _ in range(30):
        after += timedelta(hours=1)
        if _idx(after) != 0:
            break
    assert _idx(before) != 0 and _idx(after) != 0
    return _first_false(inside, before), _first_false(inside, after)


def _nv_bounds() -> tuple[datetime, datetime]:
    """The 2027 Pratipada, found from the registry date's own noon (Thursday noon is already in it)."""
    return _pratipada(_noon(_nv()))


def _sunrise_idx(day: date) -> int:
    return _idx(_sun(day)[0])


def _window_words(start: datetime, end: datetime) -> tuple[str, str]:
    """The page's window words, DERIVED from the instants (the verdict is the inequalities, never the page text)."""
    d0, d1 = start.date(), end.date()
    sr0, ss0 = _sun(d0)
    if sr0 < start < _noon(d0):
        sw = f"{start:%A} morning, after sunrise"
    elif start <= sr0:
        sw = f"{start:%A} morning, before sunrise"
    elif start < ss0:
        sw = f"{start:%A} afternoon"
    else:
        sw = f"{start:%A} evening, after sunset"
    sr1 = _sun(d1)[0]
    if _midnight(d1) < end < sr1 and end < _midnight(d1) + timedelta(hours=6):
        ew = f"early on {end:%A} morning, before sunrise"
    elif end < sr1:
        ew = f"in the small hours of {end:%A}, before sunrise"
    else:
        ew = f"{end:%A}, after sunrise"
    return sw, ew


def _gate():
    import importlib.util
    import sys

    spec = importlib.util.spec_from_file_location(
        "verify_learn_article_dates_nv", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_nv"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_nv_registry_row_the_weekdays_and_the_ephemeris_agree():
    from astro_ai import adhik_maas, lunar_dates
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "navratri")
    assert _nv_iso() == "2027-09-30" and row.rule == "Ashwina Shukla Pratipada"
    assert json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["navratri"]["dates"]["2027"] == _nv_iso()
    nv = _nv()
    assert [(nv + timedelta(days=k)).strftime("%A") for k in (-1, 0, 1)] == ["Wednesday", "Thursday", "Friday"]
    assert _day(nv) == "Thursday, 30 September 2027"
    # The page's own words follow the registry date and weekdays, so a moved registry date turns this red.
    assert S1.startswith(f"Navratri 2027 begins on {_day(nv)} (Drik Panchang, New Delhi)")
    assert S3.startswith(f"Navratri begins on {_day(nv)} (Drik Panchang, New Delhi)")
    # No Adhik month in 2027, so Ashwina is a nija month under both namings: the waxing fortnight carries the same name
    # under amanta and purnimanta (S11C). DATA only; nothing about the adhika month is printed.
    assert adhik_maas.intercalary_months(2027) == ()
    # The lunar-date helper reaches the same civil day by a different route, a DATA cross-check never printed: its
    # sunrise reckoning finds no sunrise Pratipada, and the fallback it takes lands on the registry's day.
    assert lunar_dates.shukla_tithi_date(2027, "Ashwina", 1) == nv


def test_nv_the_sunrise_tithi_table_and_no_sunrise_falls_in_the_pratipada():
    nv = _nv()
    wed, thu, fri = nv - timedelta(days=1), nv, nv + timedelta(days=1)
    # S7B: the tithi at each sunrise, by the site's own names (28 Chaturdashi, 29 Amavasya, 1 Dwitiya).
    got = [(_sunrise_idx(d), _tithi(_sun(d)[0])[1]) for d in (wed, thu, fri)]
    assert got == [(28, "Chaturdashi"), (29, "Amavasya"), (1, "Dwitiya")]
    assert S7B == (f"By that rule the tithi at {wed:%A}’s sunrise is {got[0][1]}, at {thu:%A}’s sunrise it is {got[1][1]}, "
                   f"and at {fri:%A}’s sunrise it is {got[2][1]}.")
    # S9: from 28 September to 2 October NO sunrise has the Pratipada (index 0) running.
    days = [date(2027, 9, 28) + timedelta(days=k) for k in range(5)]
    assert [d.isoformat() for d in days] == ["2027-09-28", "2027-09-29", "2027-09-30", "2027-10-01", "2027-10-02"]
    assert 0 not in [_sunrise_idx(d) for d in days]
    start, end = _nv_bounds()
    assert [d for d in days if start <= _sun(d)[0] <= end] == []
    # The Pratipada is entirely between Thursday's sunrise and Friday's sunrise: it begins after one, ends before the next.
    assert _sun(thu)[0] < start and end < _sun(fri)[0]
    # S7: a tithi can span two civil days (the Pratipada starts on one date and ends on the next).
    assert start.date() == thu and end.date() == fri
    # S8's "computed here ... differ by a few minutes": Drik's printed ends (08:05 AM and 05:34 AM, read 2026-12-18 from
    # WebFetch summaries) are earlier than the site's by well under five minutes.
    drik_start = datetime(2027, 9, 30, 8, 5, tzinfo=_IST)
    drik_end = datetime(2027, 10, 1, 5, 34, tzinfo=_IST)
    assert timedelta(0) < start - drik_start < timedelta(minutes=5)
    assert timedelta(0) < end - drik_end < timedelta(minutes=5)
    # Control: the sunrise rule WORKS for a Pratipada that a sunrise reaches; the 2027 gap is not the rule's general case.
    assert _sunrise_idx(date(2026, 10, 11)) == 0 and _sunrise_idx(date(2028, 9, 19)) == 0


def test_nv_the_window_words_are_the_ephemeris():
    nv = _nv()
    thu, fri = nv, nv + timedelta(days=1)
    start, end = _nv_bounds()
    sr_thu, ss_thu = _sun(thu)
    sr_fri = _sun(fri)[0]
    # Thursday morning, after sunrise: sunrise < start < noon, and 08:00 < start < 08:15. Amavasya is running at sunrise.
    assert sr_thu < start < _noon(thu) and start < ss_thu
    assert _midnight(thu) + timedelta(hours=8) < start < _midnight(thu) + timedelta(hours=8, minutes=15)
    assert _idx(sr_thu) == 29 and _idx(start - timedelta(seconds=2)) == 29 and _idx(start + timedelta(seconds=2)) == 0
    # Early on Friday morning, before sunrise: after midnight, 05:30 < end < sunrise.
    assert _midnight(fri) < end < sr_fri
    assert _midnight(fri) + timedelta(hours=5, minutes=30) < end < sr_fri
    assert _idx(end - timedelta(seconds=2)) == 0 and _idx(end + timedelta(seconds=2)) == 1
    # The words, derived from the numbers, are the words the page and the FAQ print.
    sw, ew = _window_words(start, end)
    assert (sw, ew) == ("Thursday morning, after sunrise", "early on Friday morning, before sunrise")
    assert f"as beginning on {sw}, and ending {ew}." in S8
    q2 = _article().faqs[1]["a"].replace("'", "’")
    assert f"begins on {sw}, and ends {ew} (computed here, not taken from Drik Panchang)" in q2
    # S10B: the Pratipada BEGINS within Thursday's daytime (after sunrise, before sunset) and is running at Thursday's sunset and has ended before Friday's sunrise; Thursday is the only day
    # in 28 Sep..2 Oct whose daytime (sunrise to sunset) it touches. The Wednesday and Friday daytimes it does not.
    assert _idx(ss_thu) == 0 and end < sr_fri
    touching = []
    for k in range(-2, 3):
        d = nv + timedelta(days=k)
        sr, ss = _sun(d)
        if start < ss and end > sr:
            touching.append(d)
    assert touching == [thu]
    # The same ephemeris, to the second (the ONE place exact instants are pinned): Pratipada Thu 08:06:06 -> Fri 05:35:41 IST.
    assert abs((start - datetime(2027, 9, 30, 8, 6, 6, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 10, 1, 5, 35, 41, tzinfo=_IST)).total_seconds()) <= 2
    assert timedelta(hours=21) < end - start < timedelta(hours=22)


def test_nv_the_window_words_move_when_the_numbers_move():
    # Control: the words are DERIVED from the instants, so moving an instant across a bound moves the words and the
    # inequalities above go red. A page that kept these words while the ephemeris moved would be caught.
    start, end = _nv_bounds()
    base = _window_words(start, end)
    assert base == ("Thursday morning, after sunrise", "early on Friday morning, before sunrise")
    # Start four hours earlier is before Thursday's sunrise; start nine hours later is afternoon; twelve, evening.
    assert _window_words(start - timedelta(hours=4), end)[0] == "Thursday morning, before sunrise"
    assert _window_words(start + timedelta(hours=5), end)[0] == "Thursday afternoon"
    assert _window_words(start + timedelta(hours=11), end)[0] == "Thursday evening, after sunset"
    # End an hour later is after Friday's sunrise; end six hours earlier is not "early on Friday morning".
    assert _window_words(start, end + timedelta(hours=1))[1] == "Friday, after sunrise"
    # Six hours earlier is Thursday evening, on a different day: not "early on Friday morning" at all.
    assert _window_words(start, end - timedelta(hours=6))[1] == "Thursday, after sunrise"
    assert _window_words(start, end - timedelta(hours=1))[1] == base[1]
    # Ten past midnight is still "early on Friday morning" (the words are a range, derived), so a small move keeps them.
    assert _window_words(start, end - timedelta(hours=5, minutes=30))[1] == base[1]
    # And the inequality the page rests on goes false when the numbers move.
    assert not (_sun(start.date())[0] < start - timedelta(hours=4) < _noon(start.date()))
    assert not (end + timedelta(hours=1) < _sun(end.date())[0])
    # Controls: in 2026 and 2028 the Pratipada IS running at a sunrise, so S9 would be false there, and the page must
    # never be generalised to those years (it prints neither). Bisected, never typed.
    for d, y in ((date(2026, 10, 11), 2026), (date(2028, 9, 19), 2028)):
        s, e = _pratipada(_sun(d)[0])
        assert s <= _sun(d)[0] <= e
        assert [x for x in (d - timedelta(days=1), d, d + timedelta(days=1)) if s <= _sun(x)[0] <= e] == [d]
        assert s.year == y
    s26, e26 = _pratipada(_sun(date(2026, 10, 11))[0])
    s28, e28 = _pratipada(_sun(date(2028, 9, 19))[0])
    assert (s26.strftime("%A %d"), e26.strftime("%A %d")) == ("Saturday 10", "Sunday 11")
    assert (s28.strftime("%A %d"), e28.strftime("%A %d")) == ("Monday 18", "Tuesday 19")
    # The registry dates of those years are the days of those sunrises; a mismatch would mean the control is not one.
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "navratri")
    assert row.dates[2026] == "2026-10-11" and row.dates[2028] == "2028-09-19"


def test_nv_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    template = _visible_template_text()
    assert re.search(r'<article[^>]*speakable-body', html)
    for sentence in SENTENCES:
        assert text.count(sentence) == 1, sentence
        assert template.count(sentence) == 1, sentence
    assert template.count(TIP) == 1 and text.count(TIP) == 1
    # The paragraphs, exactly and in order: the page has these 14 <p> and no other, each the whole of its own text.
    assert _paragraphs(client) == PARAS
    assert len(PARAS) == 14
    headings = [_html.unescape(_squash(h)).strip()
                for h in re.findall(r"<h2[^>]*>(.*?)</h2>", _article_element(html), flags=re.S)]
    assert headings == HEADINGS
    assert not re.search(r"<h[13-6]", _article_element(html))
    # Order of the sentences along the page.
    order = [text.index(s) for s in (S1, S2, TIP, S3, S4, S5, S6, S7, S8, S9, S10, S11A, S12, C_A)]
    assert order == sorted(order)
    # S1 and S3 are each on ONE physical line (the date gate attributes a date by its source line) and name Drik Panchang.
    lines = [ln for ln in _template_nocomment().splitlines() if "September" in ln]
    assert len(lines) == 2
    assert lines[0].strip() == ('<p>Navratri 2027 begins on <strong>Thursday, 30 September 2027 (Drik Panchang, New Delhi)'
                                '</strong>, the Pratipada of Ashwina&rsquo;s bright fortnight. This page gives the date, how it '
                                'is reckoned, and why the sunrise rule does not give it.</p>')
    assert lines[1].strip() == ('<p>Navratri begins on <strong>Thursday, 30 September 2027 (Drik Panchang, New Delhi)</strong>, '
                                'in IST. That is the date this site&rsquo;s festival calendar and its <a href="/festivals">'
                                'festivals page</a> carry.</p>')
    # The date gate reads the page as strict, and Drik's date is the registry's.
    gate = _gate()
    assert gate.is_strict(Path(f"{SLUG}.html"))
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph, or a dropped one, is red.
    assert (S5 + " More.") not in _paragraphs(client) and S5 in _paragraphs(client)
    assert _paragraphs(client).count(S12) == 1 and _paragraphs(client).count(S2) == 1


def test_nv_s5_says_the_sunrise_rule_does_not_give_the_date_and_s9_gives_the_page_no_rule(client):
    text = _text(client)
    # S5, S1B, S9 and S9B are the whole of the page's reckoning claim: the sunrise rule does NOT give this date, counting
    # the tithi running at sunrise gives the Pratipada to no day, and the page chooses no day by a rule of its own. It
    # says nothing about what the reference lacks (Rao's "already occurred" is ambiguous for 2027).
    assert S5 in text and S1B in text and S9 in text and S9B in text and S10C in text
    # S1B, S5 and the closing callout's first sentence, plus the callout's own label "What this page does not give".
    assert text.count("does not give") == 4 and "no rule" in text
    assert text.count("no rule") == 1 == S5.count("no rule")
    assert text.count("rule of its own") == 2 == S5.count("rule of its own") + S9B.count("rule of its own")
    assert text.count("states no rule of its own") == 1 and text.count("by a rule of its own") == 1
    assert "claims none" not in text and "the reference" not in text and "reference has" not in text
    # The sunrise rule is stated once as a general rule (S7), as the sunrise-to-sunset day once (S10), and never applied
    # to the Pratipada.
    # S9 names the same words once more, to say that counting them gives the Pratipada to no day.
    assert text.count("running at sunrise") == 2 == S7.count("running at sunrise") + S9.count("running at sunrise")
    for body in (text, _visible_template_text(), _registry_text()):
        assert not re.search(NV_CLASSES["reckoning"][0], body, re.IGNORECASE), body
    # `because` is on the page once, in the shared "no sourced window" clause.
    assert text.lower().count("because") == 1 == S2.lower().count("because")
    # Each of those words is an exact count of printed text, not of a longer paragraph.
    assert text.count("window") == 3 and text.count("time window for any rite") == 2
    assert text.count("no sourced window to give") == 1
    # The corpus line the rule rests on, as printed (L2379-2384) and the day definition (L1786-1787).
    ref = (_ROOT / "src/astro_ai/knowledge/vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "Look at the sunrise to determine a Tithi." in ref[2378] and "span 2 civil days" in ref[2379]
    assert "A day starts at the time of sunrise and ends at the time of sunset." in ref[1785]
    assert "changes by exactly 12°" in ref[2111] and "tithis 1–15 are Shukla" in ref[2119]
    # The retired overstatements are gone from every surface (positive control: they are what the old sentences said).
    visible, registry = _visible_template_text(), _registry_text()
    for retired in (_OLD_S9B, _OLD_S10B):
        for where, body in (("text", text), ("template", visible), ("registry", registry)):
            assert retired not in body.replace("’", "'"), (where, retired)
    assert "has no rule for a tithi that no sunrise reaches" not in text
    # The retired S4 / FAQ 1 attribution (Drik does not print Ashwina or Shukla against the day) is on no surface.
    for where, body in (("text", text), ("template", visible), ("registry", registry)):
        assert _OLD_S4 not in body and _OLD_FAQ1 not in body and "prints the day against" not in body, where
        assert not re.search(r"drik panchang[^.]{0,40}(?:prints|lists|records)[^.]{0,40}(?:ashwina|shukla)", body, re.IGNORECASE), where
    assert "prints the day against" in _OLD_S4 and _OLD_FAQ1 in "against Ashwina, Shukla Pratipada."
    assert re.search(r"drik panchang[^.]{0,40}prints[^.]{0,40}ashwina", _OLD_S4, re.IGNORECASE)
    # Survivor controls: the replacement S4 is printed once, and neither it nor the entry's FAQ 1 prints a month or paksha for Drik.
    assert text.count(S4) == 1 and _OLD_S4 not in S4 and "Shukla" not in S4 and "Ashwina" not in S4
    old_s9b = "This site’s reference has no rule for a tithi that no sunrise reaches, so this page claims none."
    old_s10 = "The Pratipada is running through Thursday’s daytime and has ended before Friday’s sunrise"
    assert _OLD_S9B in old_s9b and _OLD_S10B in old_s10
    # Survivor controls: the replacements ARE printed, once, and contain neither retired phrase.
    assert S10B in text and "begins within Thursday’s daytime" in text and text.count("begins within") == 1
    assert "does not choose a day by a rule of its own" in text and "gives it to no day" in text
    assert _OLD_S9B not in S9 + S9B and _OLD_S10B not in S10B
    # Controls: the check does catch a rule given.
    assert re.search(NV_CLASSES["reckoning"][0], "so the sunrise rule gives Thursday", re.IGNORECASE)
    assert not re.search(NV_CLASSES["reckoning"][0], S5 + " " + S10C, re.IGNORECASE)


def test_nv_only_30_september_and_2027_and_12_degrees_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        # One month name on the page, September, only ever after 30.
        assert set(_MONTHS.findall(body)) == {"September"}, where
        assert all(m == "30" for m in re.findall(r"\b(\d{1,2}) September\b", body)), where
        assert len(re.findall(r"\b30 September\b", body)) == len(re.findall(r"\bSeptember\b", body)), where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        assert not re.search(r"\d:\d\d|\b\d{1,2}\.\d{2}\b", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(minutes?|hours?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body), where
    assert set(re.findall(r"\d+", text)) == {"30", "2027", "12"}
    assert set(re.findall(r"\d+", template)) == {"30", "2027", "12"}
    assert set(re.findall(r"\d+", registry)) == {"30", "2027"}
    # S1 and S3 carry the date, one each; "30 September" is nowhere else on the page.
    assert text.count("30 September") == 2 == template.count("30 September")
    assert text.count("September") == 2 and template.count("September") == 2
    assert text.count("2027") == 2 + 1 + 1 == template.count("2027")  # S1 x2, S3, the closing callout
    assert text.count("12 degrees") == 1
    # The weekdays: Wednesday only in S7B; Friday and Thursday never as a date.
    assert {d for d in _WEEKDAYS if d in text} == {"Wednesday", "Thursday", "Friday"}
    assert {d for d in _WEEKDAYS if d in registry} == {"Thursday", "Friday"}
    assert text.count("Wednesday") == 1 == S7B.count("Wednesday")
    for body in (text, template):
        assert body.count("Thursday") == sum(s.count("Thursday") for s in SENTENCES) == 7
        assert body.count("Friday") == sum(s.count("Friday") for s in SENTENCES) == 4
    assert not re.search(r"(Wednesday|Friday)[^.;]{0,25}\d", text.replace("Friday’s", "Friday"))
    # Controls: the patterns catch what they forbid.
    assert set(re.findall(r"\d+", "30 September 2027 and 1 October")) == {"30", "2027", "1"}
    assert _MONTHS.search("in March") and _MONTHS.search("30 September") and not _MONTHS.search("may differ")
    assert re.search(r"\d:\d\d", "at 08:06") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 8 am", re.IGNORECASE)
    assert re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "the 1st") and re.findall(r"\b(\d{1,2}) September\b", "29 September") == ["29"]


def test_nv_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    # Computed from the pinned sentences, then pinned as literals so a miscount of either shows.
    expected = {"Dussehra": 1, "Mahalaya": 1, "Drik Panchang": 7, "amanta": 2, "purnimanta": 1, "Ashwina": 2,
                "Pratipada": 8, "Amavasya": 2, "Chaturdashi": 1, "Dwitiya": 1, "Shukla": 2, "rite": 3, "story": 1,
                "good for": 1, "clock time": 3, "New Delhi": 3, "IST": 1, "Navratri": 3}
    for word, n in expected.items():
        assert sum(s.count(word) for s in SENTENCES) + TIP.count(word) == n, word
        assert text.count(word) == n, word
        assert template.count(word) == n, word
    # The two names of the neighbours are on S12 only and carry no date, link or detail.
    assert text.count("Dussehra") == 1 == S12.count("Dussehra") and text.count("Mahalaya") == 1 == S12.count("Mahalaya")
    assert not re.search(r"\d", S12) and _template_nocomment().split("The days around it")[1].split("</p>")[0].count("<a ") == 1
    for name in ("Dussehra", "Mahalaya", "Ghatasthapana", "Durga", "Sharad"):
        assert name not in registry, name
    # The festival calendar Pratipada: "Pratipada at sunrise" is never written, with or without a Drik Panchang attached.
    assert "Pratipada at sunrise" not in text and "Pratipada at sunrise" not in registry
    # A stray extra mention fails the count rather than hiding.
    assert (text + " Dussehra").count("Dussehra") == 2 != 1
    # S11: both counts named, the one the site follows stated, and the registry carries the same convention in the FAQ.
    assert text.count("this page follows the amanta count") == 1
    assert "purnimanta" in registry and "amanta" in registry
    # Both of S11's months (Ashwina) are the same name; no other month name and no school is named.
    for word in ("Kartika", "Bhadrapada", "Chaitra", "Margashirsha", "Adhik", "adhika", "nija", "smarta", "vaishnava", "sect"):
        assert word not in text and word not in registry, word


def test_nv_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        for cls, (rx, _positives) in NV_CLASSES.items():
            found = re.search(rx, body, re.IGNORECASE)
            assert not found, (where, cls, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
        found = NV_BAN.search(body)
        assert not found, (where, found.group(0))
        assert not _MONTHS.search(body.replace("September", "")), where
        low = body.lower()
        for name in _NAMES_ABSENT:
            assert name not in low, (where, name)
    # The Jinja comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    assert "Ghatasthapana" in _template_source() and "Ghatasthapana" not in rendered
    # Positive controls: every class catches every word it exists for.
    for cls, (rx, positives) in NV_CLASSES.items():
        assert positives, cls
        for written in positives:
            assert re.search(rx, written, re.IGNORECASE), (cls, written)
            assert NV_BAN.search(written), (cls, written)
    # Survivor controls: the words the page DOES print trip no class, and each is printed on the page or the entry.
    assert _SURVIVORS
    whole = rendered + " " + registry
    for survivor in _SURVIVORS:
        assert not NV_BAN.search(survivor), survivor
        assert survivor in whole, survivor
    for sentence in SENTENCES + (TIP,):
        assert not NV_BAN.search(sentence), sentence
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "ravine", "festival", "Shukla", "Moon", "Thursday",
                 "Friday", "Dwitiya", "civil days", "ephemeris", "sunrise rule does not give it", "what rule Drik Panchang applies"):
        assert not NV_BAN.search(safe), safe
    # The two sentences that look closest to the banned shapes are not caught.
    assert not NV_BAN.search(S5) and not NV_BAN.search(S10C) and not NV_BAN.search(S1B)
    assert NV_BAN.search("Drik Panchang applies the sunrise rule") and not NV_BAN.search("what rule Drik Panchang applies")


def test_nv_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    assert a.title == "Navratri 2027: Date, and Why the Sunrise Rule Cannot Give It"
    assert a.seo_title == "Navratri 2027: Date, 30 September"
    assert a.seo_description == ("Navratri 2027 begins on Thursday, 30 September (Drik Panchang, New Delhi), the Pratipada of "
                                 "Ashwina. How the date is reckoned, and why sunrise cannot give it.")
    assert a.summary == ("Navratri 2027 begins on Thursday, 30 September 2027 (Drik Panchang, New Delhi), the Pratipada of "
                         "Ashwina's bright fortnight. This page states the date, how it is reckoned, and why the sunrise "
                         "rule does not give it, with no clock time and no window for any rite.")
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    assert a.related == ("diwali-2027", "ganesh-chaturthi-2027", "vivah-muhurat-2027", "dussehra-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # Appended after Pongal (the registry order the festivals card depends on); Sarva Pitru Amavasya 2027 is now the last
    # article, then Pitru Paksha 2027, Anant Chaturdashi 2027, Rishi Panchami 2027, Hartalika Teej 2027, Onam 2027 and
    # Dussehra 2027.
    assert [x.slug for x in ARTICLES if x.slug.startswith("navratri")] == [SLUG]
    # Chhath Puja 2027 (slice 34) is now the LAST article: any "last", "second-to-last" or "before those" in the comment above
    # predates it, and the pins below are the authority.
    assert ARTICLES[-1].slug == "chhath-puja-2027"  # slice 34; every pin below shifted by one again
    assert ARTICLES[-2].slug == "bhai-dooj-2027"  # slice 33; every pin below shifted by one again
    assert ARTICLES[-3].slug == "govardhan-puja-2027"  # slice 32; every pin below shifted by one again
    assert ARTICLES[-4].slug == "narak-chaturdashi-2027"  # slice 31; every pin below shifted by one again
    assert ARTICLES[-5].slug == "dhanteras-2027"  # slice 30; the pins below shifted by one
    assert ARTICLES[-6].slug == "karva-chauth-2027"  # slice 29; the comment above predates slices 28 and 29
    assert ARTICLES[-7].slug == "sharad-purnima-2027" and ARTICLES[-8].slug == "mahalaya-amavasya-2027"
    assert ARTICLES[-9].slug == "pitru-paksha-2027" and ARTICLES[-10].slug == "anant-chaturdashi-2027"
    assert ARTICLES[-11].slug == "rishi-panchami-2027" and ARTICLES[-12].slug == "hartalika-teej-2027"
    assert ARTICLES[-13].slug == "onam-2027" and ARTICLES[-14].slug == "dussehra-2027"
    assert ARTICLES[-15] is a and ARTICLES[-16].slug == "pongal-2027"
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence.
    row = next(f for f in FESTIVALS if f.slug == "navratri")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    assert n_sentences >= 10
    for word in ("ghatasthapana", "nine forms", "nine nights", "durga", "saptashati", "chalisa", "kanya pujan", "garba",
                 "dandiya", "sharad", "barley", "clay pot", "sendha", "kuttu", "singhara", r"\bvrat"):
        assert not re.search(word, page), word
    # The registry's observance_window "sunrise" is wrong for 2027 (#1764): it is data here, never printed or repeated.
    assert row.observance_window == "sunrise" and "observance_window" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert not getattr(a, "llm_summary", "")
    # Controls: a copied registry sentence would be caught by the comparison above.
    first = " ".join(re.split(r"(?<=[.;—।])\s+", row.significance)[0].lower().split())
    assert first and first in (first + " " + page)


def test_nv_faqs_state_the_date_the_no_sunrise_answer_and_what_the_page_does_not_give():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES

    a = _article()
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert q1["q"] == "When is Navratri in 2027?"
    assert q2["q"] == "Which day is the Pratipada day in 2027, given that no sunrise falls in it?"
    assert q3["q"] == "What does this page not give?"
    row = next(f for f in FESTIVALS if f.slug == "navratri")
    # 1: the date, the Drik source, the rule as the registry carries it, and the same-day-under-both-counts sentence.
    assert f"{_day(_nv())}, as listed by Drik Panchang for New Delhi" in q1["a"]
    assert ("as listed by Drik Panchang for New Delhi, which prints the Pratipada as running into early Friday morning. "
            "As this page defines it, Navratri begins on the Pratipada of the waxing fortnight of Ashwina.") in q1["a"]
    assert row.rule == "Ashwina Shukla Pratipada" and _OLD_FAQ1 not in q1["a"] and "Shukla" not in q1["a"]
    assert ("This site's calendar follows the amanta count; on this site's reading of the two month-end conventions, the waxing fortnight carries the same month name under the "
            "purnimanta count, so the day is the same under both.") in q1["a"]
    # 2: no sunrise falls in it; the window words; the sunrise tithis; no rule claimed; Drik's rule not asserted.
    start, end = _nv_bounds()
    sw, ew = _window_words(start, end)
    assert q2["a"].startswith("Thursday is the date Drik Panchang gives.")
    assert f"begins on {sw}, and ends {ew} (computed here, not taken from Drik Panchang)" in q2["a"]
    assert "so no sunrise falls within it: the tithi at Thursday's sunrise is Amavasya and at Friday's it is Dwitiya." in q2["a"]
    assert ("Counting the tithi that is running at sunrise gives the Pratipada to no day, and this page does not choose a "
            "day by a rule of its own.") in q2["a"]
    assert "has no rule for a tithi" not in q2["a"] and "claims none" not in q2["a"]
    assert "Thursday is the only day whose daytime the Pratipada touches" in q2["a"]
    assert q2["a"].endswith("It does not say what rule Drik Panchang applies.")
    # 3: what the page does not give, in its own words (the page's closing callout, condensed).
    assert q3["a"].startswith("It gives no clock time and no time window for any rite, says nothing of what the day is good for")
    assert "tells no story of it, because this site has no sourced statement of any of these" in q3["a"]
    assert "The date is Drik Panchang's for New Delhi" in q3["a"] and "this site's own computation, given in words" in q3["a"]
    for f in a.faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        assert "2026" not in both and "2028" not in both
        assert not NV_BAN.search(both), (f["q"], NV_BAN.search(both).group(0))
        assert set(re.findall(r"\d+", both)) <= {"2027", "30"}, f["q"]
        assert "Pratipada at sunrise" not in both
    # Textually distinct from every other article's FAQ answers, and from each other.
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not ({f["a"] for f in a.faqs} & others)
    assert len({f["a"] for f in a.faqs}) == len(a.faqs)
    # No other article's answer is a prefix of one of these, and none of these is a rewording by a shared tail.
    assert not any(f["a"].endswith("is the reference for yours.") for f in a.faqs)
    # Controls: the distinctness test would catch a copied answer.
    diwali = next(x for x in ARTICLES if x.slug == "diwali-2027")
    assert diwali.faqs[3]["a"] not in {f["a"] for f in a.faqs}
    assert ({diwali.faqs[3]["a"]} & others) and not ({diwali.faqs[3]["a"]} & {f["a"] for f in a.faqs})


def test_nv_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Navratri 2027" in r.text
    # Control: the patch is live (a patched storage call raises), so a page that called it would have failed.
    import pytest

    with pytest.raises(AssertionError):
        storage.get("x")


def test_nv_the_page_links_exactly_the_hub_and_the_panchang_and_nothing_electional(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang", "/learn/mahalaya-amavasya-2027/"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert re.findall(r'href="/learn/[^"]*"', html) == ['href="/learn/mahalaya-amavasya-2027/"']  # #1636
    # The links are the festivals page twice (S3, the closing callout) and the Panchang once (the tip).
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 1
    assert re.findall(r'href="/learn/[^"]*"', _template_nocomment()) == ['href="/learn/mahalaya-amavasya-2027/"']
    # #1636: the one link is Mahalaya Amavasya's own page, on its own name; the path is taken out before the scan.
    low = html.lower().replace("/learn/mahalaya-amavasya-2027/", "")
    for word in ("vivah", "muhurat", "remed", "saturn", "jupiter", "manglik", "abujha", "griha", "wedding", "ganesh",
                 "diwali", "gochar", "dussehra-2027", "mahalaya-"):
        assert word not in low.replace("dussehra comes after it", ""), word
    # Dussehra is a plain word (neither a link, an anchor id nor a path); Mahalaya Amavasya is linked once, on its name.
    s12 = re.search(r"<p><a href=\"/learn/mahalaya-amavasya-2027/\">Mahalaya Amavasya</a> comes.*?</p>", html, flags=re.S).group(0)
    assert s12.count("<a ") == 1 and "Dussehra</a>" not in s12


def test_nv_the_diwali_page_links_here_once_on_dateless_words_and_the_edge_reaches_the_sitemap_and_index(client):
    src = (_TEMPLATES / "diwali-2027.html").read_text(encoding="utf-8")
    assert src.count(_DW_HOST) == 1 and src.count(f'href="/learn/{SLUG}/"') == 1
    # The sentence is the LAST of the closing callout paragraph, dateless but for the target's own year, no reason.
    assert src.count(" " + _DW_HOST + "</p>") == 1
    assert not re.search(r"\d", _DW_HOST.replace("2027", "").replace("-", ""))
    low = _DW_HOST.lower()
    assert "because" not in low and "same" not in low and "month" not in low and "opens" not in low
    assert src.startswith("{# lastmod: 2026-12-18 #}")
    host = client.get("/learn/diwali-2027/")
    assert host.status_code == 200 and host.text.count(f'href="/learn/{SLUG}/"') == 1
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text
    assert "diwali-2027" in _article().related
    # Controls: no other page of the 2027 festival set was edited to link here.
    for other in ("ganesh-chaturthi-2027", "pongal-2027", "makar-sankranti-2027"):
        assert f'href="/learn/{SLUG}/"' not in (_TEMPLATES / f"{other}.html").read_text(encoding="utf-8"), other


def test_nv_the_festivals_card_links_here_and_the_year_blind_shadow_is_pinned(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.routes import festivals as festivals_route

    row = next(f for f in FESTIVALS if f.slug == "navratri")
    assert learn_article_for(row).slug == SLUG
    assert row.dates[2026] == "2026-10-11" and row.dates[2028] == "2028-09-19"
    # /festivals cuts its cards to six months ahead, so the card for 30 September 2027 is on the page from April 2027:
    # `today` is pinned, so the test does not depend on the date it runs.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 4, 15))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text and "2027-09-30" in r.text
    # A SHADOW, recorded and pinned: `learn_article_for` matches by slug prefix only, so once 2027's Navratri has passed
    # the card carries the 2028 date (19 September 2028) and still links THIS page, which carries 2027 only. A change to
    # the shadow is a red test, not a silent one.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 4, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2028-09-19" in r.text and "2027-09-30" not in r.text
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert f"/learn/{SLUG}/" not in r.text
    # Control: the page itself prints neither of the other years' dates.
    page = _html.unescape(_squash(_article_element(_page(client))))
    assert "2026" not in page and "2028" not in page and "11 October" not in page and "19 September" not in page


def test_nv_the_hero_is_two_gold_ticks_and_one_dark_bar_between_them(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert 'id="title-nv27"' in svg and 'id="desc-nv27"' in svg and 'aria-labelledby="title-nv27 desc-nv27"' in svg
    assert "<text" not in svg and "<image" not in svg and "<circle" not in svg and "<ellipse" not in svg
    # The header comment says what the picture is NOT.
    header = re.search(r"<!--(.*?)-->", svg, flags=re.S).group(1)
    assert "states no date, time or verdict" in " ".join(header.split())
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("flame", "lamp", "diya", "pot", "face", "figure", "kalash", "goddess", "deity", "text", "image", "circle",
                 "moon", "sun", "leaf", "grain", "wave"):
        assert not re.search(rf"\b{word}\b", visible), word
    # Palette: only the four brand colours.
    colours = {c.upper() for c in re.findall(r"#[0-9a-fA-F]{6}\b", visible)}
    assert colours == {"#C8A44D", "#140F1C", "#FAF6EF"}, colours
    assert colours <= {"#C8A44D", "#9E2B25", "#140F1C", "#FAF6EF"}
    # Geometry, derived rather than typed: two gold vertical ticks and one dark bar strictly between them, touching neither.
    ticks = [tuple(map(float, m)) for m in re.findall(r'<path d="M(-?\d+\.?\d*) (-?\d+\.?\d*)L(-?\d+\.?\d*) (-?\d+\.?\d*)"', svg)]
    assert len(ticks) == 2 and len(re.findall(r"<path ", svg)) == 2
    for x1, y1, x2, y2 in ticks:
        assert x1 == x2 and y1 != y2  # vertical
    gold = re.search(r'<g fill="none" stroke="#C8A44D" stroke-width="(\d+\.?\d*)"', svg)
    assert gold and svg.count('stroke="#C8A44D"') == 1
    half = float(gold.group(1)) / 2
    assert float(gold.group(1)) <= 6  # thin
    bars = re.findall(r'<rect x="(\d+\.?\d*)" y="(\d+\.?\d*)" width="(\d+\.?\d*)" height="(\d+\.?\d*)"[^>]*fill="#140F1C"', svg)
    assert len(bars) == 1
    bx, by, bw, bh = map(float, bars[0])
    left, right = sorted(t[0] for t in ticks)
    assert left + half < bx and bx + bw < right - half  # strictly between, touching neither tick (stroke width included)
    top = min(min(t[1], t[3]) for t in ticks)
    bottom = max(max(t[1], t[3]) for t in ticks)
    assert top < by and by + bh < bottom  # the bar sits inside the ticks' span
    assert bw > bh  # a bar, not a square or a disc
    assert f'rx="{bh / 2:g}"' in svg  # fully rounded ends
    # Control: the same geometry with the bar moved onto a tick would fail the strict-between check.
    assert not (left + half < left - 1 and left - 1 + bw < right - half)
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)
    assert client.get(f"/static/learn/{SLUG}/hero.svg").status_code == 200


def test_nv_json_ld_blocks_parse_and_one_is_an_article_and_the_faq_page_carries_the_three_questions(client):
    html = _page(client)
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, flags=re.S)
    assert blocks
    nodes = []
    for b in blocks:
        data = json.loads(b)
        nodes.extend(data if isinstance(data, list) else [data])
    types = [n.get("@type") for n in nodes]
    assert any(t in ("Article", "BlogPosting", "TechArticle") for t in types), types
    faq = next(n for n in nodes if n.get("@type") == "FAQPage")
    assert [q["name"] for q in faq["mainEntity"]] == [f["q"] for f in _article().faqs]
    assert [q["acceptedAnswer"]["text"] for q in faq["mainEntity"]] == [f["a"] for f in _article().faqs]


def test_nv_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # The page asserts no rule of its own for the festival because knowledge/*.md has none: a zero for the TERMS, not the
    # concept, and data/ was absent, so this is against knowledge/*.md only. When a source lands this turns red and the
    # page's claim that it states no rule of its own is to be revisited, not edited around.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted((_ROOT / "src" / "astro_ai" / "knowledge").glob("*.md"))]
    assert len(texts) >= 5
    for term in ("navratri", "ghatasthapana", "ashwina", "sharad", "dussehra", "mahalaya", "navaratri"):
        assert not any(term in t for t in texts), term
    # Control: the scan does find a term that IS there.
    assert any("tithi" in t for t in texts) and any("amanta" in t for t in texts)
