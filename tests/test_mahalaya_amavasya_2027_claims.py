"""#2048 (slice 27): /learn/mahalaya-amavasya-2027/ states TWO dates for Sarva Pitru Amavasya 2027 and does not choose between
them: Wednesday, 29 September 2027 (Drik Panchang, New Delhi; the registry's `mahalaya-amavasya` row) and Thursday,
30 September 2027 (THIS SITE's sunrise reckoning at New Delhi), why they differ, the purnimanta/amanta month naming, and
nothing else.

This is the one slice where the registry and the site's own rule DISAGREE (the FINDING for #2048): Chaturdashi is running at
Wednesday's New Delhi sunrise (0-based `chart._tithi_at` index 28) and the Amavasya (index 29) at Thursday's, with exactly ONE
sunrise inside it and wide margins (Wednesday's sunrise 4 h 43 m before the start, Thursday's 1 h 53 m before the end). Kolkata,
Guwahati and Mumbai give the same Wednesday 28 / Thursday 29. For 2026 (10 October) and 2028 (18 September) the sunrise rule
and the registry agree, so only 2027 differs. The page states both, attributes each to its own source, and never says why Drik
prints Wednesday: Drik's own rule was NOT read (its festival-rule page returned HTTP 404 at the URLs guessed), and the registry's
own then-unsourced comment ("Amavasya prevailing through the aparahna window") was a term the corpus does not have (0 hits);
the comment is gone since #2087.

The date gate reads each date on its own physical line: the Drik line carries "Sarva Pitru" (the registry source), the other
carries "sunrise reckoning places the Amavasya" (a ComputedSource in scripts/verify_learn_article_dates.py: the first day in
registry-1 .. registry+1 whose New Delhi sunrise tithi is index 29). The tests below pin both, with controls that swap the dates
and drop the phrase and must turn the gate red.

NO clock time of any kind is printed. The page prints the window in WORDS ("the late morning of Wednesday", "early on Thursday
morning, a little under two hours after Thursday's sunrise in New Delhi", "about 21 hours") and this file pins the words as
inequalities against the ephemeris (exact instants once, at +/- 2 s, plus Drik's printed ends as DATA, never printed: Chaturdashi
"upto 10:54 AM" Wednesday, Amavasya "upto 08:05 AM" Thursday, fetched 2026-12-22 from Drik's day pages for New Delhi; the site's
instants are 1 m 41 s and 1 m 6 s later, so "within about two minutes" holds).

Corpus (src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition L2108-2112; Shukla 1-15 and Krishna 16-30, waning
L2118-2121; Table 3 rows "14th | 29th | Chaturdasi" L2142 and "-- | 30th | Amavasya (New Moon)" L2144 (the lord is never printed);
the paksha-first naming L2146-2147; the sunrise rule and "a Tithi may span 2 civil days" L2379-2381; a tithi can exceed 24 hours
L2388; amanta against suklanta L2408-2411. Mahalaya, Sarva Pitru as a rite, shraddha, tarpan, aparahna, Darsha, Anvadhan,
Ghatasthapana, Ashwina as a month have 0 word-bounded hits in knowledge/*.md (data/ was absent: against knowledge/*.md only), and
L2782 says "Amavasya-as-ancestral-rites" is "widely held but not in these books", so the page claims no rite. The month
paragraph's two-count derivation is [UNSOURCED-derived] from L2406-2419.

DATA FLAGS, pinned and never printed: (1) and (2), the registry's unsourced observance_window "aparahna, Amavasya
prevailing" and its unsourced significance and observance copy (shraddha, tarpan, sesame, kusha, the crow, Bengal Mahalaya and
the Devi), were RESOLVED by #2087 (the row now says only what Drik prints, plus a no-source line); flags (3) and (4) remain
open; (3) the registry's navratri row is also 2027-09-30 (Thursday) while the
Pratipada runs Thursday 08:06 to Friday early morning and holds no New Delhi sunrise: DATA only, the page never mentions it;
(4) the festivals card for 2028 is a year-blind shadow. The ban list below is class by class, each class with positive controls
and each word the page DOES print with a survivor control.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "mahalaya-amavasya-2027"
_ROOT = Path(__file__).resolve().parent.parent
_TEMPLATES = _ROOT / "src" / "astro_ai" / "templates" / "learn"
_STATIC = _ROOT / "src" / "astro_ai" / "static"
_KNOWLEDGE = _ROOT / "src" / "astro_ai" / "knowledge"
_EXPECTED = Path(__file__).resolve().parent / "festival_dates_expected.json"
_IST = ZoneInfo("Asia/Kolkata")
_DELHI = (28.6139, 77.2090)
_KOLKATA = (22.5726, 88.3639)
_GUWAHATI = (26.1445, 91.7362)
_MUMBAI = (19.0760, 72.8777)
_CHATURDASHI, _AMAVASYA = 28, 29  # 0-based `chart._tithi_at` index; the names are asserted below
_KEY = "sunrise reckoning places the amavasya"

# The page's sentences, verbatim (typographic apostrophes, as the page renders them; inline tags removed).
LABELS = ("In short", "Sunrise in YOUR city", "What this page does not give")
HEADINGS = ["The date, and where it comes from", "How the day is reckoned"]
CI1 = "Drik Panchang (New Delhi) lists Sarva Pitru Amavasya on Wednesday, 29 September 2027, in Ashwina, Krishna Amavasya."
CI2 = "This site’s sunrise reckoning places the Amavasya tithi on Thursday, 30 September 2027, in New Delhi."
CI3 = "The two dates differ by one day; this page shows which day the sunrise rule gives and does not choose between them."
TIP = ("A tithi starts and ends at a clock time, and sunrise moves a little from city to city. Open the Panchang and use "
       "its Change city box to see sunrise and sunset for your city and any date you choose.")
D1 = ("This site’s festival list files this day as Mahalaya Amavasya (Sarva Pitru); Drik Panchang prints it as Sarva Pitru "
      "Amavasya.")
D2 = "This site’s festivals page lists the Wednesday, as Drik Panchang does."
R1 = "Amavasya is the thirtieth and last tithi of the waning, Krishna, fortnight, and the classical table labels it the New Moon."
R1B = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly 12 "
       "degrees.")
R2 = "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
R2B = ("By that rule, in New Delhi the tithi at Wednesday’s sunrise is Krishna Chaturdashi, the 29th tithi, and at Thursday’s "
       "sunrise it is Amavasya.")
R2C = "So by the sunrise rule, the Amavasya falls on Thursday in New Delhi."
W1 = ("This site’s ephemeris reads the Amavasya as beginning in the late morning of Wednesday and ending early on Thursday "
      "morning, a little under two hours after Thursday’s sunrise in New Delhi, after about 21 hours.")
W1B = ("These times are computed here, not taken from Drik Panchang; the times Drik Panchang prints for the end of the "
       "Chaturdashi and of the Amavasya agree with them to within about two minutes.")
T1 = "The Amavasya spans two civil days, Wednesday and Thursday, so two dates are possible."
T1B = "The sunrise rule gives Thursday and Drik Panchang prints Wednesday."
T1C = "This page does not say why Drik Panchang prints Wednesday and does not choose between the two."
M1 = "Drik Panchang prints the day as Ashwina, Krishna Amavasya."
M2 = ("That is the purnimanta count, in which a month ends with the end of the waxing fortnight, so the waning fortnight "
      "takes the next month’s name.")
M3 = ("The amanta count starts a new month just after the Amavasya, so there the Amavasya is the last tithi of the month, "
      "which Drik Panchang names Bhadrapada.")
M4 = "The day is the same under both counts; only the month’s name differs."
N1 = "This page reads New Delhi only; for another city, use the Panchang."
C1 = "It does not describe what is kept on this day, who keeps it, or how it relates to any other day."
C2 = "It does not say which hours of any day suit any rite, and it does not say which of the two days to keep."
C3 = ("This site has no sourced statement of any of these, and a time that differs by city is better read from a local "
      "panchang than from a general page.")
C4 = "The Wednesday date is Drik Panchang’s for New Delhi."
C5 = "The Thursday date and the start and end of the Amavasya are this site’s own computation, and the page carries 2027 only."
C6 = "For the other dates this site tracks, see the festivals page."
CLOSE = " ".join((C1, C2, C3, C4, C5, C6))
# The paragraphs of the <article>, in order: nothing else is a <p>. Each is the WHOLE text of its own paragraph.
PARAS = [CI1, CI2, CI3, TIP, D1, D2, " ".join((R1, R1B)), " ".join((R2, R2B, R2C)), " ".join((W1, W1B)),
         " ".join((T1, T1B, T1C)), " ".join((M1, M2, M3, M4)), N1, CLOSE]
SENTENCES = (CI1, CI2, CI3, D1, D2, R1, R1B, R2, R2B, R2C, W1, W1B, T1, T1B, T1C, M1, M2, M3, M4, N1, C1, C2, C3, C4, C5, C6)
_PIECES = SENTENCES + (TIP,) + LABELS + tuple(HEADINGS)

_MONTHS = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# The ban list, class by class. Written fresh for this page; never loosened. Each class: (regex, positive controls it
# must catch). Words the page DOES print are in _SURVIVORS and must trip none of them. "Sarva Pitru" and "Amavasya" are the
# page's NAME and its subject, so they are not in a class; "Mahalaya" is printed exactly once and is counted below.
MA_CLASSES = {
    # every rite, offering, creature, grain, direction and place of the observance (all 0 hits in knowledge/*.md)
    "rites": (
        r"\bshraa?ddh|\bshradh|\bsraddh|\btarpan|\bpinda?\b|\bkusha\b|\bdarbha\b|\bsesame\b|\btil\b|\bcrows?\b|\bcows?\b"
        r"|\bdogs?\b|\bbrahmi?n|\bbrahmana|\bpriests?\b|\boffer(?:ing|ings|ed|s)?\b|\bfeed(?:s|ing)?\b|\bfed\b|\bsouth\b"
        r"|\bgaya\b|\bwater\b|\brice\b|\bfood|\bmeal|\bbathe|\bbath\b|\bsnan|\bgrass\b|\bsacred|\bhoma|\bhavan|\bpuja\b"
        r"|\bpooja|\bworship|\bprayer|\bmantra|\britual|\bceremon|\bpilgrim|\bdaan\b|\bcharity|\bdonat|\bgift",
        ("shraddha", "Shraaddha", "shradh", "tarpan", "tarpana", "pind", "pinda", "kusha grass", "darbha", "black sesame",
         "a crow", "the cow", "the dog", "a Brahmin", "Brahmana", "a priest", "an offering", "to feed", "facing south", "Gaya",
         "water", "rice", "food", "a meal", "a bath", "snan", "grass", "sacred", "homa", "puja", "Pooja", "worship", "a prayer",
         "a mantra", "the ritual", "a ceremony", "a pilgrimage", "daan", "charity", "donation", "a gift"),
    ),
    # persons and the language of loss: the page names no ancestor, no dead, no mourning, no obligation
    "persons": (
        r"\bancest|\bforefather|\bmanes\b|\bdepart(?:ed|ure)|\bdead\b|\bdeath|\bdie[ds]?\b|\bmourn|\bremem|\bobligat"
        r"|\bpitru dosh|\bpitri|\bpitrupaksha|(?<!sarva )\bpitru\b|\bsouls?\b|\bspirits?\b|\bparents?\b|\bfather|\bmother"
        r"|\bgrand|\bfamil|\bhousehold|\bdescendant|\bsons?\b|\bkin\b|\blineage|\bkarma|\bdosha?\b|\bwidow|\bkeeper|\bthe unknown",
        ("ancestors", "ancestral", "forefathers", "the manes", "the departed", "the dead", "death", "died", "mourning",
         "remembrance", "to remember", "obligation", "Pitru Dosh", "Pitri", "Pitrupaksha", "Pitru Paksha", "a soul",
         "the spirits", "parents", "father", "mother", "grandfather", "family", "household", "descendants", "a son", "kin",
         "lineage", "karma", "dosha", "a widow"),
    ),
    # sibling observances, named periods and the Bengal/Devi Mahalaya (the closing of a fortnight is never named)
    "named_periods": (
        r"\bnavratri|\bnavaratri|\bpratipada|\bpratipat|\bpitru paksha|\bdarsha|\bdarsh\b|\banvadhan|\bsomavati|\bsomvati"
        r"|\bshani amavasya|\bchaturmas|\bishti\b|\bghatasthapana|\bkalash|\bashwina begins|\bpurnima\b|\bdwitiya|\bvishwakarma"
        r"|\bsharad|\bdussehra|\bdasara|\bdiwali|\bganesh|\banant|\brishi panchami|\bhartalika|\bteej|\bonam\b|\bjanmashtami"
        r"|\bdurga|\bdevi\b|\bgoddess|\bbengal|\bsankranti|\bekadashi|\bvijayadashami|\bnine nights",
        ("Navratri", "Navaratri", "Pratipada", "Pratipat", "Pitru Paksha", "Darsha Amavasya", "Anvadhan", "Somavati",
         "Somvati Amavasya", "Shani Amavasya", "Chaturmasa", "Ishti", "Ghatasthapana", "Kalash", "Ashwina Begins", "Purnima",
         "Dwitiya", "Vishwakarma", "Sharad", "Dussehra", "Dasara", "Diwali", "Ganesh Chaturthi", "Anant Chaturdashi",
         "Rishi Panchami", "Hartalika", "Teej", "Onam", "Janmashtami", "Durga", "the Devi", "the Goddess", "Bengal",
         "Sankranti", "Ekadashi", "Vijayadashami", "nine nights"),
    ),
    # the clock, the afternoon and the muhurat; digits for any hour; the one "late morning", "under two hours", "21 hours" and
    # "about two minutes" the page prints. `(?<!...)` keeps exactly those.
    "time_of_day": (
        r"\baparahn|\bafternoon|\bnoon\b|\bmidday|\bmadhyahn|\bforenoon|\bpradosh|\bmidnight|\bevening|\bdawn|\bdusk"
        r"|\bnights?\b|(?<!thursday )(?<!late )\bmorning|\bmuhurt|\bmuhurat|\bkutup|\brohin|\babhijit|\blagna|\brahu"
        r"|\bprevailing|\b\d{1,2}[:.]\d{2}\b|\b\d{1,2}\s?(?:am|pm)\b|\b\d+\s*(?:minutes?|seconds?)\b"
        r"|\b(?!21\b)\d+\s+hours?\b|\b(?:one|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|several|"
        r"few|many|half)\s+(?:an\s+)?hours?\b|(?<!under )\btwo hours?\b|\ban hour\b|\bclock (?!time)|(?<!about two )\bminutes?\b"
        r"|\bseconds?\b",
        ("aparahna", "in the afternoon", "at noon", "midday", "madhyahna", "forenoon", "pradosh", "at midnight", "evening",
         "at dawn", "at dusk", "the night", "in the morning", "Wednesday morning", "a muhurat", "muhurta", "Rohina", "Kutup",
         "Abhijit", "the lagna", "Rahu", "prevailing", "Amavasya prevailing", "at 10:55", "ends at 08.06", "at 9 am", "at 2 pm",
         "30 minutes", "5 seconds", "2 hours", "an hour", "three hours", "twenty hours", "half an hour", "a clock hour",
         "two hours before", "for a minute"),
    ),
    # the length of the fortnight and any count of days, the closing day and the "end" of anything (the page names no fortnight
    # beyond "the waning, Krishna, fortnight" and calls Amavasya "last" only as a tithi)
    "length": (
        r"\b(?:16|15|14|sixteen|fifteen|fourteen)[- ]days?\b|a day earlier|\bdays? (?:earlier|later|before|after)"
        r"|\ba day (?:earlier|later|before|after)|\b(?:three|ten|3|10|14|15|16) days?\b|\bweeks?\b|\bwhole fortnight"
        r"|\bfull fortnight|\bentire|\bclosing day|\bclos(?:e|es|ed|ing)\b|\bconclud|\bculminat|\blast day\b|\bfinal\b"
        r"|\bends the\b|\bmarks? the (?:end|close)\b|\bbegins the\b|\bopens the\b",
        ("16-day", "a 15-day period", "sixteen days", "fifteen days", "fourteen days", "begins a day earlier", "a day earlier",
         "days before", "two days later", "ten days", "3 days", "14 days", "two weeks", "the whole fortnight", "a full fortnight",
         "the entire period", "a week", "its closing day", "it closes the fortnight", "it concludes", "it culminates",
         "the last day", "the final day", "it ends the fortnight", "it marks the end", "it begins the fortnight"),
    ),
    # verdicts, prescriptions and what to do or avoid (every one 0 hits against this observance in knowledge/*.md)
    "verdicts": (
        r"\bmarriage|\bwedding|\bgriha|\bvehicle|\bpurchase|\bbuy|\bonion|\bgarlic|\bnon-?veg|\bvegetarian|\bhair\b|\bnails?\b"
        r"|\bfast(?:s|ed|ing)?\b|\bvrat|\bauspicious|\binauspicious|\brikta|\bnanda\b|\bnot considered|\bshubh(?!\s*bhagya)"
        r"|\bavoid|\bforbidden|\btaboo|\bbest time|\bgood time|\blucky|\bunlucky|\bfavourable|\bpermitted|\bprohibit|\bmust\b"
        r"|\bshould\b|\bnew ventures|\bpropert|\bcutting|\brecommend|\bprefer|\bobserve[ds]?\b|\bobserving\b|\bobservance",
        ("marriage", "a wedding", "griha pravesh", "a vehicle", "a purchase", "buy gold", "onion", "garlic", "non-vegetarian",
         "vegetarian", "hair", "nails", "a fast", "keep a fast", "the vrat", "auspicious", "inauspicious", "Rikta", "Nanda",
         "not considered", "shubh", "avoid", "forbidden", "taboo", "best time", "good time", "lucky", "unlucky", "favourable",
         "permitted", "prohibited", "must", "should", "new ventures", "property", "cutting", "recommended", "preferred",
         "observe", "observed", "the observance"),
    ),
    # reckoning claims the page must not make: a rule for Drik, a verdict on Drik, an "other test", a generalisation. The
    # sunrise rule is the page's own and may be said to "give" a day (CI3, T1B) but nothing stronger.
    "rule_claims": (
        r"\bdrik(?: panchang)?\s+(?:uses|applies|follows|takes|counts|reckons|goes|chooses|is wrong|is right|is correct|errs"
        r"|differs because|rule is)\b|drik(?: panchang)?['’]s (?:rule|method|test|reckoning|error|mistake)|\bthe rule is\b"
        r"|\bthe rule says|sunrise rule (?:says|puts|places|assigns|selects|picks|makes|names|chooses|yields|would give|is clear"
        r"|decides|settles|shows|proves|confirms|is right|is wrong|is correct)|\bkshaya|\bvriddhi|\bviddha|\bvyapini|\budaya"
        r"|\bevery year|\beach year|\balways\b|\bannual|\busually\b|\bnormally\b|\bgenerally\b|\bin 2026\b|\bin 2028\b"
        r"|\bin every\b|this site['’]s calendar follows|\bcalendar follows|\bcalendar that uses|\banother test|\banother rule"
        r"|\bdifferent rule|\bother calendars?|\btradition|\bfollow(?:s|ed)?\b|\bmore important|\bbelongs to (?:wednesday|thursday)"
        r"|\btherefore (?:thursday|wednesday)|\bincorrect|\bmistake|\berror\b|\bwrong\b|\bmore (?:correct|accurate|reliable)"
        r"|\bofficial|\bhence\b|\bthus\b|\bwhich is right|\bthe correct",
        ("Drik Panchang uses the sunrise rule", "Drik Panchang applies the sunrise rule", "Drik Panchang follows a rule",
         "Drik uses a rule", "Drik follows the udaya tithi", "Drik is wrong", "Drik Panchang is right", "Drik’s rule",
         "Drik Panchang’s method", "the rule is", "the rule says", "the sunrise rule says Thursday", "the sunrise rule decides",
         "the sunrise rule is correct", "kshaya", "vriddhi", "viddha", "vyapini", "udaya tithi", "every year", "each year",
         "always", "annual", "usually", "normally", "generally", "in 2026", "in 2028", "this site’s calendar follows the amanta month",
         "the calendar follows", "a calendar that uses another test", "another rule", "other calendars", "tradition",
         "follows", "more important", "belongs to Thursday", "therefore Thursday", "a mistake", "an error", "wrong",
         "more accurate", "the official date", "hence Thursday", "thus Wednesday", "the correct day"),
    ),
    # cities, regions, schools, weekdays and every month, year or ordinal but the page's own dates and "29th" (no other city
    # is named; "another city" is said without naming one)
    "geography_dates": (
        r"\bkolkata|\bcalcutta|\bguwahati|\bmumbai|\bbombay|\bchennai|\bbengaluru|\bbangalore|\bhyderabad|\bpune\b|\bjaipur"
        r"|\blondon|\bnew york|\babroad|\bnepal|\bkerala|\bmaharashtr|\bgujarat|\bvaranasi|\bbenares|\bkashi|\bharidwar"
        r"|\bpushkar|\bnorth|\bsouth|\bwest(?:ern)?\b|\beast(?:ern)?\b|\bindia\b|\bregion|\bsmarta|\bvaishnava|\bhindu|\bsects?\b"
        r"|\bcommunit|\bschools?\b|\bjan(?:uary)?\b|\bfebruary|\bmarch\b|\bapril|\bjune\b|\bjuly\b|\baugust|\boct(?:ober)?\b"
        r"|\bnov(?:ember)?\b|\bdec(?:ember)?\b|\bmay \d|\bsept?\b|\b(?!29\b|30\b)\d{1,2}\s+september|\bseptember\s+(?!2027\b)\d"
        r"|\b(?!2027\b)20\d\d\b|\b\d{4}-\d{2}-\d{2}\b|\b(?!29th\b)\d{1,2}(?:st|nd|rd|th)\b|\bautumn|\bwinter|\bspring"
        r"|\bmonsoon|\bchaitra|\bvasant|\bmonday|\btuesday|\bfriday|\bsaturday|\bsunday",
        ("Kolkata", "Calcutta", "Guwahati", "Mumbai", "Bombay", "Chennai", "Bengaluru", "Hyderabad", "Pune", "Jaipur", "London",
         "New York", "abroad", "Nepal", "Kerala", "Maharashtra", "Gujarat", "Varanasi", "Benares", "Kashi", "Haridwar",
         "Pushkar", "north India", "south India", "western India", "eastern India", "the east", "all over India", "a region",
         "Smarta", "Vaishnava", "Hindu", "a sect", "communities", "a school", "January", "February", "March", "April", "June",
         "July", "August", "October", "November", "December", "May 4", "Sept 29", "28 September", "1 October", "September 29",
         "2027-09-29", "the 30th", "2026", "2028", "autumn", "winter", "spring", "monsoon", "Chaitra", "Vasant", "Friday",
         "Monday", "Saturday", "Sunday"),
    ),
    # the other limbs, the lords and the tithi indices: the page prints no nakshatra, yoga, karana, lord or index
    "limbs_lords_indices": (
        r"\bnakshatra|\byoga\b|\bkarana|\bmoonrise|\bmoonset|\bvikram|\bsamvat|\badhik|\bintercalary|\bmalmas|\bkharmas"
        r"|\bpanchak|\bgochar|\bdasha\b|\bhora\b|\bchoghadiya|\brashi\b|\blords?\b|\bsaturn|\bshani\b|\bketu|\bindex\b"
        r"|\bindices\b|\b0-based|\bzero-based|\bruler|\bruled by|\bruling|\bvenus|\bjupiter|\bmercury",
        ("nakshatra", "Yoga", "karana", "moonrise", "moonset", "Vikram Samvat", "Samvat", "Adhik maas", "intercalary", "Malmas",
         "Kharmas", "Panchak", "Gochar", "Dasha", "Hora", "Choghadiya", "the rashi", "the lord", "lord of the tithi", "Saturn",
         "Shani", "Ketu", "the index", "index 29", "indices", "0-based", "zero-based", "ruler", "ruled by", "Venus"),
    ),
}
MA_BAN = re.compile("|".join(f"(?:{rx})" for rx, _ in MA_CLASSES.values()), re.IGNORECASE)
# Words the page DOES print: not caught by any class, and each printed (page or registry entry).
_SURVIVORS = (
    "Sarva Pitru Amavasya", "Sarva Pitru", "Amavasya", "Krishna Amavasya", "Krishna Chaturdashi", "Chaturdashi", "Ashwina",
    "Bhadrapada", "amanta", "purnimanta", "Drik Panchang", "New Delhi", "ephemeris", "sunrise", "sunset", "Thursday",
    "Wednesday", "fortnight", "waxing", "waning", "thirtieth", "29th", "12 degrees", "Moon", "Sun", "New Moon", "tithi",
    "civil days", "the late morning of Wednesday", "early on Thursday morning", "a little under two hours", "about 21 hours",
    "within about two minutes", "classical table", "festival list", "festivals page", "panchang", "Panchang", "Change city",
    "clock time", "29 September 2027", "30 September 2027", "next month’s name", "the month’s name", "rite", "sunrise reckoning",
    "sunrise rule", "the sunrise rule gives Thursday", "which of the two days to keep", "does not choose between", "own computation",
    "which hours of any day", "who keeps it", "two dates", "one day", "a time that differs by city", "festival", "last tithi",
    "the thirtieth and last tithi", "29 or 30 September",
)
# Names the page must not carry in any form (lower-case substrings of the rendered page, the template's visible text and
# the registry entry). "mahalaya" is NOT here: it is the page's one list label, counted below, never in the entry.
_NAMES_ABSENT = (
    "shraddha", "shraaddha", "shradh", "tarpan", "pind", "kusha", "darbha", "sesame", "crow", "brahmin", "brahmana", "priest",
    "gaya", "ancestor", "ancestral", "forefather", "manes", "departed", "mourning", "remembrance", "obligation", "pitri",
    "pitrupaksha", "pitru paksha", "pitru dosh", "navratri", "pratipada", "anvadhan", "chaturmasa", "ishti", "darsha",
    "somavati", "ghatasthapana", "aparahna", "afternoon", "midday", "madhyahna", "observance_window", "prevailing", "kolkata",
    "guwahati", "bengal", "durga", "devi", "goddess", "friday", "2026", "2028", "vivah", "remed", "rikta", "auspicious",
    "kshaya", "vriddhi", "28 september", "1 october", "october",
)


def _ma_iso(slug: str = "mahalaya-amavasya", year: int = 2027) -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == slug).dates[year]


def _wed() -> date:
    return date.fromisoformat(_ma_iso())


def _thu() -> date:
    return _wed() + timedelta(days=1)


def _day(d: date) -> str:
    """'Wednesday, 29 September 2027' from a date, with no zero-padded day."""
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


def _at(d: date, hour: int, minute: int = 0) -> datetime:
    return datetime(d.year, d.month, d.day, hour, minute, tzinfo=_IST)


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


def _ma_bounds() -> tuple[datetime, datetime]:
    """The 2027 Amavasya (index 29), found from Thursday's own New Delhi sunrise (the one sunrise inside it)."""
    return _bounds(_sun(_thu())[0], _AMAVASYA)


