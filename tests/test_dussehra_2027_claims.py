"""#1749 (slice 21): /learn/dussehra-2027/ states one date and one source (Saturday, 9 October 2027, Drik Panchang), how the
Dashami is reckoned, why the sunrise rule points to the day after it (Sunday), the amanta/purnimanta convention, and
nothing else. It chooses no day by a rule of its own and says nothing of what rule Drik Panchang applies.

The date is NOT retyped here: Dussehra is read from `festival_registry` (Drik Panchang, New Delhi, read in raw HTML by the
astro-auditor on 2026-12-19 and re-fetched by the frontend-engineer and the backend-engineer the same day, curl into an
empty temp directory, parsed with `python3 -I`) and cross-checked against `tests/festival_dates_expected.json`,
`adhik_maas` and `lunar_dates`. The weekdays are computed. Drik's festival page prints "Vijayadashami on Saturday, October
9, 2027" and "Dashami Tithi Begins - 09:01 AM on Oct 09, 2027 / Ends - 11:40 AM on Oct 10, 2027"; its day pages print
"Navami upto 09:01 AM" on 9 October and "Dashami upto 11:40 AM" on 10 October, sunrise 06:18 / 06:19, and "Shukla
Paksha" and "Ashwina - Purnimanta" / "Ashwina - Amanta" against the days. The page does NOT say Drik prints Ashwina or
Shukla for the festival: S1's Ashwina is the page's own definition from the registry rule (the Navratri QA finding).

The Dashami instants are this site's own function, bisected from `chart._tithi_at` (0-based index: 7 Ashtami, 8 Navami,
9 Dashami, 10 Ekadashi), New Delhi, 1 s: Navami Fri 2027-10-08 06:28:03 IST -> Sat 2027-10-09 09:02:29 IST; Dashami Sat
09:02:29 -> Sun 2027-10-10 11:41:10 IST. Sunrises (chart._sunrise_sunset, the convention /panchang uses) Fri 06:17:26, Sat
06:17:59, Sun 06:18:33, Mon 06:19:07. The tithi at those four sunrises is 7 / 8 / 9 / 10, so exactly ONE sunrise, Sunday's,
falls within the Dashami. Drik's start and end are one to two minutes EARLIER than the site's, so "another almanac may
differ by a few minutes" holds. The page prints the window in WORDS ("Saturday morning, after sunrise"; "late on Sunday
morning") and this file pins the words as inequalities against the ephemeris (exact instants only once, at +/- 2 s).

THE SUNRISE-RULE SENTENCES ARE ABOUT 2027 ONLY. The gap between the registry date and the sunrise day is systematic: in
2026 (registry 2026-10-20, a Tuesday) and in 2028 (registry 2028-09-27, a Wednesday) the tithi at sunrise on the registry
date is Navami and the Dashami is the sunrise tithi the NEXT day. Both are pinned below as controls, as data; the page
prints neither year.

Corpus (src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition L2108-2112; paksha L2118-2121; Rao Table 3,
the Dasami row (Shukla 10th) L2127-2144 (L2138); the sunrise rule L2379-2384 ("a Tithi may span 2 civil days"); amanta
against purnimanta L2406-2419. Dussehra, Dasara, Ashwina, Aparajita, Ayudha, Ramlila, Visarjan, Navratri, Mahalaya and
aparahna have 0 hits in knowledge/*.md (data/ was absent: against knowledge/*.md only), so the page gives the date as
Drik Panchang's and claims no rule of its own for it. (Rao's "pick the civil day where, at the time of sunrise, the Tithi
has already occurred", L2383-2384, can be read as Sunday or as Monday for 2027, so S9 stays on "running at sunrise".) The
ban list below is the architect's OMIT list, class by class, each class with a positive control and each word the page
DOES print with a survivor control.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "dussehra-2027"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_EXPECTED = Path(__file__).resolve().parent / "festival_dates_expected.json"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)

# The page's sentences, verbatim (typographic apostrophes, as the page renders them; inline tags removed).
S1 = "Dussehra 2027 is on Saturday, 9 October 2027 (Drik Panchang, New Delhi), the Dashami of Ashwina’s bright fortnight."
S1B = "This page gives the date, how it is reckoned, and why the sunrise rule points to the day after it."
S2 = "It gives no clock time and no time window for any rite, because this site has no sourced window to give."
TIP = ("A tithi starts and ends at a clock time, and sunrise moves a little from city to city. Open the Panchang and use "
       "its Change city box to see sunrise and sunset for your city and any date you choose.")
S3 = "Dussehra is on Saturday, 9 October 2027 (Drik Panchang, New Delhi), in IST."
S3B = "That is the date this site’s festival calendar and its festivals page carry."
S4 = "Drik Panchang lists Dussehra on this day, and prints the Dashami as running into Sunday morning."
S5 = ("The sunrise rule explained below points to the next day, so this page cites Drik Panchang for this date and states "
      "no rule of its own.")
S6 = "Dashami is the tenth tithi of the waxing, Shukla, fortnight."
S6B = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly "
       "12 degrees.")
S7 = "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
S7B = ("By that rule the tithi at Saturday’s sunrise is Navami, at Sunday’s sunrise it is Dashami, and at Monday’s "
       "sunrise it is Ekadashi.")
S8 = ("This site’s ephemeris reads the Dashami as beginning on Saturday morning, after sunrise, and ending late on "
      "Sunday morning.")
S8B = "These times are computed here, not taken from Drik Panchang; another almanac may differ by a few minutes."
S9 = ("So exactly one sunrise falls within the Dashami, Sunday’s, and counting the tithi that is running at sunrise gives "
      "it to Sunday, the day after the date Drik Panchang lists.")
S9B = ("This page does not choose between the two days by a rule of its own, and does not say what rule Drik Panchang "
       "applies.")
S11A = "This site’s calendar follows the amanta month, which opens at the new moon."
S11B = ("Some books count the month the other way, purnimanta, in which a month ends with the end of the waxing "
        "fortnight.")
S11C = ("On this site’s reading of the two month-end conventions, the waxing fortnight carries the same month name under both counts, so Ashwina Shukla Dashami is the same "
        "day under either; this page follows the amanta count.")
C_A = ("It does not give a clock time or a time window for any rite, and it does not say what the day is good for or "
       "what keeping it achieves.")
C_B = "It tells no story of the day."
C_C = "It does not say which of the two days to keep, or which hours of either suit any rite."
C_D = ("This site has no sourced statement of any of these, and a time that differs by city is better read from a "
       "local panchang than from a general page.")
C_E = "The date is Drik Panchang’s for New Delhi."
C_F = "The Dashami start and end are this site’s own computation, given in words, and the page carries 2027 only."
C_G = "For the other dates this site tracks, see the festivals page."
CLOSE = " ".join((C_A, C_B, C_C, C_D, C_E, C_F, C_G))
# The paragraphs of the <article>, in order: nothing else is a <p>. Each is the WHOLE text of its own paragraph.
PARAS = [
    " ".join((S1, S1B)), S2, TIP, " ".join((S3, S3B)), S4, S5, " ".join((S6, S6B)), " ".join((S7, S7B)),
    " ".join((S8, S8B)), " ".join((S9, S9B)), " ".join((S11A, S11B, S11C)), CLOSE,
]
HEADINGS = ["The date, and where it comes from", "How the date is reckoned"]
SENTENCES = (S1, S1B, S2, S3, S3B, S4, S5, S6, S6B, S7, S7B, S8, S8B, S9, S9B, S11A, S11B, S11C,
             C_A, C_B, C_C, C_D, C_E, C_F, C_G)
# What Navratri's page said and this one must not (each false for Dussehra 2027, or a claim this page does not make).
_OLD_S4 = "Drik Panchang prints the day against Ashwina, Shukla Dashami."
_OLD_FAQ1 = "against Ashwina, Shukla Dashami"
_RETIRED = ("does not give this date", "does not give it", "gives it to no day", "no sunrise falls within",
            "Cannot Give It", "has no rule for a tithi", "running through Saturday", "chooses Saturday",
            "chooses Sunday", "so no sunrise")

_MONTHS = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# The architect's OMIT list, class by class. Written fresh for this page; never loosened. Each class: (regex,
# positive controls it must catch). Words the page DOES print are in _SURVIVORS and must trip none of them.
DS_CLASSES = {
    # every rite, story and piece of lore (all absent from knowledge/*.md)
    "lore": (
        r"\brama\b|\bravan|effig|\bburn|\bshami\b|aparajita|ayudh|vidyarambh|mahishasur|\bdurga|\bdevi\b|goddess|\bnine\b"
        r"|ramlila|ram lila|\bvictory|\bdemon|\bpuja\b|\bpooja|\bworship|\bwedding|\bgriha|\bapta\b|saraswati|\bshakti"
        r"|\bfast|\bvrat|\bepic|\blegend|\bmyth|\bnavratri|\bnavaratri|\bkanya|\bgarba|\bdandiya|\bjourney|\bbusiness"
        r"|\btools\b|\bvehicle|\bchildren",
        ("Rama", "Ravana", "an effigy", "burned", "the burning", "Shami", "Aparajita", "ayudha puja", "Vidyarambham",
         "Mahishasura", "Durga", "the Devi", "the Goddess", "nine nights", "Ramlila", "Ram Lila", "victory", "a demon",
         "a puja", "Pooja", "worship", "a wedding", "griha pravesh", "apta leaves", "Saraswati", "Shakti", "a fast",
         "the vrat", "the epic", "a legend", "a myth", "Navratri", "Navaratri", "kanya pujan", "garba", "dandiya",
         "a journey", "a business", "tools", "vehicles", "children"),
    ),
    # regional and other names
    "names": (
        r"vijayadashami|vijaya\b|\bdasara|dashera|dussera|mysore|bengal|kolkata|visarjan|maha\s?navami|\bmahanavami"
        r"|mahalaya|abujha|maharashtr|\bsouth\b|\bsimollanghan",
        ("Vijayadashami", "Bengal Vijayadashami", "Dasara", "Dashera", "Mysore Dasara", "Mysore", "Bengal", "Kolkata",
         "Durga Visarjan", "Visarjan", "Maha Navami", "Mahanavami", "Mahalaya", "abujha", "Maharashtrian", "South India",
         "Simollanghan"),
    ),
    # dates, hours and windows beyond the one date
    "dates_times": (
        r"aparahn|vijay\s?muhur|puja time|muhurat|muhurta|\bmuhurt|abhijit|chaughadiya|\blagna|pradosh|madhyahna|rahu"
        r"|\bkaal\b|\bdawn\b|\b\d{1,2}[:.]\d{2}\b|\b\d{1,2}\s?(?:am|pm)\b|\bnoon\b|midnight|midday|forenoon|afternoon"
        r"|evening|\bnights?\b|an hour|half an hour|\b\d+\s*(?:minutes?|hours?|seconds?)\b|\bwindow time"
        r"|\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}(?:st|nd|rd|th)\b|\boct\b|\bnov(?:ember)?\b|\bsept(?:ember)?\b|\bjan(?:uary)?\b"
        r"|\bfebruary\b|\bmarch\b|\bapril\b|\bjune\b|\bjuly\b|\baugust\b|\bdecember\b"
        r"|\b(?!9\b)\d{1,2}\s+october|\boctober\s+(?!2027\b)\d"
        r"|autumn|winter|spring|\bsharad|chaitra|vasant"
        r"|auspicious|best time|good time|lucky|favourable|\bshubh(?!\s*bhagya)",
        ("aparahna", "Aparahna Puja Time", "Vijay Muhurta", "Vijay Muhurat", "puja time", "a muhurat", "muhurta", "Abhijit",
         "chaughadiya", "the lagna", "pradosh", "madhyahna", "Rahu", "kaal", "at dawn", "at 09:02", "ends at 11.41",
         "at 9 am", "at 2 pm", "at noon", "at midnight", "at midday", "forenoon", "in the afternoon", "in the evening",
         "nine nights", "about an hour", "half an hour", "26 hours", "40 minutes", "2027-10-09", "9th", "10th",
         "Oct 10", "Nov 3", "Sept 30", "10 October", "8 October", "11 October", "October 10", "9 September", "autumn",
         "winter", "spring", "Sharad", "Chaitra", "Vasant", "auspicious", "best time", "good time", "lucky",
         "favourable", "shubh"),
    ),
    # the Ganga, anywhere
    "ganga": (r"gang[ae]|\bganga", ("Ganga", "the Ganges", "Gangaa", "Ganga Dussehra")),
    # reckoning claims the page must not make: the Dashami at Saturday's sunrise, the rule giving Saturday, a rule for
    # Drik Panchang, a day to keep
    "reckoning": (
        r"dashami[^.,;]{0,40}\b(?:at|by) (?:the |\w+[’']s )?sunrise|falls on 9 october by"
        r"|sunrise rule (?:gives|says|puts|places|assigns|selects|picks|makes|names|chooses|yields|would give|is clear|"
        r"decides|settles)"
        r"|(?<!rule )drik panchang (?:uses|applies|follows|takes|counts|reckons|goes|rule is|applies the)"
        r"|\bkshaya|vriddhi|viddha|vyapini|\budaya|\bthe rule is\b|the rule says"
        r"|every year|each year|\balways\b|\bannual|\busually\b|\bnormally\b|\bgenerally\b|in 2026|in 2028|2026|2028"
        r"|\bsince the dashami|therefore (?:saturday|sunday)|so (?:saturday|sunday) (?:is|gets)|dashami belongs to"
        r"|belongs to (?:saturday|sunday)|\bhas already occurred|\balready occurred"
        r"|keep (?:the )?(?:saturday|sunday)|(?:should|must|best to) keep|\bshould be (?:kept|observed)|\bobserve on",
        ("Dashami at sunrise", "the Dashami is running at sunrise", "the Dashami at Saturday’s sunrise",
         "Dashami by Sunday’s sunrise", "it falls on 9 October by the sunrise rule", "the sunrise rule gives Saturday",
         "the sunrise rule says Sunday", "the sunrise rule would give Saturday", "the sunrise rule decides",
         "Drik Panchang applies the sunrise rule", "Drik Panchang uses the udaya tithi", "Drik Panchang follows a rule",
         "kshaya", "vriddhi", "viddha", "vyapini", "udaya tithi", "the rule is", "the rule says", "every year",
         "each year", "always", "annual", "usually", "normally", "generally", "in 2026", "in 2028", "2026", "2028",
         "Dashami belongs to Saturday", "belongs to Sunday", "therefore Sunday", "so Saturday is the day",
         "the Tithi has already occurred", "keep the Saturday", "you should keep Sunday", "observe on Sunday",
         "it should be observed"),
    ),
}
DS_BAN = re.compile("|".join(f"(?:{rx})" for rx, _ in DS_CLASSES.values()), re.IGNORECASE)
# Words the page DOES print: not caught by any class, and each printed (page or registry entry).
_SURVIVORS = (
    "Dussehra", "Dashami", "Navami", "Ekadashi", "Ashwina", "Shukla", "Saturday", "Sunday", "Monday", "tithi",
    "amanta", "purnimanta", "sunrise", "sunset", "Drik Panchang", "IST", "ephemeris", "rite", "story", "good for",
    "festival", "calendar", "Change city", "fortnight", "waxing", "12 degrees", "Moon", "9 October 2027",
    "morning", "after sunrise", "late on Sunday morning", "exactly one sunrise", "rule of its own", "points to",
    "the day after", "window", "the same day under either", "does not give", "does not say what rule Drik Panchang applies",
    "New Delhi", "clock time", "panchang", "bright fortnight", "civil days", "the new moon", "which of the two days to keep",
    "does not choose between the two days", "days to keep",
)
# Names the page must not carry in any form (lower-case substrings of the rendered page, the template's visible text and
# the registry entry).
_NAMES_ABSENT = ("vijayadashami", "dasara", "dashera", "mysore", "bengal", "visarjan", "navratri", "mahalaya", "abujha",
                 "ganga", "durga", "devi", "goddess", "aparajita", "ayudha", "ravana", "ramlila", "effigy", "mahishasura",
                 "aparahna", "muhurat", "muhurta", "abhijit", "maha navami", "vidyarambham")


def _ds_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "dussehra").dates[2027]


def _ds() -> date:
    return date.fromisoformat(_ds_iso())


def _day(d: date) -> str:
    """'Saturday, 9 October 2027' from a date, with no zero-padded day."""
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


def _idx(t: datetime) -> int:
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
    """(start, end) of the tithi `index` that holds `inside`, in IST, bisected on chart._tithi_at. The brackets are
    found by stepping out an hour at a time (a tithi is under 27 h), never typed."""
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


def _ds_bounds() -> tuple[datetime, datetime]:
    """The 2027 Dashami (index 9), found from the Drik date's own noon (Saturday noon is already in it)."""
    return _bounds(_noon(_ds()), 9)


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
        "verify_learn_article_dates_ds", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_ds"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_ds_registry_row_the_weekdays_and_the_ephemeris_agree():
    from astro_ai import adhik_maas, lunar_dates
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "dussehra")
    assert _ds_iso() == "2027-10-09" and row.rule == "Ashwina Shukla Dashami"
    assert json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["dussehra"]["dates"]["2027"] == _ds_iso()
    ds = _ds()
    assert [(ds + timedelta(days=k)).strftime("%A") for k in (-1, 0, 1, 2)] == ["Friday", "Saturday", "Sunday", "Monday"]
    assert _day(ds) == "Saturday, 9 October 2027"
    # The page's own words follow the registry date and weekdays, so a moved registry date turns this red.
    assert S1.startswith(f"Dussehra 2027 is on {_day(ds)} (Drik Panchang, New Delhi)")
    assert S3.startswith(f"Dussehra is on {_day(ds)} (Drik Panchang, New Delhi)")
    # No Adhik month in 2027, so Ashwina is a nija month under both namings: the waxing fortnight carries the same name
    # under amanta and purnimanta (S11C). DATA only; nothing about the adhika month is printed.
    assert adhik_maas.intercalary_months(2027) == ()
    # The lunar-date helper reaches a DIFFERENT civil day by sunrise reckoning: Sunday, the day after the registry's
    # (Drik's) Saturday. A DATA cross-check, never printed: it is the disagreement S5 and S9 describe.
    assert lunar_dates.shukla_tithi_date(2027, "Ashwina", 10) == ds + timedelta(days=1)


