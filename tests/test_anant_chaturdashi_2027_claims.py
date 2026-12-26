"""#2048 (slice 25): /learn/anant-chaturdashi-2027/ states one date and one source (Tuesday, 14 September 2027, Drik
Panchang, New Delhi, against Bhadrapada Shukla Chaturdashi), how the Chaturdashi is reckoned, that the sunrise rule gives
the SAME Tuesday, the amanta/purnimanta convention, and nothing else. Ganesh Visarjan is named once as a second Drik listing
for the same day and once in the closing callout as something the page does not describe.

This is the Ganesh Chaturthi shape (one agreed date), not the Rishi Panchami or Dussehra shape (a two-day disagreement):
exactly one sunrise falls within the Chaturdashi and Drik lists that sunrise's day.

The date is NOT retyped here: Anant Chaturdashi is read from `festival_registry` (Drik Panchang, New Delhi, re-fetched by the
backend-engineer on 2026-12-21 with a browser User-Agent into an empty temp directory, parsed with `python3 -I`) and
cross-checked against `tests/festival_dates_expected.json`, `adhik_maas` and `lunar_dates`. The weekdays are computed. Drik's
month page prints "Anant Chaturdashi September 14, 2027, Tuesday Bhadrapada, Shukla Chaturdashi" and "Ganesh Visarjan September
14, 2027, Tuesday ..."; its festival page prints "Anant Chaturdashi on Tuesday, September 14, 2027", "Chaturdashi Tithi Begins -
12:39 AM on Sep 14, 2027" and "Chaturdashi Tithi Ends - 02:48 AM on Sep 15, 2027" and names no midday or madhyahna rule; its day
page prints "Tithi Chaturdashi upto 02:48 AM, Sep 15" and sunrise 06:05 AM.

The Chaturdashi instants are this site's own function, bisected from `chart._tithi_at` (0-based index: 12 Trayodashi, 13
Chaturdashi, 14 Purnima), New Delhi, 1 s: Tue 2027-09-14 00:40:07 IST -> Wed 2027-09-15 02:48:36 IST (26.141 h). Sunrises
(chart._sunrise_sunset, the convention /panchang uses) Mon 06:04:42, Tue 06:05:11, Wed 06:05:40: the tithi at those three
sunrises is Trayodashi / Chaturdashi / Purnima, so exactly ONE sunrise, Tuesday's, falls within the Chaturdashi. Drik's start
and end are 1 minute 7 seconds EARLIER and 36 seconds earlier than the site's, so "another almanac may differ by a few
minutes" holds. The page prints the window in WORDS ("a little after midnight at the start of Tuesday"; "the small hours of
Wednesday"; "more than 26 hours") and this file pins the words as inequalities against the ephemeris (exact instants only
once, at +/- 2 s).

WEDNESDAY IS NAMED BY WEEKDAY ONLY, and Ganesh Visarjan gets no date of its own: scripts/verify_learn_article_dates.py reads
this page as a strict article, and a date on a line naming no registry festival fails its Gate 3.

Corpus (src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition L2108-2112; paksha L2118-2121; Rao Table 3, the
Trayodashi, Chaturdashi and Purnima rows L2141-2143; the sunrise rule L2379-2384 ("a Tithi may span 2 civil days"); a tithi
can exceed 24 hours L2388; amanta against purnimanta L2406-2419. Anant (as a festival), Ananta, Visarjan, Shesha,
Yudhishthira, Mahabharata, Kshamavani, Paryushana, madhyahna and midday have 0 word-bounded hits in knowledge/*.md (data/
was absent: against knowledge/*.md only), so the page gives the date as Drik Panchang's and claims no rule of its own for it.

DATA FLAGS for #1764, pinned and never printed: (1) `observance_window` "madhyahna, Chaturdashi prevailing" is an unsourced
term; on this site's own fifths-of-the-day reckoning the Chaturdashi does hold the whole of Tuesday's midday fifth, but the
page prints no midday claim; (2) the registry's significance and observance copy (Ananta Vishnu, Shesha, fourteen knots,
the Mahabharata, Jain Kshamavani, the procession) is unsourced and none of it is on the page; (3) the festivals card for
2028 is a year-blind shadow; (4) Drik lists Ganesh Visarjan on this day and the registry's copy says the day "closes the ten
days of Ganesh Chaturthi": the registry's own dates are exactly ten days apart for 2027, but no relation is printed. The ban
list below is class by class, each class with positive controls and each word the page DOES print with a survivor control.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "anant-chaturdashi-2027"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_KNOWLEDGE = _ROOT / "src" / "astro_ai" / "knowledge"
_EXPECTED = Path(__file__).resolve().parent / "festival_dates_expected.json"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_TRAYODASHI, _CHATURDASHI, _PURNIMA = 12, 13, 14  # 0-based `chart._tithi_at` index; the names are asserted below

# The page's sentences, verbatim (typographic apostrophes, as the page renders them; inline tags removed).
S1 = ("Anant Chaturdashi 2027 is on Tuesday, 14 September 2027 (Drik Panchang, New Delhi), the Chaturdashi of "
      "Bhadrapada’s bright fortnight.")
S1B = "This page gives the date, how it is reckoned, and which day the Chaturdashi belongs to."
S2 = "It gives no clock time and no time window for any rite, because this site has no sourced window to give."
TIP = ("A tithi starts and ends at a clock time, and sunrise moves a little from city to city. Open the Panchang and use "
       "its Change city box to see sunrise and sunset for your city and any date you choose.")
S3 = "Anant Chaturdashi is on Tuesday, 14 September 2027 (Drik Panchang, New Delhi), in IST."
S3B = "That is the date this site’s festival calendar and its festivals page carry."
S4 = "Drik Panchang prints the day against Bhadrapada, Shukla Chaturdashi."
S4B = "Drik Panchang also lists Ganesh Visarjan on this day."
S5 = "The sunrise rule explained below gives the same Tuesday."
S6 = "Chaturdashi is the fourteenth tithi of the waxing, Shukla, fortnight."
S6B = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly 12 "
       "degrees.")
S7 = "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
S7B = ("By that rule the tithi at Monday’s sunrise is Trayodashi, at Tuesday’s sunrise it is Chaturdashi, and at "
       "Wednesday’s sunrise it is Purnima.")
S8 = ("This site’s ephemeris reads the Chaturdashi as beginning a little after midnight at the start of Tuesday and ending "
      "in the small hours of Wednesday, after more than 26 hours.")
S8B = "These times are computed here, not taken from Drik Panchang; another almanac may differ by a few minutes."
S9 = ("So the Chaturdashi was not yet running at Monday’s sunrise, was running at Tuesday’s, and had ended before "
      "Wednesday’s; Tuesday is the only day on which it is running at sunrise.")
S9B = "The Chaturdashi also runs on into the small hours of Wednesday, before sunrise; this page uses the sunrise rule and no other."
S11A = "This site’s calendar follows the amanta month, which opens at the new moon."
S11B = ("Some books count the month the other way, purnimanta, in which a month ends with the end of the waxing "
        "fortnight.")
S11C = ("On this site’s reading of the two month-end conventions, the waxing fortnight carries the same month name under both counts, so Bhadrapada Shukla Chaturdashi is the same "
        "day under either; this page follows the amanta count.")
C_A = ("It does not give a clock time or a time window for any rite, and it does not say what the day is good for or "
       "what keeping it achieves.")
C_B = "It tells no story of the day."
C_V = "It does not describe Ganesh Visarjan beyond the date Drik Panchang lists for it."
C_C = "It does not say which hours of Tuesday suit any rite."
C_D = ("This site has no sourced statement of any of these, and a time that differs by city is better read from a "
       "local panchang than from a general page.")
C_E = "The date is Drik Panchang’s for New Delhi."
C_F = "The Chaturdashi start and end are this site’s own computation, given in words, and the page carries 2027 only."
C_G = "For the other dates this site tracks, see the festivals page."
CLOSE = " ".join((C_A, C_B, C_V, C_C, C_D, C_E, C_F, C_G))
# The paragraphs of the <article>, in order: nothing else is a <p>. Each is the WHOLE text of its own paragraph.
PARAS = [
    " ".join((S1, S1B)), S2, TIP, " ".join((S3, S3B)), S4, S4B, S5, " ".join((S6, S6B)), " ".join((S7, S7B)),
    " ".join((S8, S8B)), S9, S9B, " ".join((S11A, S11B, S11C)), CLOSE,
]
HEADINGS = ["The date, and where it comes from", "How the date is reckoned"]
SENTENCES = (S1, S1B, S2, S3, S3B, S4, S4B, S5, S6, S6B, S7, S7B, S8, S8B, S9, S9B, S11A, S11B, S11C,
             C_A, C_B, C_V, C_C, C_D, C_E, C_F, C_G)

_MONTHS = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# The ban list, class by class. Written fresh for this page; never loosened. Each class: (regex, positive controls it
# must catch). Words the page DOES print are in _SURVIVORS and must trip none of them.
AC_CLASSES = {
    # every rite, story, deity, thread and custom (all absent from knowledge/*.md as this festival)
    "lore": (
        r"\bananta\b|\bvishnu|\bshesha|\bsheshnag|\bserpent|\bsnake|\bthread|\bknots?\b|\btied?\b|\bwrist|yudhishthir"
        r"|mahabharat|\bkrishna|\bpandav|\bexile|\bfourteen\b|\blokas?\b|\bkshamavani|paryushan|\bjain|\bforgiv"
        r"|\bkalash|\bmurti|\bidol|\bimmers|\bprocession|(?<!ganesh )\bvisarjan|\bdurva|\bkusha|\bhaldi|\bpuris?\b"
        r"|\bsweets?\b|\bmodak|\bsaint|\bworship|\bpuja\b|\bpooja|\bfast(?:s|ed|ing)?\b|\bvrat|\bupavas|\bdiet\b|\bbath"
        r"|\bsnan|\bwomen\b|\bwoman\b|\bpurity|\bpurif|penance|\bkatha\b|\bvow\b|\blegend|\bmyth|\bscripture|\britual"
        r"|\bceremon|\bprayer|\bpray\b|\bdevotee|\bbless|\bdeity|\bgods?\b|\blord\b|\bwater\b|\bendless|\binfinite"
        r"|\bgratitude|\bhonou?r|\bknowledge",
        ("Ananta", "Vishnu", "Shesha", "Sheshnag", "a serpent", "a snake", "the thread", "fourteen knots", "a knot", "tied on the arm",
         "the wrist", "Yudhishthira", "the Mahabharata", "Krishna told the Pandavas", "Pandava", "the exile", "fourteen years",
         "the fourteen lokas", "Kshamavani", "Paryushana", "the Jain calendar", "forgiveness", "a kalash", "the murti",
         "an idol", "immersion", "the procession", "the visarjan", "a visarjan procession", "durva", "kusha grass", "haldi",
         "puris", "sweets", "modak", "a saint", "worship", "a puja", "Pooja", "a fast", "the vrat", "upavas",
         "a restricted diet", "a ritual bath", "snan", "women keep it", "a woman", "purity", "to purify", "penance",
         "the katha", "a vow", "a legend", "a myth", "scripture", "the ritual", "a ceremony", "a prayer", "devotees",
         "blessings", "the deity", "the gods", "the Lord", "water", "the endless one", "infinite", "gratitude",
         "honour", "knowledge"),
    ),
    # regions, schools and sibling festivals (Ganesh Visarjan is the one the page names, and is counted separately)
    "region_siblings": (
        r"\bnepal|\bteej|hartalika|haritalika|\bnag\b|shravana|samvatsari|agastya|balaram|\bkerala|\bmaharashtr|\bbihar"
        r"|\bindia\b|\bnorth|\bsouth\b|\bregion|\bsmarta|\bvaishnava|\bcommunit|\bsequence|\bdussehra|\bdiwali|\bonam\b"
        r"|\bnavratri|janmashtami|\bhindu|\bsects?\b|\bmarathi|\bgujarat|\bnepali|\bganesh chaturthi|\bganesh utsav"
        r"|\bganpati|\bpitru|\bshraddha|\bpurnima shraddha|\brishi panchami|\bchaturthi\b|\bbappa",
        ("Nepal", "Teej", "Hartalika Teej", "Haritalika", "Nag Panchami", "Shravana", "Samvatsari", "Agastya", "Balarama",
         "Kerala", "Maharashtra", "Bihar", "all over India", "north India", "south India", "a regional festival", "Smarta",
         "Vaishnava", "communities", "the Teej sequence", "Dussehra", "Diwali", "Onam", "Navratri", "Janmashtami",
         "Hindu", "a sect", "Marathi", "Gujarat", "Nepali", "Ganesh Chaturthi", "the Ganesh utsav", "Ganpati",
         "Pitru Paksha", "shraddha", "Rishi Panchami", "Chaturthi", "Bappa"),
    ),
    # dates, hours and windows beyond the one date; the clock, the midday and the muhurat; other years; auspiciousness
    "dates_times": (
        r"madhyahna|midday|(?<!a little after )\bmidnight|\bnoon\b|forenoon|\bmorning|\bafternoon|\bevening|\bdawn\b|\bdusk\b"
        r"|\bnights?\b|muhurat|muhurta|\bmuhurt|puja time|abhijit|chaughadiya|\blagna|pradosh|\brahu|\bprevailing"
        r"|\bwindow time|\b\d{1,2}[:.]\d{2}\b|\b\d{1,2}\s?(?:am|pm)\b|\b\d+\s*(?:minutes?|seconds?)\b"
        r"|\b(?!26\b)\d+\s+hours?\b|an hour|\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}(?:st|nd|rd|th)\b"
        r"|\bjan(?:uary)?\b|\bfebruary\b|\bmarch\b|\bapril\b|\bjune\b|\bjuly\b|\baugust\b|\boct(?:ober)?\b|\bnov(?:ember)?\b"
        r"|\bdec(?:ember)?\b|\bmay \d|\bsept?\b|\b(?!14\b)\d{1,2}\s+september|\bseptember\s+(?!2027\b)\d"
        r"|\b(?!2027\b)20\d\d\b|autumn|winter|spring|\bmonsoon|\bsharad|\bchaitra|\bvasant"
        r"|auspicious|best time|good time|lucky|favourable|\bshubh(?!\s*bhagya)|\brikta|not considered",
        ("madhyahna", "midday", "at midnight", "at noon", "noon-reckoned", "forenoon", "in the morning", "in the afternoon",
         "in the evening", "at dawn", "at dusk", "the night", "a muhurat", "muhurta", "Abhijit", "Puja Muhurat", "puja time",
         "chaughadiya", "the lagna", "pradosh", "Rahu", "prevailing", "Chaturdashi prevailing", "at 00:40", "ends at 02.48",
         "at 9 am", "at 2 pm", "30 minutes", "5 seconds", "2 hours", "an hour", "2027-09-14", "the 14th", "the 15th",
         "January", "February", "March", "April", "June", "July", "August", "October", "November", "December", "May 4",
         "Sept 14", "Sep 15", "15 September", "13 September", "16 September", "September 14", "autumn", "winter", "spring",
         "monsoon", "Sharad", "Chaitra", "Vasant", "2026", "2028", "auspicious", "best time", "good time", "lucky",
         "favourable", "shubh", "Rikta", "not considered auspicious"),
    ),
    # reckoning claims the page must not make: a rule for the festival, a rule for Drik, a day to keep, a day count after
    # a sibling festival, a relation that closes or ends another festival, a generalisation to other years
    "reckoning": (
        r"falls on 14 september by"
        r"|sunrise rule (?:gives|says|puts|places|assigns|selects|picks|makes|names|chooses|yields|would give|is clear|"
        r"decides|settles)"
        r"|(?<!rule )drik panchang (?:uses|applies|follows|takes|counts|reckons|goes|rule is|applies the)"
        r"|\bkshaya|vriddhi|viddha|vyapini|\budaya|\bthe rule is\b|the rule says|\bdrik(?: panchang)?['’]s rule"
        r"|every year|each year|\balways\b|\bannual|\busually\b|\bnormally\b|\bgenerally\b|in 2026|in 2028"
        r"|\bdays? after\b|\bdays? before\b|\bday after\b|\bday before\b|\b(?:two|three|ten|2|3|10) days?\b"
        r"|\bcloses?\b|\bconclud|\bculminat|\bfinal day\b|\blast day\b|\bmarks? the (?:end|close)\b|\bends the\b"
        r"|\btherefore (?:tuesday|wednesday)|belongs to (?:tuesday|wednesday)|\bhas already occurred|\balready occurred"
        r"|keep (?:the )?(?:tuesday|wednesday)|(?:should|must|best to) keep|\bshould be (?:kept|observed)|\bobserve on"
        r"|\bobserved on|holds (?:more|most|the)|larger share|\bgreater share|\bmost of the",
        ("it falls on 14 September by the sunrise rule", "the sunrise rule gives Tuesday", "the sunrise rule says Tuesday",
         "the sunrise rule would give Wednesday", "the sunrise rule decides", "Drik Panchang applies the sunrise rule",
         "Drik Panchang uses the udaya tithi", "Drik Panchang follows a rule", "Drik’s rule", "kshaya", "vriddhi", "viddha",
         "vyapini", "udaya tithi", "the rule is", "the rule says", "every year", "each year", "always", "annual", "usually",
         "normally", "generally", "in 2026", "in 2028", "ten days after Ganesh Chaturthi", "the day after Ganesh Chaturthi",
         "three days after", "a day before the full moon", "2 days apart", "10 days", "it closes the festival",
         "it concludes the ten days", "it culminates", "the final day", "the last day", "it marks the end", "it ends the festival",
         "therefore Tuesday", "belongs to Wednesday", "the Tithi has already occurred", "keep the Tuesday",
         "you should keep Wednesday", "observe on Tuesday", "it should be observed", "Chaturdashi holds more of the day",
         "a larger share of the day", "most of the night"),
    ),
}
AC_BAN = re.compile("|".join(f"(?:{rx})" for rx, _ in AC_CLASSES.values()), re.IGNORECASE)
# Words the page DOES print: not caught by any class, and each printed (page or registry entry).
_SURVIVORS = (
    "Anant Chaturdashi", "Chaturdashi", "Trayodashi", "Purnima", "Bhadrapada", "Shukla", "Ganesh Visarjan", "Tuesday",
    "Monday", "Wednesday", "tithi", "amanta", "purnimanta", "sunrise", "sunset", "Drik Panchang", "IST", "ephemeris", "rite",
    "story", "good for", "festival", "calendar", "Change city", "fortnight", "waxing", "12 degrees", "Moon", "Sun",
    "14 September 2027", "a little after midnight", "the small hours of Wednesday", "more than 26 hours", "exactly one sunrise",
    "window", "the same day under either", "New Delhi", "clock time", "panchang", "civil days", "the new moon",
    "the same Tuesday", "fourteenth", "which hours of Tuesday suit any rite", "what keeping it achieves",
    "this page uses the sunrise rule and no other", "bright fortnight", "on this day", "the date Drik Panchang lists for it",
)
# Names the page must not carry in any form (lower-case substrings of the rendered page, the template's visible text and
# the registry entry).
_NAMES_ABSENT = ("ananta", "vishnu", "shesha", "kalash", "murti", "yudhishthir", "mahabharat", "kshamavani", "paryushan",
                 "knot", "thread", "lokas", "jain", "madhyahna", "midday", "muhurat", "muhurta", "abhijit", "puja", "worship",
                 "vrat", "pradosh", "observance_window", "prevailing", "rikta", "auspicious", "hartalika", "teej", "onam",
                 "kerala", "maharashtra", "nepal", "shravana", "samvatsari", "chaturthi", "2026", "2028")


def _ac_iso(slug: str = "anant-chaturdashi", year: int = 2027) -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == slug).dates[year]


def _ac() -> date:
    return date.fromisoformat(_ac_iso())


def _day(d: date) -> str:
    """'Tuesday, 14 September 2027' from a date, with no zero-padded day."""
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
    """Template source with Jinja comments removed: the audit comment names dates, sources and the words the page itself
    must not print."""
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


def _idx(t: datetime) -> int:
    """The 0-based tithi index at an instant (the site's own Moon-minus-Sun, Lahiri frame)."""
    from astro_ai import chart

    return chart._tithi_at(chart.julian_day_utc(t))[0]


def _name(t: datetime) -> str:
    from astro_ai import chart

    return chart._tithi_at(chart.julian_day_utc(t))[1]


def _midnight(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, tzinfo=_IST)


def _noon(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, 12, tzinfo=_IST)


def _sun(day: date, where=_DELHI) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *where, _IST)


