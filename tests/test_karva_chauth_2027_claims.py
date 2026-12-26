"""#2048 (slice 29): /learn/karva-chauth-2027/ states TWO dates for Karva Chauth 2027 and does not choose between them:
Monday, 18 October 2027 (Drik Panchang, New Delhi; the registry's `karva-chauth` row, "Kartika Krishna Chaturthi") and
Tuesday, 19 October 2027 (THIS SITE's sunrise reckoning at New Delhi), how the sunrise rule is applied, the two month
names Drik prints for the day (Kartika, and Ashwina in the amanta reckoning, both attributed to Drik), and nothing else.

Like the Sharad Purnima slice, the registry and the site's own rule DISAGREE in 2027: Krishna Tritiya (0-based `chart._tithi_at`
index 17) is running at Monday's New Delhi sunrise and Krishna Chaturthi (index 18) at Tuesday's, with exactly ONE sunrise
inside it (the Chaturthi runs Monday 17:52:06 to Tuesday 16:42:45 IST, 22 h 50 m). Unlike Sharad Purnima this is NOT a
systematic offset: in 2026 (Thursday 29 October) and 2028 (Saturday 7 October) the sunrise-Chaturthi day IS the registry
day, so the page claims no pattern and carries 2027 only. Kolkata, Guwahati and Mumbai give the same 17 / 18.

The window is printed in WORDS only ("Monday evening, just after Monday's sunset in New Delhi" and "Tuesday afternoon, about an
hour before Tuesday's sunset", "a little under 23 hours") and this file pins the words as inequalities against the ephemeris
(the start is 2 m 57 s after Monday's sunset, the end 1 h 5 m before Tuesday's), with Drik's printed ends as DATA, never
printed: Tritiya "upto 05:51 PM" Monday and Chaturthi "upto 04:42 PM" Tuesday, fetched 2026-12-23 from Drik's New Delhi
pages; the site's instants are 1 m 6 s and 45 s later, so "within about two minutes" holds.

The date gate reads each date on its own physical line: the Drik line carries "Karva Chauth" (the registry source), the
other carries "sunrise reckoning places the Chaturthi" (a ComputedSource in scripts/verify_learn_article_dates.py). The tests
pin both, with controls that swap the dates and drop the phrase and must turn the gate red.

Corpus (src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition L2108-2112; Krishna 16-30, waning L2119-2121;
Table 3 rows "3rd | 18th | Tritiya" L2131 and "4th | 19th | Chaturthi / Chaviti / Chauth" L2132 (the lord is never printed);
paksha-first naming L2146-2147; the sunrise rule and "a Tithi may span 2 civil days" L2379-2381; a tithi can exceed 24 hours
L2388; amanta and suklanta L2408-2411 (the page's one corpus-backed fork). Karva, Karwa, Karak, moonrise, Ashwin(a), sargi,
Veeravati, nirjala, arghya, sieve, Sankashti and Ahoi have 0 word-bounded hits in knowledge/*.md (data/ was absent: against
knowledge/*.md only), and "Kartika" is on ONE line (three mentions): vedic_reference.md L3111, a Raman month list for marriage and
house-building, never for this day. So "Karva Chauth", "Kartika", "Ashwina" and "purnimanta" are labels attributed to Drik Panchang and to
this site's festival list, never asserted as classical, and the page claims no rite, no fast, no moon sighting.

DATA FLAGS, pinned and never printed: (1) the registry row's own copy (note_en, note_hi, significance, observance) is wholly
unsourced (a fast for a husband's long life, sargi, katha, the clay pot, a sieve, arghya): note_en ships to /panchang, the
emails and the rashifal prompt, significance and observance to /festivals, none of it to this page (pinned absent sentence by
sentence); the older karva-chauth-2026 page carries the same kind of copy and a 2026 moonrise time: a #2087-style follow-up
is recommended, not done here. (2) The /festivals card and the homepage strip link the 2026-keyed page, not this one (the
SHADOW, pinned below; same as Diwali, tests/test_diwali_2027_claims.py). (3) the registry row's window is "moonrise" and
Drik's own page prints moonrise 07:35 PM Monday and 08:29 PM Tuesday: DATA, never printed here. The ban list below is class
by class, each class with positive controls and each word the page DOES print with a survivor control.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "karva-chauth-2027"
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
_TRITIYA, _CHATURTHI = 17, 18  # 0-based `chart._tithi_at` index; the names are asserted below
_KEY = "sunrise reckoning places the chaturthi"

# The page's sentences, verbatim (typographic apostrophes, as the page renders them; inline tags removed).
LABELS = ("In short", "Sunrise in YOUR city", "What this page does not give")
HEADINGS = ["The date, and where it comes from", "How the day is reckoned", "Purnimanta and amanta are two reckonings"]
CI1 = "Drik Panchang (New Delhi) lists Karva Chauth on Monday, 18 October 2027, in Kartika, Krishna Chaturthi."
CI2 = "This site’s sunrise reckoning places the Chaturthi tithi on Tuesday, 19 October 2027, in New Delhi."
CI3 = "The two sources name different days, and the sunrise rule gives Tuesday; this page does not choose between them."
TIP = ("A tithi starts and ends at a clock time, and sunrise moves a little from city to city. Open the Panchang and use "
       "its Change city box to see sunrise and sunset for your city and any date you choose.")
D2 = ("This site’s festivals page lists the Monday as Karva Chauth, as Drik Panchang does; Drik Panchang spells the name "
      "Karwa Chauth.")
R1 = "Chaturthi is the fourth tithi of a fortnight."
R1B = ("In the waning, Krishna, fortnight it is the 19th of the lunar month’s 30 tithis, and the classical table gives it as "
       "Chaturthi, Chaviti or Chauth.")
R1C = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly 12 "
       "degrees.")
R2 = "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
R2B = ("By that rule, in New Delhi the tithi at Monday’s sunrise is Krishna Tritiya, the third tithi of the waning fortnight, "
       "and at Tuesday’s sunrise it is Krishna Chaturthi.")
R2C = "So by the sunrise rule, the Chaturthi tithi falls on Tuesday in New Delhi."
W1 = ("This site’s ephemeris reads the Chaturthi as beginning on Monday evening, just after Monday’s sunset in New Delhi, and "
      "ending on Tuesday afternoon, about an hour before Tuesday’s sunset, so it lasts a little under 23 hours.")
W1B = ("These times are computed here, not taken from Drik Panchang; the times Drik Panchang prints for the end of the "
       "Tritiya and of the Chaturthi agree with them to within about two minutes.")
T1 = "The Chaturthi spans two civil days, Monday and Tuesday."
T1B = "Drik Panchang lists Karva Chauth on the Monday, and the sunrise rule gives Tuesday."
T1C = "This page does not say why Drik Panchang lists Monday and does not choose between the two days."
M1 = "A lunar month can be reckoned in two ways."
M1B = ("In the amanta reckoning a month begins just after the New Moon; in the other, which the classical text calls suklanta "
       "and Drik Panchang calls purnimanta, a month ends with the Shukla fortnight, at the Full Moon.")
M1C = ("Drik Panchang names the month of this day Kartika, and says that the amanta reckoning, followed in Gujarat, "
       "Maharashtra and southern India, calls the same month Ashwina, and that the day is the same in every state.")
M1D = "These are Drik Panchang’s names, not a classical statement, and this page does not say which reckoning to follow."
N1 = "This page reads New Delhi only; for another city, use the Panchang."
C1 = "It does not describe what is kept on this day, who keeps it, or how it relates to any other day."
C2 = "It does not say which hours of any day suit any rite, and it does not say which of the two days to keep."
C3 = ("This site has no sourced statement of any of these, and a time that differs by city is better read from a local "
      "panchang than from a general page.")
C4 = "The Monday date is Drik Panchang’s for New Delhi."
C5 = ("The sunrise-rule placement on Tuesday, and the start and end of the Chaturthi, are this site’s own computation, and "
      "the page carries 2027 only.")
C6 = "For the other dates this site tracks, see the festivals page."
CLOSE = " ".join((C1, C2, C3, C4, C5, C6))
# The paragraphs of the <article>, in order: nothing else is a <p>. Each is the WHOLE text of its own paragraph.
PARAS = [CI1, CI2, CI3, TIP, D2, " ".join((R1, R1B, R1C)), " ".join((R2, R2B, R2C)), " ".join((W1, W1B)),
         " ".join((T1, T1B, T1C)), " ".join((M1, M1B, M1C, M1D)), N1, CLOSE]
SENTENCES = (CI1, CI2, CI3, D2, R1, R1B, R1C, R2, R2B, R2C, W1, W1B, T1, T1B, T1C, M1, M1B, M1C, M1D, N1, C1, C2, C3, C4, C5,
             C6)
_PIECES = SENTENCES + (TIP,) + LABELS + tuple(HEADINGS)

_MONTHS = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# The ban list, class by class. Written fresh for this page; never loosened. Each class: (regex, positive controls it
# must catch). Words the page DOES print are in _SURVIVORS and must trip none of them. "Karva Chauth" and "Karwa Chauth" are
# the page's NAME (Drik's spelling once), so bare "karva" and "karwa" are caught only when not followed by " chauth".
KC_CLASSES = {
    # the moon's sighting and the sky: the page prints "Moon", "New Moon" and "Full Moon" only (all 0 hits for the rest)
    "moon_sky": (
        r"\bmoonrise|\bmoonlight|\bmoonset|\bmoonbeam|\bmoon-?lit|\bmoon-?sight|\bmoon sighting|\bsight(?:ed|ing)? the moon"
        r"|\bmoon(?: is)? (?:seen|viewed|rises)|\bviewed through|\bnights?\b|\bovernight|\btonight|\bmidnight|\bvigil"
        r"|\bja+gara?n|\bja+gran|\bchandra|\bchand\b|\bstars?\b|\bsky\b|\bhorizon|\bvisible|\bsight\b|\bseen\b",
        ("moonrise", "moonlight", "moonset", "moonbeams", "a moonlit sky", "moon-sighting", "moon sighting", "sighted the moon",
         "sighting the moon", "the moon is seen", "the moon rises", "the moon is viewed", "viewed through", "the night",
         "tonight", "overnight", "midnight", "a vigil", "jagran", "Chandra", "chand", "the stars", "the sky", "the horizon",
         "visible", "in sight", "is seen"),
    ),
    # rites, offerings, bathing, giving and worship: "rite" is printed in "suit any rite" (the page and FAQ 3) and "window for
    # any rite" (the entry's summary) only, so the two `(?<!...)` keep exactly those
    "ritual": (
        r"(?<!suit any )(?<!window for any )\brites?\b|\britual|\bpuja\b|\bpooja|\bpujan|\bvrat\b|\bvrata\b|\bvratas\b"
        r"|\bfast(?:s|ed|ing)?\b|\bworship|\bprayer|\bpray\b|\bmantra|\bceremon|\bsnan|\bsnaan|\bdaan|\bdan\b|\bcharity"
        r"|\bdonat|\bgift|\blamps?\b|\bdiya|\boffer|\bbath|\bganga|\bpilgrim|\bpuran|\bkatha|\bkahani|\bstor(?:y|ies)\b"
        r"|\bsacred|\bholy|\bdevotee|\bdevotion|\bhoma|\bhavan|\baarti|\bbhog|\bnaivedya|\bprasad|\barghya|\barghy|\bargh\b"
        r"|\bsargi|\bsarghi|\bnirjal|\bbreak(?:s|ing)? the|\bkeeps? a\b|\bunder the vow|\bvow",
        ("the rite", "rites", "a rite is kept", "ritual", "puja", "Pooja", "vrat", "vrata", "a fast", "fasting", "worship",
         "a prayer", "a mantra", "a ceremony", "snan", "snaan", "daan", "charity", "a donation", "a gift", "lamps", "a diya",
         "an offering", "a bath", "Ganga", "a pilgrimage", "a sacred", "devotees", "aarti", "a story", "the Puranas",
         "the katha", "the kahani", "arghya", "sargi", "nirjala", "breaking the fast", "a vow", "prasad"),
    ),
    # the people and the things of the observance copy (all 0 hits in knowledge/*.md): husband, wife, women, long life, the
    # pot, the sieve, food and water
    "people_and_things": (
        r"\bhusbands?\b|\bwife\b|\bwives\b|\bmarried\b|\bwomen\b|\bwoman\b|\bspouse|\bsuhag|\bsuhaag|\bpati\b|\bmother"
        r"|\bin-law|\bchildren|\bsons?\b|\bdaughter|\blong life|\blongevity|\bdirghayu|\bsieve|\bchhalni|\bchalni|\bthali"
        r"|\bhenna|\bmehendi|\bmehndi|\bbangle|\bsolah|\bshringar|\bclay\b|\bpot\b|\bpots\b|\bkarak|\bwater\b|\bsip\b|\bdrink"
        r"|\bfood\b|\beat(?:s|ing)?\b|\bsweets?\b|\bface\b|\bcircle|\bcustomary|\bsilver|\bgold\b",
        ("husband", "husbands", "a wife", "wives", "married women", "women", "a woman", "spouse", "suhag", "Suhaag", "pati",
         "mother-in-law", "in-laws", "children", "sons", "a daughter", "long life", "longevity", "dirghayu", "a sieve",
         "chhalni", "a thali", "henna", "mehendi", "bangles", "solah shringar", "the clay pot", "a pot", "Karak Chaturthi",
         "water", "a sip", "drink", "food", "eating", "sweets", "the face", "the circle", "the customary", "silver", "gold"),
    ),
    # the deities and the named rites that share the day or the tithi (all 0 hits in knowledge/*.md)
    "deities_and_named_rites": (
        r"\bshiv|\bparvati|\bgauri|\bganesh|\bganapati|\bkartikeya|\bkarthikeya|\bsankashti|\bsankata|\bsankat\b|\bahoi"
        r"|\bbhalachandra|\bvakratunda|\blakshmi|\blaxmi|\bdurga|\bvishnu|\bkrishna(?!\s+(?:chaturthi|tritiya)\b|, fortnight)"
        r"|\bdeit|\bgoddess|\bgod\b|\bgods\b|\blord\b|\bmata\b|\bmaa\b|\bsavitri|\bsatyavan|\bveeravati|\bveravati|\bkaravaka"
        r"|\bkarwa(?! chauth\b)|\bkarva(?! chauth\b)|\bkarak\w*",
        ("Shiva", "Parvati", "Gauri", "Ganesha", "Ganapati", "Kartikeya", "Karthikeya", "Sankashti Chaturthi", "Sankata",
         "Ahoi Ashtami", "Bhalachandra", "Vakratunda", "Lakshmi", "Laxmi", "Durga", "Vishnu", "Krishna", "Lord Krishna",
         "the deity", "the goddess", "a god", "the gods", "Mata", "Maa", "Savitri", "Satyavan", "Veeravati", "Karak Chaturthi",
         "Karva", "Karwa", "the karva", "the karwa"),
    ),
    # sibling festivals, other months, season words, the Diwali count and the old moonrise "rule" of the registry row;
    # "Kartika", "Ashwina", "amanta", "suklanta" and "purnimanta" are the page's own (Drik's month names, the corpus fork)
    "named_periods": (
        r"\bnavratri|\bnavaratri|\bdussehra|\bdasara|\bvijayadashami|\bdiwali|\bdeepavali|\bdhanteras|\bdhantrayodashi"
        r"|\bnarak\b|\bnaraka|\bgovardhan|\bbhai dooj|\bpratipada|\bpratipat|\bpitru|\bmahalaya|\bamavasya|\bpurnima\b|\bsharad|\bsarad"
        r"|\bkojagar|\bkartik\b|\bashwin\b|\bashvin|\bbhadrapada|\bmargashirsha|\bchaturmas|\bishti|\banvadhan|\bkaumudi"
        r"|\bguru purnima|\bbuddha|\bekadashi|\bsankranti|\bjanmashtami|\bonam\b|\bhartalika|\brishi panchami|\banant"
        r"|\bchhath|\bvalmiki|\btithis to\b|\bdays? (?:to|until|before|after) diwali",
        ("Navratri", "Navaratri", "Dussehra", "Dasara", "Vijayadashami", "Diwali", "Deepavali", "Dhanteras", "Dhantrayodashi",
         "Narak Chaturdashi", "Govardhan Puja", "Bhai Dooj", "Pratipada", "Pratipat", "Pitru Paksha", "Mahalaya", "Amavasya",
         "Purnima", "Sharad Purnima", "Sharad", "Kojagari", "Kartik", "Ashwin", "Ashvin", "Bhadrapada", "Margashirsha",
         "Chaturmasa", "Ishti", "Anvadhan", "Kaumudi", "Guru Purnima", "Buddha Purnima", "Ekadashi", "Sankranti",
         "Janmashtami", "Onam", "Hartalika Teej", "Rishi Panchami", "Anant Chaturdashi", "Chhath"),
    ),
    # the clock, the morning and the muhurat; digits for any hour; the one "afternoon", "an hour", "23 hours" and "about two
    # minutes" the page prints. `(?<!...)` and `(?!23\b)` keep exactly those.
    "time_of_day": (
        r"(?<!Tuesday )\bafternoon|\bnoon\b|\bmidday|\bmadhyahn|\baparahn|\bforenoon|\bpradosh|\bmorning|\bdawn|\bdusk"
        r"|\btwilight|\bmuhurt|\bmuhurat|\babhijit|\bchoghadiya|\bprevailing|\bprevails?\b|\b\d{1,2}[:.]\d{2}\b"
        r"|\b\d{1,2}\s?(?:am|pm)\b|\b\d+\s*(?:minutes?|seconds?)\b|\b(?!23\b)\d+\s+hours?\b"
        r"|\b(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|several|few|many|half)"
        r"\s+(?:an\s+)?hours?\b|(?<!about )\ban hour\b|\bclock (?!time)|(?<!about two )\bminutes?\b|\bseconds?\b|\bmoment"
        r"|\bhrs?\b|\bbefore dawn|\bafter dark|\bduring the day|\bby day\b|\bthrough the day",
        ("in the afternoon", "at noon", "midday", "madhyahna", "forenoon", "pradosh", "the morning", "at dawn", "at dusk",
         "twilight", "a muhurat", "muhurta", "Abhijit", "Choghadiya", "prevailing", "Chaturthi prevailing", "at 17:52",
         "ends at 16.42", "at 5 pm", "6 am", "30 minutes", "5 seconds", "2 hours", "an hour", "three hours", "twenty hours",
         "half an hour", "a clock hour", "for a minute", "25 hours", "before dawn", "after dark", "during the day",
         "through the day"),
    ),
    # the length of anything, a count of days, and the "closing" or "end" of a period
    "length": (
        r"\b(?:four|4|eleven|11|ten|10|three|3)[- ]days?\b|a day earlier|\bdays? (?:earlier|later|before|after)"
        r"|\ba day (?:earlier|later|before|after)|\b(?:three|ten|3|10|11|14|15|16) days?\b|\bweeks?\b|\bwhole fortnight"
        r"|\bfull fortnight|\bentire|\bclosing day|\bclos(?:e|es|ed|ing)\b|\bconclud|\bculminat|\blast day\b|\bfinal\b"
        r"|\bends the\b|\bmarks? the (?:end|close)\b|\bbegins the\b|\bopens the\b|\bfull day|\bwhole day|\ball day|\bday-?long"
        r"|\bthroughout|\bthrough the|\bdays? after the full moon|\bfour days",
        ("four days", "4 days", "eleven days", "a day earlier", "days before", "two days later", "ten days", "3 days",
         "14 days", "two weeks", "the whole fortnight", "a full fortnight", "the entire period", "a week", "its closing day",
         "it closes the fortnight", "it concludes", "it culminates", "the last day", "the final day", "it ends the fortnight",
         "it marks the end", "it begins the fortnight", "a full day", "all day", "day-long", "throughout", "through the night",
         "four days after the full moon"),
    ),
    # verdicts, prescriptions, customs and what to do or avoid (every one 0 hits against this observance in knowledge/*.md)
    "verdicts": (
        r"\bmarriage|\bwedding|\bgriha|\bvehicle|\bpurchase|\bbuy|\bonion|\bgarlic|\bnon-?veg|\bvegetarian|\bauspicious"
        r"|\binauspicious|\brikta|\bnot considered|\bshubh(?!\s*bhagya)|\bavoid|\bforbidden|\btaboo|\bbest time|\bgood time"
        r"|\blucky|\bunlucky|\bfavou?rable|\bfavou?r\b|\bpermitted|\bprohibit|\bmust\b|\bshould\b|\bnew ventures|\bpropert"
        r"|\brecommend|\bprefer|\bobserve[ds]?\b|\bobserving\b|\bobservance|\bcustom|\btradition|\bpopular|\bmany keep"
        r"|\bbelieved|\bsaid to\b|\bstrict|\bpunjab|\bwestern up\b|\bcommonly|\bwidely|\bbest known|\bwell known",
        ("marriage", "a wedding", "griha pravesh", "a vehicle", "a purchase", "buy gold", "onion", "garlic", "non-vegetarian",
         "vegetarian", "auspicious", "inauspicious", "Rikta", "not considered", "shubh", "avoid", "forbidden", "taboo",
         "best time", "good time", "lucky", "unlucky", "favourable", "favourable day", "permitted", "prohibited", "must",
         "should", "new ventures", "property", "recommended", "preferred", "observe", "observed", "the observance",
         "by custom", "tradition", "many keep", "believed", "is said to", "strict observers", "Punjabi", "western UP"),
    ),
    # reckoning claims the page must not make: a rule for Drik, a verdict on Drik, an "other test", a generalisation, the
    # moonrise "rule" of the registry row. The sunrise rule is the page's own and may be said to "give" a day (CI3, T1B)
    # but nothing stronger. "followed in Gujarat..." and "which reckoning to follow" and "in every state" are the page's own.
    "rule_claims": (
        r"\bdrik(?: panchang)?\s+(?:uses|applies|follows|takes|counts|reckons|goes|chooses|is wrong|is right|is correct|errs"
        r"|differs because|rule is|prefers|picks|selects|sets)\b|drik(?: panchang)?['’]s (?:rule|method|test|reckoning|error"
        r"|mistake)|\bthe rule is\b|\bthe rule says|sunrise rule (?:says|puts|places|assigns|selects|picks|makes|names"
        r"|chooses|yields|would give|is clear|decides|settles|shows|proves|confirms|is right|is wrong|is correct)|\bkshaya"
        r"|\bvriddhi|\bviddha|\bvyapini|\budaya|\bevery year|\beach year|\balways\b|\bannual|\busually\b|\bnormally\b"
        r"|\bgenerally\b|\bin 2026\b|\bin 2028\b|\bin every(?! state)|\bcalendar follows|\bcalendar that uses|\banother test"
        r"|\banother rule|\bdifferent rule|\bother calendars?|\bfollows\b|\bfollowed\b(?! in Gujarat)|(?<!reckoning to )\bfollow\b"
        r"|\bmore important|\bbelongs to (?:monday|tuesday)|\btherefore (?:monday|tuesday)|\bincorrect|\bmistake|\berror\b"
        r"|\bwrong\b|\bmore (?:correct|accurate|reliable)|\bofficial|\bhence\b|\bthus\b|\bwhich is right|\bthe correct"
        r"|\bsets the date|\bis set by|\bdate is set|\brather than sunrise|\bbecause\b",
        ("Drik Panchang uses the sunrise rule", "Drik Panchang applies the sunrise rule", "Drik Panchang follows a rule",
         "Drik uses a rule", "Drik sets the day by moonrise", "Drik is wrong", "Drik Panchang is right", "Drik’s rule",
         "Drik Panchang’s method", "the rule is", "the rule says", "the sunrise rule says Tuesday", "the sunrise rule decides",
         "the sunrise rule is correct", "kshaya", "vriddhi", "viddha", "vyapini", "udaya tithi", "every year", "each year",
         "always", "annual", "usually", "normally", "generally", "in 2026", "in 2028", "in every year", "the calendar follows",
         "a calendar that uses another test", "another rule", "other calendars", "it follows", "followed by", "follow the moon",
         "more important", "belongs to Tuesday", "therefore Monday", "a mistake", "an error", "wrong", "more accurate",
         "the official date", "hence Tuesday", "thus Monday", "the correct day", "the date is set by moonrise",
         "rather than sunrise", "because Drik uses moonrise"),
    ),
    # cities, regions, schools, weekdays and every month, year or ordinal but the page's own dates and "19th". "Gujarat",
    # "Maharashtra" and "southern India" are printed once (Drik's amanta sentence) and kept out of the ban by lookahead.
    "geography_dates": (
        r"\bkolkata|\bcalcutta|\bguwahati|\bmumbai|\bbombay|\bchennai|\bbengaluru|\bbangalore|\bhyderabad|\bpune\b|\bjaipur"
        r"|\blondon|\bnew york|\babroad|\bnepal|\bkerala|\bbengal|\bodisha|\bbihar|\bmathura|\bvrindavan|\bvaranasi|\bbenares"
        r"|\bkashi|\bharidwar|\bpushkar|\bpunjab|\bharyana|\brajasthan|\buttar pradesh|\bhimachal|\bnorth|\beast(?:ern)?\b"
        r"|\bwest(?:ern)?\b|\bsouth(?!ern India\b)|\bindia\b(?<!southern India)|\bregion|\bsmarta|\bvaishnava|\bhindu|\bsects?\b"
        r"|\bcommunit|\bschools?\b|\bjan(?:uary)?\b|\bfebruary|\bmarch\b|\bapril|\bjune\b|\bjuly\b|\baugust|\bsept(?:ember)?\b"
        r"|\bnov(?:ember)?\b|\bdec(?:ember)?\b|\bmay \d|\boct\b|\b(?!18\b|19\b)\d{1,2}\s+october|\boctober\s+(?!2027\b)\d"
        r"|\b(?!2027\b)20\d\d\b|\b\d{4}-\d{2}-\d{2}\b|\b(?!19th\b)\d{1,2}(?:st|nd|rd|th)\b|\bautumn|\bwinter|\bspring"
        r"|\bmonsoon|\bseason|\bharvest|\bchaitra|\bvasant|\bwednesday|\bthursday|\bfriday|\bsaturday|\bsunday",
        ("Kolkata", "Calcutta", "Guwahati", "Mumbai", "Bombay", "Chennai", "Bengaluru", "Hyderabad", "Pune", "Jaipur", "London",
         "New York", "abroad", "Nepal", "Kerala", "Bengal", "Mathura", "Vrindavan", "Varanasi", "Haridwar", "Punjab",
         "Haryana", "Rajasthan", "Uttar Pradesh", "north India", "eastern India", "western India", "all over India", "India",
         "a region", "Smarta", "Vaishnava", "Hindu", "a sect", "communities", "a school", "south India", "January", "February",
         "March", "April", "June", "July", "August", "September", "November", "December", "17 October", "20 October",
         "October 20", "2026", "2028", "2026-10-29", "the 18th", "autumn", "winter", "spring", "monsoon", "the season",
         "harvest", "Chaitra", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"),
    ),
    # the other limbs, the nakshatra, the lords and the tithi indices: the page prints no nakshatra, yoga, karana, lord or index
    "limbs_lords_indices": (
        r"\bnakshatra|\byoga\b|\bkarana|\bvikram|\bsamvat|\badhik|\bintercalary|\bmalmas|\bkharmas|\bpanchak|\bgochar|\bdasha\b"
        r"|\bhora\b|\bchoghadiya|\brashi\b|\blords?\b|\bsaturn|\bshani\b|\bketu|\brahu|\bvenus|\bjupiter|\bmercury|\bmars\b"
        r"|\bindex\b|\bindices\b|\b0-based|\bzero-based|\bruler|\bruled by|\bruling|\bashwini|\bashvini|\brevati|\bbharani"
        r"|\buttara|\bpurva|\bvishti|\bbhadra\b|\bpaksha\b|\bdhruva|\bvyaghata",
        ("nakshatra", "Yoga", "karana", "Vikram Samvat", "Adhik maas", "intercalary", "Malmas", "Kharmas", "Panchak", "Gochar",
         "Dasha", "Hora", "Choghadiya", "the rashi", "the lord", "lord of the tithi", "Saturn", "Shani", "Ketu", "Rahu", "Venus",
         "Jupiter", "Mercury", "Mars", "index 18", "indices", "0-based", "zero-based", "ruler", "ruled by", "Ashwini nakshatra",
         "Revati", "Uttara Bhadrapada", "Bharani", "Vishti", "Krishna paksha"),
    ),
}
KC_BAN = re.compile("|".join(f"(?:{rx})" for rx, _ in KC_CLASSES.values()), re.IGNORECASE)
# Words the page DOES print: not caught by any class, and each printed (page or registry entry).
_SURVIVORS = (
    "Karva Chauth", "Karwa Chauth", "Kartika", "Ashwina", "Krishna Chaturthi", "Krishna Tritiya", "Chaturthi", "Tritiya",
    "Chaviti", "Chauth", "amanta", "purnimanta", "suklanta", "Shukla fortnight", "New Moon", "Full Moon", "Moon", "Sun",
    "Gujarat", "Maharashtra", "southern India", "every state", "Tuesday afternoon", "evening", "about an hour", "a little under 23 hours",
    "within about two minutes", "Monday", "Tuesday", "19th", "30 tithis", "12 degrees", "lunar month", "Drik Panchang",
    "New Delhi", "ephemeris", "sunrise", "sunset", "fortnight", "waning", "classical table", "classical text", "festivals page",
    "panchang", "Panchang", "Change city", "clock time", "18 October 2027", "19 October 2027", "suit any rite",
    "window for any rite", "sunrise reckoning", "sunrise rule", "the sunrise rule gives Tuesday", "which of the two days to keep",
    "does not choose between", "own computation", "which hours of any day", "who keeps it", "civil days", "tithi", "festival",
    "18 or 19 October", "what is kept", "sunrise-rule", "does not say why", "a local panchang", "which reckoning to follow",
    "followed in Gujarat", "in every state", "the third tithi", "the fourth tithi", "just after Monday’s sunset",
)
# Names the page must not carry in any form (lower-case substrings of the rendered page, the template's visible text and
# the registry entry). "night" is not here: "fortnight" is printed, and `\bnights?\b` in the first class carries it.
_NAMES_ABSENT = (
    "moonrise", "moonlight", "moonset", "moon sighting", "sighting", "midnight", "vigil", "sargi", "sarghi", "katha",
    "veeravati", "nirjala", "arghya", "sieve", "husband", "long life", "longevity", "shiva", "parvati", "ganesh",
    "kartikeya", "sankashti", "ahoi", "karak", "puja", "vrat", "diwali", "dhanteras", "navratri", "dussehra", "sharad",
    "mahalaya", "pitru", "kojagar", "auspicious", "favourable", "shubh", "observance_window", "prevailing", "kolkata",
    "mumbai", "guwahati", "2026", "2028", "remed", "lord", "rahu", "saturn", "venus", "mercury", "tithis to", "wednesday",
    "thursday", "friday", "saturday", "sunday", "autumn", "pooja", "women", "married", "ashwin ", "kartik ", "purnima ",
)


def _kc_iso(slug: str = "karva-chauth", year: int = 2027) -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == slug).dates[year]


def _mon() -> date:
    return date.fromisoformat(_kc_iso())


def _tue() -> date:
    return _mon() + timedelta(days=1)


def _day(d: date) -> str:
    """'Monday, 18 October 2027' from a date, with no zero-padded day."""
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


def _paksha(t: datetime) -> str:
    from astro_ai import chart

    return chart._tithi_at(chart.julian_day_utc(t))[2]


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


def _kc_bounds() -> tuple[datetime, datetime]:
    """The 2027 Chaturthi (index 18), found from Tuesday's own New Delhi sunrise (the one sunrise inside it)."""
    return _bounds(_sun(_tue())[0], _CHATURTHI)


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
    if start <= sunset + timedelta(minutes=15):
        return f"{start:%A} evening, just after {start:%A}’s sunset in New Delhi"
    if start < sunset + timedelta(hours=2):
        return f"{start:%A} evening, after {start:%A}’s sunset in New Delhi"
    return f"{start:%A} late evening, more than two hours after {start:%A}’s sunset in New Delhi"