def test_ds_the_sunrise_tithi_table_and_exactly_one_sunrise_falls_in_the_dashami():
    ds = _ds()
    fri, sat, sun, mon = (ds + timedelta(days=k) for k in (-1, 0, 1, 2))
    # S7B: the tithi at each sunrise, by the site's own names (7 Ashtami, 8 Navami, 9 Dashami, 10 Ekadashi).
    got = [(_sunrise_idx(d), _name(_sun(d)[0])) for d in (fri, sat, sun, mon)]
    assert got == [(7, "Ashtami"), (8, "Navami"), (9, "Dashami"), (10, "Ekadashi")]
    assert S7B == (f"By that rule the tithi at {sat:%A}’s sunrise is {got[1][1]}, at {sun:%A}’s sunrise it is "
                   f"{got[2][1]}, and at {mon:%A}’s sunrise it is {got[3][1]}.")
    # S9: of every sunrise from Thursday to Tuesday exactly one has the Dashami (index 9) running, and it is Sunday's.
    days = [ds + timedelta(days=k) for k in range(-2, 4)]
    start, end = _ds_bounds()
    inside = [d for d in days if start <= _sun(d)[0] <= end]
    assert inside == [sun] and [d for d in days if _sunrise_idx(d) == 9] == [sun]
    # The Dashami begins after Saturday's sunrise and ends before Monday's: Saturday's sunrise is Navami's.
    assert _sun(sat)[0] < start < _sun(sun)[0] < end < _sun(mon)[0]
    # S7: a tithi can span two civil days (the Dashami starts on one date and ends on the next).
    assert start.date() == sat and end.date() == sun
    # S8B's "computed here ... differ by a few minutes": Drik's printed times (09:01 AM on Oct 09 and 11:40 AM on Oct 10,
    # read 2026-12-19 in raw HTML) are earlier than the site's by well under five minutes.
    drik_start = datetime(2027, 10, 9, 9, 1, tzinfo=_IST)
    drik_end = datetime(2027, 10, 10, 11, 40, tzinfo=_IST)
    assert timedelta(0) < start - drik_start < timedelta(minutes=5)
    assert timedelta(0) < end - drik_end < timedelta(minutes=5)
    # Controls, as DATA and never printed: in 2026 and 2028 the same gap is systematic. The registry date's own
    # sunrise tithi is Navami (index 8) and the Dashami is the sunrise tithi the NEXT day, so the sunrise rule points to
    # the day after the registry date in those years too.
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "dussehra")
    assert row.dates[2026] == "2026-10-20" and row.dates[2028] == "2028-09-27"
    for iso in (row.dates[2026], row.dates[2028]):
        d = date.fromisoformat(iso)
        assert _sunrise_idx(d) == 8 and _sunrise_idx(d + timedelta(days=1)) == 9, iso
    assert [date.fromisoformat(row.dates[y]).strftime("%A") for y in (2026, 2028)] == ["Tuesday", "Wednesday"]
    # Control: the sunrise-tithi test is not vacuous (the Dashami is at NO sunrise a few days away).
    assert _sunrise_idx(fri) != 9 and _sunrise_idx(sat) != 9


