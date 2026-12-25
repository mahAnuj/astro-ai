"""#2048 (slice 28): /learn/sharad-purnima-2027/ states TWO dates for Sharad Purnima 2027 and does not choose between them:
Thursday, 14 October 2027 (Drik Panchang, New Delhi; the registry's `sharad-purnima` row, "Kojagara Puja / Sharad Purnima") and
Friday, 15 October 2027 (THIS SITE's sunrise reckoning at New Delhi, which Drik lists separately as "Ashwina Purnima"), how
the sunrise rule is applied, and nothing else.

Like the Mahalaya slice, the registry and the site's own rule DISAGREE: Shukla Chaturdashi is running at Thursday's New Delhi
sunrise (0-based `chart._tithi_at` index 13) and the Purnima (index 14) at Friday's, with exactly ONE sunrise inside it (the
Purnima runs Thursday 18:49:44 to Friday 19:16:59 IST, 24 h 27 m, and wide margins: Thursday's sunrise is 12 h 28 m before the
start, Friday's is 12 h 55 m before the end). Kolkata, Guwahati and Mumbai give the same 13 / 14. The disagreement is
SYSTEMATIC: the sunrise-Purnima day is the day AFTER the registry's day in 2026 (26 October against 25), 2027 (15 against 14)
and 2028 (3 October against 2). The page states both days, attributes each to its own source, and never says why Drik lists the
Thursday: Drik's OWN festival-rule page was NOT read, so Drik's rule for placing Sharad Purnima on Thursday is NOT known and the
page claims none (the registry's comment, "Purnima current from moonrise through nishita", is pinned below as a DATA FLAG).

The date gate reads each date on its own physical line: the Drik line carries "Sharad Purnima" (the registry source), the other
carries "sunrise reckoning places the Purnima" (a ComputedSource in scripts/verify_learn_article_dates.py: the first day in
registry-1 .. registry+1 whose New Delhi sunrise tithi is index 14). The tests below pin both, with controls that swap the dates
and drop the phrase and must turn the gate red.

NO clock time of any kind is printed. The page prints the window in WORDS ("Thursday evening, after Thursday's sunset in New
Delhi", "Friday evening, after Friday's sunset", "a little over 24 hours") and this file pins the words as inequalities against
the ephemeris (exact instants once, at +/- 2 s, plus Drik's printed ends as DATA, never printed: Chaturdashi "upto 06:49 PM"
Thursday, Purnima "upto 07:16 PM" Friday, fetched 2026-12-22 from Drik's day pages for New Delhi; the site's instants are 44 s
and 59 s later, so "within about two minutes" holds).

Corpus (src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition L2108-2112; Shukla 1-15, waxing L2118-2121; Table 3
rows "14th | 29th | Chaturdasi" L2142 and "15th | -- | Paurnami / Paurnimasya / Poornima (Full Moon)" L2143 (the lord is never
printed); the paksha-first naming L2146-2147; the sunrise rule and "a Tithi may span 2 civil days" L2379-2381; a tithi can
exceed 24 hours L2388. Sharad, Kojagara, Ashwina, moonrise and nishita have 0 word-bounded hits in knowledge/*.md (data/ was
absent: against knowledge/*.md only), so "Sharad Purnima" and "Ashwina" are labels attributed to Drik Panchang and to this site's
festival list, never asserted as classical, and the page claims no rite, no vigil, no kheer and no moonlight.

DATA FLAGS, pinned and never printed: (1) the registry comment on the row says "Purnima current from moonrise through nishita on
all three dates", but Drik's own day page prints moonrise 05:01 PM on Thursday and the Chaturdashi running until 06:49 PM, so
the Purnima begins AFTER that moonrise; the ephemeris agrees (the tithi at 17:01 is Chaturdashi, index 13). Drik's rule for
Thursday was not read, so this is a finding, not a correction. (2) The registry copy for the row (note_en, note_hi,
significance, observance) is wholly unsourced (kheer, moonlight, Kojagari vigil, Lakshmi, Braj, ayurveda for respiratory and
pitta complaints): note_en ships to /panchang, the emails and the rashifal prompt, significance and observance to /festivals,
none of it to this page (pinned absent sentence by sentence); a #2087-style follow-up is recommended, not done here. (3) the
registry day is the sunrise-Chaturdashi day in 2026, 2027 and 2028. (4) the festivals card for 2028 is a year-blind shadow. The
ban list below is class by class, each class with positive controls and each word the page DOES print with a survivor control.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "sharad-purnima-2027"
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
_CHATURDASHI, _PURNIMA = 13, 14  # 0-based `chart._tithi_at` index; the names are asserted below
_KEY = "sunrise reckoning places the purnima"

# The page's sentences, verbatim (typographic apostrophes, as the page renders them; inline tags removed).
LABELS = ("In short", "Sunrise in YOUR city", "What this page does not give")
HEADINGS = ["The date, and where it comes from", "How the day is reckoned"]
CI1 = "Drik Panchang (New Delhi) lists Sharad Purnima on Thursday, 14 October 2027, in Ashwina, Shukla Purnima."
CI2 = "This site’s sunrise reckoning places the Purnima tithi on Friday, 15 October 2027, in New Delhi."
CI3 = ("Drik Panchang lists a Purnima on each of these two days, and the sunrise rule gives Friday; this page does not choose "
       "between them.")
TIP = ("A tithi starts and ends at a clock time, and sunrise moves a little from city to city. Open the Panchang and use "
       "its Change city box to see sunrise and sunset for your city and any date you choose.")
D2 = "This site’s festivals page lists the Thursday as Sharad Purnima, as Drik Panchang does."
R1 = "Purnima is the fifteenth and last tithi of the waxing, Shukla, fortnight, and the classical table labels it the Full Moon."
R1B = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly 12 "
       "degrees.")
R2 = "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
R2B = ("By that rule, in New Delhi the tithi at Thursday’s sunrise is Shukla Chaturdashi, the 14th tithi, and at Friday’s "
       "sunrise it is Purnima.")
R2C = "So by the sunrise rule, the Purnima tithi falls on Friday in New Delhi."
W1 = ("This site’s ephemeris reads the Purnima as beginning on Thursday evening, after Thursday’s sunset in New Delhi, and "
      "ending on Friday evening, after Friday’s sunset, so it lasts a little over 24 hours.")
W1B = ("These times are computed here, not taken from Drik Panchang; the times Drik Panchang prints for the end of the "
       "Chaturdashi and of the Purnima agree with them to within about two minutes.")
T1 = "The Purnima spans two civil days, Thursday and Friday."
T1B = "Drik Panchang lists Sharad Purnima on the Thursday and Ashwina Purnima on the Friday, and the sunrise rule gives Friday."
T1C = "This page does not say why Drik Panchang lists these on two days and does not choose between the two days."
N1 = "This page reads New Delhi only; for another city, use the Panchang."
C1 = "It does not describe what is kept on this day, who keeps it, or how it relates to any other day."
C2 = "It does not say which hours of any day suit any rite, and it does not say which of the two days to keep."
C3 = ("This site has no sourced statement of any of these, and a time that differs by city is better read from a local "
      "panchang than from a general page.")
C4 = "The Thursday date is Drik Panchang’s for New Delhi."
C5 = ("The sunrise-rule placement on Friday, and the start and end of the Purnima, are this site’s own computation, and the "
      "page carries 2027 only.")
C6 = "For the other dates this site tracks, see the festivals page."
CLOSE = " ".join((C1, C2, C3, C4, C5, C6))
# The paragraphs of the <article>, in order: nothing else is a <p>. Each is the WHOLE text of its own paragraph.
PARAS = [CI1, CI2, CI3, TIP, D2, " ".join((R1, R1B)), " ".join((R2, R2B, R2C)), " ".join((W1, W1B)),
         " ".join((T1, T1B, T1C)), N1, CLOSE]
SENTENCES = (CI1, CI2, CI3, D2, R1, R1B, R2, R2B, R2C, W1, W1B, T1, T1B, T1C, N1, C1, C2, C3, C4, C5, C6)
_PIECES = SENTENCES + (TIP,) + LABELS + tuple(HEADINGS)

_MONTHS = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# The ban list, class by class. Written fresh for this page; never loosened. Each class: (regex, positive controls it
# must catch). Words the page DOES print are in _SURVIVORS and must trip none of them. "Sharad Purnima", "Ashwina Purnima" and
# "Purnima" are the page's NAME and its subject, so they are not in a class; "sharad" bare, as a season, is.
SP_CLASSES = {
    # the night, the moon's light, the vigil, the food, the goddess and the Braj story (all 0 hits in knowledge/*.md)
    "night_moon_food": (
        r"\bmoonrise|\bmoonlight|\bmoonset|\bmoonbeam|\bmoon-?lit|\bnights?\b|\bovernight|\btonight|\bnishit|\bnisheeth"
        r"|\bmidnight|\bvigil|\bjagara?n|\bjagran|\bjaagran|\bawake|\bkheer|\bkhir\b|\bpayas|\bkoj\w*gar|\blakshmi|\blaxmi|\bkrishna"
        r"|\bgopi|\bbraj\b|\bmaharaas|\braas\b|\brasa lila|\bflute|\bopen sky|\brays\b|\bsilver\b|\bclay\b|\bbhajan|\bdice\b"
        r"|\bprasad|\bsleep",
        ("moonrise", "moonlight", "moonset", "a moonlit sky", "the night", "tonight", "overnight", "nishita", "Nishith kaal",
         "midnight", "vigil", "jagaran", "jagran", "Jaagran", "kheer", "Khir", "Kojagara", "Kojagari", "Lakshmi", "Laxmi",
         "Krishna", "the gopis", "Braj", "Maharaas", "Raas", "rays", "a silver vessel", "clay", "bhajan", "dice", "prasad",
         "the open sky", "awake"),
    ),
    # rites, offerings, bathing, giving and worship: "rite" is printed in "suit any rite" (the page and FAQ 3) and "window for any rite"
    # (the entry's summary) only, so the two `(?<!...)` keep exactly those
    "ritual": (
        r"(?<!suit any )(?<!window for any )\brites?\b|\britual|\bpuja\b|\bpooja|\bpujan|\bvrat\b|\bvrata\b|\bfast(?:s|ed|ing)?\b|\bworship|\bprayer"
        r"|\bpray\b|\bmantra|\bceremon|\bsnan|\bsnaan|\bdaan|\bdan\b|\bcharity|\bdonat|\bgift|\blamps?\b|\bdiya|\boffer|\bbath"
        r"|\bganga|\bpilgrim|\bpuran|\bkatha|\bstor(?:y|ies)\b|\bsacred|\bholy|\bdevotee|\bdevotion|\bhoma|\bhavan|\baarti"
        r"|\bbhog|\bnaivedya",
        ("the rite", "rites", "a rite is kept", "ritual", "puja", "Pooja", "vrat", "vrata", "a fast", "fasting", "worship",
         "a prayer", "a mantra", "a ceremony", "snan", "snaan", "daan", "charity", "a donation", "a gift", "lamps", "a diya",
         "an offering", "a bath", "Ganga", "a pilgrimage", "a sacred", "devotees", "aarti", "a story", "the Puranas"),
    ),
    # the health claim of the registry's observance copy and the blessings of the vigil
    "health": (
        r"\bayurved|\bmedicin|\bhealth|\bheal|\brespirat|\bpitta|\basthma|\bcure|\bremed|\bwell-?being|\bdisease"
        r"|\bailment|\bcomplaint|\bsymptom|\btherapeutic|\bprosper|\bwealth|\bblessing|\bboon",
        ("ayurveda", "Ayurvedic", "medicinal", "medicine", "health", "healing", "heals", "respiratory", "pitta", "asthma",
         "a cure", "remedy", "remedies", "well-being", "wellbeing", "disease", "ailments", "complaints", "symptoms",
         "therapeutic", "prosperity", "wealth", "blessings", "a boon"),
    ),
    # sibling festivals, other months, season words, Kaumudi, Anvadhan, Ishti, the two month counts and "Sharad" bare
    "named_periods": (
        r"\bnavratri|\bnavaratri|\bdussehra|\bdasara|\bvijayadashami|\bdiwali|\bdeepavali|\bdhanteras|\bkarwa|\bkarva"
        r"|\bpratipada|\bpratipat|\bpitru|\bmahalaya|\bamavasya|\bkartika|\bkartik|\bbhadrapada|\bmargashirsha|\bchaturmas|\bishti"
        r"|\banvadhan|\bkaumudi|\bguru purnima|\bbuddha|\bsharad(?! purnima)|\bsarad|\bpurnimanta|\bamanta|\bsuklanta"
        r"|\bekadashi|\bsankranti|\bjanmashtami|\bganesh|\bonam\b|\bhartalika|\brishi panchami|\banant|\bchhath|\bgovardhan"
        r"|\bvalmiki",
        ("Navratri", "Navaratri", "Dussehra", "Dasara", "Vijayadashami", "Diwali", "Deepavali", "Dhanteras", "Karwa Chauth",
         "Karva Chauth", "Pratipada", "Pratipat", "Pitru Paksha", "Mahalaya", "Amavasya", "Kartika", "Bhadrapada", "Chaturmasa",
         "Ishti", "Anvadhan", "Kaumudi", "Guru Purnima", "Buddha Purnima", "Sharad season", "the Sharad Ritu", "Sharad",
         "purnimanta", "amanta", "Suklanta", "Ekadashi", "Sankranti", "Janmashtami", "Ganesh Chaturthi", "Chhath"),
    ),
    # the clock, the afternoon and the muhurat; digits for any hour; the one "24 hours", "evening" and "about two minutes" the
    # page prints. `(?!24\b)` and `(?<!...)` keep exactly those.
    "time_of_day": (
        r"\baparahn|\bafternoon|\bnoon\b|\bmidday|\bmadhyahn|\bforenoon|\bpradosh|\bmorning|\bdawn|\bdusk|\btwilight|\bmuhurt"
        r"|\bmuhurat|\babhijit|\bchoghadiya|\bprevailing|\bprevails?\b|\b\d{1,2}[:.]\d{2}\b|\b\d{1,2}\s?(?:am|pm)\b"
        r"|\b\d+\s*(?:minutes?|seconds?)\b|\b(?!24\b)\d+\s+hours?\b|\b(?:one|two|three|four|five|six|seven|eight|nine|ten"
        r"|eleven|twelve|twenty|thirty|several|few|many|half)\s+(?:an\s+)?hours?\b|\ban hour\b|\bclock (?!time)"
        r"|(?<!about two )\bminutes?\b|\bseconds?\b|\bmoment|\bhrs?\b",
        ("aparahna", "in the afternoon", "at noon", "midday", "madhyahna", "forenoon", "pradosh", "the morning", "at dawn",
         "at dusk", "twilight", "a muhurat", "muhurta", "Abhijit", "Choghadiya", "prevailing", "Purnima prevailing", "at 18:49",
         "ends at 19.16", "at 7 pm", "6 am", "30 minutes", "5 seconds", "2 hours", "an hour", "three hours", "twenty hours",
         "half an hour", "a clock hour", "for a minute", "25 hours"),
    ),
    # the length of anything, a count of days, and the "closing" or "end" of a period (the page says "last tithi" only)
    "length": (
        r"\b(?:16|15|14|sixteen|fifteen|fourteen)[- ]days?\b|a day earlier|\bdays? (?:earlier|later|before|after)"
        r"|\ba day (?:earlier|later|before|after)|\b(?:three|ten|3|10|14|15|16) days?\b|\bweeks?\b|\bwhole fortnight"
        r"|\bfull fortnight|\bentire|\bclosing day|\bclos(?:e|es|ed|ing)\b|\bconclud|\bculminat|\blast day\b|\bfinal\b"
        r"|\bends the\b|\bmarks? the (?:end|close)\b|\bbegins the\b|\bopens the\b|\bfull day|\bwhole day|\ball day|\bday-?long"
        r"|\bthroughout|\bthrough the",
        ("16-day", "a 15-day period", "sixteen days", "fifteen days", "fourteen days", "a day earlier", "days before",
         "two days later", "ten days", "3 days", "14 days", "two weeks", "the whole fortnight", "a full fortnight",
         "the entire period", "a week", "its closing day", "it closes the fortnight", "it concludes", "it culminates",
         "the last day", "the final day", "it ends the fortnight", "it marks the end", "it begins the fortnight",
         "a full day", "all day", "day-long", "throughout", "through the night"),
    ),
    # verdicts, prescriptions, customs and what to do or avoid (every one 0 hits against this observance in knowledge/*.md)
    "verdicts": (
        r"\bmarriage|\bwedding|\bgriha|\bvehicle|\bpurchase|\bbuy|\bonion|\bgarlic|\bnon-?veg|\bvegetarian|\bauspicious"
        r"|\binauspicious|\brikta|\bnot considered|\bshubh(?!\s*bhagya)|\bavoid|\bforbidden|\btaboo|\bbest time|\bgood time"
        r"|\blucky|\bunlucky|\bfavou?rable|\bfavou?r\b|\bpermitted|\bprohibit|\bmust\b|\bshould\b|\bnew ventures|\bpropert"
        r"|\brecommend|\bprefer|\bobserve[ds]?\b|\bobserving\b|\bobservance|\bcustom|\btradition|\bpopular|\bmany keep"
        r"|\bbelieved|\bsaid to\b",
        ("marriage", "a wedding", "griha pravesh", "a vehicle", "a purchase", "buy gold", "onion", "garlic", "non-vegetarian",
         "vegetarian", "auspicious", "inauspicious", "Rikta", "not considered", "shubh", "avoid", "forbidden", "taboo",
         "best time", "good time", "lucky", "unlucky", "favourable", "favourable day", "permitted", "prohibited", "must",
         "should", "new ventures", "property", "recommended", "preferred", "observe", "observed", "the observance",
         "by custom", "tradition", "many keep", "believed", "is said to"),
    ),
    # reckoning claims the page must not make: a rule for Drik, a verdict on Drik, an "other test", a generalisation, the
    # "night one" and "snan-daan" and "opposite the Sun" of the registry copy. The sunrise rule is the page's own and may be said to
    # "give" a day (CI3, T1B) but nothing stronger.
    "rule_claims": (
        r"\bdrik(?: panchang)?\s+(?:uses|applies|follows|takes|counts|reckons|goes|chooses|is wrong|is right|is correct|errs"
        r"|differs because|rule is|prefers|picks|selects)\b|drik(?: panchang)?['’]s (?:rule|method|test|reckoning|error|mistake)"
        r"|\bthe rule is\b|\bthe rule says|sunrise rule (?:says|puts|places|assigns|selects|picks|makes|names|chooses|yields"
        r"|would give|is clear|decides|settles|shows|proves|confirms|is right|is wrong|is correct)|\bkshaya|\bvriddhi|\bviddha"
        r"|\bvyapini|\budaya|\bevery year|\beach year|\balways\b|\bannual|\busually\b|\bnormally\b|\bgenerally\b|\bin 2026\b"
        r"|\bin 2028\b|\bin every\b|\bcalendar follows|\bcalendar that uses|\banother test|\banother rule|\bdifferent rule"
        r"|\bother calendars?|\bfollow(?:s|ed)?\b|\bmore important|\bbelongs to (?:thursday|friday)"
        r"|\btherefore (?:thursday|friday)|\bincorrect|\bmistake|\berror\b|\bwrong\b|\bmore (?:correct|accurate|reliable)"
        r"|\bofficial|\bhence\b|\bthus\b|\bwhich is right|\bthe correct|\bthe night one|\bsnan-?daan|\bopposite the sun",
        ("Drik Panchang uses the sunrise rule", "Drik Panchang applies the sunrise rule", "Drik Panchang follows a rule",
         "Drik uses a rule", "Drik follows the udaya tithi", "Drik is wrong", "Drik Panchang is right", "Drik’s rule",
         "Drik Panchang’s method", "the rule is", "the rule says", "the sunrise rule says Friday", "the sunrise rule decides",
         "the sunrise rule is correct", "kshaya", "vriddhi", "viddha", "vyapini", "udaya tithi", "every year", "each year",
         "always", "annual", "usually", "normally", "generally", "in 2026", "in 2028", "the calendar follows",
         "a calendar that uses another test", "another rule", "other calendars", "follows", "more important",
         "belongs to Friday", "therefore Thursday", "a mistake", "an error", "wrong", "more accurate", "the official date",
         "hence Friday", "thus Thursday", "the correct day", "the night one", "snan-daan", "opposite the Sun"),
    ),
    # cities, regions, schools, weekdays and every month, year or ordinal but the page's own dates and "14th" (no other city
    # is named; "another city" is said without naming one); seasons
    "geography_dates": (
        r"\bkolkata|\bcalcutta|\bguwahati|\bmumbai|\bbombay|\bchennai|\bbengaluru|\bbangalore|\bhyderabad|\bpune\b|\bjaipur"
        r"|\blondon|\bnew york|\babroad|\bnepal|\bkerala|\bmaharashtr|\bgujarat|\bbengal|\bodisha|\bbihar|\bmathura|\bvrindavan"
        r"|\bvaranasi|\bbenares|\bkashi|\bharidwar|\bpushkar|\bnorth|\bsouth|\bwest(?:ern)?\b|\beast(?:ern)?\b|\bindia\b"
        r"|\bregion|\bsmarta|\bvaishnava|\bhindu|\bsects?\b|\bcommunit|\bschools?\b|\bjan(?:uary)?\b|\bfebruary|\bmarch\b"
        r"|\bapril|\bjune\b|\bjuly\b|\baugust|\bsept(?:ember)?\b|\bnov(?:ember)?\b|\bdec(?:ember)?\b|\bmay \d|\boct\b"
        r"|\b(?!14\b|15\b)\d{1,2}\s+october|\boctober\s+(?!2027\b)\d|\b(?!2027\b)20\d\d\b|\b\d{4}-\d{2}-\d{2}\b"
        r"|\b(?!14th\b)\d{1,2}(?:st|nd|rd|th)\b|\bautumn|\bwinter|\bspring|\bmonsoon|\bseason|\bharvest|\bchaitra|\bvasant"
        r"|\bmonday|\btuesday|\bwednesday|\bsaturday|\bsunday",
        ("Kolkata", "Calcutta", "Guwahati", "Mumbai", "Bombay", "Chennai", "Bengaluru", "Hyderabad", "Pune", "Jaipur", "London",
         "New York", "abroad", "Nepal", "Kerala", "Maharashtra", "Gujarat", "Bengal", "Mathura", "Vrindavan", "Varanasi",
         "Haridwar", "north India", "south India", "western India", "eastern India", "all over India", "a region", "Smarta",
         "Vaishnava", "Hindu", "a sect", "communities", "a school", "January", "February", "March", "April", "June", "July",
         "August", "September", "November", "December", "13 October", "16 October", "October 16", "2026", "2028",
         "2026-10-26", "the 15th", "autumn", "winter", "spring", "monsoon", "the season", "harvest", "Chaitra", "Wednesday",
         "Monday", "Saturday", "Sunday", "Tuesday"),
    ),
    # the other limbs, the nakshatra, the lords and the tithi indices: the page prints no nakshatra, yoga, karana, lord or index
    "limbs_lords_indices": (
        r"\bnakshatra|\byoga\b|\bkarana|\bvikram|\bsamvat|\badhik|\bintercalary|\bmalmas|\bkharmas|\bpanchak|\bgochar|\bdasha\b"
        r"|\bhora\b|\bchoghadiya|\brashi\b|\blords?\b|\bsaturn|\bshani\b|\bketu|\brahu|\bvenus|\bjupiter|\bmercury|\bindex\b"
        r"|\bindices\b|\b0-based|\bzero-based|\bruler|\bruled by|\bruling|\bashwini|\bashvini|\brevati|\bbharani|\buttara|\bpurva"
        r"|\bvishti|\bbhadra\b|\bshukla paksha|\bdhruva|\bvyaghata",
        ("nakshatra", "Yoga", "karana", "Vikram Samvat", "Adhik maas", "intercalary", "Malmas", "Kharmas", "Panchak", "Gochar",
         "Dasha", "Hora", "Choghadiya", "the rashi", "the lord", "lord of the tithi", "Saturn", "Shani", "Ketu", "Rahu",
         "Venus", "Jupiter", "index 14", "indices", "0-based", "zero-based", "ruler", "ruled by", "Ashwini nakshatra",
         "Revati", "Uttara Bhadrapada", "Bharani", "Vishti"),
    ),
}
SP_BAN = re.compile("|".join(f"(?:{rx})" for rx, _ in SP_CLASSES.values()), re.IGNORECASE)
# Words the page DOES print: not caught by any class, and each printed (page or registry entry).
_SURVIVORS = (
    "Sharad Purnima", "Ashwina Purnima", "Ashwina", "Shukla Purnima", "Shukla Chaturdashi", "Chaturdashi", "Purnima",
    "Drik Panchang", "New Delhi", "ephemeris", "sunrise", "sunset", "Thursday", "Friday", "fortnight", "waxing", "fifteenth",
    "14th", "12 degrees", "Moon", "Sun", "Full Moon", "tithi", "civil days", "Thursday evening", "Friday evening",
    "after Thursday’s sunset", "after Friday’s sunset", "a little over 24 hours", "within about two minutes",
    "classical table", "festivals page", "panchang", "Panchang", "Change city", "clock time", "14 October 2027",
    "15 October 2027", "suit any rite", "window for any rite", "sunrise reckoning", "sunrise rule", "the sunrise rule gives Friday",
    "which of the two days to keep", "does not choose between", "own computation", "which hours of any day", "who keeps it",
    "two days", "festival", "last tithi", "the fifteenth and last tithi", "14 or 15 October", "what is kept", "sunrise-rule",
    "does not say why", "a local panchang", "ending on Friday evening",
)
# Names the page must not carry in any form (lower-case substrings of the rendered page, the template's visible text and
# the registry entry). "night" is not here: "fortnight" is printed, and `\bnights?\b` in the first class carries it.
_NAMES_ABSENT = (
    "moonrise", "moonlight", "moonset", "nishita", "nishith", "midnight", "vigil", "jagaran", "jagran", "kheer", "lakshmi",
    "laxmi", "krishna", "gopi", "braj", "maharaas", "snan", "daan", "ayurved", "medicin", "respirat", "pitta", "kojagar",
    "navratri", "dussehra", "diwali", "karva", "karwa", "pratipada", "saturday", "wednesday", "autumn", "kaumudi", "anvadhan",
    "ishti", "chaturmas", "purnimanta", "amanta", "auspicious", "favourable", "shubh", "observance_window", "prevailing",
    "puja", "vrat", "pitru", "mahalaya", "kolkata", "guwahati", "mumbai", "2026", "2028", "sunrise-chaturdashi", "remed",
    "lord", "rahu", "saturn", "venus", "opposite the sun", "the night one", "snan-daan",
)


def _sp_iso(slug: str = "sharad-purnima", year: int = 2027) -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == slug).dates[year]


def _thu() -> date:
    return date.fromisoformat(_sp_iso())


def _fri() -> date:
    return _thu() + timedelta(days=1)


def _day(d: date) -> str:
    """'Thursday, 14 October 2027' from a date, with no zero-padded day."""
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


def _flat(html: str) -> str:
    """A rendered page as one line of visible text (scripts and styles out), for the DATA pins on /festivals and /panchang."""
    html = re.sub(r"<(script|style).*?</\1>", "", html, flags=re.S)
    return _html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)))


def _idx(t: datetime) -> int:
    """The 0-based tithi index at an instant (the site's own Moon-minus-Sun, Lahiri frame)."""
    from astro_ai import chart

    return chart._tithi_at(chart.julian_day_utc(t))[0]


def _name(t: datetime) -> str:
    from astro_ai import chart

    return chart._tithi_at(chart.julian_day_utc(t))[1]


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


def _sp_bounds() -> tuple[datetime, datetime]:
    """The 2027 Purnima (index 14), found from Friday's own New Delhi sunrise (the one sunrise inside it)."""
    return _bounds(_sun(_fri())[0], _PURNIMA)


def _sunrise_idx(day: date, where=_DELHI) -> int:
    return _idx(_sun(day, where)[0])


def _start_words(start: datetime) -> str:
    """The page's start words, DERIVED from the instant and that day's New Delhi sunset (the verdict is the inequalities,
    never the page text)."""
    d = start.date()
    sunrise, sunset = _sun(d)
    if start < sunrise:
        return f"the early hours of {start:%A}, before sunrise"
    if start <= sunset:
        return f"{start:%A} before sunset"
    if start < sunset + timedelta(hours=2):
        return f"{start:%A} evening, after {start:%A}’s sunset in New Delhi"
    return f"{start:%A} late evening, more than two hours after {start:%A}’s sunset in New Delhi"


def _end_words(start: datetime, end: datetime) -> str:
    """The page's end words, DERIVED from the instant and that day's own sunset."""
    sunrise, sunset = _sun(end.date())
    if end.date() == start.date():
        return f"later the same day, {end:%A}"
    if end < sunrise:
        return f"{end:%A} before sunrise"
    if end <= sunset:
        return f"{end:%A} before sunset"
    if end < sunset + timedelta(hours=2):
        return f"{end:%A} evening, after {end:%A}’s sunset"
    return f"{end:%A} late evening, more than two hours after {end:%A}’s sunset"


def _duration_words(start: datetime, end: datetime) -> str:
    hours = (end - start).total_seconds() / 3600
    if 24 < hours < 25:
        return "a little over 24 hours"
    if hours <= 24:
        return f"under {int(hours) + 1} hours"
    return f"over {int(hours)} hours"


def _gate():
    import importlib.util
    import sys

    spec = importlib.util.spec_from_file_location(
        "verify_learn_article_dates_sp", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_sp"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_sp_registry_row_the_weekdays_the_ephemeris_and_the_night_before_convention_in_every_year():
    from astro_ai import adhik_maas, chart
    from astro_ai.festival_registry import FESTIVALS

    assert chart._TITHI_NAMES[_CHATURDASHI] == "Chaturdashi" and chart._TITHI_NAMES[_PURNIMA] == "Purnima"
    row = next(f for f in FESTIVALS if f.slug == "sharad-purnima")
    assert _sp_iso() == "2027-10-14" and row.name_en == "Sharad Purnima (Kojagari)"
    assert row.dates == {2026: "2026-10-25", 2027: "2027-10-14", 2028: "2028-10-02"}
    assert row.rule == "Ashwina Purnima"
    assert json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["sharad-purnima"]["dates"]["2027"] == _sp_iso()
    thu, fri = _thu(), _fri()
    assert [d.strftime("%A") for d in (thu, fri)] == ["Thursday", "Friday"]
    assert (thu, fri) == (date(2027, 10, 14), date(2027, 10, 15))
    # The page's own words follow the registry date and weekdays, so a moved registry date turns this red.
    assert CI1.startswith(f"Drik Panchang (New Delhi) lists Sharad Purnima on {_day(thu)}, in Ashwina, Shukla Purnima")
    assert CI2.startswith(f"This site’s sunrise reckoning places the Purnima tithi on {_day(fri)}, in New Delhi")
    # The page says "Ashwina, Shukla Purnima": the registry rule names the same month and tithi.
    assert CI1.endswith("Ashwina, Shukla Purnima.") and row.rule.startswith("Ashwina Purnima")
    # No Adhik month in 2027: Ashwina is a nija month. DATA only.
    assert adhik_maas.intercalary_months(2027) == ()
    # THE FINDING (#2048), never printed as a claim about Drik: the registry's day is Drik's (Thursday) but THIS SITE's sunrise
    # rule puts the Purnima at Friday's sunrise. And it is SYSTEMATIC: in 2026 and 2028 the registry day is also the
    # sunrise-Chaturdashi day, one day before the sunrise-Purnima day (26 October 2026, 15 October 2027, 3 October 2028).
    assert (_sunrise_idx(thu), _sunrise_idx(fri)) == (_CHATURDASHI, _PURNIMA)
    for year in (2026, 2027, 2028):
        d = date.fromisoformat(row.dates[year])
        assert _sunrise_idx(d) == _CHATURDASHI and _sunrise_idx(d + timedelta(days=1)) == _PURNIMA, year
    # The same finding through the date gate's own resolver: the registry and the computed source differ in EVERY year.
    src = _gate().SOURCES[_KEY]
    assert [src.date_for(y) for y in (2026, 2027, 2028)] == [date(2026, 10, 26), date(2027, 10, 15), date(2028, 10, 3)]
    assert [src.date_for(y) == date.fromisoformat(row.dates[y]) for y in (2026, 2027, 2028)] == [False, False, False]
    assert [src.date_for(y) - date.fromisoformat(row.dates[y]) for y in (2026, 2027, 2028)] == [timedelta(days=1)] * 3
    # DATA FLAG 1 (the registry's own comment, an unsourced claim; Drik's rule for Thursday was NOT read): the comment says
    # "Purnima current from moonrise through nishita on all three dates", and the row's window is "moonrise to nishita".
    # Drik's day page for New Delhi prints moonrise 05:01 PM on Thursday and "Tithi Chaturdashi upto 06:49 PM": the Purnima
    # begins AFTER that moonrise, and this site's ephemeris agrees (the tithi at 17:01 is Chaturdashi). Never printed.
    assert row.observance_window == "moonrise to nishita"
    comment = re.sub(r"\s*#\s*", " ", (_ROOT / "src" / "astro_ai" / "festival_registry.py").read_text(encoding="utf-8"))
    assert "Purnima current from moonrise through nishita" in " ".join(comment.split())
    start, _end = _sp_bounds()
    assert _idx(_at(thu, 17, 1)) == _CHATURDASHI and _at(thu, 17, 1) < start
    assert _idx(_at(fri, 0, 0)) == _PURNIMA  # the Purnima IS running at midnight between the two days: data
    # DATA FLAG 2: the registry copy is wholly unsourced and none of it is on the page (pinned in the hygiene test).
    assert "moonlight" in row.note_en and "jagaran" in row.note_en and "ayurveda" in row.observance
    # Controls: the weekday and date checks are not vacuous.
    assert _day(thu + timedelta(days=-1)) == "Wednesday, 13 October 2027" and _day(thu) != _day(fri)
    assert _sunrise_idx(thu + timedelta(days=3)) != _PURNIMA and _sunrise_idx(thu - timedelta(days=1)) != _PURNIMA


def test_sp_the_sunrise_tithi_table_exactly_one_new_delhi_sunrise_falls_in_the_purnima_and_other_cities_agree():
    thu, fri = _thu(), _fri()
    # R2B: the tithi at each sunrise, by the site's own names (13 Chaturdashi, 14 Purnima), Shukla paksha.
    got = [(_sunrise_idx(d), _name(_sun(d)[0])) for d in (thu, fri)]
    assert got == [(13, "Chaturdashi"), (14, "Purnima")]
    assert R2B == (f"By that rule, in New Delhi the tithi at {thu:%A}’s sunrise is Shukla {got[0][1]}, the 14th tithi, and at "
                   f"{fri:%A}’s sunrise it is {got[1][1]}.")
    assert 0 <= _sunrise_idx(thu) <= 14 and 0 <= _sunrise_idx(fri) <= 14  # both in the Shukla half (index 0..14)
    # R2C and T1: of every New Delhi sunrise from Monday to Sunday exactly one has the Purnima running, Friday's.
    days = [thu + timedelta(days=k) for k in range(-3, 4)]
    start, end = _sp_bounds()
    inside = [d for d in days if start <= _sun(d)[0] <= end]
    assert inside == [fri] and [d for d in days if _sunrise_idx(d) == _PURNIMA] == [fri]
    assert _sun(thu)[0] < start < _sun(fri)[0] < end
    # The margins are WIDE on both sides: Thursday's sunrise is more than twelve hours before the start (12 h 29 m measured),
    # Friday's is more than twelve hours before the end (12 h 55 m measured), and Saturday's is more than ten hours after it.
    # That is why the page makes no "narrow margin" claim.
    sat = fri + timedelta(days=1)
    assert timedelta(hours=12) < start - _sun(thu)[0] < timedelta(hours=13)
    assert timedelta(hours=12) < end - _sun(fri)[0] < timedelta(hours=13)
    assert timedelta(hours=10) < _sun(sat)[0] - end < timedelta(hours=12)
    # T1: the Purnima starts on one civil date and ends on the next.
    assert start.date() == thu and end.date() == fri
    # The Chaturdashi is the tithi at Thursday's sunrise and ends the instant the Purnima starts: data, never printed.
    c_start, c_end = _bounds(start - timedelta(minutes=5), _CHATURDASHI)
    assert c_start < _sun(thu)[0] < c_end and abs((c_end - start).total_seconds()) <= 2
    # W1B's "computed here ... agree with them to within about two minutes": Drik's printed ends (Chaturdashi "upto 06:49 PM"
    # on Thursday, Purnima "upto 07:16 PM" on Friday; New Delhi day pages fetched 2026-12-22) are earlier than the site's
    # by under two minutes. DATA only: the page never prints either time.
    drik_c, drik_p = _at(thu, 18, 49), _at(fri, 19, 16)
    assert timedelta(0) < c_end - drik_c < timedelta(minutes=2)
    assert timedelta(0) < end - drik_p < timedelta(minutes=2)
    # The Purnima is still running at Friday's sunset and at Thursday's sunset is not yet begun: data, never printed.
    assert _idx(_sun(thu)[1]) == _CHATURDASHI and _idx(_sun(fri)[1]) == _PURNIMA and _idx(_sun(sat)[0]) == 15
    # The tithi after the Purnima (Krishna Pratipada, index 15) holds Saturday's sunrise and is never named on the page.
    assert _idx(end + timedelta(seconds=2)) == 15 and _idx(end - timedelta(seconds=2)) == _PURNIMA
    # CONTROL: other cities. Kolkata, Guwahati and Mumbai give the same Thursday 13 / Friday 14 (so "in New Delhi" is a
    # statement of what was computed, not a hedge that another city flips), every city has exactly one sunrise inside, and
    # every city's sunset is BEFORE the start and before the end (so "after Thursday's sunset" and "after Friday's sunset" hold).
    for where in (_KOLKATA, _GUWAHATI, _MUMBAI):
        assert (_sunrise_idx(thu, where), _sunrise_idx(fri, where)) == (_CHATURDASHI, _PURNIMA), where
        assert _sun(thu, where)[0] < start < _sun(fri, where)[0] < end, where
        assert _sun(thu, where)[1] < start and _sun(fri, where)[1] < end, where
        assert _sun(sat, where)[0] - end > timedelta(hours=8), where
    # ... and the two-hour bound is a New Delhi fact (Kolkata and Guwahati are further east), which is why the page prints no
    # hour count after either sunset and says "in New Delhi" once.
    assert end - _sun(fri, _KOLKATA)[1] > timedelta(hours=2) and end - _sun(fri, _GUWAHATI)[1] > timedelta(hours=2)
    assert end - _sun(fri, _MUMBAI)[1] < timedelta(hours=2)
    # ... and the control is not vacuous: New Delhi's own Thursday sunrise tithi is NOT the Purnima.
    assert _sunrise_idx(thu) != _PURNIMA and _sunrise_idx(sat) != _PURNIMA


def test_sp_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move():
    thu, fri = _thu(), _fri()
    start, end = _sp_bounds()
    # "on Thursday evening, after Thursday's sunset in New Delhi": on Thursday, after Thursday's sunset, less than two hours.
    assert start.date() == thu and _sun(thu)[1] < start < _sun(thu)[1] + timedelta(hours=2)
    assert _idx(start - timedelta(seconds=2)) == _CHATURDASHI and _idx(start + timedelta(seconds=2)) == _PURNIMA
    # "ending on Friday evening, after Friday's sunset": on Friday, after Friday's sunset, less than two hours.
    assert end.date() == fri and _sun(fri)[1] < end < _sun(fri)[1] + timedelta(hours=2)
    assert _idx(end - timedelta(seconds=2)) == _PURNIMA and _idx(end + timedelta(seconds=2)) != _PURNIMA
    # "a little over 24 hours": more than 24 and under 25.
    assert timedelta(hours=24) < end - start < timedelta(hours=25)
    # The words, derived from the numbers, are the words the page and the FAQ print.
    sw, ew, dw = _start_words(start), _end_words(start, end), _duration_words(start, end)
    assert (sw, ew, dw) == ("Thursday evening, after Thursday’s sunset in New Delhi", "Friday evening, after Friday’s sunset",
                            "a little over 24 hours")
    assert f"reads the Purnima as beginning on {sw}, and ending on {ew}, so it lasts {dw}." in W1
    a2 = _article().faqs[1]["a"].replace("'", "’")
    assert (f"reads the Purnima as beginning on {sw}, and ending on {ew}, so it lasts {dw} (computed here, not taken from "
            "Drik Panchang)") in a2
    # The same ephemeris, to the second (the ONE place exact instants are pinned): Thu 18:49:44 -> Fri 19:16:59 IST.
    assert abs((start - datetime(2027, 10, 14, 18, 49, 44, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 10, 15, 19, 16, 59, tzinfo=_IST)).total_seconds()) <= 2
    # Controls: the words are DERIVED from the instants, so moving an instant across a bound moves the words and the
    # inequalities above go red. A page that kept these words while the ephemeris moved would be caught.
    assert _start_words(start - timedelta(hours=1)) == "Thursday before sunset"
    assert _start_words(start + timedelta(hours=2)).startswith("Thursday late evening, more than two hours after")
    assert _start_words(start - timedelta(hours=13)) == "the early hours of Thursday, before sunrise"
    assert not (_sun(thu)[1] < start - timedelta(hours=1) < _sun(thu)[1] + timedelta(hours=2))
    assert not (_sun(thu)[1] < start + timedelta(hours=2) < _sun(thu)[1] + timedelta(hours=2))
    assert _end_words(start, end - timedelta(hours=2)) == "Friday before sunset"
    assert _end_words(start, end - timedelta(hours=14)) == "Friday before sunrise"
    assert _end_words(start, end + timedelta(hours=1)).startswith("Friday late evening, more than two hours after")
    assert _end_words(start, start + timedelta(hours=1)) == "later the same day, Thursday"
    assert not (_sun(fri)[1] < end - timedelta(hours=2) < _sun(fri)[1] + timedelta(hours=2))
    assert not (_sun(fri)[1] < end + timedelta(hours=1) < _sun(fri)[1] + timedelta(hours=2))
    assert _duration_words(start, end + timedelta(hours=1)) == "over 25 hours"
    assert _duration_words(start, end - timedelta(hours=1)) == "under 24 hours"
    assert not (timedelta(hours=24) < (end + timedelta(hours=1)) - start < timedelta(hours=25))
    assert not (timedelta(hours=24) < (end - timedelta(hours=1)) - start < timedelta(hours=25))


def test_sp_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    template = _visible_template_text()
    assert re.search(r'<article[^>]*speakable-body', html)
    for sentence in SENTENCES:
        assert text.count(sentence) == 1, sentence
        assert template.count(sentence) == 1, sentence
    assert template.count(TIP) == 1 and text.count(TIP) == 1
    # The paragraphs, exactly and in order: the page has these 11 <p> and no other, each the whole of its own text.
    assert _paragraphs(client) == PARAS
    assert len(PARAS) == 11
    headings = [_html.unescape(_squash(h)).strip()
                for h in re.findall(r"<h2[^>]*>(.*?)</h2>", _article_element(html), flags=re.S)]
    assert headings == HEADINGS
    assert not re.search(r"<h[13-6]", _article_element(html))
    labels = [_html.unescape(_squash(h)).strip()
              for h in re.findall(r'<div class="callout-label">(.*?)</div>', _article_element(html), flags=re.S)]
    assert labels == list(LABELS)
    # Order of the sentences along the page.
    order = [text.index(s) for s in (CI1, CI2, CI3, TIP, D2, R1, R2, W1, T1, N1, C1)]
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
    assert "Drik's OWN festival rule page was NOT read, so Drik's rule for placing Sharad Purnima on Thursday is NOT known" in src
    assert "this page claims none" in src
    assert "geoname-id" not in text and "frontend-engineer" not in text and "NOT read" not in text
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph, or a dropped one, is red.
    assert (N1 + " More.") not in _paragraphs(client) and N1 in _paragraphs(client)
    assert _paragraphs(client).count(CI3) == 1 and _paragraphs(client).count(D2) == 1 and _paragraphs(client).count(N1) == 1


def test_sp_the_page_states_each_date_on_its_own_line_with_one_source_and_the_phrase_is_unique():
    # The date gate attributes a date by its physical source line, so each of the two dated lines names ONE source, carries ONE
    # date, and no other line carries an October date. Written as raw lines of the template (comments removed).
    lines = [ln.strip() for ln in _template_nocomment().splitlines() if "October" in ln]
    assert len(lines) == 2, lines
    assert lines[0] == ("<p>Drik Panchang (New Delhi) lists Sharad Purnima on <strong>Thursday, 14 October 2027"
                        "</strong>, in Ashwina, Shukla Purnima.</p>")
    assert lines[1] == ("<p>This site&rsquo;s sunrise reckoning places the Purnima tithi on <strong>Friday, 15 October "
                        "2027</strong>, in New Delhi.</p>")
    for ln in lines:
        assert len(re.findall(r"\b\d{1,2} October 2027\b", ln)) == 1, ln
        assert len(re.findall(r"\b20\d\d\b", ln)) == 1, ln
    phrases = ("sharad purnima", _KEY)
    lowered = [_html.unescape(ln).lower().replace("’", "'") for ln in lines]
    assert [sum(p in ln for p in phrases) for ln in lowered] == [1, 1]
    assert "sharad purnima" in lowered[0] and _KEY not in lowered[0]
    assert _KEY in lowered[1] and "sharad purnima" not in lowered[1]
    # The other two sentences naming "Sharad Purnima" (D2, T1B) carry NO date on their lines, so the gate reads no third claim
    # from them; the weekday-only sentences (D2, R2B, W1, T1, T1B, C4, C5) carry no date at all.
    named = [ln for ln in _template_nocomment().splitlines() if "Sharad Purnima" in ln and "October" not in ln]
    assert len(named) == 2
    for ln in named:
        assert not re.search(r"\b20\d\d\b|\b\d{1,2} October\b", ln), ln
    # The key phrase is on exactly ONE page, so it can never silently attribute another page's sentence.
    gate = _gate()
    hits = [p.name for p in sorted(_TEMPLATES.glob("*.html"))
            if _KEY in re.sub(r"\s+", " ", gate.plain_text(p.read_text(encoding="utf-8"))).lower()]
    assert hits == [f"{SLUG}.html"], hits
    # The key phrase is printed once on the page, and "sunrise reckoning" nowhere else.
    visible = _visible_template_text().lower()
    assert visible.count(_KEY) == 1 and visible.count("sunrise reckoning") == 1
    # Control: a different page's date line does not carry the key.
    assert _KEY not in _html.unescape(_squash((_TEMPLATES / "mahalaya-amavasya-2027.html").read_text(encoding="utf-8"))).lower()


def test_sp_the_date_gate_reads_both_dates_from_their_own_source_and_the_controls_turn_it_red(tmp_path, monkeypatch):
    gate = _gate()
    claims, unclaimed, _n, _bare = gate.collect_claims()
    mine = sorted((c for c in claims if c.path.name == f"{SLUG}.html"), key=lambda c: c.day)
    assert len(mine) == 2 and not [u for u in unclaimed if u.path.name == f"{SLUG}.html"]
    thu, fri = mine
    assert thu.source.kind == "registry" and thu.day == date(2027, 10, 14) and thu.weekday == "Thursday"
    assert fri.source.kind == "computed" and fri.day == date(2027, 10, 15) and fri.weekday == "Friday"
    assert thu.source is not fri.source and "sharad purnima" in thu.text.lower() and _KEY in fri.text.lower().replace("’", "'")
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
    # (a) swap the dates between the two lines: the registry source then sees 15 October and the computed one 14 October.
    swapped = (real.replace("Thursday, 14 October", "@@").replace("Friday, 15 October", "Thursday, 14 October")
               .replace("@@", "Friday, 15 October"))
    assert swapped != real and len(gate.gate_1_source_agreement(run(swapped))) == 2
    # (b) the Friday line moved onto Thursday's date, naming the computed source: the computed source disagrees.
    wrong = real.replace("Friday, 15 October", "Thursday, 14 October")
    assert gate.gate_1_source_agreement(run(wrong))
    # (c) drop the phrase from the Friday line: the date is no longer attributed (Gate 3).
    old = "sunrise reckoning places the Purnima tithi"
    assert real.count(old) == 1
    assert gate.gate_3_strict_attribution(run(real.replace(old, "sunrise reckoning places the full moon")))
    # (d) drop the festival phrase from the Thursday line.
    old = "<p>Drik Panchang (New Delhi) lists Sharad Purnima on"
    assert real.count(old) == 1
    assert gate.gate_3_strict_attribution(run(real.replace(old, "<p>Drik Panchang (New Delhi) lists the day on")))
    # (e) the weekday of the Friday line moved to Saturday: Gate 2 sees the weekday disagree.
    assert gate.gate_2_weekday_agreement(run(real.replace("Friday, 15 October", "Saturday, 15 October")))
    # Control: the real page is clean again.
    assert gate.gate_3_strict_attribution(run(real)) == []


def test_sp_the_page_attributes_each_date_to_its_source_agrees_nothing_with_drik_and_claims_no_rule_for_drik(client):
    text = _text(client)
    visible, registry = _visible_template_text(), _registry_text()
    # The two dates, each with its own source, and the one-day difference stated without a verdict.
    for s in (CI1, CI2, CI3, D2, T1B, T1C, C4, C5):
        assert s in text, s
    assert text.count("Thursday, 14 October 2027") == 1 == text.count("Friday, 15 October 2027")
    assert text.count("sunrise reckoning") == 1 == CI2.count("sunrise reckoning")
    assert text.count("sunrise rule") == 3 == CI3.count("sunrise rule") + R2C.count("sunrise rule") + T1B.count("sunrise rule")
    assert text.count("running at sunrise") == 1 == R2.count("running at sunrise")
    # The page never says why Drik lists the Thursday, never calls Drik wrong or right, and never says Drik "uses"/"follows"
    # anything; "why" is on the page once, inside the sentence that declines to say.
    assert text.lower().count("why") == 1 == T1C.lower().count("why")
    assert text.lower().count("because") == 0 and visible.lower().count("because") == 0
    for body in (text, visible, registry):
        assert not re.search(SP_CLASSES["rule_claims"][0], body, re.IGNORECASE), body
        assert not re.search(r"drik[^.;]{0,40}\b(?:rule|reckon|chooses|counts|applies|uses|follows|wrong|right|correct|error)",
                             body, re.IGNORECASE), body
        assert not re.search(r"(?:thursday|drik)[^.]{0,60}\b(?:is|was) (?:the )?(?:purnima|correct|right|wrong)", body, re.IGNORECASE)
    # Drik's own claims are the Thursday date and the tithi it prints; and the pinned statement "Drik's Purnima is Thursday"
    # is never made (the page says Drik LISTS Sharad Purnima on Thursday and Ashwina Purnima on Friday).
    assert "Drik’s Purnima" not in text and "Drik's Purnima" not in registry and "Drik Panchang’s Purnima" not in text
    assert text.count("lists") == 5 == sum(s.count("lists") for s in (CI1, CI3, D2, T1B, T1C))
    # The sunrise rule is the page's own: said to GIVE a day (CI3, T1B) and to place the Purnima (R2C), never as Drik's. CI3 and
    # T1B are the only sentences naming both, and each names them as two separate facts joined by "and".
    both = [x for x in re.split(r"(?<=\.)\s+", text) if "Drik" in x and "sunrise rule" in x]
    assert both == [CI3, T1B]
    # The page says what Drik LISTS; never that the SITE follows a count or that Drik reckons by anything.
    assert "follows" not in text.lower() and "calendar follows" not in text
    assert "more important" not in text and "spiritual" not in text and "mundane" not in text
    # Controls: the check does catch a rule given, and does not catch what the page says.
    assert re.search(SP_CLASSES["rule_claims"][0], "so the sunrise rule says Friday", re.IGNORECASE)
    assert re.search(SP_CLASSES["rule_claims"][0], "Drik Panchang applies the sunrise rule", re.IGNORECASE)
    assert re.search(SP_CLASSES["rule_claims"][0], "a calendar that uses another test", re.IGNORECASE)
    assert re.search(SP_CLASSES["rule_claims"][0], "so Drik is wrong", re.IGNORECASE)
    assert re.search(SP_CLASSES["rule_claims"][0], "Drik is right", re.IGNORECASE)
    assert re.search(SP_CLASSES["rule_claims"][0], "Drik follows the night one", re.IGNORECASE)
    assert not re.search(SP_CLASSES["rule_claims"][0], " ".join((CI3, R2C, T1B, T1C, W1B, D2, C4, C5)), re.IGNORECASE)
    # The corpus lines the page rests on, as printed (1-based line numbers in the module docstring; 0-based here).
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "Look at the sunrise to determine a Tithi." in ref[2378] and "span 2 civil days" in ref[2379]
    assert "changes by exactly 12°" in ref[2111] and "tithis 1–15 are Shukla" in ref[2119] and ref[2120].startswith("16–30 Krishna")
    assert "Moon ahead of Sun by 0°–180°" in ref[2118] and "waxing" in ref[2118] and "waning" in ref[2119]
    # Rao Table 3: the Chaturdashi row is the 14th tithi in the Shukla column (the first), the Purnima row the 15th.
    assert ref[2126].startswith("| Shukla | Krishna | Name")
    assert ref[2141] == "| 14th | 29th | Chaturdasi | Venus |"
    assert ref[2142] == "| 15th | — | Paurnami / Paurnimasya / Poornima (Full Moon) | Saturn |"
    assert "lord" not in text.lower() and "Saturn" not in text and "Saturn" not in registry and "Venus" not in text
    assert ref[2145].startswith("**Naming convention**") and "paksha first" in ref[2145]
    assert "A tithi can exceed 24 hours" in ref[2387]
    # R1: "the fifteenth and last tithi ... labels it the Full Moon" is Table 3's 15th row; R2B: "the 14th tithi" is the
    # Chaturdashi row, Shukla column.
    assert R1.startswith("Purnima is the fifteenth and last tithi of the waxing, Shukla, fortnight")
    assert "the 14th tithi" in R2B and "Full Moon" in R1


def test_sp_only_14_and_15_october_2027_and_these_digits_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        # One month name on the page, October, only ever after 14 or 15.
        assert set(_MONTHS.findall(body)) == {"October"}, where
        assert set(re.findall(r"\b(\d{1,2}) October\b", body)) <= {"14", "15"}, where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        assert not re.search(r"\d:\d\d|\b\d{1,2}\.\d{2}\b", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(minutes?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body.replace("14th", "")), where
        assert set(re.findall(r"\b(\d+) hours?\b", body)) <= {"24"}, where
        for other in ("13 October", "16 October", "17 October", "26 October", "25 October", "3 October", "2 October",
                      "Monday", "Tuesday", "Wednesday", "Saturday", "Sunday"):
            assert other not in body, (where, other)
    # The digits: the two dates and the year, "12 degrees", "24 hours", "the 14th tithi"; nothing else.
    assert set(re.findall(r"\d+", text)) == {"14", "15", "2027", "12", "24"}
    assert set(re.findall(r"\d+", template)) == {"14", "15", "2027", "12", "24"}
    assert set(re.findall(r"\d+", registry)) == {"14", "15", "2027", "24"}
    # Each date is on the page once in the callout and nowhere else; "October" appears exactly twice on the page.
    assert text.count("14 October") == 1 == template.count("14 October")
    assert text.count("15 October") == 1 == template.count("15 October")
    assert text.count("October") == 2 and template.count("October") == 2
    assert text.count("14 October 2027") == 1 and text.count("15 October 2027") == 1
    # "2027": the two dated lines and the closing callout's "carries 2027 only".
    assert text.count("2027") == 3 == template.count("2027")
    assert text.count("12 degrees") == 1 and text.count("24 hours") == 1 and text.count("14th") == 1
    # The weekdays: Thursday and Friday only, never Saturday (the day after Friday is not named at all).
    assert {d for d in _WEEKDAYS if d in text} == {"Thursday", "Friday"}
    assert {d for d in _WEEKDAYS if d in template} == {"Thursday", "Friday"}
    assert {d for d in _WEEKDAYS if d in registry} == {"Thursday", "Friday"}
    for body in (text, template):
        for day in ("Thursday", "Friday"):
            assert body.count(day) == sum(s.count(day) for s in _PIECES), day
    assert re.findall(r"(Thursday|Friday), \d+ \w+ \d{4}", text) == ["Thursday", "Friday"]
    # Thursday and Friday are dated ONLY in the two callout lines: no other sentence puts a number next to a weekday.
    stripped = text.replace(CI1, "").replace(CI2, "")
    assert not re.search(r"(Thursday|Friday)[^.;]{0,25}\d", stripped.replace("Thursday’s", "Thursday").replace("Friday’s", "Friday"))
    assert not re.search(r"\b(?:Thursday|Friday), \d", stripped)
    # Controls: the patterns catch what they forbid.
    assert set(re.findall(r"\d+", "14 October 2027 and 13 October")) == {"14", "2027", "13"}
    assert re.findall(r"\b(\d{1,2}) October\b", "13 October") == ["13"]
    assert _MONTHS.search("in March") and _MONTHS.search("14 October") and not _MONTHS.search("may differ")
    assert re.search(r"\d:\d\d", "at 18:49") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 7 pm", re.IGNORECASE)
    assert re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "the 15th") and not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "fifteenth")


def test_sp_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    # Computed from the pinned sentences, then pinned as literals so a miscount of either shows.
    expected = {"Sharad Purnima": 3, "Ashwina Purnima": 1, "Purnima": 14, "Ashwina": 2, "Chaturdashi": 2, "Shukla": 3,
                "Thursday": 8, "Friday": 10, "New Delhi": 7, "Drik Panchang": 8, "sunrise": 10, "sunset": 3, "tithi": 9,
                "festivals page": 2, "Panchang": 10, "panchang": 1, "classical": 1, "14th": 1, "rite": 1, "clock time": 1,
                "fortnight": 1, "sunrise rule": 3, "sunrise reckoning": 1, "evening": 2, "Full Moon": 1, "civil days": 2,
                "two days": 4}
    for word, n in expected.items():
        assert sum(s.count(word) for s in _PIECES) == n, word
        assert text.count(word) == n, word
        assert template.count(word) == n, word
    # "Sharad Purnima" is the page's NAME: in CI1, D2 and T1B; the registry entry carries it in the title, the summary, the SEO
    # fields and the FAQs, and nowhere is "Sharad" bare or "Kojagari" printed.
    assert text.count("Sharad Purnima") == 3 == CI1.count("Sharad Purnima") + D2.count("Sharad Purnima") + T1B.count("Sharad Purnima")
    assert "Sharad Purnima" in registry and not re.search(r"Sharad(?! Purnima)", text + " " + registry)
    assert "Kojagari" not in text and "Kojagari" not in registry
    # Ashwina is the month the page uses (twice, in CI1 and T1B); no other month name is printed.
    assert text.count("Ashwina") == 2 == CI1.count("Ashwina") + T1B.count("Ashwina")
    assert "Ashwina" in registry
    # Chaturdashi is named in R2B and W1B only, with no date, link or detail; the tithi after the Purnima is never named.
    assert text.count("Chaturdashi") == 2 == R2B.count("Chaturdashi") + W1B.count("Chaturdashi")
    assert "<a" not in re.search(r"<p>A tithi belongs.*?</p>", _template_nocomment(), flags=re.S).group(0)
    # "classical" is in R1 only (Table 3's "the classical table labels it the Full Moon"), and the page never says the site
    # follows a classical rule.
    assert text.count("classical") == 1 == R1.count("classical") and "classical rule" not in text
    # "evening" is Thursday's and Friday's only (the start and the end), and "sunset" is the one anchor for each.
    assert text.count("evening") == 2 == W1.count("evening") and text.count("sunset") == 3 == TIP.count("sunset") + W1.count("sunset")
    # A stray extra mention fails the count rather than hiding.
    assert (text + " Sharad Purnima").count("Sharad Purnima") == 4 != 3
    # No other month name, no school, no deity, no sibling festival (the related slugs carry them).
    for word in ("Kartika", "Bhadrapada", "Chaitra", "Margashirsha", "Adhik", "adhika", "nija", "smarta", "vaishnava", "sect",
                 "Vishnu", "Shiva", "Lakshmi", "Krishna", "Ganesh", "Navratri", "Dussehra", "Diwali", "Mahalaya", "Pitru",
                 "Karwa", "Karva", "Braj", "Kojagara", "Kojagari", "Kaumudi"):
        assert word not in text and word not in registry and word not in template, word


def test_sp_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        for cls, (rx, _positives) in SP_CLASSES.items():
            found = re.search(rx, body, re.IGNORECASE)
            assert not found, (where, cls, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
        found = SP_BAN.search(body)
        assert not found, (where, found.group(0))
        low = body.lower()
        for name in _NAMES_ABSENT:
            assert name not in low, (where, name)
        # Only October, and only 14 and 15: the other months are caught by the months pattern too.
        assert not _MONTHS.search(body.replace("October", "")), where
    # The audit comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    src = _template_source()
    for word in ("moonrise", "nishita", "kheer", "Lakshmi", "Maharaas", "Kojagara", "Navratri", "Anvadhan", "Karwa"):
        assert word in src and word not in rendered, word
    # Positive controls: every class catches every word it exists for.
    for cls, (rx, positives) in SP_CLASSES.items():
        assert len(positives) >= 15, cls
        for written in positives:
            assert re.search(rx, written, re.IGNORECASE), (cls, written)
            assert SP_BAN.search(written), (cls, written)
    # Survivor controls: the words the page DOES print trip no class, and each is printed on the page or the entry.
    whole = rendered + " " + registry
    for survivor in _SURVIVORS:
        assert not SP_BAN.search(survivor), survivor
        assert survivor.lower() in whole.lower(), survivor
    for sentence in SENTENCES + (TIP,) + LABELS + tuple(HEADINGS):
        assert not SP_BAN.search(sentence), sentence
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "ravine", "festival", "Moon", "Thursday", "Friday", "Chaturdashi", "Purnima", "civil days",
                 "ephemeris", "the sunrise rule gives Friday", "Thursday evening", "a little over 24 hours", "14th",
                 "Sharad Purnima 2027", "fifteenth", "message", "writer", "flourishing", "dependent", "the Full Moon",
                 "Shukla", "waxing", "fortnight", "within about two minutes", "a time that differs by city",
                 "a local panchang", "suit any rite", "Ashwina Purnima"):
        assert not SP_BAN.search(safe), safe
    # "crowd source" and "Sharad Purnima" are the deliberate hazard probes: bare "Sharad" is banned, "Sharad Purnima" is not.
    assert not SP_BAN.search("crowd source") and SP_BAN.search("Sharad") and not SP_BAN.search("Sharad Purnima")
    assert SP_BAN.search("a rite") and not SP_BAN.search("suit any rite") and SP_BAN.search("these rites suit it")
    # The sentences that look closest to the banned shapes are not caught, and the shapes themselves are.
    for s in (CI3, R2C, T1B, T1C, W1, W1B, C2):
        assert not SP_BAN.search(s), s
    assert SP_BAN.search("Drik Panchang applies the sunrise rule") and SP_BAN.search("a calendar that uses another test")
    assert SP_BAN.search("at midnight") and SP_BAN.search("the kheer is set out") and SP_BAN.search("the Kojagari vigil")
    assert not SP_BAN.search("ending on Friday evening, after Friday’s sunset") and SP_BAN.search("ending on Friday night")
    assert not SP_BAN.search("a little over 24 hours") and SP_BAN.search("a little over 25 hours") and SP_BAN.search("two hours")
    assert not SP_BAN.search("within about two minutes") and SP_BAN.search("within about 2 minutes") and SP_BAN.search("a few minutes")
    # A constructed bad page: each of these, appended to a good sentence, is caught.
    for bad in ("Kheer is left in the moonlight.", "The Kojagari vigil is kept for Lakshmi.", "It is the night one.",
                "Krishna and the gopis dance the Maharaas in Braj.", "The rays are medicinal; ayurveda uses them.",
                "Navratri ends and Dussehra follows.", "Diwali is eighteen days later.", "Karwa Chauth is four days on.",
                "Avoid a wedding; it is not auspicious.", "Drik Panchang uses the moonrise rule.", "It is kept on 16 October.",
                "In Kolkata it is the same.", "Drik is wrong.", "It begins at 18:49 IST.", "Saturday is the day after.",
                "Pratipada follows it.", "Rahu rules the tithi.", "The tithi has the index 14.", "It falls in the autumn.",
                "Sharad is the season.", "Lakshmi is worshipped at moonrise.", "It is the opposite of snan-daan.",
                "Kaumudi Purnima is its name.", "Anvadhan and Ishti are done.", "Chaturmasa ends with it.",
                "It is purnimanta, and amanta differs."):
        assert SP_BAN.search(CI3 + " " + bad), bad


def test_sp_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert 3 <= len(a.faqs) <= 4
    assert a.title == "Sharad Purnima 2027: Two Dates and How They Are Reckoned"
    assert a.seo_title == "Sharad Purnima 2027: 14 or 15 October"
    assert a.seo_title.startswith("Sharad Purnima 2027")
    assert a.seo_description == ("Sharad Purnima 2027: Drik Panchang lists Thursday, 14 October; the sunrise rule in New Delhi "
                                 "gives Friday, 15 October. Why the two days differ.")
    assert a.summary == ("Drik Panchang (New Delhi) lists Sharad Purnima on Thursday, 14 October 2027; this site's sunrise "
                         "reckoning places the Purnima tithi on Friday, 15 October 2027, in New Delhi. This page states both "
                         "dates and how the sunrise rule is applied, with no clock time and no window for any rite.")
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    # The related cards are the registry's own, each a page that exists, and NOT Navratri, NOT a Lakshmi or puja page (a
    # sibling the page never names would imply a claim the page does not make). Karva Chauth 2027 (#2048 slice 29) is the one
    # sibling added after this page shipped, as a related card only: this page's own text and template still never name it,
    # and the older karva-chauth-2026 page (unsourced rite copy) is never a related card of this one.
    assert a.related == ("mahalaya-amavasya-2027", "dussehra-2027", "diwali-2027", "karva-chauth-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert not [s for s in a.related if s == "karva-chauth-2026" or s.startswith("navratri") or "lakshmi" in s or "puja" in s]
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # Appended after Mahalaya Amavasya 2027 (the registry order the festivals card depends on); Karva Chauth 2027 was appended
    # after it, so this page is the SECOND-TO-LAST article. The stem "sharad-purnima" is nothing else's prefix.
    assert [x.slug for x in ARTICLES if x.slug.startswith("sharad")] == [SLUG]
    # Chhath Puja 2027 (slice 34) is now the LAST article: any "last", "second-to-last" or "before those" in the comment above
    # predates it, and the pins below are the authority.
    assert ARTICLES[-1].slug == "chhath-puja-2027"  # slice 34; every pin below shifted by one again
    assert ARTICLES[-2].slug == "bhai-dooj-2027"  # slice 33; every pin below shifted by one again
    assert ARTICLES[-3].slug == "govardhan-puja-2027"  # slice 32; every pin below shifted by one again
    assert ARTICLES[-4].slug == "narak-chaturdashi-2027"  # slice 31; every pin below shifted by one again
    assert ARTICLES[-5].slug == "dhanteras-2027"  # slice 30; the pins below shifted by one
    assert ARTICLES[-7] is a and ARTICLES[-6].slug == "karva-chauth-2027" and ARTICLES[-8].slug == "mahalaya-amavasya-2027"
    assert ARTICLES[-9].slug == "pitru-paksha-2027" and ARTICLES[-10].slug == "anant-chaturdashi-2027"
    assert ARTICLES[-11].slug == "rishi-panchami-2027"
    assert len(ARTICLES) == 115
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence.
    row = next(f for f in FESTIVALS if f.slug == "sharad-purnima")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    # The row has 14 fragments (four fields split on . ; and the dash); a row that shrank would lower this floor on purpose.
    assert n_sentences >= 14
    for word in ("kheer", "moonlight", "moonrise", "nishita", "jagaran", "jagran", "lakshmi", "braj", "maharaas", "gopis", "krishna",
                 "ayurveda", "medicinal", "respiratory", "pitta", "snan", "kojagari", "kojagara", "vigil", "prasad", "bhajan",
                 "dice", "silver", "open sky", "the night one"):
        assert not re.search(rf"\b{word}", page), word
    # The registry's observance_window and rule are data here, never printed or repeated.
    assert row.observance_window == "moonrise to nishita" and row.rule == "Ashwina Purnima"
    assert "observance_window" not in page and "moonrise to nishita" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert not getattr(a, "llm_summary", "")
    # Controls: a copied registry sentence would be caught by the comparison above.
    first = " ".join(re.split(r"(?<=[.;—।])\s+", row.significance)[0].lower().split())
    assert first and first in (first + " " + page)


def test_sp_faqs_state_both_dates_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them(client):
    from astro_ai.learn_registry import ARTICLES

    a = _article()
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert q1["q"] == "When is Sharad Purnima in 2027?"
    assert q2["q"] == "Why does Sharad Purnima 2027 fall on two days?"
    assert q3["q"] == "What does this page not give?"
    # 1: both dates, each with its own source, and the one-day difference stated without choosing: CI1, CI2 and CI3.
    assert q1["a"] == (CI1 + " " + CI2 + " " + CI3).replace("’", "'")
    assert q1["a"].startswith(f"Drik Panchang (New Delhi) lists Sharad Purnima on {_day(_thu())}, in Ashwina, Shukla Purnima.")
    assert f"places the Purnima tithi on {_day(_fri())}, in New Delhi." in q1["a"]
    # 2: the rule, the sunrise tithis, the window words, the two sources, and no rule claimed for Drik.
    start, end = _sp_bounds()
    sw, ew, dw = _start_words(start), _end_words(start, end), _duration_words(start, end)
    assert q2["a"] == " ".join((R2, R2B, W1[:-1] + " (computed here, not taken from Drik Panchang).", T1B, T1C)).replace("’", "'")
    assert (f"reads the Purnima as beginning on {sw}, and ending on {ew}, so it lasts {dw} (computed here, not taken from Drik "
            "Panchang).").replace("’", "'") in q2["a"]
    assert q2["a"].startswith("A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days.")
    assert q2["a"].endswith("This page does not say why Drik Panchang lists these on two days and does not choose between the two days.")
    assert "rule Drik" not in q2["a"] and "Drik Panchang applies" not in q2["a"] and "because" not in q2["a"]
    # 3: what the page does not give, in its own words (the page's closing callout, condensed).
    assert q3["a"] == " ".join((C1, C2, "This site has no sourced statement of any of these.", C4,
                                "The sunrise-rule placement on Friday, and the start and end of the Purnima, are this site’s own "
                                "computation.")).replace("’", "'")
    for f in a.faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        for other in ("2026", "2028", "13 October", "16 October", "Wednesday", "Saturday", "Tuesday"):
            assert other not in both, other
        assert not SP_BAN.search(both.replace("'", "’")), (f["q"], SP_BAN.search(both.replace("'", "’")).group(0))
        assert set(re.findall(r"\d+", both)) <= {"2027", "14", "15", "24"}, f["q"]
    # `because` appears nowhere in the entry: the page's own "no sourced statement" clause is two sentences here.
    assert sum((f["q"] + " " + f["a"]).lower().count("because") for f in a.faqs) == 0
    # Textually distinct from every other article's FAQ answers, and from each other.
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not ({f["a"] for f in a.faqs} & others)
    assert len({f["a"] for f in a.faqs}) == len(a.faqs)
    # Controls: the distinctness test would catch a copied answer (Mahalaya's FAQ 3 is the nearest neighbour).
    ma = next(x for x in ARTICLES if x.slug == "mahalaya-amavasya-2027")
    assert ma.faqs[2]["a"] not in {f["a"] for f in a.faqs}
    assert ({ma.faqs[2]["a"]} & others) and not ({ma.faqs[2]["a"]} & {f["a"] for f in a.faqs})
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


def test_sp_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Sharad Purnima 2027" in r.text
    # Control: the patch is live (a patched storage call raises), so a page that called it would have failed.
    with pytest.raises(AssertionError):
        storage.get("x")
    with pytest.raises(AssertionError):
        llm.generate_reading()


def test_sp_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 0
    # The links are the festivals page twice (D2, the closing callout) and the Panchang twice (the tip, the city sentence).
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 2
    assert 'href="/learn/' not in _template_nocomment()
    low = html.lower()
    for word in ("mahalaya", "dussehra", "diwali", "navratri", "karva", "karwa", "lakshmi", "kheer", "pitru", "dosh", "vivah",
                 "muhurat", "remed", "saturn", "jupiter", "manglik", "griha", "wedding", "gochar", "hartalika", "onam"):
        assert word not in low, word


def test_sp_mahalaya_links_here_and_the_edge_reaches_the_sitemap_index_the_card_and_the_strip(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for, next_with_articles
    from astro_ai.learn_registry import get_article
    from astro_ai.routes import festivals as festivals_route

    ma = get_article("mahalaya-amavasya-2027")
    assert SLUG in ma.related and ma.related[-1] == SLUG
    assert ma.related == ("pitru-paksha-2027", "anant-chaturdashi-2027", "rishi-panchami-2027", SLUG)
    # The inbound edge is a related card on Mahalaya's page: a crawlable link, once, with no edit to its template.
    host = client.get("/learn/mahalaya-amavasya-2027/")
    assert host.status_code == 200 and host.text.count(f'href="/learn/{SLUG}/"') == 1
    ma_src = (_TEMPLATES / "mahalaya-amavasya-2027.html").read_text(encoding="utf-8")
    assert f'href="/learn/{SLUG}/"' not in ma_src and ma_src.startswith("{# lastmod: 2026-12-22 #}")
    # Mahalaya's page still carries neither name (its own claims test pins the bans; this keeps the edge from leaking in).
    host_text = _html.unescape(_squash(_article_element(host.text))).lower()
    ma_body = re.sub(r"\{#.*?#\}", "", ma_src, flags=re.S).lower()  # the audit comment names Sharad to record the ban
    for word in ("sharad", "kojagar", "kheer", "moonrise"):
        assert word not in ma_body and word not in host_text, word
    # This page links to Mahalaya, Dussehra, Diwali and Karva Chauth 2027 as related cards, once each (the Karva Chauth 2027
    # edge is #2048 slice 29), and not to Navratri or to the older karva-chauth-2026 page.
    page = _page(client)
    for slug in ("mahalaya-amavasya-2027", "dussehra-2027", "diwali-2027", "karva-chauth-2027"):
        assert page.count(f'href="/learn/{slug}/"') == 1, slug
    assert 'href="/learn/navratri-2027/"' not in page and "karva-chauth-2026" not in page
    assert page.count("/learn/karva-chauth") == 1
    # The inbound edge is a related card only: this page's template source carries no href to the new page and, outside its
    # audit comment, never names it.
    own_src = (_TEMPLATES / f"{SLUG}.html").read_text(encoding="utf-8")
    assert 'href="/learn/karva-chauth-2027/"' not in own_src and "karva-chauth-2027" not in own_src
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text
    # Controls: no other 2027 festival page was edited to link here, and the pitru-dosh pages do not link here.
    for other in ("diwali-2027", "dussehra-2027", "navratri-2027", "onam-2027", "pongal-2027", "krishna-janmashtami-2027",
                  "hartalika-teej-2027", "rishi-panchami-2027", "anant-chaturdashi-2027", "pitru-paksha-2027",
                  "mahalaya-amavasya-2027", "pitru-dosh", "pitru-dosh-remedies", "vivah-muhurat-2027"):
        assert f'href="/learn/{SLUG}/"' not in (_TEMPLATES / f"{other}.html").read_text(encoding="utf-8"), other
    # The festivals card: `learn_article_for` matches by slug prefix, so this page is Sharad Purnima's, and the Mahalaya and
    # Dussehra rows still find their own pages (different festivals).
    row = next(f for f in FESTIVALS if f.slug == "sharad-purnima")
    assert learn_article_for(row).slug == SLUG
    for fest, slug in (("mahalaya-amavasya", "mahalaya-amavasya-2027"), ("dussehra", "dussehra-2027")):
        assert learn_article_for(next(f for f in FESTIVALS if f.slug == fest)).slug == slug
    # /festivals cuts its cards to six months ahead, so the card for 14 October 2027 is on the page from April 2027: `today`
    # is pinned, so the test does not depend on the date it runs. MEASURED (2026-12-22, today pinned to 2027-05-15): the card
    # shows the REGISTRY's day, "14 October 2027 · Thursday", and the page's own lunar calendar marks the Purnima on the
    # 15th (the sunrise-rule day) right after the festival: DATA, so a change to either is a red test, not a silent one.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 5, 15))
    r = client.get("/festivals")
    assert r.status_code == 200 and f"/learn/{SLUG}/" in r.text and "2027-10-14" in r.text
    flat = _flat(r.text)
    assert "14 Sharad Purnima (Kojagari) 15 Purnima 16" in flat
    assert re.search(r"Sharad Purnima \(Kojagari\) .{0,80}?14 October 2027 · Thursday", flat)
    assert "Read the full guide: Sharad Purnima 2027: Two Dates and How They Are Reckoned" in flat
    # DATA FLAG 2, as shipped today: the card carries the registry's unsourced observance copy, ayurveda claim included.
    assert "ayurveda uses the practice for respiratory and pitta complaints" in flat
    # The homepage "Coming up" strip uses the same helper. MEASURED (2026-12-22): from 1 August 2027 the order is (date,
    # priority, slug); Dussehra (2027-10-09) is the TWELFTH, this page (2027-10-14, the registry's day) the THIRTEENTH and
    # Karva Chauth's page (2027-10-18; karva-chauth-2026 before #2123 made the lookup
    # year-aware) the FOURTEENTH. The twelve-slug strip is therefore UNCHANGED by this page.
    strip12 = [art.slug for _d, _f, art in next_with_articles(date(2027, 8, 1), 12)]
    assert strip12[-1] == "dussehra-2027" and SLUG not in strip12
    strip13 = [(str(d), art.slug) for d, _f, art in next_with_articles(date(2027, 8, 1), 13)]
    assert [s for _d, s in strip13] == strip12 + [SLUG] and strip13[-1] == ("2027-10-14", SLUG)
    strip14 = [(str(d), art.slug) for d, _f, art in next_with_articles(date(2027, 8, 1), 14)]
    assert strip14 == strip13 + [("2027-10-18", "karva-chauth-2027")]
    # A SHADOW, recorded and pinned (#1764): `learn_article_for` matches by slug prefix only, so once 2027's Purnima has passed
    # the card carries the 2028 date (2 October 2028) and still links THIS page, which carries 2027 only. A change to the
    # shadow is a red test, not a silent one.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 4, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2028-10-02" in r.text and "2027-10-14" not in r.text
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert f"/learn/{SLUG}/" not in r.text and row.dates[2028] == "2028-10-02"
    assert re.search(r"Sharad Purnima \(Kojagari\) .{0,80}?2 October 2028 · Monday", _flat(r.text))
    # Control: the page itself prints neither of the other years' dates.
    body = _text(client)
    assert "2026" not in body and "2028" not in body and "2 October" not in body and "25 October" not in body


def test_sp_the_panchang_pages_show_thursday_as_chaturdashi_and_friday_as_purnima_and_the_registry_copy_as_it_ships(client):
    # DATA (measured 2026-12-22, New Delhi): the festival box of /panchang/2027-10-14 carries the registry's unsourced note_en
    # while the same page's tithi, read at sunrise, is Shukla Chaturdashi; /panchang/2027-10-15 is Shukla Purnima at sunrise and
    # carries no Sharad Purnima box. The new page, reached from the /festivals card, states exactly that and chooses neither.
    thu = _flat(client.get("/panchang/2027-10-14?city=New Delhi").text)
    fri = _flat(client.get("/panchang/2027-10-15?city=New Delhi").text)
    assert "Shukla Chaturdashi at sunrise" in thu and "Shukla Purnima at sunrise" in fri
    assert "Sharad Purnima (Kojagari)" in thu and "Sharad Purnima" not in fri
    assert "by custom kheer is left in the moonlight" in thu and "kheer" not in fri
    # The same registry note_en ships to the emails and the rashifal prompt through FESTIVALS_BY_DATE (festivals.py); DATA.
    from astro_ai import festivals

    entries = festivals.FESTIVALS_BY_DATE[2027]["2027-10-14"]
    assert [e["slug"] for e in entries if e["slug"] == "sharad-purnima"] == ["sharad-purnima"]
    assert "2027-10-15" not in festivals.FESTIVALS_BY_DATE[2027] or not [
        e for e in festivals.FESTIVALS_BY_DATE[2027]["2027-10-15"] if e["slug"] == "sharad-purnima"]
    # Controls: the page the new article describes is neither of these two pages' copy.
    text = _text(client)
    assert "kheer" not in text and "moonlight" not in text and "Kojagari" not in text


def test_sp_the_hero_is_two_gold_ticks_and_one_dark_bar_lying_across_only_the_second(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert 'id="title-sp27"' in svg and 'id="desc-sp27"' in svg and 'aria-labelledby="title-sp27 desc-sp27"' in svg
    assert "Sharad Purnima 2027" in svg and "Mahalaya" not in svg and "Pitru" not in svg
    assert "Navratri" not in svg and "Dussehra" not in svg and "Diwali" not in svg and "Kojagari" not in svg
    assert "<text" not in svg and "<image" not in svg and "<circle" not in svg and "<ellipse" not in svg
    # The header comment says what the picture is NOT.
    header = re.search(r"<!--(.*?)-->", svg, flags=re.S).group(1)
    assert "states no date, time or verdict" in " ".join(header.split())
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("flame", "lamp", "diya", "pot", "face", "figure", "sage", "star", "bow", "arrow", "deity", "text", "image",
                 "circle", "moon", "sun", "leaf", "grain", "wave", "thread", "knot", "idol", "kheer", "bowl", "night", "disc"):
        assert not re.search(rf"\b{word}\b", visible), word
    # Palette: only the three brand colours.
    colours = {c.upper() for c in re.findall(r"#[0-9a-fA-F]{6}\b", visible)}
    assert colours == {"#C8A44D", "#140F1C", "#FAF6EF"}, colours
    # Geometry, derived rather than typed: TWO gold vertical ticks (two sunrises) and one dark bar that begins BETWEEN them and
    # ends after the second (a span that holds exactly one sunrise, Friday's, with margin on both sides).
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


def test_sp_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # The page asserts no rule of its own for the festival because knowledge/*.md has none: a zero for the TERMS, not the
    # concept, and data/ was absent, so this is against the 11 knowledge/*.md files only. When a source lands this turns
    # red and the page's claim that it gives the Thursday as Drik's is to be revisited, not edited around.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\bsharad", r"\bkojagar", r"\bashwina\b", r"\bmoonrise", r"\bnishit", r"\bjagar", r"\bkheer", r"\bmaharaas",
                 r"\bgopi", r"\bbraj\b", r"\bkaumudi", r"\bishti\b", r"\banvadhan", r"\bchaturmasa",
                 r"\bnavratri", r"\bdussehra", r"\bdiwali", r"\bmahalaya", r"\bkarwa", r"\bkarva"):
        assert not re.search(term, whole), term
    # "Purnima" has corpus lines (Table 3's Full Moon row, Poornima, Paurnami), so the page's R1 is sourced there; the page
    # claims no rite, no vigil, no kheer and no moonlight, which the corpus has no word for.
    assert re.search(r"\bpurnima\b", whole) and re.search(r"\bpoornima\b", whole) and re.search(r"\bpaurnami\b", whole)
    # Table 3 (the Chaturdashi and Purnima rows), the sunrise rule and the 12 degree definition are in the corpus.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    assert "| 14th | 29th | Chaturdasi | Venus |" in ref
    assert "| 15th | — | Paurnami / Paurnimasya / Poornima (Full Moon) | Saturn |" in ref
    assert "Look at the sunrise to determine a Tithi." in ref and "a Tithi may span 2 civil days" in ref
    assert "paksha first, then tithi name" in ref and "tithis 1–15 are Shukla and\n16–30 Krishna" in ref
    assert "A tithi can exceed 24 hours" in ref and "changes by exactly 12°" in ref
    # Controls: the scan does find terms that ARE there.
    assert any("tithi" in t for t in texts) and any("amanta" in t for t in texts) and any("purnima" in t for t in texts)
    assert re.search(r"\bpitru dosh\b", whole) and re.search(r"\bpitris\b", whole)