def _end_words(start: datetime, end: datetime) -> str:
    """The page's end words, DERIVED from the instant and that day's own sunrise and sunset."""
    sunrise, sunset = _sun(end.date())
    if end.date() == start.date():
        return f"later the same day, {end:%A}"
    if end < sunrise:
        return f"{end:%A} before sunrise"
    if end < _at(end.date(), 12):
        return f"{end:%A} morning, before noon"
    if end <= sunset - timedelta(minutes=90):
        return f"{end:%A} afternoon, more than an hour and a half before {end:%A}’s sunset"
    if end <= sunset - timedelta(minutes=45):
        return f"{end:%A} afternoon, about an hour before {end:%A}’s sunset"
    if end <= sunset:
        return f"{end:%A} afternoon, less than three quarters of an hour before {end:%A}’s sunset"
    return f"{end:%A} evening, after {end:%A}’s sunset"


def _duration_words(start: datetime, end: datetime) -> str:
    hours = (end - start).total_seconds() / 3600
    if 22 < hours < 23:
        return "a little under 23 hours"
    if hours <= 22:
        return f"under {int(hours) + 1} hours"
    return f"over {int(hours)} hours"


def _gate():
    import importlib.util
    import sys

    spec = importlib.util.spec_from_file_location(
        "verify_learn_article_dates_kc", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_kc"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_kc_registry_row_the_weekdays_the_ephemeris_and_the_one_year_finding_in_every_year():
    from astro_ai import adhik_maas, chart
    from astro_ai.festival_registry import FESTIVALS

    assert chart._TITHI_NAMES[_TRITIYA] == "Tritiya" and chart._TITHI_NAMES[_CHATURTHI] == "Chaturthi"
    row = next(f for f in FESTIVALS if f.slug == "karva-chauth")
    assert _kc_iso() == "2027-10-18" and row.name_en == "Karva Chauth"
    assert row.dates == {2026: "2026-10-29", 2027: "2027-10-18", 2028: "2028-10-07"}
    assert row.rule == "Kartika Krishna Chaturthi (purnimanta)"
    assert json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["karva-chauth"]["dates"]["2027"] == _kc_iso()
    mon, tue = _mon(), _tue()
    assert [d.strftime("%A") for d in (mon, tue)] == ["Monday", "Tuesday"]
    assert (mon, tue) == (date(2027, 10, 18), date(2027, 10, 19))
    # The page's own words follow the registry date and weekdays, so a moved registry date turns this red.
    assert CI1.startswith(f"Drik Panchang (New Delhi) lists Karva Chauth on {_day(mon)}, in Kartika, Krishna Chaturthi")
    assert CI2.startswith(f"This site’s sunrise reckoning places the Chaturthi tithi on {_day(tue)}, in New Delhi")
    # The page says "Kartika, Krishna Chaturthi": the registry rule names the same month and tithi (purnimanta, Drik's naming).
    assert CI1.endswith("Kartika, Krishna Chaturthi.") and row.rule.startswith("Kartika Krishna Chaturthi")
    # No Adhik month in 2027: Kartika is a nija month. DATA only.
    assert adhik_maas.intercalary_months(2027) == ()
    # THE FINDING (#2048), never printed as a claim about Drik: the registry's day is Drik's (Monday) but THIS SITE's sunrise
    # rule puts the Chaturthi at Tuesday's sunrise.
    assert (_sunrise_idx(mon), _sunrise_idx(tue)) == (_TRITIYA, _CHATURTHI)
    # ... and it is NOT systematic, which is why the page carries 2027 only and says "every year" nowhere: in 2026 and 2028 the
    # registry day IS the sunrise-Chaturthi day (Thursday 29 October 2026, Saturday 7 October 2028).
    for year in (2026, 2028):
        d = date.fromisoformat(row.dates[year])
        assert _sunrise_idx(d) == _CHATURTHI and _sunrise_idx(d - timedelta(days=1)) == _TRITIYA, year
    # The same finding through the date gate's own resolver: the registry and the computed source differ in 2027 ONLY.
    src = _gate().SOURCES[_KEY]
    assert [src.date_for(y) for y in (2026, 2027, 2028)] == [date(2026, 10, 29), date(2027, 10, 19), date(2028, 10, 7)]
    assert [src.date_for(y) == date.fromisoformat(row.dates[y]) for y in (2026, 2027, 2028)] == [True, False, True]
    assert src.date_for(2027) - date.fromisoformat(row.dates[2027]) == timedelta(days=1)
    # DATA FLAG 3 (the registry's window is "moonrise", an unsourced rule, never printed; Drik's own day pages print moonrise
    # 07:35 PM Monday and 08:29 PM Tuesday, fetched 2026-12-23): the site's ephemeris has the Tritiya running until 17:52 on
    # Monday, so the Chaturthi has NOT begun at Monday's sunset (17:49), and it begins before that evening's moonrise.
    assert row.observance_window == "moonrise"
    start, end = _kc_bounds()
    assert _idx(_sun(mon)[1]) == _TRITIYA and _sun(mon)[1] < start < _at(mon, 19, 35)
    assert end < _at(tue, 20, 29)  # the Chaturthi is over before Tuesday's moonrise: data, so the page claims no moonrise
    # DATA FLAG 1: the registry copy is wholly unsourced and none of it is on the page (pinned in the hygiene test).
    assert "fast" in row.note_en and "sargi" in row.significance and "sieve" in row.observance
    # Controls: the weekday and date checks are not vacuous.
    assert _day(mon + timedelta(days=-1)) == "Sunday, 17 October 2027" and _day(mon) != _day(tue)
    assert _sunrise_idx(mon + timedelta(days=3)) != _CHATURTHI and _sunrise_idx(mon - timedelta(days=1)) != _CHATURTHI


def test_kc_the_sunrise_tithi_table_exactly_one_new_delhi_sunrise_falls_in_the_chaturthi_and_other_cities_agree():
    mon, tue = _mon(), _tue()
    # R2B: the tithi at each sunrise, by the site's own names (17 Tritiya, 18 Chaturthi), Krishna paksha.
    got = [(_sunrise_idx(d), _name(_sun(d)[0]), _paksha(_sun(d)[0])) for d in (mon, tue)]
    assert got == [(17, "Tritiya", "Krishna"), (18, "Chaturthi", "Krishna")]
    assert R2B == (f"By that rule, in New Delhi the tithi at {mon:%A}’s sunrise is Krishna {got[0][1]}, the third tithi of the "
                   f"waning fortnight, and at {tue:%A}’s sunrise it is Krishna {got[1][1]}.")
    assert 15 <= _sunrise_idx(mon) <= 29 and 15 <= _sunrise_idx(tue) <= 29  # both in the Krishna half (index 15..29)
    # R1B: Chaturthi is the 4th (Shukla column) and 19th (Krishna column) tithi: index 18 is the 19th of 30, 0-based.
    assert _CHATURTHI + 1 == 19 and _TRITIYA + 1 == 18
    # R2C and T1: of every New Delhi sunrise from three days before to three days after exactly one has the Chaturthi running.
    days = [mon + timedelta(days=k) for k in range(-3, 4)]
    start, end = _kc_bounds()
    inside = [d for d in days if start <= _sun(d)[0] <= end]
    assert inside == [tue] and [d for d in days if _sunrise_idx(d) == _CHATURTHI] == [tue]
    assert _sun(mon)[0] < start < _sun(tue)[0] < end
    # The margins: Monday's sunrise is more than eleven hours before the start (11 h 29 m measured), Tuesday's is more than
    # ten hours before the end (10 h 19 m measured), and Wednesday's is more than 13 hours after it.
    wed = tue + timedelta(days=1)
    assert timedelta(hours=11) < start - _sun(mon)[0] < timedelta(hours=12)
    assert timedelta(hours=10) < end - _sun(tue)[0] < timedelta(hours=11)
    assert timedelta(hours=13) < _sun(wed)[0] - end < timedelta(hours=15)
    # T1: the Chaturthi starts on one civil date and ends on the next.
    assert start.date() == mon and end.date() == tue
    # The Tritiya is the tithi at Monday's sunrise and ends the instant the Chaturthi starts: data, never printed.
    t_start, t_end = _bounds(start - timedelta(minutes=5), _TRITIYA)
    assert t_start < _sun(mon)[0] < t_end and abs((t_end - start).total_seconds()) <= 2
    # W1B's "computed here ... agree with them to within about two minutes": Drik's printed ends (Tritiya "upto 05:51 PM" on
    # Monday, Chaturthi "upto 04:42 PM" on Tuesday; New Delhi pages fetched 2026-12-23) are earlier than the site's by under
    # two minutes. DATA only: the page never prints either time.
    drik_t, drik_c = _at(mon, 17, 51), _at(tue, 16, 42)
    assert timedelta(0) < t_end - drik_t < timedelta(minutes=2)
    assert timedelta(0) < end - drik_c < timedelta(minutes=2)
    # Drik's printed sunsets (05:49 PM Monday, 05:48 PM Tuesday) and sunrises (06:23 AM, 06:24 AM) match the site's to the minute.
    assert _sun(mon)[1].replace(second=0, microsecond=0) == _at(mon, 17, 49)
    assert _sun(tue)[1].replace(second=0, microsecond=0) == _at(tue, 17, 48)
    assert _sun(mon)[0].replace(second=0, microsecond=0) == _at(mon, 6, 23)
    # The Chaturthi is still running at Tuesday's noon and at Monday's sunset is not yet begun: data, never printed.
    assert _idx(_sun(mon)[1]) == _TRITIYA and _idx(_at(tue, 12)) == _CHATURTHI and _idx(_sun(tue)[1]) == 19
    # The tithi after the Chaturthi (Krishna Panchami, index 19) holds Tuesday's sunset and Wednesday's sunrise and is never named.
    assert _idx(end + timedelta(seconds=2)) == 19 and _idx(end - timedelta(seconds=2)) == _CHATURTHI
    assert _sunrise_idx(wed) == 19
    # CONTROL: other cities. Kolkata, Guwahati and Mumbai give the same Monday 17 / Tuesday 18, every city has exactly one sunrise
    # inside, and the start is AFTER Monday's sunset in New Delhi, Kolkata and Guwahati but BEFORE it in Mumbai (sunset 18:13),
    # which is why the page says "in New Delhi" for the start and prints no hour count after any sunset.
    for where in (_KOLKATA, _GUWAHATI, _MUMBAI):
        assert (_sunrise_idx(mon, where), _sunrise_idx(tue, where)) == (_TRITIYA, _CHATURTHI), where
        assert _sun(mon, where)[0] < start < _sun(tue, where)[0] < end, where
        assert _sun(wed, where)[0] - end > timedelta(hours=12), where
    for where in (_DELHI, _KOLKATA, _GUWAHATI):
        assert _sun(mon, where)[1] < start, where
    assert _sun(mon, _MUMBAI)[1] > start
    # ... and the control is not vacuous: New Delhi's own Monday sunrise tithi is NOT the Chaturthi.
    assert _sunrise_idx(mon) != _CHATURTHI and _sunrise_idx(wed) != _CHATURTHI


def test_kc_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move():
    mon, tue = _mon(), _tue()
    start, end = _kc_bounds()
    # "on Monday evening, just after Monday's sunset in New Delhi": on Monday, after Monday's sunset, by 0 to 15 minutes.
    assert start.date() == mon and _sun(mon)[1] < start <= _sun(mon)[1] + timedelta(minutes=15)
    assert _idx(start - timedelta(seconds=2)) == _TRITIYA and _idx(start + timedelta(seconds=2)) == _CHATURTHI
    # "ending on Tuesday afternoon, about an hour before Tuesday's sunset": on Tuesday, after noon, 45 to 90 minutes before sunset.
    assert end.date() == tue and end >= _at(tue, 12)
    assert timedelta(minutes=45) <= _sun(tue)[1] - end <= timedelta(minutes=90)
    assert _idx(end - timedelta(seconds=2)) == _CHATURTHI and _idx(end + timedelta(seconds=2)) != _CHATURTHI
    # "a little under 23 hours": at least 22 and under 23.
    assert timedelta(hours=22) <= end - start < timedelta(hours=23)
    # The words, derived from the numbers, are the words the page and the FAQ print.
    sw, ew, dw = _start_words(start), _end_words(start, end), _duration_words(start, end)
    assert (sw, ew, dw) == ("Monday evening, just after Monday’s sunset in New Delhi",
                            "Tuesday afternoon, about an hour before Tuesday’s sunset", "a little under 23 hours")
    assert f"reads the Chaturthi as beginning on {sw}, and ending on {ew}, so it lasts {dw}." in W1
    a2 = _article().faqs[1]["a"].replace("'", "’")
    assert (f"reads the Chaturthi as beginning on {sw}, and ending on {ew}, so it lasts {dw} (computed here, not taken from "
            "Drik Panchang)") in a2
    # The same ephemeris, to the second (the ONE place exact instants are pinned): Mon 17:52:06 -> Tue 16:42:45 IST.
    assert abs((start - datetime(2027, 10, 18, 17, 52, 6, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 10, 19, 16, 42, 45, tzinfo=_IST)).total_seconds()) <= 2
    # Controls: the words are DERIVED from the instants, so moving an instant across a bound moves the words and the
    # inequalities above go red. A page that kept these words while the ephemeris moved would be caught.
    assert _start_words(start - timedelta(hours=1)) == "Monday before sunset"
    assert _start_words(start + timedelta(minutes=30)) == "Monday evening, after Monday’s sunset in New Delhi"
    assert _start_words(start + timedelta(hours=3)).startswith("Monday late evening, more than two hours after")
    assert _start_words(start - timedelta(hours=13)) == "the early hours of Monday, before sunrise"
    assert not (_sun(mon)[1] < start - timedelta(hours=1) <= _sun(mon)[1] + timedelta(minutes=15))
    assert not (_sun(mon)[1] < start + timedelta(minutes=30) <= _sun(mon)[1] + timedelta(minutes=15))
    assert _end_words(start, end - timedelta(hours=2)) == "Tuesday afternoon, more than an hour and a half before Tuesday’s sunset"
    assert _end_words(start, end + timedelta(minutes=30)) == "Tuesday afternoon, less than three quarters of an hour before Tuesday’s sunset"
    assert _end_words(start, end + timedelta(hours=2)) == "Tuesday evening, after Tuesday’s sunset"
    assert _end_words(start, end - timedelta(hours=8)) == "Tuesday morning, before noon"
    assert _end_words(start, end - timedelta(hours=11)) == "Tuesday before sunrise"
    assert _end_words(start, start + timedelta(minutes=5)) == "later the same day, Monday"
    assert not (timedelta(minutes=45) <= _sun(tue)[1] - (end - timedelta(hours=2)) <= timedelta(minutes=90))
    assert not (timedelta(minutes=45) <= _sun(tue)[1] - (end + timedelta(minutes=30)) <= timedelta(minutes=90))
    assert _duration_words(start, end + timedelta(hours=1)) == "over 23 hours"
    assert _duration_words(start, end - timedelta(hours=1)) == "under 22 hours"
    assert not (timedelta(hours=22) <= (end + timedelta(hours=1)) - start < timedelta(hours=23))
    assert not (timedelta(hours=22) <= (end - timedelta(hours=1)) - start < timedelta(hours=23))


def test_kc_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these(client):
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
    labels = [_html.unescape(_squash(h)).strip()
              for h in re.findall(r'<div class="callout-label">(.*?)</div>', _article_element(html), flags=re.S)]
    assert labels == list(LABELS)
    # Order of the sentences along the page.
    order = [text.index(s) for s in (CI1, CI2, CI3, TIP, D2, R1, R2, W1, T1, M1, N1, C1)]
    assert order == sorted(order)
    # The date gate reads the page as strict, with every date attributed.
    gate = _gate()
    assert gate.is_strict(Path(f"{SLUG}.html"))
    claims, unclaimed, _n, _bare = gate.collect_claims()
    mine = [c for c in claims if c.path.name == f"{SLUG}.html"]
    assert len(mine) == 2 and not [u for u in unclaimed if u.path.name == f"{SLUG}.html"]
    assert _template_source().startswith("{# lastmod: 2026-12-23 #}")
    # The source stamp sits next to the dates, as a Jinja comment that never renders.
    src = " ".join(_template_source().split())
    assert "geoname-id 1261481" in src and "Re-fetched 2026-12-23 by frontend-engineer" in src
    assert "All four fetches returned HTTP 200" in src
    assert "so this page does not say why Drik lists Monday" in src
    assert "geoname-id" not in text and "frontend-engineer" not in text and "HTTP" not in text
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph, or a dropped one, is red.
    assert (N1 + " More.") not in _paragraphs(client) and N1 in _paragraphs(client)
    assert _paragraphs(client).count(CI3) == 1 and _paragraphs(client).count(D2) == 1 and _paragraphs(client).count(N1) == 1


def test_kc_the_page_states_each_date_on_its_own_line_with_one_source_and_the_phrase_is_unique():
    # The date gate attributes a date by its physical source line, so each of the two dated lines names ONE source, carries ONE
    # date, and no other line carries an October date. Written as raw lines of the template (comments removed).
    lines = [ln.strip() for ln in _template_nocomment().splitlines() if "October" in ln]
    assert len(lines) == 2, lines
    assert lines[0] == ("<p>Drik Panchang (New Delhi) lists Karva Chauth on <strong>Monday, 18 October 2027"
                        "</strong>, in Kartika, Krishna Chaturthi.</p>")
    assert lines[1] == ("<p>This site&rsquo;s sunrise reckoning places the Chaturthi tithi on <strong>Tuesday, 19 October "
                        "2027</strong>, in New Delhi.</p>")
    for ln in lines:
        assert len(re.findall(r"\b\d{1,2} October 2027\b", ln)) == 1, ln
        assert len(re.findall(r"\b20\d\d\b", ln)) == 1, ln
    phrases = ("karva chauth", _KEY)
    lowered = [_html.unescape(ln).lower().replace("’", "'") for ln in lines]
    assert [sum(p in ln for p in phrases) for ln in lowered] == [1, 1]
    assert "karva chauth" in lowered[0] and _KEY not in lowered[0]
    assert _KEY in lowered[1] and "karva chauth" not in lowered[1]
    # The other sentences naming the festival (D2, T1B) carry NO date on their lines, so the gate reads no third claim from
    # them; the weekday-only sentences (D2, R2B, W1, T1, T1B, C4, C5) carry no date at all.
    named = [ln for ln in _template_nocomment().splitlines() if "Karva Chauth" in ln and "October" not in ln]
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
    assert _KEY not in _html.unescape(_squash((_TEMPLATES / "sharad-purnima-2027.html").read_text(encoding="utf-8"))).lower()


def test_kc_the_date_gate_reads_both_dates_from_their_own_source_and_the_controls_turn_it_red(tmp_path, monkeypatch):
    gate = _gate()
    claims, unclaimed, _n, _bare = gate.collect_claims()
    mine = sorted((c for c in claims if c.path.name == f"{SLUG}.html"), key=lambda c: c.day)
    assert len(mine) == 2 and not [u for u in unclaimed if u.path.name == f"{SLUG}.html"]
    mon, tue = mine
    assert mon.source.kind == "registry" and mon.day == date(2027, 10, 18) and mon.weekday == "Monday"
    assert tue.source.kind == "computed" and tue.day == date(2027, 10, 19) and tue.weekday == "Tuesday"
    assert mon.source is not tue.source and "karva chauth" in mon.text.lower() and _KEY in tue.text.lower().replace("’", "'")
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
    # (a) swap the dates between the two lines: the registry source then sees 19 October and the computed one 18 October.
    swapped = (real.replace("Monday, 18 October", "@@").replace("Tuesday, 19 October", "Monday, 18 October")
               .replace("@@", "Tuesday, 19 October"))
    assert swapped != real and len(gate.gate_1_source_agreement(run(swapped))) == 2
    # (b) the Tuesday line moved onto Monday's date, naming the computed source: the computed source disagrees.
    wrong = real.replace("Tuesday, 19 October", "Monday, 18 October")
    assert gate.gate_1_source_agreement(run(wrong))
    # (c) drop the phrase from the Tuesday line: the date is no longer attributed (Gate 3).
    old = "sunrise reckoning places the Chaturthi tithi"
    assert real.count(old) == 1
    assert gate.gate_3_strict_attribution(run(real.replace(old, "sunrise reckoning places the fourth tithi")))
    # (d) drop the festival phrase from the Monday line.
    old = "<p>Drik Panchang (New Delhi) lists Karva Chauth on"
    assert real.count(old) == 1
    assert gate.gate_3_strict_attribution(run(real.replace(old, "<p>Drik Panchang (New Delhi) lists the day on")))
    # (e) the weekday of the Tuesday line moved to Wednesday: Gate 2 sees the weekday disagree.
    assert gate.gate_2_weekday_agreement(run(real.replace("Tuesday, 19 October", "Wednesday, 19 October")))
    # Control: the real page is clean again.
    assert gate.gate_3_strict_attribution(run(real)) == []


def test_kc_the_page_attributes_each_date_to_its_source_agrees_nothing_with_drik_and_claims_no_rule_for_drik(client):
    text = _text(client)
    visible, registry = _visible_template_text(), _registry_text()
    # The two dates, each with its own source, and the one-day difference stated without a verdict.
    for s in (CI1, CI2, CI3, D2, T1B, T1C, C4, C5, M1C, M1D):
        assert s in text, s
    assert text.count("Monday, 18 October 2027") == 1 == text.count("Tuesday, 19 October 2027")
    assert text.count("sunrise reckoning") == 1 == CI2.count("sunrise reckoning")
    assert text.count("sunrise rule") == 3 == CI3.count("sunrise rule") + R2C.count("sunrise rule") + T1B.count("sunrise rule")
    assert text.count("running at sunrise") == 1 == R2.count("running at sunrise")
    # The page never says why Drik lists the Monday, never calls Drik wrong or right, and never says Drik "uses"/"follows"
    # anything; "why" is on the page once, inside the sentence that declines to say.
    assert text.lower().count("why") == 1 == T1C.lower().count("why")
    assert text.lower().count("because") == 0 and visible.lower().count("because") == 0
    for body in (text, visible, registry):
        assert not re.search(KC_CLASSES["rule_claims"][0], body, re.IGNORECASE), body
        assert not re.search(r"drik[^.;]{0,40}\b(?:rule|reckon|chooses|counts|applies|uses|follows|wrong|right|correct|error)",
                             body, re.IGNORECASE), body
        assert not re.search(r"(?:monday|drik)[^.]{0,60}\b(?:is|was) (?:the )?(?:chaturthi|correct|right|wrong)", body, re.IGNORECASE)
    # Drik's own claims are the Monday date, the tithi it prints, the month names and "the same day in every state"; the page
    # says Drik LISTS the day and NAMES the month, and never that the SITE follows a count or that Drik reckons by anything.
    assert "Drik’s Chaturthi" not in text and "Drik's Chaturthi" not in registry and "Drik Panchang’s Chaturthi" not in text
    assert text.count("lists") == 4 == sum(s.count("lists") for s in (CI1, D2, T1B, T1C))
    # The sunrise rule is the page's own: said to GIVE a day (CI3, T1B) and to place the Chaturthi (R2C), never as Drik's. CI3 does
    # not name Drik; T1B is the one sentence naming both, as two separate facts joined by "and".
    both = [x for x in re.split(r"(?<=\.)\s+", text) if "Drik" in x and "sunrise rule" in x]
    assert both == [T1B]
    assert "calendar follows" not in text and "more important" not in text and "spiritual" not in text and "mundane" not in text
    # Controls: the check does catch a rule given, and does not catch what the page says.
    assert re.search(KC_CLASSES["rule_claims"][0], "so the sunrise rule says Tuesday", re.IGNORECASE)
    assert re.search(KC_CLASSES["rule_claims"][0], "Drik Panchang applies the sunrise rule", re.IGNORECASE)
    assert re.search(KC_CLASSES["rule_claims"][0], "a calendar that uses another test", re.IGNORECASE)
    assert re.search(KC_CLASSES["rule_claims"][0], "so Drik is wrong", re.IGNORECASE)
    assert re.search(KC_CLASSES["rule_claims"][0], "Drik is right", re.IGNORECASE)
    assert re.search(KC_CLASSES["rule_claims"][0], "Drik sets the date by moonrise", re.IGNORECASE)
    assert not re.search(KC_CLASSES["rule_claims"][0], " ".join((CI3, R2C, T1B, T1C, W1B, D2, C4, C5, M1B, M1C, M1D)), re.IGNORECASE)
    # The corpus lines the page rests on, as printed (1-based line numbers in the module docstring; 0-based here).
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "Look at the sunrise to determine a Tithi." in ref[2378] and "span 2 civil days" in ref[2379]
    assert "changes by exactly 12°" in ref[2111] and "tithis 1–15 are Shukla" in ref[2119] and ref[2120].startswith("16–30 Krishna")
    assert "Krishna/Bahula" in ref[2118] and "waning" in ref[2119]
    # Rao Table 3: the Tritiya row is the 3rd tithi in the Shukla column and the 18th in the Krishna column, the Chaturthi row
    # the 4th and the 19th.
    assert ref[2126].startswith("| Shukla | Krishna | Name")
    assert ref[2130] == "| 3rd | 18th | Tritiya / Tadiya | Mars |"
    assert ref[2131] == "| 4th | 19th | Chaturthi / Chaviti / Chauth | Mercury |"
    assert "lord" not in text.lower() and "Mercury" not in text and "Mercury" not in registry and "Mars" not in text
    assert ref[2145].startswith("**Naming convention**") and "paksha first" in ref[2145]
    assert "A tithi can exceed 24 hours" in ref[2387]
    # R1/R1B/R2B: "the fourth tithi", "the 19th of the lunar month's 30 tithis" and "Chaturthi, Chaviti or Chauth" are Table 3's
    # row; "the third tithi" is the Tritiya row.
    assert R1.startswith("Chaturthi is the fourth tithi") and "the 19th of the lunar month" in R1B and "Chaviti or Chauth" in R1B
    assert "the third tithi" in R2B


def test_kc_only_18_and_19_october_2027_and_these_digits_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        # One month name on the page, October, only ever after 18 or 19.
        assert set(_MONTHS.findall(body)) == {"October"}, where
        assert set(re.findall(r"\b(\d{1,2}) October\b", body)) <= {"18", "19"}, where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        assert not re.search(r"\d:\d\d|\b\d{1,2}\.\d{2}\b", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(minutes?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body.replace("19th", "")), where
        assert set(re.findall(r"\b(\d+) hours?\b", body)) <= {"23"}, where
        for other in ("17 October", "20 October", "29 October", "7 October", "Sunday", "Wednesday", "Thursday", "Friday",
                      "Saturday"):
            assert other not in body, (where, other)
    # The digits: the two dates and the year, "12 degrees", "23 hours", "the 19th of the lunar month's 30 tithis"; nothing else.
    assert set(re.findall(r"\d+", text)) == {"18", "19", "2027", "12", "30", "23"}
    assert set(re.findall(r"\d+", template)) == {"18", "19", "2027", "12", "30", "23"}
    assert set(re.findall(r"\d+", registry)) == {"18", "19", "2027", "23"}
    # Each date is on the page once in the callout and nowhere else; "October" appears exactly twice on the page.
    assert text.count("18 October") == 1 == template.count("18 October")
    assert text.count("19 October") == 1 == template.count("19 October")
    assert text.count("October") == 2 and template.count("October") == 2
    assert text.count("18 October 2027") == 1 and text.count("19 October 2027") == 1
    # "2027": the two dated lines and the closing callout's "carries 2027 only".
    assert text.count("2027") == 3 == template.count("2027")
    assert text.count("12 degrees") == 1 and text.count("23 hours") == 1 and text.count("19th") == 1 and text.count("30 tithis") == 1
    # The weekdays: Monday and Tuesday only, never Wednesday (the day after Tuesday is not named at all).
    assert {d for d in _WEEKDAYS if d in text} == {"Monday", "Tuesday"}
    assert {d for d in _WEEKDAYS if d in template} == {"Monday", "Tuesday"}
    assert {d for d in _WEEKDAYS if d in registry} == {"Monday", "Tuesday"}
    for body in (text, template):
        for day in ("Monday", "Tuesday"):
            assert body.count(day) == sum(s.count(day) for s in _PIECES), day
    assert re.findall(r"(Monday|Tuesday), \d+ \w+ \d{4}", text) == ["Monday", "Tuesday"]
    # Monday and Tuesday are dated ONLY in the two callout lines: no other sentence puts a number next to a weekday.
    stripped = text.replace(CI1, "").replace(CI2, "")
    assert not re.search(r"(Monday|Tuesday)[^.;]{0,25}\d", stripped.replace("Monday’s", "Monday").replace("Tuesday’s", "Tuesday"))
    assert not re.search(r"\b(?:Monday|Tuesday), \d", stripped)
    # Controls: the patterns catch what they forbid.
    assert set(re.findall(r"\d+", "18 October 2027 and 17 October")) == {"18", "2027", "17"}
    assert re.findall(r"\b(\d{1,2}) October\b", "17 October") == ["17"]
    assert _MONTHS.search("in March") and _MONTHS.search("18 October") and not _MONTHS.search("may differ")
    assert re.search(r"\d:\d\d", "at 17:52") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 5 pm", re.IGNORECASE)
    assert re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "the 18th") and not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "nineteenth")


