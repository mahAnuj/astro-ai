"""#2048 (slice 32): /learn/govardhan-puja-2027/ states ONE date for Govardhan Puja 2027, Saturday 30 October 2027 (Drik Panchang,
New Delhi; the registry's `govardhan-puja` row, "Kartika Shukla Pratipada"), says that this site's own sunrise rule for New Delhi
gives the SAME day, how the sunrise rule is applied (Amavasya at Friday's sunrise, Pratipada at Saturday's, exactly one sunrise
inside it), the window of the Pratipada in WORDS only, the month name Drik prints for the day (Kartika, the same in both
reckonings), and nothing else.

THE FINDING (#2048), recorded, never printed as a claim: in 2027 the registry's day and this site's sunrise rule AGREE. Krishna
Amavasya (0-based `chart._tithi_at` index 29) is running at Friday's New Delhi sunrise and Shukla Pratipada (index 0) at Saturday's,
with exactly ONE sunrise inside it: the Pratipada runs Friday 2027-10-29 19:06:35 to Saturday 2027-10-30 17:52:24 IST (22 h 45 m
49 s), so it BEGINS ON FRIDAY AND ENDS ON SATURDAY, the start 1 h 27 m 35 s after Friday's sunset 17:39:00 (before midnight) and the
end 14 m 13 s after Saturday's sunset 17:38:11. The end is THE TIGHTEST MARGIN on the page (the words are "just after", pinned as
0 < end - sunset <= 30 min); the duration is "more than 22 hours", pinned as [22 h, 23 h), 45 m 49 s over the lower bound and 14 m
11 s under the upper one. Kolkata, Mumbai and Guwahati give the same 29 / 0 / 1.

THE 2026 / 2028 DATA (pinned, never printed; the page is 2027-only and says "every year" nowhere): in 2026 the registry day
2026-11-10 is the sunrise-Pratipada day (agreement). In 2028 they DISAGREE: the registry (Drik) lists 2028-10-18, but the
Pratipada runs 2028-10-18 08:26 to 2028-10-19 05:01 IST, BEFORE Wednesday's and Thursday's sunrises (06:23, 06:24): it contains no
sunrise at all (kshaya), 2028-10-18's sunrise tithi is Amavasya and 2028-10-19's is Dwitiya, so the sunrise rule has no Pratipada
day that year. #2132: chief ruled to keep Drik's date and disclose it in the registry row (docs/decisions/2026-12-26-2132-govardhan-2028-drik-date-disclosed.md,
docs/decisions/2026-12-23-2048-govardhan-puja-2027.md); verify_lunar_observances Gate D prints 'shares 2028-10-18: amavasya-2028-10-18 + govardhan-puja' and stays green.

Because the two sources agree in 2027 there is no second date: the page prints "30 October 2027" ONCE, on its own physical line,
attributed to Drik Panchang, and the date gate reads it against the registry's `govardhan-puja` source. NO ComputedSource key is
added to scripts/verify_learn_article_dates.py (HAND_ALIASES has no Govardhan alias; Drik's own aliases Annakut, Bali Pratipada,
Dyuta Krida and Gujarati New Year may not appear on any line, pinned).

Drik Panchang, New Delhi (geoname-id 1261481), fetched 2026-12-23 (all HTTP 200): the October 2027 month page prints "Govardhan
Puja / October 30, 2027, Saturday / Kartika, Shukla Pratipada"; the day pages print sunrise 06:31 / 06:31 / 06:32 AM and sunset
05:39 / 05:38 / 05:37 PM for 29, 30 and 31 October, "Tithi Amavasya upto 07:05 PM" (29), "Tithi Pratipada upto 05:51 PM" (30),
"Tithi Dwitiya upto 05:12 PM" (31), and for the 29th "Kartika - Purnimanta, Ashwina - Amanta", for the 30th and 31st "Kartika -
Purnimanta, Kartika - Amanta". The festival's OWN page (festivals/govardhan-puja/govardhan-puja-date-time.html, HTTP 200, unlike
Narak's 404) prints "Pratipada Tithi Begins - 07:05 PM on Oct 29, 2027 / Ends - 05:51 PM on Oct 30, 2027", a Pratahkala muhurat
06:31-08:45 AM, a Sayankala muhurat 03:25-05:38 PM and a note that the day "might fall one day earlier, on the Amavasya day"
depending on when the Pratipada begins. ALL of that is DATA here and NONE of it is printed: the page claims no rule for Drik (that
conditional is a placement rule the corpus cannot source), no muhurat and no clock time; the site's instants are 1 m 35 s (start)
and 1 m 24 s (end) LATER than Drik's printed minutes.

The Friday 19:06 start is the SAME instant the Diwali page's Amavasya ends ("ending in the early evening on Friday, after sunset",
/learn/diwali-2027/): derived and compared within 2 s below; no shared helper module.

Corpus (src/astro_ai/knowledge/vedic_reference.md, 11 files; data/ was ABSENT, so every absence is against knowledge/*.md only and
scripts/corpus_search.py --absent could not run): a tithi is a 12 degree change L2108-2112; tithis 1-30, Shukla 1-15, Krishna 16-30
L2114-2121; Table 3 Pratipada "| 1st | 16th | Pratipat / Pratipada / Padyami | Sun |" L2129 (the lord is never printed) and
"| — | 30th | Amavasya (New Moon) | Rahu |" L2144; paksha-first naming L2146-2147; the sunrise rule and "a Tithi may span 2 civil
days" L2379-2384, a tithi can exceed 24 hours L2388; amanta and suklanta L2406-2411, amanta month naming L2415-2417. The word-bounded
hits in knowledge/*.md are 0 for Govardhan, Annakut, Bali, Gujarat, Braj and Kartik; Pratipada, Pratipat and Padyami are on ONE
line (L2129); "Kartika" is on ONE line (L3111, a Raman month list); "Indra" is on 12 lines (nakshatra and graha deities,
grahas.md L121-122 and vedic_reference.md), none about this festival.

[UNSOURCED-derived]: M1E ("On this site’s reading of the two month-end conventions, the waxing fortnight carries the same month name under both counts, so Kartika Shukla Pratipada is the
same tithi under either.") is DERIVED from Drik's own two month listings for the 30th and 31st (Kartika in both) and from the
corpus's two reckonings; no corpus line states the purnimanta naming rule, so the sentence is the site's own and the template's
audit comment says so. The page NEVER prints Ashwina (Friday's amanta month) and never says which reckoning to follow (none is
needed).

DATA FLAGS, pinned and never printed: (1) the registry row's old copy (Krishna lifting the hill, Annakut, cowdung, parikrama, the
shila, "the day after Diwali", "in Gujarat it begins the new year") was wholly unsourced and was replaced in this slice by Drik's
attribution and a no-source line (tests/test_festival_copy_2048_govardhan.py); the new copy ships to /panchang (note_en), the emails
and the rashifal prompt, and significance and observance to /festivals, and none of it is on this page (pinned sentence by
sentence). (2) NO SHADOW: `learn_article_for` returns the first article whose slug starts "govardhan-puja-", which is THIS page, so
the /festivals card and the homepage "Coming up" strip link it from the day it lands (pinned, with the measured strip length), and the
card is year-blind (a 2028 card still links the 2027 page; pinned as data). The ban list below is class by class, each class with
positive controls and each word the page DOES print with a survivor control.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "govardhan-puja-2027"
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
_PRATIPADA, _DWITIYA, _AMAVASYA = 0, 1, 29  # 0-based `chart._tithi_at` index; the names are asserted below

# ======================================================================================================================
# THE TEMPLATE CONTRACT (this block is the spec the page is written to). The page's sentences, verbatim (typographic
# apostrophes, as the page renders them; inline tags <strong>, <em>, <a> removed). Each is the WHOLE text of its own <p>, or one
# of several sentences of a <p> as PARAS shows; each is printed exactly once.
# ======================================================================================================================
LABELS = ("In short", "Sunrise in YOUR city", "What this page does not give")
HEADINGS = ["The date, and where it comes from", "How the day is reckoned", "The month of this day"]
CI1 = "Drik Panchang (New Delhi) lists Govardhan Puja on Saturday, 30 October 2027, in Kartika, Shukla Pratipada."
CI2 = "This site’s own sunrise rule, applied for New Delhi, gives the same day."
TIP = ("A tithi starts and ends at a clock time, and sunrise moves a little from city to city. Open the Panchang and use "
       "its Change city box to see sunrise and sunset for your city and any date you choose.")
D2 = "This site’s festivals page lists the same day as Govardhan Puja, as Drik Panchang does."
R1 = "Pratipada is the first tithi of the waxing, Shukla, fortnight."
R1B = "In the classical table, which numbers the 30 tithis of a lunar month from the waxing fortnight, it is the 1st."
R1C = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly 12 "
       "degrees.")
R2 = "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
R2B = ("By that rule, in New Delhi the tithi at Friday’s sunrise is Krishna Amavasya, the 30th and last tithi of the classical "
       "table, and at Saturday’s sunrise it is Shukla Pratipada, the 1st.")
R2C = "So by the sunrise rule, the Pratipada tithi falls on Saturday in New Delhi."
W1 = ("This site’s ephemeris reads the Pratipada as beginning in the evening on Friday, after Friday’s sunset, and ending on "
      "Saturday evening, just after Saturday’s sunset, so it lasts more than 22 hours.")
W1B = "These times are computed here, not taken from Drik Panchang."
T1 = "The Pratipada begins on Friday and ends on Saturday, so Saturday’s is the only sunrise inside it."
M1 = "A lunar month can be reckoned in two ways."
M1B = ("In the amanta reckoning a month begins just after the New Moon; in the other, which the reference text this site draws on calls suklanta "
       "and Drik Panchang calls purnimanta, a month ends with the Shukla fortnight, at the Full Moon.")
M1C = "Drik Panchang names the month of this day Kartika in both the purnimanta and the amanta reckoning."
M1D = "These are Drik Panchang’s names, not a classical statement."
M1E = ("On this site’s reading of the two month-end conventions, the waxing fortnight carries the same month name under both counts, so Kartika Shukla Pratipada is the same tithi under "
       "either.")
N1 = "This page reads New Delhi only; for another city, use the Panchang."
C1 = "It does not explain what the festival is, what is done on it, or how it relates to the days around it."
C2 = "It does not say which hours of any day suit any rite."
C3 = ("This site has no sourced statement of any of these, and a time that differs by city is better read from a local "
      "panchang than from a general page.")
C4 = "The Saturday date is Drik Panchang’s for New Delhi."
C5 = ("The sunrise-rule placement on Saturday, and the start and end of the Pratipada, are this site’s own computation, and "
      "the page carries 2027 only.")
C6 = "For the other dates this site tracks, see the festivals page."
CLOSE = " ".join((C1, C2, C3, C4, C5, C6))
# The paragraphs of the <article>, in order: nothing else is a <p>. Each is the WHOLE text of its own paragraph.
PARAS = [CI1, CI2, TIP, D2, " ".join((R1, R1B, R1C)), " ".join((R2, R2B, R2C)), " ".join((W1, W1B, T1)),
         " ".join((M1, M1B, M1C, M1D, M1E)), N1, CLOSE]
SENTENCES = (CI1, CI2, D2, R1, R1B, R1C, R2, R2B, R2C, W1, W1B, T1, M1, M1B, M1C, M1D, M1E, N1, C1, C2, C3, C4, C5, C6)
_PIECES = SENTENCES + (TIP,) + LABELS + tuple(HEADINGS)
# The raw template line the date gate reads (comments removed): the ONE dated line, on its own physical line.
DATE_LINE = ('<p>Drik Panchang (New Delhi) lists Govardhan Puja on <strong>Saturday, 30 October 2027</strong>, in Kartika, '
             'Shukla Pratipada.</p>')
# The registry entry's FAQ answers are these sentences with straight apostrophes.
FAQ_Q = ("When is Govardhan Puja in 2027?", "Why is Govardhan Puja 2027 on a Saturday?", "What does this page not give?")
# The rest of the contract, as structure (asserted below): three callouts (In short, Sunrise in YOUR city, What this page does not
# give; classes callout callout-insight / callout-tip / callout-classic), the three H2s above in that order, the paragraph list
# PARAS, links /festivals twice (D2, C6) and /panchang twice (TIP, N1), no external link, no |safe, no /learn link in the body.
# Hero contract (asserted below): three gold vertical ticks (the Friday, Saturday and Sunday sunrises), one short dark rounded bar
# lying across ONLY the middle one, to scale (it begins 12.6 h after the first tick and ends 35.4 h after it); ids title-gv27 /
# desc-gv27; "Govardhan Puja 2027" in the title.

_MONTHS = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# The ban list, class by class. Adapted from the Narak Chaturdashi page's, never loosened except where this page PRINTS the word
# (the festival's own name "Govardhan Puja", "Pratipada", "Amavasya" as "Krishna Amavasya", the weekdays Friday and Saturday, the date
# 30 October and the ordinals 1st and 30th), each with survivor controls. Words the page does not print stay banned.
GV_CLASSES = {
    # rites, worship, giving, fasting, bathing: "rite" is printed in "suit any rite" (page and FAQ 3) and "window for any rite" (the
    # entry's summary) only; "Puja" only inside the festival's name
    "ritual": (
        r"(?<!suit any )(?<!window for any )\brites?\b|\britual|(?<!govardhan )\bpuja\b|\bpooja|\bpujan|\bvrat\b|\bvrata\b"
        r"|\bfast(?:s|ed|ing)?\b|\bworship|\bprayer|\bpray\b|\bmantra|\bceremon|\bsnan|\bdaan|\bdan\b|\bcharity|\bdonat|\bgift"
        r"|\boffer|\bbath|\baarti|\bbhog|\bprasad|\bkatha|\bvow|\binvok|\bdevotee|\bdevotion|\bsacred|\bholy|\bhoma|\bhavan"
        r"|\bkeeps? a\b|\bpilgrim|\bpuran|\bstor(?:y|ies)\b|\bhonou?r|\bcelebrat|\bobserv|\bperform|\bkept\b|\bkeep\b",
        ("the rite", "rites", "a rite is kept", "ritual", "puja", "Pooja", "pujan", "Annakut puja", "vrat", "vrata", "a fast",
         "fasting", "worship", "a prayer", "a mantra", "a ceremony", "snan", "daan", "charity", "a donation", "a gift",
         "an offering", "a bath", "aarti", "prasad", "the katha", "a vow", "invoked", "devotees", "a sacred", "a holy",
         "celebrated", "observed", "performed", "is kept", "to keep"),
    ),
    # food, cleaning, the household and the body: every word the old registry copy and the Drik festival page reach for
    "household": (
        r"\boil\b|\bmassage|\babhyang|\bubtan|\bhaldi|\bflowers?\b|\bgrass\b|\bcourtyard|\bdecorat|\bgarland|\bearth\b|\bclay\b"
        r"|\bsesame|\bcoconut|\bwash|\bscrub|\bbathing|\bpre-?dawn|\bbefore (?:dawn|sunrise|daybreak)|\bdaybreak|\bbrahma"
        r"|\bhaircut|\bfood\b|\bmeals?\b|\bfeed|\bfeast|\bscent|\bperfume|\bclean|\bfinished for|\bhouse\b|\bhome\b|\bhousehold"
        r"|\bthreshold|\bdoorway|\bkitchen|\bsweets?\b|\bgrains?\b|\brice\b|\bmilk\b|\bghee\b",
        ("oil", "an oil bath", "massage", "abhyanga", "ubtan", "haldi", "flowers", "grass", "the courtyard", "decorated", "garlanded",
         "earth", "clay", "sesame", "coconut oil", "wash", "scrub", "bathing", "pre-dawn", "predawn", "before dawn",
         "before sunrise", "Brahma muhurta", "a haircut", "light food", "the meal", "feeding", "a feast", "perfume",
         "clean the house", "the household", "the threshold", "the kitchen", "sweets", "rice", "milk"),
    ),
    # the neighbouring days' stories and names (none is on this page; Narak is the PREVIOUS slice's festival)
    "narak_story": (
        r"\bnarak|\bsatyabhama|\bsixteen|\b16,?000|\bthousand|\bgang(?:a|es)\b|\bhanuman|\bkali\b|\broop\b|\bchaudas|\bdemon"
        r"|\basura|\brakshas|\bslew|\bslain|\bslay|\bkill|\bdefeat|\bvictor|\bcaptive|\bprincess|\bhell\b|\bunderworld|\bevil"
        r"|\bdarkness|\bhusband|\bwives|\bbhumi|\byamuna|\bsister|\bbrother|\btilak",
        ("Narakasura", "Naraka", "Narak Chaturdashi", "Narak the demon", "Satyabhama", "sixteen thousand", "16,000", "a thousand",
         "the Ganga", "Ganges", "Hanuman", "Kali", "Kali Puja", "Roop Chaudas", "Kali Chaudas", "a demon", "the asura", "killed",
         "slain", "the victory", "captives", "the princesses", "hell", "evil", "darkness", "her husband", "the wives", "Yamuna",
         "a sister", "her brother", "tilak"),
    ),
    # the physician, the churning and the health reading (Dhanteras's words; all 0 hits against this day in knowledge/*.md)
    "dhanvantari_health": (
        r"\bdhanvantari|\bdhanwantari|\bdhanvantri|\bayurved|\bamrit|\bchurning|\bocean|\bsamudra|\bmanthan|\bphysician"
        r"|\bhealth|\bhealing|\bhealer|\bmedicine|\bmedical|\belixir|\bnectar|\bjayanti|\bwellbeing|\bwell-being|\bdisease",
        ("Dhanvantari", "Dhanwantari", "Ayurveda", "Ayurvedic", "amrit", "amrita", "the churning", "of the ocean", "Samudra manthan",
         "the physician", "health", "healing", "a healer", "medicine", "medical", "an elixir", "nectar", "Dhanvantari Jayanti",
         "wellbeing", "well-being", "disease", "the physician of the gods"),
    ),
    # metal, buying, wealth, accounts (the Diwali week's money words)
    "metal_wealth": (
        r"\bmetals?\b|\bgold|\bsilver|\bbrass|\bsteel|\bcopper|\bvessels?\b|\butensil|\bjewel|\bcoins?\b|\bbuy|\bbought"
        r"|\bpurchas|\bshopping|\bwealth|\bmoney|\bdhan\b|\bprosper|\binvest|\bmercantile|\bmerchant|\btrade\b|\btrader"
        r"|\bchopda|\baccount books|\bfortune|\brich|\bfinanc|\bcash\b|\bmarket|\bbusiness|\bnew books",
        ("buy metal", "metal", "gold", "silver", "brass", "steel", "copper", "a new vessel", "utensils", "jewellery", "coins",
         "buying", "bought", "a purchase", "shopping", "wealth", "money", "the dhan of the name", "prosperity", "invest",
         "mercantile", "merchants", "trade", "traders", "chopda", "account books", "fortune", "financial", "cash", "the market",
         "business", "new books"),
    ),
    # lamps, Yama, the south and the threshold
    "diya_yama": (
        r"\bdiyas?\b|\bdeepam|\bdeepak|\bdipak|\bdipdan|\blamps?\b|\blit\b|\blight(?:s|ed)?\b|\byama\b|\byam\b|\bsouth|\buntimely"
        r"|\bdeath|\bdie\b|\bthreshold|\bdoor|\bnightfall|\bthirteen\b|\bfourteen\b|\bfacing\b|\bprotect|\bsafety|\bshelter",
        ("a diya", "diyas", "yama deepam", "deepak", "dipdan", "lamps", "a lamp is lit", "lit", "lights", "light a lamp", "Yama",
         "Yam", "the Yama deepak", "facing south", "south", "untimely death", "death", "the threshold", "the door", "nightfall",
         "fourteen diyas", "thirteen diyas", "protection", "safety", "the doorstep", "shelter"),
    ),
    # deities, lords and Krishna as a person (the paksha-and-tithi name "Krishna Amavasya" is the one exempt use)
    "lakshmi_kubera": (
        r"\blakshmi|\blaxmi|\bkubera|\bkuber\b|\bganesh|\bganapati|\bvishnu|\bnarayan|\bgoddess|\bdeit|\bgod\b|\bgods\b|\blord"
        r"|\bkrishna(?!\s+amavasya\b)|\bmata\b|\bmaa\b|\bdevi\b|\bdeva\b|\bshiv|\bdurga|\bkalika|\bindra|\bvamana|\bbali\b|\brama\b",
        ("Lakshmi", "Laxmi", "Kubera", "Kuber", "Ganesha", "Ganapati", "Vishnu", "Narayan", "the goddess", "a deity", "a god",
         "the gods", "the lord of the day", "Lord Krishna", "Krishna", "Krishna Pratipada", "Krishna and the hill",
         "Krishna Dwadashi", "Mata", "Maa", "Devi", "Deva", "Shiva", "Durga", "Kalika", "Indra", "Vamana", "Bali", "Rama"),
    ),
    # the pradosh window, the muhurat and every other part of the day
    "pradosh_muhurat": (
        r"\bpradosh|\bpradosha|\bmuhurt|\bmuhurat|\bdusk|\btwilight|\bvrishabha|\bsthir|\blagna|\babhijit|\bchoghadiya|\bhora\b"
        r"|\bmadhyahn|\baparahn|\bnoon\b|\bforenoon|\bmidday|\bmorning|\bafternoon|\bdawn|\bprevailing|\bprevails?\b"
        r"|\bafter dark|\bnights?\b|\bovernight|\btonight|\bvigil|\bnishita|\bmidnight|\bwindow(?! for any rite)|\bpratahkala"
        r"|\bsayankala|\bsandhya|\bsunrise time|\bhours of the day",
        ("pradosh", "pradosha", "a muhurat", "muhurta", "at dusk", "twilight", "Vrishabha", "sthir lagna", "lagna", "Abhijit",
         "Choghadiya", "hora", "madhyahna", "aparahna", "at noon", "forenoon", "midday", "the morning", "the afternoon", "at dawn",
         "prevailing", "Pratipada prevailing", "after dark", "the night", "tonight", "overnight", "a vigil", "Nishita",
         "midnight", "the pradosh window", "a window of time", "Pratahkala", "Sayankala"),
    ),
    # the clock; digits for any hour; the one "22 hours" the page prints (only as "more than 22 hours") and the tip's "clock time"
    "clock": (
        r"\b\d{1,2}[:.]\d{2}\b|\b\d{1,2}\s?(?:am|pm)\b|\b\d+\s*(?:minutes?|seconds?)\b|\b(?!22\b)\d+\s+hours?\b"
        r"|\b(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|several|few|many|half)"
        r"\s+(?:an\s+)?hours?\b|\ban hour\b|\bclock (?!time)|\bminutes?\b|\bseconds?\b|\bmoment|\bhrs?\b|\bist\b|\bo'clock"
        r"|\bo’clock|\bhalf past\b|\bquarter\b|\ba little (?:under|over)\b|\babout\b|\bapproximately\b|\bnearly\b|\balmost\b"
        r"|\bearly evening\b|\bshortly\b|\baround (?:\d|sun)|\broughly\b|\btwenty-two\b",
        ("at 19:06", "ends at 17.52", "at 5 pm", "6 am", "30 minutes", "5 seconds", "2 hours", "an hour", "three hours",
         "twenty hours", "half an hour", "a clock hour", "for a minute", "21 hours", "23 hours", "a few minutes", "IST",
         "o'clock", "half past ten", "a quarter past", "a moment", "5 hrs", "about two hours", "a little under 23 hours",
         "about 22 hours", "nearly 23 hours", "almost a day", "early evening", "shortly after sunset", "twenty-two hours",
         "around sunset"),
    ),
    # verdicts, prescriptions and what to do or avoid
    "verdicts": (
        r"\bauspicious|\binauspicious|\bshubh(?!\s*bhagya)|\bbest time|\bgood time|\blucky|\bunlucky|\bfavou?rable|\bmust\b"
        r"|\bshould\b|\bavoid|\bforbidden|\btaboo|\brecommend|\bprefer|\bcustom|\btradition|\bpopular|\bbelieved|\bsaid to\b"
        r"|\bmarriage|\bwedding|\bgriha|\bvehicle|\bproperty|\bnew ventures?|\bideal|\bblessed|\bimportant|\bsignifican"
        r"|\bspecial\b|\bbest\b|\bthe day belongs|\bmany keep|\bwidely|\bcommonly|\bstrict|\brikta|\blesson|\bmiracle"
        r"|\bsustenance|\bgratitude|\bprosperity",
        ("auspicious", "inauspicious", "shubh", "the best time", "a good time", "lucky", "unlucky", "favourable", "must",
         "should", "avoid", "forbidden", "taboo", "recommended", "preferred", "by custom", "tradition", "popular", "believed",
         "is said to", "marriage", "a wedding", "griha pravesh", "a vehicle", "property", "new ventures", "ideal", "blessed",
         "important", "significance", "a special day", "the best", "many keep", "widely", "commonly", "strict", "Rikta",
         "a lesson", "a miracle", "sustenance", "gratitude"),
    ),
    # sibling festivals and the Diwali week, other tithis, other months and season words: the page names no other festival (the page
    # prints Pratipada, Amavasya as "Krishna Amavasya", and the festival's own name; everything else of the sequence is banned)
    "sibling_festivals": (
        r"\bdiwali|\bdeepavali|\bdeepawali|\bchoti|\bchhoti|\bkali chaudas|\bdhanteras|\bdhantrayodashi|\bdwadashi|\bnarak"
        r"|\bchaturdashi|\btrayodashi|\bdwitiya|\bbhai dooj|\bkarva|\bkarwa|\bsharad|\bnavratri|\bdussehra|\bkojagar|\bchhath"
        r"|\btulsi|\bdevuthani|\bdev uthani|\bekadashi|\bgita|\bdattatreya|\bfive days|\bfive-day|\bfirst day|\blast day"
        r"|\bfirst or last|\bopens the|\bends the|\bfestival of lights|\bfestival season|\bpitru|\bmahalaya|\bonam|\bhartalika"
        r"|\banant|\bkartik\b|\bashwin\b|\bashvin|\bbhadrapada|\bmargashirsha|\bchaitra|\bautumn|\bwinter|\bspring|\bmonsoon"
        r"|\bseason|\bharvest|\bsequence|\btithis to\b|\bdays? (?:to|until|before|after) diwali|\bgovatsa|\bbaras|\btamil"
        r"|\bchoudas|\bannakut|\bbali pratipada|\bdyuta|\bkrida|\bishti\b|\bgujarati",
        ("Diwali", "Deepavali", "Deepawali", "Choti Diwali", "Chhoti Diwali", "Kali Chaudas", "Dhanteras", "Dhantrayodashi",
         "Dwadashi", "Narak Chaturdashi", "Chaturdashi", "Trayodashi", "Dwitiya", "Annakut", "Bali Pratipada", "Dyuta Krida",
         "Ishti", "Gujarati New Year", "Bhai Dooj", "Karva Chauth", "Karwa Chauth", "Sharad Purnima", "Navratri", "Dussehra",
         "Kojagari", "Chhath", "Tulsi Vivah", "Devuthani Ekadashi", "Ekadashi", "Gita Jayanti", "Dattatreya", "five days of Diwali",
         "the five-day", "the first day of Diwali", "the last day of Diwali", "the first or last day", "it opens the", "it ends the",
         "festival of lights", "Pitru Paksha", "Mahalaya", "Onam", "Hartalika Teej", "Anant Chaturdashi", "Kartik", "Ashwin",
         "Ashvin", "Bhadrapada", "Margashirsha", "autumn", "winter", "the season", "harvest", "the sequence", "Govatsa Dwadashi",
         "Vasu Baras", "Tamil Deepavali"),
    ),
    # THIS festival's story, customs and its other names and places: the page says only what Drik lists and what the sunrise rule
    # gives (all 0 hits in knowledge/*.md); "Govardhan" only as the first word of the name "Govardhan Puja"
    "govardhan_story": (
        r"\bgovardhan(?!\s+puja\b)|\bbraj|\bvraj|\bhill|\bmount(?:ain)?\b|\bfinger|\bseven days|\bcows?\b|\bcattle|\bbull|\bcowdung"
        r"|\bdung\b|\bparikrama|\bfifty-six|\b56\b|\bdish(?:es)?\b|\bshila|\babhishek|\brain|\bgujarat|\bnew year|\bnew months?\b"
        r"|\bsamvat|\bbali\b|\bvamana|\bdyuta|\bkrida|\bishti\b|\bchaturmas|\bgambl|\bday after|\bafter diwali|\bpadyami"
        r"|\bpratipat\b|\bashwina|\bkshaya|\bskipped|\b2026\b|\b2028\b|\bevery year|\bgovatsa|\bgopa|\bgopi|\bcowherd|\bshepherd"
        r"|\bumbrella|\bpride\b|\bannakut",
        ("Govardhan hill", "Govardhan Parvat", "Braj", "Vraj", "the hill", "a mountain", "Mount Govardhan", "one finger",
         "seven days", "the cow", "cows", "cattle", "bullocks", "a bull", "cowdung", "dung", "parikrama", "fifty-six", "56 dishes",
         "dishes", "the shila", "abhishek", "the rain", "Indra's rain", "Gujarat", "the new year", "new month", "Vikram Samvat",
         "Samvat", "Bali", "Vamana", "Dyuta Krida", "Ishti", "Chaturmasa", "gambling", "the day after", "after Diwali", "Padyami",
         "Pratipat", "Ashwina", "kshaya", "skipped", "2026", "2028", "every year", "Govatsa", "the gopis", "the cowherds",
         "the umbrella", "Annakut"),
    ),
    # reckoning claims the page must not make: a rule for Drik, a verdict on Drik, another test, a generalisation, any other year or
    # date, and Drik's own placement conditional (its festival page says the day "might fall one day earlier"). The sunrise rule is the
    # page's own and may be said to "give" a day and to "place" a tithi, nothing stronger.
    "rule_claims": (
        r"\bdrik(?: panchang)?\s+(?:uses|applies|follows|takes|counts|reckons|goes|chooses|is wrong|is right|is correct|errs"
        r"|differs because|rule is|prefers|picks|selects|sets)\b|drik(?: panchang)?['’]s (?:rule|method|test|reckoning|error"
        r"|mistake)|\bthe rule is\b|\bthe rule says|sunrise rule (?:says|puts|assigns|selects|picks|makes|names"
        r"|chooses|yields|would give|is clear|decides|settles|shows|proves|confirms|is right|is wrong|is correct)|\bkshaya"
        r"|\bvriddhi|\bviddha|\bvyapini|\budaya|\bevery year|\beach year|\balways\b|\bannual|\busually\b|\bnormally\b"
        r"|\bgenerally\b|\bin 2026\b|\bin 2028\b|\bin every|\bcalendar follows|\bcalendar that uses|\banother test"
        r"|\banother rule|\bdifferent rule|\bother calendars?|\bfollows\b|\bfollowed\b|\bfollow\b"
        r"|\bmore important|\bbelongs to (?:monday|tuesday|friday)|\btherefore|\bincorrect|\bmistake|\berror\b"
        r"|\bwrong\b|\bmore (?:correct|accurate|reliable)|\bofficial|\bhence\b|\bthus\b|\bwhich is right|\bthe correct"
        r"|\bsets the date|\bis set by|\bdate is set|\brather than sunrise|\bbecause\b|\bdiffer(?:s|ent|ence)? from drik"
        r"|\bsources? (?:differ|disagree)|\btwo dates|\bthe two sources|\bdoes not choose|\bchooses\b|\bchoose between|\bboth dates"
        r"|\bmight\b|\bmay fall\b|\bcould fall\b|\bone day (?:earlier|later)\b|\bearlier\b|\bdepend(?:s|ing)?\b|\bwhich reckoning",
        ("Drik Panchang uses the sunrise rule", "Drik Panchang applies the sunrise rule", "Drik Panchang follows a rule",
         "Drik uses a rule", "Drik sets the day by pratipada at dusk", "Drik is wrong", "Drik Panchang is right", "Drik’s rule",
         "Drik Panchang’s method", "the rule is", "the rule says", "the sunrise rule says Saturday", "the sunrise rule decides",
         "the sunrise rule is correct", "kshaya", "vriddhi", "viddha", "vyapini", "udaya tithi", "every year", "each year",
         "always", "annual", "usually", "normally", "generally", "in 2026", "in 2028", "in every year", "the calendar follows",
         "a calendar that uses another test", "another rule", "other calendars", "it follows", "followed by", "follow the moon",
         "more important", "belongs to Friday", "therefore Saturday", "a mistake", "an error", "wrong", "more accurate",
         "the official date", "hence Saturday", "thus Friday", "the correct day", "the date is set by the evening",
         "rather than sunrise", "because Drik uses the evening", "the two sources differ", "two dates", "does not choose",
         "both dates", "chooses Friday", "it might fall one day earlier", "may fall on the Amavasya day",
         "depending on when the Pratipada begins", "which reckoning to follow"),
    ),
    # cities, regions, schools, every month and year but the page's own date, ordinals but 1st and 30th, weekdays but Friday and
    # Saturday (printed as weekday names only), and the other limbs, lords and indices
    "geography_dates_limbs": (
        r"\bkolkata|\bcalcutta|\bguwahati|\bmumbai|\bbombay|\bchennai|\bbengaluru|\bbangalore|\bhyderabad|\bpune\b|\bjaipur"
        r"|\blondon|\bnew york|\babroad|\bnepal|\bkerala|\bbengal|\bodisha|\bbihar|\bmathura|\bvrindavan|\bvaranasi|\bgujarat"
        r"|\bmaharashtra|\bpunjab|\bharyana|\brajasthan|\buttar pradesh|\bnorth|\beast(?:ern)?\b|\bwest(?:ern)?\b|\bsouth"
        r"|\bindia\b|\bregions?\b|\b(?:every|each|all|other|these|some|many) states?\b|\bsmarta|\bvaishnava|\bhindu|\bsects?\b"
        r"|\bcommunit|\bschools?\b|\bjan(?:uary)?\b|\bfebruary|\bmarch\b|\bapril|\bjune\b|\bjuly\b|\baugust|\bsept(?:ember)?\b"
        r"|\bnov(?:ember)?\b|\bdec(?:ember)?\b|\bmay \d|\boct\b|\b(?!30\b)\d{1,2}\s+october|\boctober\s+(?!2027\b)\d"
        r"|\b(?!2027\b)20\d\d\b|\b\d{4}-\d{2}-\d{2}\b|\b(?!(?:1st|30th)\b)\d{1,2}(?:st|nd|rd|th)\b|\bmonday|\btuesday"
        r"|\bwednesday|\bthursday|\bsunday|\bnakshatra|\byoga\b|\bkarana|\bvikram|\badhik|\bintercalary|\bmalmas|\bkharmas"
        r"|\bpanchak|\bgochar|\bdasha\b|\brashi\b|\bsaturn|\bshani\b|\bketu|\brahu|\bvenus|\bjupiter|\bmercury|\bmars\b"
        r"|\bindex\b|\bindices\b|\b0-based|\bzero-based|\bruler|\bruled by|\bruling|\bashwini|\bvishti|\bbhadra\b|\bpaksha\b",
        ("Kolkata", "Calcutta", "Guwahati", "Mumbai", "Bombay", "Chennai", "Bengaluru", "Hyderabad", "Pune", "Jaipur", "London",
         "New York", "abroad", "Nepal", "Kerala", "Bengal", "Mathura", "Vrindavan", "Gujarat", "Maharashtra", "Punjab", "Haryana",
         "Rajasthan", "Uttar Pradesh", "north India", "eastern India", "western India", "southern India", "India", "a region",
         "every state", "Smarta", "Vaishnava", "Hindu", "a sect", "communities", "a school", "January", "February", "March", "April",
         "June", "July", "August", "September", "November", "December", "29 October", "31 October", "October 30", "2026", "2028",
         "2026-11-10", "the 31st", "the 29th", "Monday", "Tuesday", "Wednesday", "Thursday", "Sunday", "nakshatra", "Yoga",
         "karana", "Vikram Samvat", "Adhik maas", "intercalary", "Malmas", "Kharmas", "Panchak", "Gochar", "Dasha", "the rashi",
         "Saturn", "Shani", "Ketu", "Rahu", "Venus", "Jupiter", "Mercury", "Mars", "index 29", "indices", "0-based", "zero-based",
         "ruler", "ruled by", "Ashwini nakshatra", "Vishti", "Shukla paksha"),
    ),
}
GV_BAN = re.compile("|".join(f"(?:{rx})" for rx, _ in GV_CLASSES.values()), re.IGNORECASE)
# Words the page DOES print: not caught by any class, and each printed (page or registry entry).
_SURVIVORS = (
    "Govardhan Puja", "Pratipada", "Shukla Pratipada", "Kartika", "Krishna Amavasya", "Amavasya", "Shukla", "the waxing, Shukla, fortnight",
    "amanta", "purnimanta", "suklanta", "Shukla fortnight", "New Moon", "Full Moon", "Moon", "Sun", "in the evening on Friday",
    "Saturday evening", "just after Saturday’s sunset", "more than 22 hours", "Friday", "Saturday", "the 1st", "the 30th",
    "30 tithis", "12 degrees", "first tithi", "last tithi", "lunar month", "Drik Panchang", "New Delhi", "ephemeris", "sunrise",
    "sunset", "fortnight", "waxing", "classical table", "reference text this site draws on", "festivals page", "festival", "panchang", "Panchang",
    "Change city", "clock time", "30 October 2027", "suit any rite", "window for any rite", "sunrise rule", "which hours of any day",
    "civil days", "tithi", "what is done on it", "the days around it", "a local panchang", "the same tithi", "same month name",
    "both counts", "the only sunrise inside it", "computed here", "own computation", "sourced statement", "sunrise-rule placement",
    "the same day", "Friday’s", "Saturday’s", "after Friday’s sunset", "last tithi of the classical table",
)
# Names the page must not carry in any form (lower-case substrings of the rendered page, the template's visible text and the registry
# entry). "night" is not here: "fortnight" is printed. "puja" is not here: it is printed in the name "Govardhan Puja" and its count
# is pinned equal to that name's count; "govardhan" is the page's own name and is pinned by the sentence counts.
_NAMES_ABSENT = (
    "dhanvantari", "dhanwantari", "ayurved", "amrit", "churn", "ocean", "physician", "health", "medicine", "metal", "gold",
    "silver", "brass", "diya", "deepam", "deepak", "lamp", "yama", "untimely", "south", "lakshmi", "kubera", "pradosh", "muhurat",
    "muhurta", "vrishabha", "dusk", "auspicious", "favourable", "shubh", "pooja", "vrat", "diwali", "deepavali", "narak", "satyabhama",
    "sixteen", "ganga", "hanuman", "kali chaudas", "kali puja", "roop chaudas", "chhoti", "choti", "tamil", "abhyanga", "ubtan",
    "oil bath", "pre-dawn", "predawn", "massage", "dhanteras", "dhantrayodashi", "dwadashi", "trayodashi", "chaturdashi", "dwitiya",
    "bhai dooj", "annakut", "bali pratipada", "dyuta", "krida", "ishti", "gujarat", "gujarati", "samvat", "new year", "kshaya",
    "padyami", "pratipat", "ashwina", "indra", "braj", "vraj", "krishna pratipada", "cowdung", "parikrama", "abhishek", "shila",
    "fifty-six", "karva", "karwa", "first day", "last day", "kolkata", "mumbai", "guwahati", "2026", "2028", "monday", "tuesday",
    "wednesday", "thursday", "sunday", "remed", "lord", "jupiter", "mercury", "rahu", "saturn", "venus", "observance_window",
    "goddess", "jayanti", "wealth", "money", "worship", "tithis to", "kartik ", "ashwin ", "purnima ", "govatsa", "maharashtra",
    "every state", "pratipada prevailing", "sacred", "popular", "buy", "rikta", "thirteen ", "lesson", "miracle", "sustenance",
    "day after", "after diwali", "early evening", "a little under", "23 hours", "pratahkala", "sayankala", "earlier",
)


def _gv_iso(slug: str = "govardhan-puja", year: int = 2027) -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == slug).dates[year]


def _sat() -> date:
    return date.fromisoformat(_gv_iso())


def _fri() -> date:
    return _sat() - timedelta(days=1)


def _sun_day() -> date:
    return _sat() + timedelta(days=1)


def _day(d: date) -> str:
    """'Saturday, 30 October 2027' from a date, with no zero-padded day."""
    return f"{d:%A}, {d.day} {d:%B %Y}"


def _article():
    from astro_ai.learn_registry import ARTICLES

    return next(a for a in ARTICLES if a.slug == SLUG)


def _squash(html: str) -> str:
    # Inline tags vanish (so "<strong>...</strong>." and "<a>...</a>." keep their punctuation); block tags are a space.
    html = re.sub(r"</?(strong|em|a)\b[^>]*>", "", html)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))


def _source_of(name: str) -> str:
    return (_TEMPLATES / f"{name}.html").read_text(encoding="utf-8")


def _template_source() -> str:
    return _source_of(SLUG)


def _nocomment(src: str) -> str:
    """Template source with Jinja comments removed: an audit comment names dates, sources and the words the page itself must
    not print."""
    return re.sub(r"\{#.*?#\}", "", src, flags=re.S)


def _template_nocomment() -> str:
    return _nocomment(_template_source())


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


def _gv_bounds() -> tuple[datetime, datetime]:
    """The 2027 Pratipada (index 0), found from Saturday's own New Delhi sunrise (the one sunrise inside it)."""
    return _bounds(_sun(_sat())[0], _PRATIPADA)


