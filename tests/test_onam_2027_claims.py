"""#1749 (slice 22): /learn/onam-2027/ states one date and one source (Sunday, 12 September 2027, Drik Panchang, New
Delhi), the rule as Drik prints it ("Sun in Simha & Shravana Nakshatra"), how the nakshatra and the Simha stay are
reckoned, this site's own Shravana window in words, and nothing else. It chooses no day by a rule of its own, says nothing
of Kerala's own method, and prints no Monday-sunrise claim.

The date is NOT retyped here: Onam is read from `festival_registry` (Drik Panchang, New Delhi, read in raw HTML by the
astro-auditor on 2026-12-20 and re-fetched by the backend-engineer the same day, curl into an empty temp directory, parsed
with `python3 -I`) and cross-checked against `tests/festival_dates_expected.json`. The weekday is computed. Drik's month
page prints "Onam September 12, 2027, Sunday  Sun in Simha & Shravana Nakshatra" and "Simha Sankranti August 17, 2027";
its 12/09 day page prints "Onam on September 12th (Sunday)" and "Nakshatra Shravana upto 06:04 AM, Sep 13"; its 13/09
day page prints no Onam. Drik's festival page returned 404 from the runner, so no Drik window and no rite was read.

The Shravana instants are this site's own function (`chart._sid_calc_ut`, Moon, Lahiri, index 21 = 280 deg to 293 deg
20'), bisected to under a second: Sun 2027-09-12 02:58:59 IST to Mon 2027-09-13 06:05:08 IST. The Sun is in Simha from Tue
2027-08-17 14:13:46 to Fri 2027-09-17 14:10:34 IST (`sankranti.sankranti_instant`). New Delhi sunrise Sun 06:04:13, Mon
06:04:42: Monday at Delhi is a 26 s KNIFE-EDGE (the window outlasts the sunrise by 26 s here, while Drik prints the end as
06:04, a minute before its sunrise), so this file NEVER asserts "Shravana at Delhi's Monday sunrise", the page prints no
Monday-sunrise sentence, and the words "early on Monday morning" are pinned as inequalities only. The Kerala Monday
sunrises (Dhanishta, a 7 minute margin) are DATA here; no sentence prints them. Drik's start and end run 0-1 minute
earlier than the site's, so "another almanac may differ by a few minutes" holds.

Corpus (src/astro_ai/knowledge): vedic_reference.md L1626-1627 (27 divisions of 13 deg 20 min), L1690 (the Shravana
row, "Cap 10deg00'-23deg20'"), L2099-2102 (the sidereal Lahiri convention); rashis.md L84 ("Leo (Simha) | Sun"). Onam,
Thiruvonam, Chingam, Malayalam, Kollam, Mahabali, Pookalam, Sadya and Atham have 0 hits in the 11 knowledge/*.md files
(data/ was absent on the audit runner and on this one, so every absence is against knowledge/*.md only), so the page gives
the date as Drik Panchang's and claims no rule of its own for it. The sunrise rule in the corpus (L2376-2384) is a TITHI
rule; Onam is not a tithi festival and the page claims no sunrise rule for it. The ban list below is the plan's OMIT list,
class by class, each class with a positive control and each word the page DOES print with a survivor control.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "onam-2027"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_KNOWLEDGE = _ROOT / "src" / "astro_ai" / "knowledge"
_EXPECTED = Path(__file__).resolve().parent / "festival_dates_expected.json"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_TVM = (8.5241, 76.9366)  # Thiruvananthapuram
_KOCHI = (9.9312, 76.2673)
_SHRAVANA = 21  # 0-based Moon nakshatra index; chart.NAKSHATRAS[21] is asserted below

# The page's sentences, verbatim (typographic apostrophes and quotes, as the page renders them; inline tags removed).
S1 = "Onam 2027 is on Sunday, 12 September 2027 (Drik Panchang, New Delhi), the day of Shravana nakshatra with the Sun in Simha."
S1B = "This page gives the date and how it is reckoned."
S2 = "It gives no clock time and no time window for any rite, because this site has no sourced window to give."
TIP = ("A nakshatra starts and ends at a clock time, and sunrise moves a little from city to city. Open the Panchang and "
       "use its Change city box to see sunrise and sunset for your city and any date you choose.")
S3 = "Onam is on Sunday, 12 September 2027 (Drik Panchang, New Delhi), in IST."
S3B = "That is the date this site’s festival calendar and its festivals page carry."
S4 = ("Drik Panchang lists Onam on this day, with the rule printed as “Sun in Simha & Shravana Nakshatra”, and this page "
      "follows that rule.")
S5 = "This page names no hour of the day at which the nakshatra must be running, and chooses the day by no rule of its own."
S6A = "Onam is not kept by a tithi."
S6B = "It falls on the day the Moon is in the nakshatra Shravana while the Sun is in the sign Simha."
S7 = "A nakshatra is one of 27 equal divisions of the zodiac, each 13 degrees 20 minutes wide."
S7A = "Shravana is the 22nd, from 10 degrees to 23 degrees 20 minutes of Capricorn."
S7B = "Simha is the sidereal Leo, and this page uses the sidereal (Lahiri) zodiac."
S8 = "The Sun is in Simha from mid-August to mid-September, and Shravana falls inside that stay once, in the days around Onam."
S9 = ("This site’s ephemeris reads Shravana as beginning in the small hours of Sunday morning and ending early on Monday "
      "morning.")
S9B = "These times are computed here, not taken from Drik Panchang; another almanac may differ by a few minutes."
S10 = ("On this site’s ephemeris Shravana is running at sunrise, at midday and at sunset on Sunday, at New Delhi and also "
       "at Thiruvananthapuram and Kochi.")
S11 = ("Kerala’s own almanacs may reckon the Sun’s entry into Simha and the end of a nakshatra slightly differently, and "
       "this page has not checked them; the date here is Drik Panchang’s for New Delhi.")
C_A = "It does not give a clock time or a time window for any rite, and it does not say what the day is good for."
C_B = "It tells no story of the day and describes no custom of it."
C_C = "It does not say which hours of the day suit any rite."
C_D = ("This site has no sourced statement of any of these, and a time that differs by city is better read from a "
       "local panchang than from a general page.")
C_E = "The date is Drik Panchang’s for New Delhi."
C_F = "The Shravana times are this site’s own computation, given in words, and the page carries 2027 only."
C_G = "For the other dates this site tracks, see the festivals page."
CLOSE = " ".join((C_A, C_B, C_C, C_D, C_E, C_F, C_G))
# The paragraphs of the <article>, in order: nothing else is a <p>. Each is the WHOLE text of its own paragraph.
PARAS = [
    " ".join((S1, S1B)), S2, TIP, " ".join((S3, S3B)), S4, S5, " ".join((S6A, S6B)), " ".join((S7, S7A, S7B)), S8,
    " ".join((S9, S9B)), S10, S11, CLOSE,
]
HEADINGS = ["The date, and where it comes from", "How the date is reckoned"]
SENTENCES = (S1, S1B, S2, S3, S3B, S4, S5, S6A, S6B, S7, S7A, S7B, S8, S9, S9B, S10, S11,
             C_A, C_B, C_C, C_D, C_E, C_F, C_G)

_MONTHS = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# The plan's OMIT list, class by class. Written fresh for this page; never loosened. Each class: (regex, positive
# controls it must catch). Words the page DOES print are in _SURVIVORS and must trip none of them.
ON_CLASSES = {
    # every rite, story, food and piece of lore (all absent from knowledge/*.md)
    "lore": (
        r"mahabali|maveli|vamana|\basura|netherworld|pookalam|\bsadya|onasadya|payasam|onakkodi|vallamkali|pulikali"
        r"|thiruvathira|\bkali\b|athachamayam|procession|\bboat|banana|\bclay|\batham|\bhasta|\bten\b|ten.day|\bnine\b"
        r"|\bking\b|\bdemon|\blegend|\bmyth|\bpuja\b|\bpooja|\bworship|\bfeast|\bflower|\bcarpet|\bdance|\bsongs?\b"
        r"|\bharvest|\bgoddess|\bdeity|\bvishnu|\bepic|\bfast\b|\bvrat|\bhomecoming|\btemple|thrikkakara|\bpayasa"
        r"|\bchildren|\bclothes|\bgifts?\b|\bwedding|\bgriha|\bjourney|\bbusiness|\bvehicle",
        ("Mahabali", "Maveli", "Vamana", "the asura king", "the netherworld", "a pookalam", "the sadya", "onasadya",
         "payasam", "onakkodi", "Vallamkali", "Pulikali", "Thiruvathira kali", "Athachamayam", "a procession",
         "boat races", "a banana leaf", "clay figures", "Atham", "Hasta", "ten days", "the ten-day festival",
         "nine days", "a king", "a demon", "a legend", "a myth", "a puja", "Pooja", "worship", "a feast", "flowers",
         "a carpet of flowers", "a dance", "a song", "a harvest festival", "the goddess", "a deity", "Vishnu",
         "the epic", "a fast", "the vrat", "a homecoming", "a temple", "Thrikkakara", "children", "new clothes",
         "gifts", "a wedding", "griha pravesh", "a journey", "a business", "vehicles"),
    ),
    # names, regional variants and sociology
    "names": (
        r"chingam|thiruvonam|malayalam|kollam|kollavarsham|tamil|karnataka|\bregional|communit|religious|ganesh"
        r"|visarjan|jayanti|bhuvaneshvari|kalki|parsva|\bekadashi|dwadashi|trayodashi|dhanishta|dhanista|uttara|purva"
        r"|ashadha|\bhindu|\bnavratri|\bdussehra|\bdiwali|\bkerala(?!’s own almanacs)|\bkerala’s own(?! almanacs)",
        ("Chingam", "Thiruvonam", "Malayalam", "Kollam", "Kollavarsham", "Tamil Nadu", "Karnataka", "regional variants",
         "all communities", "more than a religious festival", "Ganesh Visarjan", "Vamana Jayanti", "Bhuvaneshvari Jayanti",
         "Kalki Dwadashi", "Parsva Ekadashi", "Dhanishta", "Uttara Ashadha", "Purva Ashadha", "Hindu", "Navratri",
         "Dussehra", "Diwali", "Kerala’s harvest festival", "Kerala festival", "in Kerala", "Kerala’s own custom"),
    ),
    # dates, hours and windows beyond the one date and the words for the window
    "dates_times": (
        r"\bmuhurat|muhurta|\bmuhurt|abhijit|chaughadiya|\blagna|pradosh|rahu|\bkaal\b|\bdawn\b|\b\d{1,2}[:.]\d{2}\b"
        r"|\b\d{1,2}\s?(?:am|pm)\b|\bnoon\b|midnight|forenoon|afternoon|evening|\bnights?\b|\ban hour|half an hour"
        r"|\b\d+\s*(?:hours?|seconds?)\b|\b\d{4}-\d{2}-\d{2}\b|\b(?!22nd\b)\d{1,2}(?:st|nd|rd|th)\b"
        r"|\boct(?:ober)?\b|\bnov(?:ember)?\b|\bsept?\b|\bjan(?:uary)?\b|\bfebruary\b|\bmarch\b|\bapril\b|\bjune\b"
        r"|\bjuly\b|(?<!mid-)\baugust\b|\bdecember\b|\bmay \d|\b(?!12\b)\d{1,2}\s+september|\bseptember\s+(?!2027\b)\d"
        r"|autumn|winter|spring|monsoon|\bsharad|auspicious|best time|good time|lucky|favourable|\bshubh(?!\s*bhagya)",
        ("a muhurat", "muhurta", "Abhijit", "chaughadiya", "the lagna", "pradosh", "Rahu", "kaal", "at dawn",
         "at 06:04", "ends at 06.05", "at 9 am", "at 2 pm", "at noon", "at midnight", "forenoon", "in the afternoon",
         "in the evening", "ten nights", "about an hour", "half an hour", "27 hours", "30 seconds", "2027-09-12",
         "13th", "12th", "Sep 13", "Sept 13", "13 September", "11 September", "September 12", "17 August", "17 September",
         "August 17", "October", "March", "in autumn", "winter", "spring", "monsoon", "Sharad", "auspicious",
         "best time", "good time", "lucky", "favourable", "shubh"),
    ),
    # reckoning claims the page must not make: a sunrise rule for a nakshatra, a rule for Drik or Kerala, Monday excluded,
    # only Sunday, any generality across years
    "reckoning": (
        r"sunrise rule|\bthe rule is\b|the rule says|(?<!rule )drik panchang (?:uses|applies|follows|takes|counts|reckons|goes)"
        r"|drik (?:uses|applies|follows|takes|counts|reckons)|\bkerala (?:uses|follows|counts|reckons|takes|applies)"
        r"|\bkerala’s (?:rule|method|reckoning|calendar) is|\bonly (?:on )?sunday|only sunday has|\bexcluded\b|ruled out"
        r"|not onam|does not have shravana|monday is (?:not|excluded)|shravana at (?:monday|the monday)|at monday’s sunrise"
        r"|\bkshaya|vriddhi|viddha|\budaya|every year|each year|\balways\b|\bannual|\busually\b|\bnormally\b|\bgenerally\b"
        r"|2026|2028|\bin 2026|\bin 2028|\bhas already occurred|\balready occurred|(?:should|must|best to) keep"
        r"|\bshould be (?:kept|observed)|\bobserve on|by sunrise\b|\bat sunrise on monday|the day after the date",
        ("the sunrise rule gives Sunday", "the sunrise rule", "the rule is", "the rule says", "Drik Panchang applies the "
         "rule", "Drik Panchang uses the udaya nakshatra", "Drik follows a rule", "Drik uses sunrise", "Kerala uses sunrise",
         "Kerala follows the Malayalam calendar", "Kerala counts the day at sunrise", "Kerala’s method is different",
         "only Sunday has Shravana", "only on Sunday", "Monday is excluded", "Monday is not Onam", "ruled out",
         "not Onam", "does not have Shravana", "Shravana at Monday’s sunrise", "at Monday’s sunrise", "kshaya",
         "vriddhi", "viddha", "udaya", "every year", "each year", "always", "annual", "usually", "normally",
         "generally", "in 2026", "in 2028", "2026", "2028", "the nakshatra has already occurred", "you should keep Sunday",
         "observe on Sunday", "it should be observed", "by sunrise", "at sunrise on Monday", "the day after the date"),
    ),
}
ON_BAN = re.compile("|".join(f"(?:{rx})" for rx, _ in ON_CLASSES.values()), re.IGNORECASE)
# Words the page DOES print: not caught by any class, and each printed (page or registry entry).
_SURVIVORS = (
    "Onam", "Shravana", "Simha", "Drik Panchang", "Sun in Simha & Shravana Nakshatra", "nakshatra", "sidereal", "Lahiri",
    "Capricorn", "27 equal divisions", "13 degrees 20 minutes", "22nd", "mid-August", "mid-September", "small hours",
    "early on Monday morning", "midday", "sunrise", "sunset", "Thiruvananthapuram", "Kochi", "New Delhi",
    "Kerala’s own almanacs", "rule of its own", "festival", "calendar", "panchang", "Change city", "clock time",
    "good for", "story", "custom", "ephemeris", "IST", "tithi", "Sunday", "Monday", "12 September 2027", "Moon",
    "which hours of the day suit any rite", "a few minutes", "sidereal Leo", "this page follows that rule",
)
# Names the page must not carry in any form (lower-case substrings of the rendered page, the template's visible text and
# the registry entry).
_NAMES_ABSENT = ("chingam", "thiruvonam", "malayalam", "kollam", "mahabali", "maveli", "vamana", "pookalam", "sadya",
                 "payasam", "onakkodi", "vallamkali", "pulikali", "thiruvathira", "atham", "hasta", "dhanishta",
                 "muhurat", "muhurta", "abhijit", "communities", "religious", "harvest", "netherworld", "banana")
# What the page must never say about Monday: any sentence with Monday AND one of these (each caught, with a positive
# control; the one Monday sentence the page prints, S9, survives).
_MONDAY_BAN = re.compile(r"sunrise|excluded|not onam|ruled out|does not have shravana|knife|margin|seconds?\b|minutes? "
                         r"(?:before|after)|is over|has ended|already ended|ends before", re.IGNORECASE)


def _on_iso() -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == "onam").dates[2027]


def _on() -> date:
    return date.fromisoformat(_on_iso())


def _day(d: date) -> str:
    """'Sunday, 12 September 2027' from a date, with no zero-padded day."""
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
    """The Moon's 0-based nakshatra index at an instant (the site's own sidereal, Lahiri frame)."""
    import swisseph as swe

    from astro_ai import chart

    return int(chart._sid_calc_ut(chart.julian_day_utc(t), swe.MOON)[0][0] / (360 / 27))


def _sun_rashi(t: datetime) -> int:
    import swisseph as swe

    from astro_ai import chart

    return int(chart._sid_calc_ut(chart.julian_day_utc(t), swe.SUN)[0][0] // 30)


def _midnight(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, tzinfo=_IST)


def _noon(d: date) -> datetime:
    return datetime(d.year, d.month, d.day, 12, tzinfo=_IST)


def _sun(day: date, where=_DELHI) -> tuple[datetime, datetime]:
    from astro_ai import chart

    return chart._sunrise_sunset(day, *where, _IST)


def _bisect(inside: datetime, outside: datetime, index: int) -> datetime:
    """The instant, to under a second, where nakshatra `index` stops (outside later) or starts (outside earlier)."""
    lo, hi = inside, outside
    while abs((hi - lo).total_seconds()) > 1:
        mid = lo + (hi - lo) / 2
        lo, hi = (mid, hi) if _idx(mid) == index else (lo, mid)
    return hi if outside > inside else lo


def _bounds(inside: datetime, index: int) -> tuple[datetime, datetime]:
    """(start, end) of the nakshatra `index` window that holds `inside`, in IST, bisected on the Moon's longitude. The
    brackets are found by stepping out an hour at a time (a nakshatra window is under 35 h), never typed."""
    assert _idx(inside) == index
    before, after = inside, inside
    for _ in range(40):
        before -= timedelta(hours=1)
        if _idx(before) != index:
            break
    for _ in range(40):
        after += timedelta(hours=1)
        if _idx(after) != index:
            break
    assert _idx(before) != index and _idx(after) != index
    return _bisect(inside, before, index), _bisect(inside, after, index)


def _on_bounds() -> tuple[datetime, datetime]:
    """The 2027 Shravana window that holds the Drik date's own noon (Sunday noon is already in it)."""
    return _bounds(_noon(_on()), _SHRAVANA)