def test_kc_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    # Computed from the pinned sentences, then pinned as literals so a miscount of either shows.
    expected = {"Karva Chauth": 3, "Karwa Chauth": 1, "Kartika": 2, "Ashwina": 1, "Chaturthi": 10, "Tritiya": 2, "Krishna": 4,
                "Monday": 9, "Tuesday": 9, "New Delhi": 7, "Drik Panchang": 11, "sunrise": 10, "sunset": 3, "tithi": 10,
                "festivals page": 2, "Panchang": 13, "panchang": 1, "classical": 3, "19th": 1, "rite": 1, "clock time": 1,
                "fortnight": 4, "sunrise rule": 3, "sunrise reckoning": 1, "evening": 1, "afternoon": 1, "Full Moon": 1,
                "New Moon": 1, "civil days": 2, "two days": 2, "amanta": 3, "purnimanta": 1, "suklanta": 1}
    for word, n in expected.items():
        assert sum(s.count(word) for s in _PIECES) == n, word
        assert text.count(word) == n, word
        assert template.count(word) == n, word
    # "Karva Chauth" is the page's NAME: in CI1, D2 and T1B; the registry entry carries it in the title, the summary, the SEO
    # fields and the FAQs; "Karwa" is Drik's spelling, said once (D2) and nowhere in the entry.
    assert text.count("Karva Chauth") == 3 == CI1.count("Karva Chauth") + D2.count("Karva Chauth") + T1B.count("Karva Chauth")
    assert "Karva Chauth" in registry and "Karwa" not in registry and text.count("Karwa") == 1 == D2.count("Karwa")
    # Kartika is named in CI1 and M1C only (both Drik's naming); Ashwina in M1C only (Drik's amanta name): no other month is named.
    assert text.count("Kartika") == 2 == CI1.count("Kartika") + M1C.count("Kartika")
    assert text.count("Ashwina") == 1 == M1C.count("Ashwina") and "Ashwina" not in registry
    assert "Kartika" in registry
    # Tritiya is named in R2B and W1B only, with no date, link or detail; the tithi after the Chaturthi is never named.
    assert text.count("Tritiya") == 2 == R2B.count("Tritiya") + W1B.count("Tritiya")
    assert "Panchami" not in text and "Panchami" not in registry
    assert "<a" not in re.search(r"<p>A tithi belongs.*?</p>", _template_nocomment(), flags=re.S).group(0)
    # "classical" is in R1B ("the classical table"), M1B ("the classical text") and M1D ("not a classical statement") only; the page
    # never says the site follows a classical rule.
    assert text.count("classical") == 3 == R1B.count("classical") + M1B.count("classical") + M1D.count("classical")
    assert "classical rule" not in text
    # "evening" is Monday's start only, "afternoon" Tuesday's end only, and "sunset" is the anchor for each.
    assert text.count("evening") == 1 == W1.count("evening") and text.count("afternoon") == 1 == W1.count("afternoon")
    assert text.count("sunset") == 3 == TIP.count("sunset") + W1.count("sunset")
    # A stray extra mention fails the count rather than hiding.
    assert (text + " Karva Chauth").count("Karva Chauth") == 4 != 3
    # No other month name, no school, no deity, no sibling festival (the related slugs carry them).
    for word in ("Bhadrapada", "Chaitra", "Margashirsha", "Adhik", "adhika", "nija", "smarta", "vaishnava", "sect", "Vishnu",
                 "Shiva", "Parvati", "Ganesh", "Lakshmi", "Navratri", "Dussehra", "Diwali", "Dhanteras", "Sharad", "Mahalaya",
                 "Pitru", "Sankashti", "Ahoi", "Kartikeya", "Braj", "Kojagari"):
        assert word not in text and word not in registry and word not in template, word
    # "Krishna" is the paksha's name here, in "Krishna Chaturthi" (CI1, R2B), "Krishna Tritiya" (R2B) and "the waning, Krishna,
    # fortnight" (R1B): never a deity, which the banned-classes test catches by the lookahead.
    assert text.count("Krishna Chaturthi") == 2 and text.count("Krishna Tritiya") == 1 and text.count("Krishna, fortnight") == 1