def _bisect(inside: datetime, outside: datetime, index: int) -> datetime:
    """The instant, to under a second, where tithi `index` stops (outside later) or starts (outside earlier)."""
    lo, hi = inside, outside
    while abs((hi - lo).total_seconds()) > 1:
        mid = lo + (hi - lo) / 2
        lo, hi = (mid, hi) if _idx(mid) == index else (lo, mid)
    return hi if outside > inside else lo


def _bounds(inside: datetime, index: int) -> tuple[datetime, datetime]:
    """(start, end) of the tithi `index` that holds `inside`, in IST, bisected on chart._tithi_at. The brackets are found
    by stepping out an hour at a time (a tithi is under 27 h), never typed."""
    assert _idx(inside) == index
    before, after = inside, inside
    for _ in range(30):
        before -= timedelta(hours=1)
        if _idx(before) != index:
            break
    for _ in range(30):
        after += timedelta(hours=1)
        if _idx(after) != index:
            break
    assert _idx(before) != index and _idx(after) != index
    return _bisect(inside, before, index), _bisect(inside, after, index)


def _ac_bounds() -> tuple[datetime, datetime]:
    """The 2027 Chaturdashi (index 13), found from the Tuesday's own sunrise (the one sunrise inside it)."""
    return _bounds(_sun(_ac())[0], _CHATURDASHI)


