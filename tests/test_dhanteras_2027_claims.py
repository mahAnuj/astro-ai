"""#2048 (slice 30): /learn/dhanteras-2027/ states ONE date for Dhanteras 2027, Wednesday 27 October 2027 (Drik Panchang, New Delhi;
the registry's `dhanteras` row, "Kartika Krishna Trayodashi"), says that this site's own sunrise rule for New Delhi gives the SAME
day, how the sunrise rule is applied (Dwadashi at Tuesday's sunrise, Trayodashi at Wednesday's, exactly one sunrise inside it),
the window of the Trayodashi in WORDS only, the two month names Drik prints for the day (Kartika, and Ashwina in the amanta
reckoning, both attributed to Drik), and nothing else.

THE FINDING (#2048), recorded, never printed as a claim: unlike Sharad Purnima, Karva Chauth and Sarva Pitru Amavasya, the
registry's day and this site's sunrise rule AGREE in 2027. Krishna Dwadashi (0-based `chart._tithi_at` index 26) is running at
Tuesday's New Delhi sunrise and Krishna Trayodashi (index 27) at Wednesday's, with exactly ONE sunrise inside it (the Trayodashi
runs Wednesday 01:04:00 to 22:50:22 IST, 21 h 46 m, so it BEGINS AND ENDS ON WEDNESDAY: the start is 5 h 25 m before Wednesday's
sunrise 06:29:04 and the end 5 h 10 m after its sunset 17:40:42). It agrees in 2027 ONLY: in 2026 and 2028 the sunrise-Trayodashi
day is one day AFTER the registry day (7 November 2026 against 6 November, 16 October 2028 against 15 October), which is why the
page carries 2027 only and says "every year" nowhere. (The registry's rule and window were a pradosh (dusk) window, an unsourced
rule, until #2106 rewrote the row to Drik's attribution; they are still DATA here and never printed.) Kolkata, Guwahati and Mumbai give the same 26 / 27 / 28 for the three sunrises.

Because the two sources agree there is no second date: the page prints "27 October 2027" ONCE, on its own physical line, attributed
to Drik Panchang, and the date gate reads it against the registry's `dhanteras` source. NO ComputedSource key is added to
scripts/verify_learn_article_dates.py, and the sunrise-agreement sentence prints no date of its own (this file pins it against
`chart._tithi_at` for 26, 27 and 28 October, with controls). The window is printed in words and this file pins the words as
inequalities against the ephemeris, with Drik's printed times as DATA, never printed: the Dhanteras puja page prints Trayodashi
"begins 01:03 AM" and "ends 10:49 PM" on 27 October (fetched 2026-12-23, New Delhi, HTTP 200), 57 s and 1 m 21 s before the
site's instants.

Corpus (src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition L2108-2112; Krishna 16-30, waning L2118-2121;
Table 3 rows "12th | 27th | Dwadasi" L2140 and "13th | 28th | Trayodasi" L2141 (the lords are never printed); paksha-first naming
L2146-2147; the sunrise rule and "a Tithi may span 2 civil days" L2379-2381; a tithi can exceed 24 hours L2388; amanta and suklanta
L2406-2411 (the page's one corpus-backed fork). The word-bounded hits in knowledge/*.md (11 files; data/ was absent) are: Dhanteras 1
(the L3117 audit row that says it is UNSOURCED, not a source), and 0 for Dhantrayodashi, Dhanvantari, pradosh, Trayodashi (the
page's spelling is the festival list's transliteration; the table spells it Trayodasi), Kubera, diya and Ashwin(a); "Kartika" is
on ONE line (L3111, a Raman month list for marriage and house-building), never for this day. So "Dhanteras", "Dhantrayodashi",
"Kartika", "Ashwina" and "purnimanta" are labels attributed to Drik Panchang and to this site's festival list, never asserted as
classical, and the page claims no rite, no purchase, no worship, no lamp.

DATA FLAGS, pinned and never printed: (1) the registry row's own copy (note_en, note_hi, significance, observance) was wholly
unsourced (first day of Diwali, Dhanvantari, buying metal, the yama deepam, Kubera-Lakshmi puja, pradosh): RESOLVED by #2106, which
rewrote the row to Drik's attribution and a no-source line (tests/test_festival_copy_2122.py); the new copy still ships to
/panchang (note_en), the emails and the rashifal prompt, and significance and observance to /festivals, and none of it is on this
page (pinned absent sentence by sentence). (2) NO SHADOW this time: `learn_article_for` returns
the first article whose slug starts "dhanteras-", which is THIS page, so the /festivals card and the homepage "Coming up" strip
link it from the day it lands (pinned), and the card is year-blind (a 2028 card still links the 2027 page; pinned as data).
(3) the registry row's window was "pradosh (dusk)", an unsourced rule, resolved by #2106 (it now reads "Trayodashi tithi, as listed
by Drik Panchang (New Delhi)"); the site's Trayodashi has not ended at Wednesday's sunset (it ends 5 h 10 m after it) and had begun
long before it. The ban list below is class by class, each class with positive controls
and each word the page DOES print with a survivor control.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "dhanteras-2027"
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
_DWADASHI, _TRAYODASHI, _CHATURDASHI = 26, 27, 28  # 0-based `chart._tithi_at` index; the names are asserted below

# ======================================================================================================================
# THE TEMPLATE CONTRACT (this block is the spec the page is written to). The page's sentences, verbatim (typographic
# apostrophes, as the page renders them; inline tags <strong>, <em>, <a> removed). Each is the WHOLE text of its own <p>, or one
# of several sentences of a <p> as PARAS shows; each is printed exactly once.
# ======================================================================================================================
LABELS = ("In short", "Sunrise in YOUR city", "What this page does not give")
HEADINGS = ["The date, and where it comes from", "How the day is reckoned", "Purnimanta and amanta are two reckonings"]
CI1 = "Drik Panchang (New Delhi) lists Dhanteras on Wednesday, 27 October 2027, in Kartika, Krishna Trayodashi."
CI2 = "This site’s own sunrise rule, applied for New Delhi, gives the same day."
TIP = ("A tithi starts and ends at a clock time, and sunrise moves a little from city to city. Open the Panchang and use "
       "its Change city box to see sunrise and sunset for your city and any date you choose.")
D2 = ("This site’s festivals page lists the same day as Dhanteras (Dhantrayodashi), as Drik Panchang does.")
R1 = "Trayodashi is the thirteenth tithi of a fortnight."
R1B = ("In the waning, Krishna, fortnight it is the 28th of the lunar month’s 30 tithis, and the classical table spells it "
       "Trayodasi.")
R1C = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly 12 "
       "degrees.")
R2 = "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
R2B = ("By that rule, in New Delhi the tithi at Tuesday’s sunrise is Krishna Dwadashi, the twelfth tithi of the waning "
       "fortnight, and at Wednesday’s sunrise it is Krishna Trayodashi.")
R2C = "So by the sunrise rule, the Trayodashi tithi falls on Wednesday in New Delhi."
W1 = ("This site’s ephemeris reads the Trayodashi as beginning in the small hours of Wednesday, a little after midnight and "
      "well before Wednesday’s sunrise in New Delhi, and ending late on Wednesday evening, after Wednesday’s sunset, so it "
      "lasts a little under 22 hours.")
W1B = "These times are computed here, not taken from Drik Panchang."
T1 = "The Trayodashi begins and ends on Wednesday, so Wednesday’s is the only sunrise inside it."
M1 = "A lunar month can be reckoned in two ways."
M1B = ("In the amanta reckoning a month begins just after the New Moon; in the other, which the classical text calls suklanta "
       "and Drik Panchang calls purnimanta, a month ends with the Shukla fortnight, at the Full Moon.")
M1C = ("Drik Panchang names the month of this day Kartika in the purnimanta reckoning and Ashwina in the amanta reckoning.")
M1D = "These are Drik Panchang’s names, not a classical statement, and this page does not say which reckoning to follow."
N1 = "This page reads New Delhi only; for another city, use the Panchang."
C1 = "It does not explain what the festival is, what is done on it, or how it relates to the days around it."
C2 = "It does not say which hours of any day suit any rite."
C3 = ("This site has no sourced statement of any of these, and a time that differs by city is better read from a local "
      "panchang than from a general page.")
C4 = "The Wednesday date is Drik Panchang’s for New Delhi."
C5 = ("The sunrise-rule placement on Wednesday, and the start and end of the Trayodashi, are this site’s own computation, and "
      "the page carries 2027 only.")
C6 = "For the other dates this site tracks, see the festivals page."
CLOSE = " ".join((C1, C2, C3, C4, C5, C6))
# The paragraphs of the <article>, in order: nothing else is a <p>. Each is the WHOLE text of its own paragraph.
PARAS = [CI1, CI2, TIP, D2, " ".join((R1, R1B, R1C)), " ".join((R2, R2B, R2C)), " ".join((W1, W1B, T1)),
         " ".join((M1, M1B, M1C, M1D)), N1, CLOSE]
SENTENCES = (CI1, CI2, D2, R1, R1B, R1C, R2, R2B, R2C, W1, W1B, T1, M1, M1B, M1C, M1D, N1, C1, C2, C3, C4, C5, C6)
_PIECES = SENTENCES + (TIP,) + LABELS + tuple(HEADINGS)
# The raw template lines the date gate reads (comments removed): the ONE dated line, on its own physical line.
DATE_LINE = ('<p>Drik Panchang (New Delhi) lists Dhanteras on <strong>Wednesday, 27 October 2027</strong>, in Kartika, '
             'Krishna Trayodashi.</p>')
# The registry entry's FAQ answers are these sentences with straight apostrophes.
FAQ_Q = ("When is Dhanteras in 2027?", "Why is Dhanteras 2027 on a Wednesday?", "What does this page not give?")
# The rest of the contract, as structure (asserted below): three callouts (In short, Sunrise in YOUR city, What this page does not
# give; classes callout callout-insight / callout-tip / callout-classic), the three H2s above in that order, the paragraph list
# PARAS, links /festivals twice (D2, C6) and /panchang twice (TIP, N1), no external link, no |safe, no /learn link in the body.

_MONTHS = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# The ban list, class by class. Written fresh for this page; never loosened. Each class: (regex, positive controls it must
# catch). Words the page DOES print are in _SURVIVORS and must trip none of them. Exempt: "Kartika" and "Ashwina" (Drik's month
# names), "Krishna" as the paksha's name (before Trayodashi / Dwadashi or in "Krishna, fortnight"), the page's own "Dhanteras"
# and "Trayodashi", and the corpus spelling "Trayodasi".
DH_CLASSES = {
    # rites, worship, giving, fasting, bathing, lamps lit: "rite" is printed in "suit any rite" (page and FAQ 3) and "window for
    # any rite" (the entry's summary) only, so the two `(?<!...)` keep exactly those
    "ritual": (
        r"(?<!suit any )(?<!window for any )\brites?\b|\britual|\bpuja\b|\bpooja|\bpujan|\bvrat\b|\bvrata\b|\bfast(?:s|ed|ing)?\b"
        r"|\bworship|\bprayer|\bpray\b|\bmantra|\bceremon|\bsnan|\bdaan|\bdan\b|\bcharity|\bdonat|\bgift|\boffer|\bbath"
        r"|\baarti|\bbhog|\bprasad|\bkatha|\bvow|\binvok|\bdevotee|\bdevotion|\bsacred|\bholy|\bhoma|\bhavan|\bkeeps? a\b"
        r"|\bpilgrim|\bpuran|\bstor(?:y|ies)\b|\bhonou?r|\bcelebrat|\bobserv|\bperform|\bkept\b|\bkeep\b",
        ("the rite", "rites", "a rite is kept", "ritual", "puja", "Pooja", "pujan", "vrat", "vrata", "a fast", "fasting",
         "worship", "a prayer", "a mantra", "a ceremony", "snan", "daan", "charity", "a donation", "a gift", "an offering",
         "a bath", "aarti", "prasad", "the katha", "a vow", "invoked", "devotees", "a sacred", "a holy", "celebrated",
         "observed", "performed", "is kept", "to keep"),
    ),
    # the physician, the churning and the health reading of the day (all 0 hits against this day in knowledge/*.md)
    "dhanvantari_health": (
        r"\bdhanvantari|\bdhanwantari|\bdhanvantri|\bayurved|\bamrit|\bchurning|\bocean|\bsamudra|\bmanthan|\bphysician"
        r"|\bhealth|\bhealing|\bhealer|\bmedicine|\bmedical|\belixir|\bnectar|\bjayanti|\bwellbeing|\bwell-being|\bdisease",
        ("Dhanvantari", "Dhanwantari", "Ayurveda", "Ayurvedic", "amrit", "amrita", "the churning", "of the ocean", "Samudra manthan",
         "the physician", "health", "healing", "a healer", "medicine", "medical", "an elixir", "nectar", "Dhanvantari Jayanti",
         "wellbeing", "well-being", "disease", "the physician of the gods"),
    ),
    # metal, buying, wealth: the observance copy's custom (0 hits in knowledge/*.md); the "dhan" of the name
    "metal_wealth": (
        r"\bmetals?\b|\bgold|\bsilver|\bbrass|\bsteel|\bcopper|\bvessels?\b|\butensil|\bjewel|\bcoins?\b|\bbuy|\bbought"
        r"|\bpurchas|\bshopping|\bwealth|\bmoney|\bdhan\b|\bprosper|\binvest|\bmercantile|\bmerchant|\btrade\b|\btrader"
        r"|\bchopda|\baccount books|\bfortune|\brich|\bfinanc|\bcash\b|\bmarket",
        ("buy metal", "metal", "gold", "silver", "brass", "steel", "copper", "a new vessel", "utensils", "jewellery", "coins",
         "buying", "bought", "a purchase", "shopping", "wealth", "money", "the dhan of the name", "prosperity", "invest",
         "mercantile", "merchants", "trade", "traders", "chopda", "account books", "fortune", "financial", "cash", "the market"),
    ),
    # lamps, Yama, the south and the threshold (all 0 hits in knowledge/*.md)
    "diya_yama": (
        r"\bdiyas?\b|\bdeepam|\bdeepak|\bdipak|\bdipdan|\blamps?\b|\blit\b|\blight(?:s|ed)?\b|\byama\b|\byam\b|\bsouth|\buntimely"
        r"|\bdeath|\bdie\b|\bthreshold|\bdoor|\bnightfall|\bthirteen\b|\bfacing\b|\bprotect|\bsafety",
        ("a diya", "diyas", "yama deepam", "deepak", "dipdan", "lamps", "a lamp is lit", "lit", "lights", "light a lamp", "Yama",
         "Yam", "facing south", "south", "untimely death", "death", "the threshold", "the door", "nightfall", "thirteen diyas",
         "protection", "safety", "the doorstep"),
    ),
    # deities and the lords of the day (0 hits in knowledge/*.md beyond Lakshmi's own remedies lines, never for this day)
    "lakshmi_kubera": (
        r"\blakshmi|\blaxmi|\bkubera|\bkuber\b|\bganesh|\bganapati|\bvishnu|\bnarayan|\bgoddess|\bdeit|\bgod\b|\bgods\b|\blord"
        r"|\bkrishna(?!\s+(?:trayodashi|dwadashi)\b|, fortnight)|\bmata\b|\bmaa\b|\bdevi\b|\bdeva\b|\bshiv|\bdurga|\bhanuman",
        ("Lakshmi", "Laxmi", "Kubera", "Kuber", "Ganesha", "Ganapati", "Vishnu", "Narayan", "the goddess", "a deity", "a god",
         "the gods", "the lord of the day", "Lord Krishna", "Krishna", "Krishna Chaturdashi", "Mata", "Maa", "Devi", "Deva",
         "Shiva", "Durga", "Hanuman"),
    ),
    # the pradosh window, the muhurat and every other part of the day: the registry's "pradosh (dusk)" is DATA only
    "pradosh_muhurat": (
        r"\bpradosh|\bpradosha|\bmuhurt|\bmuhurat|\bdusk|\btwilight|\bvrishabha|\bsthir|\blagna|\babhijit|\bchoghadiya|\bhora\b"
        r"|\bmadhyahn|\baparahn|\bnoon\b|\bforenoon|\bmidday|\bmorning|\bafternoon|\bdawn|\bprevailing|\bprevails?\b"
        r"|\bafter dark|\bnights?\b|\bovernight|\btonight|\bvigil|\bwindow(?! for any rite)",
        ("pradosh", "pradosha", "a muhurat", "muhurta", "at dusk", "twilight", "Vrishabha", "sthir lagna", "lagna", "Abhijit",
         "Choghadiya", "hora", "madhyahna", "aparahna", "at noon", "forenoon", "midday", "the morning", "the afternoon", "at dawn",
         "prevailing", "Trayodashi prevailing", "after dark", "the night", "tonight", "overnight", "a vigil",
         "the pradosh window", "a window of time"),
    ),
    # the clock; digits for any hour; the one "22 hours" the page prints and the "clock time" of the tip. "midnight" and "small
    # hours" are printed words, not digits
    "clock": (
        r"\b\d{1,2}[:.]\d{2}\b|\b\d{1,2}\s?(?:am|pm)\b|\b\d+\s*(?:minutes?|seconds?)\b|\b(?!22\b)\d+\s+hours?\b"
        r"|\b(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|several|few|many|half)"
        r"\s+(?:an\s+)?hours?\b|\ban hour\b|\bclock (?!time)|\bminutes?\b|\bseconds?\b|\bmoment|\bhrs?\b|\bist\b|\bo'clock"
        r"|\bo’clock|\bhalf past\b|\bquarter\b",
        ("at 01:04", "ends at 22.50", "at 5 pm", "6 am", "30 minutes", "5 seconds", "2 hours", "an hour", "three hours",
         "twenty hours", "half an hour", "a clock hour", "for a minute", "21 hours", "23 hours", "a few minutes", "IST",
         "o'clock", "half past one", "a quarter past", "a moment", "5 hrs", "about two hours"),
    ),
    # verdicts, prescriptions and what to do or avoid (every one 0 hits against this observance in knowledge/*.md)
    "verdicts": (
        r"\bauspicious|\binauspicious|\bshubh(?!\s*bhagya)|\bbest time|\bgood time|\blucky|\bunlucky|\bfavou?rable|\bmust\b"
        r"|\bshould\b|\bavoid|\bforbidden|\btaboo|\brecommend|\bprefer|\bcustom|\btradition|\bpopular|\bbelieved|\bsaid to\b"
        r"|\bmarriage|\bwedding|\bgriha|\bvehicle|\bproperty|\bnew ventures?|\bideal|\bblessed|\bimportant|\bsignifican"
        r"|\bspecial\b|\bbest\b|\bthe day belongs|\bmany keep|\bwidely|\bcommonly|\bstrict",
        ("auspicious", "inauspicious", "shubh", "the best time", "a good time", "lucky", "unlucky", "favourable", "must",
         "should", "avoid", "forbidden", "taboo", "recommended", "preferred", "by custom", "tradition", "popular", "believed",
         "is said to", "marriage", "a wedding", "griha pravesh", "a vehicle", "property", "new ventures", "ideal", "blessed",
         "important", "significance", "a special day", "the best", "many keep", "widely", "commonly", "strict"),
    ),
    # sibling festivals, the Diwali count, other months and season words: the page names no other festival
    "sibling_festivals": (
        r"\bdiwali|\bdeepavali|\bnarak|\bnaraka|\bchoti|\bchhoti|\bkali chaudas|\bchaturdashi|\bgovardhan|\bannakut|\bbhai dooj"
        r"|\bamavasya|\bkarva|\bkarwa|\bsharad|\bnavratri|\bdussehra|\bkojagar|\bchhath|\btulsi|\bdevuthani|\bdev uthani|\bekadashi"
        r"|\bgita|\bdattatreya|\bfive days|\bfive-day|\bfirst day|\bopens the|\bfestival of lights|\bfestival season|\bpitru"
        r"|\bmahalaya|\bonam|\bhartalika|\banant|\bkartik\b|\bashwin\b|\bashvin|\bbhadrapada|\bmargashirsha|\bchaitra|\bautumn"
        r"|\bwinter|\bspring|\bmonsoon|\bseason|\bharvest|\bsequence|\btithis to\b|\bdays? (?:to|until|before|after) diwali"
        r"|\bgovatsa|\bbaras",
        ("Diwali", "Deepavali", "Narak Chaturdashi", "Choti Diwali", "Chhoti Diwali", "Kali Chaudas", "Chaturdashi", "Govardhan Puja",
         "Annakut", "Bhai Dooj", "Amavasya", "Karva Chauth", "Karwa Chauth", "Sharad Purnima", "Navratri", "Dussehra", "Kojagari",
         "Chhath", "Tulsi Vivah", "Devuthani Ekadashi", "Ekadashi", "Gita Jayanti", "Dattatreya", "five days of Diwali",
         "the five-day", "the first day of Diwali", "it opens the", "festival of lights", "Pitru Paksha", "Mahalaya", "Onam",
         "Hartalika Teej", "Anant Chaturdashi", "Kartik", "Ashwin", "Ashvin", "Bhadrapada", "Margashirsha", "autumn", "winter",
         "the season", "harvest", "the sequence", "Govatsa Dwadashi", "Vasu Baras"),
    ),
    # reckoning claims the page must not make: a rule for Drik, a verdict on Drik, another test, a generalisation, any other year
    # or date. The sunrise rule is the page's own and may be said to "give" a day and to "place" a tithi, nothing stronger.
    "rule_claims": (
        r"\bdrik(?: panchang)?\s+(?:uses|applies|follows|takes|counts|reckons|goes|chooses|is wrong|is right|is correct|errs"
        r"|differs because|rule is|prefers|picks|selects|sets)\b|drik(?: panchang)?['’]s (?:rule|method|test|reckoning|error"
        r"|mistake)|\bthe rule is\b|\bthe rule says|sunrise rule (?:says|puts|assigns|selects|picks|makes|names"
        r"|chooses|yields|would give|is clear|decides|settles|shows|proves|confirms|is right|is wrong|is correct)|\bkshaya"
        r"|\bvriddhi|\bviddha|\bvyapini|\budaya|\bevery year|\beach year|\balways\b|\bannual|\busually\b|\bnormally\b"
        r"|\bgenerally\b|\bin 2026\b|\bin 2028\b|\bin every|\bcalendar follows|\bcalendar that uses|\banother test"
        r"|\banother rule|\bdifferent rule|\bother calendars?|\bfollows\b|\bfollowed\b|(?<!reckoning to )\bfollow\b"
        r"|\bmore important|\bbelongs to (?:monday|tuesday|thursday)|\btherefore|\bincorrect|\bmistake|\berror\b"
        r"|\bwrong\b|\bmore (?:correct|accurate|reliable)|\bofficial|\bhence\b|\bthus\b|\bwhich is right|\bthe correct"
        r"|\bsets the date|\bis set by|\bdate is set|\brather than sunrise|\bbecause\b|\bdiffer(?:s|ent|ence)? from drik"
        r"|\bsources? (?:differ|disagree)|\btwo dates|\bthe two sources|\bdoes not choose|\bchooses\b|\bchoose between|\bboth dates",
        ("Drik Panchang uses the sunrise rule", "Drik Panchang applies the sunrise rule", "Drik Panchang follows a rule",
         "Drik uses a rule", "Drik sets the day by pradosh", "Drik is wrong", "Drik Panchang is right", "Drik’s rule",
         "Drik Panchang’s method", "the rule is", "the rule says", "the sunrise rule says Wednesday", "the sunrise rule decides",
         "the sunrise rule is correct", "kshaya", "vriddhi", "viddha", "vyapini", "udaya tithi", "every year", "each year",
         "always", "annual", "usually", "normally", "generally", "in 2026", "in 2028", "in every year", "the calendar follows",
         "a calendar that uses another test", "another rule", "other calendars", "it follows", "followed by", "follow the moon",
         "more important", "belongs to Thursday", "therefore Wednesday", "a mistake", "an error", "wrong", "more accurate",
         "the official date", "hence Wednesday", "thus Tuesday", "the correct day", "the date is set by pradosh",
         "rather than sunrise", "because Drik uses pradosh", "the two sources differ", "two dates", "does not choose",
         "both dates", "chooses Thursday"),
    ),
    # cities, regions, schools, every month and year but the page's own date, ordinals but "28th", weekdays but Tuesday and
    # Wednesday (printed as weekday names only), and the other limbs, lords and indices
    "geography_dates_limbs": (
        r"\bkolkata|\bcalcutta|\bguwahati|\bmumbai|\bbombay|\bchennai|\bbengaluru|\bbangalore|\bhyderabad|\bpune\b|\bjaipur"
        r"|\blondon|\bnew york|\babroad|\bnepal|\bkerala|\bbengal|\bodisha|\bbihar|\bmathura|\bvrindavan|\bvaranasi|\bgujarat"
        r"|\bmaharashtra|\bpunjab|\bharyana|\brajasthan|\buttar pradesh|\bnorth|\beast(?:ern)?\b|\bwest(?:ern)?\b|\bsouth"
        r"|\bindia\b|\bregions?\b|\b(?:every|each|all|other|these|some|many) states?\b|\bsmarta|\bvaishnava|\bhindu|\bsects?\b|\bcommunit|\bschools?\b|\bjan(?:uary)?\b"
        r"|\bfebruary|\bmarch\b|\bapril|\bjune\b|\bjuly\b|\baugust|\bsept(?:ember)?\b|\bnov(?:ember)?\b|\bdec(?:ember)?\b"
        r"|\bmay \d|\boct\b|\b(?!27\b)\d{1,2}\s+october|\boctober\s+(?!2027\b)\d|\b(?!2027\b)20\d\d\b|\b\d{4}-\d{2}-\d{2}\b"
        r"|\b(?!28th\b)\d{1,2}(?:st|nd|rd|th)\b|\bmonday|\bthursday|\bfriday|\bsaturday|\bsunday"
        r"|\bnakshatra|\byoga\b|\bkarana|\bvikram|\bsamvat|\badhik|\bintercalary|\bmalmas|\bkharmas|\bpanchak|\bgochar|\bdasha\b"
        r"|\brashi\b|\bsaturn|\bshani\b|\bketu|\brahu|\bvenus|\bjupiter|\bmercury|\bmars\b|\bindex\b|\bindices\b|\b0-based"
        r"|\bzero-based|\bruler|\bruled by|\bruling|\bashwini|\bvishti|\bbhadra\b|\bpaksha\b",
        ("Kolkata", "Calcutta", "Guwahati", "Mumbai", "Bombay", "Chennai", "Bengaluru", "Hyderabad", "Pune", "Jaipur", "London",
         "New York", "abroad", "Nepal", "Kerala", "Bengal", "Mathura", "Vrindavan", "Gujarat", "Maharashtra", "Punjab", "Haryana",
         "Rajasthan", "Uttar Pradesh", "north India", "eastern India", "western India", "southern India", "India", "a region",
         "every state", "Smarta", "Vaishnava", "Hindu", "a sect", "communities", "a school", "January", "February", "March", "April",
         "June", "July", "August", "September", "November", "December", "26 October", "28 October", "October 28", "2026", "2028",
         "2026-11-06", "the 27th", "Monday", "Thursday", "Friday", "Saturday", "Sunday", "nakshatra", "Yoga", "karana", "Vikram Samvat",
         "Adhik maas", "intercalary", "Malmas", "Kharmas", "Panchak", "Gochar", "Dasha", "the rashi", "Saturn", "Shani", "Ketu",
         "Rahu", "Venus", "Jupiter", "Mercury", "Mars", "index 27", "indices", "0-based", "zero-based", "ruler", "ruled by",
         "Ashwini nakshatra", "Vishti", "Krishna paksha"),
    ),
}
DH_BAN = re.compile("|".join(f"(?:{rx})" for rx, _ in DH_CLASSES.values()), re.IGNORECASE)
# Words the page DOES print: not caught by any class, and each printed (page or registry entry).
_SURVIVORS = (
    "Dhanteras", "Dhantrayodashi", "Trayodashi", "Trayodasi", "Dwadashi", "Kartika", "Ashwina", "Krishna Trayodashi",
    "Krishna Dwadashi", "the waning, Krishna, fortnight", "amanta", "purnimanta", "suklanta", "Shukla fortnight", "New Moon",
    "Full Moon", "Moon", "Sun", "a little after midnight", "the small hours", "late on Wednesday evening", "a little under 22 hours",
    "Wednesday", "Tuesday", "28th", "30 tithis", "12 degrees", "twelfth", "thirteenth", "lunar month", "Drik Panchang", "New Delhi",
    "ephemeris", "sunrise", "sunset", "fortnight", "waning", "classical table", "classical text", "festivals page", "festival",
    "panchang", "Panchang", "Change city", "clock time", "27 October 2027", "suit any rite", "window for any rite", "sunrise rule",
    "which hours of any day", "civil days", "tithi", "what is done on it", "the days around it", "a local panchang",
    "which reckoning to follow", "the only sunrise inside it", "computed here", "own computation", "sourced statement",
    "sunrise-rule placement", "the same day", "Wednesday’s", "well before Wednesday’s sunrise", "after Wednesday’s sunset",
)
# Names the page must not carry in any form (lower-case substrings of the rendered page, the template's visible text and the
# registry entry). "night" is not here: "fortnight" and "midnight" are printed, and `\bnights?\b` in the class carries it.
_NAMES_ABSENT = (
    "dhanvantari", "dhanwantari", "ayurved", "amrit", "churn", "ocean", "physician", "health", "medicine", "metal", "gold",
    "silver", "brass", "diya", "deepam", "deepak", "lamp", "yama", "untimely", "south", "lakshmi", "kubera", "pradosh",
    "muhurat", "muhurta", "vrishabha", "dusk", "auspicious", "favourable", "shubh", "puja", "pooja", "vrat", "diwali", "deepavali",
    "narak", "govardhan", "bhai dooj", "karva", "karwa", "first day", "kolkata", "mumbai", "guwahati", "2026", "2028", "monday",
    "thursday", "friday", "saturday", "sunday", "remed", "lord", "jupiter", "mercury", "rahu", "saturn", "venus", "observance_window",
    "goddess", "jayanti", "wealth", "money", "worship", "tithis to", "kartik ", "ashwin ", "purnima ", "govatsa", "gujarat",
    "maharashtra", "every state", "pradosh (dusk)", "sacred", "popular", "buy", "thirteen ",
)


def _dh_iso(slug: str = "dhanteras", year: int = 2027) -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == slug).dates[year]


def _wed() -> date:
    return date.fromisoformat(_dh_iso())


def _tue() -> date:
    return _wed() - timedelta(days=1)


def _thu() -> date:
    return _wed() + timedelta(days=1)


def _day(d: date) -> str:
    """'Wednesday, 27 October 2027' from a date, with no zero-padded day."""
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


def _dh_bounds() -> tuple[datetime, datetime]:
    """The 2027 Trayodashi (index 27), found from Wednesday's own New Delhi sunrise (the one sunrise inside it)."""
    return _bounds(_sun(_wed())[0], _TRAYODASHI)