def test_kc_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        for cls, (rx, _positives) in KC_CLASSES.items():
            found = re.search(rx, body, re.IGNORECASE)
            assert not found, (where, cls, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
        found = KC_BAN.search(body)
        assert not found, (where, found.group(0))
        low = body.lower() + " "
        for name in _NAMES_ABSENT:
            assert name not in low, (where, name)
        # Only October, and only 18 and 19: the other months are caught by the months pattern too.
        assert not _MONTHS.search(body.replace("October", "")), where
    # The audit comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    src = _template_source()
    for word in ("moonrise", "sargi", "nirjala", "arghya", "sieve", "Sankashti", "Ahoi", "Veeravati", "Diwali", "Dhanteras"):
        assert word in src and word not in rendered, word
    # Positive controls: every class catches every word it exists for.
    for cls, (rx, positives) in KC_CLASSES.items():
        assert len(positives) >= 15, cls
        for written in positives:
            assert re.search(rx, written, re.IGNORECASE), (cls, written)
            assert KC_BAN.search(written), (cls, written)
    # Survivor controls: the words the page DOES print trip no class, and each is printed on the page or the entry.
    whole = rendered + " " + registry
    for survivor in _SURVIVORS:
        assert not KC_BAN.search(survivor), survivor
        assert survivor.lower() in whole.lower(), survivor
    for sentence in SENTENCES + (TIP,) + LABELS + tuple(HEADINGS):
        assert not KC_BAN.search(sentence), sentence
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "ravine", "festival", "Moon", "Monday", "Tuesday", "Chaturthi", "Tritiya", "civil days",
                 "ephemeris", "the sunrise rule gives Tuesday", "Monday evening", "a little under 23 hours", "19th",
                 "Karva Chauth 2027", "nineteenth", "message", "writer", "flourishing", "dependent", "the Full Moon",
                 "Shukla", "waning", "fortnight", "within about two minutes", "a time that differs by city", "a local panchang",
                 "suit any rite", "Kartika", "Ashwina", "Krishna Chaturthi", "Krishna Tritiya", "the waning, Krishna, fortnight",
                 "followed in Gujarat", "southern India", "in every state", "which reckoning to follow", "Tuesday afternoon",
                 "about an hour before Tuesday’s sunset", "Karwa Chauth", "purnimanta", "amanta", "suklanta"):
        assert not KC_BAN.search(safe), safe
    # "crowd source" and "Karva Chauth" are the deliberate hazard probes: bare "Karva" is banned, "Karva Chauth" is not.
    assert not KC_BAN.search("crowd source") and KC_BAN.search("Karva") and not KC_BAN.search("Karva Chauth")
    assert KC_BAN.search("Karwa") and not KC_BAN.search("Karwa Chauth") and KC_BAN.search("Karak Chaturthi")
    assert KC_BAN.search("Krishna") and not KC_BAN.search("Krishna Chaturthi") and KC_BAN.search("Krishna and the gopis")
    assert KC_BAN.search("a rite") and not KC_BAN.search("suit any rite") and KC_BAN.search("these rites suit it")
    assert KC_BAN.search("in every year") and not KC_BAN.search("in every state") and KC_BAN.search("followed in Punjab")
    assert KC_BAN.search("south India") and not KC_BAN.search("southern India") and KC_BAN.search("Delhi, India")
    # The sentences that look closest to the banned shapes are not caught, and the shapes themselves are.
    for s in (CI3, R2C, T1B, T1C, W1, W1B, C2, M1B, M1C, M1D):
        assert not KC_BAN.search(s), s
    assert KC_BAN.search("Drik Panchang applies the sunrise rule") and KC_BAN.search("a calendar that uses another test")
    assert KC_BAN.search("at moonrise") and KC_BAN.search("the sargi is eaten") and KC_BAN.search("the Karva Chauth katha")
    assert not KC_BAN.search("ending on Tuesday afternoon, about an hour before Tuesday’s sunset") and KC_BAN.search("ending on Tuesday night")
    assert not KC_BAN.search("a little under 23 hours") and KC_BAN.search("a little under 24 hours") and KC_BAN.search("two hours")
    assert not KC_BAN.search("within about two minutes") and KC_BAN.search("within about 2 minutes") and KC_BAN.search("a few minutes")
    assert KC_BAN.search("in the afternoon") and KC_BAN.search("about an hour") is None
    # A constructed bad page: each of these, appended to a good sentence, is caught.
    for bad in ("Married women fast for the long life of their husband.", "Sight the moon, then break the fast.",
                "The moon is viewed through a sieve and arghya is offered.", "The fast begins with sargi before dawn.",
                "Strict observers keep it nirjala.", "They hear the Karva Chauth katha and the story of Veeravati.",
                "The clay pot is passed in the customary circle.", "Shiva, Parvati and Ganesha are worshipped.",
                "Kartikeya is remembered.", "It is also Sankashti Chaturthi.", "Ahoi Ashtami follows.", "It is Karak Chaturthi.",
                "Diwali is eleven days later.", "Dhanteras follows.", "Navratri ends before it.", "Avoid a wedding; it is not auspicious.",
                "Drik Panchang uses the moonrise rule.", "It is kept on 20 October.", "In Kolkata it is the same.",
                "Drik is wrong.", "It begins at 17:52 IST.", "Wednesday is the day after.", "Rahu rules the tithi.",
                "The tithi has the index 18.", "It falls in the autumn.", "It is set by moonrise rather than sunrise.",
                "A puja and a vrat are kept.", "Lamps are lit and Lakshmi is worshipped.", "Mercury is the lord of the tithi.",
                "The date is set by moonrise.", "It is a favourable day.", "The Kartik month begins.", "It is the Ashwin month."):
        assert KC_BAN.search(CI3 + " " + bad), bad