def _sunrise_idx(day: date) -> int:
    return _idx(_sun(day)[0])


def _window_words(start: datetime, end: datetime) -> tuple[str, str]:
    """The page's window words, DERIVED from the instants (the verdict is the inequalities, never the page text)."""
    d0, d1 = start.date(), end.date()
    sr0 = _sun(d0)[0]
    if _midnight(d0) < start < _midnight(d0) + timedelta(minutes=45):
        sw = f"a little after midnight at the start of {start:%A}"
    elif start < sr0:
        sw = f"{start:%A}, before sunrise"
    elif start < _noon(d0):
        sw = f"{start:%A} morning, after sunrise"
    else:
        sw = f"{start:%A} afternoon or later"
    sr1 = _sun(d1)[0]
    if _midnight(d1) + timedelta(hours=1) < end < _midnight(d1) + timedelta(hours=4) and end < sr1:
        ew = f"the small hours of {end:%A}"
    elif end <= _midnight(d1) + timedelta(hours=1):
        ew = f"just after midnight on {end:%A}"
    elif end < sr1:
        ew = f"before sunrise on {end:%A}, after the small hours"
    else:
        ew = f"{end:%A} after sunrise"
    return sw, ew


def _gate():
    import importlib.util
    import sys

    spec = importlib.util.spec_from_file_location(
        "verify_learn_article_dates_ac", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_ac"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_ac_registry_row_the_weekdays_and_the_ephemeris_agree():
    from astro_ai import adhik_maas, chart, lunar_dates
    from astro_ai.festival_registry import FESTIVALS

    assert chart._TITHI_NAMES[_TRAYODASHI] == "Trayodashi" and chart._TITHI_NAMES[_CHATURDASHI] == "Chaturdashi"
    assert chart._TITHI_NAMES[_PURNIMA] == "Purnima"
    row = next(f for f in FESTIVALS if f.slug == "anant-chaturdashi")
    assert _ac_iso() == "2027-09-14" and row.rule == "Bhadrapada Shukla Chaturdashi"
    assert json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["anant-chaturdashi"]["dates"]["2027"] == _ac_iso()
    ac = _ac()
    assert [(ac + timedelta(days=k)).strftime("%A") for k in (-1, 0, 1)] == ["Monday", "Tuesday", "Wednesday"]
    assert _day(ac) == "Tuesday, 14 September 2027"
    # The page's own words follow the registry date and weekdays, so a moved registry date turns this red.
    assert S1.startswith(f"Anant Chaturdashi 2027 is on {_day(ac)} (Drik Panchang, New Delhi)")
    assert S3.startswith(f"Anant Chaturdashi is on {_day(ac)} (Drik Panchang, New Delhi)")
    assert S4.endswith(f"Bhadrapada, Shukla Chaturdashi.") and row.rule in S11C
    assert row.rule.replace("Bhadrapada Shukla ", "") == "Chaturdashi" and "Bhadrapada’s bright fortnight" in S1
    # No Adhik month in 2027, so Bhadrapada is a nija month under both namings: the waxing fortnight carries the same name
    # under amanta and purnimanta (S11C). DATA only; nothing about the adhika month is printed.
    assert adhik_maas.intercalary_months(2027) == ()
    # The lunar-date helper reaches the SAME civil day as the registry (Drik's day), in the sunrise reckoning and in the
    # madhyahna reckoning alike: there is no two-day disagreement to disclose (S5 says the same Tuesday).
    for mode in ("sunrise", "madhyahna"):
        assert lunar_dates.shukla_tithi_date(2027, "Bhadrapada", 14, mode) == ac == date(2027, 9, 14), mode
    # DATA FLAG for #1764, never printed: the registry's observance_window is an unsourced term here (0 hits in
    # knowledge/*.md, below). On this site's own fifths-of-the-day reckoning the Chaturdashi holds the whole of Tuesday's
    # midday fifth, so the registry's "prevailing" is true as data; the page still prints no midday claim.
    assert row.observance_window == "madhyahna, Chaturdashi prevailing"
    sr, ss = _sun(ac)
    fifth = (ss - sr) / 5
    mid_a, mid_b = sr + 2 * fifth, sr + 3 * fifth
    start, end = _ac_bounds()
    assert start < mid_a < mid_b < end
    # DATA FLAG: Drik lists Ganesh Visarjan on this day; the registry's copy says the day closes the ten days of Ganesh
    # Chaturthi, and the registry's own dates are exactly ten days apart for 2027. Pinned as data, never printed.
    ganesh = date.fromisoformat(_ac_iso("ganesh-chaturthi"))
    assert (ac - ganesh).days == 10
    assert "Ganesh Visarjan" in row.note_en and "closes the ten days of Ganesh Chaturthi" in row.significance
    # Controls: the weekday and date checks are not vacuous.
    assert _day(ac + timedelta(days=1)) == "Wednesday, 15 September 2027" and _day(ac) != _day(ac + timedelta(days=1))


def test_ac_the_sunrise_tithi_table_and_exactly_one_sunrise_falls_in_the_chaturdashi():
    ac = _ac()
    mon, tue, wed = (ac + timedelta(days=k) for k in (-1, 0, 1))
    # S7B: the tithi at each sunrise, by the site's own names (12 Trayodashi, 13 Chaturdashi, 14 Purnima).
    got = [(_sunrise_idx(d), _name(_sun(d)[0])) for d in (mon, tue, wed)]
    assert got == [(12, "Trayodashi"), (13, "Chaturdashi"), (14, "Purnima")]
    assert S7B == (f"By that rule the tithi at {mon:%A}’s sunrise is {got[0][1]}, at {tue:%A}’s sunrise it is "
                   f"{got[1][1]}, and at {wed:%A}’s sunrise it is {got[2][1]}.")
    # S9: of every sunrise from Saturday to Friday exactly one has the Chaturdashi (index 13) running, and it is Tuesday's.
    days = [ac + timedelta(days=k) for k in range(-3, 4)]
    start, end = _ac_bounds()
    inside = [d for d in days if start <= _sun(d)[0] <= end]
    assert inside == [tue] and [d for d in days if _sunrise_idx(d) == _CHATURDASHI] == [tue]
    # The Chaturdashi begins after Monday's sunrise and before Tuesday's; it ends before Wednesday's.
    assert _sun(mon)[0] < start < _sun(tue)[0] < end < _sun(wed)[0]
    # The margins are hours, not seconds: no knife-edge sits under any sentence.
    assert _sun(tue)[0] - start > timedelta(hours=5) and _sun(wed)[0] - end > timedelta(hours=3)
    assert start - _sun(mon)[0] > timedelta(hours=15)
    # S7: a tithi can span two civil days (the Chaturdashi starts on one date and ends on the next).
    assert start.date() == tue and end.date() == wed
    # S9B: the Chaturdashi is still running in the small hours of Wednesday, before Wednesday's sunrise: the disclosure is
    # true, and it is the only part of Wednesday it covers.
    assert _idx(_midnight(wed) + timedelta(minutes=5)) == _CHATURDASHI and _idx(_sun(wed)[0]) == _PURNIMA
    # Tuesday's sunset is still Chaturdashi: data, never printed.
    assert _idx(_sun(tue)[1]) == _CHATURDASHI and _idx(_sun(mon)[1]) == _TRAYODASHI
    # S8B's "computed here ... differ by a few minutes": Drik's printed times (12:39 AM on Sep 14 and 02:48 AM on Sep 15,
    # re-fetched 2026-12-21 in raw HTML) are earlier than the site's by well under five minutes.
    drik_start = datetime(2027, 9, 14, 0, 39, tzinfo=_IST)
    drik_end = datetime(2027, 9, 15, 2, 48, tzinfo=_IST)
    assert timedelta(0) < start - drik_start < timedelta(minutes=5)
    assert timedelta(0) < end - drik_end < timedelta(minutes=5)
    # Trayodashi ends the instant the Chaturdashi begins, and the Purnima begins when it ends: data, never printed.
    t_start, t_end = _bounds(start - timedelta(minutes=5), _TRAYODASHI)
    assert abs((t_end - start).total_seconds()) <= 2
    assert t_start < _sun(mon)[0] < t_end
    assert _idx(end + timedelta(seconds=2)) == _PURNIMA and _idx(end - timedelta(seconds=2)) == _CHATURDASHI
    # Control: the sunrise-tithi test is not vacuous (the Chaturdashi is at NO sunrise a day away).
    assert _sunrise_idx(mon) != _CHATURDASHI and _sunrise_idx(wed) != _CHATURDASHI


def test_ac_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move():
    ac = _ac()
    tue, wed = ac, ac + timedelta(days=1)
    start, end = _ac_bounds()
    # "a little after midnight at the start of Tuesday": midnight < start < midnight + 45 minutes.
    assert _midnight(tue) < start < _midnight(tue) + timedelta(minutes=45) and start < _sun(tue)[0]
    assert _idx(start - timedelta(seconds=2)) == _TRAYODASHI and _idx(start + timedelta(seconds=2)) == _CHATURDASHI
    # "the small hours of Wednesday": 01:00 < end < 04:00 on Wednesday, before Wednesday's sunrise.
    assert _midnight(wed) + timedelta(hours=1) < end < _midnight(wed) + timedelta(hours=4) and end < _sun(wed)[0]
    assert _idx(end - timedelta(seconds=2)) == _CHATURDASHI and _idx(end + timedelta(seconds=2)) == _PURNIMA
    # "after more than 26 hours": at least 26 and under 27.
    assert timedelta(hours=26) <= end - start < timedelta(hours=27)
    # The words, derived from the numbers, are the words the page and the FAQ print.
    sw, ew = _window_words(start, end)
    assert (sw, ew) == ("a little after midnight at the start of Tuesday", "the small hours of Wednesday")
    assert f"as beginning {sw} and ending in {ew}, after more than 26 hours." in S8
    a2 = _article().faqs[1]["a"].replace("'", "’")
    assert f"the Chaturdashi begins {sw} and ends in {ew}, after more than 26 hours" in a2
    # The same ephemeris, to the second (the ONE place exact instants are pinned): Tue 00:40:07 -> Wed 02:48:36 IST.
    assert abs((start - datetime(2027, 9, 14, 0, 40, 7, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 9, 15, 2, 48, 36, tzinfo=_IST)).total_seconds()) <= 2
    # Controls: the words are DERIVED from the instants, so moving an instant across a bound moves the words and the
    # inequalities above go red. A page that kept these words while the ephemeris moved would be caught.
    assert _window_words(start - timedelta(hours=2), end)[0] == "Monday afternoon or later"
    assert _window_words(start + timedelta(hours=2), end)[0] == "Tuesday, before sunrise"
    assert _window_words(start + timedelta(hours=7), end)[0] == "Tuesday morning, after sunrise"
    assert _window_words(start + timedelta(hours=14), end)[0] == "Tuesday afternoon or later"
    assert _window_words(start, end - timedelta(hours=2))[1] == "just after midnight on Wednesday"
    assert _window_words(start, end + timedelta(hours=2))[1] == "before sunrise on Wednesday, after the small hours"
    assert _window_words(start, end + timedelta(hours=4))[1] == "Wednesday after sunrise"
    assert not (_midnight(tue) < start + timedelta(hours=1) < _midnight(tue) + timedelta(minutes=45))
    assert not (timedelta(hours=26) <= (end - timedelta(hours=1)) - start < timedelta(hours=27))
    assert not (_midnight(wed) + timedelta(hours=1) < end + timedelta(hours=2) < _midnight(wed) + timedelta(hours=4))


def test_ac_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these(client):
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
    order = [text.index(s) for s in (S1, S2, TIP, S3, S4, S4B, S5, S6, S7, S8, S9, S9B, S11A, C_A)]
    assert order == sorted(order)
    # S1 and S3 are each on ONE physical line (the date gate attributes a date by its source line) and name Drik Panchang;
    # no line carries two dates; Ganesh Visarjan has no date line of its own.
    lines = [ln.strip() for ln in _template_nocomment().splitlines() if "September" in ln]
    assert len(lines) == 2, lines
    assert lines[0] == ('<p>Anant Chaturdashi 2027 is on <strong>Tuesday, 14 September 2027 (Drik Panchang, New Delhi)</strong>, '
                        'the Chaturdashi of Bhadrapada&rsquo;s bright fortnight. This page gives the date, how it is '
                        'reckoned, and which day the Chaturdashi belongs to.</p>')
    assert lines[1] == ('<p>Anant Chaturdashi is on <strong>Tuesday, 14 September 2027 (Drik Panchang, New Delhi)</strong>, '
                        'in IST. That is the date this site&rsquo;s festival calendar and its <a href="/festivals">'
                        'festivals page</a> carry.</p>')
    assert all(len(re.findall(r"\b\d{1,2} September\b", ln)) == 1 and "Drik Panchang" in ln for ln in lines)
    assert not [ln for ln in _template_nocomment().splitlines() if "Visarjan" in ln and re.search(r"September|\d{1,2}:\d\d", ln)]
    # The date gate reads the page as strict, with every date attributed, and Drik's date is the registry's.
    gate = _gate()
    assert gate.is_strict(Path(f"{SLUG}.html"))
    claims, unclaimed, _n, _bare = gate.collect_claims()
    mine = [c for c in claims if c.path.name == f"{SLUG}.html"]
    assert len(mine) == 2 and not [u for u in unclaimed if u.path.name == f"{SLUG}.html"]
    assert _template_source().startswith("{# lastmod: 2026-12-25 #}")
    # The source stamp sits next to the date, as a Jinja comment that never renders.
    src = _template_source()
    assert "geoname-id 1261481" in src and "re-fetched 2026-12-21" in src and "backend-engineer" in src
    assert "geoname-id" not in text and "backend-engineer" not in text
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph, or a dropped one, is red.
    assert (S5 + " More.") not in _paragraphs(client) and S5 in _paragraphs(client)
    assert _paragraphs(client).count(S2) == 1 and _paragraphs(client).count(S4) == 1 and _paragraphs(client).count(S4B) == 1


def test_ac_the_page_attributes_the_date_to_drik_agrees_with_the_sunrise_rule_and_makes_no_midday_claim(client):
    text = _text(client)
    visible, registry = _visible_template_text(), _registry_text()
    # S5, S8B, S9 and S9B are the whole of the page's reckoning claim: the sunrise rule explained below gives the same
    # Tuesday, the times are computed here, exactly one sunrise day, and the page uses the sunrise rule and no other.
    for s in (S5, S9, S9B):
        assert s in text, s
    assert text.count("the same Tuesday") == 1 == S5.count("the same Tuesday")
    assert text.count("sunrise rule") == 2 == S5.count("sunrise rule") + S9B.count("sunrise rule")
    assert text.count("this page uses the sunrise rule and no other") == 1
    # The sunrise rule is stated once as a general rule (S7), once as a count of days (S9), and never as "the rule gives
    # Tuesday" or as a rule Drik applies.
    assert text.count("running at sunrise") == 2 == S7.count("running at sunrise") + S9.count("running at sunrise")
    for body in (text, visible, registry):
        assert not re.search(AC_CLASSES["reckoning"][0], body, re.IGNORECASE), body
    # `because` is on the page once, in the shared "no sourced window" clause; the page prints "midnight" once.
    assert text.lower().count("because") == 1 == S2.lower().count("because")
    assert text.lower().count("midnight") == 1 == S8.lower().count("midnight") and text.count("a little after midnight") == 1
    assert "midnight" not in registry.replace("a little after midnight", "").lower()
    # Drik's own fact is the date, the Visarjan listing, and nothing about how Drik chooses (its festival page prints no
    # rule, no midday and no madhyahna): the only sentences that name a rule are the page's own.
    assert not re.search(r"drik panchang[^.]{0,60}\b(?:rule|reckon|chooses|counts)", text, re.IGNORECASE)
    # No statement of which tithi holds midday on the Tuesday, on any surface.
    for body in (text, visible, registry):
        assert not re.search(r"midday|madhyahna|holds (?:more|most|the)|prevailing|\bnoon\b", body, re.IGNORECASE), body
    # Controls: the check does catch a rule given, and does not catch what the page says.
    assert re.search(AC_CLASSES["reckoning"][0], "so the sunrise rule gives Tuesday", re.IGNORECASE)
    assert re.search(AC_CLASSES["reckoning"][0], "ten days after Ganesh Chaturthi", re.IGNORECASE)
    assert re.search(AC_CLASSES["reckoning"][0], "Drik Panchang applies the sunrise rule", re.IGNORECASE)
    assert not re.search(AC_CLASSES["reckoning"][0], S5 + " " + S7B + " " + S9 + " " + S9B + " " + S4B, re.IGNORECASE)
    # The corpus lines the page rests on, as printed.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "Look at the sunrise to determine a Tithi." in ref[2378] and "span 2 civil days" in ref[2379]
    assert "changes by exactly 12°" in ref[2111] and "tithis 1–15 are Shukla" in ref[2119]
    # Rao Table 3: the Chaturdashi row is the 14th Shukla tithi (the Shukla column is the first), not the Krishna 29th.
    assert ref[2126].startswith("| Shukla | Krishna | Name")
    assert ref[2140] == "| 13th | 28th | Trayodasi | Jupiter |" and ref[2141] == "| 14th | 29th | Chaturdasi | Venus |"
    assert ref[2142].startswith("| 15th | — | Paurnami") and "(Full Moon)" in ref[2142]
    assert "Jupiter" not in text and "Venus" not in text and "Jupiter" not in registry and "Venus" not in registry
    assert "A tithi can exceed 24 hours" in ref[2387]
    assert "Purnimanta vs amanta" in ref[2405]
    # S6: "the fourteenth tithi of the Shukla fortnight" is the 14th row of the Shukla column.
    assert S6.startswith("Chaturdashi is the fourteenth tithi of the waxing, Shukla, fortnight")
    # The corpus calls Chaturdashi Rikta and "not considered auspicious" (L2479-2480); the page does NOT print a verdict.
    assert "Chaturdasi tithi (14th lunar day) is usually not" in ref[2478]
    for body in (text, visible, registry):
        assert not re.search(r"rikta|auspicious|not considered", body, re.IGNORECASE)


def test_ac_only_14_september_2027_and_these_digits_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        # One month name on the page, September, only ever after 14.
        assert set(_MONTHS.findall(body)) == {"September"}, where
        assert set(re.findall(r"\b(\d{1,2}) September\b", body)) == {"14"}, where
        assert len(re.findall(r"\b14 September\b", body)) == len(re.findall(r"\bSeptember\b", body)), where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        assert not re.search(r"\d:\d\d|\b\d{1,2}\.\d{2}\b", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(minutes?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body), where
        assert set(re.findall(r"\b(\d+) hours?\b", body)) <= {"26"}, where
    # The digits: the date and year, "12 degrees", "more than 26 hours"; nothing else.
    assert set(re.findall(r"\d+", text)) == {"14", "2027", "12", "26"}
    assert set(re.findall(r"\d+", template)) == {"14", "2027", "12", "26"}
    assert set(re.findall(r"\d+", registry)) == {"14", "2027", "26"}
    # The date is on the page twice (S1, S3) and in the template twice; "14 September" is nowhere else.
    assert text.count("14 September") == 2 == template.count("14 September")
    assert text.count("September") == 2 and template.count("September") == 2
    assert text.count("14 September 2027") == 2
    assert text.count("2027") == 2 + 1 + 1 == template.count("2027")  # S1's "Anant Chaturdashi 2027", S1, S3 and the closing callout
    assert text.count("12 degrees") == 1 and text.count("more than 26 hours") == 1
    # The weekdays: Monday, Tuesday and Wednesday, and no other; Monday only in S7B and S9; Wednesday never dated.
    assert {d for d in _WEEKDAYS if d in text} == {"Monday", "Tuesday", "Wednesday"}
    assert {d for d in _WEEKDAYS if d in template} == {"Monday", "Tuesday", "Wednesday"}
    assert {d for d in _WEEKDAYS if d in registry} == {"Monday", "Tuesday", "Wednesday"}
    for body in (text, template):
        for day in ("Monday", "Tuesday", "Wednesday"):
            assert body.count(day) == sum(s.count(day) for s in SENTENCES), day
    assert text.count("Monday") == 2 == S7B.count("Monday") + S9.count("Monday")
    assert re.findall(r"Tuesday, \d+ \w+ \d{4}", text) == ["Tuesday, 14 September 2027"] * 2
    assert not re.search(r"(Wednesday|Monday)[^.;]{0,25}\d", text.replace("Wednesday’s", "Wednesday").replace("Monday’s", "Monday")
                         .replace("more than 26 hours", ""))
    assert not re.search(r"\b(?:Wednesday|Monday), \d", text) and "15 September" not in text + template + registry
    # Controls: the patterns catch what they forbid.
    assert set(re.findall(r"\d+", "14 September 2027 and 15 September")) == {"14", "2027", "15"}
    assert re.findall(r"\b(\d{1,2}) September\b", "15 September") == ["15"]
    assert _MONTHS.search("in March") and _MONTHS.search("14 September") and not _MONTHS.search("may differ")
    assert re.search(r"\d:\d\d", "at 00:40") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 9 am", re.IGNORECASE)
    assert re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "the 14th") and not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "fourteenth")