def _sunrise_idx(day: date, where=_DELHI) -> int:
    return _idx(_sun(day, where)[0])


def _start_words(start: datetime) -> str:
    """The page's start words, DERIVED from the instant (the verdict is the inequalities, never the page text)."""
    d = start.date()
    if _midnight(d) < start < _sun(d)[0]:
        return f"the early hours of {start:%A}, before sunrise"
    if start < _at(d, 10, 30):
        return f"{start:%A} morning, soon after sunrise"
    if start <= _at(d, 12, 0):
        return f"the late morning of {start:%A}"
    return f"{start:%A} afternoon or later"


def _end_words(start: datetime, end: datetime) -> str:
    """The page's end words, DERIVED from the instant and Thursday's own sunrise."""
    sr = _sun(end.date())[0]
    gap = end - sr
    if end.date() == start.date():
        return f"later the same day, {end:%A}"
    if gap <= timedelta(0):
        return f"{end:%A} before sunrise"
    if gap <= timedelta(hours=1):
        return f"early on {end:%A} morning, less than an hour after {end:%A}’s sunrise in New Delhi"
    if gap < timedelta(hours=2):
        return f"early on {end:%A} morning, a little under two hours after {end:%A}’s sunrise in New Delhi"
    return f"{end:%A} later in the morning, more than two hours after {end:%A}’s sunrise in New Delhi"