def test_kc_the_month_names_are_drik_s_and_the_amanta_and_suklanta_fork_rests_on_the_corpus(client):
    text = _text(client)
    # M1B: the amanta and suklanta definitions are the corpus's (Rao Lessons #5, as vedic_reference.md L2408-2411); the page
    # says "the classical text calls suklanta" and attributes "purnimanta" to Drik, because the corpus has the word only in an
    # editorial heading (L2406), never in a source quotation.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "AMANTA and SUKLANTA" in ref[2407] and "AMANTA, new months starts just after AMAVASYA" in ref[2408]
    assert "SUKLANTA, month ends" in ref[2408] + " " + ref[2409] and "with end of SUKLA PAKSHA" in ref[2409]
    assert ref[2405].startswith("**Purnimanta vs amanta is a real, sourced fork**")
    assert M1B.startswith("In the amanta reckoning a month begins just after the New Moon")
    assert "which the classical text calls suklanta and Drik Panchang calls purnimanta" in M1B
    assert M1B.endswith("a month ends with the Shukla fortnight, at the Full Moon.")
    # M1C and M1D: the month names Kartika and Ashwina, the three regions and "the same day in every state" are DRIK's (its
    # festival page, fetched 2026-12-23: "Hindu month of Kartik", "Amanta calendar followed in Gujarat, Maharashtra and Southern
    # India it is Ashwin month", "in all states Karwa Chauth is observed on the same day"; its day page prints "Kartika
    # (Purnimanta)" and "Ashwina (Amanta)"). The page ATTRIBUTES them and the next sentence says they are not a classical statement.
    assert M1C.startswith("Drik Panchang names the month of this day Kartika") and "calls the same month Ashwina" in M1C
    assert M1D.startswith("These are Drik Panchang’s names, not a classical statement")
    assert text.index(M1C) < text.index(M1D) and text.index(M1B) < text.index(M1C)
    # The page never says which reckoning to follow, never says what the amanta month is called in the classical text, and never
    # asserts a month name outside a sentence naming Drik.
    assert "does not say which reckoning to follow" in M1D
    for sentence in re.split(r"(?<=\.)\s+", text):
        for month in ("Kartika", "Ashwina"):
            if month in sentence:
                assert "Drik Panchang" in sentence, sentence
    # The corpus has ONE line with a word-bounded "Kartika" (L3111, three mentions in the Chaturmas row: a Raman marriage and
    # house-building month list, never for this day) and none for "Ashwin(a)": so neither month name is asserted as classical.
    whole = "\n".join(p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md")))
    assert len(re.findall(r"\bkartika\b", whole)) == 3 and not re.search(r"\bashwina?\b", whole)
    hit_lines = [(p.name, n) for p in sorted(_KNOWLEDGE.glob("*.md"))
                 for n, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1) if re.search(r"\bkartika\b", ln, re.I)]
    assert hit_lines == [("vedic_reference.md", 3111)], hit_lines
    assert "Kartika" in ref[3110] and "Chaturmas" in ref[3110] and "House-building" in ref[3110]
    # Controls: the page does not call the amanta or suklanta month by any Hindi name other than the two, nor name the purnimanta
    # month in a classical voice.
    assert "classical" not in CI1 and "classical" not in M1C and "Kartika" not in M1B and "Ashwina" not in M1B
    assert "purnimanta" not in " ".join((M1B,)).replace("Drik Panchang calls purnimanta", "")