def test_ac_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    # Computed from the pinned sentences, then pinned as literals so a miscount of either shows.
    expected = {"Anant Chaturdashi": 2, "Drik Panchang": 7, "amanta": 2, "purnimanta": 1, "Bhadrapada": 3, "Chaturdashi": 12,
                "Ganesh Visarjan": 2, "Trayodashi": 1, "Purnima": 1, "Shukla": 3, "rite": 3, "story": 1, "good for": 1,
                "clock time": 3, "New Delhi": 3, "IST": 1, "Tuesday": 8, "Wednesday": 4, "Monday": 2}
    for word, n in expected.items():
        assert sum(s.count(word) for s in SENTENCES) + TIP.count(word) == n, word
        assert text.count(word) == n, word
        assert template.count(word) == n, word
    # Ganesh is named only as Ganesh Visarjan; Trayodashi and Purnima are named once each, in S7B, with no date, link or
    # detail.
    assert text.count("Ganesh") == text.count("Ganesh Visarjan") == 2
    assert text.count("Trayodashi") == 1 == S7B.count("Trayodashi") and text.count("Purnima") == 1 == S7B.count("Purnima")
    assert "<a" not in re.search(r"<p>A tithi belongs.*?</p>", _template_nocomment(), flags=re.S).group(0)
    # A stray extra mention fails the count rather than hiding.
    assert (text + " Ganesh").count("Ganesh") == 3 != 2
    # S11: both counts named, the one the site follows stated, and the registry carries the same convention in the FAQ.
    assert text.count("this page follows the amanta count") == 1
    assert "purnimanta" in registry and "amanta" in registry
    # Ganesh Chaturthi is not named at all (the related slug carries it), and no other month name, no school and no deity.
    assert "Chaturthi" not in text and "Chaturthi" not in registry and "Chaturthi" not in template
    for word in ("Ashwina", "Kartika", "Shravana", "Chaitra", "Margashirsha", "Adhik", "adhika", "nija", "smarta", "vaishnava",
                 "sect", "Vishnu", "Shiva", "Ganesha", "Ananta", "Pitru", "Rishi"):
        assert word not in text and word not in registry, word