def _duration_words(start: datetime, end: datetime) -> str:
    return f"about {round((end - start).total_seconds() / 3600)} hours"


def _gate():
    import importlib.util
    import sys

    spec = importlib.util.spec_from_file_location(
        "verify_learn_article_dates_ma", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_ma"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_ma_registry_row_the_weekdays_the_ephemeris_and_the_one_year_disagreement():
    from astro_ai import adhik_maas, chart
    from astro_ai.festival_registry import FESTIVALS

    assert chart._TITHI_NAMES[_CHATURDASHI] == "Chaturdashi" and chart._TITHI_NAMES[_AMAVASYA] == "Amavasya"
    row = next(f for f in FESTIVALS if f.slug == "mahalaya-amavasya")
    assert _ma_iso() == "2027-09-29" and row.name_en == "Mahalaya Amavasya (Sarva Pitru)"
    assert row.dates == {2026: "2026-10-10", 2027: "2027-09-29", 2028: "2028-09-18"}
    assert row.rule == "Ashwina Krishna Amavasya (purnimanta), as listed by Drik Panchang (New Delhi)"
    assert json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["mahalaya-amavasya"]["dates"]["2027"] == _ma_iso()
    wed, thu = _wed(), _thu()
    assert [d.strftime("%A") for d in (wed, thu)] == ["Wednesday", "Thursday"]
    assert (wed, thu) == (date(2027, 9, 29), date(2027, 9, 30))
    # The page's own words follow the registry date and weekdays, so a moved registry date turns this red.
    assert CI1.startswith(f"Drik Panchang (New Delhi) lists Sarva Pitru Amavasya on {_day(wed)}, in Ashwina, Krishna Amavasya")
    assert CI2.startswith(f"This site’s sunrise reckoning places the Amavasya tithi on {_day(thu)}, in New Delhi")
    # The page says "Ashwina, Krishna Amavasya": the registry rule names the same month and tithi, in the purnimanta count.
    assert M1.endswith("Ashwina, Krishna Amavasya.") and row.rule.startswith("Ashwina Krishna Amavasya (purnimanta)")
    assert "purnimanta" in M2 and "amanta" in M3 and "Bhadrapada" in M3
    # No Adhik month in 2027: Bhadrapada and Ashwina are nija months. DATA only.
    assert adhik_maas.intercalary_months(2027) == ()
    # THE FINDING (#2048), never printed as a claim about Drik: the registry's day is Drik's (Wednesday) but THIS SITE's sunrise
    # rule puts the Amavasya at Thursday's sunrise, in 2027 only. In 2026 and 2028 the registry day IS the sunrise-rule day.
    assert (_sunrise_idx(wed), _sunrise_idx(thu)) == (_CHATURDASHI, _AMAVASYA)
    for year in (2026, 2028):
        d = date.fromisoformat(row.dates[year])
        assert _sunrise_idx(d) == _AMAVASYA and _sunrise_idx(d - timedelta(days=1)) != _AMAVASYA, year
    # The same finding through the date gate's own resolver: the registry and the computed source differ in 2027 only.
    src = _gate().SOURCES[_KEY]
    assert [src.date_for(y) == date.fromisoformat(row.dates[y]) for y in (2026, 2027, 2028)] == [True, False, True]
    # Resolved by #2087 (was DATA FLAGS 1 and 2 for #1764): the window is Drik's attribution, not the unsourced "aparahna"
    # term, and the unsourced shraddha / tarpan / Bengal copy is gone from every field.
    assert row.observance_window == "Amavasya tithi, as listed by Drik Panchang (New Delhi)"
    assert "tarpan" not in row.observance.lower() and "shraddha" not in row.note_en.lower()
    assert "shraddha" not in row.significance.lower() and "devi" not in row.significance.lower()
    # DATA FLAG: the registry's navratri row is also Thursday 30 September 2027; never on the page.
    nav = next(f for f in FESTIVALS if f.slug == "navratri")
    assert nav.dates[2027] == "2027-09-30" and date.fromisoformat(nav.dates[2027]) == thu
    # Controls: the weekday and date checks are not vacuous.
    assert _day(wed + timedelta(days=-1)) == "Tuesday, 28 September 2027" and _day(wed) != _day(thu)
    assert _sunrise_idx(wed + timedelta(days=2)) != _AMAVASYA and _sunrise_idx(wed - timedelta(days=1)) != _AMAVASYA


def test_ma_the_sunrise_tithi_table_exactly_one_new_delhi_sunrise_falls_in_the_amavasya_and_other_cities_agree():
    wed, thu = _wed(), _thu()
    # R2B: the tithi at each sunrise, by the site's own names (28 Chaturdashi, 29 Amavasya), Krishna paksha.
    got = [(_sunrise_idx(d), _name(_sun(d)[0])) for d in (wed, thu)]
    assert got == [(28, "Chaturdashi"), (29, "Amavasya")]
    assert R2B == (f"By that rule, in New Delhi the tithi at {wed:%A}’s sunrise is Krishna {got[0][1]}, the 29th tithi, and at "
                   f"{thu:%A}’s sunrise it is {got[1][1]}.")
    assert 15 <= _sunrise_idx(wed) < 30 and 15 <= _sunrise_idx(thu) < 30  # both in the Krishna half (index 15..29)
    # R2C and T1: of every New Delhi sunrise from Sunday to Saturday exactly one has the Amavasya running, Thursday's.
    days = [wed + timedelta(days=k) for k in range(-3, 4)]
    start, end = _ma_bounds()
    inside = [d for d in days if start <= _sun(d)[0] <= end]
    assert inside == [thu] and [d for d in days if _sunrise_idx(d) == _AMAVASYA] == [thu]
    assert _sun(wed)[0] < start < _sun(thu)[0] < end
    # The margins are WIDE on both sides: Wednesday's sunrise is more than four hours before the start (4 h 43 m measured),
    # Thursday's is more than an hour before the end (1 h 53 m measured). That is why the page makes no "narrow margin" claim.
    assert timedelta(hours=4) < start - _sun(wed)[0] < timedelta(hours=5)
    assert timedelta(hours=1) < end - _sun(thu)[0] < timedelta(hours=2)
    # T1: the Amavasya starts on one civil date and ends on the next.
    assert start.date() == wed and end.date() == thu
    # The Chaturdashi is the tithi at Wednesday's sunrise and ends the instant the Amavasya starts: data, never printed.
    c_start, c_end = _bounds(start - timedelta(minutes=5), _CHATURDASHI)
    assert c_start < _sun(wed)[0] < c_end and abs((c_end - start).total_seconds()) <= 2
    # W1B's "computed here ... agree with them to within about two minutes": Drik's printed ends (Chaturdashi "upto 10:54 AM"
    # on Wednesday, Amavasya "upto 08:05 AM" on Thursday; New Delhi day pages fetched 2026-12-22) are earlier than the site's
    # by under two minutes. DATA only: the page never prints either time.
    drik_c, drik_a = _at(wed, 10, 54), _at(thu, 8, 5)
    assert timedelta(0) < c_end - drik_c < timedelta(minutes=2)
    assert timedelta(0) < end - drik_a < timedelta(minutes=2)
    # The Amavasya is still running at Thursday's sunrise and at Wednesday's sunset is not yet over: data, never printed.
    assert _idx(_sun(thu)[0]) == _AMAVASYA and _idx(_sun(wed)[1]) == _AMAVASYA and _idx(_sun(thu)[1]) != _AMAVASYA
    # Data for the registry's navratri row: the next tithi (Pratipada, index 0) runs from the instant the Amavasya ends to the
    # early hours of Friday 1 October and holds NO New Delhi sunrise; the page names neither the tithi nor the day after Thursday.
    assert _idx(end + timedelta(seconds=2)) == 0 and _idx(end - timedelta(seconds=2)) == _AMAVASYA
    p_start, p_end = _bounds(end + timedelta(minutes=5), 0)
    fri = thu + timedelta(days=1)
    assert abs((p_start - end).total_seconds()) <= 2 and p_end.date() == fri and p_end < _sun(fri)[0]
    assert [d for d in days + [fri] if p_start <= _sun(d)[0] <= p_end] == [] and _sunrise_idx(fri) == 1
    # CONTROL: other cities. Kolkata, Guwahati and Mumbai give the same Wednesday 28 / Thursday 29 (so "in New Delhi" is a
    # statement of what was computed, not a hedge that another city flips), and every city has exactly one sunrise inside.
    for where in (_KOLKATA, _GUWAHATI, _MUMBAI):
        assert (_sunrise_idx(wed, where), _sunrise_idx(thu, where)) == (_CHATURDASHI, _AMAVASYA), where
        assert _sun(wed, where)[0] < start < _sun(thu, where)[0] < end, where
        assert end - _sun(thu, where)[0] > timedelta(hours=1), where
    # ... and the control is not vacuous: New Delhi's own Wednesday sunrise tithi is NOT the Amavasya.
    assert _sunrise_idx(wed) != _AMAVASYA and _sunrise_idx(fri) != _AMAVASYA


def test_ma_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move():
    wed, thu = _wed(), _thu()
    start, end = _ma_bounds()
    # "in the late morning of Wednesday": Wednesday 10:30 to 12:00 IST, by inequality.
    assert _at(wed, 10, 30) < start <= _at(wed, 12, 0)
    assert _idx(start - timedelta(seconds=2)) == _CHATURDASHI and _idx(start + timedelta(seconds=2)) == _AMAVASYA
    # "early on Thursday morning, a little under two hours after Thursday's sunrise": on Thursday, one to two hours after it.
    assert end.date() == thu and timedelta(hours=1) < end - _sun(thu)[0] < timedelta(hours=2)
    assert _idx(end - timedelta(seconds=2)) == _AMAVASYA and _idx(end + timedelta(seconds=2)) != _AMAVASYA
    # "after about 21 hours": 20 to 22 hours.
    assert timedelta(hours=20) < end - start < timedelta(hours=22)
    # The words, derived from the numbers, are the words the page and the FAQ print.
    sw, ew = _start_words(start), _end_words(start, end)
    assert (sw, ew) == ("the late morning of Wednesday",
                        "early on Thursday morning, a little under two hours after Thursday’s sunrise in New Delhi")
    assert _duration_words(start, end) == "about 21 hours"
    assert f"as beginning in {sw} and ending {ew}, after about 21 hours." in W1
    a2 = _article().faqs[1]["a"].replace("'", "’")
    assert f"the Amavasya begins in {sw} and ends {ew}, after about 21 hours (computed here, not taken from Drik Panchang)" in a2
    # The same ephemeris, to the second (the ONE place exact instants are pinned): Wed 10:55:41 -> Thu 08:06:06 IST.
    assert abs((start - datetime(2027, 9, 29, 10, 55, 41, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 9, 30, 8, 6, 6, tzinfo=_IST)).total_seconds()) <= 2
    # Controls: the words are DERIVED from the instants, so moving an instant across a bound moves the words and the
    # inequalities above go red. A page that kept these words while the ephemeris moved would be caught.
    assert _start_words(start - timedelta(hours=1)) == "Wednesday morning, soon after sunrise"
    assert _start_words(start + timedelta(hours=2)) == "Wednesday afternoon or later"
    assert _start_words(start - timedelta(hours=7)) == "the early hours of Wednesday, before sunrise"
    assert not (_at(wed, 10, 30) < start - timedelta(hours=1) <= _at(wed, 12, 0))
    assert not (_at(wed, 10, 30) < start + timedelta(hours=2) <= _at(wed, 12, 0))
    assert _end_words(start, end - timedelta(hours=2)) == "Thursday before sunrise"
    assert _end_words(start, end - timedelta(hours=1)).startswith("early on Thursday morning, less than an hour after")
    assert _end_words(start, end + timedelta(hours=1)).startswith("Thursday later in the morning, more than two hours after")
    assert _end_words(start, start + timedelta(hours=1)) == "later the same day, Wednesday"
    assert not (timedelta(hours=1) < (end - timedelta(hours=1)) - _sun(thu)[0] < timedelta(hours=2))
    assert not (timedelta(hours=1) < (end + timedelta(hours=1)) - _sun(thu)[0] < timedelta(hours=2))
    assert _duration_words(start, end + timedelta(hours=1)) == "about 22 hours"
    assert _duration_words(start, end - timedelta(hours=2)) == "about 19 hours"
    assert not (timedelta(hours=20) < (end + timedelta(hours=2)) - start < timedelta(hours=22))
    assert not (timedelta(hours=20) < (end - timedelta(hours=2)) - start < timedelta(hours=22))


def test_ma_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these(client):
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
    labels = [_html.unescape(_squash(h)).strip()
              for h in re.findall(r'<div class="callout-label">(.*?)</div>', _article_element(html), flags=re.S)]
    assert labels == list(LABELS)
    # Order of the sentences along the page.
    order = [text.index(s) for s in (CI1, CI2, CI3, TIP, D1, D2, R1, R2, W1, T1, M1, N1, C1)]
    assert order == sorted(order)
    # The date gate reads the page as strict, with every date attributed.
    gate = _gate()
    assert gate.is_strict(Path(f"{SLUG}.html"))
    claims, unclaimed, _n, _bare = gate.collect_claims()
    mine = [c for c in claims if c.path.name == f"{SLUG}.html"]
    assert len(mine) == 2 and not [u for u in unclaimed if u.path.name == f"{SLUG}.html"]
    assert _template_source().startswith("{# lastmod: 2026-12-22 #}")
    # The source stamp sits next to the dates, as a Jinja comment that never renders.
    src = " ".join(_template_source().split())
    assert "geoname-id 1261481" in src and "re-fetched 2026-12-22 by frontend-engineer" in src
    assert "festival rule page 404s" in src and "was NOT read and this page claims none" in src
    assert "geoname-id" not in text and "frontend-engineer" not in text and "404" not in text
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph, or a dropped one, is red.
    assert (N1 + " More.") not in _paragraphs(client) and N1 in _paragraphs(client)
    assert _paragraphs(client).count(CI3) == 1 and _paragraphs(client).count(D2) == 1 and _paragraphs(client).count(N1) == 1


def test_ma_the_page_states_each_date_on_its_own_line_with_one_source_and_the_phrase_is_unique():
    # The date gate attributes a date by its physical source line, so each of the two dated lines names ONE source, carries ONE
    # date, and no other line carries a September date. Written as raw lines of the template (comments removed).
    lines = [ln.strip() for ln in _template_nocomment().splitlines() if "September" in ln]
    assert len(lines) == 2, lines
    assert lines[0] == ("<p>Drik Panchang (New Delhi) lists Sarva Pitru Amavasya on <strong>Wednesday, 29 September 2027"
                        "</strong>, in Ashwina, Krishna Amavasya.</p>")
    assert lines[1] == ("<p>This site&rsquo;s sunrise reckoning places the Amavasya tithi on <strong>Thursday, 30 September "
                        "2027</strong>, in New Delhi.</p>")
    for ln in lines:
        assert len(re.findall(r"\b\d{1,2} September 2027\b", ln)) == 1, ln
        assert len(re.findall(r"\b20\d\d\b", ln)) == 1, ln
    phrases = ("sarva pitru", "mahalaya amavasya", _KEY)
    lowered = [_html.unescape(ln).lower().replace("’", "'") for ln in lines]
    assert [sum(p in ln for p in phrases) for ln in lowered] == [1, 1]
    assert "sarva pitru" in lowered[0] and "mahalaya amavasya" not in lowered[0] and _KEY not in lowered[0]
    assert _KEY in lowered[1] and "sarva pitru" not in lowered[1] and "mahalaya amavasya" not in lowered[1]
    # The festival-list sentence (D1) names "Mahalaya Amavasya" and "Sarva Pitru" with NO date on its line, so the gate
    # reads no third claim from it; the weekday-only sentences (D2, R2B, W1, T1, T1B, C4, C5) carry no date at all.
    d1_line = next(ln for ln in _template_nocomment().splitlines() if "Mahalaya Amavasya" in ln)
    assert not re.search(r"\b20\d\d\b|\bSeptember\b", d1_line)
    # The key phrase is on exactly ONE page, so it can never silently attribute another page's sentence.
    gate = _gate()
    hits = [p.name for p in sorted(_TEMPLATES.glob("*.html"))
            if _KEY in re.sub(r"\s+", " ", gate.plain_text(p.read_text(encoding="utf-8"))).lower()]
    assert hits == [f"{SLUG}.html"], hits
    # The key phrase is printed once on the page, and "sunrise reckoning" nowhere else.
    visible = _visible_template_text().lower()
    assert visible.count(_KEY) == 1 and visible.count("sunrise reckoning") == 1
    # Control: a different page's date line does not carry the key.
    assert _KEY not in _html.unescape(_squash((_TEMPLATES / "pitru-paksha-2027.html").read_text(encoding="utf-8"))).lower()


def test_ma_the_date_gate_reads_both_dates_from_their_own_source_and_the_controls_turn_it_red(tmp_path, monkeypatch):
    gate = _gate()
    claims, unclaimed, _n, _bare = gate.collect_claims()
    mine = sorted((c for c in claims if c.path.name == f"{SLUG}.html"), key=lambda c: c.day)
    assert len(mine) == 2 and not [u for u in unclaimed if u.path.name == f"{SLUG}.html"]
    wed, thu = mine
    assert wed.source.kind == "registry" and wed.day == date(2027, 9, 29) and wed.weekday == "Wednesday"
    assert thu.source.kind == "computed" and thu.day == date(2027, 9, 30) and thu.weekday == "Thursday"
    assert wed.source is not thu.source and "sarva pitru" in wed.text.lower() and _KEY in thu.text.lower().replace("’", "'")
    assert gate.gate_1_source_agreement(mine) == [] and gate.gate_2_weekday_agreement(mine) == []
    assert gate.gate_3_strict_attribution(mine) == []
    # CONTROLS on a copy of the REAL page (gate.LEARN_DIR pointed at it), each of which must turn the gate red:
    real = _template_source()
    page = tmp_path / f"{SLUG}.html"
    monkeypatch.setattr(gate, "LEARN_DIR", tmp_path)

    def run(body: str):
        page.write_text(body, encoding="utf-8")
        return gate.collect_claims()[0]

    assert gate.gate_1_source_agreement(run(real)) == []
    # (a) swap the dates between the two lines: the registry source then sees 30 September and the computed one 29 September.
    swapped = (real.replace("Wednesday, 29 September", "@@").replace("Thursday, 30 September", "Wednesday, 29 September")
               .replace("@@", "Thursday, 30 September"))
    assert swapped != real and len(gate.gate_1_source_agreement(run(swapped))) == 2
    # (b) the Thursday line moved onto Wednesday's date, naming the computed source: the computed source disagrees.
    wrong = real.replace("Thursday, 30 September", "Wednesday, 29 September")
    assert gate.gate_1_source_agreement(run(wrong))
    # (c) drop the phrase from the Thursday line: the date is no longer attributed (Gate 3).
    old = "sunrise reckoning places the Amavasya tithi"
    assert real.count(old) == 1
    assert gate.gate_3_strict_attribution(run(real.replace(old, "sunrise reckoning places the new moon")))
    # (d) drop the festival phrase from the Wednesday line.
    old = "<p>Drik Panchang (New Delhi) lists Sarva Pitru Amavasya on"
    assert real.count(old) == 1
    assert gate.gate_3_strict_attribution(run(real.replace(old, "<p>Drik Panchang (New Delhi) lists the day on")))
    # (e) the weekday of the Thursday line moved to Friday: Gate 2 sees the weekday disagree.
    assert gate.gate_2_weekday_agreement(run(real.replace("Thursday, 30 September", "Friday, 30 September")))
    # Control: the real page is clean again.
    assert gate.gate_3_strict_attribution(run(real)) == []


def test_ma_the_page_attributes_each_date_to_its_source_agrees_nothing_with_drik_and_claims_no_rule_for_drik(client):
    text = _text(client)
    visible, registry = _visible_template_text(), _registry_text()
    # The two dates, each with its own source, and the one-day difference stated without a verdict.
    for s in (CI1, CI2, CI3, D2, T1B, T1C, C4, C5):
        assert s in text, s
    assert text.count("Wednesday, 29 September 2027") == 1 == text.count("Thursday, 30 September 2027")
    assert text.count("sunrise reckoning") == 1 == CI2.count("sunrise reckoning")
    assert text.count("sunrise rule") == 3 == CI3.count("sunrise rule") + R2C.count("sunrise rule") + T1B.count("sunrise rule")
    assert text.count("running at sunrise") == 1 == R2.count("running at sunrise")
    # The page never says why Drik prints Wednesday, never calls Drik wrong or right, and never says Drik "uses"/"follows"
    # anything; "why" is on the page once, inside the sentence that declines to say.
    assert text.lower().count("why") == 1 == T1C.lower().count("why")
    assert text.lower().count("because") == 0 and visible.lower().count("because") == 0
    for body in (text, visible, registry):
        assert not re.search(MA_CLASSES["rule_claims"][0], body, re.IGNORECASE), body
        assert not re.search(r"drik[^.;]{0,40}\b(?:rule|reckon|chooses|counts|applies|uses|follows|wrong|right|correct|error)",
                             body, re.IGNORECASE), body
        assert not re.search(r"(?:wednesday|drik)[^.]{0,60}\b(?:is|was) (?:the )?(?:amavasya|correct|right|wrong)", body, re.IGNORECASE)
    # Drik's own claims are the Wednesday date, the month naming and the tithi it prints; and the pinned statement "Drik's
    # Amavasya is Wednesday" is never made (the page says Drik LISTS Sarva Pitru Amavasya on Wednesday).
    assert "Drik’s Amavasya" not in text and "Drik's Amavasya" not in registry and "Drik Panchang’s Amavasya" not in text
    assert text.count("lists") == 2 == (CI1.count("lists") + D2.count("lists"))
    # The sunrise rule is the page's own: said to GIVE a day (CI3, T1B) and to place the Amavasya (R2C), never as Drik's. T1B is
    # the only sentence naming both, and it names them as two separate facts joined by "and".
    both = [x for x in re.split(r"(?<=\.)\s+", text) if "Drik" in x and "sunrise rule" in x]
    assert both == [T1B]
    # The month paragraph says what Drik PRINTS, and what each count would call the day; never that the SITE follows one.
    assert "this site’s calendar follows" not in text and "follows" not in text.lower()
    assert "more important" not in text and "spiritual" not in text and "mundane" not in text
    # Controls: the check does catch a rule given, and does not catch what the page says.
    assert re.search(MA_CLASSES["rule_claims"][0], "so the sunrise rule says Thursday", re.IGNORECASE)
    assert re.search(MA_CLASSES["rule_claims"][0], "Drik Panchang applies the sunrise rule", re.IGNORECASE)
    assert re.search(MA_CLASSES["rule_claims"][0], "a calendar that uses another test", re.IGNORECASE)
    assert re.search(MA_CLASSES["rule_claims"][0], "so Drik is wrong", re.IGNORECASE)
    assert not re.search(MA_CLASSES["rule_claims"][0], " ".join((CI3, R2C, T1B, T1C, M1, M4, W1B, D2)), re.IGNORECASE)
    # The corpus lines the page rests on, as printed (1-based line numbers in the module docstring; 0-based here).
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "Look at the sunrise to determine a Tithi." in ref[2378] and "span 2 civil days" in ref[2379]
    assert "changes by exactly 12°" in ref[2111] and "tithis 1–15 are Shukla" in ref[2119] and ref[2120].startswith("16–30 Krishna")
    assert "Moon ahead by 180°–360°" in ref[2119] and "paksha is waning" in ref[2119] and "paksha is waxing" in ref[2118]
    # Rao Table 3: the Chaturdashi row is the 29th tithi in the Krishna column (the second), the Amavasya row the 30th.
    assert ref[2126].startswith("| Shukla | Krishna | Name")
    assert ref[2141] == "| 14th | 29th | Chaturdasi | Venus |" and ref[2143] == "| — | 30th | Amavasya (New Moon) | Rahu |"
    assert "lord" not in text.lower() and "Rahu" not in text and "Rahu" not in registry and "Venus" not in text
    assert ref[2145].startswith("**Naming convention**") and "paksha first" in ref[2145]
    assert "A tithi can exceed 24 hours" in ref[2387]
    assert "Purnimanta vs amanta" in ref[2405]
    assert "AMANTA, new months starts just after AMAVASYA" in ref[2408] and "SUKLANTA, month ends" in ref[2408]
    # R1: "the thirtieth and last tithi ... labels it the New Moon" is Table 3's 30th row; R2B: "the 29th tithi" is the Chaturdashi row.
    assert R1.startswith("Amavasya is the thirtieth and last tithi of the waning, Krishna, fortnight")
    assert "the 29th tithi" in R2B and "New Moon" in R1
    # The corpus names Rahu as the Amavasya's lord (L2144) and Rao's "more important for spiritual matters" (L2415): neither
    # is printed.
    assert "more important for spiritual matters" in " ".join(ref[2413:2416])


def test_ma_only_29_and_30_september_2027_and_these_digits_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        # One month name on the page, September, only ever after 29 or 30.
        assert set(_MONTHS.findall(body)) == {"September"}, where
        assert set(re.findall(r"\b(\d{1,2}) September\b", body)) <= {"29", "30"}, where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        assert not re.search(r"\d:\d\d|\b\d{1,2}\.\d{2}\b", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(minutes?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body.replace("29th", "")), where
        assert set(re.findall(r"\b(\d+) hours?\b", body)) <= {"21"}, where
        for other in ("28 September", "1 October", "2 October", "14 September", "16 September", "15 September", "27 September",
                      "Tuesday", "Friday", "Saturday", "Sunday", "Monday"):
            assert other not in body, (where, other)
    # The digits: the two dates and the year, "12 degrees", "about 21 hours", "the 29th tithi"; nothing else.
    assert set(re.findall(r"\d+", text)) == {"29", "30", "2027", "12", "21"}
    assert set(re.findall(r"\d+", template)) == {"29", "30", "2027", "12", "21"}
    assert set(re.findall(r"\d+", registry)) == {"29", "30", "2027", "21"}
    # Each date is on the page once in the callout and nowhere else; "September" appears exactly twice on the page.
    assert text.count("29 September") == 1 == template.count("29 September")
    assert text.count("30 September") == 1 == template.count("30 September")
    assert text.count("September") == 2 and template.count("September") == 2
    assert text.count("29 September 2027") == 1 and text.count("30 September 2027") == 1
    # "2027": the two dated lines and the closing callout's "carries 2027 only".
    assert text.count("2027") == 3 == template.count("2027")
    assert text.count("12 degrees") == 1 and text.count("about 21 hours") == 1 and text.count("29th") == 1
    # The weekdays: Wednesday and Thursday only, never Friday (the day after Thursday is not named at all).
    assert {d for d in _WEEKDAYS if d in text} == {"Wednesday", "Thursday"}
    assert {d for d in _WEEKDAYS if d in template} == {"Wednesday", "Thursday"}
    assert {d for d in _WEEKDAYS if d in registry} == {"Wednesday", "Thursday"}
    for body in (text, template):
        for day in ("Wednesday", "Thursday"):
            assert body.count(day) == sum(s.count(day) for s in _PIECES), day
    assert re.findall(r"(Wednesday|Thursday), \d+ \w+ \d{4}", text) == ["Wednesday", "Thursday"]
    # Wednesday and Thursday are dated ONLY in the two callout lines: no other sentence puts a number next to a weekday.
    stripped = text.replace(CI1, "").replace(CI2, "")
    assert not re.search(r"(Wednesday|Thursday)[^.;]{0,25}\d", stripped.replace("Wednesday’s", "Wednesday").replace("Thursday’s", "Thursday"))
    assert not re.search(r"\b(?:Wednesday|Thursday), \d", stripped)
    # Controls: the patterns catch what they forbid.
    assert set(re.findall(r"\d+", "29 September 2027 and 28 September")) == {"29", "2027", "28"}
    assert re.findall(r"\b(\d{1,2}) September\b", "28 September") == ["28"]
    assert _MONTHS.search("in March") and _MONTHS.search("29 September") and not _MONTHS.search("may differ")
    assert re.search(r"\d:\d\d", "at 10:55") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 9 am", re.IGNORECASE)
    assert re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "the 30th") and not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "thirtieth")