def test_kc_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert 3 <= len(a.faqs) <= 4
    assert a.title == "Karva Chauth 2027: Two Dates and How They Are Reckoned"
    assert a.seo_title == "Karva Chauth 2027: 18 or 19 October"
    assert a.seo_title.startswith("Karva Chauth 2027")
    assert a.seo_description == ("Karva Chauth 2027: Drik Panchang lists Monday, 18 October; the sunrise rule in New Delhi "
                                 "gives Tuesday, 19 October. Why the two days differ.")
    assert a.summary == ("Drik Panchang (New Delhi) lists Karva Chauth on Monday, 18 October 2027; this site's sunrise "
                         "reckoning places the Chaturthi tithi on Tuesday, 19 October 2027, in New Delhi. This page states both "
                         "dates and how the sunrise rule is applied, with no clock time and no window for any rite.")
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    # The related cards are the registry's own, each a page that exists, and NOT the older karva-chauth-2026 page (its copy is
    # unsourced rite copy), NOT Navratri, NOT a puja or a Lakshmi page.
    # dhanteras-2027 is the fourth card since slice 30 (the inbound edge to the next 2027 page; the template is not edited).
    assert a.related == ("sharad-purnima-2027", "diwali-2027", "dussehra-2027", "dhanteras-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert not [s for s in a.related if s == "karva-chauth-2026" or s.startswith("navratri") or "lakshmi" in s or "puja" in s]
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # Appended after Sharad Purnima 2027 (the registry order the festivals card depends on): this page is the LAST article. The
    # stem "karva-chauth" is also the prefix of the older karva-chauth-2026 page, which comes BEFORE this one.
    slugs = [x.slug for x in ARTICLES if x.slug.startswith("karva-chauth")]
    assert slugs == ["karva-chauth-2026", SLUG]
    # Chhath Puja 2027 (slice 34) is now the LAST article: any "last", "second-to-last" or "before those" in the comment above
    # predates it, and the pins below are the authority.
    assert ARTICLES[-1].slug == "chhath-puja-2027"  # slice 34; every pin below shifted by one again
    assert ARTICLES[-2].slug == "bhai-dooj-2027"  # slice 33; every pin below shifted by one again
    assert ARTICLES[-3].slug == "govardhan-puja-2027"  # slice 32; every pin below shifted by one again
    assert ARTICLES[-4].slug == "narak-chaturdashi-2027"  # slice 31; every pin below shifted by one again
    assert ARTICLES[-5].slug == "dhanteras-2027"  # slice 30; the pins below shifted by one
    assert ARTICLES[-6] is a and ARTICLES[-7].slug == "sharad-purnima-2027" and ARTICLES[-8].slug == "mahalaya-amavasya-2027"
    assert ARTICLES[-9].slug == "pitru-paksha-2027" and ARTICLES[-10].slug == "anant-chaturdashi-2027"
    assert len(ARTICLES) == 115
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence.
    row = next(f for f in FESTIVALS if f.slug == "karva-chauth")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    # The row has 12 fragments (four fields split on . ; and the dash); a row that shrank would lower this floor on purpose.
    assert n_sentences >= 12
    for word in ("moonrise", "sargi", "katha", "veeravati", "nirjala", "arghya", "sieve", "husband", "long life", "mother-in-law",
                 "clay pot", "dawn", "sight the moon", "break the fast", "day-long", "punjabi", "western-up", "purnimanta)"):
        assert word not in page, word
    # The registry's observance_window and rule are data here, never printed or repeated.
    assert row.observance_window == "moonrise" and row.rule == "Kartika Krishna Chaturthi (purnimanta)"
    assert "observance_window" not in page and "kartika krishna chaturthi (purnimanta)" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert not getattr(a, "llm_summary", "")
    # The older page is not edited by this slice: its template and registry entry are the 2026 ones (unsourced rite copy), a
    # follow-up recorded in the decision file.
    old = get_article("karva-chauth-2026")
    assert old is not None and old.slug == "karva-chauth-2026" and SLUG not in old.related
    # Controls: a copied registry sentence would be caught by the comparison above.
    first = " ".join(re.split(r"(?<=[.;—।])\s+", row.significance)[0].lower().split())
    assert first and first in (first + " " + page)


def test_kc_faqs_state_both_dates_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them(client):
    from astro_ai.learn_registry import ARTICLES

    a = _article()
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert q1["q"] == "When is Karva Chauth in 2027?"
    assert q2["q"] == "Why does Karva Chauth 2027 fall on two days?"
    assert q3["q"] == "What does this page not give?"
    # 1: both dates, each with its own source, and the one-day difference stated without choosing: CI1, CI2 and CI3.
    assert q1["a"] == (CI1 + " " + CI2 + " " + CI3).replace("’", "'")
    assert q1["a"].startswith(f"Drik Panchang (New Delhi) lists Karva Chauth on {_day(_mon())}, in Kartika, Krishna Chaturthi.")
    assert f"places the Chaturthi tithi on {_day(_tue())}, in New Delhi." in q1["a"]
    # 2: the rule, the sunrise tithis, the window words, the two sources, and no rule claimed for Drik.
    start, end = _kc_bounds()
    sw, ew, dw = _start_words(start), _end_words(start, end), _duration_words(start, end)
    assert q2["a"] == " ".join((R2, R2B[:-1] + ", the fourth.", W1[:-1] + " (computed here, not taken from Drik Panchang).",
                                T1C)).replace("’", "'")
    assert (f"reads the Chaturthi as beginning on {sw}, and ending on {ew}, so it lasts {dw} (computed here, not taken from Drik "
            "Panchang).").replace("’", "'") in q2["a"]
    assert q2["a"].startswith("A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days.")
    assert q2["a"].endswith("This page does not say why Drik Panchang lists Monday and does not choose between the two days.")
    assert "rule Drik" not in q2["a"] and "Drik Panchang applies" not in q2["a"] and "because" not in q2["a"]
    # 3: what the page does not give, in its own words (the page's closing callout, condensed).
    assert q3["a"] == " ".join((C1, C2, "This site has no sourced statement of any of these.", C4,
                                "The sunrise-rule placement on Tuesday, and the start and end of the Chaturthi, are this site’s "
                                "own computation.")).replace("’", "'")
    for f in a.faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        for other in ("2026", "2028", "17 October", "20 October", "Wednesday", "Sunday", "Thursday"):
            assert other not in both, other
        assert not KC_BAN.search(both.replace("'", "’")), (f["q"], KC_BAN.search(both.replace("'", "’")).group(0))
        assert set(re.findall(r"\d+", both)) <= {"2027", "18", "19", "23"}, f["q"]
    # `because` appears nowhere in the entry: the page's own "no sourced statement" clause is two sentences here.
    assert sum((f["q"] + " " + f["a"]).lower().count("because") for f in a.faqs) == 0
    # Textually distinct from every other article's FAQ answers, and from each other, EXCEPT that FAQ 3 opens with the sentences
    # the Sharad Purnima entry's FAQ 3 opens with (the same "does not give" shape); the tails name this page's Monday.
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not ({f["a"] for f in a.faqs} & others)
    assert len({f["a"] for f in a.faqs}) == len(a.faqs)
    sp = next(x for x in ARTICLES if x.slug == "sharad-purnima-2027")
    assert sp.faqs[2]["a"].startswith(q3["a"][: q3["a"].index("This site has no sourced")])
    assert sp.faqs[2]["a"] != q3["a"] and "Monday" in q3["a"] and "Thursday" not in q3["a"]
    # Controls: the distinctness test would catch a copied answer (Sharad's FAQ 3 is the nearest neighbour).
    assert sp.faqs[2]["a"] not in {f["a"] for f in a.faqs}
    assert ({sp.faqs[2]["a"]} & others) and not ({sp.faqs[2]["a"]} & {f["a"] for f in a.faqs})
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


def test_kc_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Karva Chauth 2027" in r.text
    # Control: the patch is live (a patched storage call raises), so a page that called it would have failed.
    with pytest.raises(AssertionError):
        storage.get("x")
    with pytest.raises(AssertionError):
        llm.generate_reading()


def test_kc_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 0
    # The links are the festivals page twice (D2, the closing callout) and the Panchang twice (the tip, the city sentence).
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 2
    assert 'href="/learn/' not in _template_nocomment()
    low = html.lower()
    for word in ("sharad", "dussehra", "diwali", "navratri", "dhanteras", "lakshmi", "pitru", "dosh", "vivah", "muhurat",
                 "remed", "saturn", "jupiter", "manglik", "griha", "wedding", "gochar", "hartalika", "onam", "mahalaya",
                 "karva-chauth-2026", "vrat"):
        assert word not in low, word


def test_kc_sharad_links_here_the_edge_reaches_the_sitemap_the_index_and_the_card_still_links_the_2026_page(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for, next_with_articles
    from astro_ai.learn_registry import get_article
    from astro_ai.routes import festivals as festivals_route

    sp = get_article("sharad-purnima-2027")
    assert SLUG in sp.related and sp.related[-1] == SLUG
    assert sp.related == ("mahalaya-amavasya-2027", "dussehra-2027", "diwali-2027", SLUG)
    # The inbound edge is a related card on Sharad Purnima's page: a crawlable link, once, with no edit to its template.
    host = client.get("/learn/sharad-purnima-2027/")
    assert host.status_code == 200 and host.text.count(f'href="/learn/{SLUG}/"') == 1
    sp_src = (_TEMPLATES / "sharad-purnima-2027.html").read_text(encoding="utf-8")
    assert f'href="/learn/{SLUG}/"' not in sp_src and SLUG not in sp_src and sp_src.startswith("{# lastmod: 2026-12-22 #}")
    # Sharad's page still names neither Karva Chauth nor its sources in its body (its own claims test pins the bans).
    host_text = _html.unescape(_squash(_article_element(host.text))).lower()
    sp_body = re.sub(r"\{#.*?#\}", "", sp_src, flags=re.S).lower()
    for word in ("karva", "karwa", "kartika", "chaturthi", "tritiya"):
        assert word not in sp_body and word not in host_text, word
    # This page links to Sharad Purnima, Diwali, Dussehra and (slice 30) Dhanteras as related cards, once each, and not to the
    # older 2026 page. The Dhanteras card renders OUTSIDE the <article>, so this page's own body still never names Dhanteras
    # (the banned-classes test reads the <article> and this template's SOURCE, neither edited by slice 30).
    page = _page(client)
    for slug in ("sharad-purnima-2027", "diwali-2027", "dussehra-2027", "dhanteras-2027"):
        assert page.count(f'href="/learn/{slug}/"') == 1, slug
    assert "dhanteras" not in _article_element(page).lower() and "dhanteras" not in _template_nocomment().lower()
    assert 'href="/learn/karva-chauth-2026/"' not in page and "karva-chauth-2026" not in page
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text
    # Controls: no other 2027 festival page was edited to link here, and the pitru-dosh pages do not link here.
    for other in ("diwali-2027", "dussehra-2027", "navratri-2027", "onam-2027", "pongal-2027", "krishna-janmashtami-2027",
                  "hartalika-teej-2027", "rishi-panchami-2027", "anant-chaturdashi-2027", "pitru-paksha-2027",
                  "mahalaya-amavasya-2027", "sharad-purnima-2027", "karva-chauth-2026", "pitru-dosh", "pitru-dosh-remedies",
                  "vivah-muhurat-2027"):
        assert f'href="/learn/{SLUG}/"' not in (_TEMPLATES / f"{other}.html").read_text(encoding="utf-8"), other
    # THE SHADOW (#1764), lifted by #2123: `learn_article_for(row)` with no date still returns the FIRST slug match, and
    # karva-chauth-2026 comes BEFORE this one, but the /festivals card and the homepage strip pass the date they print, so a
    # card printing a 2027 date now links THIS page (see below). The no-date answer is pinned unchanged.
    row = next(f for f in FESTIVALS if f.slug == "karva-chauth")
    assert learn_article_for(row).slug == "karva-chauth-2026"
    for fest, slug in (("sharad-purnima", "sharad-purnima-2027"), ("mahalaya-amavasya", "mahalaya-amavasya-2027"),
                       ("dussehra", "dussehra-2027")):
        assert learn_article_for(next(f for f in FESTIVALS if f.slug == fest)).slug == slug
    # /festivals cuts its cards to six months ahead, so the card for 18 October 2027 is on the page from April 2027: `today` is
    # pinned, so the test does not depend on the date it runs. MEASURED (2026-12-23, today pinned to 2027-05-15): the card shows
    # the REGISTRY's day, "18 October 2027 · Monday", and (since #2123) links THIS page, not the 2026-keyed guide.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 5, 15))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2027-10-18" in r.text
    assert f"/learn/{SLUG}/" in r.text
    flat = _flat(r.text)
    # (the page's static "related guides" block still links karva-chauth-2026 itself, so the card is checked by its own link text)
    assert "Read the full guide: Karva Chauth 2026" not in flat
    assert re.search(r"Karva Chauth करवा चौथ .{0,40}?18 October 2027 · Monday", flat)
    assert "Read the full guide: Karva Chauth 2027: Two Dates and How They Are Reckoned" in flat
    # DATA FLAG 1, as shipped today: the card carries the registry's unsourced observance copy.
    assert "Married women fast for the long life of their husband" in flat and "arghya is offered" in flat
    # The homepage "Coming up" strip uses the same helper. MEASURED (2026-12-23): from 1 August 2027 the order is (date,
    # priority, slug); Dussehra (2027-10-09) is the TWELFTH, Sharad Purnima (2027-10-14) the THIRTEENTH and Karva Chauth's
    # page (2027-10-18) the FOURTEENTH, and since #2123 it is THIS page (karva-chauth-2026 before).
    strip14 = [(str(d), art.slug) for d, _f, art in next_with_articles(date(2027, 8, 1), 14)]
    assert strip14[-3:] == [("2027-10-09", "dussehra-2027"), ("2027-10-14", "sharad-purnima-2027"),
                            ("2027-10-18", SLUG)]
    strip20 = [art.slug for _d, _f, art in next_with_articles(date(2027, 8, 1), 20)]
    assert SLUG in strip20 and "karva-chauth-2026" not in strip20
    # Once 2027's day has passed the card carries 2028's date (7 October 2028) and links neither the 2026-keyed page nor this
    # one: no karva-chauth article carries 2028 (#2123; before it the card still linked the 2026-keyed page).
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 4, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2028-10-07" in r.text and "2027-10-18" not in r.text
    assert f"/learn/{SLUG}/" not in r.text and row.dates[2028] == "2028-10-07"
    assert re.search(r"Karva Chauth करवा चौथ .{0,40}?7 October 2028 · Saturday", _flat(r.text))
    assert "Read the full guide: Karva Chauth" not in _flat(r.text)
    # Control: the page itself prints neither of the other years' dates.
    body = _text(client)
    assert "2026" not in body and "2028" not in body and "7 October" not in body and "29 October" not in body


def test_kc_the_panchang_pages_show_monday_as_tritiya_and_tuesday_as_chaturthi_and_the_registry_copy_as_it_ships(client):
    # DATA (measured 2026-12-23, New Delhi): the festival box of /panchang/2027-10-18 carries the registry's unsourced note_en
    # while the same page's tithi, read at sunrise, is Krishna Tritiya; /panchang/2027-10-19 is Krishna Chaturthi at sunrise and
    # carries no Karva Chauth box. The new page, reached through the sitemap and Sharad Purnima's related card, states exactly
    # that and chooses neither.
    mon = _flat(client.get("/panchang/2027-10-18?city=New Delhi").text)
    tue = _flat(client.get("/panchang/2027-10-19?city=New Delhi").text)
    assert "Krishna Tritiya at sunrise" in mon and "Krishna Chaturthi at sunrise" in tue
    assert "Karva Chauth" in mon and "Karva Chauth" not in tue
    assert "Married women fast for the long life of their husband" in mon and "Married women fast" not in tue
    # The same registry note_en ships to the emails and the rashifal prompt through FESTIVALS_BY_DATE (festivals.py); DATA.
    from astro_ai import festivals

    entries = festivals.FESTIVALS_BY_DATE[2027]["2027-10-18"]
    assert [e["slug"] for e in entries if e["slug"] == "karva-chauth"] == ["karva-chauth"]
    assert "2027-10-19" not in festivals.FESTIVALS_BY_DATE[2027] or not [
        e for e in festivals.FESTIVALS_BY_DATE[2027]["2027-10-19"] if e["slug"] == "karva-chauth"]
    # Controls: the page the new article describes is neither of these two pages' copy.
    text = _text(client)
    assert "fast" not in text and "husband" not in text and "Sight the moon" not in text


def test_kc_the_hero_is_two_gold_ticks_and_one_short_dark_bar_lying_across_only_the_second(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert 'id="title-kc27"' in svg and 'id="desc-kc27"' in svg and 'aria-labelledby="title-kc27 desc-kc27"' in svg
    assert "Karva Chauth 2027" in svg and "Sharad" not in re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    assert "Navratri" not in svg and "Dussehra" not in svg and "Diwali" not in svg and "Karwa" not in svg
    assert "<text" not in svg and "<image" not in svg and "<circle" not in svg and "<ellipse" not in svg
    # The header comment says what the picture is NOT.
    header = re.search(r"<!--(.*?)-->", svg, flags=re.S).group(1)
    assert "states no date, time or verdict" in " ".join(header.split())
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("flame", "lamp", "diya", "pot", "face", "figure", "sage", "star", "bow", "arrow", "deity", "text", "image",
                 "circle", "moon", "sun", "leaf", "grain", "wave", "thread", "knot", "idol", "sieve", "bowl", "night", "disc"):
        assert not re.search(rf"\b{word}\b", visible), word
    # Palette: only the three brand colours.
    colours = {c.upper() for c in re.findall(r"#[0-9a-fA-F]{6}\b", visible)}
    assert colours == {"#C8A44D", "#140F1C", "#FAF6EF"}, colours
    # Geometry, derived rather than typed: TWO gold vertical ticks (two sunrises) and one dark bar that begins BETWEEN them and
    # ends after the second (a span that holds exactly one sunrise, Tuesday's, with margin on both sides).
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
    assert bx + bw > t2 + half + 10  # and ends clear of the second tick's stroke (the bar is short, so a 10 unit margin)
    top, bottom = min(ya1, yb1), max(ya1, yb1)
    assert top < by and by + bh < bottom  # the bar sits inside the ticks' span
    assert bw > bh  # a bar, not a square or a disc
    assert f'rx="{bh / 2:g}"' in svg  # fully rounded ends
    # "visibly shorter than the Sharad Purnima one" (22 h 50 m against 24 h 27 m): the bar is narrower than Sharad's.
    sp_svg = (_STATIC / "learn/sharad-purnima-2027/hero.svg").read_text(encoding="utf-8")
    sp_w = float(re.search(r'<rect x="\d+\.?\d*" y="\d+\.?\d*" width="(\d+\.?\d*)" height="\d+\.?\d*"[^>]*fill="#140F1C"', sp_svg).group(1))
    assert bw < sp_w
    # Controls: a bar that starts at a tick, or ends before the second tick, would fail the checks above.
    def begins_ok(x):
        return t1 + half + 20 < x < t2 - half - 20

    def ends_ok(e):
        return e > t2 + half + 10

    assert begins_ok(bx) and not begins_ok(t1) and not begins_ok(t2) and not begins_ok(t2 + 10)
    assert ends_ok(bx + bw) and not ends_ok(t2) and not ends_ok(bx + 40) and not ends_ok(t1 + bw)
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)
    assert client.get(f"/static/learn/{SLUG}/hero.svg").status_code == 200


def test_kc_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # The page asserts no rule of its own for the festival because knowledge/*.md has none: a zero for the TERMS, not the
    # concept, and data/ was absent (scripts/corpus_search.py --absent could not run), so this is against the 11 knowledge/*.md
    # files only. When a source lands this turns red and the page's claim that it gives the Monday as Drik's is to be
    # revisited, not edited around.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\bkarva", r"\bkarwa", r"\bkarak\b", r"\bkartik\b", r"\bashwina?\b", r"\bmoonrise", r"\bsargi", r"\bveeravati",
                 r"\bnirjala", r"\barghya", r"\bsieve", r"\bsankashti", r"\bahoi", r"\bkatha\b", r"\bnavratri", r"\bdussehra",
                 r"\bdiwali", r"\bsharad", r"\bmahalaya"):
        assert not re.search(term, whole), term
    # "Kartika" is on exactly ONE line (L3111, three mentions in the Chaturmas row: a Raman marriage and house-building month
    # list), never for this day.
    assert len(re.findall(r"\bkartika\b", whole)) == 3 and len([ln for ln in whole.splitlines() if re.search(r"\bkartika\b", ln)]) == 1
    # "Purnimanta" is in the corpus only in an editorial heading (L2406), an audit row (L2955) and the #2133 derived addendum (L3568+),
    # never in a quoted source: the page attributes it to Drik.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    assert len(re.findall(r"\bpurnimanta\b", whole)) == 3 and "**Purnimanta vs amanta is a real, sourced fork**" in ref
    # Table 3 (the Tritiya and Chaturthi rows), the sunrise rule and the 12 degree definition are in the corpus.
    assert "| 3rd | 18th | Tritiya / Tadiya | Mars |" in ref
    assert "| 4th | 19th | Chaturthi / Chaviti / Chauth | Mercury |" in ref
    assert "Look at the sunrise to determine a Tithi." in ref and "a Tithi may span 2 civil days" in ref
    assert "paksha first, then tithi name" in ref and "tithis 1–15 are Shukla and\n16–30 Krishna" in ref
    assert "A tithi can exceed 24 hours" in ref and "changes by exactly 12°" in ref
    assert "AMANTA and SUKLANTA" in ref and "In\n> AMANTA, new months starts just after AMAVASYA" in ref
    # Controls: the scan does find terms that ARE there.
    assert any("tithi" in t for t in texts) and any("amanta" in t for t in texts) and any("chaviti" in t for t in texts)
    assert re.search(r"\bpitru dosh\b", whole) and re.search(r"\bpitris\b", whole) and re.search(r"\bsuklanta\b", whole)