def _sunrise_idx(day: date, where=_DELHI) -> int:
    return _idx(_sun(day, where)[0])


def _first_sunrise_day(year_day: date) -> date:
    """The first of registry-1 .. registry+1 whose New Delhi sunrise tithi is the Trayodashi (index 27): what a sunrise-rule
    resolver would return. Used only to record that the registry and the sunrise day agree in 2027 and nowhere else."""
    return next(d for d in (year_day + timedelta(days=k) for k in (-1, 0, 1)) if _sunrise_idx(d) == _TRAYODASHI)


def _start_words(start: datetime) -> str:
    """The page's start words, DERIVED from the instant and that day's New Delhi sunrise and midnight (the verdict is the
    inequalities, never the page text)."""
    d = start.date()
    sunrise, sunset = _sun(d)
    a = f"{start:%A}"
    if start >= sunrise:
        return f"{a} before sunset" if start <= sunset else f"{a} evening, after {a}’s sunset in New Delhi"
    if sunrise - start < timedelta(hours=5):
        return f"the early morning of {a}, shortly before {a}’s sunrise in New Delhi"
    if start - _at(d, 0) <= timedelta(hours=2):
        return f"the small hours of {a}, a little after midnight and well before {a}’s sunrise in New Delhi"
    return f"the small hours of {a}, well after midnight and well before {a}’s sunrise in New Delhi"