def test_ac_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        for cls, (rx, _positives) in AC_CLASSES.items():
            found = re.search(rx, body, re.IGNORECASE)
            assert not found, (where, cls, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
        found = AC_BAN.search(body)
        assert not found, (where, found.group(0))
        low = body.lower()
        for name in _NAMES_ABSENT:
            assert name not in low, (where, name)
        # Only September, and only after 14: the other months are caught by the months pattern too.
        assert not _MONTHS.search(body.replace("September", "")), where
    # The audit comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    assert "Yudhishthira" in _template_source() and "Yudhishthira" not in rendered and "Kshamavani" in _template_source()
    # Positive controls: every class catches every word it exists for.
    for cls, (rx, positives) in AC_CLASSES.items():
        assert len(positives) >= 15, cls
        for written in positives:
            assert re.search(rx, written, re.IGNORECASE), (cls, written)
            assert AC_BAN.search(written), (cls, written)
    # Survivor controls: the words the page DOES print trip no class, and each is printed on the page or the entry.
    whole = rendered + " " + registry
    for survivor in _SURVIVORS:
        assert not AC_BAN.search(survivor), survivor
        assert survivor in whole, survivor
    for sentence in SENTENCES + (TIP,):
        assert not AC_BAN.search(sentence), sentence
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "ravine", "festival", "Shukla", "Moon", "Tuesday", "Monday", "Wednesday", "Chaturdashi",
                 "Trayodashi", "civil days", "ephemeris", "the sunrise rule explained below gives the same Tuesday",
                 "a little after midnight", "the small hours of Wednesday", "more than 26 hours", "Anant Chaturdashi",
                 "fourteenth", "message", "rite", "writer", "flourishing", "prosperity", "Ganesh Visarjan", "on this day"):
        assert not AC_BAN.search(safe), safe
    # The sentences that look closest to the banned shapes are not caught, and the shapes themselves are.
    assert not AC_BAN.search(S5) and not AC_BAN.search(S9B) and not AC_BAN.search(S4B) and not AC_BAN.search(C_V)
    assert not AC_BAN.search(S9) and not AC_BAN.search(S8) and not AC_BAN.search(C_C) and not AC_BAN.search(S4)
    assert AC_BAN.search("Drik Panchang applies the sunrise rule")
    assert AC_BAN.search("at midnight") and AC_BAN.search("ten days after Ganesh Chaturthi") and AC_BAN.search("the visarjan")
    assert not AC_BAN.search("a little after midnight") and not AC_BAN.search("Ganesh Visarjan")
    # A constructed bad page: each of these, appended to a good sentence, is caught.
    for bad in ("The day closes the ten days of Ganesh Chaturthi.", "It is the vrat of Ananta Vishnu.", "The puja is at 00:40.",
                "It is kept on 15 September.", "A thread of fourteen knots is tied.", "Chaturdashi is not considered auspicious.",
                "The idol is taken in a procession for immersion."):
        assert AC_BAN.search(S4 + " " + bad), bad