def _sunrise_idx(day: date, where=_DELHI) -> int:
    return _idx(_sun(day, where)[0])


def _first_sunrise_day(year_day: date) -> date | None:
    """The first of registry-1 .. registry+1 whose New Delhi sunrise tithi is the Pratipada (index 0): what a sunrise-rule
    resolver would return, or None when none of the three has it (kshaya). Used only to record the agreement and the 2028
    disagreement as data."""
    return next((d for d in (year_day + timedelta(days=k) for k in (-1, 0, 1)) if _sunrise_idx(d) == _PRATIPADA), None)


def _start_words(start: datetime) -> str:
    """The page's start words, DERIVED from the instant and that day's New Delhi sunrise and sunset (the verdict is the
    inequalities, never the page text): sunset < start < midnight is "in the evening ..., after ...'s sunset". A start after
    midnight is a different civil day, so it names that day."""
    d = start.date()
    sunrise, sunset = _sun(d)
    a = f"{start:%A}"
    if start < sunrise:
        return f"the early hours of {a}, before {a}’s sunrise in New Delhi"
    if start <= sunset:
        return f"{a} before {a}’s sunset"
    return f"in the evening on {a}, after {a}’s sunset"


def _end_words(end: datetime) -> str:
    """The page's end words, DERIVED from the instant and that day's own sunset: 0 < end - sunset <= 30 min is "just after"."""
    sunset = _sun(end.date())[1]
    a = f"{end:%A}"
    if end <= sunset:
        return f"on {a} before {a}’s sunset"
    if end - sunset <= timedelta(minutes=30):
        return f"on {a} evening, just after {a}’s sunset"
    if end - sunset <= timedelta(hours=4):
        return f"on {a} evening, after {a}’s sunset"
    return f"late in the evening on {a}, after {a}’s sunset"