def _end_words(end: datetime) -> str:
    """The page's end words, DERIVED from the instant and that day's own sunset."""
    sunset = _sun(end.date())[1]
    a = f"{end:%A}"
    if end <= sunset:
        return f"on {a} before {a}’s sunset"
    if end - sunset <= timedelta(hours=2):
        return f"on {a} evening, just after {a}’s sunset"
    if end - sunset <= timedelta(hours=4):
        return f"on {a} evening, more than two hours after {a}’s sunset"
    return f"late on {a} evening, after {a}’s sunset"


def _duration_words(start: datetime, end: datetime) -> str:
    hours = (end - start).total_seconds() / 3600
    if 21.5 <= hours < 22:
        return "a little under 22 hours"
    if hours >= 22:
        return f"over {int(hours)} hours"
    return f"under {int(hours) + 1} hours"


def _gate():
    import importlib.util
    import sys

    spec = importlib.util.spec_from_file_location(
        "verify_learn_article_dates_dh", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_dh"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_dh_registry_row_the_weekdays_the_ephemeris_and_the_one_year_agreement():
    from astro_ai import adhik_maas, chart
    from astro_ai.festival_registry import FESTIVALS

    assert chart._TITHI_NAMES[_DWADASHI] == "Dwadashi" and chart._TITHI_NAMES[_TRAYODASHI] == "Trayodashi"
    assert chart._TITHI_NAMES[_CHATURDASHI] == "Chaturdashi"
    row = next(f for f in FESTIVALS if f.slug == "dhanteras")
    assert _dh_iso() == "2027-10-27" and row.name_en == "Dhanteras (Dhantrayodashi)"
    assert row.dates == {2026: "2026-11-06", 2027: "2027-10-27", 2028: "2028-10-15"}
    assert row.rule == "Kartika Krishna Trayodashi (purnimanta), as listed by Drik Panchang (New Delhi)"
    assert json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["dhanteras"]["dates"]["2027"] == _dh_iso()
    tue, wed, thu = _tue(), _wed(), _thu()
    assert [d.strftime("%A") for d in (tue, wed, thu)] == ["Tuesday", "Wednesday", "Thursday"]
    assert (tue, wed, thu) == (date(2027, 10, 26), date(2027, 10, 27), date(2027, 10, 28))
    # The page's own words follow the registry date and weekday, so a moved registry date turns this red.
    assert CI1.startswith(f"Drik Panchang (New Delhi) lists Dhanteras on {_day(wed)}, in Kartika, Krishna Trayodashi")
    assert CI1.endswith("Kartika, Krishna Trayodashi.") and row.rule.startswith("Kartika Krishna Trayodashi")
    assert "Dhanteras" in D2 and "Dhantrayodashi" in D2 and row.name_en == "Dhanteras (Dhantrayodashi)"
    # No Adhik month in 2027: Kartika is a nija month. DATA only.
    assert adhik_maas.intercalary_months(2027) == ()
    # THE FINDING (#2048), never printed as a claim: in 2027 the registry's day (Drik's) IS the day whose New Delhi sunrise
    # carries the Trayodashi, and the Dwadashi is running the morning before.
    assert (_sunrise_idx(tue), _sunrise_idx(wed), _sunrise_idx(thu)) == (_DWADASHI, _TRAYODASHI, _CHATURDASHI)
    assert _first_sunrise_day(wed) == wed
    # ... in 2027 ONLY, which is why the page carries 2027 only and says "every year" nowhere: in 2026 and 2028 the registry day
    # still has the Dwadashi at sunrise, and the sunrise-Trayodashi day is the NEXT day (7 November 2026, 16 October 2028).
    for year, sunrise_day in ((2026, date(2026, 11, 7)), (2028, date(2028, 10, 16))):
        d = date.fromisoformat(row.dates[year])
        assert _sunrise_idx(d) == _DWADASHI, year
        assert _sunrise_idx(d + timedelta(days=1)) == _TRAYODASHI and _first_sunrise_day(d) == sunrise_day == d + timedelta(days=1)
        assert _first_sunrise_day(d) != d, year
    # DATA FLAG 3 (resolved by #2106): the registry's window is Drik's attribution, never printed. The site's Trayodashi had
    # begun long before Wednesday's sunset and has not ended at it.
    assert row.observance_window == "Trayodashi tithi, as listed by Drik Panchang (New Delhi)"
    start, end = _dh_bounds()
    assert start < _sun(wed)[1] < end
    # DATA FLAG 1 (resolved by #2106): the registry copy is Drik's attribution and a no-source line, and none of it is on the
    # page (pinned in the hygiene test).
    assert row.note_en.startswith("Listed by Drik Panchang (New Delhi)") and "Dhanvantari" not in row.note_en
    assert "Kubera" not in row.observance and "Diwali" not in row.note_en
    # Controls: the weekday and date checks are not vacuous.
    assert _day(wed + timedelta(days=-1)) == "Tuesday, 26 October 2027" and _day(wed) != _day(thu)
    assert _sunrise_idx(wed + timedelta(days=3)) != _TRAYODASHI and _sunrise_idx(wed - timedelta(days=1)) != _TRAYODASHI
    assert _first_sunrise_day(wed - timedelta(days=1)) == wed  # the resolver finds Wednesday from Tuesday too, so it is not "wed by construction"


def test_dh_the_sunrise_tithi_table_exactly_one_new_delhi_sunrise_falls_in_the_trayodashi_and_other_cities_agree():
    tue, wed, thu = _tue(), _wed(), _thu()
    # R2B and CI2: the tithi at each sunrise, by the site's own names, Krishna paksha.
    got = [(_sunrise_idx(d), _name(_sun(d)[0]), _paksha(_sun(d)[0])) for d in (tue, wed)]
    assert got == [(26, "Dwadashi", "Krishna"), (27, "Trayodashi", "Krishna")]
    assert R2B == (f"By that rule, in New Delhi the tithi at {tue:%A}’s sunrise is Krishna {got[0][1]}, the twelfth tithi of "
                   f"the waning fortnight, and at {wed:%A}’s sunrise it is Krishna {got[1][1]}.")
    assert R2C == f"So by the sunrise rule, the Trayodashi tithi falls on {wed:%A} in New Delhi."
    assert 15 <= _sunrise_idx(tue) <= 29 and 15 <= _sunrise_idx(wed) <= 29  # both in the Krishna half (index 15..29)
    # R1B: Trayodashi is the 13th (Shukla column) and 28th (Krishna column) tithi: index 27 is the 28th of 30, 0-based; the
    # Dwadashi is the 12th and the 27th.
    assert _TRAYODASHI + 1 == 28 and _DWADASHI + 1 == 27 and 13 + 15 == 28 and 12 + 15 == 27
    # CI2, R2C and T1: of every New Delhi sunrise from three days before to three days after exactly one has the Trayodashi.
    days = [wed + timedelta(days=k) for k in range(-3, 4)]
    start, end = _dh_bounds()
    inside = [d for d in days if start <= _sun(d)[0] <= end]
    assert inside == [wed] and [d for d in days if _sunrise_idx(d) == _TRAYODASHI] == [wed]
    assert _sun(tue)[0] < start < _sun(wed)[0] < end < _sun(thu)[0]
    # T1: the Trayodashi BEGINS AND ENDS ON WEDNESDAY (the Dwadashi is the tithi that spans Tuesday and Wednesday).
    assert start.date() == wed and end.date() == wed
    # The margins: Wednesday's sunrise is more than five hours after the start (5 h 25 m measured), and the end is more than
    # five hours after Wednesday's sunset (5 h 10 m measured); Thursday's sunrise is more than seven hours after the end.
    assert timedelta(hours=5) < _sun(wed)[0] - start < timedelta(hours=6)
    assert timedelta(hours=5) < end - _sun(wed)[1] < timedelta(hours=6)
    assert timedelta(hours=7) < _sun(thu)[0] - end < timedelta(hours=9)
    # The Dwadashi is the tithi at Tuesday's sunrise and ends the instant the Trayodashi starts: data, never printed.
    d_start, d_end = _bounds(start - timedelta(minutes=5), _DWADASHI)
    assert d_start < _sun(tue)[0] < d_end and abs((d_end - start).total_seconds()) <= 2
    # W1B's "computed here": Drik's printed times (the Dhanteras puja page, New Delhi, fetched 2026-12-23, HTTP 200: Trayodashi
    # "begins 01:03 AM" and "ends 10:49 PM" on 27 October; the day page prints "Tithi Trayodashi upto 10:49 PM") are earlier than the
    # site's by under two minutes. DATA only: the page prints neither time and does not say the two agree.
    drik_start, drik_end = _at(wed, 1, 3), _at(wed, 22, 49)
    assert timedelta(0) < start - drik_start < timedelta(minutes=2)
    assert timedelta(0) < end - drik_end < timedelta(minutes=2)
    # Drik's day pages for the neighbours (New Delhi, fetched 2026-12-23, HTTP 200) print "Tithi Dwadashi upto 01:03 AM" on 26 October
    # (the tithi at Tuesday's sunrise: the same instant as the start above) and "Tithi Chaturdashi upto 08:47 PM" on 28 October; the
    # site's instants are 57 s and 1 m 36 s later. DATA only: neither tithi's end is printed, and the Chaturdashi is never named.
    assert timedelta(0) < d_end - drik_start < timedelta(minutes=2)
    assert timedelta(0) < _bounds(_sun(thu)[0], _CHATURDASHI)[1] - _at(thu, 20, 47) < timedelta(minutes=2)
    # The tithi after the Trayodashi (Krishna Chaturdashi, index 28) holds Thursday's sunrise and is never named.
    assert _idx(end + timedelta(seconds=2)) == _CHATURDASHI and _idx(end - timedelta(seconds=2)) == _TRAYODASHI
    assert _sunrise_idx(thu) == _CHATURDASHI
    # The site's own sunrise and sunset (Drik's day page prints 06:29 AM and 05:40 PM, to the minute, fetched 2026-12-23).
    assert _sun(wed)[0].replace(second=0, microsecond=0) == _at(wed, 6, 29)
    assert _sun(wed)[1].replace(second=0, microsecond=0) == _at(wed, 17, 40)
    # CONTROL: other cities. Kolkata, Guwahati and Mumbai give the same Tuesday 26 / Wednesday 27 / Thursday 28, and exactly one
    # of their sunrises is inside the Trayodashi (so the "exactly one" holds in each).
    for where in (_KOLKATA, _GUWAHATI, _MUMBAI):
        assert (_sunrise_idx(tue, where), _sunrise_idx(wed, where), _sunrise_idx(thu, where)) == (26, 27, 28), where
        assert [d for d in days if start <= _sun(d, where)[0] <= end] == [wed], where
    # ... and the control is not vacuous: New Delhi's own Tuesday and Thursday sunrise tithis are NOT the Trayodashi.
    assert _sunrise_idx(tue) != _TRAYODASHI and _sunrise_idx(thu) != _TRAYODASHI


def test_dh_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move():
    wed = _wed()
    start, end = _dh_bounds()
    sunrise, sunset = _sun(wed)
    # "in the small hours of Wednesday, a little after midnight and well before Wednesday's sunrise": on Wednesday, after
    # midnight by under two hours, and at least five hours before sunrise.
    assert start.date() == wed and _at(wed, 0) < start <= _at(wed, 0) + timedelta(hours=2)
    assert sunrise - start >= timedelta(hours=5)
    assert _idx(start - timedelta(seconds=2)) == _DWADASHI and _idx(start + timedelta(seconds=2)) == _TRAYODASHI
    # "ending late on Wednesday evening, after Wednesday's sunset": on Wednesday, more than four hours after sunset and before
    # midnight.
    assert end.date() == wed and timedelta(hours=4) < end - sunset and end < _at(wed + timedelta(days=1), 0)
    assert _idx(end - timedelta(seconds=2)) == _TRAYODASHI and _idx(end + timedelta(seconds=2)) != _TRAYODASHI
    # "a little under 22 hours": at least 21 h 30 m and under 22 h.
    assert timedelta(hours=21, minutes=30) <= end - start < timedelta(hours=22)
    # The words, derived from the numbers, are the words the page and the FAQ print.
    sw, ew, dw = _start_words(start), _end_words(end), _duration_words(start, end)
    assert (sw, ew, dw) == ("the small hours of Wednesday, a little after midnight and well before Wednesday’s sunrise in New Delhi",
                            "late on Wednesday evening, after Wednesday’s sunset", "a little under 22 hours")
    assert f"reads the Trayodashi as beginning in {sw}, and ending {ew}, so it lasts {dw}." in W1
    a2 = _article().faqs[1]["a"].replace("'", "’")
    assert (f"reads the Trayodashi as beginning in {sw}, and ending {ew}, so it lasts {dw} (computed here, not taken from "
            "Drik Panchang)") in a2
    # The same ephemeris, to the second (the ONE place exact instants are pinned): Wed 01:04:00 -> Wed 22:50:22 IST.
    assert abs((start - datetime(2027, 10, 27, 1, 4, 0, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 10, 27, 22, 50, 22, tzinfo=_IST)).total_seconds()) <= 2
    # Controls: the words are DERIVED from the instants, so moving an instant across a bound moves the words and the
    # inequalities above go red. A page that kept these words while the ephemeris moved would be caught.
    assert _start_words(start + timedelta(hours=3)) == "the early morning of Wednesday, shortly before Wednesday’s sunrise in New Delhi"
    assert _start_words(start - timedelta(hours=2)).startswith("Tuesday evening, after Tuesday’s sunset")
    assert _start_words(_at(wed, 0) + timedelta(minutes=30)) == sw
    assert _start_words(sunrise + timedelta(hours=1)) == "Wednesday before sunset"
    assert not (sunrise - (start + timedelta(hours=3)) >= timedelta(hours=5))
    assert not (_at(wed, 0) < start - timedelta(hours=2) <= _at(wed, 0) + timedelta(hours=2))
    assert _end_words(end - timedelta(hours=6)) == "on Wednesday before Wednesday’s sunset"
    assert _end_words(sunset + timedelta(hours=1)) == "on Wednesday evening, just after Wednesday’s sunset"
    assert _end_words(sunset + timedelta(hours=3)) == "on Wednesday evening, more than two hours after Wednesday’s sunset"
    assert _end_words(end - timedelta(hours=1)) == "late on Wednesday evening, after Wednesday’s sunset"
    assert not (timedelta(hours=4) < (sunset + timedelta(hours=3)) - sunset)
    assert _duration_words(start, end + timedelta(hours=1)) == "over 22 hours"
    assert _duration_words(start, end - timedelta(hours=1)) == "under 21 hours"
    assert _duration_words(start, end - timedelta(minutes=30)) == "under 22 hours"
    assert not (timedelta(hours=21, minutes=30) <= (end + timedelta(hours=1)) - start < timedelta(hours=22))
    assert not (timedelta(hours=21, minutes=30) <= (end - timedelta(hours=1)) - start < timedelta(hours=22))


def test_dh_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these(client):
    html = _page(client)
    text = _html.unescape(_squash(_article_element(html)))
    template = _visible_template_text()
    assert re.search(r'<article[^>]*speakable-body', html)
    for sentence in SENTENCES:
        assert text.count(sentence) == 1, sentence
        assert template.count(sentence) == 1, sentence
    assert template.count(TIP) == 1 and text.count(TIP) == 1
    # The paragraphs, exactly and in order: the page has these 10 <p> and no other, each the whole of its own text.
    assert _paragraphs(client) == PARAS
    assert len(PARAS) == 10
    headings = [_html.unescape(_squash(h)).strip()
                for h in re.findall(r"<h2[^>]*>(.*?)</h2>", _article_element(html), flags=re.S)]
    assert headings == HEADINGS
    assert not re.search(r"<h[13-6]", _article_element(html))
    labels = [_html.unescape(_squash(h)).strip()
              for h in re.findall(r'<div class="callout-label">(.*?)</div>', _article_element(html), flags=re.S)]
    assert labels == list(LABELS)
    # Three callouts, with the classes the existing pages use and no new Tailwind class.
    classes = re.findall(r'<div class="(callout callout-[a-z]+)">', _article_element(html))
    assert classes == ["callout callout-insight", "callout callout-tip", "callout callout-classic"]
    # Order of the sentences along the page.
    order = [text.index(s) for s in (CI1, CI2, TIP, D2, R1, R2, W1, T1, M1, N1, C1)]
    assert order == sorted(order)
    # The date gate reads the page as strict, with the one date attributed.
    gate = _gate()
    assert gate.is_strict(Path(f"{SLUG}.html"))
    claims, unclaimed, _n, _bare = gate.collect_claims()
    mine = [c for c in claims if c.path.name == f"{SLUG}.html"]
    assert len(mine) == 1 and not [u for u in unclaimed if u.path.name == f"{SLUG}.html"]
    # lastmod header: a date on or after the day this slice landed (verify_learn_lastmod.py is the real gate).
    m = re.match(r"\{# lastmod: (\d{4}-\d{2}-\d{2}) #\}", _template_source())
    assert m and m.group(1) >= "2026-12-23"
    # The audit comment sits next to the dates, as a Jinja comment that never renders.
    src = " ".join(_template_source().split())
    assert "geoname-id 1261481" in src and "HTTP 200" in src and "FORBIDDEN" in src
    assert "geoname-id" not in text and "HTTP" not in text and "FORBIDDEN" not in text and "frontend-engineer" not in text
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph, or a dropped one, is red.
    assert (N1 + " More.") not in _paragraphs(client) and N1 in _paragraphs(client)
    assert _paragraphs(client).count(CI1) == 1 and _paragraphs(client).count(D2) == 1 and _paragraphs(client).count(N1) == 1


def test_dh_the_page_states_its_one_date_on_its_own_line_with_one_source():
    # The date gate attributes a date by its physical source line, so the ONE dated line names ONE source, carries ONE date, and
    # no other line carries an October date. Written as raw lines of the template (comments removed).
    lines = [ln.strip() for ln in _template_nocomment().splitlines() if "October" in ln]
    assert lines == [DATE_LINE], lines
    assert len(re.findall(r"\b\d{1,2} October 2027\b", lines[0])) == 1 and len(re.findall(r"\b20\d\d\b", lines[0])) == 1
    low = _html.unescape(lines[0]).lower()
    assert "dhanteras" in low and "drik panchang" in low
    # The only other sentence naming the festival (D2) carries no date on its line, so the gate reads no second claim from it.
    named = [ln for ln in _template_nocomment().splitlines() if "Dhanteras" in ln and "October" not in ln]
    assert len(named) == 1 and "Dhantrayodashi" in named[0]
    assert not re.search(r"\b20\d\d\b|\b\d{1,2} October\b", named[0]), named[0]
    # CI2 and every weekday-only sentence carry no date at all.
    for s in (CI2, R2B, R2C, W1, T1, C4, C5, D2):
        assert "October" not in s and not re.search(r"\b\d{1,2} \w+ 20\d\d\b", s), s
    assert "2027" not in CI2 and "2027" in C5  # C5's "carries 2027 only" is a year, not a dated claim
    # The sunrise-agreement sentence prints no date of its own: it is the line the gate must NOT read as a claim, so the page has no
    # ComputedSource phrase on it ("sunrise reckoning" is nowhere on the page).
    assert "sunrise reckoning" not in _visible_template_text().lower()
    # Control: the pattern catches a second dated line.
    assert len([ln for ln in (DATE_LINE + "\n" + DATE_LINE.replace("Wednesday, 27", "Thursday, 28")).splitlines() if "October" in ln]) == 2


def test_dh_the_date_gate_reads_the_date_from_the_registry_source_and_the_controls_turn_it_red(tmp_path, monkeypatch):
    gate = _gate()
    claims, unclaimed, _n, _bare = gate.collect_claims()
    mine = [c for c in claims if c.path.name == f"{SLUG}.html"]
    assert len(mine) == 1 and not [u for u in unclaimed if u.path.name == f"{SLUG}.html"]
    (wed,) = mine
    assert wed.source.kind == "registry" and wed.day == date(2027, 10, 27) and wed.weekday == "Wednesday"
    assert "dhanteras" in wed.text.lower()
    assert gate.gate_1_source_agreement(mine) == [] and gate.gate_2_weekday_agreement(mine) == []
    assert gate.gate_3_strict_attribution(mine) == []
    # NO ComputedSource was added for this slice: the Trayodashi agrees with the registry, so there is nothing to attribute to a
    # computation, and no phrase of the gate's phrase map mentions the Trayodashi or Dhanteras other than the registry's.
    computed = gate.computed_sources()
    assert not [k for k in computed if "trayodashi" in k.lower() or "dhanteras" in k.lower() or "dwadashi" in k.lower()], list(computed)
    by_lower = {k.lower(): v for k, v in gate.SOURCES.items()}
    assert by_lower["dhanteras"].kind == "registry" and by_lower["dhanteras"].key == "registry:dhanteras"
    # CONTROLS on a copy of the REAL page (gate.LEARN_DIR pointed at it), each of which must turn the gate red:
    real = _template_source()
    page = tmp_path / f"{SLUG}.html"
    monkeypatch.setattr(gate, "LEARN_DIR", tmp_path)

    def run(body: str):
        page.write_text(body, encoding="utf-8")
        return gate.collect_claims()[0]

    assert gate.gate_1_source_agreement(run(real)) == []
    # (a) the date moved to the next day: the registry source disagrees.
    assert real.count("Wednesday, 27 October") == 1
    assert gate.gate_1_source_agreement(run(real.replace("Wednesday, 27 October", "Thursday, 28 October")))
    # (b) the date moved to 26 October (the Dwadashi day).
    assert gate.gate_1_source_agreement(run(real.replace("Wednesday, 27 October", "Tuesday, 26 October")))
    # (c) the weekday changed, the date kept: Gate 2 sees the weekday disagree.
    assert gate.gate_2_weekday_agreement(run(real.replace("Wednesday, 27 October", "Thursday, 27 October")))
    # (d) the festival phrase dropped from the dated line: the date is no longer attributed (Gate 3).
    old = "<p>Drik Panchang (New Delhi) lists Dhanteras on"
    assert real.count(old) == 1
    assert gate.gate_3_strict_attribution(run(real.replace(old, "<p>Drik Panchang (New Delhi) lists the day on")))
    # (e) the year moved: the registry has no 2028 date for this reading of the line... it has one, 15 October 2028, so it disagrees.
    assert gate.gate_1_source_agreement(run(real.replace("27 October 2027", "27 October 2028")))
    # Control: the real page is clean again.
    assert gate.gate_3_strict_attribution(run(real)) == []


def test_dh_the_page_attributes_the_date_to_drik_agrees_with_the_sunrise_rule_and_claims_no_rule_for_drik(client):
    text = _text(client)
    visible, registry = _visible_template_text(), _registry_text()
    for s in (CI1, CI2, D2, R2C, W1B, T1, C4, C5, M1C, M1D):
        assert s in text, s
    assert text.count("Wednesday, 27 October 2027") == 1 and text.count("27 October") == 1
    assert text.count("sunrise rule") == 2 == CI2.count("sunrise rule") + R2C.count("sunrise rule")
    assert text.count("sunrise-rule") == 1 == C5.count("sunrise-rule")
    assert text.count("running at sunrise") == 1 == R2.count("running at sunrise")
    # The page says the sunrise rule "gives the same day" once (CI2) and never says "differ", "disagree", "two dates", never why
    # Drik lists anything, never "because", never calls Drik right or wrong, and never says Drik "uses"/"follows" anything.
    assert text.count("gives the same day") == 1 == CI2.count("gives the same day")
    # "differs by city" (C3) and "the difference between the longitudes" (R1C) are the only two; "disagree" is nowhere.
    assert text.lower().count("differs") == 1 == C3.lower().count("differs")
    assert text.lower().count("differ") == 2 == C3.lower().count("differ") + R1C.lower().count("differ") and "disagree" not in text.lower()
    assert "two dates" not in text and "both dates" not in text and "does not choose" not in text and "two sources" not in text
    assert text.lower().count("because") == 0 and visible.lower().count("because") == 0 and text.lower().count("why") == 0
    for body in (text, visible, registry):
        assert not re.search(DH_CLASSES["rule_claims"][0], body, re.IGNORECASE), body
        assert not re.search(r"drik[^.;]{0,40}\b(?:rule|reckon|chooses|counts|applies|uses|follows|wrong|right|correct|error)",
                             body, re.IGNORECASE), body
    # Drik's own claims are the Wednesday date, the tithi it prints and the two month names; the page says Drik LISTS the day and
    # NAMES the month, and never that Drik reckons by anything. The sunrise rule is the page's own ("This site's own ...").
    assert text.count("lists") == 2 == CI1.count("lists") + D2.count("lists")
    both = [x for x in re.split(r"(?<=\.)\s+", text) if "Drik" in x and "sunrise rule" in x]
    assert both == []
    assert "calendar follows" not in text and "more important" not in text and "spiritual" not in text and "mundane" not in text
    # Controls: the check does catch a rule given, and does not catch what the page says.
    for bad in ("so the sunrise rule says Wednesday", "Drik Panchang applies the sunrise rule", "a calendar that uses another test",
                "so Drik is wrong", "Drik is right", "the two sources differ", "this page does not choose", "the day you choose between",
                "Drik Panchang follows the pradosh rule"):
        assert re.search(DH_CLASSES["rule_claims"][0], bad, re.IGNORECASE), bad
    assert not re.search(DH_CLASSES["rule_claims"][0], " ".join((CI1, CI2, R2C, W1B, T1, D2, C4, C5, M1B, M1C, M1D)), re.IGNORECASE)
    # The corpus lines the page rests on, as printed (1-based line numbers in the module docstring; 0-based here).
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "Look at the sunrise to determine a Tithi." in ref[2378] and "span 2 civil days" in ref[2379]
    assert "changes by exactly 12°" in ref[2111] and "tithis 1–15 are Shukla" in ref[2119] and ref[2120].startswith("16–30 Krishna")
    assert "Krishna/Bahula" in ref[2118] and "waning" in ref[2119]
    # Rao Table 3: the Dwadasi row is the 12th tithi in the Shukla column and the 27th in the Krishna column, the Trayodasi row the
    # 13th and the 28th.
    assert ref[2126].startswith("| Shukla | Krishna | Name")
    assert ref[2139] == "| 12th | 27th | Dwadasi | Mercury |"
    assert ref[2140] == "| 13th | 28th | Trayodasi | Jupiter |"
    assert "lord" not in text.lower() and "Jupiter" not in text and "Jupiter" not in registry and "Mercury" not in text
    assert ref[2145].startswith("**Naming convention**") and "paksha first" in ref[2145]
    assert "A tithi can exceed 24 hours" in ref[2387]
    # R1/R1B/R2B: "the thirteenth tithi", "the 28th of the lunar month's 30 tithis" and "Trayodasi" are Table 3's row; "the twelfth
    # tithi" is the Dwadasi row.
    assert R1.startswith("Trayodashi is the thirteenth tithi") and "the 28th of the lunar month" in R1B and "spells it Trayodasi" in R1B
    assert "the twelfth tithi" in R2B


def test_dh_only_27_october_2027_and_these_digits_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        # One month name on the page, October, only ever after 27.
        assert set(_MONTHS.findall(body)) == {"October"}, where
        assert set(re.findall(r"\b(\d{1,2}) October\b", body)) == {"27"}, where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        assert not re.search(r"\d:\d\d|\b\d{1,2}\.\d{2}\b", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(minutes?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body.replace("28th", "")), where
        assert set(re.findall(r"\b(\d+) hours?\b", body)) <= {"22"}, where
        for other in ("26 October", "28 October", "29 October", "6 November", "7 November", "15 October", "16 October", "Monday",
                      "Thursday", "Friday", "Saturday", "Sunday"):
            assert other not in body, (where, other)
    # The digits: the date and the year, "12 degrees", "22 hours", "the 28th of the lunar month's 30 tithis"; nothing else.
    assert set(re.findall(r"\d+", text)) == {"27", "2027", "28", "12", "30", "22"}
    assert set(re.findall(r"\d+", template)) == {"27", "2027", "28", "12", "30", "22"}
    assert set(re.findall(r"\d+", registry)) == {"27", "2027", "22"}
    # The date is on the page once in the callout and nowhere else; "October" appears exactly once on the page.
    assert text.count("27 October") == 1 == template.count("27 October") and text.count("October") == 1 and template.count("October") == 1
    assert text.count("27 October 2027") == 1
    # "2027": the dated line and the closing callout's "carries 2027 only".
    assert text.count("2027") == 2 == template.count("2027")
    assert text.count("12 degrees") == 1 and text.count("22 hours") == 1 and text.count("28th") == 1 and text.count("30 tithis") == 1
    # The weekdays: Tuesday and Wednesday only; Tuesday only as a possessive in the sunrise sentence, never dated.
    assert {d for d in _WEEKDAYS if d in text} == {"Tuesday", "Wednesday"}
    assert {d for d in _WEEKDAYS if d in template} == {"Tuesday", "Wednesday"}
    assert {d for d in _WEEKDAYS if d in registry} == {"Tuesday", "Wednesday"}
    for body in (text, template):
        for day in ("Tuesday", "Wednesday"):
            assert body.count(day) == sum(s.count(day) for s in _PIECES), day
    assert re.findall(r"(Tuesday|Wednesday|Monday|Thursday), \d+ \w+ \d{4}", text) == ["Wednesday"]
    assert text.count("Tuesday") == 1 == R2B.count("Tuesday")
    # No clock time of any kind and no minute or second count: "midnight", "small hours" and "22 hours" are the only time words.
    assert "midnight" in text and "small hours" in text
    # Controls: the patterns catch what they forbid.
    assert set(re.findall(r"\d+", "27 October 2027 and 26 October")) == {"27", "2027", "26"}
    assert re.findall(r"\b(\d{1,2}) October\b", "26 October") == ["26"]
    assert _MONTHS.search("in March") and _MONTHS.search("27 October") and not _MONTHS.search("may differ")
    assert re.search(r"\d:\d\d", "at 01:04") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 5 pm", re.IGNORECASE)
    assert re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "the 27th") and not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "twenty-eighth")