def test_ac_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert len(_html.unescape(a.title)) <= 60
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    assert a.title == "Anant Chaturdashi 2027: Date and How It Is Reckoned"
    assert a.seo_title == "Anant Chaturdashi 2027: Date, 14 September"
    assert a.seo_title.startswith("Anant Chaturdashi 2027")
    assert a.seo_description == ("Anant Chaturdashi 2027 is on Tuesday, 14 September (Drik Panchang, New Delhi), against "
                                 "Bhadrapada Shukla Chaturdashi. Why sunrise points to the same day.")
    assert a.summary == ("Anant Chaturdashi 2027 is on Tuesday, 14 September 2027 (Drik Panchang, New Delhi), against "
                         "Bhadrapada Shukla Chaturdashi. This page states the date, how it is reckoned, and which day the "
                         "Chaturdashi belongs to, with no clock time and no window for any rite.")
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    # NOT vivah-muhurat-2027 (a "marriage" card would imply a claim the page does not make): the related cards are the
    # registry's own, each a page that exists.
    assert a.related == ("ganesh-chaturthi-2027", "onam-2027", "rishi-panchami-2027", "pitru-paksha-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # Appended after Rishi Panchami 2027 (the registry order the festivals card depends on); Sarva Pitru Amavasya 2027 is now
    # the LAST article, Pitru Paksha 2027 the one before it, and this one the one before that. Nothing else in the registry
    # starts with this slug's stem.
    assert [x.slug for x in ARTICLES if x.slug.startswith("anant")] == [SLUG]
    # Chhath Puja 2027 (slice 34) is now the LAST article: any "last", "second-to-last" or "before those" in the comment above
    # predates it, and the pins below are the authority.
    assert ARTICLES[-1].slug == "chhath-puja-2027"  # slice 34; every pin below shifted by one again
    assert ARTICLES[-2].slug == "bhai-dooj-2027"  # slice 33; every pin below shifted by one again
    assert ARTICLES[-3].slug == "govardhan-puja-2027"  # slice 32; every pin below shifted by one again
    assert ARTICLES[-4].slug == "narak-chaturdashi-2027"  # slice 31; every pin below shifted by one again
    assert ARTICLES[-5].slug == "dhanteras-2027"  # slice 30; the pins below shifted by one
    assert ARTICLES[-6].slug == "karva-chauth-2027"  # slice 29; the comment above predates slices 28 and 29
    assert ARTICLES[-7].slug == "sharad-purnima-2027" and ARTICLES[-8].slug == "mahalaya-amavasya-2027"
    assert ARTICLES[-9].slug == "pitru-paksha-2027" and ARTICLES[-10] is a
    assert ARTICLES[-11].slug == "rishi-panchami-2027" and ARTICLES[-12].slug == "hartalika-teej-2027"
    assert ARTICLES[-13].slug == "onam-2027"
    assert len(ARTICLES) == 116
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence.
    row = next(f for f in FESTIVALS if f.slug == "anant-chaturdashi")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    assert n_sentences >= 8
    for word in ("ananta", "shesha", "yudhishthira", "mahabharata", "kshamavani", "paryushana", "haldi", "durva", "kusha",
                 "ganpati bappa", "pudhchya", "kalash", "fourteen knots", "fourteen lokas", "ten days"):
        assert not re.search(rf"\b{word}", page), word
    # The registry's observance_window is an unsourced term (#1764): it is data here, never printed or repeated.
    assert row.observance_window == "madhyahna, Chaturdashi prevailing"
    assert "observance_window" not in page and "madhyahna" not in page and "prevailing" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert not getattr(a, "llm_summary", "")
    # Controls: a copied registry sentence would be caught by the comparison above.
    first = " ".join(re.split(r"(?<=[.;—।])\s+", row.significance)[0].lower().split())
    assert first and first in (first + " " + page)


def test_ac_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them(client):
    from astro_ai.learn_registry import ARTICLES

    a = _article()
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert q1["q"] == "When is Anant Chaturdashi in 2027?"
    assert q2["q"] == "Why does the sunrise rule give the same day for Anant Chaturdashi 2027?"
    assert q3["q"] == "What does this page not give?"
    # 1: the date, the Drik source, the tithi as Drik prints it for the festival, the Visarjan listing, and the
    # same-day-under-both-counts sentence.
    assert q1["a"].startswith(f"Anant Chaturdashi 2027 is on {_day(_ac())}, as listed by Drik Panchang for New Delhi, against "
                              "Bhadrapada Shukla Chaturdashi. Drik Panchang also lists Ganesh Visarjan on this day.")
    assert ("This site's calendar follows the amanta count; on this site's reading of the two month-end conventions, the waxing fortnight carries the same month name under the "
            "purnimanta count, so the day is the same under both.") in q1["a"]
    # 2: the rule, the window words, the sunrise tithis, exactly one sunrise, the same Tuesday, no rule claimed for Drik.
    start, end = _ac_bounds()
    sw, ew = _window_words(start, end)
    assert q2["a"].startswith("A tithi belongs to the day on which it is running at sunrise.")
    assert ("the Chaturdashi begins a little after midnight at the start of Tuesday and ends in the small hours of Wednesday, "
            "after more than 26 hours (computed here, not taken from Drik Panchang; another almanac may differ by a few "
            "minutes)") in q2["a"]
    assert (sw, ew) == ("a little after midnight at the start of Tuesday", "the small hours of Wednesday")
    assert ("so exactly one sunrise falls within it, Tuesday's: the tithi at Monday's sunrise is Trayodashi, at Tuesday's it "
            "is Chaturdashi, and at Wednesday's it is Purnima.") in q2["a"]
    assert q2["a"].endswith("That gives the same Tuesday that Drik Panchang lists.")
    assert "rule Drik" not in q2["a"] and "Drik Panchang applies" not in q2["a"]
    # 3: what the page does not give, in its own words (the page's closing callout, condensed).
    assert q3["a"].startswith("It gives no clock time and no time window for any rite, says nothing of what the day is good for")
    assert ("tells no story of it, and does not describe Ganesh Visarjan beyond the date Drik Panchang lists for it, because "
            "this site has no sourced statement of any of these") in q3["a"]
    assert "The date is Drik Panchang's for New Delhi" in q3["a"] and "this site's own computation, given in words" in q3["a"]
    for f in a.faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        assert "2026" not in both and "2028" not in both and "15 September" not in both and "13 September" not in both
        assert not AC_BAN.search(both.replace("'", "’")), (f["q"], AC_BAN.search(both.replace("'", "’")).group(0))
        assert set(re.findall(r"\d+", both)) <= {"2027", "14", "26"}, f["q"]
    # Textually distinct from every other article's FAQ answers, and from each other.
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not ({f["a"] for f in a.faqs} & others)
    assert len({f["a"] for f in a.faqs}) == len(a.faqs)
    # Controls: the distinctness test would catch a copied answer (Rishi Panchami's FAQ 3 is the nearest neighbour).
    rp = next(x for x in ARTICLES if x.slug == "rishi-panchami-2027")
    assert rp.faqs[2]["a"] not in {f["a"] for f in a.faqs}
    assert ({rp.faqs[2]["a"]} & others) and not ({rp.faqs[2]["a"]} & {f["a"] for f in a.faqs})
    # The FAQPage JSON-LD carries these three questions and answers, and one block is an Article.
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', _page(client), flags=re.S)
    assert blocks
    nodes = []
    for b in blocks:
        data = json.loads(b)
        nodes.extend(data if isinstance(data, list) else [data])
    assert any(n.get("@type") in ("Article", "BlogPosting", "TechArticle") for n in nodes)
    faq = next(n for n in nodes if n.get("@type") == "FAQPage")
    assert [q["name"] for q in faq["mainEntity"]] == [f["q"] for f in a.faqs]
    assert [q["acceptedAnswer"]["text"] for q in faq["mainEntity"]] == [f["a"] for f in a.faqs]


def test_ac_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
    import pytest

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
    assert "Anant Chaturdashi 2027" in r.text
    # Control: the patch is live (a patched storage call raises), so a page that called it would have failed.
    with pytest.raises(AssertionError):
        storage.get("x")
    with pytest.raises(AssertionError):
        llm.generate_reading()


def test_ac_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 0
    # The links are the festivals page twice (S3, the closing callout) and the Panchang once (the tip).
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 1
    assert 'href="/learn/' not in _template_nocomment()
    low = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "jupiter", "manglik", "griha", "wedding", "diwali", "navratri",
                 "gochar", "hartalika", "janmashtami", "onam", "dussehra", "rishi"):
        assert word not in low, word