def _duration_words(start: datetime, end: datetime) -> str:
    hours = (end - start).total_seconds() / 3600
    if 22 <= hours < 23:
        return "more than 22 hours"
    if hours >= 23:
        return f"more than {int(hours)} hours"
    return f"under {int(hours) + 1} hours"


def _gate():
    import importlib.util
    import sys

    spec = importlib.util.spec_from_file_location(
        "verify_learn_article_dates_gv", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_gv"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_gv_registry_row_the_weekdays_the_ephemeris_and_the_year_agreement():
    from astro_ai import adhik_maas, chart
    from astro_ai.festival_registry import FESTIVALS

    assert chart._TITHI_NAMES[_PRATIPADA] == "Pratipada" and chart._TITHI_NAMES[_DWITIYA] == "Dwitiya"
    assert chart._TITHI_NAMES[_AMAVASYA] == "Amavasya"
    row = next(f for f in FESTIVALS if f.slug == "govardhan-puja")
    assert _gv_iso() == "2027-10-30" and row.name_en == "Govardhan Puja"
    assert row.dates == {2026: "2026-11-10", 2027: "2027-10-30", 2028: "2028-10-18"}
    assert row.rule == "Kartika Shukla Pratipada, as listed by Drik Panchang (New Delhi)"
    assert row.observance_window == "Pratipada tithi, as listed by Drik Panchang (New Delhi)"
    assert json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["govardhan-puja"]["dates"]["2027"] == _gv_iso()
    fri, sat, sun = _fri(), _sat(), _sun_day()
    assert [d.strftime("%A") for d in (fri, sat, sun)] == ["Friday", "Saturday", "Sunday"]
    assert (fri, sat, sun) == (date(2027, 10, 29), date(2027, 10, 30), date(2027, 10, 31))
    # The page's own words follow the registry date and weekday, so a moved registry date turns this red.
    assert CI1.startswith(f"Drik Panchang (New Delhi) lists Govardhan Puja on {_day(sat)}, in Kartika, Shukla Pratipada")
    assert CI1.endswith("Kartika, Shukla Pratipada.") and row.rule.startswith("Kartika Shukla Pratipada")
    # The festival is named as the page's own "Govardhan Puja"; Drik's aliases (Annakut, Bali Pratipada, Dyuta Krida, Gujarati New
    # Year) are said nowhere on the page (pinned in the one-date test).
    assert "Govardhan Puja" in D2 and "Annakut" not in D2 and "Bali" not in D2
    # No Adhik month in 2027: Kartika is a nija month. DATA only.
    assert adhik_maas.intercalary_months(2027) == ()
    # THE FINDING (#2048), never printed as a claim: in 2027 the registry's day (Drik's) IS the day whose New Delhi sunrise carries
    # the Pratipada, and the Amavasya is running the morning before and the Dwitiya the morning after.
    assert (_sunrise_idx(fri), _sunrise_idx(sat), _sunrise_idx(sun)) == (_AMAVASYA, _PRATIPADA, _DWITIYA)
    assert _first_sunrise_day(sat) == sat
    # 2026: the registry day (Tuesday 2026-11-10) is the sunrise-Pratipada day too (agreement), the day before is Amavasya.
    d26 = date.fromisoformat(row.dates[2026])
    assert d26.strftime("%A") == "Tuesday"
    assert (_sunrise_idx(d26 - timedelta(days=1)), _sunrise_idx(d26), _sunrise_idx(d26 + timedelta(days=1))) == (29, 0, 1)
    assert _first_sunrise_day(d26) == d26
    # Controls: the weekday and date checks are not vacuous.
    assert _day(sat + timedelta(days=-1)) == "Friday, 29 October 2027" and _day(sat) != _day(sun)
    assert _sunrise_idx(sat + timedelta(days=3)) != _PRATIPADA and _sunrise_idx(sat - timedelta(days=2)) != _PRATIPADA
    assert _first_sunrise_day(sat - timedelta(days=1)) == sat and _first_sunrise_day(sat + timedelta(days=1)) == sat
    # DATA FLAG 1: the registry copy is Drik's attribution and a no-source line, and none of it is on the page (pinned in the
    # hygiene test); the registry row's own copy used to say "the day after Diwali", which was false in 2026 (Diwali 8 November,
    # this day 10 November).
    assert row.note_en.startswith("Listed by Drik Panchang (New Delhi)")
    assert "Krishna" not in row.note_en and "annakut" not in row.observance.lower() and "Diwali" not in row.significance
    assert json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["diwali"]["dates"]["2026"] == "2026-11-08"
    assert (d26 - date.fromisoformat("2026-11-08")).days == 2


def test_gv_2028_is_a_kshaya_disagreement_between_drik_and_the_sunrise_rule_pinned_as_data_and_never_printed(client):
    """Drik's 2028 date (2028-10-18) and this site's sunrise rule DISAGREE: the Pratipada runs inside the night between the two
    sunrises, so no sunrise falls in it. The page carries 2027 only and says neither fact; the registry date is not moved (a product
    call, docs/decisions/2026-12-23-2048-govardhan-puja-2027.md)."""
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "govardhan-puja")
    d28 = date.fromisoformat(row.dates[2028])
    assert d28 == date(2028, 10, 18) and d28.strftime("%A") == "Wednesday"
    assert (_sunrise_idx(d28 - timedelta(days=1)), _sunrise_idx(d28), _sunrise_idx(d28 + timedelta(days=1))) == (28, 29, 1)
    assert _first_sunrise_day(d28) is None  # no sunrise anywhere near the registry day has the Pratipada: kshaya
    start28, end28 = _bounds(_at(d28, 12), _PRATIPADA)
    assert start28.date() == d28 and end28.date() == d28 + timedelta(days=1)
    assert _sun(d28)[0] < start28 and end28 < _sun(d28 + timedelta(days=1))[0]
    assert not [d for d in (d28 - timedelta(days=1), d28, d28 + timedelta(days=1), d28 + timedelta(days=2))
                if start28 <= _sun(d)[0] <= end28]
    # The 2028 registry date is Drik's alone, and the JSON fixture records the disagreement as data.
    note = json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["govardhan-puja"]["note"]
    assert "DISAGREES in 2028" in note and "kshaya" in note and "2028-10-18" in note and "2028-10-19" in note
    # The page and the registry entry say none of it.
    body = _text(client) + " " + _visible_template_text() + " " + _registry_text()
    assert "2028" not in body and "kshaya" not in body.lower() and "Dwitiya" not in body and "Ashwina" not in body
    assert "disagree" not in body.lower() and "differ" not in _registry_text().lower()
    # verify_lunar_observances Gate D records the collision as data; the row is out of Gate B because its rule carries neither word.
    assert "Purnima" not in row.rule and "Amavasya" not in row.rule
    # Control: 2027 is not a kshaya year, so the check can fail.
    assert _first_sunrise_day(_sat()) == _sat()