def test_ma_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    # Computed from the pinned sentences, then pinned as literals so a miscount of either shows.
    expected = {"Mahalaya": 1, "Sarva Pitru": 3, "Amavasya": 15, "Chaturdashi": 2, "Krishna": 4, "Ashwina": 2, "Bhadrapada": 1,
                "amanta": 1, "purnimanta": 1, "Thursday": 8, "Wednesday": 8, "New Delhi": 7, "Drik Panchang": 10,
                "sunrise": 10, "tithi": 9, "festivals page": 2, "Panchang": 12, "panchang": 1, "classical": 1, "29th": 1,
                "rite": 1, "clock time": 1, "fortnight": 3, "sunrise rule": 3, "sunrise reckoning": 1}
    for word, n in expected.items():
        assert sum(s.count(word) for s in _PIECES) == n, word
        assert text.count(word) == n, word
        assert template.count(word) == n, word
    # "Mahalaya" is the page's one list label, in D1 only, and is in neither the registry entry nor the hero.
    assert text.count("Mahalaya") == 1 == D1.count("Mahalaya") and "Mahalaya" not in registry
    assert "mahalaya" not in registry.lower() and "mahalaya" not in (_STATIC / f"learn/{SLUG}/hero.svg").read_text().lower()
    assert "Mahalaya" not in _html.unescape(_article_element(_page(client)).replace("Mahalaya Amavasya (Sarva Pitru)", ""))
    # "Sarva Pitru" is the page's NAME: in CI1, and twice in D1; the registry entry carries it in the title, the summary, the
    # SEO fields and the FAQs, and nowhere is it followed by "Paksha".
    assert text.count("Sarva Pitru") == 3 == CI1.count("Sarva Pitru") + D1.count("Sarva Pitru")
    assert "Sarva Pitru" in registry and not re.search(r"Pitru(?! Amavasya)(?!\))", text.replace("Sarva Pitru", "Sarva-Pitru"))
    # Ashwina is the month the page uses (twice, in CI1 and M1); Bhadrapada is named only as the amanta count's name for it.
    assert text.count("Ashwina") == 2 and text.count("Bhadrapada") == 1
    assert "Ashwina" in registry and "purnimanta" not in registry and "Bhadrapada" not in registry
    # Chaturdashi is named in R2B and W1B only, with no date, link or detail; the tithi after the Amavasya is never named.
    assert text.count("Chaturdashi") == 2 == R2B.count("Chaturdashi") + W1B.count("Chaturdashi")
    assert "<a" not in re.search(r"<p>A tithi belongs.*?</p>", _template_nocomment(), flags=re.S).group(0)
    # A stray extra mention fails the count rather than hiding.
    assert (text + " Mahalaya").count("Mahalaya") == 2 != 1
    # "classical" is in R1 only (Table 3's "the classical table labels it the New Moon"), and the page never says the site
    # follows a classical rule.
    assert text.count("classical") == 1 == R1.count("classical") and "classical rule" not in text
    # No other month name, no school, no deity, no sibling festival (the related slugs carry them).
    for word in ("Kartika", "Shravana", "Chaitra", "Margashirsha", "Adhik", "adhika", "nija", "smarta", "vaishnava", "sect",
                 "Vishnu", "Shiva", "Yama", "Ganesh", "Anant", "Rishi", "Navratri", "Pitru Paksha", "Pitrupaksha", "Pitri",
                 "Pitru Dosh", "Darsha", "Anvadhan", "Somavati", "Bengal", "Durga", "Devi"):
        assert word not in text and word not in registry and word not in template, word