def test_ds_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move():
    ds = _ds()
    sat, sun = ds, ds + timedelta(days=1)
    start, end = _ds_bounds()
    sr_sat, ss_sat = _sun(sat)
    sr_sun = _sun(sun)[0]
    # Saturday morning, after sunrise: sunrise < start < noon, and 09:00 < start < 09:05. Navami is running at sunrise.
    assert sr_sat < start < _noon(sat) and start < ss_sat
    assert _midnight(sat) + timedelta(hours=9) < start < _midnight(sat) + timedelta(hours=9, minutes=5)
    assert _idx(sr_sat) == 8 and _idx(start - timedelta(seconds=2)) == 8 and _idx(start + timedelta(seconds=2)) == 9
    # Late on Sunday morning, after sunrise: sunrise < end, and 11:00 < end < 12:00 (so "late", and not noon).
    assert sr_sun < end < _noon(sun)
    assert _midnight(sun) + timedelta(hours=11) < end < _midnight(sun) + timedelta(hours=12)
    assert _idx(end - timedelta(seconds=2)) == 9 and _idx(end + timedelta(seconds=2)) == 10
    # The words, derived from the numbers, are the words the page and the FAQ print.
    sw, ew = _window_words(start, end)
    assert (sw, ew) == ("Saturday morning, after sunrise", "late on Sunday morning")
    assert f"as beginning on {sw}, and ending {ew}." in S8
    a2 = _article().faqs[1]["a"].replace("'", "’")
    assert f"the Dashami begins on {sw}, and ends {ew} (computed here, not taken from Drik Panchang)" in a2
    # The same ephemeris, to the second (the ONE place exact instants are pinned): Dashami Sat 09:02:29 -> Sun 11:41:10 IST.
    assert abs((start - datetime(2027, 10, 9, 9, 2, 29, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 10, 10, 11, 41, 10, tzinfo=_IST)).total_seconds()) <= 2
    assert timedelta(hours=26) < end - start < timedelta(hours=27)
    # Controls: the words are DERIVED from the instants, so moving an instant across a bound moves the words and the
    # inequalities above go red. A page that kept these words while the ephemeris moved would be caught.
    assert _window_words(start - timedelta(hours=4), end)[0] == "Saturday morning, before sunrise"
    assert _window_words(start + timedelta(hours=5), end)[0] == "Saturday afternoon"
    assert _window_words(start + timedelta(hours=11), end)[0] == "Saturday evening, after sunset"
    assert _window_words(start, end - timedelta(hours=3))[1] == "on Sunday morning, after sunrise"
    assert _window_words(start, end + timedelta(hours=1))[1] == "Sunday afternoon or later"
    assert _window_words(start, end - timedelta(hours=6))[1] == "before sunrise on Sunday"
    assert not (_midnight(sun) + timedelta(hours=11) < end - timedelta(hours=1))


