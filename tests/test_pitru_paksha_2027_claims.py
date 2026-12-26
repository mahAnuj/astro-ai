"""#2048 (slice 26): /learn/pitru-paksha-2027/ states one date and one source (Thursday, 16 September 2027, Drik Panchang,
New Delhi, Ashwina Krishna Pratipada), how the Pratipada is reckoned, that the sunrise rule gives the SAME Thursday IN NEW
DELHI (and that the margin at Friday's sunrise is narrow, so another city can differ), the purnimanta/amanta month naming,
and nothing else.

This is the Ganesh Chaturthi / Anant Chaturdashi shape (Drik, the registry and this site's ephemeris name one day) with one
difference the page discloses: Friday's New Delhi sunrise falls only about 14 minutes AFTER the Pratipada ends, so the
answer is narrow, and further east (Kolkata, Guwahati) Friday's sunrise falls BEFORE the end, so the Pratipada is running at
TWO sunrises there. "In New Delhi" is therefore load-bearing, and a control below pins the Kolkata and Guwahati sunrise
tithis.

The date is NOT retyped here: Pitru Paksha is read from `festival_registry` (Drik Panchang, New Delhi, re-fetched by the
backend-engineer on 2026-12-21 with a browser User-Agent into an empty temp directory, parsed with `python3 -I`) and
cross-checked against `tests/festival_dates_expected.json`. The weekdays are computed. Drik's month page prints "Pitrupaksha
Begins September 16, 2027, Thursday Ashwina, Krishna Pratipada" and "Bhadrapada Purnima September 15, 2027, Wednesday
Bhadrapada, Shukla Purnima"; its day pages print "Shukla Paksha, Purnima" (15/09, "upto 04:32 AM"), "Krishna Paksha,
Pratipada" (16/09, "Tithi Pratipada upto 05:51 AM, Sep 17", "Ashwina - Purnimanta", "Bhadrapada - Amanta") and "Krishna
Paksha, Dwitiya" (17/09). A guessed Drik festival-page URL for this observance returned HTTP 404, so Drik's own rule was NOT
read and the page claims none for Drik.

The Pratipada instants are this site's own function, bisected from `chart._tithi_at` (0-based index: 14 Purnima, 15 Krishna
Pratipada, 16 Dwitiya), New Delhi, 1 s: Thu 2027-09-16 04:33:33 IST -> Fri 2027-09-17 05:52:21 IST (25.313 h). Sunrises
(chart._sunrise_sunset, the convention /panchang uses) Wed 06:05:40, Thu 06:06:09, Fri 06:06:38: the tithi at those three
sunrises is Purnima / Pratipada / Dwitiya, so exactly ONE New Delhi sunrise, Thursday's, falls within the Pratipada, 1 h 33 m
after its start; Friday's is only 14 m 17 s after its end. Drik's end is about a minute and a half EARLIER than the site's, so
"another almanac may differ by a few minutes" holds. The page prints the window in WORDS and this file pins the words as
inequalities against the ephemeris (exact instants only once, at +/- 2 s).

WEDNESDAY AND FRIDAY ARE NAMED BY WEEKDAY ONLY: scripts/verify_learn_article_dates.py reads this page as a strict article, and
a date on a line naming no registry festival fails its Gate 3.

Corpus (src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition L2108-2112; paksha L2119-2121 (Shukla 1-15,
Krishna 16-30, waning); Table 3 row 1st | 16th | Pratipat / Pratipada L2129 and Purnima L2143; the paksha-first naming
L2146-2147; the sunrise rule L2379-2384 ("a Tithi may span 2 civil days"); a tithi can exceed 24 hours L2388; amanta against
suklanta L2406-2419. Pitru Paksha (as a festival), shraddha, tarpan, Mahalaya, aparahna, pinda, kusha, the crow and Ashwina
as a month have 0 word-bounded hits in knowledge/*.md (data/ was absent: against knowledge/*.md only), so the page gives the
date as Drik Panchang's and claims no rule of its own for it. The month paragraph's two-count derivation is
[UNSOURCED-derived] from L2406-2419.

DATA FLAGS for #1764, pinned and never printed: (1) the registry's observance_window "aparahna, Pratipada prevailing" is an
unsourced term; (2) the registry's significance and observance copy (shraddha, tarpan, sesame, kusha, the crow, the cow, the
dog, facing south, pind, "begins a day earlier") is unsourced and none of it is on the page; (3) the closing day: Drik and the
registry print Sarva Pitru Amavasya on 29 September 2027, while this site's sunrise rule puts the Amavasya (Wed 29 10:55 ->
Thu 30 08:06 IST) at Thursday 30 September's sunrise: a one-day disagreement recorded as data, never printed; (4) the registry's
own dates give 14 civil days inclusive (2026-09-27 to 2026-10-10, 2027-09-16 to 2027-09-29) while pitru-dosh pages say
"16-day" and "15-day"; (5) the festivals card for 2028 is a year-blind shadow. The ban list below is class by class, each class
with positive controls and each word the page DOES print with a survivor control.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "pitru-paksha-2027"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_KNOWLEDGE = _ROOT / "src" / "astro_ai" / "knowledge"
_EXPECTED = Path(__file__).resolve().parent / "festival_dates_expected.json"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_KOLKATA = (22.5726, 88.3639)
_GUWAHATI = (26.1445, 91.7362)
_PURNIMA, _PRATIPADA, _DWITIYA = 14, 15, 16  # 0-based `chart._tithi_at` index; the names are asserted below
_AMAVASYA = 29

# The page's sentences, verbatim (typographic apostrophes, as the page renders them; inline tags removed).
S1 = ("Pitru Paksha 2027 begins on Thursday, 16 September 2027 (Drik Panchang, New Delhi), on Krishna Pratipada, the first "
      "tithi of the waning fortnight.")
S1B = "This page gives the date, how it is reckoned, and which day the Pratipada belongs to."
S2 = "It gives no clock time and no time window for any rite, because this site has no sourced window to give."
TIP = ("A tithi starts and ends at a clock time, and sunrise moves a little from city to city. Open the Panchang and use "
       "its Change city box to see sunrise and sunset for your city and any date you choose.")
S3 = "Pitru Paksha 2027 begins on Thursday, 16 September 2027 (Drik Panchang, New Delhi), in IST."
S3B = "That is the date this site’s festival calendar and its festivals page carry."
S5 = "The sunrise rule explained below gives the same Thursday in New Delhi."
S6 = ("Krishna Pratipada is the sixteenth tithi, the first of the waning, Krishna, fortnight, which runs from the sixteenth "
      "tithi to the thirtieth.")
S6B = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly 12 "
       "degrees.")
M1 = "Drik Panchang prints the day as Ashwina, Krishna Pratipada."
M2 = ("That is the purnimanta count, in which a month ends with the end of the waxing fortnight, so the waning fortnight "
      "takes the next month’s name.")
M3 = "The amanta count, which opens the month at the new moon, calls the same day Bhadrapada, Krishna Pratipada."
M4 = "The day is the same under both; only the month’s name differs."
M5 = "This page uses the name Drik prints, Ashwina."
S7 = "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
S7B = ("By that rule, in New Delhi the tithi at Wednesday’s sunrise is Purnima, at Thursday’s sunrise it is Pratipada, and at "
       "Friday’s sunrise it is Dwitiya.")
S7C = "Thursday is the only day on which the Pratipada is running at sunrise in New Delhi."
S8 = ("This site’s ephemeris reads the Pratipada as beginning in the early hours of Thursday, before sunrise, and ending "
      "early on Friday morning, about a quarter of an hour before Friday’s sunrise in New Delhi, after a little over 25 hours.")
S8B = "These times are computed here, not taken from Drik Panchang; another almanac may differ by a few minutes."
S8C = ("The margin at Friday’s sunrise is narrow, and sunrise comes earlier in cities further east, so the answer for another "
       "city can differ; use the Panchang for your city.")
S9 = ("The Purnima, the last tithi of the waxing fortnight, is the one running at Wednesday’s sunrise; it ends in the early "
      "hours of Thursday, so Wednesday does not carry the Krishna Pratipada by the sunrise rule.")
S9B = ("The Pratipada also runs on into early Friday morning, before sunrise; for which day a tithi belongs to, this page uses "
       "the sunrise rule and no other.")
C_A = ("It does not describe the fortnight, the rites kept in it, who they are for, how long it lasts, how its days are "
       "assigned, or its closing day.")
C_C = "It does not say which hours of Thursday or of any other day suit any rite."
C_D = ("This site has no sourced statement of any of these, and a time that differs by city is better read from a local "
       "panchang than from a general page.")
C_E = "The date is Drik Panchang’s for New Delhi."
C_F = "The Pratipada start and end are this site’s own computation, given in words, and the page carries 2027 only."
C_G = "For the other dates this site tracks, see the festivals page."
CLOSE = " ".join((C_A, C_C, C_D, C_E, C_F, C_G))
# The paragraphs of the <article>, in order: nothing else is a <p>. Each is the WHOLE text of its own paragraph.
PARAS = [
    " ".join((S1, S1B)), S2, TIP, " ".join((S3, S3B)), S5, " ".join((S6, S6B)), " ".join((M1, M2, M3, M4, M5)),
    " ".join((S7, S7B, S7C)), " ".join((S8, S8B)), S8C, S9, S9B, CLOSE,
]
HEADINGS = ["The date, and where it comes from", "How the date is reckoned"]
SENTENCES = (S1, S1B, S2, S3, S3B, S5, S6, S6B, M1, M2, M3, M4, M5, S7, S7B, S7C, S8, S8B, S8C, S9, S9B,
             C_A, C_C, C_D, C_E, C_F, C_G)

_MONTHS = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# The ban list, class by class. Written fresh for this page; never loosened. Each class: (regex, positive controls it
# must catch). Words the page DOES print are in _SURVIVORS and must trip none of them. `Pitru Paksha` is the page's NAME and
# is the one permitted Pitru; "sixteenth" and "thirtieth" are the permitted ordinals.
PP_CLASSES = {
    # every rite, offering, creature, grain, direction and place of the observance (all 0 hits in knowledge/*.md)
    "rites": (
        r"\bshraa?ddh|\bshradh|\bsraddh|\btarpan|\bpinda?\b|\bkusha\b|\bdarbha\b|\bsesame\b|\btil\b|\bcrows?\b|\bcows?\b"
        r"|\bdogs?\b|\bbrahmi?n|\bbrahmana|\bpriests?\b|\boffer(?:ing|ings|ed|s)?\b|\bfeed(?:s|ing)?\b|\bfed\b|\bsouth\b"
        r"|\bgaya\b|\bwater\b|\brice\b|\bfood|\bmeal|\bbathe|\bbath\b|\bsnan|\bgrass\b|\bsacred|\bhoma|\bhavan|\bpuja\b"
        r"|\bpooja|\bworship|\bprayer|\bmantra|\britual|\bceremon|\bpilgrim|\bdaan\b|\bcharity|\bdonat",
        ("shraddha", "Shraaddha", "shradh", "tarpan", "tarpana", "pind", "pinda", "kusha grass", "darbha", "black sesame",
         "a crow", "the cow", "the dog", "a Brahmin", "Brahmana", "a priest", "an offering", "to feed", "facing south", "Gaya",
         "water", "rice", "food", "a meal", "a bath", "snan", "grass", "sacred", "homa", "puja", "Pooja", "worship", "a prayer",
         "a mantra", "the ritual", "a ceremony", "a pilgrimage", "daan", "charity", "donation"),
    ),
    # persons and the language of loss: the page names no ancestor, no dead, no mourning, no obligation
    "persons": (
        r"\bancest|\bforefather|\bmanes\b|\bdepart(?:ed|ure)|\bdead\b|\bdeath|\bdie[ds]?\b|\bmourn|\bremem|\bobligat"
        r"|\bpitru dosh|\bpitri|\bpitr(?!u paksha)|\bsouls?\b|\bspirits?\b|\bparents?\b|\bfather|\bmother|\bgrand|\bfamil"
        r"|\bhousehold|\bdescendant|\bsons?\b|\bkin\b|\blineage|\bkarma|\bdosha?\b",
        ("ancestors", "ancestral", "forefathers", "the manes", "the departed", "the dead", "death", "died", "mourning",
         "remembrance", "to remember", "obligation", "Pitru Dosh", "Pitri", "Pitrupaksha", "a soul", "the spirits", "parents",
         "father", "mother", "grandfather", "family", "household", "descendants", "a son", "kin", "lineage", "karma", "dosha"),
    ),
    # sibling observances and named periods (Mahalaya, Sarva Pitru Amavasya and the closing day are never named)
    "named_periods": (
        r"\bmahalaya|\bsarva pitru|\bamavasya|\bamavasi|\bnavratri|\bnavaratri|\banvadhan|\bchaturmas|\bishti\b"
        r"|\bashwina begins|\bpurnima shraddha|\bpratipada shraddha|\bbhadrapada purnima|\bvishwakarma|\bsharad|\bdussehra"
        r"|\bdiwali|\bganesh|\banant|\brishi panchami|\bhartalika|\bteej|\bonam\b|\bjanmashtami|\bdurga|\bsankranti"
        r"|\bekadashi",
        ("Mahalaya", "Sarva Pitru", "Amavasya", "Amavasi", "Navratri", "Navaratri", "Anvadhan", "Chaturmasa", "Ishti",
         "Ashwina Begins", "Purnima Shraddha", "Pratipada Shraddha", "Bhadrapada Purnima Vrat", "Vishwakarma", "Sharad",
         "Dussehra", "Diwali", "Ganesh Chaturthi", "Ganeshotsav", "Anant Chaturdashi", "Rishi Panchami", "Hartalika",
         "Teej", "Onam", "Janmashtami", "Durga", "Sankranti", "Ekadashi"),
    ),
    # the clock, the afternoon and the muhurat; digits for any hour; the one quarter-hour and 25 hours the page prints
    "time_of_day": (
        r"\baparahn|\bafternoon|\bnoon\b|\bmidday|\bmadhyahn|\bforenoon|\bpradosh|\bmidnight|\bevening|\bdawn|\bdusk"
        r"|\bnights?\b|(?<!friday )\bmorning|\bmuhurt|\bmuhurat|\bkutup|\brohin|\babhijit|\blagna|\brahu|\bprevailing"
        r"|\b\d{1,2}[:.]\d{2}\b|\b\d{1,2}\s?(?:am|pm)\b|\b\d+\s*(?:minutes?|seconds?)\b|\b(?!25\b)\d+\s+hours?\b"
        r"|(?<!quarter of )\ban hour\b|\bclock (?!time)",
        ("aparahna", "in the afternoon", "at noon", "midday", "madhyahna", "forenoon", "pradosh", "at midnight", "evening",
         "at dawn", "at dusk", "the night", "in the morning", "a muhurat", "muhurta", "Rohina", "Kutup", "Abhijit", "the lagna",
         "Rahu", "prevailing", "Pratipada prevailing", "at 04:33", "ends at 05.52", "at 9 am", "at 2 pm", "30 minutes",
         "5 seconds", "2 hours", "an hour", "a clock hour"),
    ),
    # the length of the fortnight and any count of days (the registry's own dates give 14 civil days; the pitru-dosh pages say
    # 15 and 16: the page prints no length at all)
    "length": (
        r"\b(?:16|15|14|sixteen|fifteen|fourteen)[- ]days?\b|a day earlier|\bdays? (?:earlier|later|before|after)"
        r"|\b(?:two|three|ten|2|3|10|14|15|16) days?\b|\bweeks?\b|\bthe whole fortnight|\bfortnight (?:lasts|runs for|of)"
        r"|\bfull fortnight|\bentire",
        ("16-day", "a 15-day period", "sixteen days", "fifteen days", "fourteen days", "begins a day earlier", "a day earlier",
         "days before", "two days later", "ten days", "3 days", "14 days", "two weeks", "the whole fortnight", "a full fortnight",
         "the entire period", "fortnight of the dead", "it runs for 16 days", "a week", "the 15 days"),
    ),
    # verdicts, prescriptions and what to do or avoid (every one 0 hits against this observance in knowledge/*.md)
    "verdicts": (
        r"\bmarriage|\bwedding|\bgriha|\bvehicle|\bpurchase|\bbuy|\bonion|\bgarlic|\bnon-?veg|\bvegetarian|\bhair\b|\bnails?\b"
        r"|\bfast(?:s|ed|ing)?\b|\bvrat|\bauspicious|\binauspicious|\brikta|\bnanda\b|\bnot considered|\bshubh(?!\s*bhagya)"
        r"|\bavoid|\bforbidden|\btaboo|\bbest time|\bgood time|\blucky|\bunlucky|\bfavourable|\bpermitted|\bprohibit|\bmust\b"
        r"|\bshould\b|\bnew ventures|\bpropert|\bcutting",
        ("marriage", "a wedding", "griha pravesh", "a vehicle", "a purchase", "buy gold", "onion", "garlic", "non-vegetarian",
         "vegetarian", "hair", "nails", "a fast", "keep a fast", "the vrat", "auspicious", "inauspicious", "Rikta", "Nanda",
         "not considered", "shubh", "avoid", "forbidden", "taboo", "best time", "good time", "lucky", "unlucky", "favourable",
         "permitted", "prohibited", "must", "should", "new ventures", "property", "cutting"),
    ),
    # reckoning claims the page must not make: a rule for the festival, a rule for Drik, a closing day, a generalisation
    "rule_claims": (
        r"drik panchang (?:uses|applies|follows|takes|counts|reckons|goes|chooses|rule is)|\bdrik (?:uses|follows|applies|"
        r"takes|counts|reckons|chooses)|drik(?: panchang)?['’]s rule|\bthe rule is\b|\bthe rule says"
        r"|sunrise rule (?:gives|says|puts|places|assigns|selects|picks|makes|names|chooses|yields|would give|is clear|"
        r"decides|settles|shows|proves|confirms)|\bkshaya|\bvriddhi|\bviddha|\bvyapini|\budaya|\bevery year|\beach year"
        r"|\balways\b|\bannual|\busually\b|\bnormally\b|\bgenerally\b|\bin 2026\b|\bin 2028\b|\bin every\b"
        r"|this site['’]s calendar follows|\bcalendar follows|\btradition|\bclassical|\bfollow(?:s|ed)?\b|\bmore important"
        r"|\bbelongs to (?:wednesday|friday)|\btherefore (?:thursday|friday|wednesday)|\bhas already occurred"
        r"|\balready occurred|\bclos(?:e|es|ed|ing)\b(?! day)|\bconclud|\bculminat|\blast day\b|\bfinal\b|\bends the\b"
        r"|\bmarks? the (?:end|close)\b",
        ("Drik Panchang uses the sunrise rule", "Drik Panchang applies the sunrise rule", "Drik Panchang follows a rule",
         "Drik uses a rule", "Drik follows the udaya tithi", "Drik’s rule", "the rule is", "the rule says",
         "the sunrise rule gives Thursday", "the sunrise rule says Thursday", "the sunrise rule decides", "kshaya",
         "vriddhi", "viddha", "vyapini", "udaya tithi", "every year", "each year", "always", "annual", "usually", "normally",
         "generally", "in 2026", "in 2028", "this site’s calendar follows the amanta month", "the calendar follows",
         "tradition", "classical", "follows", "more important", "belongs to Friday", "therefore Thursday",
         "the Tithi has already occurred", "it closes the fortnight", "it concludes", "it culminates", "the last day",
         "the final day", "it ends the fortnight", "it marks the end"),
    ),
    # cities, regions, schools and every month or year but the one date (no other city is named: that the answer differs
    # further east is stated without naming one)
    "geography_dates": (
        r"\bkolkata|\bcalcutta|\bguwahati|\bmumbai|\bchennai|\bbengaluru|\bbangalore|\bhyderabad|\bpune\b|\bjaipur|\blondon"
        r"|\bnew york|\babroad|\bnepal|\bkerala|\bmaharashtr|\bbihar|\bgujarat|\bvaranasi|\bbenares|\bkashi|\bharidwar"
        r"|\bpushkar|\bnorth|\bsouth|\bwest(?:ern)?\b|(?<!further )\beast(?:ern)?\b|\bindia\b|\bregion|\bsmarta|\bvaishnava"
        r"|\bhindu|\bsects?\b|\bcommunit"
        r"|\bjan(?:uary)?\b|\bfebruary|\bmarch\b|\bapril|\bjune\b|\bjuly\b|\baugust|\boct(?:ober)?\b|\bnov(?:ember)?\b"
        r"|\bdec(?:ember)?\b|\bmay \d|\bsept?\b|\b(?!16\b)\d{1,2}\s+september|\bseptember\s+(?!2027\b)\d|\b(?!2027\b)20\d\d\b"
        r"|\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}(?:st|nd|rd|th)\b|\bautumn|\bwinter|\bspring|\bmonsoon|\bchaitra|\bvasant",
        ("Kolkata", "Calcutta", "Guwahati", "Mumbai", "Chennai", "Bengaluru", "Hyderabad", "Pune", "Jaipur", "London",
         "New York", "abroad", "Nepal", "Kerala", "Maharashtra", "Bihar", "Gujarat", "Varanasi", "Benares", "Kashi",
         "Haridwar", "Pushkar", "north India", "south India", "western India", "eastern India", "the east", "all over India",
         "a region", "Smarta", "Vaishnava", "Hindu", "a sect", "communities", "January", "February", "March", "April", "June",
         "July", "August", "October", "November", "December", "May 4", "Sept 16", "15 September", "17 September",
         "29 September", "30 September", "September 16", "2027-09-16", "the 16th", "2026", "2028", "autumn", "winter",
         "spring", "monsoon", "Chaitra", "Vasant"),
    ),
}
PP_BAN = re.compile("|".join(f"(?:{rx})" for rx, _ in PP_CLASSES.values()), re.IGNORECASE)
# Words the page DOES print: not caught by any class, and each printed (page or registry entry).
_SURVIVORS = (
    "Pitru Paksha", "Pitru Paksha 2027", "Krishna Pratipada", "Pratipada", "Purnima", "Dwitiya", "Ashwina", "Bhadrapada",
    "amanta", "purnimanta", "Drik Panchang", "New Delhi", "IST", "ephemeris", "sunrise", "sunset", "Thursday", "Wednesday",
    "Friday", "fortnight", "waxing", "waning", "sixteenth", "thirtieth", "12 degrees", "Moon", "Sun", "tithi", "civil days",
    "the new moon", "the early hours of Thursday, before sunrise", "early on Friday morning",
    "early Friday morning", "about a quarter of an hour", "a little over 25 hours", "cities further east", "closing day",
    "the rites kept in it", "festival calendar", "panchang", "Change city", "clock time", "the same Thursday in New Delhi",
    "this page uses the sunrise rule and no other", "16 September 2027", "next month’s name", "the month’s name",
    "window", "rite", "festival", "calendar", "which day the Pratipada belongs to", "use the Panchang for your city",
    "the margin at Friday’s sunrise is narrow", "own computation", "how long it lasts", "who they are for",
)
# Names the page must not carry in any form (lower-case substrings of the rendered page, the template's visible text and
# the registry entry).
_NAMES_ABSENT = (
    "shraddha", "shraaddha", "shradh", "tarpan", "pind", "kusha", "darbha", "sesame", "crow", "brahmin", "brahmana",
    "priest", "gaya", "ancestor", "ancestral", "forefather", "manes", "departed", "mourning", "remembrance", "obligation",
    "pitri", "pitrupaksha", "pitru dosh", "mahalaya", "sarva pitru", "amavasya", "navratri", "anvadhan", "chaturmasa",
    "ishti", "ashwina begins", "purnima shraddha", "aparahna", "afternoon", "midday", "madhyahna", "observance_window",
    "prevailing", "16-day", "15-day", "sixteen days", "fifteen days", "begins a day earlier", "onam", "hartalika", "anant",
    "rishi", "ganesh", "2026", "2028", "kolkata", "guwahati", "vivah", "remed", "29 september", "30 september",
    "15 september", "17 september", "rikta", "auspicious",
)


def _pp_iso(slug: str = "pitru-paksha", year: int = 2027) -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == slug).dates[year]


def _pp() -> date:
    return date.fromisoformat(_pp_iso())


def _day(d: date) -> str:
    """'Thursday, 16 September 2027' from a date, with no zero-padded day."""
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


def _pp_bounds() -> tuple[datetime, datetime]:
    """The 2027 Krishna Pratipada (index 15), found from Thursday's own New Delhi sunrise (the one sunrise inside it)."""
    return _bounds(_sun(_pp())[0], _PRATIPADA)