def test_ma_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        for cls, (rx, _positives) in MA_CLASSES.items():
            found = re.search(rx, body, re.IGNORECASE)
            assert not found, (where, cls, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
        found = MA_BAN.search(body)
        assert not found, (where, found.group(0))
        low = body.lower()
        for name in _NAMES_ABSENT:
            assert name not in low, (where, name)
        # Only September, and only 29 and 30: the other months are caught by the months pattern too.
        assert not _MONTHS.search(body.replace("September", "")), where
    # The audit comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    src = _template_source()
    for word in ("tarpan", "aparahna", "Pitru Paksha", "Navratri", "Ghatasthapana", "Anvadhan", "Darsha Amavasya"):
        assert word in src and word not in rendered, word
    # Positive controls: every class catches every word it exists for.
    for cls, (rx, positives) in MA_CLASSES.items():
        assert len(positives) >= 15, cls
        for written in positives:
            assert re.search(rx, written, re.IGNORECASE), (cls, written)
            assert MA_BAN.search(written), (cls, written)
    # Survivor controls: the words the page DOES print trip no class, and each is printed on the page or the entry.
    whole = rendered + " " + registry
    for survivor in _SURVIVORS:
        assert not MA_BAN.search(survivor), survivor
        assert survivor.lower() in whole.lower(), survivor
    for sentence in SENTENCES + (TIP,) + LABELS + tuple(HEADINGS):
        assert not MA_BAN.search(sentence), sentence
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "ravine", "festival", "Moon", "Thursday", "Wednesday", "Chaturdashi", "Amavasya", "civil days",
                 "ephemeris", "the sunrise rule gives Thursday", "the late morning of Wednesday", "about 21 hours", "29th",
                 "Sarva Pitru Amavasya 2027", "thirtieth", "message", "rite", "writer", "flourishing", "prosperity",
                 "dependent", "the New Moon", "Krishna", "waning", "fortnight", "purnimanta", "within about two minutes",
                 "a little under two hours", "a time that differs by city", "a local panchang"):
        assert not MA_BAN.search(safe), safe
    # "crowd source" is the one deliberate hazard probe: `\bcrows?\b` must NOT fire on "crowd".
    assert not MA_BAN.search("crowd source")
    # The sentences that look closest to the banned shapes are not caught, and the shapes themselves are.
    for s in (CI3, R2C, T1B, T1C, W1, W1B, C2, M2, M3):
        assert not MA_BAN.search(s), s
    assert MA_BAN.search("Drik Panchang applies the sunrise rule") and MA_BAN.search("a calendar that uses another test")
    assert MA_BAN.search("at midnight") and MA_BAN.search("the tarpan is done") and MA_BAN.search("the Pitru Paksha")
    assert not MA_BAN.search("early on Thursday morning") and MA_BAN.search("early on Friday morning")
    assert not MA_BAN.search("the late morning of Wednesday") and MA_BAN.search("the morning of Wednesday")
    assert not MA_BAN.search("a little under two hours") and MA_BAN.search("two hours") and MA_BAN.search("a few hours")
    assert not MA_BAN.search("Sarva Pitru") and MA_BAN.search("Pitru Dosh") and MA_BAN.search("the Pitru")
    assert not MA_BAN.search("about 21 hours") and MA_BAN.search("about 22 hours")
    # A constructed bad page: each of these, appended to a good sentence, is caught.
    for bad in ("Tarpan with sesame and kusha is offered facing south.", "The crow, the cow and the dog are fed.",
                "Ancestors are remembered; it is not mourning.", "It closes Pitru Paksha.", "Navratri begins the next day.",
                "Pratipada follows it.", "The shraddha is in the afternoon (aparahna).", "Avoid a wedding; it is not auspicious.",
                "Drik Panchang uses the sunrise rule.", "It is kept on 28 September.", "In Kolkata it is the same.",
                "Drik is wrong.", "It begins at 10:55 IST.", "Friday is the day after.", "Darsha Amavasya is also listed.",
                "Ghatasthapana is on the Thursday.", "Rahu rules the tithi.", "The tithi has the index 29.",
                "Kshaya and vriddhi tithis differ."):
        assert MA_BAN.search(CI3 + " " + bad), bad