def test_dh_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    # Computed from the pinned sentences, then pinned as literals so a miscount of either shows.
    expected = {"Dhanteras": 2, "Dhantrayodashi": 1, "Kartika": 2, "Ashwina": 1, "Trayodashi": 7, "Dwadashi": 1, "Trayodasi": 1,
                "Krishna": 4, "Tuesday": 1, "Wednesday": 11, "New Delhi": 7, "Drik Panchang": 7, "sunrise": 10, "sunset": 2,
                "tithi": 9, "festivals page": 2, "Panchang": 9, "panchang": 1, "classical": 3, "28th": 1, "rite": 1,
                "clock time": 1, "fortnight": 4, "sunrise rule": 2, "sunrise-rule": 1, "evening": 1, "Full Moon": 1, "New Moon": 1,
                "civil days": 1, "amanta": 3, "purnimanta": 2, "suklanta": 1, "midnight": 1, "small hours": 1, "lists": 2,
                "gives the same day": 1, "differs": 1, "differ": 2}
    for word, n in expected.items():
        assert sum(s.count(word) for s in _PIECES) == n, (word, sum(s.count(word) for s in _PIECES))
        assert text.count(word) == n, (word, text.count(word))
        assert template.count(word) == n, (word, template.count(word))
    # "Dhanteras" is the page's NAME: in CI1 and D2; the registry entry carries it in the title, the summary, the SEO fields and the
    # FAQs; "Dhantrayodashi" is the festival list's alternative name, said once (D2) and nowhere in the entry.
    assert text.count("Dhanteras") == 2 == CI1.count("Dhanteras") + D2.count("Dhanteras")
    assert "Dhanteras" in registry and "Dhantrayodashi" not in registry and text.count("Dhantrayodashi") == 1 == D2.count("Dhantrayodashi")
    # Kartika is named in CI1 and M1C only (both Drik's naming); Ashwina in M1C only (Drik's amanta name): no other month is named.
    assert text.count("Kartika") == 2 == CI1.count("Kartika") + M1C.count("Kartika")
    assert text.count("Ashwina") == 1 == M1C.count("Ashwina") and "Ashwina" not in registry
    assert "Kartika" in registry
    # Dwadashi is named in R2B only, with no date, link or detail; the tithi after the Trayodashi is never named.
    assert text.count("Dwadashi") == 1 == R2B.count("Dwadashi")
    assert "Chaturdashi" not in text and "Chaturdashi" not in registry
    assert "<a" not in re.search(r"<p>A tithi belongs.*?</p>", _template_nocomment(), flags=re.S).group(0)
    # "classical" is in R1B ("the classical table"), M1B ("the classical text") and M1D ("not a classical statement") only; the page
    # never says the site follows a classical rule.
    assert text.count("classical") == 3 == R1B.count("classical") + M1B.count("classical") + M1D.count("classical")
    assert "classical rule" not in text
    # "evening" is the end of the window only (W1), and "sunset" is the tip's and the end's anchor.
    assert text.count("evening") == 1 == W1.count("evening") and text.count("sunset") == 2 == TIP.count("sunset") + W1.count("sunset")
    # A stray extra mention fails the count rather than hiding.
    assert (text + " Dhanteras").count("Dhanteras") == 3 != 2
    # No other month name, no school, no deity, no sibling festival (the related slugs carry them).
    for word in ("Bhadrapada", "Chaitra", "Margashirsha", "Adhik", "adhika", "nija", "smarta", "vaishnava", "sect", "Vishnu", "Shiva",
                 "Ganesh", "Lakshmi", "Kubera", "Navratri", "Dussehra", "Diwali", "Karva", "Sharad", "Mahalaya", "Pitru", "Narak",
                 "Govardhan", "Chhoti", "Dhanvantari", "Yama", "Gujarat", "Maharashtra", "southern"):
        assert word not in text and word not in registry and word not in template, word
    # "Krishna" is the paksha's name here, in "Krishna Trayodashi" (CI1, R2B), "Krishna Dwadashi" (R2B) and "the waning, Krishna,
    # fortnight" (R1B): never a deity, which the banned-classes test catches by the lookahead.
    assert text.count("Krishna Trayodashi") == 2 and text.count("Krishna Dwadashi") == 1 and text.count("Krishna, fortnight") == 1