def _sunrise_idx(day: date, where=_DELHI) -> int:
    return _idx(_sun(day, where)[0])


def _window_words(start: datetime, end: datetime) -> tuple[str, str]:
    """The page's window words, DERIVED from the instants (the verdict is the inequalities, never the page text)."""
    d0, d1 = start.date(), end.date()
    sr0 = _sun(d0)[0]
    if _midnight(d0) < start < sr0:
        sw = f"the early hours of {start:%A}, before sunrise"
    elif start < _noon(d0):
        sw = f"{start:%A} morning, after sunrise"
    else:
        sw = f"{start:%A} afternoon or later"
    sr1 = _sun(d1)[0]
    gap = sr1 - end
    if d1 == start.date():
        ew = f"later the same day, {end:%A}"
    elif timedelta(minutes=10) < gap < timedelta(minutes=20):
        ew = f"early on {end:%A} morning, about a quarter of an hour before {end:%A}’s sunrise in New Delhi"
    elif gap >= timedelta(minutes=20):
        ew = f"well before sunrise on {end:%A}, more than twenty minutes ahead of it"
    elif gap > timedelta(0):
        ew = f"just before sunrise on {end:%A}, under ten minutes ahead of it"
    else:
        ew = f"{end:%A} after sunrise"
    return sw, ew