def _gate():
    import importlib.util
    import sys

    spec = importlib.util.spec_from_file_location(
        "verify_learn_article_dates_on", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_on"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_on_registry_row_weekday_and_ephemeris_agree():
    from astro_ai import chart, sankranti
    from astro_ai.festival_registry import FESTIVALS

    assert chart.NAKSHATRAS[_SHRAVANA] == "Shravana"
    row = next(f for f in FESTIVALS if f.slug == "onam")
    assert _on_iso() == "2027-09-12" and row.rule == "Thiruvonam nakshatra with the Sun in Simha (Chingam, Malayalam solar month)"
    expected = json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["onam"]
    assert expected["dates"]["2027"] == _on_iso() and expected["tithi_based"] is False
    on = _on()
    assert _day(on) == "Sunday, 12 September 2027"
    # The page's own words follow the registry date and weekday, so a moved registry date turns this red.
    assert S1.startswith(f"Onam 2027 is on {_day(on)} (Drik Panchang, New Delhi)")
    assert S3.startswith(f"Onam is on {_day(on)} (Drik Panchang, New Delhi)")
    assert S4.count("Sun in Simha & Shravana Nakshatra") == 1
    # On the registry day the Moon is in Shravana and the Sun in Simha (rashi index 4), at the window's both ends.
    start, end = _on_bounds()
    assert _sun_rashi(start) == 4 and _sun_rashi(end) == 4
    simha, kanya = sankranti.sankranti_instant(2027, "Simha"), sankranti.sankranti_instant(2027, "Kanya")
    assert simha is not None and kanya is not None and simha < start < end < kanya
    # Controls, as DATA and never printed (the page prints no other year): on the neighbouring registry rows the Moon is
    # in Shravana at Delhi's sunrise on the registry day and the Sun is in Simha.
    assert [date.fromisoformat(row.dates[y]).strftime("%A") for y in (2026, 2028)] == ["Wednesday", "Friday"]
    for y in (2026, 2028):
        d = date.fromisoformat(row.dates[y])
        sr = _sun(d)[0]
        assert _idx(sr) == _SHRAVANA and _sun_rashi(sr) == 4, y
    # Drik-aligned: the EARLIER Shravana window in August 2027 has the Sun still in Karka (index 3), so it is not Onam.
    # That is the clause "while the Sun is in Simha" at work (Drik prints the 16 August day page "Shravana upto 11:34 PM").
    a_start, a_end = _bounds(_noon(date(2027, 8, 16)), _SHRAVANA)
    assert a_end < simha and _sun_rashi(a_start) == 3 and _sun_rashi(a_end) == 3
    # Control: a Moon that is not in Shravana is detected as such.
    assert _idx(_sun(on - timedelta(days=2))[0]) != _SHRAVANA


def test_on_shravana_window_words_are_the_ephemeris_and_move_when_the_numbers_move():
    on = _on()
    sun, mon = on, on + timedelta(days=1)
    start, end = _on_bounds()
    # "In the small hours of Sunday morning": after 01:00 and before 04:00 on Sunday, and before Sunday's sunrise at all
    # three cities named on the page.
    assert _midnight(sun) + timedelta(hours=1) < start < _midnight(sun) + timedelta(hours=4)
    for where in (_DELHI, _TVM, _KOCHI):
        assert start < _sun(sun, where)[0]
    # "Early on Monday morning": after 04:00 and before 08:00 on Monday. NEVER compared with Monday's sunrise at Delhi (a
    # 26 s knife-edge, not stable under a sunrise-algorithm change).
    assert _midnight(mon) + timedelta(hours=4) < end < _midnight(mon) + timedelta(hours=8)
    # The same ephemeris, to the second (the ONE place exact instants are pinned): Sun 02:58:59 -> Mon 06:05:08 IST.
    assert abs((start - datetime(2027, 9, 12, 2, 58, 59, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 9, 13, 6, 5, 8, tzinfo=_IST)).total_seconds()) <= 2
    assert _idx(start - timedelta(seconds=2)) == _SHRAVANA - 1 and _idx(start + timedelta(seconds=2)) == _SHRAVANA
    assert _idx(end - timedelta(seconds=2)) == _SHRAVANA and _idx(end + timedelta(seconds=2)) == _SHRAVANA + 1
    assert timedelta(hours=27) < end - start < timedelta(hours=28)
    # S10: Shravana runs at sunrise, midday and sunset on Sunday at Delhi, Thiruvananthapuram and Kochi (computed here).
    for where in (_DELHI, _TVM, _KOCHI):
        sr, ss = _sun(sun, where)
        assert [_idx(t) for t in (sr, sr + (ss - sr) / 2, ss)] == [_SHRAVANA] * 3, where
        # The previous sunrise is Purva Ashadha's: the window did not hold on Saturday (the test is not vacuous).
        assert _idx(_sun(sun - timedelta(days=1), where)[0]) != _SHRAVANA, where
    # DATA only (no sentence prints it): the Kerala Monday sunrises are already Dhanishta (index 22), by about 7 minutes.
    for where in (_TVM, _KOCHI):
        assert _idx(_sun(mon, where)[0]) == _SHRAVANA + 1, where
        assert timedelta(minutes=5) < _sun(mon, where)[0] - end < timedelta(minutes=10), where
    # S9B's "computed here ... differ by a few minutes": Drik's printed times (02:58 AM on Sep 12 via the 11/09 day page,
    # and 06:04 AM on Sep 13) are earlier than the site's by under two minutes.
    assert timedelta(0) <= start - datetime(2027, 9, 12, 2, 58, tzinfo=_IST) < timedelta(minutes=2)
    assert timedelta(0) < end - datetime(2027, 9, 13, 6, 4, tzinfo=_IST) < timedelta(minutes=2)
    # Controls: moving a boundary moves the words, so the inequalities above would go red.
    assert not (_midnight(sun) + timedelta(hours=1) < start - timedelta(hours=3))  # before 01:00: not "small hours"
    assert not (start + timedelta(hours=2) < _midnight(sun) + timedelta(hours=4))  # after 04:00: not "small hours"
    assert not (start + timedelta(hours=4) < _sun(sun)[0])  # after Sunday's sunrise
    assert not (_midnight(mon) + timedelta(hours=4) < end - timedelta(hours=3))  # before 04:00: not "early on Monday"
    assert not (end + timedelta(hours=3) < _midnight(mon) + timedelta(hours=8))  # after 08:00: not "early"


def test_on_sun_in_simha_month_words():
    from astro_ai import sankranti

    simha, kanya = sankranti.sankranti_instant(2027, "Simha"), sankranti.sankranti_instant(2027, "Kanya")
    # `sankranti_instant` returns None outside its supported years: assert it is not None so this cannot pass vacuously.
    assert simha is not None and kanya is not None
    # S8's "from mid-August to mid-September".
    assert (simha.month, kanya.month) == (8, 9) and 10 <= simha.day <= 20 and 10 <= kanya.day <= 20
    start, end = _on_bounds()
    assert simha < start and end < kanya

    def windows_starting(a: datetime, b: datetime) -> int:
        n, t, prev = 0, a, _idx(a)
        while t < b:
            t += timedelta(hours=1)
            cur = _idx(t)
            n += int(cur == _SHRAVANA and prev != _SHRAVANA)
            prev = cur
        return n

    # "Shravana falls inside that stay once": exactly one window STARTS inside the Simha stay (and none is already running
    # at its first instant).
    assert _idx(simha) != _SHRAVANA and windows_starting(simha, kanya) == 1
    # Control: the counter is not vacuous: over August to October three windows start (15 August, Onam's, 9 October).
    assert windows_starting(_midnight(date(2027, 8, 1)), _midnight(date(2027, 10, 20))) == 3
    assert windows_starting(_midnight(date(2027, 8, 1)), simha) == 1


def test_on_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these(client):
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
    order = [text.index(s) for s in (S1, S2, TIP, S3, S4, S5, S6A, S7, S8, S9, S10, S11, C_A)]
    assert order == sorted(order)
    # S1 and S3 are each on ONE physical line (the date gate attributes a date by its source line) and name Drik Panchang.
    lines = [ln for ln in _template_nocomment().splitlines() if "September" in ln]
    assert len(lines) == 3, lines  # S1, S3, and S8's "mid-September"
    assert lines[0].strip() == ('<p>Onam 2027 is on <strong>Sunday, 12 September 2027 (Drik Panchang, New Delhi)</strong>, '
                                'the day of Shravana nakshatra with the Sun in Simha. This page gives the date and how it '
                                'is reckoned.</p>')
    assert lines[1].strip() == ('<p>Onam is on <strong>Sunday, 12 September 2027 (Drik Panchang, New Delhi)</strong>, '
                                'in IST. That is the date this site&rsquo;s festival calendar and its <a href="/festivals">'
                                'festivals page</a> carry.</p>')
    assert "12 September" not in lines[2] and "mid-September" in lines[2]
    # The date gate reads the page as strict, and Drik's date is the registry's.
    assert _gate().is_strict(Path(f"{SLUG}.html"))
    assert _template_source().startswith("{# lastmod: 2026-12-20 #}")
    # The auditor's source stamp sits next to the date, as a Jinja comment that never renders.
    src = _template_source()
    assert "geoname-id 1261481" in src and "read 2026-12-20 by astro-auditor" in src and "no Onam rite, lore or window read" in src
    assert "geoname-id" not in text and "astro-auditor" not in text
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph, or a dropped one, is red.
    assert (S5 + " More.") not in _paragraphs(client) and S5 in _paragraphs(client)
    assert _paragraphs(client).count(S2) == 1 and _paragraphs(client).count(S4) == 1


def test_on_the_page_attributes_the_date_to_drik_claims_no_rule_and_prints_no_retired_overstatement(client):
    text = _text(client)
    visible, registry = _visible_template_text(), _registry_text()
    # S1, S4 and S5 are the whole of the page's reckoning claim: the rule is Drik's, as printed; the page follows it and
    # chooses the day by no rule of its own.
    assert S1 in text and S4 in text and S5 in text and S6B in text
    assert text.count("Sun in Simha & Shravana Nakshatra") == 1 == S4.count("Sun in Simha & Shravana Nakshatra")
    assert text.count("rule of its own") == 1 == S5.count("rule of its own")
    assert text.count("this page follows that rule") == 1 and text.count("follows") == 1
    # The rule the page names is printed by Drik for New Delhi; the date and the window words are the page's own and are
    # labelled as such. "because" is on the page once, in the shared "no sourced window" clause.
    assert text.lower().count("because") == 1 == S2.lower().count("because")
    assert text.count("computed here") == 1 == S9B.count("computed here") and text.count("own computation") == 1
    assert text.count("Drik Panchang lists Onam on this day") == 1
    # Not on any surface: a sunrise rule, a rule for Drik or Kerala, Monday excluded (class "reckoning"), and the
    # Dussehra page's retired sentences.
    for where, body in (("text", text), ("template", visible), ("registry", registry)):
        found = re.search(ON_CLASSES["reckoning"][0], body, re.IGNORECASE)
        assert not found, (where, found.group(0))
        for retired in ("why the sunrise rule points to the next day", "Dashami", "tithi table", "Navami", "amanta",
                        "purnimanta", "Ashwina", "Shukla", "Saturday"):
            assert retired not in body, (where, retired)
        # Drik does not print a sunrise rule, and nothing here says it does.
        assert not re.search(r"drik(?: panchang)? [^.]{0,40}(?:sunrise|window|muhurat)", body, re.IGNORECASE), where
    # Monday: exactly one sentence names it (S9), and it says nothing of sunrise, exclusion or a margin. Positive controls:
    # every banned form is caught; survivor control: S9 is not.
    for where, body in (("text", text), ("registry", registry)):
        for sentence in re.split(r"(?<=[.;])\s+", body):
            if "Monday" in sentence:
                assert not _MONDAY_BAN.search(sentence), (where, sentence)
    assert text.count("Monday") == 1 == S9.count("Monday")
    for banned in ("Monday’s sunrise is within a minute of the end.", "Monday is excluded.", "Monday is not Onam.",
                   "Monday is ruled out.", "Monday does not have Shravana.", "Monday does not have Shravana at sunrise.",
                   "Monday is a knife-edge.", "Monday is 26 seconds away.", "Shravana ends before Monday.",
                   "Shravana has ended on Monday.", "Shravana is over on Monday."):
        assert _MONDAY_BAN.search(banned), banned
    assert not _MONDAY_BAN.search(S9) and "Monday" in S9
    # Controls: the check does catch a rule given, and does not catch what the page says.
    assert re.search(ON_CLASSES["reckoning"][0], "so the sunrise rule gives Sunday", re.IGNORECASE)
    assert re.search(ON_CLASSES["reckoning"][0], "Kerala uses sunrise", re.IGNORECASE)
    assert not re.search(ON_CLASSES["reckoning"][0], " ".join((S4, S5, S6A, S6B, S9, S9B, S10, S11)), re.IGNORECASE)
    # The corpus lines the page rests on, as printed.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "27 divisions of the 360" in ref[1625] and "13°20" in ref[1625 + 1]
    assert "| 22 | **Shravana** | Cap 10°00'–23°20' |" in ref[1689]
    assert "Look at the sunrise to determine a Tithi." in ref[2378]  # the sunrise rule is a TITHI rule
    rashis = (_KNOWLEDGE / "rashis.md").read_text(encoding="utf-8").splitlines()
    assert "Leo (Simha)" in rashis[83] and "Sun" in rashis[83]
    assert "Chitrapaksha" in " ".join(ref[2098:2102]) or "Lahiri" in " ".join(ref[2098:2102])


def test_on_only_12_september_and_2027_and_the_nakshatra_degrees_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        assert "2026" not in body and "2028" not in body, where
        # Every "D September" is 12 (the only date).
        assert all(m == "12" for m in re.findall(r"\b(\d{1,2}) September\b", body)), where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        assert not re.search(r"\d:\d\d|\b\d{1,2}\.\d{2}\b", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(hours?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b(?!22nd\b)\d{1,2}(st|nd|rd|th)\b", body), where
    # The page: September (the date twice, "mid-September" once) and August only as "mid-August"; the registry entry:
    # September only after 12.
    assert set(_MONTHS.findall(text)) == {"August", "September"} == set(_MONTHS.findall(template))
    assert text.count("August") == 1 == text.count("mid-August")
    assert text.count("September") == 3 == template.count("September") and text.count("mid-September") == 1
    assert text.count("12 September") == 2 == template.count("12 September")
    assert set(_MONTHS.findall(registry)) == {"September"}
    assert len(re.findall(r"\b12 September\b", registry)) == len(re.findall(r"\bSeptember\b", registry))
    # The digits: the date and year, the 27 divisions, 13 deg 20 min, 22nd, 10 deg to 23 deg 20 min; nothing else.
    assert set(re.findall(r"\d+", text)) == {"12", "2027", "27", "13", "20", "22", "10", "23"}
    assert set(re.findall(r"\d+", template)) == {"12", "2027", "27", "13", "20", "22", "10", "23"}
    assert set(re.findall(r"\d+", registry)) == {"12", "2027", "27", "22"}
    assert text.count("2027") == 2 + 1 + 1 == template.count("2027")  # S1 x2, S3, the closing callout
    assert text.count("20 minutes") == 2 and text.count("degrees") == 3
    # The nakshatra arithmetic is the ephemeris module's: 27 divisions, Shravana the 22nd, 10 deg to 23 deg 20' Capricorn.
    from astro_ai import chart

    assert len(chart.NAKSHATRAS) == 27 and chart.NAKSHATRAS.index("Shravana") + 1 == 22
    assert (21 * 360 / 27, 22 * 360 / 27) == (280.0, 293.33333333333334)
    assert 280.0 - 270 == 10.0 and abs((22 * 360 / 27 - 270) - (23 + 20 / 60)) < 1e-9  # Capricorn begins at 270
    # Weekdays: Sunday and Monday only; Monday once (S9); none ever with a second date.
    assert {d for d in _WEEKDAYS if d in text} == {"Sunday", "Monday"} == {d for d in _WEEKDAYS if d in template}
    assert text.count("Monday") == 1 == S9.count("Monday")
    assert text.count("Sunday") == sum(s.count("Sunday") for s in SENTENCES) == template.count("Sunday")
    # Sunday is dated only as the one date (S1, S3); Monday is never dated.
    assert re.findall(r"(Sunday|Monday)[^.;]{0,25}\d", text) == ["Sunday", "Sunday"]
    assert all(m == "Sunday, 12 September 2027" for m in re.findall(r"Sunday, \d+ \w+ \d{4}", text))
    assert not re.search(r"Monday[^.;]{0,25}\d", text)
    # Controls: the patterns catch what they forbid.
    assert re.findall(r"\b(\d{1,2}) September\b", "13 September") == ["13"]
    assert _MONTHS.search("in March") and _MONTHS.search("12 September") and not _MONTHS.search("may differ")
    assert re.search(r"\d:\d\d", "at 06:04") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 6 am", re.IGNORECASE)
    assert re.search(r"\b(?!22nd\b)\d{1,2}(st|nd|rd|th)\b", "the 13th") and not re.search(
        r"\b(?!22nd\b)\d{1,2}(st|nd|rd|th)\b", "the 22nd")


def test_on_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    # Computed from the pinned sentences, then pinned as literals so a miscount of either shows.
    expected = {"Onam": 5, "Drik Panchang": 6, "Shravana": 8, "Simha": 6, "New Delhi": 5, "Sunday": 4, "Monday": 1,
                "IST": 1, "clock time": 3, "rite": 3, "story": 1, "good for": 1, "Kerala": 1, "Thiruvananthapuram": 1,
                "Kochi": 1, "tithi": 1, "sidereal": 2, "Lahiri": 1, "Capricorn": 1}
    for word, n in expected.items():
        assert sum(s.count(word) for s in SENTENCES) + TIP.count(word) == n, word
        assert text.count(word) == n, word
        assert template.count(word) == n, word
    # Kerala is a place name used once, inside S11's "Kerala’s own almanacs", and as a festival descriptor nowhere.
    assert text.count("Kerala’s own almanacs") == 1 == S11.count("Kerala’s own almanacs") and "Kerala" not in registry
    assert "Kerala" not in re.sub(r"Kerala’s own almanacs", "", text)
    # The two Kerala cities are named once each, in S10, with no claim about Kerala's method.
    assert S10.count("Thiruvananthapuram") == 1 == S10.count("Kochi")
    # No other month name, school or festival name is printed.
    for word in ("Chingam", "Thiruvonam", "Bhadrapada", "Ashwina", "Dussehra", "Navratri", "smarta", "vaishnava", "sect"):
        assert word not in text and word not in registry, word
    # A stray extra mention fails the count rather than hiding.
    assert (text + " Onam").count("Onam") == expected["Onam"] + 1 != expected["Onam"]


def test_on_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        for cls, (rx, _positives) in ON_CLASSES.items():
            found = re.search(rx, body, re.IGNORECASE)
            assert not found, (where, cls, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
        found = ON_BAN.search(body)
        assert not found, (where, found.group(0))
        low = body.lower()
        for name in _NAMES_ABSENT:
            assert name not in low, (where, name)
        # Only September, and only after 12 (or "mid-September"); August only in "mid-August".
        assert not re.search(r"(?<!mid-)\bAugust\b", body), where
    # The Jinja comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    assert "Mahabali" in _template_source() and "Mahabali" not in rendered and "Chingam" not in rendered
    # Positive controls: every class catches every word it exists for.
    for cls, (rx, positives) in ON_CLASSES.items():
        assert positives, cls
        for written in positives:
            assert re.search(rx, written, re.IGNORECASE), (cls, written)
            assert ON_BAN.search(written), (cls, written)
    # Survivor controls: the words the page DOES print trip no class, and each is printed on the page or the entry.
    whole = rendered + " " + registry
    for survivor in _SURVIVORS:
        assert not ON_BAN.search(survivor), survivor
        assert survivor in whole, survivor
    for sentence in SENTENCES + (TIP,):
        assert not ON_BAN.search(sentence), sentence
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "ravine", "festival", "Moon", "Sunday", "Monday", "ephemeris", "Thiruvananthapuram", "Kochi",
                 "which hours of the day suit any rite", "early on Monday morning", "mid-August to mid-September",
                 "12 September 2027", "the 22nd", "Kerala’s own almanacs", "written", "tenant"):
        assert not ON_BAN.search(safe), safe
    # The sentences that look closest to the banned shapes are not caught, and the shapes themselves are.
    assert not ON_BAN.search(S5) and not ON_BAN.search(S9) and not ON_BAN.search(S11) and not ON_BAN.search(C_C)
    assert ON_BAN.search("Kerala uses sunrise") and not ON_BAN.search("Kerala’s own almanacs may differ")


def test_on_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    assert a.title == "Onam 2027: Date, and the Nakshatra That Fixes It"
    assert a.seo_title == "Onam 2027: Date, 12 September"
    assert a.seo_description == ("Onam 2027 is on Sunday, 12 September (Drik Panchang, New Delhi), the day of Shravana "
                                 "nakshatra with the Sun in Simha. How the date is reckoned.")
    assert a.summary == ("Onam 2027 is on Sunday, 12 September 2027 (Drik Panchang, New Delhi), the day of Shravana nakshatra "
                         "with the Sun in Simha. This page states the date and how it is reckoned, with no clock time and "
                         "no window for any rite.")
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    assert a.related == ("dussehra-2027", "ganesh-chaturthi-2027", "vivah-muhurat-2027", "hartalika-teej-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # Appended after Dussehra 2027 (the registry order the festivals card depends on); Sarva Pitru Amavasya 2027 is now the
    # LAST article, then Pitru Paksha 2027, Anant Chaturdashi 2027, Rishi Panchami 2027 and Hartalika Teej 2027, and this one
    # the one before those. Nothing else in the registry starts with this slug's stem.
    assert [x.slug for x in ARTICLES if x.slug.startswith("onam")] == [SLUG]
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
    assert ARTICLES[-13] is a and ARTICLES[-14].slug == "dussehra-2027"
    assert len(ARTICLES) == 115
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence.
    row = next(f for f in FESTIVALS if f.slug == "onam")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    assert n_sentences >= 8
    for word in ("mahabali", "maveli", "vamana", "asura", "netherworld", "pookalam", "sadya", "onasadya", "payasam",
                 "onakkodi", "vallamkali", "pulikali", "thiruvathira", "atham", "banana", "clay", "ten.day", "ten days",
                 "boat"):
        assert not re.search(rf"\b{word}", page), word
    # The registry's observance_window "sunrise" is a project choice with no source for a nakshatra (#1764): it is data
    # here, never printed or repeated.
    assert row.observance_window == "sunrise" and "observance_window" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert not getattr(a, "llm_summary", "")
    # Controls: a copied registry sentence would be caught by the comparison above.
    first = " ".join(re.split(r"(?<=[.;—।])\s+", row.significance)[0].lower().split())
    assert first and first in (first + " " + page)
    survivor = "the moon is in the nakshatra shravana"
    assert survivor in page and not any(survivor in " ".join(s.lower().split())
                                        for f in (row.note_en, row.significance, row.observance)
                                        for s in re.split(r"(?<=[.;—।])\s+", f))


def test_on_faqs_state_the_date_the_reckoning_and_what_is_left_off_and_json_ld_carries_them(client):
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES

    a = _article()
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert q1["q"] == "When is Onam in 2027?"
    assert q2["q"] == "How is the date of Onam reckoned?"
    assert q3["q"] == "What is left off this page?"
    row = next(f for f in FESTIVALS if f.slug == "onam")
    # 1: the date, the Drik source, the rule as Drik prints it, and the rule the page follows.
    assert f"Onam 2027 is on {_day(_on())}, as listed by Drik Panchang for New Delhi" in q1["a"]
    assert "which prints the rule as “Sun in Simha & Shravana Nakshatra”." in q1["a"]
    assert ("This page follows that rule: Onam is the day the Moon is in the nakshatra Shravana while the Sun is in the "
            "sign Simha.") in q1["a"]
    assert row.rule.startswith("Thiruvonam nakshatra with the Sun in Simha")
    # 2: not a tithi, the nakshatra and the sign, sidereal, the window words, the disclosure, no rule of its own.
    assert q2["a"].startswith("Onam is not kept by a tithi. It falls on the day the Moon is in the nakshatra Shravana, "
                              "the 22nd of the 27 nakshatras, while the Sun is in the sign Simha, in the sidereal (Lahiri) "
                              "zodiac.")
    assert ("reads Shravana as beginning in the small hours of Sunday morning and ending early on Monday morning "
            "(computed here, not taken from Drik Panchang; another almanac may differ by a few minutes).") in q2["a"]
    assert q2["a"].endswith("This page names no hour of the day at which the nakshatra must be running, and chooses the "
                            "day by no rule of its own.")
    # 3: what the page leaves off, in its own words (the closing callout, condensed).
    assert q3["a"].startswith("No clock time, no window for any rite, and no word on what the day is good for; no story "
                              "and no custom of the day either, because this site holds no sourced statement of any of "
                              "these.")
    assert "The date is Drik Panchang's for New Delhi" in q3["a"] and "this site's own computation, given in words" in q3["a"]
    for f in a.faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        assert "2026" not in both and "2028" not in both and "Kerala" not in both
        assert not ON_BAN.search(both.replace("'", "’")), (f["q"], ON_BAN.search(both.replace("'", "’")).group(0))
        assert set(re.findall(r"\d+", both)) <= {"2027", "12", "22", "27"}, f["q"]
    # No FAQ is about Monday against Sunday: the page chooses by no rule, and the Monday knife-edge is not a question.
    assert not any("Monday" in f["q"] for f in a.faqs) and q1["a"].count("Monday") == 0 == q3["a"].count("Monday")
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


def test_on_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Onam 2027" in r.text
    # Control: the patch is live (a patched storage call raises), so a page that called it would have failed.
    import pytest

    with pytest.raises(AssertionError):
        storage.get("x")


def test_on_the_page_links_exactly_the_hub_and_the_panchang(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 0
    # The links are the festivals page twice (S3, the closing callout) and the Panchang once (the tip).
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 1
    assert 'href="/learn/' not in _template_nocomment()
    low = html.lower()
    for word in ("vivah", "remed", "saturn", "jupiter", "manglik", "griha", "wedding", "ganesh", "diwali", "navratri",
                 "dussehra", "gochar", "pongal"):
        assert word not in low, word


def test_on_dussehra_links_here_and_the_edge_reaches_the_sitemap_index_and_the_festivals_card(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for, next_with_articles
    from astro_ai.learn_registry import get_article
    from astro_ai.routes import festivals as festivals_route

    ds = get_article("dussehra-2027")
    # Onam was the last card when it shipped; #1636 slice 2 appended sharad-purnima-2027 and karva-chauth-2027 after it.
    assert SLUG in ds.related and ds.related[3] == SLUG and ds.related[:4] == ("navratri-2027", "diwali-2027", "vivah-muhurat-2027", SLUG)
    # The inbound edge is a related card on Dussehra's page: a crawlable link, once, with no edit to Dussehra's template.
    host = client.get("/learn/dussehra-2027/")
    assert host.status_code == 200 and host.text.count(f'href="/learn/{SLUG}/"') == 1
    assert f'href="/learn/{SLUG}/"' not in (_TEMPLATES / "dussehra-2027.html").read_text(encoding="utf-8")
    assert (_TEMPLATES / "dussehra-2027.html").read_text(encoding="utf-8").startswith("{# lastmod: 2026-12-25 #}")
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text
    # No other 2027 festival page was edited to link here.
    for other in ("diwali-2027", "ganesh-chaturthi-2027", "pongal-2027", "navratri-2027", "ganga-dussehra-2027"):
        assert f'href="/learn/{SLUG}/"' not in (_TEMPLATES / f"{other}.html").read_text(encoding="utf-8"), other
    # The festivals card: `learn_article_for` matches by slug prefix, so this page is Onam's.
    row = next(f for f in FESTIVALS if f.slug == "onam")
    assert learn_article_for(row).slug == SLUG
    # /festivals cuts its cards to six months ahead, so the card for 12 September 2027 is on the page from April 2027:
    # `today` is pinned, so the test does not depend on the date it runs.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 4, 15))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text and "2027-09-12" in r.text
    # The homepage "Coming up" strip uses the same helper: from 1 August 2027 it includes this page. Measured: Rishi Panchami
    # 2027 shares Ganesh Chaturthi's date (2027-09-04) and sorts after it (priority 20 against 10), so it takes the sixth
    # place and Onam moves to the seventh; 7 is the smallest n that holds Onam.
    assert SLUG not in [art.slug for _d, _f, art in next_with_articles(date(2027, 8, 1), 6)]
    assert SLUG in [art.slug for _d, _f, art in next_with_articles(date(2027, 8, 1), 7)]
    # A SHADOW, recorded and pinned: `learn_article_for` matches by slug prefix only, so once 2027's Onam has passed the
    # card carries the 2028 date (1 September 2028) and still links THIS page, which carries 2027 only. A change to the
    # shadow is a red test, not a silent one.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 4, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2028-09-01" in r.text and "2027-09-12" not in r.text
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert f"/learn/{SLUG}/" not in r.text
    # Control: the page itself prints neither of the other years' dates.
    page = _html.unescape(_squash(_article_element(_page(client))))
    assert "2026" not in page and "2028" not in page and "26 August" not in page and "1 September" not in page


def test_on_the_hero_is_one_gold_tick_and_one_dark_bar_that_begins_before_it_and_ends_past_it(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert 'id="title-on27"' in svg and 'id="desc-on27"' in svg and 'aria-labelledby="title-on27 desc-on27"' in svg
    assert "<text" not in svg and "<image" not in svg and "<circle" not in svg and "<ellipse" not in svg
    # The header comment says what the picture is NOT.
    header = re.search(r"<!--(.*?)-->", svg, flags=re.S).group(1)
    assert "states no date, time or verdict" in " ".join(header.split())
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("flower", "leaf", "boat", "sun", "moon", "circle", "text", "image", "figure", "face", "pot", "lamp",
                 "wave", "grain"):
        assert not re.search(rf"\b{word}\b", visible), word
    # Palette: only the three brand colours.
    colours = {c.upper() for c in re.findall(r"#[0-9a-fA-F]{6}\b", visible)}
    assert colours == {"#C8A44D", "#140F1C", "#FAF6EF"}, colours
    # Geometry, derived rather than typed: ONE gold vertical tick (Sunday's sunrise) and one dark bar that begins strictly
    # left of it and ends strictly past it, inside the tick's vertical span. No second tick: it would invite reading the
    # bar's right end as Monday's sunrise, which is the knife-edge the page never claims.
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
    assert bx < x1 - half  # begins strictly left of the tick, clear of its stroke
    assert bx + bw > x1 + half  # and ends strictly past it, clear of its stroke
    top, bottom = min(y1, y2), max(y1, y2)
    assert top < by and by + bh < bottom  # the bar sits inside the tick's span
    assert bw > bh  # a bar, not a square or a disc
    assert f'rx="{bh / 2:g}"' in svg  # fully rounded ends
    # Controls: the bar moved onto the tick, or cut short of it, would fail the checks above.
    assert not (x1 < x1 - half)  # a bar that begins AT the tick is not strictly before its stroke
    assert not (bx + (x1 - bx) > x1 + half)  # a bar that ends AT the tick has not passed its stroke
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)
    assert client.get(f"/static/learn/{SLUG}/hero.svg").status_code == 200


def test_on_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # The page asserts no rule of its own for the festival because knowledge/*.md has none: a zero for the TERMS, not the
    # concept, and data/ was absent, so this is against knowledge/*.md only (11 files). When a source lands this turns
    # red and the page's claim that it states no rule of its own is to be revisited, not edited around.
    paths = sorted(_KNOWLEDGE.glob("*.md"))
    texts = [p.read_text(encoding="utf-8").lower() for p in paths]
    assert len(texts) >= 5
    for term in ("onam", "thiruvonam", "chingam", "malayalam", "kollam", "mahabali", "pookalam", "sadya", "atham"):
        assert not any(term in t for t in texts), term
    # "Vamana" occurs only as the Jupiter avatar illustration in grahas.md, "Kerala" only at vedic_reference.md as the
    # "Kerala stanza" of a different text: neither is a source for the festival, pinned by line context.
    vam = [(p.name, ln) for p, t in zip(paths, texts) for ln in t.splitlines() if "vamana" in ln]
    assert len(vam) == 1 and vam[0][0] == "grahas.md" and "learned dwarf" in vam[0][1], vam
    ker = [(p.name, ln) for p, t in zip(paths, texts) for ln in t.splitlines() if "kerala" in ln]
    assert len(ker) == 1 and ker[0][0] == "vedic_reference.md" and "stanza" in ker[0][1], ker
    # Control: the scan does find what IS there (the sources the page does rest on).
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    assert "shravana" in "\n".join(texts) and "13°20" in ref and "Lahiri" in ref
    assert any("leo (simha)" in t for t in texts)