def test_dh_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        for cls, (rx, _positives) in DH_CLASSES.items():
            found = re.search(rx, body, re.IGNORECASE)
            assert not found, (where, cls, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
        found = DH_BAN.search(body)
        assert not found, (where, found.group(0))
        low = body.lower() + " "
        for name in _NAMES_ABSENT:
            assert name not in low, (where, name)
        # Only October, and only 27: the other months are caught by the months pattern too.
        assert not _MONTHS.search(body.replace("October", "")), where
    # The audit comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    src = _template_source()
    for word in ("Dhanvantari", "pradosh", "Lakshmi", "Kubera", "Diwali"):
        assert word in src and word not in rendered, word
    # Positive controls: every class catches every word it exists for.
    for cls, (rx, positives) in DH_CLASSES.items():
        assert len(positives) >= 15, cls
        for written in positives:
            assert re.search(rx, written, re.IGNORECASE), (cls, written)
            assert DH_BAN.search(written), (cls, written)
    # Survivor controls: the words the page DOES print trip no class, and each is printed on the page or the entry.
    whole = rendered + " " + registry
    for survivor in _SURVIVORS:
        assert not DH_BAN.search(survivor), survivor
        assert survivor.lower() in whole.lower(), survivor
    for sentence in SENTENCES + (TIP,) + LABELS + tuple(HEADINGS):
        assert not DH_BAN.search(sentence), sentence
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "ravine", "festival", "Moon", "Tuesday", "Wednesday", "Trayodashi", "Dwadashi", "civil days", "ephemeris",
                 "the sunrise rule gives the same day", "late on Wednesday evening", "a little under 22 hours", "28th", "Dhanteras 2027",
                 "message", "writer", "flourishing", "dependent", "the Full Moon", "Shukla", "waning", "fortnight", "midnight",
                 "a time that differs by city", "a local panchang", "suit any rite", "Kartika", "Ashwina", "Krishna Trayodashi",
                 "Krishna Dwadashi", "the waning, Krishna, fortnight", "which reckoning to follow", "purnimanta", "amanta", "suklanta",
                 "Trayodasi", "the small hours of Wednesday", "thirteenth", "twelfth"):
        assert not DH_BAN.search(safe), safe
    # Deliberate hazard probes: bare "Krishna" is banned, "Krishna Trayodashi" is not; "a rite" is banned, "suit any rite" is not.
    assert DH_BAN.search("Krishna") and not DH_BAN.search("Krishna Trayodashi") and DH_BAN.search("Krishna and the gopis")
    assert DH_BAN.search("a rite") and not DH_BAN.search("suit any rite") and DH_BAN.search("these rites suit it")
    assert DH_BAN.search("window of time") and not DH_BAN.search("window for any rite") and DH_BAN.search("thirteen diyas")
    assert not DH_BAN.search("thirteenth tithi") and DH_BAN.search("at the pradosh") and DH_BAN.search("the night")
    assert not DH_BAN.search("fortnight") and not DH_BAN.search("midnight") and DH_BAN.search("a little under 23 hours")
    assert DH_BAN.search("at 01:04") and DH_BAN.search("a few minutes") and DH_BAN.search("about an hour")
    # A constructed bad page: each of these, appended to a good sentence, is caught.
    for bad in ("Dhanvantari, the physician of the gods, is remembered.", "Buy metal, gold or silver.", "Light a yama deepam facing south.",
                "Thirteen diyas are lit.", "Kubera and Lakshmi are worshipped at pradosh.", "It is the first day of Diwali.",
                "It is the auspicious time to buy.", "The muhurat is short.", "Narak Chaturdashi follows.", "It begins at 01:04 IST.",
                "Thursday is the day after.", "In 2028 it is the sixteenth.", "The lord of the tithi is Jupiter.", "Drik is wrong.",
                "Drik Panchang uses the pradosh rule.", "It is kept every year.", "Ayurveda keeps it.", "Untimely death is averted.",
                "A puja and a vrat are kept.", "In Kolkata it is the same.", "It falls in the autumn.", "Avoid a wedding."):
        assert DH_BAN.search(CI2 + " " + bad), bad