def _duration_words(start: datetime, end: datetime) -> str:
    h = (end - start).total_seconds() / 3600
    if 25 <= h < 26:
        return "a little over 25 hours"
    return f"{h:.1f} hours"


def _gate():
    import importlib.util
    import sys

    spec = importlib.util.spec_from_file_location(
        "verify_learn_article_dates_pp", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_pp"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_pp_registry_row_the_weekdays_and_the_ephemeris_agree():
    from astro_ai import adhik_maas, chart
    from astro_ai.festival_registry import FESTIVALS

    assert chart._TITHI_NAMES[_PURNIMA] == "Purnima" and chart._TITHI_NAMES[_PRATIPADA] == "Pratipada"
    assert chart._TITHI_NAMES[_DWITIYA] == "Dwitiya" and chart._TITHI_NAMES[_AMAVASYA] == "Amavasya"
    row = next(f for f in FESTIVALS if f.slug == "pitru-paksha")
    assert _pp_iso() == "2027-09-16" and row.name_en == "Pitru Paksha (begins)"
    assert row.rule == "Ashwina Krishna Pratipada (purnimanta), the tithi that opens the shraddha fortnight"
    assert json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["pitru-paksha"]["dates"]["2027"] == _pp_iso()
    pp = _pp()
    assert [(pp + timedelta(days=k)).strftime("%A") for k in (-1, 0, 1)] == ["Wednesday", "Thursday", "Friday"]
    assert _day(pp) == "Thursday, 16 September 2027"
    # The page's own words follow the registry date and weekdays, so a moved registry date turns this red.
    assert S1.startswith(f"Pitru Paksha 2027 begins on {_day(pp)} (Drik Panchang, New Delhi)")
    assert S3.startswith(f"Pitru Paksha 2027 begins on {_day(pp)} (Drik Panchang, New Delhi)")
    # The page says the day is "Ashwina, Krishna Pratipada": the registry rule names the same month and tithi.
    assert M1.endswith("Ashwina, Krishna Pratipada.") and row.rule.startswith("Ashwina Krishna Pratipada (purnimanta)")
    assert "purnimanta" in M2 and "amanta" in M3 and "Bhadrapada, Krishna Pratipada" in M3
    # No Adhik month in 2027: Bhadrapada and Ashwina are nija months, so the naming above is not an intercalary one. DATA only.
    assert adhik_maas.intercalary_months(2027) == ()
    # DATA FLAG for #1764, never printed: the registry's observance_window is an unsourced term here (0 hits in
    # knowledge/*.md, below).
    assert row.observance_window == "aparahna, Pratipada prevailing"
    # DATA FLAG: the registry's copy is wholly unsourced (shraddha, tarpan, sesame, kusha, crow, cow, dog, south, "a day
    # earlier", Sarva Pitru Amavasya); pinned here as data, pinned absent from the page below.
    assert "tarpan" in row.observance and "sesame" in row.observance and "a day earlier" in row.significance
    # DATA FLAG: the closing day. Drik prints Sarva Pitru Amavasya on 29 September 2027 (the registry's mahalaya-amavasya
    # row), but this site's sunrise rule puts the Amavasya at THURSDAY 30 September's sunrise (Wed 29 10:55 -> Thu 30
    # 08:06 IST). A one-day disagreement, recorded here as data and never printed.
    mah = next(f for f in FESTIVALS if f.slug == "mahalaya-amavasya")
    assert mah.dates[2027] == "2027-09-29" and mah.dates[2026] == "2026-10-10"
    d29, d30 = date(2027, 9, 29), date(2027, 9, 30)
    assert (_sunrise_idx(d29), _sunrise_idx(d30)) == (28, _AMAVASYA)
    a_start, a_end = _bounds(_sun(d30)[0], _AMAVASYA)
    assert abs((a_start - datetime(2027, 9, 29, 10, 55, 41, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((a_end - datetime(2027, 9, 30, 8, 6, 6, tzinfo=_IST)).total_seconds()) <= 2
    # DATA FLAG: the registry's own dates give 14 civil days inclusive, in 2026 and in 2027 (the pitru-dosh pages say 15 and 16).
    for year in (2026, 2027):
        first, last = date.fromisoformat(row.dates[year]), date.fromisoformat(mah.dates[year])
        assert (last - first).days + 1 == 14, year
    # Controls: the weekday and date checks are not vacuous.
    assert _day(pp + timedelta(days=1)) == "Friday, 17 September 2027" and _day(pp) != _day(pp + timedelta(days=1))


def test_pp_the_sunrise_tithi_table_exactly_one_new_delhi_sunrise_falls_in_the_pratipada_and_further_east_two_do():
    pp = _pp()
    wed, thu, fri = (pp + timedelta(days=k) for k in (-1, 0, 1))
    # S7B: the tithi at each sunrise, by the site's own names (14 Purnima, 15 Pratipada, 16 Dwitiya).
    got = [(_sunrise_idx(d), _name(_sun(d)[0])) for d in (wed, thu, fri)]
    assert got == [(14, "Purnima"), (15, "Pratipada"), (16, "Dwitiya")]
    assert S7B == (f"By that rule, in New Delhi the tithi at {wed:%A}’s sunrise is {got[0][1]}, at {thu:%A}’s sunrise it is "
                   f"{got[1][1]}, and at {fri:%A}’s sunrise it is {got[2][1]}.")
    # S7C: of every New Delhi sunrise from Monday to Sunday exactly one has the Pratipada (index 15) running, Thursday's.
    days = [pp + timedelta(days=k) for k in range(-3, 4)]
    start, end = _pp_bounds()
    inside = [d for d in days if start <= _sun(d)[0] <= end]
    assert inside == [thu] and [d for d in days if _sunrise_idx(d) == _PRATIPADA] == [thu]
    assert _sun(wed)[0] < start < _sun(thu)[0] < end < _sun(fri)[0]
    # The Thursday margin is more than an hour; the FRIDAY margin is narrow: its sunrise is 10 to 20 minutes AFTER the end.
    # That is why the page says "in New Delhi", calls the margin narrow, and says another city can differ.
    assert _sun(thu)[0] - start > timedelta(hours=1)
    assert timedelta(minutes=10) < _sun(fri)[0] - end < timedelta(minutes=20)
    assert start - _sun(wed)[0] > timedelta(hours=15)
    # S7: a tithi can span two civil days (the Pratipada starts on one date and ends on the next).
    assert start.date() == thu and end.date() == fri
    # S9B: the Pratipada is still running early on Friday, before Friday's sunrise: the disclosure is true.
    assert _idx(end - timedelta(minutes=5)) == _PRATIPADA and _idx(_sun(fri)[0]) == _DWITIYA
    # Thursday's sunset is still Pratipada, Wednesday's is still Purnima: data, never printed.
    assert _idx(_sun(thu)[1]) == _PRATIPADA and _idx(_sun(wed)[1]) == _PURNIMA
    # S8B's "computed here ... differ by a few minutes": Drik's printed times (Pratipada "upto 05:51 AM, Sep 17" and Purnima
    # "upto 04:32 AM", re-fetched 2026-12-21 in raw HTML) are earlier than the site's by well under five minutes.
    drik_end = datetime(2027, 9, 17, 5, 51, tzinfo=_IST)
    assert timedelta(0) < end - drik_end < timedelta(minutes=5)
    p_start, p_end = _bounds(start - timedelta(minutes=5), _PURNIMA)
    drik_p_end = datetime(2027, 9, 16, 4, 32, tzinfo=_IST)
    assert timedelta(0) < p_end - drik_p_end < timedelta(minutes=5)
    # S9: the Purnima is the tithi at Wednesday's sunrise and ends in the early hours of Thursday, before sunrise.
    assert p_start < _sun(wed)[0] < p_end and abs((p_end - start).total_seconds()) <= 2
    assert _midnight(thu) + timedelta(hours=2) < p_end < _sun(thu)[0] and p_end.date() == thu
    # The Dwitiya begins the instant the Pratipada ends: data, never printed.
    assert _idx(end + timedelta(seconds=2)) == _DWITIYA and _idx(end - timedelta(seconds=2)) == _PRATIPADA
    # CONTROL: further EAST the Friday margin flips. Kolkata's and Guwahati's Friday sunrises fall BEFORE the Pratipada
    # ends (Kolkata about 29 minutes, Guwahati about 43), so the Pratipada is running at TWO sunrises there, Thursday's and
    # Friday's, and the tithi at Friday's sunrise is Pratipada, not Dwitiya. "In New Delhi" is load-bearing, and S8C is true.
    for where in (_KOLKATA, _GUWAHATI):
        fri_sr, thu_sr, wed_sr = _sun(fri, where)[0], _sun(thu, where)[0], _sun(wed, where)[0]
        assert fri_sr < _sun(fri)[0] and fri_sr < end and start < thu_sr < fri_sr < end
        assert (_sunrise_idx(wed, where), _sunrise_idx(thu, where), _sunrise_idx(fri, where)) == (14, 15, 15), where
    assert timedelta(minutes=20) < end - _sun(fri, _KOLKATA)[0] < timedelta(minutes=40)
    assert timedelta(minutes=35) < end - _sun(fri, _GUWAHATI)[0] < timedelta(minutes=50)
    # ... and the control is not vacuous: New Delhi's own Friday sunrise tithi is NOT Pratipada.
    assert _sunrise_idx(fri) != _PRATIPADA and _sunrise_idx(wed) != _PRATIPADA
    # Controls: the Pratipada is at NO New Delhi sunrise a day away.
    assert _sunrise_idx(wed) != _PRATIPADA and _sunrise_idx(fri) != _PRATIPADA


def test_pp_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move():
    pp = _pp()
    thu, fri = pp, pp + timedelta(days=1)
    start, end = _pp_bounds()
    # "in the early hours of Thursday, before sunrise": Thursday 00:00 < start < Thursday's sunrise.
    assert _midnight(thu) < start < _sun(thu)[0]
    assert _idx(start - timedelta(seconds=2)) == _PURNIMA and _idx(start + timedelta(seconds=2)) == _PRATIPADA
    # "early on Friday morning, about a quarter of an hour before Friday's sunrise in New Delhi": the end is on Friday,
    # before Friday's sunrise, by more than ten and less than twenty minutes.
    assert end.date() == fri and end < _sun(fri)[0]
    assert timedelta(minutes=10) < _sun(fri)[0] - end < timedelta(minutes=20)
    assert _idx(end - timedelta(seconds=2)) == _PRATIPADA and _idx(end + timedelta(seconds=2)) == _DWITIYA
    # "after a little over 25 hours": at least 25 and under 26.
    assert timedelta(hours=25) <= end - start < timedelta(hours=26)
    # The words, derived from the numbers, are the words the page and the FAQ print.
    sw, ew = _window_words(start, end)
    assert (sw, ew) == ("the early hours of Thursday, before sunrise",
                        "early on Friday morning, about a quarter of an hour before Friday’s sunrise in New Delhi")
    assert _duration_words(start, end) == "a little over 25 hours"
    assert f"as beginning in {sw}, and ending {ew}, after a little over 25 hours." in S8
    a2 = _article().faqs[1]["a"].replace("'", "’")
    assert f"the Pratipada begins in {sw}, and ends {ew}, after a little over 25 hours" in a2
    # The same ephemeris, to the second (the ONE place exact instants are pinned): Thu 04:33:33 -> Fri 05:52:21 IST.
    assert abs((start - datetime(2027, 9, 16, 4, 33, 33, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 9, 17, 5, 52, 21, tzinfo=_IST)).total_seconds()) <= 2
    # Controls: the words are DERIVED from the instants, so moving an instant across a bound moves the words and the
    # inequalities above go red. A page that kept these words while the ephemeris moved would be caught.
    assert _window_words(start - timedelta(hours=5), end)[0] == "Wednesday afternoon or later"
    assert _window_words(start + timedelta(hours=2), end)[0] == "Thursday morning, after sunrise"
    assert _window_words(start + timedelta(hours=9), end)[0] == "Thursday afternoon or later"
    assert _window_words(start, end - timedelta(minutes=10))[1].startswith("well before sunrise on Friday")
    assert _window_words(start, end + timedelta(minutes=10))[1].startswith("just before sunrise on Friday")
    assert _window_words(start, end + timedelta(minutes=20))[1] == "Friday after sunrise"
    assert _window_words(start, end - timedelta(hours=8))[1] == "later the same day, Thursday"
    assert not (timedelta(minutes=10) < _sun(fri)[0] - (end + timedelta(minutes=8)) < timedelta(minutes=20))
    assert not (timedelta(minutes=10) < _sun(fri)[0] - (end - timedelta(minutes=8)) < timedelta(minutes=20))
    assert _duration_words(start, end + timedelta(hours=1)) == "26.3 hours"
    assert _duration_words(start, end - timedelta(hours=2)) == "23.3 hours"
    assert not (timedelta(hours=25) <= (end + timedelta(hours=1)) - start < timedelta(hours=26))
    assert not (_midnight(thu) < start - timedelta(hours=6) < _sun(thu)[0])


def test_pp_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these(client):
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
    order = [text.index(s) for s in (S1, S2, TIP, S3, S5, S6, M1, S7, S8, S8C, S9, S9B, C_A)]
    assert order == sorted(order)
    # S1 and S3 are each on ONE physical line (the date gate attributes a date by its source line) and name Drik Panchang;
    # no line carries two dates.
    lines = [ln.strip() for ln in _template_nocomment().splitlines() if "September" in ln]
    assert len(lines) == 2, lines
    assert lines[0] == ('<p>Pitru Paksha 2027 begins on <strong>Thursday, 16 September 2027 (Drik Panchang, New Delhi)</strong>, '
                        'on Krishna Pratipada, the first tithi of the waning fortnight. This page gives the date, how it is '
                        'reckoned, and which day the Pratipada belongs to.</p>')
    assert lines[1] == ('<p>Pitru Paksha 2027 begins on <strong>Thursday, 16 September 2027 (Drik Panchang, New Delhi)</strong>, '
                        'in IST. That is the date this site&rsquo;s festival calendar and its <a href="/festivals">'
                        'festivals page</a> carry.</p>')
    assert all(len(re.findall(r"\b\d{1,2} September\b", ln)) == 1 and "Drik Panchang" in ln and "Pitru Paksha" in ln
               for ln in lines)
    # The date gate reads the page as strict, with every date attributed, and Drik's date is the registry's.
    gate = _gate()
    assert gate.is_strict(Path(f"{SLUG}.html"))
    claims, unclaimed, _n, _bare = gate.collect_claims()
    mine = [c for c in claims if c.path.name == f"{SLUG}.html"]
    assert len(mine) == 2 and not [u for u in unclaimed if u.path.name == f"{SLUG}.html"]
    assert _template_source().startswith("{# lastmod: 2026-12-21 #}")
    # The source stamp sits next to the date, as a Jinja comment that never renders.
    src = _template_source()
    assert "geoname-id 1261481" in src and "re-fetched 2026-12-21" in src and "backend-engineer" in src
    assert "HTTP 404" in src and "claims none for Drik" in src
    assert "geoname-id" not in text and "backend-engineer" not in text
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph, or a dropped one, is red.
    assert (S5 + " More.") not in _paragraphs(client) and S5 in _paragraphs(client)
    assert _paragraphs(client).count(S2) == 1 and _paragraphs(client).count(S8C) == 1 and _paragraphs(client).count(S9) == 1


def test_pp_the_page_attributes_the_date_to_drik_agrees_with_the_sunrise_rule_and_claims_no_rule_for_drik(client):
    text = _text(client)
    visible, registry = _visible_template_text(), _registry_text()
    # S5, S7C, S9 and S9B are the whole of the page's reckoning claim: the sunrise rule explained below gives the same
    # Thursday in New Delhi, the one day the Pratipada runs at sunrise there, and the page uses the sunrise rule and no other.
    for s in (S5, S7C, S9, S9B):
        assert s in text, s
    assert text.count("the same Thursday") == 1 == S5.count("the same Thursday")
    assert text.count("sunrise rule") == 3 == S5.count("sunrise rule") + S9.count("sunrise rule") + S9B.count("sunrise rule")
    assert text.count("this page uses the sunrise rule and no other") == 1
    # The sunrise rule is stated once as a general rule (S7), once as a count of days (S7C), and never as "the rule gives
    # Thursday" or as a rule Drik applies.
    assert text.count("running at sunrise") == 2 == S7.count("running at sunrise") + S7C.count("running at sunrise")
    for body in (text, visible, registry):
        assert not re.search(PP_CLASSES["rule_claims"][0], body, re.IGNORECASE), body
    # `because` is on the page once, in the shared "no sourced window" clause; the page prints no midnight and no noon.
    assert text.lower().count("because") == 1 == S2.lower().count("because")
    for body in (text, visible, registry):
        assert not re.search(r"midnight|midday|madhyahna|aparahna|afternoon|\bnoon\b|prevailing", body, re.IGNORECASE), body
    # Drik's own facts are the date, the month naming and nothing about how Drik chooses (its festival page returned HTTP
    # 404, so no Drik rule was read): the only sentences that name a rule are the page's own.
    assert not re.search(r"drik[^.]{0,60}\b(?:rule|reckon|chooses|counts|applies|uses|follows)", text, re.IGNORECASE)
    assert not re.search(r"drik[^.]{0,60}\b(?:rule|reckon|chooses|counts|applies|uses|follows)", registry, re.IGNORECASE)
    # The month paragraph says what Drik PRINTS, and what each count would call the day; never that the SITE follows one.
    assert "this site’s calendar follows" not in text and "follows" not in text.lower()
    assert "more important" not in text and "spiritual" not in text
    # Controls: the check does catch a rule given, and does not catch what the page says.
    assert re.search(PP_CLASSES["rule_claims"][0], "so the sunrise rule gives Thursday", re.IGNORECASE)
    assert re.search(PP_CLASSES["rule_claims"][0], "Drik Panchang applies the sunrise rule", re.IGNORECASE)
    assert re.search(PP_CLASSES["rule_claims"][0], "this site’s calendar follows the amanta month", re.IGNORECASE)
    assert not re.search(PP_CLASSES["rule_claims"][0], " ".join((S5, S7B, S7C, S9, S9B, M1, M4, M5)), re.IGNORECASE)
    # The corpus lines the page rests on, as printed (1-based line numbers in the module docstring; 0-based here).
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "Look at the sunrise to determine a Tithi." in ref[2378] and "span 2 civil days" in ref[2379]
    assert "changes by exactly 12°" in ref[2111] and "tithis 1–15 are Shukla" in ref[2119] and ref[2120].startswith("16–30 Krishna")
    assert "Moon ahead by 180°–360°" in ref[2119] and "paksha is waning" in ref[2119] and "paksha is waxing" in ref[2118]
    # Rao Table 3: the Pratipada row is the 16th tithi in the Krishna column (the second column), the 1st in the Shukla one.
    assert ref[2126].startswith("| Shukla | Krishna | Name")
    assert ref[2128] == "| 1st | 16th | Pratipat / Pratipada / Padyami | Sun |"
    assert ref[2142].startswith("| 15th | — | Paurnami") and "(Full Moon)" in ref[2142]
    assert "lord" not in text.lower() and "Saturn" not in text and "Saturn" not in registry
    assert ref[2145].startswith("**Naming convention**") and "paksha first" in ref[2145] and "Krishna Saptami" in ref[2146]
    assert "A tithi can exceed 24 hours" in ref[2387]
    assert "Purnimanta vs amanta" in ref[2405]
    assert "AMANTA, new months starts just after AMAVASYA" in ref[2408] and "SUKLANTA, month ends" in ref[2408]
    # S6: "the sixteenth tithi ... the first of the Krishna fortnight" is the 16th row of the Krishna column.
    assert S6.startswith("Krishna Pratipada is the sixteenth tithi, the first of the waning, Krishna, fortnight")
    # The corpus names the Sun as lord of the Pratipada (L2129) and Rao's "more important for spiritual matters" (L2415): neither
    # is printed.
    assert "more important for spiritual matters" in " ".join(ref[2413:2416])


def test_pp_only_16_september_2027_and_these_digits_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        # One month name on the page, September, only ever after 16.
        assert set(_MONTHS.findall(body)) == {"September"}, where
        assert set(re.findall(r"\b(\d{1,2}) September\b", body)) == {"16"}, where
        assert len(re.findall(r"\b16 September\b", body)) == len(re.findall(r"\bSeptember\b", body)), where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        assert not re.search(r"\d:\d\d|\b\d{1,2}\.\d{2}\b", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(minutes?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body), where
        assert set(re.findall(r"\b(\d+) hours?\b", body)) <= {"25"}, where
        for other in ("15 September", "17 September", "29 September", "30 September", "14 September", "13 September"):
            assert other not in body, (where, other)
    # The digits: the date and year, "12 degrees", "a little over 25 hours"; nothing else.
    assert set(re.findall(r"\d+", text)) == {"16", "2027", "12", "25"}
    assert set(re.findall(r"\d+", template)) == {"16", "2027", "12", "25"}
    assert set(re.findall(r"\d+", registry)) == {"16", "2027", "25"}
    # The date is on the page twice (the callout, the date paragraph) and in the template twice; "16 September" nowhere else.
    assert text.count("16 September") == 2 == template.count("16 September")
    assert text.count("September") == 2 and template.count("September") == 2
    assert text.count("16 September 2027") == 2
    # Pitru Paksha 2027 and the date's year in S1 and in S3 (two each), and the closing callout's "carries 2027 only".
    assert text.count("2027") == 2 + 2 + 1 == template.count("2027")
    assert text.count("12 degrees") == 1 and text.count("a little over 25 hours") == 1
    # The weekdays: Wednesday, Thursday and Friday, and no other; Wednesday and Friday never dated.
    assert {d for d in _WEEKDAYS if d in text} == {"Wednesday", "Thursday", "Friday"}
    assert {d for d in _WEEKDAYS if d in template} == {"Wednesday", "Thursday", "Friday"}
    assert {d for d in _WEEKDAYS if d in registry} == {"Wednesday", "Thursday", "Friday"}
    for body in (text, template):
        for day in ("Wednesday", "Thursday", "Friday"):
            assert body.count(day) == sum(s.count(day) for s in SENTENCES), day
    assert re.findall(r"Thursday, \d+ \w+ \d{4}", text) == ["Thursday, 16 September 2027"] * 2
    assert not re.search(r"(Wednesday|Friday)[^.;]{0,25}\d", text.replace("Wednesday’s", "Wednesday").replace("Friday’s", "Friday")
                         .replace("a little over 25 hours", ""))
    assert not re.search(r"\b(?:Wednesday|Friday), \d", text)
    # Controls: the patterns catch what they forbid.
    assert set(re.findall(r"\d+", "16 September 2027 and 17 September")) == {"16", "2027", "17"}
    assert re.findall(r"\b(\d{1,2}) September\b", "17 September") == ["17"]
    assert _MONTHS.search("in March") and _MONTHS.search("16 September") and not _MONTHS.search("may differ")
    assert re.search(r"\d:\d\d", "at 04:33") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 9 am", re.IGNORECASE)
    assert re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "the 16th") and not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "sixteenth")


def test_pp_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    # Computed from the pinned sentences, then pinned as literals so a miscount of either shows.
    expected = {"Pitru Paksha": 2, "Drik Panchang": 5, "Pratipada": 11, "Krishna": 6, "Purnima": 2, "Dwitiya": 1, "Ashwina": 2,
                "Bhadrapada": 1, "amanta": 1, "purnimanta": 1, "Thursday": 8, "Wednesday": 3, "Friday": 5, "New Delhi": 7,
                "IST": 1, "rite": 3, "clock time": 2, "sunrise": 16, "fortnight": 6, "tithi": 10, "festivals page": 2,
                "Panchang": 7, "panchang": 1}
    for word, n in expected.items():
        assert sum(s.count(word) for s in SENTENCES) + TIP.count(word) == n, word
        assert text.count(word) == n, word
        assert template.count(word) == n, word
    # Purnima and Dwitiya are named in S7B and S9 only; Dwitiya once, with no date, link or detail.
    assert text.count("Dwitiya") == 1 == S7B.count("Dwitiya")
    assert "<a" not in re.search(r"<p>A tithi belongs.*?</p>", _template_nocomment(), flags=re.S).group(0)
    # A stray extra mention fails the count rather than hiding.
    assert (text + " Dwitiya").count("Dwitiya") == 2 != 1
    # S2/M-block: both counts named; Ashwina is the month the page uses, Bhadrapada is named only as the amanta count's name
    # for the same day, and the page never says the SITE follows either count.
    assert text.count("This page uses the name Drik prints, Ashwina.") == 1
    assert "purnimanta" in text and "amanta" in text and text.count("Ashwina") == 2 and text.count("Bhadrapada") == 1
    assert "Ashwina" in registry and "Bhadrapada" in registry and "purnimanta" in registry
    # No other month name, no school, no deity, no sibling festival (the related slugs carry them).
    for word in ("Kartika", "Shravana", "Chaitra", "Margashirsha", "Adhik", "adhika", "nija", "smarta", "vaishnava", "sect",
                 "Vishnu", "Shiva", "Yama", "Ganesh", "Anant", "Rishi", "Navratri", "Mahalaya", "Amavasya", "Pitrupaksha",
                 "Pitri", "Pitru Dosh"):
        assert word not in text and word not in registry and word not in template, word
    # "Pitru" appears only as the name "Pitru Paksha".
    for body in (text, registry, template):
        assert body.count("Pitru") == body.count("Pitru Paksha") > 0


def test_pp_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        for cls, (rx, _positives) in PP_CLASSES.items():
            found = re.search(rx, body, re.IGNORECASE)
            assert not found, (where, cls, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
        found = PP_BAN.search(body)
        assert not found, (where, found.group(0))
        low = body.lower()
        for name in _NAMES_ABSENT:
            assert name not in low, (where, name)
        # Only September, and only 16: the other months are caught by the months pattern too.
        assert not _MONTHS.search(body.replace("September", "")), where
    # The audit comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    src = _template_source()
    for word in ("Mahalaya", "tarpan", "Sarva Pitru Amavasya", "aparahna", "Kolkata", "Guwahati"):
        assert word in src and word not in rendered, word
    # Positive controls: every class catches every word it exists for.
    for cls, (rx, positives) in PP_CLASSES.items():
        assert len(positives) >= 15, cls
        for written in positives:
            assert re.search(rx, written, re.IGNORECASE), (cls, written)
            assert PP_BAN.search(written), (cls, written)
    # Survivor controls: the words the page DOES print trip no class, and each is printed on the page or the entry.
    whole = rendered + " " + registry
    for survivor in _SURVIVORS:
        assert not PP_BAN.search(survivor), survivor
        assert survivor.lower() in whole.lower(), survivor
    for sentence in SENTENCES + (TIP,):
        assert not PP_BAN.search(sentence), sentence
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "ravine", "festival", "Moon", "Thursday", "Wednesday", "Friday", "Pratipada", "Dwitiya",
                 "civil days", "ephemeris", "the sunrise rule explained below gives the same Thursday in New Delhi",
                 "the early hours of Thursday", "a little over 25 hours", "Pitru Paksha 2027", "sixteenth", "thirtieth",
                 "message", "rite", "writer", "flourishing", "prosperity", "cities further east", "early Friday morning",
                 "closing day", "dependent", "the new moon", "Purnima", "Krishna", "waning", "fortnight"):
        assert not PP_BAN.search(safe), safe
    # "crowd source" is the one deliberate hazard probe: `\bcrows?\b` must NOT fire on "crowd".
    assert not PP_BAN.search("crowd source")
    # The sentences that look closest to the banned shapes are not caught, and the shapes themselves are.
    for s in (S5, S9, S9B, S8, S8C, S7C, M2, M3, C_A, C_C):
        assert not PP_BAN.search(s), s
    assert PP_BAN.search("Drik Panchang applies the sunrise rule")
    assert PP_BAN.search("at midnight") and PP_BAN.search("the tarpan is done") and PP_BAN.search("the Sarva Pitru Amavasya")
    assert not PP_BAN.search("early on Friday morning") and PP_BAN.search("early on Sunday morning")
    assert not PP_BAN.search("cities further east") and PP_BAN.search("the east")
    assert not PP_BAN.search("Pitru Paksha") and PP_BAN.search("Pitru Dosh") and PP_BAN.search("Pitrupaksha")
    assert not PP_BAN.search("a quarter of an hour") and PP_BAN.search("an hour") and PP_BAN.search("2 hours")
    assert not PP_BAN.search("its closing day") and PP_BAN.search("it closes the fortnight")
    # A constructed bad page: each of these, appended to a good sentence, is caught.
    for bad in ("Tarpan with sesame and kusha is offered facing south.", "The crow, the cow and the dog are fed.",
                "Ancestors are remembered; it is not mourning.", "The fortnight is a 16-day period.",
                "Mahalaya Amavasya closes it.", "It begins a day earlier, on Purnima Shraddha.",
                "The shraddha is in the afternoon (aparahna).", "Avoid a wedding; it is not auspicious.",
                "Drik Panchang uses the sunrise rule.", "It is kept on 15 September.", "In Kolkata it is 17 September."):
        assert PP_BAN.search(S1B + " " + bad), bad


def test_pp_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert len(_html.unescape(a.title)) <= 60
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160 and len(_html.unescape(a.seo_title)) <= 60
    assert 3 <= len(a.faqs) <= 4
    assert a.title == "Pitru Paksha 2027: Date and How It Is Reckoned"
    assert a.seo_title == "Pitru Paksha 2027: Date, 16 September"
    assert a.seo_title.startswith("Pitru Paksha 2027")
    assert a.seo_description == ("Pitru Paksha 2027 begins on Thursday, 16 September (Drik Panchang, New Delhi), on Krishna "
                                 "Pratipada. Why sunrise in New Delhi gives the same day.")
    assert a.summary == ("Pitru Paksha 2027 begins on Thursday, 16 September 2027 (Drik Panchang, New Delhi), on Krishna "
                         "Pratipada. This page states the date, how it is reckoned, and which day the Pratipada belongs to "
                         "by the sunrise rule in New Delhi, with no clock time and no window for any rite.")
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    # NOT the pitru-dosh pages (a "dosh" card would imply a claim the page does not make) and NOT vivah-muhurat-2027: the
    # related cards are the registry's own, each a page that exists.
    assert a.related == ("anant-chaturdashi-2027", "rishi-panchami-2027", "navratri-2027", "mahalaya-amavasya-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert not [s for s in a.related if s.startswith("pitru-dosh") or s.startswith("vivah")]
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # Appended after Anant Chaturdashi 2027 (the registry order the festivals card depends on); Sarva Pitru Amavasya 2027 is
    # now the LAST article and this one the article before it. The
    # pitru-dosh pages also start with "pitru", so the stem is "pitru-paksha", and nothing else starts with it.
    assert [x.slug for x in ARTICLES if x.slug.startswith("pitru-paksha")] == [SLUG]
    assert {SLUG, "pitru-dosh", "pitru-dosh-remedies"} <= {x.slug for x in ARTICLES if x.slug.startswith("pitru")}
    # Chhath Puja 2027 (slice 34) is now the LAST article: any "last", "second-to-last" or "before those" in the comment above
    # predates it, and the pins below are the authority.
    assert ARTICLES[-1].slug == "chhath-puja-2027"  # slice 34; every pin below shifted by one again
    assert ARTICLES[-2].slug == "bhai-dooj-2027"  # slice 33; every pin below shifted by one again
    assert ARTICLES[-3].slug == "govardhan-puja-2027"  # slice 32; every pin below shifted by one again
    assert ARTICLES[-4].slug == "narak-chaturdashi-2027"  # slice 31; every pin below shifted by one again
    assert ARTICLES[-5].slug == "dhanteras-2027"  # slice 30; the pins below shifted by one
    assert ARTICLES[-6].slug == "karva-chauth-2027"  # slice 29; the comment above predates slices 28 and 29
    assert ARTICLES[-7].slug == "sharad-purnima-2027" and ARTICLES[-8].slug == "mahalaya-amavasya-2027"
    assert ARTICLES[-9] is a and ARTICLES[-10].slug == "anant-chaturdashi-2027"
    assert ARTICLES[-11].slug == "rishi-panchami-2027" and ARTICLES[-12].slug == "hartalika-teej-2027"
    assert len(ARTICLES) == 116
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence.
    row = next(f for f in FESTIVALS if f.slug == "pitru-paksha")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    assert n_sentences >= 8
    for word in ("shraddha", "tarpan", "sesame", "kusha", "crow", "pind", "brahmin", "gaya", "sarva pitru", "mahalaya",
                 "anvadhan", "obligation", "remembrance", "mourning", "aparahna"):
        assert not re.search(rf"\b{word}", page), word
    # The registry's observance_window is an unsourced term (#1764): it is data here, never printed or repeated.
    assert row.observance_window == "aparahna, Pratipada prevailing"
    assert "observance_window" not in page and "aparahna" not in page and "prevailing" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert not getattr(a, "llm_summary", "")
    # Controls: a copied registry sentence would be caught by the comparison above.
    first = " ".join(re.split(r"(?<=[.;—।])\s+", row.significance)[0].lower().split())
    assert first and first in (first + " " + page)


def test_pp_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them(client):
    from astro_ai.learn_registry import ARTICLES

    a = _article()
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert q1["q"] == "When is Pitru Paksha in 2027?"
    assert q2["q"] == "Why does the sunrise rule give Thursday for Pitru Paksha 2027 in New Delhi?"
    assert q3["q"] == "What does this page not give?"
    # 1: the date, the Drik source, the tithi as Drik prints it, the month naming under both counts.
    assert q1["a"].startswith(f"Pitru Paksha 2027 begins on {_day(_pp())}, as listed by Drik Panchang for New Delhi, on "
                              "Krishna Pratipada.")
    assert ("Drik Panchang prints the day as Ashwina, Krishna Pratipada, the purnimanta naming, in which a month ends with "
            "the waxing fortnight; the amanta count calls the same day Bhadrapada, Krishna Pratipada, so the day is the same "
            "under both.") in q1["a"]
    assert "This site's calendar" not in q1["a"] and "follows" not in q1["a"]
    # 2: the rule, the window words, the sunrise tithis, exactly one New Delhi sunrise, the same Thursday, the narrow margin
    # and the other-city disclosure; no rule claimed for Drik.
    start, end = _pp_bounds()
    sw, ew = _window_words(start, end)
    assert q2["a"].startswith("A tithi belongs to the day on which it is running at sunrise.")
    assert (f"the Pratipada begins in {sw}, and ends {ew}, after a little over 25 hours (computed here, not taken from "
            "Drik Panchang; another almanac may differ by a few minutes)").replace("’", "'") in q2["a"]
    assert ("so exactly one New Delhi sunrise falls within it, Thursday's: the tithi at Wednesday's sunrise is Purnima, at "
            "Thursday's it is Pratipada, and at Friday's it is Dwitiya.") in q2["a"]
    assert "That gives the same Thursday that Drik Panchang lists." in q2["a"]
    assert q2["a"].endswith("The margin at Friday's sunrise is narrow, and sunrise comes earlier in cities further east, so "
                            "the answer for another city can differ; use the Panchang for your city.")
    assert "rule Drik" not in q2["a"] and "Drik Panchang applies" not in q2["a"]
    # 3: what the page does not give, in its own words (the page's closing callout, condensed).
    assert q3["a"].startswith("It does not describe the fortnight, the rites kept in it, who they are for, how long it lasts, "
                              "how its days are assigned, or its closing day")
    assert "because this site has no sourced statement of any of these" in q3["a"]
    assert "The date is Drik Panchang's for New Delhi" in q3["a"] and "this site's own computation, given in words" in q3["a"]
    for f in a.faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        for other in ("2026", "2028", "15 September", "17 September", "29 September", "30 September", "14 September"):
            assert other not in both, other
        assert not PP_BAN.search(both.replace("'", "’")), (f["q"], PP_BAN.search(both.replace("'", "’")).group(0))
        assert set(re.findall(r"\d+", both)) <= {"2027", "16", "25"}, f["q"]
    # Textually distinct from every other article's FAQ answers, and from each other.
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not ({f["a"] for f in a.faqs} & others)
    assert len({f["a"] for f in a.faqs}) == len(a.faqs)
    # Controls: the distinctness test would catch a copied answer (Anant Chaturdashi's FAQ 3 is the nearest neighbour).
    ac = next(x for x in ARTICLES if x.slug == "anant-chaturdashi-2027")
    assert ac.faqs[2]["a"] not in {f["a"] for f in a.faqs}
    assert ({ac.faqs[2]["a"]} & others) and not ({ac.faqs[2]["a"]} & {f["a"] for f in a.faqs})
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


def test_pp_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Pitru Paksha 2027" in r.text
    # Control: the patch is live (a patched storage call raises), so a page that called it would have failed.
    with pytest.raises(AssertionError):
        storage.get("x")
    with pytest.raises(AssertionError):
        llm.generate_reading()


def test_pp_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 0
    # The links are the festivals page twice (S3, the closing callout) and the Panchang once (the tip).
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 1
    assert 'href="/learn/' not in _template_nocomment()
    low = html.lower()
    for word in ("pitru-dosh", "dosh", "vivah", "muhurat", "remed", "saturn", "jupiter", "manglik", "griha", "wedding",
                 "diwali", "navratri", "gochar", "hartalika", "janmashtami", "onam", "dussehra", "rishi", "anant"):
        assert word not in low, word


def test_pp_anant_chaturdashi_links_here_and_the_edge_reaches_the_sitemap_index_the_card_and_the_strip(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for, next_with_articles
    from astro_ai.learn_registry import get_article
    from astro_ai.routes import festivals as festivals_route

    ac = get_article("anant-chaturdashi-2027")
    assert SLUG in ac.related and ac.related[-1] == SLUG
    assert ac.related == ("ganesh-chaturthi-2027", "onam-2027", "rishi-panchami-2027", SLUG)
    # The inbound edge is a related card on Anant Chaturdashi's page: a crawlable link, once, with no edit to its template.
    host = client.get("/learn/anant-chaturdashi-2027/")
    assert host.status_code == 200 and host.text.count(f'href="/learn/{SLUG}/"') == 1
    ac_src = (_TEMPLATES / "anant-chaturdashi-2027.html").read_text(encoding="utf-8")
    assert f'href="/learn/{SLUG}/"' not in ac_src and ac_src.startswith("{# lastmod: 2026-12-25 #}")
    assert "pitru" not in ac_src.lower()
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text
    # Controls: no other 2027 festival page was edited to link here, and the pitru-dosh pages do not link here.
    for other in ("diwali-2027", "ganesh-chaturthi-2027", "pongal-2027", "navratri-2027", "dussehra-2027", "onam-2027",
                  "krishna-janmashtami-2027", "nag-panchami-2027", "hartalika-teej-2027", "rishi-panchami-2027",
                  "anant-chaturdashi-2027", "pitru-dosh", "pitru-dosh-remedies", "vivah-muhurat-2027"):
        assert f'href="/learn/{SLUG}/"' not in (_TEMPLATES / f"{other}.html").read_text(encoding="utf-8"), other
    # The festivals card: `learn_article_for` matches by slug prefix, so this page is Pitru Paksha's, the pitru-dosh pages are
    # NOT (the stem is "pitru-paksha-"), and the Anant Chaturdashi row still finds its own page (a different festival).
    row = next(f for f in FESTIVALS if f.slug == "pitru-paksha")
    anant = next(f for f in FESTIVALS if f.slug == "anant-chaturdashi")
    assert learn_article_for(row).slug == SLUG and learn_article_for(anant).slug == "anant-chaturdashi-2027"
    # /festivals cuts its cards to six months ahead, so the card for 16 September 2027 is on the page from April 2027:
    # `today` is pinned, so the test does not depend on the date it runs.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 4, 15))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text and "2027-09-16" in r.text
    # The homepage "Coming up" strip uses the same helper. MEASURED, not guessed (2026-12-21): from 1 August 2027 the order
    # is (date, priority, slug); Anant Chaturdashi (2027-09-14) is the EIGHTH, this page (2027-09-16) the NINTH, Sarva Pitru
    # Amavasya (2027-09-29, the registry's day) the TENTH, and Navratri (2027-09-30) the ELEVENTH (re-measured 2026-12-22 when
    # that page landed). The eight- and nine-slug strips are therefore UNCHANGED by this page.
    strip8 = [art.slug for _d, _f, art in next_with_articles(date(2027, 8, 1), 8)]
    assert strip8 == ["nag-panchami-2027", "raksha-bandhan-2027", "krishna-janmashtami-2027", "hartalika-teej-2027",
                      "ganesh-chaturthi-2027", "rishi-panchami-2027", "onam-2027", "anant-chaturdashi-2027"]
    assert SLUG not in strip8
    strip9 = [art.slug for _d, _f, art in next_with_articles(date(2027, 8, 1), 9)]
    assert strip9 == strip8 + [SLUG]
    strip10 = [art.slug for _d, _f, art in next_with_articles(date(2027, 8, 1), 10)]
    assert strip10 == strip9 + ["mahalaya-amavasya-2027"]
    # A SHADOW, recorded and pinned (#1764): `learn_article_for` matches by slug prefix only, so once 2027's Pitru Paksha has
    # passed the card carries the 2028 date (4 September 2028) and still links THIS page, which carries 2027 only. A change
    # to the shadow is a red test, not a silent one.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 4, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2028-09-04" in r.text and "2027-09-16" not in r.text
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert f"/learn/{SLUG}/" not in r.text and row.dates[2028] == "2028-09-04"
    # Control: the page itself prints neither of the other years' dates.
    page = _text(client)
    assert "2026" not in page and "2028" not in page and "4 September" not in page and "17 September" not in page


def test_pp_the_hero_is_one_gold_tick_and_one_dark_bar_lying_wholly_across_it(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert 'id="title-pp27"' in svg and 'id="desc-pp27"' in svg and 'aria-labelledby="title-pp27 desc-pp27"' in svg
    assert "Pitru Paksha 2027" in svg and "Anant" not in svg and "Rishi" not in svg and "Dussehra" not in svg
    assert "<text" not in svg and "<image" not in svg and "<circle" not in svg and "<ellipse" not in svg
    # The header comment says what the picture is NOT.
    header = re.search(r"<!--(.*?)-->", svg, flags=re.S).group(1)
    assert "states no date, time or verdict" in " ".join(header.split())
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("flame", "lamp", "diya", "pot", "face", "figure", "sage", "star", "bow", "arrow", "deity", "text", "image",
                 "circle", "moon", "sun", "leaf", "grain", "wave", "thread", "knot", "idol", "crow", "water", "sesame"):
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


def test_pp_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # The page asserts no rule of its own for the festival because knowledge/*.md has none: a zero for the TERMS, not the
    # concept, and data/ was absent, so this is against the 11 knowledge/*.md files only. When a source lands this turns
    # red and the page's claim that it gives the date as Drik's is to be revisited, not edited around.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\bpitru paksha\b", r"\bpitrupaksha\b", r"\bshraa?ddha", r"\bshradh", r"\bsraddh", r"\btarpan", r"\bmahalaya",
                 r"\baparahn", r"\bsarva pitru", r"\bpinda?\b", r"\bkusha\b", r"\bdarbha\b", r"\bcrows?\b", r"\banvadhan",
                 r"\bashwina\b", r"\bgaya\b", r"\bpratipada shraddha", r"\bmadhyahn"):
        assert not re.search(term, whole), term
    # "Pratipada" is named once, in Rao's Table 3 row (L2129), and "Pitru Dosh" has a corpus line that is NOT this observance
    # (vedic_reference.md L1298: "Mentioned in some classical compilations"); "Pitris" is the Magha nakshatra's deity.
    pratipada = [ln for t in texts for ln in t.splitlines() if re.search(r"\bpratipad", ln)]
    assert len(pratipada) == 1 and "padyami" in pratipada[0]
    assert re.search(r"pitru dosh \| mentioned in some classical compilations", whole)
    # "Bhadrapada" and "Ashwina" as MONTHS have no corpus definition: every Bhadrapada hit is the nakshatra, the table row or
    # a tracker line, and Ashwina has no hit at all.
    hits = [ln for t in texts for ln in t.splitlines() if "bhadrapada" in ln]
    assert hits and not any(re.search(r"bhadrapada (?:month|shukla|krishna|masa)|month of bhadrapada", ln) for ln in hits)
    # Table 3, the Pratipada and Purnima rows, the sunrise rule and the amanta/suklanta fork are in the corpus.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    assert "| 1st | 16th | Pratipat / Pratipada / Padyami | Sun |" in ref and "| 15th | — | Paurnami / Paurnimasya" in ref
    assert "Look at the sunrise to determine a Tithi." in ref and "a Tithi may span 2 civil days" in ref
    assert "Within lunar calendar there are two types, AMANTA and SUKLANTA." in ref and "In\n> AMANTA, new months starts just" in ref
    assert "paksha first, then tithi name" in ref and "tithis 1–15 are Shukla and\n16–30 Krishna" in ref
    # Controls: the scan does find terms that ARE there.
    assert any("tithi" in t for t in texts) and any("amanta" in t for t in texts) and any("pratipada" in t for t in texts)
    assert re.search(r"\bpitru dosh\b", whole) and re.search(r"\bpitris\b", whole)
