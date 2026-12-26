"""#2048 (slice 24): /learn/rishi-panchami-2027/ states one date and one source (Saturday, 4 September 2027, Drik Panchang,
New Delhi, against Bhadrapada Shukla Panchami), how the Panchami is reckoned, why the sunrise rule points to the day after
it (Sunday), the amanta/purnimanta convention, and nothing else. It chooses no day by a rule of its own and says nothing of
what rule Drik Panchang applies. Ganesh Chaturthi is named once, as a second Drik listing for the same Saturday.

The date is NOT retyped here: Rishi Panchami is read from `festival_registry` (Drik Panchang, New Delhi, read in raw HTML by
the astro-auditor on 2026-12-21 and re-fetched by the backend-engineer the same day, curl into an empty temp directory,
parsed with `python3 -I`) and cross-checked against `tests/festival_dates_expected.json`, `adhik_maas` and `lunar_dates`. The
weekdays are computed. Drik's month page prints "Rishi Panchami September 4, 2027, Saturday Bhadrapada, Shukla Panchami";
its festival page prints "Rishi Panchami on Saturday, September 4, 2027", "Panchami Tithi Begins - 12:25 PM on Sep 04, 2027"
and "Panchami Tithi Ends - 11:17 AM on Sep 05, 2027" and names no midday or madhyahna rule; its day page for the Sunday
prints "Tithi Panchami upto 11:17 AM" and lists no Rishi Panchami.

The Panchami instants are this site's own function, bisected from `chart._tithi_at` (0-based index: 3 Chaturthi, 4 Panchami,
5 Shashti), New Delhi, 1 s: Chaturthi began Fri 2027-09-03 14:19:31 IST; Panchami Sat 2027-09-04 12:26:22 IST -> Sun
2027-09-05 11:17:56 IST (22.859 h). Sunrises (chart._sunrise_sunset, the convention /panchang uses) Fri 05:59:48, Sat
06:00:18, Sun 06:00:48, Mon 06:01:17: the tithi at those four sunrises is Tritiya / Chaturthi / Panchami / Shashti, so
exactly ONE sunrise, Sunday's, falls within the Panchami. Drik's start and end are about a minute EARLIER than the site's,
so "another almanac may differ by a few minutes" holds. The page prints the window in WORDS ("a little after noon on
Saturday"; "late on Sunday morning"; "nearly 23 hours") and this file pins the words as inequalities against the ephemeris
(exact instants only once, at +/- 2 s).

THE SUNDAY IS NAMED BY WEEKDAY ONLY: scripts/verify_learn_article_dates.py reads this page as a strict article (the slug is a
registry slug), so a printed "5 September" naming Rishi Panchami would fail Gate 1 and an unattributed one Gate 3.

Corpus (src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition L2108-2112; paksha L2118-2121; Rao Table 3,
the Panchami row (Shukla 5th) L2133; the sunrise rule L2379-2384 ("a Tithi may span 2 civil days"); amanta against
purnimanta L2406-2419. Rishi, Saptarishi, Kashyapa, Atri, Bharadvaja, Vishvamitra, Gautama, Jamadagni, Vasishtha,
Arundhati, apamarga, datiwan, vrat, madhyahna, midday and Nag Panchami have 0 word-bounded hits in knowledge/*.md (data/ was
absent: against knowledge/*.md only), so the page gives the date as Drik Panchang's and claims no rule of its own for it.
(Rao's "pick the civil day where, at the time of sunrise, the Tithi has already occurred", L2383-2384, can be read as Sunday
or as Monday for 2027, so S7 stays on "running at sunrise".)

DATA FLAGS for #1764, pinned and never printed: (1) the registry says 2027-09-04 and `lunar_dates.shukla_tithi_date`
says 2027-09-05, in the sunrise and in the madhyahna reckoning alike; (2) the registry's "two days after Ganesh
Chaturthi" is false for 2027 (0 days apart); (3) Chaturthi holds MORE of Saturday's midday fifth than Panchami does, so
the registry's `observance_window` "madhyahna" supports only a larger-share claim; (4) the festivals card for 2028 is a
year-blind shadow. The ban list below is class by class, each class with positive controls and each word the page DOES
print with a survivor control.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "rishi-panchami-2027"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_KNOWLEDGE = _ROOT / "src" / "astro_ai" / "knowledge"
_EXPECTED = Path(__file__).resolve().parent / "festival_dates_expected.json"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_CHATURTHI, _PANCHAMI, _SHASHTI = 3, 4, 5  # 0-based `chart._tithi_at` index; the names are asserted below

# The page's sentences, verbatim (typographic apostrophes, as the page renders them; inline tags removed).
S1 = "Drik Panchang lists Rishi Panchami for New Delhi on Saturday, 4 September 2027, against Bhadrapada Shukla Panchami."
S1B = "This page gives the date, how it is reckoned, and why the sunrise rule points to the day after it."
S2 = "It gives no clock time and no time window for any rite, because this site has no sourced window to give."
TIP = ("A tithi starts and ends at a clock time, and sunrise moves a little from city to city. Open the Panchang and use "
       "its Change city box to see sunrise and sunset for your city and any date you choose.")
S3 = "Rishi Panchami is on Saturday, 4 September 2027 (Drik Panchang, New Delhi), in IST."
S3B = "That is the date this site’s festival calendar and its festivals page carry."
S4 = "Drik Panchang lists it on this day and does not list it on the Sunday."
S5 = ("The sunrise rule explained below points to the next day, so this page cites Drik Panchang for this date and states "
      "no rule of its own.")
S6 = "A tithi is one 12 degree step in the angle between the Moon and the Sun."
S6B = "The tithis 1 to 15 make the Shukla, or bright, half of the month, and Panchami is the 5th."
S7 = "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
S7B = ("By that rule the tithi at Saturday’s sunrise is Chaturthi, at Sunday’s sunrise it is Panchami, and at Monday’s "
       "sunrise it is Shashti.")
S8 = ("This site’s ephemeris reads the Panchami as beginning a little after noon on Saturday and ending late on Sunday "
      "morning, after nearly 23 hours.")
S8B = "These times are computed here, not taken from Drik Panchang; another almanac may differ by a few minutes."
S9 = ("So exactly one sunrise falls within the Panchami, Sunday’s, and counting the tithi that is running at sunrise gives "
      "it to Sunday, the day after the date Drik Panchang lists.")
S9B = ("This page does not choose between the two days by a rule of its own, and does not say what rule Drik Panchang "
       "applies.")
S10 = "Drik Panchang also lists Ganesh Chaturthi on Saturday, 4 September 2027."
S11A = "This site’s calendar follows the amanta month, which opens at the new moon."
S11B = ("Some books count the month the other way, purnimanta, in which a month ends with the end of the waxing "
        "fortnight.")
S11C = ("On this site’s reading of the two month-end conventions, the waxing fortnight carries the same month name under both counts, so Bhadrapada Shukla Panchami is the same "
        "day under either; this page follows the amanta count.")
C_A = ("It does not give a clock time or a time window for any rite, and it does not say what the day is good for or "
       "what keeping it achieves.")
C_B = "It tells no story of the day."
C_C = "It does not say which of the two days to keep, or which hours of either suit any rite."
C_D = ("This site has no sourced statement of any of these, and a time that differs by city is better read from a "
       "local panchang than from a general page.")
C_E = "The date is Drik Panchang’s for New Delhi."
C_F = "The Panchami start and end are this site’s own computation, given in words, and the page carries 2027 only."
C_G = "For the other dates this site tracks, see the festivals page."
CLOSE = " ".join((C_A, C_B, C_C, C_D, C_E, C_F, C_G))
# The paragraphs of the <article>, in order: nothing else is a <p>. Each is the WHOLE text of its own paragraph.
PARAS = [
    " ".join((S1, S1B)), S2, TIP, " ".join((S3, S3B)), S4, S5, " ".join((S6, S6B)), " ".join((S7, S7B)),
    " ".join((S8, S8B)), " ".join((S9, S9B)), S10, " ".join((S11A, S11B, S11C)), CLOSE,
]
HEADINGS = ["The date, and where it comes from", "How the date is reckoned"]
SENTENCES = (S1, S1B, S2, S3, S3B, S4, S5, S6, S6B, S7, S7B, S8, S8B, S9, S9B, S10, S11A, S11B, S11C,
             C_A, C_B, C_C, C_D, C_E, C_F, C_G)

_MONTHS = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# The ban list, class by class. Written fresh for this page; never loosened. Each class: (regex, positive controls it
# must catch). Words the page DOES print are in _SURVIVORS and must trip none of them.
RP_CLASSES = {
    # every rite, story, sage and custom (all absent from knowledge/*.md)
    "lore": (
        r"\bsapta|saptarshi|\bseven\b|\bsages?\b|\brishis?\b(?!\s+panchami)|\bkashyap|\batri\b|bharadvaj|bharadwaj"
        r"|vishvamitra|vishwamitra|\bgautam|jamadagni|\bvasisht|arundhati|\bsaint|\bworship|\bpuja\b|\bpooja|\bfast(?:s|ed|ing)?\b"
        r"|\bvrat|\bupavas|\bdiet\b|\bplough|\bplow|\bfood|\bbath|\bsnan|datiwan|apamarga|\bwomen\b|\bwoman\b|rajaswala"
        r"|\bpurity|\bpurif|penance|\bkatha\b|\bmilk\b|\bcurd|\bfruit|\bvegetabl|\brice\b|\bgrain|\bmeal\b|cowdung|\barghya"
        r"|gratitude|\bhonou?r|\bknowledge|\bvow\b|\blegend|\bmyth|\bscripture|\britual|\bceremon",
        ("the Sapta Rishi", "Saptarishi", "the seven sages", "a sage", "the rishis", "a rishi", "Kashyapa", "Atri", "Bharadvaja",
         "Vishvamitra", "Gautama", "Jamadagni", "Vasishtha", "Arundhati", "a saint", "worship", "a puja", "Pooja", "a fast",
         "the vrat", "upavas", "a restricted diet", "the plough", "food grown without the plough", "a ritual bath", "snan",
         "datiwan", "apamarga", "women keep it", "a woman", "Rajaswala", "purity", "to purify", "penance", "the katha", "milk",
         "curd", "fruit", "vegetables", "rice", "grain", "one meal", "cowdung", "arghya", "gratitude", "honour the rishis",
         "the knowledge", "a vow", "a legend", "a myth", "scripture", "the ritual", "a ceremony"),
    ),
    # regions and sibling festivals (Ganesh Chaturthi is the one sibling the page names, once, and is counted separately)
    "region_siblings": (
        r"\bnepal|\bteej|hartalika|haritalika|\bnag\b|shravana|samvatsari|agastya|balaram|\bkerala|\bmaharashtr|\bbihar"
        r"|\bindia\b|\bnorth|\bsouth\b|\bregion|\bsmarta|\bvaishnava|\bjain|\bcommunit|\bsequence|\bdussehra|\bdiwali|\bonam\b"
        r"|\bnavratri|janmashtami|\bhindu|\bsects?\b|\bmarathi|\bgujarat|\bnepali",
        ("Nepal", "Teej", "Hartalika Teej", "Haritalika", "Nag Panchami", "Shravana", "Samvatsari", "Agastya", "Balarama",
         "Kerala", "Maharashtra", "Bihar", "all over India", "north India", "south India", "a regional festival", "Smarta",
         "Vaishnava", "Jain", "communities", "the Teej sequence", "Dussehra", "Diwali", "Onam", "Navratri", "Janmashtami",
         "Hindu", "a sect", "Marathi", "Gujarat", "Nepali"),
    ),
    # dates, hours and windows beyond the one date; the clock, the midday and the muhurat; other years
    "dates_times": (
        r"madhyahna|midday|(?<!a little after )\bnoon\b|midnight|forenoon|\bafternoon|\bevening|\bdawn\b|\bdusk\b|\bnights?\b"
        r"|muhurat|muhurta|\bmuhurt|puja time|abhijit|chaughadiya|\blagna|pradosh|\brahu|\bprevailing|\bwindow time"
        r"|\b\d{1,2}[:.]\d{2}\b|\b\d{1,2}\s?(?:am|pm)\b|\b\d+\s*(?:minutes?|seconds?)\b|\b(?!23\b)\d+\s+hours?\b|an hour"
        r"|\b\d{4}-\d{2}-\d{2}\b|\b(?!5th\b)\d{1,2}(?:st|nd|rd|th)\b"
        r"|\bjan(?:uary)?\b|\bfebruary\b|\bmarch\b|\bapril\b|\bjune\b|\bjuly\b|\baugust\b|\boct(?:ober)?\b|\bnov(?:ember)?\b"
        r"|\bdec(?:ember)?\b|\bmay \d|\bsept?\b|\b(?!4\b)\d{1,2}\s+september|\bseptember\s+(?!2027\b)\d"
        r"|\b(?!2027\b)20\d\d\b|autumn|winter|spring|\bmonsoon|\bsharad|\bchaitra|\bvasant"
        r"|auspicious|best time|good time|lucky|favourable|\bshubh(?!\s*bhagya)",
        ("madhyahna", "midday", "at noon", "noon-reckoned", "midnight", "forenoon", "in the afternoon", "in the evening",
         "at dawn", "at dusk", "the night", "a muhurat", "muhurta", "Abhijit", "Puja Muhurat", "puja time", "chaughadiya",
         "the lagna", "pradosh", "Rahu", "prevailing", "Panchami prevailing", "at 12:26", "ends at 11.17", "at 9 am",
         "at 2 pm", "30 minutes", "5 seconds", "2 hours", "an hour", "2027-09-04", "the 4th", "the 15th", "January",
         "February", "March", "April", "June", "July", "August", "October", "November", "December", "May 4", "Sept 4",
         "Sep 5", "5 September", "3 September", "6 September", "September 4", "autumn", "winter", "spring", "monsoon",
         "Sharad", "Chaitra", "Vasant", "2026", "2028", "auspicious", "best time", "good time", "lucky", "favourable",
         "shubh"),
    ),
    # reckoning claims the page must not make: a rule for the festival, a rule for Drik, a day to keep, a day count after
    # a sibling festival, a "midday" holder, a generalisation to other years
    "reckoning": (
        r"panchami[^.,;]{0,40}\b(?:at|by) (?:the |\w+[’']s )?sunrise|falls on 4 september by"
        r"|sunrise rule (?:gives|says|puts|places|assigns|selects|picks|makes|names|chooses|yields|would give|is clear|"
        r"decides|settles)"
        r"|(?<!rule )drik panchang (?:uses|applies|follows|takes|counts|reckons|goes|rule is|applies the)"
        r"|\bkshaya|vriddhi|viddha|vyapini|\budaya|\bthe rule is\b|the rule says|\bdrik(?: panchang)?['’]s rule"
        r"|every year|each year|\balways\b|\bannual|\busually\b|\bnormally\b|\bgenerally\b|in 2026|in 2028"
        r"|\bdays? after\b(?!\s+it\b|\s+the date drik panchang lists)|\bdays? before\b"
        r"|\b(?:two|three|2|3) days? (?:apart|later|earlier)\b"
        r"|\bsince the panchami|therefore (?:saturday|sunday)|so (?:saturday|sunday) (?:is|gets)|panchami belongs to"
        r"|belongs to (?:saturday|sunday)|\bhas already occurred|\balready occurred"
        r"|keep (?:the )?(?:saturday|sunday)|(?:should|must|best to) keep|\bshould be (?:kept|observed)|\bobserve on"
        r"|holds (?:more|most|the)|larger share|\bgreater share|\bmost of the",
        ("Panchami at sunrise", "the Panchami is running at sunrise", "the Panchami at Saturday’s sunrise",
         "Panchami by Sunday’s sunrise", "it falls on 4 September by the sunrise rule", "the sunrise rule gives Saturday",
         "the sunrise rule says Sunday", "the sunrise rule would give Saturday", "the sunrise rule decides",
         "Drik Panchang applies the sunrise rule", "Drik Panchang uses the udaya tithi", "Drik Panchang follows a rule",
         "Drik’s rule", "kshaya", "vriddhi", "viddha", "vyapini", "udaya tithi", "the rule is", "the rule says",
         "every year", "each year", "always", "annual", "usually", "normally", "generally", "in 2026", "in 2028",
         "two days after Ganesh Chaturthi", "the day after Ganesh Chaturthi", "the day after Hartalika",
         "three days after", "a day before Ganesh Chaturthi", "2 days apart", "Panchami belongs to Saturday", "belongs to Sunday",
         "therefore Sunday", "so Saturday is the day", "the Tithi has already occurred", "keep the Saturday",
         "you should keep Sunday", "observe on Sunday", "it should be observed", "Chaturthi holds more of the day",
         "a larger share of midday", "most of the morning"),
    ),
}
RP_BAN = re.compile("|".join(f"(?:{rx})" for rx, _ in RP_CLASSES.values()), re.IGNORECASE)
# Words the page DOES print: not caught by any class, and each printed (page or registry entry).
_SURVIVORS = (
    "Rishi Panchami", "Panchami", "Chaturthi", "Shashti", "Bhadrapada", "Shukla", "Ganesh Chaturthi", "Saturday", "Sunday",
    "Monday", "tithi", "tithis", "amanta", "purnimanta", "sunrise", "sunset", "Drik Panchang", "IST", "ephemeris", "rite",
    "story", "good for", "festival", "calendar", "Change city", "fortnight", "waxing", "12 degree", "Moon", "Sun",
    "4 September 2027", "morning", "a little after noon", "late on Sunday morning", "nearly 23 hours",
    "exactly one sunrise", "rule of its own", "points to", "the day after it", "the day after the date Drik Panchang lists",
    "window", "the same day under either", "does not list it on the Sunday", "New Delhi", "clock time", "panchang",
    "bright, half", "civil days", "the new moon", "which of the two days to keep", "does not choose between the two days",
    "days to keep", "the 5th", "which hours of either suit any rite", "what keeping it achieves",
)
# Names the page must not carry in any form (lower-case substrings of the rendered page, the template's visible text and
# the registry entry).
_NAMES_ABSENT = ("hartalika", "teej", "nag panchami", "sapta", "saptarshi", "kashyap", "arundhati", "vishvamitra", "vishwamitra",
                 "jamadagni", "vasishtha", "gautama", "datiwan", "apamarga", "madhyahna", "midday", "muhurat", "muhurta",
                 "abhijit", "samvatsari", "agastya", "balaram", "nepal", "kerala", "shravana", "pradosh", "vrat", "puja",
                 "worship", "plough", "observance_window", "prevailing", "2026", "2028")


def _rp_iso(slug: str = "rishi-panchami", year: int = 2027) -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == slug).dates[year]


def _rp() -> date:
    return date.fromisoformat(_rp_iso())


def _day(d: date) -> str:
    """'Saturday, 4 September 2027' from a date, with no zero-padded day."""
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


def _rp_bounds() -> tuple[datetime, datetime]:
    """The 2027 Panchami (index 4), found from the Sunday's own sunrise (the one sunrise inside it; Sunday's noon is
    already Shashti)."""
    return _bounds(_sun(_rp() + timedelta(days=1))[0], _PANCHAMI)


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
    elif _noon(d0) <= start < _noon(d0) + timedelta(minutes=45):
        sw = f"a little after noon on {start:%A}"
    elif start < ss0:
        sw = f"{start:%A} afternoon"
    else:
        sw = f"{start:%A} evening, after sunset"
    sr1 = _sun(d1)[0]
    if sr1 < end < _noon(d1) and end > _midnight(d1) + timedelta(hours=11):
        ew = f"late on {end:%A} morning"
    elif sr1 < end < _noon(d1):
        ew = f"on {end:%A} morning, after sunrise"
    elif end <= sr1:
        ew = f"before sunrise on {end:%A}"
    else:
        ew = f"{end:%A} afternoon or later"
    return sw, ew


def _gate():
    import importlib.util
    import sys

    spec = importlib.util.spec_from_file_location(
        "verify_learn_article_dates_rp", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_rp"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_rp_registry_row_the_weekdays_and_the_ephemeris_agree():
    from astro_ai import adhik_maas, chart, lunar_dates
    from astro_ai.festival_registry import FESTIVALS

    assert chart._TITHI_NAMES[_CHATURTHI] == "Chaturthi" and chart._TITHI_NAMES[_PANCHAMI] == "Panchami"
    assert chart._TITHI_NAMES[_SHASHTI] == "Shashti"
    row = next(f for f in FESTIVALS if f.slug == "rishi-panchami")
    assert _rp_iso() == "2027-09-04" and row.rule == "Bhadrapada Shukla Panchami"
    assert json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["rishi-panchami"]["dates"]["2027"] == _rp_iso()
    rp = _rp()
    assert [(rp + timedelta(days=k)).strftime("%A") for k in (-1, 0, 1, 2)] == ["Friday", "Saturday", "Sunday", "Monday"]
    assert _day(rp) == "Saturday, 4 September 2027"
    # The page's own words follow the registry date and weekdays, so a moved registry date turns this red.
    assert S1.startswith(f"Drik Panchang lists Rishi Panchami for New Delhi on {_day(rp)}")
    assert S3.startswith(f"Rishi Panchami is on {_day(rp)} (Drik Panchang, New Delhi)")
    assert S1.count("Bhadrapada Shukla Panchami") == 1 and row.rule in S1 and row.rule in S11C.replace(
        "so Bhadrapada Shukla Panchami", "Bhadrapada Shukla Panchami")
    # Ganesh Chaturthi (S10): the registry's own date is the SAME day, and the page's words follow it.
    ganesh = date.fromisoformat(_rp_iso("ganesh-chaturthi"))
    assert ganesh == rp and S10.endswith(f"on {_day(ganesh)}.")
    # No Adhik month in 2027, so Bhadrapada is a nija month under both namings: the waxing fortnight carries the same name
    # under amanta and purnimanta (S11C). DATA only; nothing about the adhika month is printed.
    assert adhik_maas.intercalary_months(2027) == ()
    # DATA FLAG for #1764, never printed: the lunar-date helper reaches a DIFFERENT civil day than the registry, in the
    # sunrise reckoning and in the madhyahna reckoning alike: Sunday, the day after the registry's (Drik's) Saturday. It
    # is the disagreement S4, S5 and S9 describe.
    for mode in ("sunrise", "madhyahna"):
        assert lunar_dates.shukla_tithi_date(2027, "Bhadrapada", 5, mode) == rp + timedelta(days=1) == date(2027, 9, 5), mode
    # DATA FLAG: the registry's own copy says "two days after Ganesh Chaturthi", which is false for 2027 (0 days apart by
    # the registry's own dates; Drik lists both on the Saturday). Pinned as data, never printed or repeated.
    assert "two days after Ganesh Chaturthi" in row.note_en + " " + row.significance
    assert (rp - ganesh).days == 0
    # DATA FLAG: the registry's observance_window "madhyahna" is an unsourced term here (0 hits in knowledge/*.md, below).
    # On this site's own fifths-of-the-day reckoning Chaturthi holds MORE of Saturday's midday fifth than the Panchami
    # does, so the registry's "madhyahna" supports only a larger-share claim between Saturday and Sunday, never "Panchami
    # prevails at midday on the Saturday". The page prints no midday claim of either kind.
    assert row.observance_window == "madhyahna"
    sr, ss = _sun(rp)
    fifth = (ss - sr) / 5
    mid_a, mid_b = sr + 2 * fifth, sr + 3 * fifth
    start, _end = _rp_bounds()
    assert mid_a < start < mid_b
    chaturthi_share, panchami_share = start - mid_a, mid_b - start
    assert chaturthi_share > panchami_share and timedelta(minutes=60) < panchami_share < timedelta(minutes=75)
    # Controls: the weekday and date checks are not vacuous.
    assert _day(rp + timedelta(days=1)) == "Sunday, 5 September 2027" and _day(rp) != _day(rp + timedelta(days=1))


def test_rp_the_sunrise_tithi_table_and_exactly_one_sunrise_falls_in_the_panchami():
    rp = _rp()
    fri, sat, sun, mon = (rp + timedelta(days=k) for k in (-1, 0, 1, 2))
    # S7B: the tithi at each sunrise, by the site's own names (2 Tritiya, 3 Chaturthi, 4 Panchami, 5 Shashti).
    got = [(_sunrise_idx(d), _name(_sun(d)[0])) for d in (fri, sat, sun, mon)]
    assert got == [(2, "Tritiya"), (3, "Chaturthi"), (4, "Panchami"), (5, "Shashti")]
    assert S7B == (f"By that rule the tithi at {sat:%A}’s sunrise is {got[1][1]}, at {sun:%A}’s sunrise it is "
                   f"{got[2][1]}, and at {mon:%A}’s sunrise it is {got[3][1]}.")
    # S9: of every sunrise from Thursday to Tuesday exactly one has the Panchami (index 4) running, and it is Sunday's.
    days = [rp + timedelta(days=k) for k in range(-2, 4)]
    start, end = _rp_bounds()
    inside = [d for d in days if start <= _sun(d)[0] <= end]
    assert inside == [sun] and [d for d in days if _sunrise_idx(d) == _PANCHAMI] == [sun]
    # The Panchami begins after Saturday's sunrise and ends before Monday's: Saturday's sunrise is Chaturthi's.
    assert _sun(sat)[0] < start < _sun(sun)[0] < end < _sun(mon)[0]
    # The margins are hours, not seconds: no knife-edge sits under any sentence.
    assert start - _sun(sat)[0] > timedelta(hours=6) and end - _sun(sun)[0] > timedelta(hours=5)
    assert _sun(mon)[0] - end > timedelta(hours=15)
    # S7: a tithi can span two civil days (the Panchami starts on one date and ends on the next).
    assert start.date() == sat and end.date() == sun
    # Saturday's sunset is already Panchami (so Saturday is not a day with no Panchami at all): data, never printed.
    assert _idx(_sun(sat)[1]) == _PANCHAMI and _idx(_sun(fri)[1]) == _CHATURTHI
    # S8B's "computed here ... differ by a few minutes": Drik's printed times (12:25 PM on Sep 04 and 11:17 AM on Sep 05,
    # read 2026-12-21 in raw HTML) are earlier than the site's by well under five minutes.
    drik_start = datetime(2027, 9, 4, 12, 25, tzinfo=_IST)
    drik_end = datetime(2027, 9, 5, 11, 17, tzinfo=_IST)
    assert timedelta(0) < start - drik_start < timedelta(minutes=5)
    assert timedelta(0) < end - drik_end < timedelta(minutes=5)
    # Chaturthi began the Friday afternoon and ends the instant the Panchami begins (Ganesh Chaturthi's tithi at Saturday's
    # sunrise): data behind S10, never printed.
    c_start, c_end = _bounds(start - timedelta(minutes=5), _CHATURTHI)
    assert abs((c_end - start).total_seconds()) <= 2
    assert abs((c_start - datetime(2027, 9, 3, 14, 19, 31, tzinfo=_IST)).total_seconds()) <= 2
    assert c_start < _sun(sat)[0] < c_end
    # Control: the sunrise-tithi test is not vacuous (the Panchami is at NO sunrise a few days away).
    assert _sunrise_idx(fri) != _PANCHAMI and _sunrise_idx(sat) != _PANCHAMI and _sunrise_idx(mon) != _PANCHAMI


def test_rp_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move():
    rp = _rp()
    sat, sun = rp, rp + timedelta(days=1)
    start, end = _rp_bounds()
    sr_sat, ss_sat = _sun(sat)
    sr_sun = _sun(sun)[0]
    # "a little after noon on Saturday": noon < start < noon + 45 minutes, after Saturday's sunrise and before its sunset.
    # Chaturthi is running at sunrise.
    assert _noon(sat) < start < _noon(sat) + timedelta(minutes=45) and sr_sat < start < ss_sat
    assert _idx(sr_sat) == _CHATURTHI and _idx(start - timedelta(seconds=2)) == _CHATURTHI
    assert _idx(start + timedelta(seconds=2)) == _PANCHAMI
    # "late on Sunday morning": sunrise < end, and 11:00 < end < 12:00 (so "late", and before noon).
    assert sr_sun < end < _noon(sun)
    assert _midnight(sun) + timedelta(hours=11) < end < _midnight(sun) + timedelta(hours=12)
    assert _idx(end - timedelta(seconds=2)) == _PANCHAMI and _idx(end + timedelta(seconds=2)) == _SHASHTI
    # "after nearly 23 hours": at least 22.5 and under 23.
    assert timedelta(hours=22.5) <= end - start < timedelta(hours=23)
    # The words, derived from the numbers, are the words the page and the FAQ print.
    sw, ew = _window_words(start, end)
    assert (sw, ew) == ("a little after noon on Saturday", "late on Sunday morning")
    assert f"as beginning {sw.replace(' on Saturday', '')} on Saturday and ending {ew}, after nearly 23 hours." in S8
    a2 = _article().faqs[1]["a"].replace("'", "’")
    assert f"the Panchami begins {sw.replace(' on Saturday', '')} on Saturday and ends {ew}, after nearly 23 hours" in a2
    # The same ephemeris, to the second (the ONE place exact instants are pinned): Sat 12:26:22 -> Sun 11:17:56 IST.
    assert abs((start - datetime(2027, 9, 4, 12, 26, 22, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 9, 5, 11, 17, 56, tzinfo=_IST)).total_seconds()) <= 2
    # Controls: the words are DERIVED from the instants, so moving an instant across a bound moves the words and the
    # inequalities above go red. A page that kept these words while the ephemeris moved would be caught.
    assert _window_words(start - timedelta(hours=7), end)[0] == "Saturday morning, before sunrise"
    assert _window_words(start - timedelta(hours=3), end)[0] == "Saturday morning, after sunrise"
    assert _window_words(start + timedelta(hours=2), end)[0] == "Saturday afternoon"
    assert _window_words(start + timedelta(hours=8), end)[0] == "Saturday evening, after sunset"
    assert _window_words(start, end - timedelta(hours=3))[1] == "on Sunday morning, after sunrise"
    assert _window_words(start, end + timedelta(hours=1))[1] == "Sunday afternoon or later"
    assert _window_words(start, end - timedelta(hours=6))[1] == "before sunrise on Sunday"
    assert not (_midnight(sun) + timedelta(hours=11) < end - timedelta(hours=1))
    assert not (timedelta(hours=22.5) <= (end - timedelta(hours=1)) - start < timedelta(hours=23))
    assert not (_noon(sat) < start + timedelta(hours=1) < _noon(sat) + timedelta(minutes=45))


def test_rp_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    template = _visible_template_text()
    assert re.search(r'<article[^>]*speakable-body', html)
    for sentence in SENTENCES:
        assert text.count(sentence) == 1, sentence
        assert template.count(sentence) == 1, sentence
    assert template.count(TIP) == 1 and text.count(TIP) == 1
    # The paragraphs, exactly and in order: the page has these 13 <p> and no other, each the whole of its own text.
    assert _paragraphs(client) == PARAS
    assert len(PARAS) == 13
    headings = [_html.unescape(_squash(h)).strip()
                for h in re.findall(r"<h2[^>]*>(.*?)</h2>", _article_element(html), flags=re.S)]
    assert headings == HEADINGS
    assert not re.search(r"<h[13-6]", _article_element(html))
    # Order of the sentences along the page.
    order = [text.index(s) for s in (S1, S2, TIP, S3, S4, S5, S6, S7, S8, S9, S10, S11A, C_A)]
    assert order == sorted(order)
    # S1, S3 and S10 are each on ONE physical line (the date gate attributes a date by its source line) and name Drik
    # Panchang; no line carries two dates.
    lines = [ln.strip() for ln in _template_nocomment().splitlines() if "September" in ln]
    assert len(lines) == 3, lines
    assert lines[0] == ('<p>Drik Panchang lists Rishi Panchami for New Delhi on <strong>Saturday, 4 September 2027</strong>, '
                        'against Bhadrapada Shukla Panchami. This page gives the date, how it is reckoned, and why the '
                        'sunrise rule points to the day after it.</p>')
    assert lines[1] == ('<p>Rishi Panchami is on <strong>Saturday, 4 September 2027 (Drik Panchang, New Delhi)</strong>, '
                        'in IST. That is the date this site&rsquo;s festival calendar and its <a href="/festivals">'
                        'festivals page</a> carry.</p>')
    assert lines[2] == '<p>Drik Panchang also lists Ganesh Chaturthi on Saturday, 4 September 2027.</p>'
    assert all(len(re.findall(r"\b\d{1,2} September\b", ln)) == 1 and "Drik Panchang" in ln for ln in lines)
    # The date gate reads the page as strict, and Drik's date is the registry's.
    assert _gate().is_strict(Path(f"{SLUG}.html"))
    assert _template_source().startswith("{# lastmod: 2026-12-25 #}")
    # The source stamp sits next to the date, as a Jinja comment that never renders.
    src = _template_source()
    assert "geoname-id 1261481" in src and "read 2026-12-21" in src and "astro-auditor" in src
    assert "geoname-id" not in text and "astro-auditor" not in text
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph, or a dropped one, is red.
    assert (S5 + " More.") not in _paragraphs(client) and S5 in _paragraphs(client)
    assert _paragraphs(client).count(S2) == 1 and _paragraphs(client).count(S4) == 1 and _paragraphs(client).count(S10) == 1


def test_rp_the_page_attributes_the_date_to_drik_claims_no_rule_and_makes_no_midday_claim(client):
    text = _text(client)
    visible, registry = _visible_template_text(), _registry_text()
    # S1B, S4, S5, S9 and S9B are the whole of the page's reckoning claim: Drik lists the day and not the Sunday, the
    # sunrise rule points to the next day, counting the tithi running at sunrise gives the Panchami to Sunday, the page
    # chooses no day by a rule of its own, and it says nothing of what rule Drik Panchang applies.
    for s in (S1B, S4, S5, S9, S9B):
        assert s in text, s
    assert text.count("rule of its own") == 2 == S5.count("rule of its own") + S9B.count("rule of its own")
    assert text.count("states no rule of its own") == 1 and text.count("by a rule of its own") == 1
    assert text.count("what rule Drik Panchang applies") == 1 == S9B.count("what rule Drik Panchang applies")
    assert text.count("points to") == 2 == S1B.count("points to") + S5.count("points to")
    # "the day after" is on the page exactly twice, each about the DATE Drik lists and never about a sibling festival.
    assert text.count("day after") == 2 == S1B.count("day after") + S9.count("day after")
    assert text.count("the day after it") == 1 and text.count("the day after the date Drik Panchang lists") == 1
    assert not re.search(r"day after[^.]{0,20}(ganesh|hartalika|chaturthi)", text, re.IGNORECASE)
    # The sunrise rule is stated once as a general rule (S7), once applied to the Panchami as a count (S9), and never as
    # "the rule gives Saturday".
    assert text.count("running at sunrise") == 2 == S7.count("running at sunrise") + S9.count("running at sunrise")
    for body in (text, visible, registry):
        assert not re.search(RP_CLASSES["reckoning"][0], body, re.IGNORECASE), body
    # `because` is on the page once, in the shared "no sourced window" clause; the page prints "noon" once.
    assert text.lower().count("because") == 1 == S2.lower().count("because")
    assert text.lower().count("noon") == 1 == S8.lower().count("noon") and text.count("a little after noon") == 1
    assert "noon" not in registry.replace("a little after noon", "").lower()
    # Drik's own fact is the date, the Sunday's silence, and nothing about how Drik chooses (its festival page prints no
    # rule, no midday and no madhyahna): the only sentence that names a rule beside Drik is the disclaimer.
    assert not re.search(r"drik panchang[^.]{0,60}\b(?:rule|reckon|chooses|counts)", text.replace(S9B, "").replace(S5, ""),
                          re.IGNORECASE)
    assert "what rule Drik Panchang applies" in S9B and re.search(r"drik panchang[^.]{0,60}\brule", S5, re.IGNORECASE)
    # No statement of which tithi holds midday on the Saturday, on any surface.
    for body in (text, visible, registry):
        assert not re.search(r"midday|madhyahna|holds (?:more|most|the)|\bnoon\b(?<!after noon)", body.replace("a little after noon", ""),
                             re.IGNORECASE), body
    # Controls: the check does catch a rule given, and does not catch what the page says.
    assert re.search(RP_CLASSES["reckoning"][0], "so the sunrise rule gives Saturday", re.IGNORECASE)
    assert re.search(RP_CLASSES["reckoning"][0], "the Panchami at Saturday’s sunrise", re.IGNORECASE)
    assert re.search(RP_CLASSES["reckoning"][0], "two days after Ganesh Chaturthi", re.IGNORECASE)
    assert not re.search(RP_CLASSES["reckoning"][0], S1B + " " + S5 + " " + S7B + " " + S9 + " " + S9B, re.IGNORECASE)
    # The corpus lines the page rests on, as printed.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "Look at the sunrise to determine a Tithi." in ref[2378] and "span 2 civil days" in ref[2379]
    assert "changes by exactly 12°" in ref[2111] and "tithis 1–15 are Shukla" in ref[2119]
    # Rao Table 3: the Panchami row is the 5th Shukla tithi (the Shukla column is the first), not the Krishna 5th, and the
    # lord is never printed on the page.
    assert ref[2126].startswith("| Shukla | Krishna | Name") and ref[2132] == "| 5th | 20th | Panchami | Jupiter |"
    assert ref[2131].startswith("| 4th | 19th | Chaturthi") and ref[2133] == "| 6th | 21st | Shashti | Venus |"
    assert "Jupiter" not in text and "Jupiter" not in registry
    assert "Purnimanta vs amanta" in ref[2405]
    # S6B: "Panchami is the 5th" is the Shukla 5th.
    assert S6B.endswith("and Panchami is the 5th.")


def test_rp_only_4_september_2027_and_these_digits_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        # One month name on the page, September, only ever after 4.
        assert set(_MONTHS.findall(body)) == {"September"}, where
        assert set(re.findall(r"\b(\d{1,2}) September\b", body)) == {"4"}, where
        assert len(re.findall(r"\b4 September\b", body)) == len(re.findall(r"\bSeptember\b", body)), where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        assert not re.search(r"\d:\d\d|\b\d{1,2}\.\d{2}\b", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(minutes?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b(?!5th\b)\d{1,2}(st|nd|rd|th)\b", body), where
        assert set(re.findall(r"\b(\d+) hours?\b", body)) <= {"23"}, where
    # The digits: the date and year, "12 degree", "1 to 15", the 5th, "nearly 23 hours"; nothing else.
    assert set(re.findall(r"\d+", text)) == {"4", "2027", "12", "1", "15", "5", "23"}
    assert set(re.findall(r"\d+", template)) == {"4", "2027", "12", "1", "15", "5", "23"}
    assert set(re.findall(r"\d+", registry)) == {"4", "2027", "23"}
    # The date is on the page three times (S1, S3, S10) and in the template three times; "4 September" is nowhere else.
    assert text.count("4 September") == 3 == template.count("4 September")
    assert text.count("September") == 3 and template.count("September") == 3
    assert text.count("4 September 2027") == 3
    assert text.count("2027") == 3 + 1 == template.count("2027")  # S1, S3, S10 and the closing callout
    assert text.count("12 degree") == 1 and text.count("nearly 23 hours") == 1
    # The weekdays: Saturday, Sunday and Monday, and no other; Monday only in S7B; the Sunday is never dated.
    assert {d for d in _WEEKDAYS if d in text} == {"Saturday", "Sunday", "Monday"}
    assert {d for d in _WEEKDAYS if d in template} == {"Saturday", "Sunday", "Monday"}
    assert {d for d in _WEEKDAYS if d in registry} == {"Saturday", "Sunday", "Monday"}
    assert text.count("Monday") == 1 == S7B.count("Monday")
    for body in (text, template):
        assert body.count("Saturday") == sum(s.count("Saturday") for s in SENTENCES) == 5
        assert body.count("Sunday") == sum(s.count("Sunday") for s in SENTENCES) == 5
    assert re.findall(r"Saturday, \d+ \w+ \d{4}", text) == ["Saturday, 4 September 2027"] * 3
    assert not re.search(r"(Sunday|Monday)[^.;]{0,25}\d", text.replace("Sunday’s", "Sunday").replace("Monday’s", "Monday")
                         .replace("after nearly 23 hours", ""))
    assert not re.search(r"\b(?:Sunday|Monday), \d", text) and "5 September" not in text + template + registry
    # Controls: the patterns catch what they forbid.
    assert set(re.findall(r"\d+", "4 September 2027 and 5 September")) == {"4", "2027", "5"}
    assert re.findall(r"\b(\d{1,2}) September\b", "5 September") == ["5"]
    assert _MONTHS.search("in March") and _MONTHS.search("4 September") and not _MONTHS.search("may differ")
    assert re.search(r"\d:\d\d", "at 12:26") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 9 am", re.IGNORECASE)
    assert re.search(r"\b(?!5th\b)\d{1,2}(st|nd|rd|th)\b", "the 4th") and not re.search(
        r"\b(?!5th\b)\d{1,2}(st|nd|rd|th)\b", "the 5th")


def test_rp_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    # Computed from the pinned sentences, then pinned as literals so a miscount of either shows.
    expected = {"Rishi Panchami": 2, "Drik Panchang": 9, "amanta": 2, "purnimanta": 1, "Bhadrapada": 2, "Panchami": 9,
                "Chaturthi": 2, "Ganesh Chaturthi": 1, "Shashti": 1, "Shukla": 3, "rite": 3, "story": 1, "good for": 1,
                "clock time": 3, "New Delhi": 3, "IST": 1, "Saturday": 5, "Sunday": 5}
    for word, n in expected.items():
        assert sum(s.count(word) for s in SENTENCES) + TIP.count(word) == n, word
        assert text.count(word) == n, word
        assert template.count(word) == n, word
    # Chaturthi's two mentions are the tithi at Saturday's sunrise (S7B) and Ganesh Chaturthi (S10); Shashti is named
    # once, in S7B, with no date, link or detail.
    assert text.count("Shashti") == 1 == S7B.count("Shashti") and text.count("Ganesh") == 1 == S10.count("Ganesh")
    assert "<a" not in re.search(r"<p>A tithi belongs.*?</p>", _template_nocomment(), flags=re.S).group(0)
    # A stray extra mention fails the count rather than hiding.
    assert (text + " Ganesh").count("Ganesh") == 2 != 1
    # S11: both counts named, the one the site follows stated, and the registry carries the same convention in the FAQ.
    assert text.count("this page follows the amanta count") == 1
    assert "purnimanta" in registry and "amanta" in registry
    # Ganesh Chaturthi and Hartalika are not in the registry entry's text (the related slugs carry them), and no other
    # month name, no school and no deity is named.
    assert "Ganesh" not in registry and "Hartalika" not in registry and "Hartalika" not in text
    for word in ("Ashwina", "Kartika", "Shravana", "Chaitra", "Margashirsha", "Adhik", "adhika", "nija", "smarta", "vaishnava",
                 "sect", "Vishnu", "Shiva", "Ganesha"):
        assert word not in text and word not in registry, word


def test_rp_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        for cls, (rx, _positives) in RP_CLASSES.items():
            found = re.search(rx, body, re.IGNORECASE)
            assert not found, (where, cls, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
        found = RP_BAN.search(body)
        assert not found, (where, found.group(0))
        low = body.lower()
        for name in _NAMES_ABSENT:
            assert name not in low, (where, name)
        # Only September, and only after 4: the other months are caught by the months pattern too.
        assert not _MONTHS.search(body.replace("September", "")), where
    # The audit comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    assert "Kashyapa" in _template_source() and "Kashyapa" not in rendered and "Hartalika" in _template_source()
    # Positive controls: every class catches every word it exists for.
    for cls, (rx, positives) in RP_CLASSES.items():
        assert len(positives) >= 15, cls
        for written in positives:
            assert re.search(rx, written, re.IGNORECASE), (cls, written)
            assert RP_BAN.search(written), (cls, written)
    # Survivor controls: the words the page DOES print trip no class, and each is printed on the page or the entry.
    whole = rendered + " " + registry
    for survivor in _SURVIVORS:
        assert not RP_BAN.search(survivor), survivor
        assert survivor in whole, survivor
    for sentence in SENTENCES + (TIP,):
        assert not RP_BAN.search(sentence), sentence
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "ravine", "festival", "Shukla", "Moon", "Saturday", "Sunday", "Monday", "Chaturthi", "Shashti",
                 "civil days", "ephemeris", "what rule Drik Panchang applies", "the sunrise rule points to the day after it",
                 "late on Sunday morning", "a little after noon", "nearly 23 hours", "Rishi Panchami", "the 5th", "message",
                 "rite", "writer", "flourishing", "prosperity"):
        assert not RP_BAN.search(safe), safe
    # The sentences that look closest to the banned shapes are not caught, and the shapes themselves are.
    assert not RP_BAN.search(S5) and not RP_BAN.search(S9B) and not RP_BAN.search(S1B) and not RP_BAN.search(C_C)
    assert not RP_BAN.search(S9) and not RP_BAN.search(S8) and not RP_BAN.search(S10) and not RP_BAN.search(S4)
    assert RP_BAN.search("Drik Panchang applies the sunrise rule") and not RP_BAN.search("what rule Drik Panchang applies")
    assert RP_BAN.search("at noon") and RP_BAN.search("the day after Ganesh Chaturthi") and RP_BAN.search("the rishis")
    assert not RP_BAN.search("the day after it") and not RP_BAN.search("the day after the date Drik Panchang lists")
    # A constructed bad page: each of these, appended to a good sentence, is caught.
    for bad in ("Panchami holds more of the Saturday midday than Chaturthi.", "It falls two days after Ganesh Chaturthi.",
                "The puja is at 12:30.", "It is kept on 5 September.", "The Sapta Rishi are honoured.", "Teej ends here."):
        assert RP_BAN.search(S4 + " " + bad), bad


def test_rp_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert len(_html.unescape(a.title)) <= 60
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    assert a.title == "Rishi Panchami 2027: Date, and Why Two Days Are Named"
    assert a.seo_title == "Rishi Panchami 2027: Date, 4 September"
    assert a.seo_description == ("Rishi Panchami 2027 is on Saturday, 4 September (Drik Panchang, New Delhi), against "
                                 "Bhadrapada Shukla Panchami. Why sunrise points to Sunday.")
    assert a.summary == ("Rishi Panchami 2027 is on Saturday, 4 September 2027 (Drik Panchang, New Delhi), against "
                         "Bhadrapada Shukla Panchami. This page states the date, how it is reckoned, and why the sunrise "
                         "rule points to the day after it, with no clock time and no window for any rite.")
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    # NOT vivah-muhurat-2027 (a "marriage" card would imply a claim the page does not make) and NOT a Hartalika or Onam
    # claim on the page: the related cards are the registry's own, each a page that exists.
    assert a.related == ("ganesh-chaturthi-2027", "hartalika-teej-2027", "krishna-janmashtami-2027", "anant-chaturdashi-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # Appended after Hartalika Teej 2027 (the registry order the festivals card depends on); Sarva Pitru Amavasya 2027 is now
    # the LAST article, then Pitru Paksha 2027 and Anant Chaturdashi 2027, and this one the one before those. Nothing else in
    # the registry starts with this slug's stem.
    assert [x.slug for x in ARTICLES if x.slug.startswith("rishi")] == [SLUG]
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
    assert ARTICLES[-11] is a and ARTICLES[-12].slug == "hartalika-teej-2027"
    assert ARTICLES[-13].slug == "onam-2027"
    assert len(ARTICLES) == 116
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence.
    row = next(f for f in FESTIVALS if f.slug == "rishi-panchami")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    assert n_sentences >= 8
    for word in ("sapta", "kashyapa", "atri", "bharadvaja", "vishvamitra", "gautama", "jamadagni", "vasishtha", "arundhati",
                 "datiwan", "apamarga", "plough", "sama ke chawal", "rajaswala", "nag panchami", "haritalika", "two days after"):
        assert not re.search(rf"\b{word}", page), word
    # The registry's observance_window "madhyahna" is an unsourced term (#1764): it is data here, never printed or repeated.
    assert row.observance_window == "madhyahna" and "observance_window" not in page and "madhyahna" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert not getattr(a, "llm_summary", "")
    # Controls: a copied registry sentence would be caught by the comparison above.
    first = " ".join(re.split(r"(?<=[.;—।])\s+", row.significance)[0].lower().split())
    assert first and first in (first + " " + page)


def test_rp_faqs_state_the_date_the_sunday_answer_and_what_the_page_does_not_give_and_json_ld_carries_them(client):
    from astro_ai.learn_registry import ARTICLES

    a = _article()
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert q1["q"] == "When is Rishi Panchami in 2027?"
    assert q2["q"] == "Which day is Rishi Panchami in 2027, Saturday or Sunday?"
    assert q3["q"] == "What does this page not give?"
    # 1: the date, the Drik source, the tithi as Drik prints it for the festival, the Sunday's silence, and the
    # same-day-under-both-counts sentence.
    assert q1["a"].startswith(f"Rishi Panchami 2027 is on {_day(_rp())}, as listed by Drik Panchang for New Delhi, against "
                              "Bhadrapada Shukla Panchami. Drik Panchang lists it on this day and does not list it on the "
                              "Sunday.")
    assert ("This site's calendar follows the amanta count; on this site's reading of the two month-end conventions, the waxing fortnight carries the same month name under the "
            "purnimanta count, so the day is the same under both.") in q1["a"]
    # 2: Drik's date, the window words, the sunrise tithis, exactly one sunrise, no rule claimed, Drik's rule not asserted.
    start, end = _rp_bounds()
    sw, ew = _window_words(start, end)
    assert q2["a"].startswith("Saturday is the date Drik Panchang gives.")
    assert ("the Panchami begins a little after noon on Saturday and ends late on Sunday morning, after nearly 23 hours "
            "(computed here, not taken from Drik Panchang; another almanac may differ by a few minutes)") in q2["a"]
    assert (sw, ew) == ("a little after noon on Saturday", "late on Sunday morning")
    assert ("so exactly one sunrise falls within it, Sunday's: the tithi at Saturday's sunrise is Chaturthi, at Sunday's it is "
            "Panchami, and at Monday's it is Shashti.") in q2["a"]
    assert ("Counting the tithi that is running at sunrise gives the Panchami to Sunday, and this page does not choose "
            "between the two days by a rule of its own.") in q2["a"]
    assert q2["a"].endswith("It does not say what rule Drik Panchang applies.")
    # 3: what the page does not give, in its own words (the page's closing callout, condensed).
    assert q3["a"].startswith("It gives no clock time and no time window for any rite, says nothing of what the day is good for")
    assert ("tells no story of it, and does not say which of the two days to keep, because this site has no sourced "
            "statement of any of these") in q3["a"]
    assert "The date is Drik Panchang's for New Delhi" in q3["a"] and "this site's own computation, given in words" in q3["a"]
    for f in a.faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        assert "2026" not in both and "2028" not in both and "5 September" not in both and "3 September" not in both
        assert not RP_BAN.search(both.replace("'", "’")), (f["q"], RP_BAN.search(both.replace("'", "’")).group(0))
        assert set(re.findall(r"\d+", both)) <= {"2027", "4", "23"}, f["q"]
        assert "Hartalika" not in both and "Ganesh" not in both
    # Textually distinct from every other article's FAQ answers, and from each other.
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not ({f["a"] for f in a.faqs} & others)
    assert len({f["a"] for f in a.faqs}) == len(a.faqs)
    # Controls: the distinctness test would catch a copied answer (Dussehra's FAQ 3 is the nearest neighbour).
    ds = next(x for x in ARTICLES if x.slug == "dussehra-2027")
    assert ds.faqs[2]["a"] not in {f["a"] for f in a.faqs}
    assert ({ds.faqs[2]["a"]} & others) and not ({ds.faqs[2]["a"]} & {f["a"] for f in a.faqs})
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


def test_rp_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Rishi Panchami 2027" in r.text
    # Control: the patch is live (a patched storage call raises), so a page that called it would have failed.
    with pytest.raises(AssertionError):
        storage.get("x")
    with pytest.raises(AssertionError):
        llm.generate_reading()


def test_rp_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 0
    # The links are the festivals page twice (S3, the closing callout) and the Panchang once (the tip).
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 1
    assert 'href="/learn/' not in _template_nocomment()
    low = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "jupiter", "manglik", "griha", "wedding", "diwali", "navratri",
                 "gochar", "hartalika", "janmashtami", "onam", "dussehra"):
        assert word not in low, word


def test_rp_hartalika_links_here_and_the_edge_reaches_the_sitemap_index_the_card_and_the_strip(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for, next_with_articles
    from astro_ai.learn_registry import get_article
    from astro_ai.routes import festivals as festivals_route

    ht = get_article("hartalika-teej-2027")
    assert SLUG in ht.related and ht.related[-1] == SLUG
    # The inbound edge is a related card on Hartalika's page: a crawlable link, once, with no edit to Hartalika's template.
    host = client.get("/learn/hartalika-teej-2027/")
    assert host.status_code == 200 and host.text.count(f'href="/learn/{SLUG}/"') == 1
    ht_src = (_TEMPLATES / "hartalika-teej-2027.html").read_text(encoding="utf-8")
    assert f'href="/learn/{SLUG}/"' not in ht_src and ht_src.startswith("{# lastmod: 2026-12-21 #}")
    assert "rishi" not in ht_src.lower()
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text
    # Controls: no other 2027 festival page was edited to link here.
    for other in ("diwali-2027", "ganesh-chaturthi-2027", "pongal-2027", "navratri-2027", "dussehra-2027", "onam-2027",
                  "krishna-janmashtami-2027", "nag-panchami-2027"):
        assert f'href="/learn/{SLUG}/"' not in (_TEMPLATES / f"{other}.html").read_text(encoding="utf-8"), other
    # The festivals card: `learn_article_for` matches by slug prefix, so this page is Rishi Panchami's, and Nag Panchami's
    # own row still finds its own page (a different festival).
    row = next(f for f in FESTIVALS if f.slug == "rishi-panchami")
    nag = next(f for f in FESTIVALS if f.slug == "nag-panchami")
    assert learn_article_for(row).slug == SLUG and learn_article_for(nag).slug == "nag-panchami-2027"
    # /festivals cuts its cards to six months ahead, so the card for 4 September 2027 is on the page from April 2027:
    # `today` is pinned, so the test does not depend on the date it runs.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 4, 15))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text and "2027-09-04" in r.text
    # The homepage "Coming up" strip uses the same helper. MEASURED, not guessed (2026-12-21): from 1 August 2027 Rishi
    # Panchami and Ganesh Chaturthi share 2027-09-04, and the order is (date, priority, slug), so Ganesh (priority 10)
    # comes first and this page (priority 20) the sixth; Onam moves to the seventh.
    strip = [art.slug for _d, _f, art in next_with_articles(date(2027, 8, 1), 7)]
    assert strip == ["nag-panchami-2027", "raksha-bandhan-2027", "krishna-janmashtami-2027", "hartalika-teej-2027",
                     "ganesh-chaturthi-2027", SLUG, "onam-2027"]
    assert SLUG not in [art.slug for _d, _f, art in next_with_articles(date(2027, 8, 1), 5)]
    # A SHADOW, recorded and pinned (#1764): `learn_article_for` matches by slug prefix only, so once 2027's Rishi Panchami
    # has passed the card carries the 2028 date (24 August 2028) and still links THIS page, which carries 2027 only. A
    # change to the shadow is a red test, not a silent one.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 4, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2028-08-24" in r.text and "2027-09-04" not in r.text
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert f"/learn/{SLUG}/" not in r.text and row.dates[2028] == "2028-08-24"
    # Control: the page itself prints neither of the other years' dates.
    page = _text(client)
    assert "2026" not in page and "2028" not in page and "24 August" not in page and "15 September" not in page


def test_rp_the_hero_is_two_gold_ticks_and_one_dark_bar_that_begins_between_them_and_ends_past_the_second(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert 'id="title-rp27"' in svg and 'id="desc-rp27"' in svg and 'aria-labelledby="title-rp27 desc-rp27"' in svg
    assert "Rishi Panchami 2027" in svg and "Dussehra" not in svg
    assert "<text" not in svg and "<image" not in svg and "<circle" not in svg and "<ellipse" not in svg
    # The header comment says what the picture is NOT.
    header = re.search(r"<!--(.*?)-->", svg, flags=re.S).group(1)
    assert "states no date, time or verdict" in " ".join(header.split())
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("flame", "lamp", "diya", "pot", "face", "figure", "sage", "star", "bow", "arrow", "deity", "text", "image",
                 "circle", "moon", "sun", "leaf", "grain", "wave"):
        assert not re.search(rf"\b{word}\b", visible), word
    # Palette: only the three brand colours.
    colours = {c.upper() for c in re.findall(r"#[0-9a-fA-F]{6}\b", visible)}
    assert colours == {"#C8A44D", "#140F1C", "#FAF6EF"}, colours
    # Geometry, derived rather than typed: two gold vertical ticks (two sunrises) and one dark bar that begins strictly
    # between them and ends PAST the right one (a span that begins after the first sunrise and runs beyond the second).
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
    assert left + half < bx < right - half  # begins strictly between the ticks, touching neither (stroke width included)
    assert bx + bw > right + half  # and ends past the right tick, clear of its stroke
    top = min(min(t[1], t[3]) for t in ticks)
    bottom = max(max(t[1], t[3]) for t in ticks)
    assert top < by and by + bh < bottom  # the bar sits inside the ticks' span
    assert bw > bh  # a bar, not a square or a disc
    assert f'rx="{bh / 2:g}"' in svg  # fully rounded ends
    # Controls: the bar moved onto the left tick, or cut short of the right tick, would fail the checks above.
    assert not (left + half < left - 1 < right - half)
    assert not (bx + (right - half - bx) > right + half)
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)
    assert client.get(f"/static/learn/{SLUG}/hero.svg").status_code == 200


def test_rp_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # The page asserts no rule of its own for the festival because knowledge/*.md has none: a zero for the TERMS, not the
    # concept, and data/ was absent, so this is against the 11 knowledge/*.md files only. When a source lands this turns
    # red and the page's claim that it states no rule of its own is to be revisited, not edited around.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\brishi\b", r"saptarishi", r"sapta[ -]rishi", r"kashyap", r"\batri\b", r"bharadvaj", r"bharadwaj",
                 r"vishvamitra", r"vishwamitra", r"\bgautam", r"jamadagni", r"vasisht", r"arundhati", r"apamarga", r"datiwan",
                 r"\bvrat", r"madhyahna", r"midday", r"nag panchami", r"samvatsari", r"agastya", r"hartalika", r"\bteej"):
        assert not re.search(term, whole), term
    # "Sapta" occurs only as the aspect name (Sapta Drishti, aspects.md), in the Saptami tithi name and in the
    # Saptamsa/Saptavarga/Saptavimshamsa divisional-chart names, never as the seven sages.
    sapta = set(re.findall(r"\bsapta[a-z]*", whole))
    assert sapta == {"sapta", "saptami", "saptamsa", "saptavarga", "saptavimshamsa"}, sapta
    assert re.findall(r"\bsapta(?! drishti)\b", whole) == []
    # "Bhadrapada" as a MONTH has no corpus definition: every hit is the nakshatra, the table row or a tracker line.
    hits = [ln for t in texts for ln in t.splitlines() if "bhadrapada" in ln]
    assert hits and not any(re.search(r"bhadrapada (?:month|shukla|krishna|masa)|month of bhadrapada", ln) for ln in hits)
    # Table 3 names the Panchami row and the Panchami lord ("Jupiter") is not printed on the page (asserted above).
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    assert "| 5th | 20th | Panchami | Jupiter |" in ref and "| 6th | 21st | Shashti | Venus |" in ref
    assert "Look at the sunrise to determine a Tithi." in ref and "a Tithi may span 2 civil days" in ref
    assert "pick the civil day where, at the" in ref and "time of sunrise, the Tithi has already occurred." in ref
    # Controls: the scan does find terms that ARE there.
    assert any("tithi" in t for t in texts) and any("amanta" in t for t in texts) and any("panchami" in t for t in texts)
    assert re.search(r"\bsapta drishti", whole)