def test_dh_the_month_names_are_drik_s_and_the_amanta_and_suklanta_fork_rests_on_the_corpus(client):
    text = _text(client)
    # M1B: the amanta and suklanta definitions are the corpus's (Rao Lessons #5, as vedic_reference.md L2408-2411); the page says
    # "the classical text calls suklanta" and attributes "purnimanta" to Drik, because the corpus has the word only in an editorial
    # heading (L2406) and an audit row (L2955), never in a source quotation.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "AMANTA and SUKLANTA" in ref[2407] and "AMANTA, new months starts just after AMAVASYA" in ref[2408]
    assert "SUKLANTA, month ends" in ref[2408] + " " + ref[2409] and "with end of SUKLA PAKSHA" in ref[2409]
    assert ref[2405].startswith("**Purnimanta vs amanta is a real, sourced fork**")
    assert M1B.startswith("In the amanta reckoning a month begins just after the New Moon")
    assert "which the classical text calls suklanta and Drik Panchang calls purnimanta" in M1B
    assert M1B.endswith("a month ends with the Shukla fortnight, at the Full Moon.")
    # M1C and M1D: the month names Kartika and Ashwina are DRIK's (its day page, New Delhi, fetched 2026-12-23: "Kartika
    # (Purnimanta)" and "Ashwina (Amanta)"). The page ATTRIBUTES them and the next sentence says they are not a classical statement.
    assert M1C == ("Drik Panchang names the month of this day Kartika in the purnimanta reckoning and Ashwina in the amanta "
                   "reckoning.")
    assert M1D.startswith("These are Drik Panchang’s names, not a classical statement")
    assert text.index(M1C) < text.index(M1D) and text.index(M1B) < text.index(M1C)
    # The page never says which reckoning to follow, never calls the amanta or purnimanta month by a classical voice, never says
    # "in every state" (Drik's festival page for Karva Chauth said that for ITS festival; nothing here was fetched for this day) and
    # never asserts a month name outside a sentence naming Drik.
    assert "does not say which reckoning to follow" in M1D
    assert "every state" not in text and "every state" not in _registry_text() and "Gujarat" not in text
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
    # Controls: "classical" is not said of Kartika, Ashwina or the purnimanta name.
    assert "classical" not in CI1 and "classical" not in M1C and "Kartika" not in M1B and "Ashwina" not in M1B
    assert "purnimanta" not in M1B.replace("Drik Panchang calls purnimanta", "")