def test_ds_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    template = _visible_template_text()
    assert re.search(r'<article[^>]*speakable-body', html)
    for sentence in SENTENCES:
        assert text.count(sentence) == 1, sentence
        assert template.count(sentence) == 1, sentence
    assert template.count(TIP) == 1 and text.count(TIP) == 1
    # The paragraphs, exactly and in order: the page has these 12 <p> and no other, each the whole of its own text.
    assert _paragraphs(client) == PARAS
    assert len(PARAS) == 12
    headings = [_html.unescape(_squash(h)).strip()
                for h in re.findall(r"<h2[^>]*>(.*?)</h2>", _article_element(html), flags=re.S)]
    assert headings == HEADINGS
    assert not re.search(r"<h[13-6]", _article_element(html))
    # Order of the sentences along the page.
    order = [text.index(s) for s in (S1, S2, TIP, S3, S4, S5, S6, S7, S8, S9, S11A, C_A)]
    assert order == sorted(order)
    # S1 and S3 are each on ONE physical line (the date gate attributes a date by its source line) and name Drik Panchang.
    lines = [ln for ln in _template_nocomment().splitlines() if "October" in ln]
    assert len(lines) == 2
    assert lines[0].strip() == ('<p>Dussehra 2027 is on <strong>Saturday, 9 October 2027 (Drik Panchang, New Delhi)</strong>, '
                                'the Dashami of Ashwina&rsquo;s bright fortnight. This page gives the date, how it is '
                                'reckoned, and why the sunrise rule points to the day after it.</p>')
    assert lines[1].strip() == ('<p>Dussehra is on <strong>Saturday, 9 October 2027 (Drik Panchang, New Delhi)</strong>, '
                                'in IST. That is the date this site&rsquo;s festival calendar and its <a href="/festivals">'
                                'festivals page</a> carry.</p>')
    # The date gate reads the page as strict, and Drik's date is the registry's.
    assert _gate().is_strict(Path(f"{SLUG}.html"))
    assert _template_source().startswith("{# lastmod: 2026-12-25 #}")
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph, or a dropped one, is red.
    assert (S5 + " More.") not in _paragraphs(client) and S5 in _paragraphs(client)
    assert _paragraphs(client).count(S2) == 1 and _paragraphs(client).count(S4) == 1