def test_gv_the_sunrise_tithi_table_exactly_one_new_delhi_sunrise_falls_in_the_pratipada_and_other_cities_agree():
    fri, sat, sun = _fri(), _sat(), _sun_day()
    # R2B and CI2: the tithi at each sunrise, by the site's own names.
    got = [(_sunrise_idx(d), _name(_sun(d)[0]), _paksha(_sun(d)[0])) for d in (fri, sat, sun)]
    assert got == [(29, "Amavasya", "Krishna"), (0, "Pratipada", "Shukla"), (1, "Dwitiya", "Shukla")]
    assert R2B == (f"By that rule, in New Delhi the tithi at {fri:%A}’s sunrise is {got[0][2]} {got[0][1]}, the 30th and last "
                   f"tithi of the classical table, and at {sat:%A}’s sunrise it is {got[1][2]} {got[1][1]}, the 1st.")
    assert R2C == f"So by the sunrise rule, the Pratipada tithi falls on {sat:%A} in New Delhi."
    assert _sunrise_idx(fri) >= 15 and _sunrise_idx(sat) <= 14  # Friday's is in the Krishna half (16-30), Saturday's the Shukla half
    # R1B: Pratipada is the 1st tithi (Shukla column) and Amavasya the 30th: index 0 is the 1st, index 29 the 30th, 0-based.
    assert _PRATIPADA + 1 == 1 and _AMAVASYA + 1 == 30
    # CI2, R2C and T1: of every New Delhi sunrise from three days before to three days after exactly one has the Pratipada.
    days = [sat + timedelta(days=k) for k in range(-3, 4)]
    start, end = _gv_bounds()
    inside = [d for d in days if start <= _sun(d)[0] <= end]
    assert inside == [sat] and [d for d in days if _sunrise_idx(d) == _PRATIPADA] == [sat]
    assert _sun(fri)[0] < start < _sun(sat)[0] < end < _sun(sun)[0]
    # T1: the Pratipada BEGINS ON FRIDAY AND ENDS ON SATURDAY (the Amavasya spans Friday's sunrise, the Dwitiya Sunday's).
    assert start.date() == fri and end.date() == sat
    # The margins: the start is after Friday's sunset and before midnight (1 h 27 m measured); the end is just after Saturday's
    # sunset (14 m 13 s measured: THE TIGHTEST MARGIN on the page); Sunday's sunrise is far after the end.
    assert timedelta(hours=1) < start - _sun(fri)[1] < timedelta(hours=2) and start < _at(sat, 0)
    assert timedelta(minutes=10) < end - _sun(sat)[1] < timedelta(minutes=20) and end < _at(sun, 0)
    assert timedelta(hours=12) < _sun(sun)[0] - end < timedelta(hours=14)
    # The Amavasya is the tithi at Friday's sunrise and ends the instant the Pratipada starts: data, never printed.
    a_start, a_end = _bounds(start - timedelta(minutes=5), _AMAVASYA)
    assert a_start < _sun(fri)[0] < a_end and abs((a_end - start).total_seconds()) <= 2
    # The Dwitiya (index 1) holds Sunday's sunrise and begins as the Pratipada ends; never named on the page.
    assert _idx(end + timedelta(seconds=2)) == _DWITIYA and _idx(end - timedelta(seconds=2)) == _PRATIPADA
    d_start, d_end = _bounds(_sun(sun)[0], _DWITIYA)
    assert abs((d_start - end).total_seconds()) <= 2
    # W1B's "computed here": Drik's printed times (the day pages and the festival's own page, New Delhi, fetched 2026-12-23, HTTP
    # 200: "Pratipada Tithi Begins - 07:05 PM on Oct 29, 2027 / Ends - 05:51 PM on Oct 30, 2027"; "Tithi Dwitiya upto 05:12 PM" on
    # 31 October) are earlier than the site's by 1 m 35 s, 1 m 24 s and 1 m 35 s. DATA only: the page prints none and does not say
    # the two agree.
    drik_start, drik_end, drik_dwitiya_end = _at(fri, 19, 5), _at(sat, 17, 51), _at(sun, 17, 12)
    assert timedelta(seconds=90) < start - drik_start < timedelta(seconds=100)  # 1 m 35 s
    assert timedelta(seconds=80) < end - drik_end < timedelta(seconds=90)  # 1 m 24 s
    assert timedelta(0) < d_end - drik_dwitiya_end < timedelta(minutes=2)
    # Drik's festival page also prints a Pratahkala muhurat 06:31-08:45 AM and a Sayankala muhurat 03:25-05:38 PM and a note that the
    # day "might fall one day earlier, on the Amavasya day" depending on when the Pratipada begins: DATA ONLY. The Sayankala window
    # ends at Saturday's sunset (05:38 PM), which the Pratipada outlasts by 14 minutes, and the Pratahkala window opens at the
    # sunrise; none of it is printed or relied on.
    assert abs(_sun(sat)[0] - _at(sat, 6, 31)) < timedelta(minutes=1) and abs(_sun(sat)[1] - _at(sat, 17, 38)) < timedelta(minutes=1)
    # The site's own sunrise and sunset against Drik's day pages (06:31 / 06:31 / 06:32 AM and 05:39 / 05:38 / 05:37 PM on the 29th,
    # 30th and 31st), printed to the minute: within a minute.
    for d, rise, sett in ((fri, _at(fri, 6, 31), _at(fri, 17, 39)), (sat, _at(sat, 6, 31), _at(sat, 17, 38)),
                          (sun, _at(sun, 6, 32), _at(sun, 17, 37))):
        assert abs(_sun(d)[0] - rise) < timedelta(minutes=1) and abs(_sun(d)[1] - sett) < timedelta(minutes=1), d
    # CONTROL: other cities. Kolkata, Mumbai and Guwahati give the same Friday 29 / Saturday 0 / Sunday 1, and exactly one of their
    # sunrises is inside the Pratipada (so the "exactly one" holds in each).
    for where in (_KOLKATA, _MUMBAI, _GUWAHATI):
        assert (_sunrise_idx(fri, where), _sunrise_idx(sat, where), _sunrise_idx(sun, where)) == (29, 0, 1), where
        assert [d for d in days if start <= _sun(d, where)[0] <= end] == [sat], where
    # ... and the control is not vacuous: New Delhi's own Friday and Sunday sunrise tithis are NOT the Pratipada.
    assert _sunrise_idx(fri) != _PRATIPADA and _sunrise_idx(sun) != _PRATIPADA