def test_dh_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert 3 <= len(a.faqs) <= 4
    assert a.title == "Dhanteras 2027: Date and How the Day Is Reckoned"
    assert a.seo_title == "Dhanteras 2027: Wednesday, 27 October"
    assert a.seo_description == ("Dhanteras 2027: Drik Panchang lists Wednesday, 27 October, and the sunrise rule in New Delhi "
                                 "gives the same day. How the day is reckoned.")
    assert a.summary == ("Drik Panchang (New Delhi) lists Dhanteras on Wednesday, 27 October 2027; this site's own sunrise rule "
                         "for New Delhi gives the same day. This page states the date and how the sunrise rule is applied, with "
                         "no clock time and no window for any rite.")
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    # The related cards are the registry's own, each a page that exists, and NOT the older diwali-muhurat-2026 or karva-chauth-2026
    # pages (their copy is unsourced rite copy), NOT Navratri, NOT a puja or a Lakshmi page.
    # narak-chaturdashi-2027 is the fourth card since slice 31 (the inbound edge to the next 2027 page; the template is not edited).
    assert a.related == ("karva-chauth-2027", "diwali-2027", "sharad-purnima-2027", "narak-chaturdashi-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert not [s for s in a.related if s in ("karva-chauth-2026", "diwali-muhurat-2026") or s.startswith("navratri")
                or "lakshmi" in s or "puja" in s]
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # Appended after Karva Chauth 2027 (the registry order the festivals card depends on); Narak Chaturdashi 2027 was appended after
    # it, so this page is the SECOND-TO-LAST article. The stem "dhanteras" is nothing else's prefix, so `learn_article_for` finds this
    # page and no other.
    assert [x.slug for x in ARTICLES if x.slug.startswith("dhanteras")] == [SLUG]
    # Chhath Puja 2027 (slice 34) is now the LAST article: any "last", "second-to-last" or "before those" in the comment above
    # predates it, and the pins below are the authority.
    assert ARTICLES[-1].slug == "chhath-puja-2027"  # slice 34; every pin below shifted by one again
    assert ARTICLES[-2].slug == "bhai-dooj-2027"  # slice 33; every pin below shifted by one again
    assert ARTICLES[-3].slug == "govardhan-puja-2027"  # slice 32; every pin below shifted by one again
    assert ARTICLES[-4].slug == "narak-chaturdashi-2027"  # slice 31; the pins below shifted by one
    assert ARTICLES[-5] is a and ARTICLES[-6].slug == "karva-chauth-2027" and ARTICLES[-7].slug == "sharad-purnima-2027"
    assert ARTICLES[-8].slug == "mahalaya-amavasya-2027" and ARTICLES[-9].slug == "pitru-paksha-2027"
    assert len(ARTICLES) == 115
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence.
    row = next(f for f in FESTIVALS if f.slug == "dhanteras")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    # MEASURED 2026-12-23 after #2106: the row has 7 fragments (four fields split on . ; and the dash: 1 + 2 + 3 + 1); a row that
    # shrank would lower this floor on purpose. It was 18+ before the row was rewritten to Drik's attribution.
    assert n_sentences >= 7
    for word in ("dhanvantari", "kubera", "lakshmi", "yama", "untimely", "diya", "pradosh", "amrita", "ayurveda", "metal",
                 "first day of the diwali", "mercantile", "brass", "threshold", "churning", "jayanti"):
        assert word not in page, word
    # The registry's observance_window and rule are data here, never printed or repeated.
    assert row.observance_window == "Trayodashi tithi, as listed by Drik Panchang (New Delhi)"
    assert row.rule == "Kartika Krishna Trayodashi (purnimanta), as listed by Drik Panchang (New Delhi)"
    assert "observance_window" not in page and "kartika krishna trayodashi (purnimanta)" not in page and "dusk" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert not getattr(a, "llm_summary", "")
    # The registry copy was rewritten to Drik's attribution by #2106 (a #2087-style follow-up), not by this slice.
    assert row.note_en.startswith("Listed by Drik Panchang (New Delhi)")
    # Controls: a copied registry sentence would be caught by the comparison above.
    first = " ".join(re.split(r"(?<=[.;—।])\s+", row.significance)[0].lower().split())
    assert first and first in (first + " " + page)


def test_dh_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them(client):
    from astro_ai.learn_registry import ARTICLES

    a = _article()
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert (q1["q"], q2["q"], q3["q"]) == FAQ_Q
    # 1: the one date with its source and the same-day statement: CI1 and CI2.
    assert q1["a"] == (CI1 + " " + CI2).replace("’", "'")
    assert q1["a"].startswith(f"Drik Panchang (New Delhi) lists Dhanteras on {_day(_wed())}, in Kartika, Krishna Trayodashi.")
    # 2: the rule, the sunrise tithis, the window words, the source of the window and the one sunrise: R2, R2B, W1, T1.
    start, end = _dh_bounds()
    sw, ew, dw = _start_words(start), _end_words(end), _duration_words(start, end)
    assert q2["a"] == " ".join((R2, R2B[:-1] + ", the thirteenth.", W1[:-1] + " (computed here, not taken from Drik Panchang).",
                                T1)).replace("’", "'")
    assert (f"reads the Trayodashi as beginning in {sw}, and ending {ew}, so it lasts {dw} (computed here, not taken from Drik "
            "Panchang).").replace("’", "'") in q2["a"]
    assert q2["a"].startswith("A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days.")
    assert q2["a"].endswith("so Wednesday's is the only sunrise inside it.")
    assert "rule Drik" not in q2["a"] and "Drik Panchang applies" not in q2["a"] and "because" not in q2["a"]
    # 3: what the page does not give, in its own words (the page's closing callout, condensed).
    assert q3["a"] == " ".join((C1, C2, "This site has no sourced statement of any of these.", C4,
                                "The sunrise-rule placement on Wednesday, and the start and end of the Trayodashi, are this site’s "
                                "own computation.")).replace("’", "'")
    for f in a.faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        for other in ("2026", "2028", "26 October", "28 October", "Thursday", "Monday", "Sunday"):
            assert other not in both, other
        assert not DH_BAN.search(both.replace("'", "’")), (f["q"], DH_BAN.search(both.replace("'", "’")).group(0))
        assert set(re.findall(r"\d+", both)) <= {"2027", "27", "22"}, f["q"]
    # `because` appears nowhere in the entry.
    assert sum((f["q"] + " " + f["a"]).lower().count("because") for f in a.faqs) == 0
    # Textually distinct from every other article's FAQ answers, and from each other. FAQ 3 is worded differently from the Karva
    # Chauth and Sharad Purnima entries' FAQ 3 (their mutation anchors quote the opening sentences and must stay unique).
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not ({f["a"] for f in a.faqs} & others)
    assert len({f["a"] for f in a.faqs}) == len(a.faqs)
    kc = next(x for x in ARTICLES if x.slug == "karva-chauth-2027")
    assert not q3["a"].startswith("It does not describe what is kept on this day")
    assert not kc.faqs[2]["a"].startswith(q3["a"][:60]) and not q3["a"].startswith(kc.faqs[2]["a"][:60])
    # Controls: the distinctness test would catch a copied answer (Karva's FAQ 3 is the nearest neighbour).
    assert kc.faqs[2]["a"] not in {f["a"] for f in a.faqs}
    assert ({kc.faqs[2]["a"]} & others) and not ({kc.faqs[2]["a"]} & {f["a"] for f in a.faqs})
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


def test_dh_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Dhanteras 2027" in r.text
    # Control: the patch is live (a patched storage call raises), so a page that called it would have failed.
    with pytest.raises(AssertionError):
        storage.get("x")
    with pytest.raises(AssertionError):
        llm.generate_reading()


def test_dh_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 0
    # The links are the festivals page twice (D2, the closing callout) and the Panchang twice (the tip, the city sentence).
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 2
    assert 'href="/learn/' not in _template_nocomment() and "|safe" not in _template_source()
    low = html.lower()
    for word in ("diwali", "navratri", "karva", "sharad", "lakshmi", "kubera", "pitru", "dosh", "vivah", "muhurat", "remed",
                 "saturn", "jupiter", "manglik", "griha", "wedding", "gochar", "hartalika", "onam", "mahalaya", "vrat",
                 "diwali-muhurat-2026", "karva-chauth-2026"):
        assert word not in low, word