def test_ac_rishi_panchami_links_here_and_the_edge_reaches_the_sitemap_index_the_card_and_the_strip(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for, next_with_articles
    from astro_ai.learn_registry import get_article
    from astro_ai.routes import festivals as festivals_route

    rp = get_article("rishi-panchami-2027")
    assert SLUG in rp.related and rp.related[-1] == SLUG
    # The inbound edge is a related card on Rishi Panchami's page: a crawlable link, once, with no edit to its template.
    host = client.get("/learn/rishi-panchami-2027/")
    assert host.status_code == 200 and host.text.count(f'href="/learn/{SLUG}/"') == 1
    rp_src = (_TEMPLATES / "rishi-panchami-2027.html").read_text(encoding="utf-8")
    assert f'href="/learn/{SLUG}/"' not in rp_src and rp_src.startswith("{# lastmod: 2026-12-25 #}")
    assert "anant" not in rp_src.lower()
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text
    # Controls: no other 2027 festival page was edited to link here.
    for other in ("diwali-2027", "ganesh-chaturthi-2027", "pongal-2027", "navratri-2027", "dussehra-2027", "onam-2027",
                  "krishna-janmashtami-2027", "nag-panchami-2027", "hartalika-teej-2027", "rishi-panchami-2027"):
        assert f'href="/learn/{SLUG}/"' not in (_TEMPLATES / f"{other}.html").read_text(encoding="utf-8"), other
    # The festivals card: `learn_article_for` matches by slug prefix, so this page is Anant Chaturdashi's, and the Ganesh
    # Chaturthi row still finds its own page (a different festival).
    row = next(f for f in FESTIVALS if f.slug == "anant-chaturdashi")
    ganesh = next(f for f in FESTIVALS if f.slug == "ganesh-chaturthi")
    assert learn_article_for(row).slug == SLUG and learn_article_for(ganesh).slug == "ganesh-chaturthi-2027"
    # /festivals cuts its cards to six months ahead, so the card for 14 September 2027 is on the page from April 2027:
    # `today` is pinned, so the test does not depend on the date it runs.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 4, 15))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text and "2027-09-14" in r.text
    # The homepage "Coming up" strip uses the same helper. MEASURED, not guessed (2026-12-21): from 1 August 2027 the order
    # is (date, priority, slug); Onam (2027-09-12) comes before this page (2027-09-14) and Navratri (2027-09-30) after, so
    # this page is the EIGHTH.
    strip = [art.slug for _d, _f, art in next_with_articles(date(2027, 8, 1), 8)]
    assert strip == ["nag-panchami-2027", "raksha-bandhan-2027", "krishna-janmashtami-2027", "hartalika-teej-2027",
                     "ganesh-chaturthi-2027", "rishi-panchami-2027", "onam-2027", SLUG]
    assert SLUG not in [art.slug for _d, _f, art in next_with_articles(date(2027, 8, 1), 7)]
    # A SHADOW, recorded and pinned (#1764): `learn_article_for` matches by slug prefix only, so once 2027's Anant
    # Chaturdashi has passed the card carries the 2028 date (2 September 2028) and still links THIS page, which carries 2027
    # only. A change to the shadow is a red test, not a silent one.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 4, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2028-09-02" in r.text and "2027-09-14" not in r.text
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert f"/learn/{SLUG}/" not in r.text and row.dates[2028] == "2028-09-02"
    # Control: the page itself prints neither of the other years' dates.
    page = _text(client)
    assert "2026" not in page and "2028" not in page and "2 September" not in page and "15 September" not in page


def test_ac_the_hero_is_one_gold_tick_and_one_dark_bar_lying_wholly_across_it(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert 'id="title-ac27"' in svg and 'id="desc-ac27"' in svg and 'aria-labelledby="title-ac27 desc-ac27"' in svg
    assert "Anant Chaturdashi 2027" in svg and "Rishi" not in svg and "Dussehra" not in svg
    assert "<text" not in svg and "<image" not in svg and "<circle" not in svg and "<ellipse" not in svg
    # The header comment says what the picture is NOT.
    header = re.search(r"<!--(.*?)-->", svg, flags=re.S).group(1)
    assert "states no date, time or verdict" in " ".join(header.split())
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("flame", "lamp", "diya", "pot", "face", "figure", "sage", "star", "bow", "arrow", "deity", "text", "image",
                 "circle", "moon", "sun", "leaf", "grain", "wave", "thread", "knot", "idol"):
        assert not re.search(rf"\b{word}\b", visible), word
    # Palette: only the three brand colours.
    colours = {c.upper() for c in re.findall(r"#[0-9a-fA-F]{6}\b", visible)}
    assert colours == {"#C8A44D", "#140F1C", "#FAF6EF"}, colours
    # Geometry, derived rather than typed: ONE gold vertical tick (the single sunrise) and one dark bar that begins before
    # it and ends after it (a span that holds exactly one sunrise, with margin on both sides).
    ticks = [tuple(map(float, m)) for m in re.findall(r'<path d="M(-?\d+\.?\d*) (-?\d+\.?\d*)L(-?\d+\.?\d*) (-?\d+\.?\d*)"', svg)]
    assert len(ticks) == 1 and len(re.findall(r"<path ", svg)) == 1
    x1, y1, x2, y2 = ticks[0]
    assert x1 == x2 and y1 != y2  # vertical
    gold = re.search(r'<g fill="none" stroke="#C8A44D" stroke-width="(\d+\.?\d*)"', svg)
    assert gold and svg.count('stroke="#C8A44D"') == 1
    half = float(gold.group(1)) / 2
    assert float(gold.group(1)) <= 6  # thin
    bars = re.findall(r'<rect x="(\d+\.?\d*)" y="(\d+\.?\d*)" width="(\d+\.?\d*)" height="(\d+\.?\d*)"[^>]*fill="#140F1C"', svg)
    assert len(bars) == 1
    bx, by, bw, bh = map(float, bars[0])
    assert bx < x1 - half - 20  # begins well left of the tick, clear of its stroke
    assert bx + bw > x1 + half + 20  # and ends well right of it
    top, bottom = min(y1, y2), max(y1, y2)
    assert top < by and by + bh < bottom  # the bar sits inside the tick's span
    assert bw > bh  # a bar, not a square or a disc
    assert f'rx="{bh / 2:g}"' in svg  # fully rounded ends
    # Controls: a bar that starts at the tick, or stops short of it, would fail the checks above.
    assert not (x1 - half < x1 - half - 20) and not (bx + 60 + 20 > bx + bw + 40 and x1 + half + 20 > bx + 60 + bw)
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)
    assert client.get(f"/static/learn/{SLUG}/hero.svg").status_code == 200


def test_ac_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # The page asserts no rule of its own for the festival because knowledge/*.md has none: a zero for the TERMS, not the
    # concept, and data/ was absent, so this is against the 11 knowledge/*.md files only. When a source lands this turns
    # red and the page's claim that it gives the date as Drik's is to be revisited, not edited around.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\bananta\b", r"visarjan", r"\bshesha\b", r"yudhishthir", r"mahabharat", r"kshamavani",
                 r"paryushan", r"madhyahna", r"midday", r"\bvrat", r"samvatsari", r"anant chaturdashi", r"ganesh visarjan",
                 r"kalash", r"\bmurti", r"durva", r"haldi"):
        assert not re.search(term, whole), term
    # "Anant" occurs only as a Naga name (the Kalasarpa list, vedic_reference.md L646, which also carries "Sheshnag") and a
    # numerology label ("Sun + 0 (Anant)"), never as the festival.
    anant = [ln for t in texts for ln in t.splitlines() if re.search(r"\banant\b", ln)]
    assert len(anant) == 2 and any("kulika" in ln and "vasuki" in ln for ln in anant) and any("sun + 0 (anant)" in ln for ln in anant)
    # "Bhadrapada" as a MONTH has no corpus definition: every hit is the nakshatra, the table row or a tracker line.
    hits = [ln for t in texts for ln in t.splitlines() if "bhadrapada" in ln]
    assert hits and not any(re.search(r"bhadrapada (?:month|shukla|krishna|masa)|month of bhadrapada", ln) for ln in hits)
    # Table 3 names the three rows the page prints, and the lords are not printed on the page (asserted above).
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    assert "| 13th | 28th | Trayodasi | Jupiter |" in ref and "| 14th | 29th | Chaturdasi | Venus |" in ref
    assert "Look at the sunrise to determine a Tithi." in ref and "a Tithi may span 2 civil days" in ref
    assert "pick the civil day where, at the" in ref and "time of sunrise, the Tithi has already occurred." in ref
    # Controls: the scan does find terms that ARE there.
    assert any("tithi" in t for t in texts) and any("amanta" in t for t in texts) and any("chaturdasi" in t for t in texts)
    assert re.search(r"\bkulika\b", whole) and re.search(r"\bsun \+ 0 \(anant\)", whole)