def test_ma_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert 3 <= len(a.faqs) <= 4
    assert a.title == "Sarva Pitru Amavasya 2027: Two Dates and How They Are Reckoned"
    assert a.seo_title == "Sarva Pitru Amavasya 2027: 29 or 30 September"
    assert a.seo_title.startswith("Sarva Pitru Amavasya 2027")
    assert a.seo_description == ("Sarva Pitru Amavasya 2027: Drik Panchang lists Wednesday, 29 September; the sunrise rule in "
                                 "New Delhi gives Thursday, 30 September. Why they differ.")
    assert a.summary == ("Drik Panchang (New Delhi) lists Sarva Pitru Amavasya on Wednesday, 29 September 2027; this site's sunrise "
                         "reckoning places the Amavasya tithi on Thursday, 30 September 2027, in New Delhi. This page states "
                         "both dates and how the sunrise rule is applied, with no clock time and no window for any rite.")
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    # The related cards are the registry's own, each a page that exists, and NOT Navratri (a sibling the page never names), NOT
    # the pitru-dosh pages (a "dosh" card would imply a claim the page does not make), NOT vivah-muhurat-2027.
    assert a.related == ("pitru-paksha-2027", "anant-chaturdashi-2027", "rishi-panchami-2027", "sharad-purnima-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert not [s for s in a.related if s.startswith("pitru-dosh") or s.startswith("vivah") or s.startswith("navratri")]
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # Appended after Pitru Paksha 2027 (the registry order the festivals card depends on): this page is the LAST article. The
    # stem "mahalaya-amavasya" is nothing else's prefix.
    assert [x.slug for x in ARTICLES if x.slug.startswith("mahalaya")] == [SLUG]
    # Chhath Puja 2027 (slice 34) is now the LAST article: any "last", "second-to-last" or "before those" in the comment above
    # predates it, and the pins below are the authority.
    assert ARTICLES[-1].slug == "chhath-puja-2027"  # slice 34; every pin below shifted by one again
    assert ARTICLES[-2].slug == "bhai-dooj-2027"  # slice 33; every pin below shifted by one again
    assert ARTICLES[-3].slug == "govardhan-puja-2027"  # slice 32; every pin below shifted by one again
    assert ARTICLES[-4].slug == "narak-chaturdashi-2027"  # slice 31; every pin below shifted by one again
    assert ARTICLES[-5].slug == "dhanteras-2027"  # slice 30; the pins below shifted by one
    assert ARTICLES[-6].slug == "karva-chauth-2027"  # slice 29; the comment above predates slices 28 and 29
    assert ARTICLES[-7].slug == "sharad-purnima-2027" and ARTICLES[-8] is a and ARTICLES[-9].slug == "pitru-paksha-2027"
    assert ARTICLES[-10].slug == "anant-chaturdashi-2027" and ARTICLES[-11].slug == "rishi-panchami-2027"
    assert ARTICLES[-12].slug == "hartalika-teej-2027"
    assert len(ARTICLES) == 116
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence.
    row = next(f for f in FESTIVALS if f.slug == "mahalaya-amavasya")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    # The row shrank by design in #2087 (four fields down to eight sentences), then #2093 added the listed-day /
    # sunrise-day sentence to both notes: note_en 3, note_hi 4 (split at the dash, the danda and the semicolon),
    # significance 4, observance 1 = 12. It is a floor, not a pin, so an added sentence does not break it and a lost one does.
    assert n_sentences >= 12
    for word in ("shraddha", "tarpan", "sesame", "kusha", "crow", "pind", "brahmin", "gaya", "anvadhan", "obligation",
                 "remembrance", "mourning", "aparahna", "bengal", "durga", "devi", "goddess", "pitru paksha", "ancestor"):
        assert not re.search(rf"\b{word}", page), word
    # The registry's observance_window (Drik's attribution since #2087; the unsourced "aparahna" term is gone) is data here,
    # never printed or repeated.
    assert row.observance_window == "Amavasya tithi, as listed by Drik Panchang (New Delhi)"
    assert "observance_window" not in page and "aparahna" not in page and "prevailing" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert not getattr(a, "llm_summary", "")
    # Controls: a copied registry sentence would be caught by the comparison above.
    first = " ".join(re.split(r"(?<=[.;—।])\s+", row.significance)[0].lower().split())
    assert first and first in (first + " " + page)


def test_ma_faqs_state_both_dates_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them(client):
    from astro_ai.learn_registry import ARTICLES

    a = _article()
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert q1["q"] == "When is Sarva Pitru Amavasya in 2027?"
    assert q2["q"] == "Why do the two dates differ for Sarva Pitru Amavasya 2027?"
    assert q3["q"] == "What does this page not give?"
    # 1: both dates, each with its own source, and the one-day difference stated without choosing.
    assert q1["a"] == (CI1.replace("’", "'") + " " + CI2.replace("’", "'") + " The two dates differ by one day, and this page "
                       "shows which day the sunrise rule gives and does not choose between them.")
    assert q1["a"].startswith(f"Drik Panchang (New Delhi) lists Sarva Pitru Amavasya on {_day(_wed())}, in Ashwina, Krishna "
                              "Amavasya.")
    assert f"places the Amavasya tithi on {_day(_thu())}, in New Delhi." in q1["a"]
    # 2: the rule, the window words, the sunrise tithis, the two dates, and no rule claimed for Drik.
    start, end = _ma_bounds()
    sw, ew = _start_words(start), _end_words(start, end)
    assert q2["a"].startswith("A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days.")
    assert (f"the Amavasya begins in {sw} and ends {ew}, after about 21 hours (computed here, not taken from Drik Panchang)"
            ).replace("’", "'") in q2["a"]
    assert ("The tithi at Wednesday's sunrise is Krishna Chaturdashi and at Thursday's sunrise it is Amavasya, so the sunrise "
            "rule gives Thursday and Drik Panchang prints Wednesday.") in q2["a"]
    assert q2["a"].endswith("This page does not say why Drik Panchang prints Wednesday and does not choose between the two.")
    assert "rule Drik" not in q2["a"] and "Drik Panchang applies" not in q2["a"] and "because" not in q2["a"]
    # 3: what the page does not give, in its own words (the page's closing callout, condensed).
    assert q3["a"].startswith("It does not describe what is kept on this day, who keeps it, or how it relates to any other day")
    assert "does not say which of the two days to keep, because this site has no sourced statement of any of these" in q3["a"]
    assert ("The Wednesday date is Drik Panchang's for New Delhi; the Thursday date and the start and end of the Amavasya are "
            "this site's own computation, given in words.") in q3["a"]
    for f in a.faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        for other in ("2026", "2028", "28 September", "1 October", "Friday", "Tuesday"):
            assert other not in both, other
        assert not MA_BAN.search(both.replace("'", "’")), (f["q"], MA_BAN.search(both.replace("'", "’")).group(0))
        assert set(re.findall(r"\d+", both)) <= {"2027", "29", "30", "21"}, f["q"]
    # `because` appears once in the whole entry, in FAQ 3 (the shared "no sourced statement" clause); the page prints none.
    assert sum((f["q"] + " " + f["a"]).lower().count("because") for f in a.faqs) == 1 and "because" in q3["a"]
    # Textually distinct from every other article's FAQ answers, and from each other.
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not ({f["a"] for f in a.faqs} & others)
    assert len({f["a"] for f in a.faqs}) == len(a.faqs)
    # Controls: the distinctness test would catch a copied answer (Pitru Paksha's FAQ 3 is the nearest neighbour).
    pp = next(x for x in ARTICLES if x.slug == "pitru-paksha-2027")
    assert pp.faqs[2]["a"] not in {f["a"] for f in a.faqs}
    assert ({pp.faqs[2]["a"]} & others) and not ({pp.faqs[2]["a"]} & {f["a"] for f in a.faqs})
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


def test_ma_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Sarva Pitru Amavasya 2027" in r.text
    # Control: the patch is live (a patched storage call raises), so a page that called it would have failed.
    with pytest.raises(AssertionError):
        storage.get("x")
    with pytest.raises(AssertionError):
        llm.generate_reading()


def test_ma_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 0
    # The links are the festivals page twice (D2, the closing callout) and the Panchang twice (the tip, the city sentence).
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 2
    assert 'href="/learn/' not in _template_nocomment()
    low = html.lower()
    for word in ("pitru-dosh", "dosh", "vivah", "muhurat", "remed", "saturn", "jupiter", "manglik", "griha", "wedding",
                 "diwali", "navratri", "gochar", "hartalika", "janmashtami", "onam", "dussehra", "rishi", "anant",
                 "pitru-paksha", "pitru paksha"):
        assert word not in low, word


def test_ma_pitru_paksha_links_here_and_the_edge_reaches_the_sitemap_index_the_card_and_the_strip(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for, next_with_articles
    from astro_ai.learn_registry import get_article
    from astro_ai.routes import festivals as festivals_route

    pp = get_article("pitru-paksha-2027")
    assert SLUG in pp.related and pp.related[-1] == SLUG
    assert pp.related == ("anant-chaturdashi-2027", "rishi-panchami-2027", "navratri-2027", SLUG)
    # The inbound edge is a related card on Pitru Paksha's page: a crawlable link, once, with no edit to its template.
    host = client.get("/learn/pitru-paksha-2027/")
    assert host.status_code == 200 and host.text.count(f'href="/learn/{SLUG}/"') == 1
    pp_src = (_TEMPLATES / "pitru-paksha-2027.html").read_text(encoding="utf-8")
    assert f'href="/learn/{SLUG}/"' not in pp_src and pp_src.startswith("{# lastmod: 2026-12-21 #}")
    # Pitru Paksha's page still carries neither name (its own claims test pins the bans; this keeps the edge from leaking in).
    host_text = _html.unescape(_squash(_article_element(host.text))).lower()
    pp_body = re.sub(r"\{#.*?#\}", "", pp_src, flags=re.S).lower()  # the audit comment names Mahalaya to record the ban
    assert "mahalaya" not in pp_body and "sarva pitru" not in pp_body and "amavasya" not in pp_body
    assert "mahalaya" not in host_text and "sarva pitru" not in host_text and "amavasya" not in host_text
    # This page links back to Pitru Paksha, Anant Chaturdashi and Rishi Panchami as related cards, once each, and not to Navratri.
    page = _page(client)
    for slug in ("pitru-paksha-2027", "anant-chaturdashi-2027", "rishi-panchami-2027"):
        assert page.count(f'href="/learn/{slug}/"') == 1, slug
    assert 'href="/learn/navratri-2027/"' not in page
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text
    # Controls: no other 2027 festival page was edited to link here, and the pitru-dosh pages do not link here.
    # #1636: the Diwali/Navratri host that links here once, on words it already printed, is left out of this loop.
    for other in ("diwali-2027", "ganesh-chaturthi-2027", "pongal-2027", "dussehra-2027", "onam-2027",
                  "krishna-janmashtami-2027", "nag-panchami-2027", "hartalika-teej-2027", "rishi-panchami-2027",
                  "anant-chaturdashi-2027", "pitru-dosh", "pitru-dosh-remedies", "vivah-muhurat-2027"):
        assert f'href="/learn/{SLUG}/"' not in (_TEMPLATES / f"{other}.html").read_text(encoding="utf-8"), other
    # The festivals card: `learn_article_for` matches by slug prefix, so this page is Mahalaya Amavasya's, and the Pitru Paksha
    # and Navratri rows still find their own pages (different festivals).
    row = next(f for f in FESTIVALS if f.slug == "mahalaya-amavasya")
    assert learn_article_for(row).slug == SLUG
    for fest, slug in (("pitru-paksha", "pitru-paksha-2027"), ("navratri", "navratri-2027")):
        assert learn_article_for(next(f for f in FESTIVALS if f.slug == fest)).slug == slug
    # /festivals cuts its cards to six months ahead, so the card for 29 September 2027 is on the page from April 2027: `today`
    # is pinned, so the test does not depend on the date it runs. MEASURED (2026-12-22, today pinned to 2027-04-15): the card
    # shows the REGISTRY's day, "29 September 2027 · Wednesday", and the page's own lunar calendar marks the Amavasya on the
    # 30th (the sunrise-rule day), beside Navratri: DATA, so a change to either is a red test, not a silent one.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 4, 15))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text and "2027-09-29" in r.text
    flat = _html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>", "", r.text, flags=re.S))))
    assert "29 Mahalaya Amavasya (Sarva Pitru) 30 Navratri (begins) · Amavasya" in flat
    assert re.search(r"Mahalaya Amavasya \(Sarva Pitru\) .{0,80}?29 September 2027 · Wednesday", flat)
    # The homepage "Coming up" strip uses the same helper. MEASURED (2026-12-22): from 1 August 2027 the order is (date,
    # priority, slug); Anant Chaturdashi (2027-09-14) is the EIGHTH, Pitru Paksha (2027-09-16) the NINTH, this page (2027-09-29,
    # the registry's day) the TENTH, Navratri (2027-09-30) the ELEVENTH and Dussehra (2027-10-09) the TWELFTH. The eight- and
    # nine-slug strips are therefore UNCHANGED by this page.
    strip8 = [art.slug for _d, _f, art in next_with_articles(date(2027, 8, 1), 8)]
    assert strip8[-1] == "anant-chaturdashi-2027" and SLUG not in strip8
    strip9 = [art.slug for _d, _f, art in next_with_articles(date(2027, 8, 1), 9)]
    assert strip9 == strip8 + ["pitru-paksha-2027"] and SLUG not in strip9
    strip10 = [(str(d), art.slug) for d, _f, art in next_with_articles(date(2027, 8, 1), 10)]
    assert [s for _d, s in strip10] == strip9 + [SLUG] and strip10[-1] == ("2027-09-29", SLUG)
    strip11 = [art.slug for _d, _f, art in next_with_articles(date(2027, 8, 1), 11)]
    assert strip11 == [s for _d, s in strip10] + ["navratri-2027"]
    # A SHADOW, recorded and pinned (#1764): `learn_article_for` matches by slug prefix only, so once 2027's Amavasya has passed
    # the card carries the 2028 date (18 September 2028) and still links THIS page, which carries 2027 only. A change to the
    # shadow is a red test, not a silent one.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 4, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2028-09-18" in r.text and "2027-09-29" not in r.text
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert f"/learn/{SLUG}/" not in r.text and row.dates[2028] == "2028-09-18"
    # Control: the page itself prints neither of the other years' dates.
    body = _text(client)
    assert "2026" not in body and "2028" not in body and "18 September" not in body and "10 October" not in body


def test_ma_the_hero_is_two_gold_ticks_and_one_dark_bar_lying_across_only_the_second(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert 'id="title-ma27"' in svg and 'id="desc-ma27"' in svg and 'aria-labelledby="title-ma27 desc-ma27"' in svg
    assert "Sarva Pitru Amavasya 2027" in svg and "Pitru Paksha" not in svg and "Mahalaya" not in svg
    assert "Navratri" not in svg and "Anant" not in svg and "Dussehra" not in svg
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
    # Geometry, derived rather than typed: TWO gold vertical ticks (two sunrises) and one dark bar that begins BETWEEN them and
    # ends after the second (a span that holds exactly one sunrise, Thursday's, with margin on both sides).
    ticks = [tuple(map(float, m)) for m in re.findall(r'<path d="M(-?\d+\.?\d*) (-?\d+\.?\d*)L(-?\d+\.?\d*) (-?\d+\.?\d*)"', svg)]
    assert len(ticks) == 2 and len(re.findall(r"<path ", svg)) == 2
    for x1, y1, x2, y2 in ticks:
        assert x1 == x2 and y1 != y2  # vertical
    ticks.sort()
    (t1, ya1, _t1b, yb1), (t2, ya2, _t2b, yb2) = ticks
    assert t1 < t2 and (ya1, yb1) == (ya2, yb2)  # the same span, side by side
    gold = re.search(r'<g fill="none" stroke="#C8A44D" stroke-width="(\d+\.?\d*)"', svg)
    assert gold and svg.count('stroke="#C8A44D"') == 1
    half = float(gold.group(1)) / 2
    assert float(gold.group(1)) <= 6  # thin
    bars = re.findall(r'<rect x="(\d+\.?\d*)" y="(\d+\.?\d*)" width="(\d+\.?\d*)" height="(\d+\.?\d*)"[^>]*fill="#140F1C"', svg)
    assert len(bars) == 1
    bx, by, bw, bh = map(float, bars[0])
    assert bx > t1 + half + 20  # begins well right of the FIRST tick, clear of its stroke (so only the second is inside)
    assert bx < t2 - half - 20  # and well left of the second: it begins between them
    assert bx + bw > t2 + half + 20  # and ends well right of the second tick
    top, bottom = min(ya1, yb1), max(ya1, yb1)
    assert top < by and by + bh < bottom  # the bar sits inside the ticks' span
    assert bw > bh  # a bar, not a square or a disc
    assert f'rx="{bh / 2:g}"' in svg  # fully rounded ends
    # Controls: a bar that starts at a tick, or ends before the second tick, would fail the checks above.
    def begins_ok(x):
        return t1 + half + 20 < x < t2 - half - 20

    def ends_ok(e):
        return e > t2 + half + 20

    assert begins_ok(bx) and not begins_ok(t1) and not begins_ok(t2) and not begins_ok(t2 + 10)
    assert ends_ok(bx + bw) and not ends_ok(t2) and not ends_ok(bx + 40) and not ends_ok(t1 + bw)
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)
    assert client.get(f"/static/learn/{SLUG}/hero.svg").status_code == 200


def test_ma_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # The page asserts no rule of its own for the festival because knowledge/*.md has none: a zero for the TERMS, not the
    # concept, and data/ was absent, so this is against the 11 knowledge/*.md files only. When a source lands this turns
    # red and the page's claim that it gives the Wednesday as Drik's is to be revisited, not edited around.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\bmahalaya", r"\bsarva pitru", r"\bpitru paksha\b", r"\bpitrupaksha\b", r"\bshraa?ddha", r"\bshradh",
                 r"\bsraddh", r"\btarpan", r"\baparahn", r"\bdarsha\b", r"\bkshaya", r"\banvadhan", r"\bsomavati",
                 r"\bghatasthapana", r"\bishti\b", r"\bnavratri", r"\bashwina\b", r"\bgaya\b", r"\bkusha\b", r"\bpinda?\b",
                 r"\bmadhyahn", r"\bpratipada shraddha", r"\bbengal"):
        assert not re.search(term, whole), term
    # "Vriddhi" is a hit, but only as the Nitya Yoga (a different thing from a tithi's vriddhi): every line names the yoga.
    vr = [ln for t in texts for ln in t.splitlines() if "vriddhi" in ln]
    assert vr and all("yoga" in ln or "brahma" in ln or "growth" in ln or "karana" in ln for ln in vr)
    # "Amavasya" has corpus lines (Table 3's New Moon row, and the "avoid" lists for muhurat activities), and L2782 says the
    # "Amavasya-as-ancestral-rites" idea is "widely held but are not in these books": the page claims no rite.
    assert re.search(r"amavasya-as-ancestral-rites are widely held but are not in these books", " ".join(whole.split()))
    # "Bhadrapada" and "Ashwina" as MONTHS have no corpus definition: every Bhadrapada hit is the nakshatra, the table row or a
    # tracker line, and Ashwina has no hit at all.
    hits = [ln for t in texts for ln in t.splitlines() if "bhadrapada" in ln]
    assert hits and not any(re.search(r"bhadrapada (?:month|shukla|krishna|masa)|month of bhadrapada", ln) for ln in hits)
    # Table 3 (the Chaturdashi and Amavasya rows), the sunrise rule and the amanta/suklanta fork are in the corpus.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    assert "| 14th | 29th | Chaturdasi | Venus |" in ref and "| — | 30th | Amavasya (New Moon) | Rahu |" in ref
    assert "Look at the sunrise to determine a Tithi." in ref and "a Tithi may span 2 civil days" in ref
    assert "Within lunar calendar there are two types, AMANTA and SUKLANTA." in ref and "In\n> AMANTA, new months starts just" in ref
    assert "paksha first, then tithi name" in ref and "tithis 1–15 are Shukla and\n16–30 Krishna" in ref
    assert "A tithi can exceed 24 hours" in ref and "changes by exactly 12°" in ref
    # Controls: the scan does find terms that ARE there.
    assert any("tithi" in t for t in texts) and any("amanta" in t for t in texts) and any("amavasya" in t for t in texts)
    assert re.search(r"\bpitru dosh\b", whole) and re.search(r"\bpitris\b", whole)