def test_dh_karva_links_here_the_edge_reaches_the_sitemap_the_index_and_there_is_no_shadow(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for, next_with_articles
    from astro_ai.learn_registry import get_article
    from astro_ai.routes import festivals as festivals_route

    kc = get_article("karva-chauth-2027")
    assert SLUG in kc.related and kc.related[-1] == SLUG
    assert kc.related == ("sharad-purnima-2027", "diwali-2027", "dussehra-2027", SLUG)
    # The inbound edge is a related card on Karva Chauth's page: a crawlable link, once, with no edit to its template.
    host = client.get("/learn/karva-chauth-2027/")
    assert host.status_code == 200 and host.text.count(f'href="/learn/{SLUG}/"') == 1
    kc_src = (_TEMPLATES / "karva-chauth-2027.html").read_text(encoding="utf-8")
    assert f'href="/learn/{SLUG}/"' not in kc_src and SLUG not in kc_src and kc_src.startswith("{# lastmod: 2026-12-23 #}")
    # Karva's page still names Dhanteras nowhere in its body (its own claims test pins the bans): the card renders outside <article>.
    host_text = _html.unescape(_squash(_article_element(host.text))).lower()
    assert "dhanteras" not in host_text and "dhanteras" not in re.sub(r"\{#.*?#\}", "", kc_src, flags=re.S).lower()
    # This page links to Karva Chauth 2027, Diwali, Sharad Purnima and (slice 31) Narak Chaturdashi as related cards, once each, and
    # not to the older pages. The Narak card renders OUTSIDE the <article>, so this page's own body still never names Narak (the
    # banned-classes test reads the <article> and this template's SOURCE, neither edited by slice 31).
    page = _page(client)
    for slug in ("karva-chauth-2027", "diwali-2027", "sharad-purnima-2027", "narak-chaturdashi-2027"):
        assert page.count(f'href="/learn/{slug}/"') == 1, slug
    assert "narak" not in _article_element(page).lower() and "narak" not in _template_nocomment().lower()
    assert "karva-chauth-2026" not in page and "diwali-muhurat-2026" not in page
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text
    # Controls: no other 2027 festival page's template was edited to link here.
    # #1636: the Diwali/Navratri host that links here once, on words it already printed, is left out of this loop.
    for other in ("dussehra-2027", "navratri-2027", "onam-2027", "pongal-2027", "krishna-janmashtami-2027",
                  "hartalika-teej-2027", "rishi-panchami-2027", "anant-chaturdashi-2027", "pitru-paksha-2027",
                  "mahalaya-amavasya-2027", "sharad-purnima-2027", "karva-chauth-2027", "karva-chauth-2026", "pitru-dosh",
                  "vivah-muhurat-2027"):
        assert f'href="/learn/{SLUG}/"' not in (_TEMPLATES / f"{other}.html").read_text(encoding="utf-8"), other
    # NO SHADOW (unlike Diwali and Karva Chauth, #1764): `learn_article_for` matches by slug prefix and returns the FIRST article, and
    # no older dhanteras page exists, so the /festivals card and the homepage strip link THIS page from the day it lands.
    row = next(f for f in FESTIVALS if f.slug == "dhanteras")
    assert learn_article_for(row).slug == SLUG
    assert get_article("dhanteras-2026") is None
    # /festivals cuts its cards to six months ahead, so the card for 27 October 2027 is on the page from late April 2027: `today`
    # is pinned, so the test does not depend on the date it runs. MEASURED (2026-12-23, today pinned to 2027-05-15): the card shows
    # the REGISTRY's day, "27 October 2027 · Wednesday", and links this page.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 5, 15))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2027-10-27" in r.text and f"/learn/{SLUG}/" in r.text
    flat = _flat(r.text)
    assert re.search(r"Dhanteras \(Dhantrayodashi\) धनतेरस \(धनत्रयोदशी\) .{0,40}?27 October 2027 · Wednesday", flat)
    assert "Read the full guide: Dhanteras 2027: Date and How the Day Is Reckoned" in flat
    # DATA FLAG 1 (resolved by #2106): the card carries the registry's Drik-attributed copy and its no-source observance line.
    assert row.observance in flat and row.significance in flat
    assert "Buying metal is the day's best-known custom" not in flat and "yama deepam" not in flat
    # The homepage "Coming up" strip uses the same helper. MEASURED (2026-12-23): from 1 August 2027 the order is (date, priority,
    # slug); Dussehra (2027-10-09) is the TWELFTH, Sharad Purnima (2027-10-14) the THIRTEENTH, Karva Chauth's page karva-chauth-2027
    # (2027-10-18; karva-chauth-2026 before #2123 made the lookup year-aware) the FOURTEENTH and THIS page (2027-10-27) the FIFTEENTH.
    strip14 = [(str(d), art.slug) for d, _f, art in next_with_articles(date(2027, 8, 1), 14)]
    assert strip14[-1] == ("2027-10-18", "karva-chauth-2027") and SLUG not in [s for _d, s in strip14]
    strip15 = [(str(d), art.slug) for d, _f, art in next_with_articles(date(2027, 8, 1), 15)]
    assert strip15[-4:] == [("2027-10-09", "dussehra-2027"), ("2027-10-14", "sharad-purnima-2027"),
                            ("2027-10-18", "karva-chauth-2027"), ("2027-10-27", SLUG)]
    # Year-blindness of the card, as for every festival: once 2027's day has passed the card carries 2028's date (15 October 2028)
    # and still links the 2027 page (the page says 2027 only), recorded as data.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 4, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2028-10-15" in r.text and "2027-10-27" not in r.text
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert f"/learn/{SLUG}/" not in r.text and row.dates[2028] == "2028-10-15"
    assert re.search(r"Dhanteras \(Dhantrayodashi\) धनतेरस \(धनत्रयोदशी\) .{0,40}?15 October 2028 · Sunday", _flat(r.text))
    # Control: the page itself prints neither of the other years' dates.
    body = _text(client)
    assert "2026" not in body and "2028" not in body and "15 October" not in body and "6 November" not in body


def test_dh_the_panchang_pages_show_the_trayodashi_at_sunrise_on_the_wednesday_and_the_registry_copy_as_it_ships(client):
    # DATA (measured 2026-12-23, New Delhi): /panchang/2027-10-27 reads Krishna Trayodashi at sunrise and carries the registry's
    # Drik-attributed note_en in its festival box (unsourced rite copy before #2106); the Tuesday reads Krishna Dwadashi and the
    # Thursday Krishna Chaturdashi at sunrise and carry no Dhanteras box. This page states the Wednesday and the Trayodashi, and none of the registry copy.
    tue = _flat(client.get("/panchang/2027-10-26?city=New Delhi").text)
    wed = _flat(client.get("/panchang/2027-10-27?city=New Delhi").text)
    thu = _flat(client.get("/panchang/2027-10-28?city=New Delhi").text)
    assert "Krishna Dwadashi at sunrise" in tue and "Krishna Trayodashi at sunrise" in wed and "Krishna Chaturdashi at sunrise" in thu
    assert "Dhanteras" in wed and "Dhanteras" not in tue and "Dhanteras" not in thu
    from astro_ai.festival_registry import FESTIVALS

    row_note = next(f for f in FESTIVALS if f.slug == "dhanteras").note_en
    assert row_note.startswith("Listed by Drik Panchang (New Delhi)")
    assert row_note in wed and row_note not in tue and row_note not in thu
    assert "Dhanvantari" not in wed
    # The same registry note_en ships to the emails and the rashifal prompt through FESTIVALS_BY_DATE (festivals.py); DATA.
    from astro_ai import festivals

    entries = festivals.FESTIVALS_BY_DATE[2027]["2027-10-27"]
    assert [e["slug"] for e in entries if e["slug"] == "dhanteras"] == ["dhanteras"]
    for day in ("2027-10-26", "2027-10-28"):
        assert day not in festivals.FESTIVALS_BY_DATE[2027] or not [
            e for e in festivals.FESTIVALS_BY_DATE[2027][day] if e["slug"] == "dhanteras"]
    # Controls: the page the new article describes is none of that copy.
    text = _text(client)
    assert "Dhanvantari" not in text and "metal" not in text and "Kubera" not in text and "diya" not in text.lower()


def test_dh_the_hero_is_three_gold_ticks_and_one_short_dark_bar_lying_across_only_the_middle_one(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert 'id="title-dh27"' in svg and 'id="desc-dh27"' in svg and 'aria-labelledby="title-dh27 desc-dh27"' in svg
    assert "Dhanteras 2027" in svg and "Karva" not in re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    assert "Diwali" not in svg and "Lakshmi" not in svg and "Dhanvantari" not in svg and "Sharad" not in re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    assert "<text" not in svg and "<image" not in svg and "<circle" not in svg and "<ellipse" not in svg
    # The header comment says what the picture is NOT.
    header = re.search(r"<!--(.*?)-->", svg, flags=re.S).group(1)
    assert "states no date, time or verdict" in " ".join(header.split())
    visible = re.sub(r"<!--.*?-->", "", svg, flags=re.S).lower()
    for word in ("flame", "lamp", "diya", "pot", "coin", "gold coin", "face", "figure", "star", "bow", "arrow", "deity", "text", "image",
                 "circle", "moon", "sun", "leaf", "grain", "wave", "thread", "knot", "idol", "bowl", "night", "disc", "vessel"):
        assert not re.search(rf"\b{word}\b", visible), word
    # Palette: only the three brand colours.
    colours = {c.upper() for c in re.findall(r"#[0-9a-fA-F]{6}\b", visible)}
    assert colours == {"#C8A44D", "#140F1C", "#FAF6EF"}, colours
    # Geometry, derived rather than typed: THREE gold vertical ticks (three sunrises) and one dark bar that begins BETWEEN the first
    # two and ends BETWEEN the last two (a span that holds exactly one sunrise, Wednesday's, with margin on both sides).
    ticks = [tuple(map(float, m)) for m in re.findall(r'<path d="M(-?\d+\.?\d*) (-?\d+\.?\d*)L(-?\d+\.?\d*) (-?\d+\.?\d*)"', svg)]
    assert len(ticks) == 3 and len(re.findall(r"<path ", svg)) == 3
    for x1, y1, x2, y2 in ticks:
        assert x1 == x2 and y1 != y2  # vertical
    ticks.sort()
    (t1, ya1, _a, yb1), (t2, ya2, _b, yb2), (t3, ya3, _c, yb3) = ticks
    assert t1 < t2 < t3 and (ya1, yb1) == (ya2, yb2) == (ya3, yb3)  # the same span, side by side
    gold = re.search(r'<g fill="none" stroke="#C8A44D" stroke-width="(\d+\.?\d*)"', svg)
    assert gold and svg.count('stroke="#C8A44D"') == 1
    half = float(gold.group(1)) / 2
    assert float(gold.group(1)) <= 6  # thin
    bars = re.findall(r'<rect x="(\d+\.?\d*)" y="(\d+\.?\d*)" width="(\d+\.?\d*)" height="(\d+\.?\d*)"[^>]*fill="#140F1C"', svg)
    assert len(bars) == 1
    bx, by, bw, bh = map(float, bars[0])
    assert bx > t1 + half + 20  # begins well right of the FIRST tick, clear of its stroke
    assert bx < t2 - half - 20  # and well left of the middle one: it begins between them
    assert bx + bw > t2 + half + 10  # ends clear of the middle tick's stroke ...
    assert bx + bw < t3 - half - 20  # ... and well short of the THIRD tick: only the middle tick is inside
    top, bottom = min(ya1, yb1), max(ya1, yb1)
    assert top < by and by + bh < bottom  # the bar sits inside the ticks' span
    assert bw > bh  # a bar, not a square or a disc
    assert f'rx="{bh / 2:g}"' in svg  # fully rounded ends
    # Controls: a bar that starts at a tick, covers two ticks, or ends before the middle tick, would fail the checks above.
    def begins_ok(x):
        return t1 + half + 20 < x < t2 - half - 20

    def ends_ok(e):
        return t2 + half + 10 < e < t3 - half - 20

    assert begins_ok(bx) and not begins_ok(t1) and not begins_ok(t2) and not begins_ok(t2 + 10)
    assert ends_ok(bx + bw) and not ends_ok(t2) and not ends_ok(t3) and not ends_ok(bx + 10) and not ends_ok(t3 + bw)
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)
    assert client.get(f"/static/learn/{SLUG}/hero.svg").status_code == 200


def test_dh_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # The page asserts no rule of its own for the festival because knowledge/*.md has none: a zero for the TERMS, not the concept,
    # and data/ was absent (scripts/corpus_search.py --absent could not run), so this is against the 11 knowledge/*.md files only.
    # When a source lands this turns red and the page's claim that it gives the Wednesday as Drik's is to be revisited, not edited
    # around.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\bdhantrayodashi", r"\bdhanvantari", r"\bdhanwantari", r"\bpradosh", r"\btrayodashi", r"\bkubera", r"\bdiya\b",
                 r"\bashwina?\b", r"\bdeepam", r"\bkaumudi", r"\bnarak\b", r"\bgovardhan", r"\bdiwali", r"\bdeepavali",
                 r"\bkarva", r"\bnavratri", r"\bdussehra", r"\bsharad", r"\bmahalaya"):
        assert not re.search(term, whole), term
    # "Dhanteras" is on exactly ONE line (L3117), an audit row that says it is UNSOURCED (absent): not a source.
    hits = [(n, ln) for n, ln in enumerate((_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines(), 1)
            if re.search(r"\bdhanteras\b", ln, re.I)]
    assert len(re.findall(r"\bdhanteras\b", whole)) == 1 and [n for n, _ in hits] == [3117]
    assert "UNSOURCED" in hits[0][1] and "0 hits" in hits[0][1]
    # "Kartika" is on exactly ONE line (L3111, three mentions in the Chaturmas row: a Raman marriage and house-building month list),
    # never for this day.
    assert len(re.findall(r"\bkartika\b", whole)) == 3 and len([ln for ln in whole.splitlines() if re.search(r"\bkartika\b", ln)]) == 1
    # "Purnimanta" is in the corpus only in an editorial heading (L2406), an audit row (L2955) and the #2133 derived addendum (L3568+,
    # not a quoted source), never in a quoted source.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    assert len(re.findall(r"\bpurnimanta\b", whole)) == 3 and "**Purnimanta vs amanta is a real, sourced fork**" in ref
    # Table 3 (the Dwadasi and Trayodasi rows: the corpus's spelling, one hit each), the sunrise rule and the 12 degree definition.
    assert "| 12th | 27th | Dwadasi | Mercury |" in ref and "| 13th | 28th | Trayodasi | Jupiter |" in ref
    assert len(re.findall(r"\btrayodasi\b", whole)) == 1 and len(re.findall(r"\bdwadasi\b", whole)) == 1
    assert "Look at the sunrise to determine a Tithi." in ref and "a Tithi may span 2 civil days" in ref
    assert "paksha first, then tithi name" in ref and "tithis 1–15 are Shukla and\n16–30 Krishna" in ref
    assert "A tithi can exceed 24 hours" in ref and "changes by exactly 12°" in ref
    assert "AMANTA and SUKLANTA" in ref and "In\n> AMANTA, new months starts just after AMAVASYA" in ref
    # Controls: the scan does find terms that ARE there.
    assert any("tithi" in t for t in texts) and any("amanta" in t for t in texts) and any("dwadasi" in t for t in texts)
    assert re.search(r"\bpitru dosh\b", whole) and re.search(r"\bpitris\b", whole) and re.search(r"\bsuklanta\b", whole)