def test_ds_the_page_attributes_the_date_to_drik_claims_no_rule_and_prints_no_retired_overstatement(client):
    text = _text(client)
    visible, registry = _visible_template_text(), _registry_text()
    # S1B, S5, S9 and S9B are the whole of the page's reckoning claim: the sunrise rule points to the next day, counting
    # the tithi running at sunrise gives the Dashami to Sunday, the page chooses no day by a rule of its own, and it says
    # nothing of what rule Drik Panchang applies.
    assert S1B in text and S5 in text and S9 in text and S9B in text and S4 in text
    assert text.count("rule of its own") == 2 == S5.count("rule of its own") + S9B.count("rule of its own")
    assert text.count("states no rule of its own") == 1 and text.count("by a rule of its own") == 1
    assert text.count("what rule Drik Panchang applies") == 1 == S9B.count("what rule Drik Panchang applies")
    assert text.count("points to") == 2 == S1B.count("points to") + S5.count("points to")
    # The sunrise rule is stated once as a general rule (S7), once applied to the Dashami as a count (S9), and never as
    # "the rule gives Saturday".
    assert text.count("running at sunrise") == 2 == S7.count("running at sunrise") + S9.count("running at sunrise")
    for body in (text, visible, registry):
        assert not re.search(DS_CLASSES["reckoning"][0], body, re.IGNORECASE), body
    # `because` is on the page once, in the shared "no sourced window" clause; the page prints no "noon".
    assert text.lower().count("because") == 1 == S2.lower().count("because")
    assert "noon" not in text.lower() and "noon" not in registry.lower()
    # Navratri's sentences, false for Dussehra 2027, are on no surface (positive control: they ARE what Navratri said).
    for where, body in (("text", text), ("template", visible), ("registry", registry)):
        for retired in _RETIRED:
            assert retired not in body.replace("'", "’"), (where, retired)
        assert _OLD_S4 not in body and _OLD_FAQ1 not in body and "prints the day against" not in body, where
        # The retired S4 attribution: Drik prints Ashwina and Shukla against the DAY, not for the festival.
        assert not re.search(r"drik panchang[^.]{0,40}(?:prints|lists|records)[^.]{0,40}(?:ashwina|shukla)", body, re.IGNORECASE), where
    assert re.search(r"drik panchang[^.]{0,40}prints[^.]{0,40}ashwina", _OLD_S4, re.IGNORECASE)
    assert "prints the day against" in _OLD_S4 and _OLD_FAQ1 in "against Ashwina, Shukla Dashami."
    assert "does not give it" in "why the sunrise rule does not give it" and "Cannot Give It" in "Why the Sunrise Rule Cannot Give It"
    # Survivor controls: S4 and FAQ 1 print neither a month nor a paksha for Drik, and Ashwina is the page's own definition.
    assert "Shukla" not in S4 and "Ashwina" not in S4 and "Ashwina" in S1 and "this page defines it" in _article().faqs[0]["a"]
    # Controls: the check does catch a rule given, and does not catch what the page says.
    assert re.search(DS_CLASSES["reckoning"][0], "so the sunrise rule gives Saturday", re.IGNORECASE)
    assert re.search(DS_CLASSES["reckoning"][0], "the Dashami at Saturday’s sunrise", re.IGNORECASE)
    assert not re.search(DS_CLASSES["reckoning"][0], S1B + " " + S5 + " " + S7B + " " + S9 + " " + S9B, re.IGNORECASE)
    # The corpus lines the page rests on, as printed.
    ref = (_ROOT / "src/astro_ai/knowledge/vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "Look at the sunrise to determine a Tithi." in ref[2378] and "span 2 civil days" in ref[2379]
    assert "changes by exactly 12°" in ref[2111] and "tithis 1–15 are Shukla" in ref[2119]
    # Rao Table 3: the Dasami row is the 10th Shukla tithi (the Shukla column is the first), and it is not the Krishna 10th.
    assert ref[2126].startswith("| Shukla | Krishna | Name") and ref[2137] == "| 10th | 25th | Dasami | Moon |"
    assert "Purnimanta vs amanta" in ref[2405]
    # S6: "tenth tithi of the waxing, Shukla, fortnight" is the Shukla 10th, and Dashami is this page's spelling of Dasami.
    assert S6.startswith("Dashami is the tenth tithi of the waxing, Shukla, fortnight")


def test_ds_only_9_october_and_2027_and_12_degrees_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        # One month name on the page, October, only ever after 9.
        assert set(_MONTHS.findall(body)) == {"October"}, where
        assert all(m == "9" for m in re.findall(r"\b(\d{1,2}) October\b", body)), where
        assert len(re.findall(r"\b9 October\b", body)) == len(re.findall(r"\bOctober\b", body)), where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        assert not re.search(r"\d:\d\d|\b\d{1,2}\.\d{2}\b", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(minutes?|hours?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body), where
    assert set(re.findall(r"\d+", text)) == {"9", "2027", "12"}
    assert set(re.findall(r"\d+", template)) == {"9", "2027", "12"}
    assert set(re.findall(r"\d+", registry)) == {"9", "2027"}
    # S1 and S3 carry the date, one each; "9 October" is nowhere else on the page.
    assert text.count("9 October") == 2 == template.count("9 October")
    assert text.count("October") == 2 and template.count("October") == 2
    assert text.count("2027") == 2 + 1 + 1 == template.count("2027")  # S1 x2, S3, the closing callout
    assert text.count("12 degrees") == 1
    # The weekdays: Saturday, Sunday and Monday, and no other; Monday only in S7B; none ever as a date but the one.
    assert {d for d in _WEEKDAYS if d in text} == {"Saturday", "Sunday", "Monday"}
    assert {d for d in _WEEKDAYS if d in registry} == {"Saturday", "Sunday", "Monday"}
    assert text.count("Monday") == 1 == S7B.count("Monday")
    for body in (text, template):
        assert body.count("Saturday") == sum(s.count("Saturday") for s in SENTENCES) == 4
        assert body.count("Sunday") == sum(s.count("Sunday") for s in SENTENCES) == 5
    assert not re.search(r"(Sunday|Monday)[^.;]{0,25}\d", text.replace("Sunday’s", "Sunday").replace("Monday’s", "Monday"))
    # Controls: the patterns catch what they forbid.
    assert set(re.findall(r"\d+", "9 October 2027 and 10 October")) == {"9", "2027", "10"}
    assert _MONTHS.search("in March") and _MONTHS.search("9 October") and not _MONTHS.search("may differ")
    assert re.search(r"\d:\d\d", "at 09:02") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 9 am", re.IGNORECASE)
    assert re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "the 9th") and re.findall(r"\b(\d{1,2}) October\b", "10 October") == ["10"]


def test_ds_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    # Computed from the pinned sentences, then pinned as literals so a miscount of either shows.
    expected = {"Dussehra": 3, "Drik Panchang": 8, "amanta": 2, "purnimanta": 1, "Ashwina": 2, "Dashami": 8, "Navami": 1,
                "Ekadashi": 1, "Shukla": 2, "rite": 3, "story": 1, "good for": 1, "clock time": 3, "New Delhi": 3,
                "IST": 1, "Saturday": 4, "Sunday": 5}
    for word, n in expected.items():
        assert sum(s.count(word) for s in SENTENCES) + TIP.count(word) == n, word
        assert text.count(word) == n, word
        assert template.count(word) == n, word
    # Navami and Ekadashi are named once each, in S7B, with no date, link or detail; neither is in the registry entry's
    # question text beyond the FAQ that says the same.
    assert text.count("Navami") == 1 == S7B.count("Navami") and text.count("Ekadashi") == 1 == S7B.count("Ekadashi")
    assert "<a" not in re.search(r"<p>A tithi belongs.*?</p>", _template_nocomment(), flags=re.S).group(0)
    # A stray extra mention fails the count rather than hiding.
    assert (text + " Dussehra").count("Dussehra") == 4 != 3
    # S11: both counts named, the one the site follows stated, and the registry carries the same convention in the FAQ.
    assert text.count("this page follows the amanta count") == 1
    assert "purnimanta" in registry and "amanta" in registry
    # No other month name and no school is named.
    for word in ("Kartika", "Bhadrapada", "Chaitra", "Margashirsha", "Adhik", "adhika", "nija", "smarta", "vaishnava", "sect"):
        assert word not in text and word not in registry, word


def test_ds_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        for cls, (rx, _positives) in DS_CLASSES.items():
            found = re.search(rx, body, re.IGNORECASE)
            assert not found, (where, cls, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
        found = DS_BAN.search(body)
        assert not found, (where, found.group(0))
        low = body.lower()
        for name in _NAMES_ABSENT:
            assert name not in low, (where, name)
        # Only October, and only after 9: the other months are caught by the months pattern too.
        assert not _MONTHS.search(body.replace("October", "")), where
    # The Jinja comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    assert "Aparajita" in _template_source() and "Aparajita" not in rendered
    # Positive controls: every class catches every word it exists for.
    for cls, (rx, positives) in DS_CLASSES.items():
        assert positives, cls
        for written in positives:
            assert re.search(rx, written, re.IGNORECASE), (cls, written)
            assert DS_BAN.search(written), (cls, written)
    # Survivor controls: the words the page DOES print trip no class, and each is printed on the page or the entry.
    whole = rendered + " " + registry
    for survivor in _SURVIVORS:
        assert not DS_BAN.search(survivor), survivor
        assert survivor in whole, survivor
    for sentence in SENTENCES + (TIP,):
        assert not DS_BAN.search(sentence), sentence
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "ravine", "festival", "Shukla", "Moon", "Saturday", "Sunday", "Monday", "Navami", "Ekadashi",
                 "civil days", "ephemeris", "what rule Drik Panchang applies", "the sunrise rule points to the day after it",
                 "late on Sunday morning", "Dashami"):
        assert not DS_BAN.search(safe), safe
    # The sentences that look closest to the banned shapes are not caught, and the shapes themselves are.
    assert not DS_BAN.search(S5) and not DS_BAN.search(S9B) and not DS_BAN.search(S1B) and not DS_BAN.search(C_C)
    assert DS_BAN.search("Drik Panchang applies the sunrise rule") and not DS_BAN.search("what rule Drik Panchang applies")


def test_ds_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    assert a.title == "Dussehra 2027: Date, and Why the Sunrise Rule Points to the Next Day"
    assert a.seo_title == "Dussehra 2027: Date, 9 October"
    assert a.seo_description == ("Dussehra 2027 is on Saturday, 9 October (Drik Panchang, New Delhi), the Dashami of Ashwina. "
                                 "How the date is reckoned, and why sunrise points to Sunday.")
    assert a.summary == ("Dussehra 2027 is on Saturday, 9 October 2027 (Drik Panchang, New Delhi), the Dashami of "
                         "Ashwina's bright fortnight. This page states the date, how it is reckoned, and why the sunrise "
                         "rule points to the day after it, with no clock time and no window for any rite.")
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    # The last two are inbound edges to pages Google has not indexed (#1636), appended as related cards only.
    assert a.related == ("navratri-2027", "diwali-2027", "vivah-muhurat-2027", "onam-2027",
                         "sharad-purnima-2027", "karva-chauth-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # Appended after Navratri 2027 (the registry order the festivals card depends on); Sarva Pitru Amavasya 2027 is now the
    # LAST article, then Pitru Paksha 2027, Anant Chaturdashi 2027, Rishi Panchami 2027, Hartalika Teej 2027 and Onam 2027,
    # and this one the one before those. Nothing else in the registry starts with this slug's stem.
    assert [x.slug for x in ARTICLES if x.slug.startswith("dussehra")] == [SLUG]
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
    assert ARTICLES[-13].slug == "onam-2027" and ARTICLES[-14] is a
    assert ARTICLES[-15].slug == "navratri-2027"
    assert len(ARTICLES) == 115
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence.
    row = next(f for f in FESTIVALS if f.slug == "dussehra")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    assert n_sentences >= 8
    for word in ("ravana", "rama", "effig", "shami", "aparajita", "ayudha", "abujha", "mahishasura", "durga",
                 "apta", "griha", "letters"):
        assert not re.search(rf"\b{word}", page), word
    # The registry's observance_window "aparahna" is an unsourced term (#1764): it is data here, never printed or repeated.
    assert row.observance_window == "aparahna" and "observance_window" not in page and "aparahna" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert not getattr(a, "llm_summary", "")
    # Controls: a copied registry sentence would be caught by the comparison above.
    first = " ".join(re.split(r"(?<=[.;—।])\s+", row.significance)[0].lower().split())
    assert first and first in (first + " " + page)


def test_ds_faqs_state_the_date_the_sunday_answer_and_what_the_page_does_not_give_and_json_ld_carries_them(client):
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES

    a = _article()
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert q1["q"] == "When is Dussehra in 2027?"
    assert q2["q"] == "Which day is Dussehra in 2027, Saturday or Sunday?"
    assert q3["q"] == "What does this page not give?"
    row = next(f for f in FESTIVALS if f.slug == "dussehra")
    # 1: the date, the Drik source, the rule as the registry carries it, and the same-day-under-both-counts sentence.
    assert f"Dussehra 2027 is on {_day(_ds())}, as listed by Drik Panchang for New Delhi" in q1["a"]
    assert ("as listed by Drik Panchang for New Delhi, which prints the Dashami as running into Sunday morning. "
            "As this page defines it, Dussehra is on the Dashami of the waxing fortnight of Ashwina.") in q1["a"]
    assert row.rule == "Ashwina Shukla Dashami" and _OLD_FAQ1 not in q1["a"] and "Shukla" not in q1["a"]
    assert ("This site's calendar follows the amanta count; on this site's reading of the two month-end conventions, the waxing fortnight carries the same month name under the "
            "purnimanta count, so the day is the same under both.") in q1["a"]
    # 2: Drik's date, the window words, the sunrise tithis, exactly one sunrise, no rule claimed, Drik's rule not asserted.
    start, end = _ds_bounds()
    sw, ew = _window_words(start, end)
    assert q2["a"].startswith("Saturday is the date Drik Panchang gives.")
    assert f"the Dashami begins on {sw}, and ends {ew} (computed here, not taken from Drik Panchang)" in q2["a"]
    assert ("so exactly one sunrise falls within it, Sunday's: the tithi at Saturday's sunrise is Navami, at Sunday's it is "
            "Dashami, and at Monday's it is Ekadashi.") in q2["a"]
    assert ("Counting the tithi that is running at sunrise gives the Dashami to Sunday, and this page does not choose "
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
        assert "2026" not in both and "2028" not in both
        assert not DS_BAN.search(both), (f["q"], DS_BAN.search(both).group(0))
        assert set(re.findall(r"\d+", both)) <= {"2027", "9"}, f["q"]
    # Textually distinct from every other article's FAQ answers, and from each other.
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not ({f["a"] for f in a.faqs} & others)
    assert len({f["a"] for f in a.faqs}) == len(a.faqs)
    # Controls: the distinctness test would catch a copied answer (Navratri's FAQ 3 is the nearest neighbour).
    nav = next(x for x in ARTICLES if x.slug == "navratri-2027")
    assert nav.faqs[2]["a"] not in {f["a"] for f in a.faqs}
    assert ({nav.faqs[2]["a"]} & others) and not ({nav.faqs[2]["a"]} & {f["a"] for f in a.faqs})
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


def test_ds_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Dussehra 2027" in r.text
    # Control: the patch is live (a patched storage call raises), so a page that called it would have failed.
    import pytest

    with pytest.raises(AssertionError):
        storage.get("x")


def test_ds_the_page_links_exactly_the_hub_and_the_panchang_and_never_ganga_dussehra(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 0
    # The links are the festivals page twice (S3, the closing callout) and the Panchang once (the tip).
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 1
    assert 'href="/learn/' not in _template_nocomment()
    low = html.lower()
    for word in ("vivah", "muhurat", "remed", "saturn", "jupiter", "manglik", "griha", "wedding", "ganesh", "diwali",
                 "navratri", "gochar", "ganga"):
        assert word not in low, word
    # The other Dussehra page does not link here, and this one does not link it: the two are different festivals.
    ganga = client.get("/learn/ganga-dussehra-2027/")
    assert ganga.status_code == 200 and f"/learn/{SLUG}/" not in _article_element(ganga.text)
    assert "ganga-dussehra" not in _article().related and "ganga" not in " ".join(_article().related)


def test_ds_navratri_links_here_and_the_edge_reaches_the_sitemap_index_and_the_festivals_card(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for
    from astro_ai.learn_registry import get_article
    from astro_ai.routes import festivals as festivals_route

    nav = get_article("navratri-2027")
    assert SLUG in nav.related and nav.related[-1] == SLUG
    # The inbound edge is a related card on Navratri's page: a crawlable link, once, with no edit to Navratri's template.
    host = client.get("/learn/navratri-2027/")
    assert host.status_code == 200 and host.text.count(f'href="/learn/{SLUG}/"') == 1
    assert f'href="/learn/{SLUG}/"' not in (_TEMPLATES / "navratri-2027.html").read_text(encoding="utf-8")
    assert (_TEMPLATES / "navratri-2027.html").read_text(encoding="utf-8").startswith("{# lastmod: 2026-12-26 #}")
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text
    # Controls: no other 2027 festival page was edited to link here, and Ganga Dussehra's own link is unaffected.
    for other in ("diwali-2027", "ganesh-chaturthi-2027", "pongal-2027", "ganga-dussehra-2027"):
        assert f'href="/learn/{SLUG}/"' not in (_TEMPLATES / f"{other}.html").read_text(encoding="utf-8"), other
    # The festivals card: `learn_article_for` matches by slug prefix, so this page is Dussehra's and Ganga Dussehra's own
    # row still finds its own page.
    row = next(f for f in FESTIVALS if f.slug == "dussehra")
    ganga = next(f for f in FESTIVALS if f.slug == "ganga-dussehra")
    assert learn_article_for(row).slug == SLUG and learn_article_for(ganga).slug == "ganga-dussehra-2027"
    # /festivals cuts its cards to six months ahead, so the card for 9 October 2027 is on the page from April 2027:
    # `today` is pinned, so the test does not depend on the date it runs.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 4, 15))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text and "2027-10-09" in r.text
    # A SHADOW, recorded and pinned: `learn_article_for` matches by slug prefix only, so once 2027's Dussehra has passed
    # the card carries the 2028 date (27 September 2028) and still links THIS page, which carries 2027 only. A change to
    # the shadow is a red test, not a silent one.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 4, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2028-09-27" in r.text and "2027-10-09" not in r.text
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert f"/learn/{SLUG}/" not in r.text
    # Control: the page itself prints neither of the other years' dates.
    page = _html.unescape(_squash(_article_element(_page(client))))
    assert "2026" not in page and "2028" not in page and "20 October" not in page and "27 September" not in page


def test_ds_the_hero_is_two_gold_ticks_and_one_dark_bar_that_begins_between_them_and_ends_past_the_second(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert 'id="title-ds27"' in svg and 'id="desc-ds27"' in svg and 'aria-labelledby="title-ds27 desc-ds27"' in svg
    assert "<text" not in svg and "<image" not in svg and "<circle" not in svg and "<ellipse" not in svg
    # The header comment says what the picture is NOT.
    header = re.search(r"<!--(.*?)-->", svg, flags=re.S).group(1)
    assert "states no date, time or verdict" in " ".join(header.split())
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("flame", "lamp", "diya", "pot", "face", "figure", "effigy", "bow", "arrow", "goddess", "deity", "text",
                 "image", "circle", "moon", "sun", "leaf", "grain", "wave"):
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


def test_ds_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # The page asserts no rule of its own for the festival because knowledge/*.md has none: a zero for the TERMS, not the
    # concept, and data/ was absent, so this is against knowledge/*.md only. When a source lands this turns red and the
    # page's claim that it states no rule of its own is to be revisited, not edited around.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted((_ROOT / "src" / "astro_ai" / "knowledge").glob("*.md"))]
    assert len(texts) >= 5
    for term in ("dussehra", "dasara", "dashera", "ashwina", "aparajita", "ayudha", "ramlila", "visarjan", "aparahna",
                 "navratri", "navaratri", "mahalaya", "mahishasura", "vidyarambham"):
        assert not any(term in t for t in texts), term
    # Vijayadashami is named ONCE, and that line records that the tithi's character is NOT in the books: a flag of
    # absence, not a source (vedic_reference.md, "Still with no counterpart in any of the four").
    hits = [(i, ln) for t in texts for i, ln in enumerate(t.splitlines()) if "vijayadashami" in ln]
    assert len(hits) == 1
    ref = (_ROOT / "src/astro_ai/knowledge/vedic_reference.md").read_text(encoding="utf-8").lower().splitlines()
    assert "still with no counterpart in any of the four" in " ".join(ref[hits[0][0] - 6: hits[0][0]])
    # Control: the scan does find a term that IS there.
    assert any("tithi" in t for t in texts) and any("amanta" in t for t in texts) and any("dasami" in t for t in texts)