def test_gv_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move():
    fri, sat = _fri(), _sat()
    start, end = _gv_bounds()
    sunset_f, sunset_s = _sun(fri)[1], _sun(sat)[1]
    # "beginning in the evening on Friday, after Friday's sunset": on Friday, after sunset and before midnight.
    assert start.date() == fri and sunset_f < start < _at(sat, 0)
    assert _idx(start - timedelta(seconds=2)) == _AMAVASYA and _idx(start + timedelta(seconds=2)) == _PRATIPADA
    # "ending on Saturday evening, just after Saturday's sunset": on Saturday, after sunset by no more than 30 minutes (14 m 13 s
    # measured: the tightest margin on the page), and before midnight.
    assert end.date() == sat and timedelta(0) < end - sunset_s <= timedelta(minutes=30) and end < _at(sat + timedelta(days=1), 0)
    assert _idx(end - timedelta(seconds=2)) == _PRATIPADA and _idx(end + timedelta(seconds=2)) != _PRATIPADA
    # "more than 22 hours": at least 22 h and under 23 h (45 m 49 s over, 14 m 11 s under). The page never says "23 hours",
    # "a little under" or "about N hours".
    assert timedelta(hours=22) <= end - start < timedelta(hours=23)
    assert timedelta(hours=23) - (end - start) > timedelta(minutes=10)
    # The words, derived from the numbers, are the words the page and the FAQ print.
    sw, ew, dw = _start_words(start), _end_words(end), _duration_words(start, end)
    assert (sw, ew, dw) == ("in the evening on Friday, after Friday’s sunset", "on Saturday evening, just after Saturday’s sunset",
                            "more than 22 hours")
    assert f"reads the Pratipada as beginning {sw}, and ending {ew}, so it lasts {dw}." in W1
    a2 = _article().faqs[1]["a"].replace("'", "’")
    assert f"reads the Pratipada as beginning {sw}, and ending {ew}, so it lasts {dw} (computed here, not taken from Drik Panchang)" in a2
    # The same ephemeris, to the second (the ONE place exact instants are pinned): Fri 19:06:35 -> Sat 17:52:24 IST.
    assert abs((start - datetime(2027, 10, 29, 19, 6, 35, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 10, 30, 17, 52, 24, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((sunset_f - datetime(2027, 10, 29, 17, 39, 0, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((sunset_s - datetime(2027, 10, 30, 17, 38, 11, tzinfo=_IST)).total_seconds()) <= 2
    # Controls: the words are DERIVED from the instants, so moving an instant across a bound moves the words and the inequalities
    # above go red. A page that kept these words while the ephemeris moved would be caught.
    # start: before sunset, after midnight, and the two evening instants either side of the page's start all behave.
    assert _start_words(start - timedelta(hours=2)) == "Friday before Friday’s sunset"
    assert _start_words(_sun(fri)[0] + timedelta(hours=1)) == "Friday before Friday’s sunset"
    assert _start_words(_sun(fri)[0] - timedelta(hours=1)) == "the early hours of Friday, before Friday’s sunrise in New Delhi"
    assert _start_words(start + timedelta(hours=5)) == "the early hours of Saturday, before Saturday’s sunrise in New Delhi"
    assert _start_words(start + timedelta(minutes=30)) == sw == _start_words(start + timedelta(hours=2))
    assert not (sunset_f < start - timedelta(hours=2)) and not ((start + timedelta(hours=5)).date() == fri)
    # end: before sunset, 14 minutes after (the page's), 16 minutes after (past the "just after" band) and 3 hours after.
    assert _end_words(end - timedelta(minutes=15)) == "on Saturday before Saturday’s sunset"
    assert _end_words(end - timedelta(hours=4)) == "on Saturday before Saturday’s sunset"
    assert _end_words(end + timedelta(minutes=10)) == ew == _end_words(end - timedelta(minutes=10))
    assert _end_words(end + timedelta(minutes=16)) == "on Saturday evening, after Saturday’s sunset" != ew
    assert _end_words(sunset_s + timedelta(hours=3)) == "on Saturday evening, after Saturday’s sunset"
    assert _end_words(sunset_s + timedelta(hours=5)) == "late in the evening on Saturday, after Saturday’s sunset"
    assert not (end + timedelta(minutes=16) - sunset_s <= timedelta(minutes=30))
    assert not (timedelta(0) < (end - timedelta(minutes=15)) - sunset_s)
    assert not ((end + timedelta(hours=8)).date() == sat)  # an end after midnight is no longer "on Saturday evening"
    # duration: "more than 22 hours" holds from 22 h up to (not including) 23 h.
    assert _duration_words(start, end - timedelta(minutes=50)) == "under 22 hours"
    assert _duration_words(start, end + timedelta(minutes=15)) == "more than 23 hours" != dw
    assert _duration_words(start, end - timedelta(hours=1)) == "under 22 hours"
    assert not (timedelta(hours=22) <= (end + timedelta(minutes=15)) - start < timedelta(hours=23))
    assert not (timedelta(hours=22) <= (end - timedelta(minutes=50)) - start < timedelta(hours=23))


def test_gv_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these(client):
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
    order = [text.index(s) for s in (CI1, CI2, TIP, D2, R1, R2, W1, T1, M1, M1C, M1E, N1, C1)]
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
    # The audit comment sits next to the dates, as a Jinja comment that never renders; it records the festival page's HTTP 200 (which
    # the page does not cite) and that the month sentence is the site's own derivation.
    src = " ".join(_template_source().split())
    assert "geoname-id 1261481" in src and "HTTP 200" in src and "FORBIDDEN" in src and "UNSOURCED" in src
    assert "govardhan-puja-date-time" in src
    # The festival page's own HTTP 200 (unlike Narak Chaturdashi's 404) is recorded as a separate fact: the "HTTP 200" above is also
    # the month and day pages', so this is the pin that fails if the festival page's record is dropped.
    assert "returned HTTP 200 (unlike Narak Chaturdashi's, which was 404)" in src
    assert "geoname-id" not in text and "HTTP" not in text and "FORBIDDEN" not in text and "frontend-engineer" not in text
    assert "UNSOURCED" not in text and "drikpanchang" not in text.lower() and "date-time" not in text
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph, or a dropped one, is red.
    assert (N1 + " More.") not in _paragraphs(client) and N1 in _paragraphs(client)
    assert _paragraphs(client).count(CI1) == 1 and _paragraphs(client).count(D2) == 1 and _paragraphs(client).count(N1) == 1


def test_gv_the_page_states_its_one_date_on_its_own_line_with_one_source():
    # The date gate attributes a date by its physical source line, so the ONE dated line names ONE source, carries ONE date, and no
    # other line carries an October date. Written as raw lines of the template (comments removed).
    body = _template_nocomment()
    lines = [ln.strip() for ln in body.splitlines() if "October" in ln]
    assert lines == [DATE_LINE], lines
    assert len(re.findall(r"\b\d{1,2} October 2027\b", lines[0])) == 1 and len(re.findall(r"\b20\d\d\b", lines[0])) == 1
    low = _html.unescape(lines[0]).lower()
    assert "govardhan puja" in low and "drik panchang" in low
    # The only other sentence naming the festival (D2) carries no date on its line, so the gate reads no second claim from it.
    named = [ln for ln in body.splitlines() if "Govardhan Puja" in ln and "October" not in ln]
    assert len(named) == 1 and "festivals page" in named[0] and "Annakut" not in named[0]
    assert not re.search(r"\b20\d\d\b|\b\d{1,2} October\b", named[0]), named[0]
    # Drik's own aliases for the festival (its day page lists "Govardhan Puja, Annakut, Bali Pratipada, Dyuta Krida, Gujarati New
    # Year, Ishti") are DATA: none of them is on any line of the page, and the date gate has no alias for any of them, so a line
    # carrying one with a date would not be attributed (it is kept off the page rather than relied on).
    low_body = _html.unescape(body).lower()
    for alias in ("annakut", "bali pratipada", "dyuta krida", "gujarati new year", "gujarati", "ishti", "padyami", "pratipat "):
        assert alias not in low_body, alias
    gate = _gate()
    gate_names = {k.lower() for k in gate.SOURCES}
    assert "govardhan puja" in gate_names and gate.SOURCES["govardhan puja"].key == "registry:govardhan-puja"
    for alias in ("annakut", "bali pratipada", "dyuta krida", "gujarati new year", "govardhan"):
        assert alias not in gate_names, alias
    assert "govardhan-puja" not in gate.HAND_ALIASES.values() and "annakut" not in gate.HAND_ALIASES
    # CI2 and every weekday-only sentence carry no date at all.
    for s in (CI2, R2B, R2C, W1, T1, C4, C5, D2):
        assert "October" not in s and not re.search(r"\b\d{1,2} \w+ 20\d\d\b", s), s
    assert "2027" not in CI2 and "2027" in C5  # C5's "carries 2027 only" is a year, not a dated claim
    # The sunrise-agreement sentence prints no date of its own: it is the line the gate must NOT read as a claim, so the page has no
    # ComputedSource phrase on it. The phrase the gate's existing computed source for Diwali reads ("sunrise reckoning places the
    # amavasya") is nowhere on the page.
    assert "sunrise reckoning" not in _visible_template_text().lower()
    assert "sunrise reckoning places the amavasya" not in " ".join(_visible_template_text().lower().split())
    # Control: the pattern catches a second dated line.
    assert len([ln for ln in (DATE_LINE + "\n" + DATE_LINE.replace("Saturday, 30", "Sunday, 31")).splitlines() if "October" in ln]) == 2


def test_gv_the_date_gate_reads_the_date_from_the_registry_source_and_the_controls_turn_it_red(tmp_path, monkeypatch):
    gate = _gate()
    claims, unclaimed, _n, _bare = gate.collect_claims()
    mine = [c for c in claims if c.path.name == f"{SLUG}.html"]
    assert len(mine) == 1 and not [u for u in unclaimed if u.path.name == f"{SLUG}.html"]
    (sat,) = mine
    assert sat.source.kind == "registry" and sat.source.key == "registry:govardhan-puja"
    assert sat.day == date(2027, 10, 30) and sat.weekday == "Saturday"
    assert "govardhan puja" in sat.text.lower()
    assert gate.gate_1_source_agreement(mine) == [] and gate.gate_2_weekday_agreement(mine) == []
    assert gate.gate_3_strict_attribution(mine) == []
    # NO ComputedSource was added for this slice: the Pratipada agrees with the registry, so there is nothing to attribute to a
    # computation, and no key of the gate's phrase map mentions the Pratipada or this festival other than the registry's.
    computed = gate.computed_sources()
    assert not [k for k in computed if any(w in k.lower() for w in ("pratipada", "govardhan", "annakut", "padyami"))], list(computed)
    by_lower = {k.lower(): v for k, v in gate.SOURCES.items()}
    assert by_lower["govardhan puja"].kind == "registry" and by_lower["govardhan puja"].key == "registry:govardhan-puja"
    # CONTROLS on a copy of the REAL page (gate.LEARN_DIR pointed at it), each of which must turn the gate red:
    real = _template_source()
    page = tmp_path / f"{SLUG}.html"
    monkeypatch.setattr(gate, "LEARN_DIR", tmp_path)

    def run(body: str):
        page.write_text(body, encoding="utf-8")
        return gate.collect_claims()[0]

    assert gate.gate_1_source_agreement(run(real)) == []
    # (a) the date moved to the next day: the registry source disagrees.
    assert real.count("Saturday, 30 October") == 1
    assert gate.gate_1_source_agreement(run(real.replace("Saturday, 30 October", "Sunday, 31 October")))
    # (b) the date moved to 29 October (the Amavasya day, Drik's own conditional placement).
    assert gate.gate_1_source_agreement(run(real.replace("Saturday, 30 October", "Friday, 29 October")))
    # (c) the weekday changed, the date kept: Gate 2 sees the weekday disagree.
    assert gate.gate_2_weekday_agreement(run(real.replace("Saturday, 30 October", "Sunday, 30 October")))
    # (d) the festival phrase dropped from the dated line: the date is no longer attributed (Gate 3).
    old = "<p>Drik Panchang (New Delhi) lists Govardhan Puja on"
    assert real.count(old) == 1
    assert gate.gate_3_strict_attribution(run(real.replace(old, "<p>Drik Panchang (New Delhi) lists the day on")))
    # (e) the year moved: the registry's 2028 date is 18 October, so 30 October 2028 disagrees.
    assert gate.gate_1_source_agreement(run(real.replace("30 October 2027", "30 October 2028")))
    # Control: the real page is clean again.
    assert gate.gate_3_strict_attribution(run(real)) == []


def test_gv_the_page_attributes_the_date_to_drik_agrees_with_the_sunrise_rule_and_claims_no_rule_for_drik(client):
    text = _text(client)
    visible, registry = _visible_template_text(), _registry_text()
    for s in (CI1, CI2, D2, R2C, W1B, T1, C4, C5, M1C, M1D, M1E):
        assert s in text, s
    assert text.count("Saturday, 30 October 2027") == 1 and text.count("30 October") == 1
    assert text.count("sunrise rule") == 2 == CI2.count("sunrise rule") + R2C.count("sunrise rule")
    assert text.count("sunrise-rule") == 1 == C5.count("sunrise-rule")
    assert text.count("running at sunrise") == 1 == R2.count("running at sunrise")
    # The page says the sunrise rule "gives the same day" once (CI2) and never says "differ" of the two sources, "disagree",
    # "two dates", never why Drik lists anything, never "because", never calls Drik right or wrong, never says Drik "uses"/"follows"
    # anything, and never repeats Drik's festival-page conditional ("might fall one day earlier, on the Amavasya day").
    assert text.count("gives the same day") == 1 == CI2.count("gives the same day")
    # "differs by city" (C3) and "the difference between the longitudes" (R1C) are the only two; "disagree" is nowhere.
    assert text.lower().count("differs") == 1 == C3.lower().count("differs")
    assert text.lower().count("differ") == 2 == C3.lower().count("differ") + R1C.lower().count("differ") and "disagree" not in text.lower()
    assert "two dates" not in text and "both dates" not in text and "does not choose" not in text and "two sources" not in text
    assert text.lower().count("because") == 0 and visible.lower().count("because") == 0 and text.lower().count("why") == 0
    assert "might" not in text.lower() and "earlier" not in text.lower() and "one day" not in text.lower()
    assert "depend" not in text.lower() and "Amavasya day" not in text and "Amavasya day" not in registry
    for body in (text, visible, registry):
        assert not re.search(GV_CLASSES["rule_claims"][0], body, re.IGNORECASE), body
        assert not re.search(r"drik[^.;]{0,40}\b(?:rule|reckon|chooses|counts|applies|uses|follows|wrong|right|correct|error)",
                             body, re.IGNORECASE), body
    # Drik's own claims are the Saturday date, the tithi it prints and the month name; the page says Drik LISTS the day and NAMES
    # the month, and never that Drik reckons by anything. The sunrise rule is the page's own ("This site's own ...").
    assert text.count("lists") == 2 == CI1.count("lists") + D2.count("lists")
    both = [x for x in re.split(r"(?<=\.)\s+", text) if "Drik" in x and "sunrise rule" in x]
    assert both == []
    assert "calendar follows" not in text and "more important" not in text and "spiritual" not in text and "mundane" not in text
    # Controls: the check does catch a rule given, and does not catch what the page says.
    for bad in ("so the sunrise rule says Saturday", "Drik Panchang applies the sunrise rule", "a calendar that uses another test",
                "so Drik is wrong", "Drik is right", "the two sources differ", "this page does not choose", "the day you choose between",
                "Drik Panchang follows the evening rule", "the day might fall one day earlier", "it depends on when it begins",
                "this page does not say which reckoning to follow"):
        assert re.search(GV_CLASSES["rule_claims"][0], bad, re.IGNORECASE), bad
    assert not re.search(GV_CLASSES["rule_claims"][0],
                         " ".join((CI1, CI2, R2C, W1B, T1, D2, C4, C5, M1B, M1C, M1D, M1E)), re.IGNORECASE)
    # The corpus lines the page rests on, as printed (1-based line numbers in the module docstring; 0-based here).
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "Look at the sunrise to determine a Tithi." in ref[2378] and "span 2 civil days" in ref[2379]
    assert "pick the civil day where, at the" in ref[2382] and "time of sunrise, the Tithi has already occurred" in ref[2383]
    assert "changes by exactly 12°" in ref[2111] and "tithis 1–15 are Shukla" in ref[2119] and ref[2120].startswith("16–30 Krishna")
    assert "Krishna/Bahula" in ref[2118] and "waning" in ref[2119] and "Sukla/Suddha" in ref[2118] and "waxing" in ref[2118]
    assert "a lunar month is 30 tithis" in ref[2117] and "the result is 1..30" in ref[2115]
    # Rao Table 3: the Pratipada row is the 1st tithi in the Shukla column (and the 16th in the Krishna column, never printed), the
    # Amavasya row the 30th.
    assert ref[2128] == "| 1st | 16th | Pratipat / Pratipada / Padyami | Sun |"
    assert ref[2143] == "| — | 30th | Amavasya (New Moon) | Rahu |"
    assert "lord" not in text.lower() and "Sun |" not in text and "Rahu" not in text and "Rahu" not in registry
    assert ref[2145].startswith("**Naming convention**") and "paksha first" in ref[2145]
    assert "A tithi can exceed 24 hours" in ref[2387]
    # R1/R1B/R2B: "the first tithi" and "the 1st" are Table 3's Pratipada row, "30 tithis" the month's count and "the 30th" the
    # Amavasya row.
    assert R1.startswith("Pratipada is the first tithi") and "30 tithis of a lunar month" in R1B and R1B.endswith("it is the 1st.")
    assert "the 30th and last tithi of the classical table" in R2B and R2B.endswith("Shukla Pratipada, the 1st.")
    assert "Krishna Amavasya" in R2B and R2B.count("Krishna") == 1


def test_gv_only_30_october_2027_and_these_digits_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        # One month name on the page, October, only ever after 30.
        assert set(_MONTHS.findall(body)) == {"October"}, where
        assert set(re.findall(r"\b(\d{1,2}) October\b", body)) == {"30"}, where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        assert not re.search(r"\d:\d\d|\b\d{1,2}\.\d{2}\b", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(minutes?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body.replace("1st", "").replace("30th", "")), where
        assert set(re.findall(r"\b(\d+) hours?\b", body)) <= {"22"}, where
        for other in ("29 October", "31 October", "10 November", "8 November", "17 October", "18 October", "Monday", "Tuesday",
                      "Wednesday", "Thursday", "Sunday"):
            assert other not in body, (where, other)
    # The digits: the date and the year, "30 tithis", "the 1st", "the 30th", "12 degrees", "22 hours"; nothing else.
    assert set(re.findall(r"\d+", text)) == {"30", "2027", "1", "12", "22"}
    assert set(re.findall(r"\d+", template)) == {"30", "2027", "1", "12", "22"}
    assert set(re.findall(r"\d+", registry)) == {"30", "2027", "1", "22"}
    # The date is on the page once in the callout and nowhere else; "October" appears exactly once on the page.
    assert text.count("30 October") == 1 == template.count("30 October") and text.count("October") == 1 and template.count("October") == 1
    assert text.count("30 October 2027") == 1
    # "2027": the dated line and the closing callout's "carries 2027 only".
    assert text.count("2027") == 2 == template.count("2027")
    assert text.count("12 degrees") == 1 and text.count("22 hours") == 1 and text.count("30th") == 1 and text.count("30 tithis") == 1
    assert text.count("1st") == 2 == template.count("1st")
    # "22 hours" only ever follows "more than": the lower bound is 22 h with 45 m 49 s of margin, so the page never says "22 hours"
    # alone, "about 22 hours", "nearly 23 hours" or any other figure.
    for body in (text, template, registry):
        assert body.count("22 hours") == body.count("more than 22 hours"), body.count("22 hours")
    assert "about 22" not in text and "exactly 22" not in text and "twenty-two" not in text.lower() and "23" not in text
    assert "a little under" not in text and "a little under" not in registry and "a little under" not in template
    assert "early evening" not in text and "early evening" not in registry and "early evening" not in template
    # The weekdays: Friday and Saturday only.
    assert {d for d in _WEEKDAYS if d in text} == {"Friday", "Saturday"}
    assert {d for d in _WEEKDAYS if d in template} == {"Friday", "Saturday"}
    assert {d for d in _WEEKDAYS if d in registry} == {"Friday", "Saturday"}
    for body in (text, template):
        for day in ("Friday", "Saturday"):
            assert body.count(day) == sum(s.count(day) for s in _PIECES), day
    assert re.findall(r"(Tuesday|Wednesday|Monday|Thursday|Friday|Saturday|Sunday), \d+ \w+ \d{4}", text) == ["Saturday"]
    # No clock time of any kind and no minute or second count: "22 hours" is the only time figure.
    assert "midnight" not in text and "small hours" not in text and "midnight" not in registry
    # Controls: the patterns catch what they forbid.
    assert set(re.findall(r"\d+", "30 October 2027 and 29 October")) == {"30", "2027", "29"}
    assert re.findall(r"\b(\d{1,2}) October\b", "29 October") == ["29"]
    assert _MONTHS.search("in March") and _MONTHS.search("30 October") and not _MONTHS.search("may differ")
    assert re.search(r"\d:\d\d", "at 19:06") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 5 pm", re.IGNORECASE)
    assert re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "the 31st") and not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "twenty-ninth")
    assert "about 22 hours".count("22 hours") != "about 22 hours".count("more than 22 hours")  # the equality above has teeth
    assert "a little under 22 hours".count("22 hours") != "a little under 22 hours".count("more than 22 hours")


def test_gv_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    # Computed from the pinned sentences, then pinned as literals so a miscount of either shows.
    expected = {"Govardhan Puja": 2, "Pratipada": 8, "Kartika": 3, "Krishna": 1, "Shukla": 5, "Amavasya": 1, "Friday": 4,
                "Saturday": 9, "New Delhi": 6, "Drik Panchang": 7, "sunrise": 9, "sunset": 3, "tithi": 10,
                "festivals page": 2, "Panchang": 9, "panchang": 1, "classical": 3, "30th": 1, "1st": 2, "rite": 1, "clock time": 1,
                "fortnight": 4, "sunrise rule": 2, "sunrise-rule": 1, "evening": 2, "Full Moon": 1, "New Moon": 1, "civil days": 1,
                "amanta": 2, "purnimanta": 2, "suklanta": 1, "lists": 2, "gives the same day": 1, "differs": 1, "differ": 2,
                "first": 1, "last tithi": 1, "lunar month": 2, "waxing": 3, "same tithi": 1, "both": 2}
    for word, n in expected.items():
        assert sum(s.count(word) for s in _PIECES) == n, (word, sum(s.count(word) for s in _PIECES))
        assert text.count(word) == n, (word, text.count(word))
        assert template.count(word) == n, (word, template.count(word))
    # "Govardhan Puja" is the page's NAME: in CI1 and D2; the registry entry carries it in the title, the summary, the SEO fields and
    # the FAQs; the festival's other names are said nowhere on the page or in the entry. "Puja" is only ever that name.
    assert text.count("Govardhan Puja") == 2 == CI1.count("Govardhan Puja") + D2.count("Govardhan Puja")
    assert "Govardhan Puja" in registry
    for body in (text, template, registry):
        assert body.lower().count("puja") == body.lower().count("govardhan puja"), body.lower().count("puja")
        assert body.lower().count("govardhan") == body.lower().count("govardhan puja")
    assert (text + " Govardhan Puja").count("Govardhan Puja") == 3 != 2
    # Kartika is named in CI1, M1C and M1E only (Drik's naming and the derived "same tithi"); Ashwina is never printed (it is Drik's
    # amanta name for FRIDAY, a different day): no other month is named.
    assert text.count("Kartika") == 3 == CI1.count("Kartika") + M1C.count("Kartika") + M1E.count("Kartika")
    assert "Ashwina" not in text and "Ashwina" not in template and "Ashwina" not in registry
    assert "Kartika" in registry
    # Amavasya is named once, in R2B ("Krishna Amavasya", the tithi at Friday's sunrise); the Dwitiya after the Pratipada is never
    # named, and nor are the other limbs of the Diwali week.
    assert text.count("Amavasya") == 1 == R2B.count("Amavasya") and "Amavasya" in registry
    assert "Dwitiya" not in text and "Dwitiya" not in registry and "Dwitiya" not in template
    assert "<a" not in re.search(r"<p>A tithi belongs.*?</p>", _template_nocomment(), flags=re.S).group(0)
    # "classical" is in R1B ("the classical table"), R2B ("the classical table") and M1D ("not a classical statement") only; M1B says
    # "the reference text this site draws on" (the astro-auditor ruled "the classical text" CONTESTED, 2026-12-23: the corpus has no
    # referent for it); the page never says the site follows a classical rule.
    assert text.count("classical") == 3 == R1B.count("classical") + R2B.count("classical") + M1D.count("classical")
    assert M1B.count("classical") == 0
    assert "classical rule" not in text and "classical instruction" not in text
    # "evening" is the window's two ends (W1), and "sunset" is the tip's and the two ends' anchor.
    assert text.count("evening") == 2 == W1.count("evening")
    assert text.count("sunset") == 3 == TIP.count("sunset") + W1.count("sunset")
    assert "just after" in text and text.count("just after") == 2 == M1B.count("just after") + W1.count("just after")
    # A stray extra mention fails the count rather than hiding.
    assert (text + " Pratipada").count("Pratipada") == 9 != 8
    # No other month name, no school, no deity, no sibling festival (the related slugs carry them).
    for word in ("Bhadrapada", "Chaitra", "Margashirsha", "Adhik", "adhika", "nija", "smarta", "vaishnava", "sect", "Vishnu", "Shiva",
                 "Ganesh", "Lakshmi", "Kubera", "Navratri", "Dussehra", "Diwali", "Karva", "Sharad", "Mahalaya", "Pitru", "Narak",
                 "Naraka", "Narakasura", "Annakut", "Chhoti", "Dhanteras", "Dhantrayodashi", "Dhanvantari", "Yama", "Satyabhama",
                 "Gujarat", "Gujarati", "Maharashtra", "southern", "Indra", "Braj", "Bhai Dooj"):
        assert word not in text and word not in registry and word not in template, word
    # "Krishna" is the paksha's name here, in "Krishna Amavasya" (R2B) only: never a deity, which the banned-classes test catches by
    # the lookahead. "Shukla" is the waxing fortnight's name (CI1, R1, M1B, M1E and R2B).
    assert text.count("Krishna Amavasya") == 1 and text.count("Shukla Pratipada") == 3 and text.count("Shukla, fortnight") == 1


def test_gv_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        for cls, (rx, _positives) in GV_CLASSES.items():
            found = re.search(rx, body, re.IGNORECASE)
            assert not found, (where, cls, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
        found = GV_BAN.search(body)
        assert not found, (where, found.group(0))
        low = body.lower() + " "
        for name in _NAMES_ABSENT:
            assert name not in low, (where, name)
        # Only October, and only 30: the other months are caught by the months pattern too.
        assert not _MONTHS.search(body.replace("October", "")), where
    # The audit comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    src = _template_source()
    for word in ("Annakut", "Gujarat", "Diwali", "Indra"):
        assert word in src and word not in rendered, word
    # Positive controls: every class catches every word it exists for.
    for cls, (rx, positives) in GV_CLASSES.items():
        assert len(positives) >= 15, cls
        for written in positives:
            assert re.search(rx, written, re.IGNORECASE), (cls, written)
            assert GV_BAN.search(written), (cls, written)
    # Survivor controls: the words the page DOES print trip no class, and each is printed on the page or the entry.
    whole = rendered + " " + registry
    for survivor in _SURVIVORS:
        assert not GV_BAN.search(survivor), survivor
        assert survivor.lower() in whole.lower(), survivor
    for sentence in SENTENCES + (TIP,) + LABELS + tuple(HEADINGS):
        assert not GV_BAN.search(sentence), sentence
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "ravine", "festival", "Moon", "Friday", "Saturday", "Pratipada", "Amavasya", "Krishna Amavasya",
                 "civil days", "ephemeris", "the sunrise rule gives the same day", "in the evening on Friday",
                 "more than 22 hours", "just after Saturday’s sunset", "30th", "the 1st", "Govardhan Puja 2027", "message", "writer",
                 "flourishing", "dependent", "the Full Moon", "Shukla", "waxing", "fortnight", "a time that differs by city",
                 "a local panchang", "suit any rite", "Kartika", "Shukla Pratipada", "the waxing, Shukla, fortnight",
                 "purnimanta", "amanta", "suklanta", "first tithi", "the same tithi", "both counts",
                 "Saturday’s is the only sunrise inside it", "Kartika Shukla Pratipada is the same tithi"):
        assert not GV_BAN.search(safe), safe
    # Deliberate hazard probes: bare "Krishna" is banned, "Krishna Amavasya" is not; "Govardhan Puja" is not, any other Govardhan is;
    # "Puja" alone is banned; "a rite" is banned, "suit any rite" is not; "more than 22 hours" is not, "a little under" is.
    assert GV_BAN.search("Krishna") and not GV_BAN.search("Krishna Amavasya") and GV_BAN.search("Krishna and the gopis")
    assert GV_BAN.search("Krishna Pratipada") and GV_BAN.search("Lord Krishna")
    assert not GV_BAN.search("Govardhan Puja") and GV_BAN.search("Govardhan hill") and GV_BAN.search("Govardhan")
    assert GV_BAN.search("Govardhan Parvat") and GV_BAN.search("Annakut") and GV_BAN.search("puja")
    assert GV_BAN.search("a puja") and GV_BAN.search("Lakshmi Puja") and not GV_BAN.search("the Govardhan Puja date")
    assert GV_BAN.search("a rite") and not GV_BAN.search("suit any rite") and GV_BAN.search("these rites suit it")
    assert GV_BAN.search("window of time") and not GV_BAN.search("window for any rite") and GV_BAN.search("fourteen diyas")
    assert not GV_BAN.search("the first tithi") and GV_BAN.search("at the pradosh") and GV_BAN.search("the night")
    assert not GV_BAN.search("fortnight") and GV_BAN.search("midnight") and GV_BAN.search("a little under 22 hours")
    assert not GV_BAN.search("more than 22 hours") and GV_BAN.search("more than 23 hours") and GV_BAN.search("about 22 hours")
    assert GV_BAN.search("early evening") and not GV_BAN.search("in the evening on Friday") and GV_BAN.search("shortly after sunset")
    assert not GV_BAN.search("just after Saturday’s sunset") and GV_BAN.search("at 19:06") and GV_BAN.search("about an hour")
    assert GV_BAN.search("Pratipat") and not GV_BAN.search("Pratipada") and GV_BAN.search("Padyami") and GV_BAN.search("Bali Pratipada")
    assert GV_BAN.search("Ashwina") and GV_BAN.search("Dwitiya") and GV_BAN.search("Chaturdashi") and GV_BAN.search("Narak")
    # A constructed bad page: each of these, appended to a good sentence, is caught.
    for bad in ("Krishna lifted the hill on one finger for seven days.", "Annakut, the mountain of food, is offered.",
                "Indra sent the rain over Braj.", "A hill of cowdung is worshipped with parikrama.", "Fifty-six dishes are offered.",
                "Cows and bullocks are fed first.", "The Govardhan stone is given abhishek.", "In Gujarat it begins the new year.",
                "It is the day after Diwali.", "Bali Pratipada and Dyuta Krida are its names.", "Gujarati New Year is the same day.",
                "It is the first day of Vikram Samvat.", "Bhai Dooj follows two days later.", "Narak Chaturdashi comes before.",
                "Light a diya at the door.", "It begins at 19:06 IST.", "Saturday is the day after Friday’s Diwali.",
                "In 2028 it is the eighteenth.", "The lord of the tithi is the Sun.", "Drik is wrong.",
                "Drik Panchang uses the evening rule.", "It is kept every year.", "The Pratahkala muhurat is 06:31.",
                "It might fall one day earlier, on the Amavasya day.", "A lesson in sustenance.", "Avoid a wedding.",
                "In Kolkata it is the same.", "Ashwina is the month on Friday.", "It lasts a little under 23 hours."):
        assert GV_BAN.search(CI2 + " " + bad), bad


def test_gv_the_month_names_are_drik_s_and_the_derived_same_tithi_sentence_is_stated_as_unsourced(client):
    text = _text(client)
    # M1B: the amanta and suklanta definitions are the corpus's (Rao Lessons #5, as vedic_reference.md L2408-2411); the page says "the
    # reference text this site draws on calls suklanta" (not "the classical text": the corpus supports only that the reference text
    # used here uses the word suklanta, L2408 and L2413) and attributes "purnimanta" to Drik, because the corpus has the word only in an editorial
    # heading (L2406) and an audit row (L2955), never in a source quotation.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "AMANTA and SUKLANTA" in ref[2407] and "AMANTA, new months starts just after AMAVASYA" in ref[2408]
    assert "SUKLANTA, month ends" in ref[2408] + " " + ref[2409] and "with end of SUKLA PAKSHA" in ref[2409]
    assert ref[2405].startswith("**Purnimanta vs amanta is a real, sourced fork**")
    assert M1B.startswith("In the amanta reckoning a month begins just after the New Moon")
    assert "classical text" not in text and "classical text" not in M1B
    assert "which the reference text this site draws on calls suklanta and Drik Panchang calls purnimanta" in M1B
    assert M1B.endswith("a month ends with the Shukla fortnight, at the Full Moon.")
    # M1C and M1D: the month name Kartika is DRIK's (its day pages, New Delhi, fetched 2026-12-23: the 30 and 31 October pages print
    # "Kartika - Purnimanta, Kartika - Amanta"). The page ATTRIBUTES it, says it is the same in both reckonings, and the next
    # sentence says it is not a classical statement.
    assert M1C == "Drik Panchang names the month of this day Kartika in both the purnimanta and the amanta reckoning."
    assert M1D == "These are Drik Panchang’s names, not a classical statement."
    assert text.index(M1B) < text.index(M1C) < text.index(M1D) < text.index(M1E)
    # M1E is the site's own DERIVATION (no corpus line states the purnimanta naming rule): "the same tithi under either" follows from
    # Drik's two Kartika listings for the day and the corpus's two reckonings. The template's audit comment says so; the page does
    # not claim it is classical, never prints Ashwina (Friday's amanta month, a different day) and never says which reckoning to
    # follow (no choice exists, so no sentence asks for one).
    assert M1E == ("On this site’s reading of the two month-end conventions, the waxing fortnight carries the same month name under both counts, so Kartika Shukla Pratipada is the same "
                   "tithi under either.")
    assert "classical" not in M1E and "Drik" not in M1E and "follow" not in text and "which reckoning" not in text
    src = " ".join(_template_source().split())
    assert "[UNSOURCED-derived]" in src and "same tithi" in src
    assert "every state" not in text and "every state" not in _registry_text() and "Gujarat" not in text
    assert [x for x in re.split(r"(?<=\.)\s+", text) if "Kartika" in x and "Drik Panchang" not in x] == [M1E]
    # The corpus has ONE line with a word-bounded "Kartika" (L3111, three mentions in the Chaturmas row: a Raman marriage and
    # house-building month list, never for this day) and none for "Ashwin(a)" or "Kartik": so the month name is not asserted as
    # classical.
    whole = "\n".join(p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md")))
    assert len(re.findall(r"\bkartika\b", whole)) == 3 and not re.search(r"\bashwina?\b", whole) and not re.search(r"\bkartik\b", whole)
    hit_lines = [(p.name, n) for p in sorted(_KNOWLEDGE.glob("*.md"))
                 for n, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1) if re.search(r"\bkartika\b", ln, re.I)]
    assert hit_lines == [("vedic_reference.md", 3111)], hit_lines
    assert "Kartika" in ref[3110] and "Chaturmas" in ref[3110] and "House-building" in ref[3110]
    # Controls: "classical" is not said of Kartika, the purnimanta name or the derived sentence.
    assert "classical" not in CI1 and "classical" not in M1C and "Kartika" not in M1B and "Ashwina" not in M1B
    assert "purnimanta" not in M1B.replace("Drik Panchang calls purnimanta", "")
    assert "Kartika" in M1C and "Ashwina" not in M1C and "both" in M1C


def test_gv_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert 3 <= len(a.faqs) <= 4
    assert a.title == "Govardhan Puja 2027: Date and How the Day Is Reckoned"
    assert a.seo_title == "Govardhan Puja 2027: Saturday, 30 October"
    assert a.seo_description == ("Govardhan Puja 2027: Drik Panchang lists Saturday, 30 October, and the sunrise rule in New Delhi "
                                 "gives the same day. How the day is reckoned.")
    assert a.summary == ("Drik Panchang (New Delhi) lists Govardhan Puja on Saturday, 30 October 2027; this site's own sunrise "
                         "rule for New Delhi gives the same day. This page states the date and how the sunrise rule is applied, "
                         "with no clock time and no window for any rite.")
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    # The related cards are the registry's own, each a page that exists, and NOT the older diwali-muhurat-2026 or karva-chauth-2026
    # pages (their copy is unsourced rite copy).
    assert a.related == ("diwali-2027", "narak-chaturdashi-2027", "navratri-2027", "bhai-dooj-2027")  # 4th card: slice 33 inbound edge
    assert all(get_article(s) is not None for s in a.related)
    assert not [s for s in a.related if s in ("karva-chauth-2026", "diwali-muhurat-2026", "dhanteras-2027")]
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # Appended after Narak Chaturdashi 2027 (the registry order the festivals card depends on): this page was the LAST article until
    # Bhai Dooj 2027 (slice 33) was appended behind it, so it is the second-to-last. The
    # stem "govardhan-puja" is nothing else's prefix, so `learn_article_for` finds this page and no other.
    assert [x.slug for x in ARTICLES if x.slug.startswith("govardhan-puja")] == [SLUG]
    # Chhath Puja 2027 (slice 34) is now the LAST article: any "last", "second-to-last" or "before those" in the comment above
    # predates it, and the pins below are the authority.
    assert ARTICLES[-1].slug == "chhath-puja-2027"  # slice 34; every pin below shifted by one again
    assert ARTICLES[-2].slug == "bhai-dooj-2027"  # slice 33; every pin below shifted by one again
    assert ARTICLES[-3] is a and ARTICLES[-4].slug == "narak-chaturdashi-2027" and ARTICLES[-5].slug == "dhanteras-2027"
    assert ARTICLES[-6].slug == "karva-chauth-2027" and ARTICLES[-7].slug == "sharad-purnima-2027"
    assert len(ARTICLES) == 115
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence (the page never repeats the card's
    # Drik-attributed note, its tithi sentence or its no-source lines, and none of the OLD copy survives anywhere).
    row = next(f for f in FESTIVALS if f.slug == "govardhan-puja")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    # MEASURED 2026-12-23 after this slice: the row has 7 fragments (four fields split on . ; and the dash: 1 + 2 + 3 + 1, the dash
    # in note_hi); a row that shrank would lower this floor on purpose.
    assert n_sentences >= 7, n_sentences
    for word in ("lifted", "annakut", "cowdung", "parikrama", "shila", "abhishek", "braj", "indra", "gujarat", "fifty-six", "the hill",
                 "mount", "bullocks", "the day after", "new year", "sustenance", "lesson", "miracle"):
        assert word not in page, word
    # The registry's observance_window and rule are data here, never printed or repeated.
    assert row.observance_window == "Pratipada tithi, as listed by Drik Panchang (New Delhi)"
    assert row.rule == "Kartika Shukla Pratipada, as listed by Drik Panchang (New Delhi)"
    assert "observance_window" not in page and "kartika shukla pratipada, as listed" not in page and "prevailing" not in page
    assert "need not be the same" not in page and "we cite no source" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert not getattr(a, "llm_summary", "")
    # The registry copy was rewritten to Drik's attribution in this slice (a #2087-style follow-up); the old claims went with it.
    assert row.note_en.startswith("Listed by Drik Panchang (New Delhi)")
    assert "the day after Diwali" not in " ".join(row.significance.split()) and "Krishna" not in row.significance
    # Controls: a copied registry sentence would be caught by the comparison above.
    first = " ".join(re.split(r"(?<=[.;—।])\s+", row.significance)[0].lower().split())
    assert first and first in (first + " " + page)


def test_gv_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them(client):
    from astro_ai.learn_registry import ARTICLES

    a = _article()
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert (q1["q"], q2["q"], q3["q"]) == FAQ_Q
    # 1: the one date with its source and the same-day statement: CI1 and CI2.
    assert q1["a"] == (CI1 + " " + CI2).replace("’", "'")
    assert q1["a"].startswith(f"Drik Panchang (New Delhi) lists Govardhan Puja on {_day(_sat())}, in Kartika, Shukla Pratipada.")
    # 2: the rule, the sunrise tithis, the window words, the source of the window and the one sunrise: R2, R2B, W1, T1.
    start, end = _gv_bounds()
    sw, ew, dw = _start_words(start), _end_words(end), _duration_words(start, end)
    assert q2["a"] == " ".join((R2, R2B, W1[:-1] + " (computed here, not taken from Drik Panchang).", T1)).replace("’", "'")
    assert (f"reads the Pratipada as beginning {sw}, and ending {ew}, so it lasts {dw} (computed here, not taken from Drik "
            "Panchang).").replace("’", "'") in q2["a"]
    assert q2["a"].startswith("A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days.")
    assert q2["a"].endswith("so Saturday's is the only sunrise inside it.")
    assert "rule Drik" not in q2["a"] and "Drik Panchang applies" not in q2["a"] and "because" not in q2["a"]
    # 3: what the page does not give, in its own words (the page's closing callout, condensed).
    assert q3["a"] == " ".join((C1, C2, "This site has no sourced statement of any of these.", C4,
                                "The sunrise-rule placement on Saturday, and the start and end of the Pratipada, are this site’s "
                                "own computation.")).replace("’", "'")
    for f in a.faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        for other in ("2026", "2028", "29 October", "31 October", "Monday", "Tuesday", "Wednesday", "Thursday", "Sunday"):
            assert other not in both, other
        assert not GV_BAN.search(both.replace("'", "’")), (f["q"], GV_BAN.search(both.replace("'", "’")).group(0))
        assert set(re.findall(r"\d+", both)) <= {"2027", "30", "22", "1"}, f["q"]
    # `because` appears nowhere in the entry.
    assert sum((f["q"] + " " + f["a"]).lower().count("because") for f in a.faqs) == 0
    # Textually distinct from every other article's FAQ answers, and from each other. FAQ 3 opens with the same two sentences as the
    # Dhanteras and Narak 2027 entries' FAQ 3 (the page's closing callout does too: the pages say the same thing about themselves),
    # so the mutation rows on any of them quote the tail that names their own weekday, and must stay unique (the preflight checks it).
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not ({f["a"] for f in a.faqs} & others)
    assert len({f["a"] for f in a.faqs}) == len(a.faqs)
    nc = next(x for x in ARTICLES if x.slug == "narak-chaturdashi-2027")
    assert nc.faqs[2]["a"].startswith(q3["a"][:100]) and nc.faqs[2]["a"] != q3["a"]
    assert "The Thursday date" in nc.faqs[2]["a"] and "The Thursday date" not in q3["a"]
    # Controls: the distinctness test would catch a copied answer (Narak's FAQ 3 is the nearest neighbour).
    assert nc.faqs[2]["a"] not in {f["a"] for f in a.faqs}
    assert ({nc.faqs[2]["a"]} & others) and not ({nc.faqs[2]["a"]} & {f["a"] for f in a.faqs})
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


def test_gv_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
    import pytest

    from astro_ai import llm, storage

    def boom(*a, **k):
        raise AssertionError("the Govardhan Puja page must not call the LLM or storage")

    for mod, names in ((storage, ("get", "put", "get_json", "put_json", "update_json", "delete", "_client")),
                       (llm, ("generate_reading", "generate_outlook_reading", "generate_ask_answer",
                              "generate_dasha_deep_dive", "generate_rashifal_for_rashi"))):
        for name in names:
            assert hasattr(mod, name), name
            monkeypatch.setattr(mod, name, boom)
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    assert "Govardhan Puja 2027" in r.text
    # Control: the patch is live (a patched storage call raises), so a page that called it would have failed.
    with pytest.raises(AssertionError):
        storage.get("x")
    with pytest.raises(AssertionError):
        llm.generate_reading()


def test_gv_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 0
    # The links are the festivals page twice (D2, the closing callout) and the Panchang twice (the tip, the city sentence).
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 2
    assert 'href="/learn/' not in _template_nocomment() and "|safe" not in _template_source()
    low = html.lower()
    for word in ("diwali", "navratri", "karva", "sharad", "dhanteras", "narak", "lakshmi", "kubera", "pitru", "dosh", "vivah",
                 "muhurat", "remed", "saturn", "jupiter", "manglik", "griha", "wedding", "gochar", "hartalika", "onam", "mahalaya",
                 "vrat", "diwali-muhurat-2026", "karva-chauth-2026", "dhanteras-2027", "narak-chaturdashi-2027", "bhai dooj"):
        assert word not in low, word


def test_gv_narak_links_here_the_edge_reaches_the_sitemap_the_index_and_there_is_no_shadow(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for, next_with_articles
    from astro_ai.learn_registry import get_article
    from astro_ai.routes import festivals as festivals_route

    nk = get_article("narak-chaturdashi-2027")
    assert SLUG in nk.related and nk.related[-1] == SLUG
    assert nk.related == ("dhanteras-2027", "diwali-2027", "karva-chauth-2027", SLUG)
    # The inbound edge is a related card on Narak's page: a crawlable link, once, with no edit to its template.
    host = client.get("/learn/narak-chaturdashi-2027/")
    assert host.status_code == 200 and host.text.count(f'href="/learn/{SLUG}/"') == 1
    nk_src = _source_of("narak-chaturdashi-2027")
    assert f'href="/learn/{SLUG}/"' not in nk_src and SLUG not in nk_src and nk_src.startswith("{# lastmod: 2026-12-23 #}")
    # Narak's page still names Govardhan nowhere in its body (its own claims test pins the bans): the card renders outside <article>.
    host_text = _html.unescape(_squash(_article_element(host.text))).lower()
    assert "govardhan" not in host_text and "govardhan" not in _nocomment(nk_src).lower()
    # This page links to Diwali, Narak Chaturdashi, Navratri and Bhai Dooj 2027 (the fourth card, slice 33) as related cards, once each,
    # and not to the older pages. The Bhai Dooj card renders outside <article> (the body test above reads only the article element).
    page = _page(client)
    for slug in ("diwali-2027", "narak-chaturdashi-2027", "navratri-2027", "bhai-dooj-2027"):
        assert page.count(f'href="/learn/{slug}/"') == 1, slug
    assert "karva-chauth-2026" not in page and "diwali-muhurat-2026" not in page
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text
    # Controls: no other 2027 festival page's template was edited to link here (Narak's links here through the registry's `related`
    # tuple only).
    # #1636: the Diwali/Navratri host that links here once, on words it already printed, is left out of this loop.
    for other in ("dhanteras-2027", "dussehra-2027", "navratri-2027", "onam-2027", "pongal-2027",
                  "krishna-janmashtami-2027", "hartalika-teej-2027", "rishi-panchami-2027", "anant-chaturdashi-2027",
                  "pitru-paksha-2027", "mahalaya-amavasya-2027", "sharad-purnima-2027", "karva-chauth-2027", "karva-chauth-2026",
                  "narak-chaturdashi-2027", "diwali-muhurat-2026", "pitru-dosh", "vivah-muhurat-2027"):
        assert f'href="/learn/{SLUG}/"' not in _source_of(other), other
    # NO SHADOW (unlike Diwali and Karva Chauth, #1764): `learn_article_for` matches by slug prefix and returns the FIRST article, and
    # no older govardhan-puja page exists, so the /festivals card and the homepage strip link THIS page from the day it lands.
    row = next(f for f in FESTIVALS if f.slug == "govardhan-puja")
    assert learn_article_for(row).slug == SLUG
    assert get_article("govardhan-puja-2026") is None
    # /festivals cuts its cards to six months ahead, so the card for 30 October 2027 is on the page from late April 2027: `today` is
    # pinned, so the test does not depend on the date it runs. MEASURED (2026-12-23, today pinned to 2027-05-15): the card shows the
    # REGISTRY's day, "30 October 2027 · Saturday", and links this page.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 5, 15))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2027-10-30" in r.text and f"/learn/{SLUG}/" in r.text
    flat = _flat(r.text)
    assert re.search(r"Govardhan Puja गोवर्धन पूजा .{0,40}?30 October 2027 · Saturday", flat)
    assert "Read the full guide: Govardhan Puja 2027: Date and How the Day Is Reckoned" in flat
    # DATA FLAG 1 (resolved in this slice): the card carries the registry's Drik-attributed copy and its no-source observance line.
    assert row.observance in flat and row.significance in flat
    guide = flat.index("Read the full guide: Govardhan Puja 2027")
    card = flat[flat.rindex("Govardhan Puja गोवर्धन पूजा", 0, guide): guide]  # this card only: the other cards' copy has cowdung etc.
    assert row.significance in card and row.observance in card
    assert "the day after Diwali" not in card and "cowdung" not in card and "fifty-six" not in card and "Annakut" not in card
    assert "Krishna" not in card and "Braj" not in card and "Gujarat" not in card and "lesson" not in card
    # The homepage "Coming up" strip uses the same helper. MEASURED (2026-12-23): from 1 August 2027 the order is (date, priority,
    # slug); Narak Chaturdashi (2027-10-28) is the SIXTEENTH, Diwali's page diwali-2027 (2027-10-29; diwali-muhurat-2026 before #2123 made the lookup year-aware) the
    # SEVENTEENTH and THIS page (2027-10-30) the EIGHTEENTH.
    strip17 = [(str(d), art.slug) for d, _f, art in next_with_articles(date(2027, 8, 1), 17)]
    assert strip17[-1] == ("2027-10-29", "diwali-2027") and SLUG not in [s for _d, s in strip17]
    strip18 = [(str(d), art.slug) for d, _f, art in next_with_articles(date(2027, 8, 1), 18)]
    assert strip18[-4:] == [("2027-10-27", "dhanteras-2027"), ("2027-10-28", "narak-chaturdashi-2027"),
                            ("2027-10-29", "diwali-2027"), ("2027-10-30", SLUG)]
    # Year-blindness of the card, as for every festival: once 2027's day has passed the card carries 2028's date (18 October 2028)
    # and still links the 2027 page (the page says 2027 only), recorded as data (and 2028-10-18 is the Drik-listed day the sunrise
    # rule does not give: the kshaya data).
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 4, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2028-10-18" in r.text and "2027-10-30" not in r.text
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert f"/learn/{SLUG}/" not in r.text and row.dates[2028] == "2028-10-18"
    assert re.search(r"Govardhan Puja गोवर्धन पूजा .{0,40}?18 October 2028 · Wednesday", _flat(r.text))
    # Control: the page itself prints neither of the other years' dates.
    body = _text(client)
    assert "2026" not in body and "2028" not in body and "18 October" not in body and "10 November" not in body


def test_gv_the_panchang_pages_show_the_pratipada_at_sunrise_on_the_saturday_and_the_registry_copy_as_it_ships(client):
    # DATA (measured 2026-12-23, New Delhi): /panchang/2027-10-30 reads Shukla Pratipada at sunrise and carries the registry's
    # Drik-attributed note_en in its festival box; the Friday reads Krishna Amavasya and the Sunday Shukla Dwitiya at sunrise and carry
    # no Govardhan Puja box. This page states the Saturday and the Pratipada, and none of the registry copy.
    fri = _flat(client.get("/panchang/2027-10-29?city=New Delhi").text)
    sat = _flat(client.get("/panchang/2027-10-30?city=New Delhi").text)
    sun = _flat(client.get("/panchang/2027-10-31?city=New Delhi").text)
    assert "Krishna Amavasya at sunrise" in fri and "Shukla Pratipada at sunrise" in sat and "Shukla Dwitiya at sunrise" in sun
    assert "Govardhan Puja" in sat and "Govardhan Puja" not in fri and "Govardhan Puja" not in sun
    from astro_ai.festival_registry import FESTIVALS

    row_note = next(f for f in FESTIVALS if f.slug == "govardhan-puja").note_en
    assert row_note.startswith("Listed by Drik Panchang (New Delhi)")
    assert row_note in sat and row_note not in fri and row_note not in sun
    assert "Mt Govardhan" not in sat and "annakut" not in sat.lower() and "honour cows" not in sat
    # The same registry note_en ships to the emails and the rashifal prompt through FESTIVALS_BY_DATE (festivals.py); DATA.
    from astro_ai import festivals

    entries = festivals.FESTIVALS_BY_DATE[2027]["2027-10-30"]
    assert [e["slug"] for e in entries if e["slug"] == "govardhan-puja"] == ["govardhan-puja"]
    for day in ("2027-10-29", "2027-10-31"):
        assert day not in festivals.FESTIVALS_BY_DATE[2027] or not [
            e for e in festivals.FESTIVALS_BY_DATE[2027][day] if e["slug"] == "govardhan-puja"]
    # Controls: the page the new article describes is none of that copy.
    text = _text(client)
    assert "Krishna lifted" not in text and "Indra" not in text and "Annakut" not in text and "cows" not in text.lower()


def test_gv_the_hero_is_three_gold_ticks_and_one_dark_bar_to_scale_lying_across_only_the_middle_one(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert 'id="title-gv27"' in svg and 'id="desc-gv27"' in svg and 'aria-labelledby="title-gv27 desc-gv27"' in svg
    nocomment = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    assert "Govardhan Puja 2027" in svg and "Narak" not in nocomment and "Diwali" not in nocomment and "Dhanteras" not in nocomment
    assert "Lakshmi" not in svg and "Krishna" not in nocomment and "Annakut" not in nocomment and "Sharad" not in nocomment
    assert "<text" not in svg and "<image" not in svg and "<circle" not in svg and "<ellipse" not in svg
    # The header comment says what the picture is NOT.
    header = re.search(r"<!--(.*?)-->", svg, flags=re.S).group(1)
    assert "states no date, time or verdict" in " ".join(header.split())
    visible = nocomment.lower()
    for word in ("flame", "lamp", "diya", "pot", "bath", "oil", "face", "figure", "star", "bow", "arrow", "deity", "text", "image",
                 "circle", "moon", "sun", "leaf", "grain", "wave", "thread", "knot", "idol", "bowl", "night", "disc", "demon", "hill",
                 "mountain", "cow", "umbrella", "finger", "rain"):
        assert not re.search(rf"\b{word}\b", visible), word
    # Palette: only the three brand colours.
    colours = {c.upper() for c in re.findall(r"#[0-9a-fA-F]{6}\b", visible)}
    assert colours == {"#C8A44D", "#140F1C", "#FAF6EF"}, colours
    # Geometry, derived rather than typed: THREE gold vertical ticks (three sunrises: Friday, Saturday, Sunday) and one dark bar that
    # begins BETWEEN the first two and ends BETWEEN the last two (a span that holds exactly one sunrise, Saturday's, with margin on
    # both sides), TO SCALE: the tick spacing is one day, so the bar's left edge is the start's distance after Friday's sunrise and
    # its right edge the end's.
    ticks = [tuple(map(float, m)) for m in re.findall(r'<path d="M(-?\d+\.?\d*) (-?\d+\.?\d*)L(-?\d+\.?\d*) (-?\d+\.?\d*)"', svg)]
    assert len(ticks) == 3 and len(re.findall(r"<path ", svg)) == 3
    for x1, y1, x2, y2 in ticks:
        assert x1 == x2 and y1 != y2  # vertical
    ticks.sort()
    (t1, ya1, _a, yb1), (t2, ya2, _b, yb2), (t3, ya3, _c, yb3) = ticks
    assert t1 < t2 < t3 and (ya1, yb1) == (ya2, yb2) == (ya3, yb3)  # the same span, side by side
    assert abs((t2 - t1) - (t3 - t2)) < 0.5  # one day apart, evenly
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
    # To scale, from the ephemeris: Friday's sunrise to the start is 12.6 h and to the end 35.4 h of a 24 h tick spacing.
    start, end = _gv_bounds()
    day_px = t2 - t1
    want_left = t1 + day_px * (start - _sun(_fri())[0]).total_seconds() / 86400
    want_right = t1 + day_px * (end - _sun(_fri())[0]).total_seconds() / 86400
    assert abs(bx - want_left) <= 6 and abs(bx + bw - want_right) <= 6, (bx, want_left, bx + bw, want_right)

    # Controls: a bar that starts at a tick, covers two ticks, or ends before the middle tick, would fail the checks above.
    def begins_ok(x):
        return t1 + half + 20 < x < t2 - half - 20

    def ends_ok(e):
        return t2 + half + 10 < e < t3 - half - 20

    assert begins_ok(bx) and not begins_ok(t1) and not begins_ok(t2) and not begins_ok(t2 + 10)
    assert ends_ok(bx + bw) and not ends_ok(t2) and not ends_ok(t3) and not ends_ok(bx + 10) and not ends_ok(t3 + bw)
    assert not (abs(t1 + day_px * 0.25 - want_left) <= 6) and not (abs(t1 + day_px * 1.0 - want_right) <= 6)
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)
    assert client.get(f"/static/learn/{SLUG}/hero.svg").status_code == 200


def test_gv_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # The page asserts no rule of its own for the festival because knowledge/*.md has none: a zero for the TERMS, not the concept, and
    # data/ was absent (no source book was present, so scripts/corpus_search.py --absent could not run): this is a word-bounded scan
    # of the 11 knowledge/*.md files only. When a source lands this turns red and the page's claim that it gives the Saturday as
    # Drik's is to be revisited, not edited around.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\bgovardhan", r"\bannakut", r"\bbali\b", r"\bgujarat", r"\bkartik\b", r"\bbraj", r"\bvraj", r"\bgovatsa",
                 r"\bdyuta", r"\bashwina?\b", r"\bdiwali", r"\bdeepavali", r"\bnarak", r"\bdhanteras(?! )", r"\bsamvat",
                 r"\bparikrama", r"\bshila\b", r"\babhishek", r"\bkshaya", r"\bkarva", r"\bnavratri", r"\bdussehra", r"\bmahalaya"):
        if term == r"\bdhanteras(?! )":
            continue  # Dhanteras is on one audit line (L3117), pinned in the Narak and Dhanteras files
        assert not re.search(term, whole), term
    # "Pratipada", "Pratipat" and "Padyami" are on exactly ONE line (L2129, the Table 3 row): a tithi classification, never a festival
    # source, and the page says nothing of the other two spellings.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    for term in (r"\bpratipada\b", r"\bpratipat\b", r"\bpadyami\b"):
        assert [n for n, ln in enumerate(ref.splitlines(), 1) if re.search(term, ln, re.I)] == [2129], term
        assert len(re.findall(term, whole)) == 1, term
    # "Dwitiya" is on exactly one line (L2130, the next Table 3 row), never printed.
    assert [n for n, ln in enumerate(ref.splitlines(), 1) if re.search(r"\bdwitiya\b", ln, re.I)] == [2130]
    # "Kartika" is on exactly ONE line (L3111, three mentions in the Chaturmas row: a Raman marriage and house-building month list),
    # never for this day.
    assert len(re.findall(r"\bkartika\b", whole)) == 3 and len([ln for ln in whole.splitlines() if re.search(r"\bkartika\b", ln)]) == 1
    # "Indra" is on 12 lines (MEASURED 2026-12-23: grahas.md L121-122, vedic_reference.md L1684, L1686, L2216-2219, L2230, L2233, L2305
    # and L2530), every one a nakshatra or graha deity, a count, or a note about a scan: none is about a festival, a hill or the rain.
    indra_lines = [(p.name, n, ln.strip().lower()) for p in sorted(_KNOWLEDGE.glob("*.md"))
                   for n, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1) if re.search(r"\bindra\b", ln, re.I)]
    assert len(indra_lines) == 12 and [(a, b) for a, b, _c in indra_lines][:2] == [("grahas.md", 121), ("grahas.md", 122)]
    assert not [x for x in indra_lines if re.search(r"govardhan|rain|hill|braj|krishna|festival|puja", x[2])]
    # "Purnimanta" is in the corpus only in an editorial heading (L2406), an audit row (L2955) and the #2133 derived addendum (L3568+,
    # not a quoted source), never in a quoted source.
    assert len(re.findall(r"\bpurnimanta\b", whole)) == 3 and "**Purnimanta vs amanta is a real, sourced fork**" in ref
    # Table 3 (the Pratipada and Amavasya rows), the sunrise rule, the 12 degree definition and the amanta naming.
    assert "| 1st | 16th | Pratipat / Pratipada / Padyami | Sun |" in ref and "| — | 30th | Amavasya (New Moon) | Rahu |" in ref
    assert "Look at the sunrise to determine a Tithi." in ref and "a Tithi may span 2 civil days" in ref
    assert "paksha first, then tithi name" in ref and "tithis 1–15 are Shukla and\n16–30 Krishna" in ref
    assert "A tithi can exceed 24 hours" in ref and "changes by exactly 12°" in ref
    assert "AMANTA and SUKLANTA" in ref and "In\n> AMANTA, new months starts just after AMAVASYA" in ref
    # Controls: the scan does find terms that ARE there.
    assert any("tithi" in t for t in texts) and any("amanta" in t for t in texts) and any("pratipada" in t for t in texts)
    assert re.search(r"\bpitru dosh\b", whole) and re.search(r"\bpitris\b", whole) and re.search(r"\bsuklanta\b", whole)
    assert re.search(r"\bindra\b", whole) and re.search(r"\bvamana\b", whole)


def test_gv_the_pratipada_starts_when_diwali_amavasya_ends():
    """The Amavasya the Diwali page describes ends at the instant the Pratipada here begins. The instant is DERIVED by bisection
    (no shared helper module), and the other page's own words are read from its template, so a page that moved its wording off its
    own numbers turns this red."""
    fri, sat = _fri(), _sat()
    start, end = _gv_bounds()
    # Diwali: the Amavasya is the tithi at Friday's sunrise; it ENDS (page: "ending in the early evening on Friday, after sunset")
    # when the Pratipada begins.
    a_start, a_end = _bounds(_sun(fri)[0], _AMAVASYA)
    assert abs((a_end - start).total_seconds()) <= 2
    assert a_end.date() == fri and timedelta(0) < a_end - _sun(fri)[1] < timedelta(hours=4) and a_end < _at(sat, 0)
    dv_text = _html.unescape(_squash(_nocomment(_source_of("diwali-2027"))))
    assert "ending in the early evening on Friday, after sunset" in dv_text
    own = _visible_template_text()  # this page's own words, read from its template (W1 is only the contract's copy)
    assert f"reads the Pratipada as beginning {_start_words(start)}" in own and _start_words(a_end) == _start_words(start)
    assert f"ending {_end_words(end)}," in own and f"so it lasts {_duration_words(start, end)}." in own
    assert f"reads the Pratipada as beginning {_start_words(start)}" in W1 and f"ending {_end_words(end)}," in W1
    # The Dwitiya after the Pratipada is the tithi at Sunday's sunrise and begins when the Pratipada ends; the Diwali page says
    # nothing of it and this page never names it.
    d_start, _d_end = _bounds(_sun(_sun_day())[0], _DWITIYA)
    assert abs((d_start - end).total_seconds()) <= 2
    # The Diwali page already agrees with this one on the sunrise tithis ("at Friday's sunrise it is Amavasya, and at Saturday's
    # sunrise it is Pratipada") and names Govardhan Puja only as a day that "comes after" Diwali, with no date; this page names the
    # Amavasya once (R2B's "Krishna Amavasya") and never Diwali. DATA: the Diwali page's sentence is the cross-page agreement.
    assert "at Friday’s sunrise it is Amavasya, and at Saturday’s sunrise it is Pratipada" in dv_text
    assert "Govardhan Puja and Bhai Dooj come after it; this page gives no date for any of them" in dv_text
    assert "Diwali" not in own and own.count("Amavasya") == 1
    assert W1.count("Friday") == 2 and W1.count("Saturday") == 2
    # Controls: an instant moved by a minute still agrees; one moved by an hour does not, so the 2 s bound is not vacuous.
    assert abs(((a_end + timedelta(minutes=1)) - start).total_seconds()) > 2
    assert abs(((d_start + timedelta(hours=1)) - end).total_seconds()) > 2
