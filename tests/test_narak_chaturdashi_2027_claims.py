"""#2048 (slice 31): /learn/narak-chaturdashi-2027/ states ONE date for Narak Chaturdashi 2027, Thursday 28 October 2027 (Drik
Panchang, New Delhi; the registry's `narak-chaturdashi` row, "Kartika Krishna Chaturdashi"), says that this site's own sunrise
rule for New Delhi gives the SAME day, how the sunrise rule is applied (Trayodashi at Wednesday's sunrise, Chaturdashi at
Thursday's, exactly one sunrise inside it), the window of the Chaturdashi in WORDS only, the two month names Drik prints for the
day (Kartika, and Ashwina in the amanta reckoning, both attributed to Drik), and nothing else.

THE FINDING (#2048), recorded, never printed as a claim: like Dhanteras (and unlike Sharad Purnima, Karva Chauth and Sarva Pitru
Amavasya) the registry's day and this site's sunrise rule AGREE in 2027. Krishna Trayodashi (0-based `chart._tithi_at` index 27) is
running at Wednesday's New Delhi sunrise and Krishna Chaturdashi (index 28) at Thursday's, with exactly ONE sunrise inside it: the
Chaturdashi runs Wednesday 22:50:22 to Thursday 20:48:36 IST (21 h 58 m 15 s), so it BEGINS ON WEDNESDAY AND ENDS ON THURSDAY, the
start 5 h 09 m after Wednesday's sunset 17:40:42 and the end 3 h 09 m after Thursday's sunset 17:39:50, both before midnight. UNLIKE
Dhanteras it agrees in all three registry years (8 November 2026 a Sunday, 28 October 2027 a Thursday, 17 October 2028 a Tuesday:
the sunrise tithi is the Chaturdashi on each registry day), pinned as DATA and never printed: the page is 2027-only and says
"every year" nowhere. (The registry's own window was "pre-dawn, Chaturdashi prevailing", an unsourced rule, until #2122
rewrote it to Drik's attribution.) The 22 h margin is only 1 m 45 s ("a little under 22 hours" is pinned as [21 h 30 m, 22 h)); the page never says "22 hours". Kolkata,
Guwahati and Mumbai give the same 27 / 28 / 29 at the three sunrises.

Because the two sources agree there is no second date: the page prints "28 October 2027" ONCE, on its own physical line, attributed
to Drik Panchang, and the date gate reads it against the registry's `narak-chaturdashi` source. NO ComputedSource key is added to
scripts/verify_learn_article_dates.py. HAND_ALIASES in that script maps "chhoti diwali", "naraka chaturdashi" and "kali chaudas" to
this festival, so none of them may appear on any line of the page (pinned). The window is printed in words and this file pins the
words as inequalities against the ephemeris, with Drik's printed times as DATA, never printed: Drik's day pages print Trayodashi
"upto 10:49 PM" (27 October), Chaturdashi "upto 08:47 PM" (28 October) and Amavasya "upto 07:05 PM" (29 October) (New Delhi,
fetched 2026-12-23, HTTP 200), 1 m 22 s and 1 m 36 s before the site's first two instants. The festival's own puja-timings page
404s and is never cited. Drik also LISTS Kali Chaudas on the Wednesday and Kali Puja and Tamil Deepavali on the Thursday (DATA
ONLY: the page names none of them, and Drik states no rule for placing the festival).

The Wednesday 22:50 start is the SAME instant the Dhanteras page's Trayodashi ends, and the Thursday 20:48 end is the Amavasya
start that /learn/diwali-2027/ describes as "the late evening on Thursday" (both derived and compared within 2 s below; no shared
helper module).

Corpus (src/astro_ai/knowledge/vedic_reference.md): the 12 degree definition L2108-2112; Krishna 16-30, waning L2118-2121; Table 3
rows "13th | 28th | Trayodasi" L2141 and "14th | 29th | Chaturdasi" L2142 (the lords are never printed here), Amavasya L2144;
paksha-first naming L2146-2147; the sunrise rule and "a Tithi may span 2 civil days" L2379-2381; a tithi can exceed 24 hours
L2388; amanta and suklanta L2406-2411 (the page's one corpus-backed fork). The word-bounded hits in knowledge/*.md (11 files;
data/ was ABSENT, so no source book was present and scripts/corpus_search.py --absent could not run) are 0 for Narak, Naraka,
Narakasura, Chaturdashi (the table spells it Chaturdasi: L2142, L2479, L2480, a tithi classification and a muhurat statement, never
a festival source; the page says nothing of Rikta), Kali Chaudas, Roop Chaudas, abhyanga, ubtan, deepam, deepak, apamarga, Ashwina,
Diwali, Deepavali, Satyabhama and Ganga; "Kartika" is on ONE line (L3111, a Raman month list), never for this day; "Yama" is on
L1670 (the Bharani deity) and L1820 (Yama Ghantaka), never a lamp. So "Narak Chaturdashi", "Kartika", "Ashwina" and "purnimanta"
are labels attributed to Drik Panchang and to this site's festival list, never asserted as classical.

DATA FLAGS, pinned and never printed: (1) the registry row's own copy (note_en, note_hi, significance, observance) and the code
comment's "fixed by the Chaturdashi prevailing before dawn rather than at sunrise" were wholly unsourced (the pre-dawn oil bath,
the Yama lamp, Narakasura and Satyabhama, abhyanga, ubtan, apamarga, Kali Chaudas, Roop Chaudas): RESOLVED by #2122, which rewrote
the row to Drik's attribution and a no-source line (tests/test_festival_copy_2122.py); the new copy still ships to /panchang
(note_en), the emails and the rashifal prompt, and significance and observance to /festivals, and none of it is on this page (pinned
absent sentence by sentence). (2) NO SHADOW: `learn_article_for` returns the first article
whose slug starts "narak-chaturdashi-", which is THIS page, so the /festivals card and the homepage "Coming up" strip link it from
the day it lands (pinned), and the card is year-blind (a 2028 card still links the 2027 page; pinned as data). The ban list below
is class by class, each class with positive controls and each word the page DOES print with a survivor control.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "narak-chaturdashi-2027"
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
_TRAYODASHI, _CHATURDASHI, _AMAVASYA = 27, 28, 29  # 0-based `chart._tithi_at` index; the names are asserted below

# ======================================================================================================================
# THE TEMPLATE CONTRACT (this block is the spec the page is written to). The page's sentences, verbatim (typographic
# apostrophes, as the page renders them; inline tags <strong>, <em>, <a> removed). Each is the WHOLE text of its own <p>, or one
# of several sentences of a <p> as PARAS shows; each is printed exactly once.
# ======================================================================================================================
LABELS = ("In short", "Sunrise in YOUR city", "What this page does not give")
HEADINGS = ["The date, and where it comes from", "How the day is reckoned", "Purnimanta and amanta are two reckonings"]
CI1 = "Drik Panchang (New Delhi) lists Narak Chaturdashi on Thursday, 28 October 2027, in Kartika, Krishna Chaturdashi."
CI2 = "This site’s own sunrise rule, applied for New Delhi, gives the same day."
TIP = ("A tithi starts and ends at a clock time, and sunrise moves a little from city to city. Open the Panchang and use "
       "its Change city box to see sunrise and sunset for your city and any date you choose.")
D2 = "This site’s festivals page lists the same day as Narak Chaturdashi, as Drik Panchang does."
R1 = "Chaturdashi is the fourteenth tithi of a fortnight."
R1B = ("In the waning, Krishna, fortnight it is the 29th of the lunar month’s 30 tithis, and the classical table spells it "
       "Chaturdasi.")
R1C = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly 12 "
       "degrees.")
R2 = "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
R2B = ("By that rule, in New Delhi the tithi at Wednesday’s sunrise is Krishna Trayodashi, the thirteenth tithi of the waning "
       "fortnight, and at Thursday’s sunrise it is Krishna Chaturdashi, the fourteenth.")
R2C = "So by the sunrise rule, the Chaturdashi tithi falls on Thursday in New Delhi."
W1 = ("This site’s ephemeris reads the Chaturdashi as beginning late on Wednesday evening, after Wednesday’s sunset, and ending "
      "late in the evening on Thursday, after Thursday’s sunset, so it lasts a little under 22 hours.")
W1B = "These times are computed here, not taken from Drik Panchang."
T1 = "The Chaturdashi begins on Wednesday and ends on Thursday, so Thursday’s is the only sunrise inside it."
M1 = "A lunar month can be reckoned in two ways."
M1B = ("In the amanta reckoning a month begins just after the New Moon; in the other, which the classical text calls suklanta "
       "and Drik Panchang calls purnimanta, a month ends with the Shukla fortnight, at the Full Moon.")
M1C = "Drik Panchang names the month of this day Kartika in the purnimanta reckoning and Ashwina in the amanta reckoning."
M1D = "These are Drik Panchang’s names, not a classical statement, and this page does not say which reckoning to follow."
N1 = "This page reads New Delhi only; for another city, use the Panchang."
C1 = "It does not explain what the festival is, what is done on it, or how it relates to the days around it."
C2 = "It does not say which hours of any day suit any rite."
C3 = ("This site has no sourced statement of any of these, and a time that differs by city is better read from a local "
      "panchang than from a general page.")
C4 = "The Thursday date is Drik Panchang’s for New Delhi."
C5 = ("The sunrise-rule placement on Thursday, and the start and end of the Chaturdashi, are this site’s own computation, and "
      "the page carries 2027 only.")
C6 = "For the other dates this site tracks, see the festivals page."
CLOSE = " ".join((C1, C2, C3, C4, C5, C6))
# The paragraphs of the <article>, in order: nothing else is a <p>. Each is the WHOLE text of its own paragraph.
PARAS = [CI1, CI2, TIP, D2, " ".join((R1, R1B, R1C)), " ".join((R2, R2B, R2C)), " ".join((W1, W1B, T1)),
         " ".join((M1, M1B, M1C, M1D)), N1, CLOSE]
SENTENCES = (CI1, CI2, D2, R1, R1B, R1C, R2, R2B, R2C, W1, W1B, T1, M1, M1B, M1C, M1D, N1, C1, C2, C3, C4, C5, C6)
_PIECES = SENTENCES + (TIP,) + LABELS + tuple(HEADINGS)
# The raw template lines the date gate reads (comments removed): the ONE dated line, on its own physical line.
DATE_LINE = ('<p>Drik Panchang (New Delhi) lists Narak Chaturdashi on <strong>Thursday, 28 October 2027</strong>, in Kartika, '
             'Krishna Chaturdashi.</p>')
# The registry entry's FAQ answers are these sentences with straight apostrophes.
FAQ_Q = ("When is Narak Chaturdashi in 2027?", "Why is Narak Chaturdashi 2027 on a Thursday?", "What does this page not give?")
# The rest of the contract, as structure (asserted below): three callouts (In short, Sunrise in YOUR city, What this page does not
# give; classes callout callout-insight / callout-tip / callout-classic), the three H2s above in that order, the paragraph list
# PARAS, links /festivals twice (D2, C6) and /panchang twice (TIP, N1), no external link, no |safe, no /learn link in the body.
# Hero contract (asserted below): three gold vertical ticks (Wednesday, Thursday and Friday sunrises), one short dark rounded bar
# lying across ONLY the middle one; ids title-nc27 / desc-nc27; "Narak Chaturdashi 2027" in the title.

_MONTHS = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# The ban list, class by class. Written fresh for this page; never loosened. Each class: (regex, positive controls it must
# catch). Words the page DOES print are in _SURVIVORS and must trip none of them. Exempt: "Kartika" and "Ashwina" (Drik's month
# names), "Krishna" as the paksha's name (before Trayodashi / Chaturdashi or in "Krishna, fortnight"), the page's own "Narak
# Chaturdashi", "Chaturdashi" and "Trayodashi", and the corpus spellings "Chaturdasi" and "Trayodasi".
NC_CLASSES = {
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
    # the oil bath and what goes with it, and the pre-dawn window: the registry copy's own words (all 0 hits in knowledge/*.md)
    "oil_bath": (
        r"\boil\b|\bmassage|\babhyang|\bubtan|\bhaldi|\bchickpea|\bsesame|\bcoconut|\bapamarga|\bleaves\b|\bwash|\bscrub"
        r"|\bbathing|\bpre-?dawn|\bbefore (?:dawn|sunrise|daybreak)|\bdaybreak|\bbrahma|\bhaircut|\bfood\b|\bmeals?\b|\bscent"
        r"|\bperfume|\bclean|\bfinished for|\bhouse\b|\bhome\b|\bhousehold|\bthreshold",
        ("oil", "an oil bath", "massage", "abhyanga", "abhyanga snan", "ubtan", "haldi", "chickpea flour", "sesame", "coconut oil",
         "apamarga", "the leaves", "wash", "scrub", "bathing", "pre-dawn", "predawn", "before dawn", "before sunrise",
         "Brahma muhurta", "a haircut", "light food", "the meal", "perfume", "clean the house", "the household", "the threshold"),
    ),
    # the story of the day (all 0 hits in knowledge/*.md), the names it is known by elsewhere, and the people in it
    "narak_story": (
        r"\bnarakasura|\bnaraka|\bnarak(?!\s+chaturdashi\b)|\bsatyabhama|\bsixteen|\b16,?000|\bthousand|\bgang(?:a|es)\b|\bhanuman"
        r"|\bkali\b|\broop\b|\bchaudas|\bdemon|\basura|\brakshas|\bslew|\bslain|\bslay|\bkill|\bdefeat|\bvictor|\bcaptive"
        r"|\bprincess|\bhell\b|\bunderworld|\bevil|\bdarkness|\bhusband|\bwives|\bbhumi",
        ("Narakasura", "Naraka", "Naraka Chaturdashi", "Narak the demon", "Satyabhama", "sixteen thousand", "16,000", "a thousand",
         "the Ganga", "Ganges", "Hanuman", "Kali", "Kali Puja", "Roop Chaudas", "Kali Chaudas", "a demon", "the asura", "killed",
         "slain", "the victory", "captives", "the princesses", "hell", "evil", "darkness", "her husband", "the wives"),
    ),
    # the physician, the churning and the health reading of the day (all 0 hits against this day in knowledge/*.md)
    "dhanvantari_health": (
        r"\bdhanvantari|\bdhanwantari|\bdhanvantri|\bayurved|\bamrit|\bchurning|\bocean|\bsamudra|\bmanthan|\bphysician"
        r"|\bhealth|\bhealing|\bhealer|\bmedicine|\bmedical|\belixir|\bnectar|\bjayanti|\bwellbeing|\bwell-being|\bdisease",
        ("Dhanvantari", "Dhanwantari", "Ayurveda", "Ayurvedic", "amrit", "amrita", "the churning", "of the ocean", "Samudra manthan",
         "the physician", "health", "healing", "a healer", "medicine", "medical", "an elixir", "nectar", "Dhanvantari Jayanti",
         "wellbeing", "well-being", "disease", "the physician of the gods"),
    ),
    # metal, buying, wealth
    "metal_wealth": (
        r"\bmetals?\b|\bgold|\bsilver|\bbrass|\bsteel|\bcopper|\bvessels?\b|\butensil|\bjewel|\bcoins?\b|\bbuy|\bbought"
        r"|\bpurchas|\bshopping|\bwealth|\bmoney|\bdhan\b|\bprosper|\binvest|\bmercantile|\bmerchant|\btrade\b|\btrader"
        r"|\bchopda|\baccount books|\bfortune|\brich|\bfinanc|\bcash\b|\bmarket",
        ("buy metal", "metal", "gold", "silver", "brass", "steel", "copper", "a new vessel", "utensils", "jewellery", "coins",
         "buying", "bought", "a purchase", "shopping", "wealth", "money", "the dhan of the name", "prosperity", "invest",
         "mercantile", "merchants", "trade", "traders", "chopda", "account books", "fortune", "financial", "cash", "the market"),
    ),
    # lamps, Yama, the south and the threshold (Yama is on L1670 and L1820 of vedic_reference.md, never for a lamp)
    "diya_yama": (
        r"\bdiyas?\b|\bdeepam|\bdeepak|\bdipak|\bdipdan|\blamps?\b|\blit\b|\blight(?:s|ed)?\b|\byama\b|\byam\b|\bsouth|\buntimely"
        r"|\bdeath|\bdie\b|\bthreshold|\bdoor|\bnightfall|\bthirteen\b|\bfourteen\b|\bfacing\b|\bprotect|\bsafety",
        ("a diya", "diyas", "yama deepam", "deepak", "dipdan", "lamps", "a lamp is lit", "lit", "lights", "light a lamp", "Yama",
         "Yam", "the Yama deepak", "facing south", "south", "untimely death", "death", "the threshold", "the door", "nightfall",
         "fourteen diyas", "thirteen diyas", "protection", "safety", "the doorstep"),
    ),
    # deities and the lords of the day (0 hits in knowledge/*.md beyond Lakshmi's own remedies lines, never for this day)
    "lakshmi_kubera": (
        r"\blakshmi|\blaxmi|\bkubera|\bkuber\b|\bganesh|\bganapati|\bvishnu|\bnarayan|\bgoddess|\bdeit|\bgod\b|\bgods\b|\blord"
        r"|\bkrishna(?!\s+(?:trayodashi|chaturdashi)\b|, fortnight)|\bmata\b|\bmaa\b|\bdevi\b|\bdeva\b|\bshiv|\bdurga|\bkalika",
        ("Lakshmi", "Laxmi", "Kubera", "Kuber", "Ganesha", "Ganapati", "Vishnu", "Narayan", "the goddess", "a deity", "a god",
         "the gods", "the lord of the day", "Lord Krishna", "Krishna", "Krishna Dwadashi", "Krishna and Satyabhama", "Mata", "Maa",
         "Devi", "Deva", "Shiva", "Durga", "Kalika"),
    ),
    # the pradosh window, the muhurat and every other part of the day: the registry's "pre-dawn, Chaturdashi prevailing" is DATA
    "pradosh_muhurat": (
        r"\bpradosh|\bpradosha|\bmuhurt|\bmuhurat|\bdusk|\btwilight|\bvrishabha|\bsthir|\blagna|\babhijit|\bchoghadiya|\bhora\b"
        r"|\bmadhyahn|\baparahn|\bnoon\b|\bforenoon|\bmidday|\bmorning|\bafternoon|\bdawn|\bprevailing|\bprevails?\b"
        r"|\bafter dark|\bnights?\b|\bovernight|\btonight|\bvigil|\bnishita|\bmidnight|\bwindow(?! for any rite)",
        ("pradosh", "pradosha", "a muhurat", "muhurta", "at dusk", "twilight", "Vrishabha", "sthir lagna", "lagna", "Abhijit",
         "Choghadiya", "hora", "madhyahna", "aparahna", "at noon", "forenoon", "midday", "the morning", "the afternoon", "at dawn",
         "prevailing", "Chaturdashi prevailing", "after dark", "the night", "tonight", "overnight", "a vigil", "Nishita",
         "midnight", "the pradosh window", "a window of time"),
    ),
    # the clock; digits for any hour; the one "22 hours" the page prints and the "clock time" of the tip
    "clock": (
        r"\b\d{1,2}[:.]\d{2}\b|\b\d{1,2}\s?(?:am|pm)\b|\b\d+\s*(?:minutes?|seconds?)\b|\b(?!22\b)\d+\s+hours?\b"
        r"|\b(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|several|few|many|half)"
        r"\s+(?:an\s+)?hours?\b|\ban hour\b|\bclock (?!time)|\bminutes?\b|\bseconds?\b|\bmoment|\bhrs?\b|\bist\b|\bo'clock"
        r"|\bo’clock|\bhalf past\b|\bquarter\b",
        ("at 22:50", "ends at 20.48", "at 5 pm", "6 am", "30 minutes", "5 seconds", "2 hours", "an hour", "three hours",
         "twenty hours", "half an hour", "a clock hour", "for a minute", "21 hours", "23 hours", "a few minutes", "IST",
         "o'clock", "half past ten", "a quarter past", "a moment", "5 hrs", "about two hours"),
    ),
    # verdicts, prescriptions and what to do or avoid (every one 0 hits against this observance in knowledge/*.md)
    "verdicts": (
        r"\bauspicious|\binauspicious|\bshubh(?!\s*bhagya)|\bbest time|\bgood time|\blucky|\bunlucky|\bfavou?rable|\bmust\b"
        r"|\bshould\b|\bavoid|\bforbidden|\btaboo|\brecommend|\bprefer|\bcustom|\btradition|\bpopular|\bbelieved|\bsaid to\b"
        r"|\bmarriage|\bwedding|\bgriha|\bvehicle|\bproperty|\bnew ventures?|\bideal|\bblessed|\bimportant|\bsignifican"
        r"|\bspecial\b|\bbest\b|\bthe day belongs|\bmany keep|\bwidely|\bcommonly|\bstrict|\brikta",
        ("auspicious", "inauspicious", "shubh", "the best time", "a good time", "lucky", "unlucky", "favourable", "must",
         "should", "avoid", "forbidden", "taboo", "recommended", "preferred", "by custom", "tradition", "popular", "believed",
         "is said to", "marriage", "a wedding", "griha pravesh", "a vehicle", "property", "new ventures", "ideal", "blessed",
         "important", "significance", "a special day", "the best", "many keep", "widely", "commonly", "strict", "Rikta"),
    ),
    # sibling festivals, the Diwali count, other tithis, other months and season words: the page names no other festival
    "sibling_festivals": (
        r"\bdiwali|\bdeepavali|\bdeepawali|\bchoti|\bchhoti|\bkali chaudas|\bdhanteras|\bdhantrayodashi|\bdwadashi|\bamavasya"
        r"|\bpratipada|\bgovardhan|\bannakut|\bbhai dooj|\bkarva|\bkarwa|\bsharad|\bnavratri|\bdussehra|\bkojagar|\bchhath|\btulsi"
        r"|\bdevuthani|\bdev uthani|\bekadashi|\bgita|\bdattatreya|\bfive days|\bfive-day|\bfirst day|\blast day|\bfirst or last"
        r"|\bopens the|\bends the|\bfestival of lights|\bfestival season|\bpitru|\bmahalaya|\bonam|\bhartalika|\banant|\bkartik\b"
        r"|\bashwin\b|\bashvin|\bbhadrapada|\bmargashirsha|\bchaitra|\bautumn|\bwinter|\bspring|\bmonsoon|\bseason|\bharvest"
        r"|\bsequence|\btithis to\b|\bdays? (?:to|until|before|after) diwali|\bgovatsa|\bbaras|\btamil|\bchoudas",
        ("Diwali", "Deepavali", "Deepawali", "Choti Diwali", "Chhoti Diwali", "Kali Chaudas", "Dhanteras", "Dhantrayodashi",
         "Dwadashi", "Amavasya", "Pratipada", "Govardhan Puja", "Annakut", "Bhai Dooj", "Karva Chauth", "Karwa Chauth",
         "Sharad Purnima", "Navratri", "Dussehra", "Kojagari", "Chhath", "Tulsi Vivah", "Devuthani Ekadashi", "Ekadashi",
         "Gita Jayanti", "Dattatreya", "five days of Diwali", "the five-day", "the first day of Diwali", "the last day of Diwali",
         "the first or last day", "it opens the", "it ends the", "festival of lights", "Pitru Paksha", "Mahalaya", "Onam",
         "Hartalika Teej", "Anant Chaturdashi", "Kartik", "Ashwin", "Ashvin", "Bhadrapada", "Margashirsha", "autumn", "winter",
         "the season", "harvest", "the sequence", "Govatsa Dwadashi", "Vasu Baras", "Tamil Deepavali"),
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
        r"|\bmore important|\bbelongs to (?:monday|tuesday|friday)|\btherefore|\bincorrect|\bmistake|\berror\b"
        r"|\bwrong\b|\bmore (?:correct|accurate|reliable)|\bofficial|\bhence\b|\bthus\b|\bwhich is right|\bthe correct"
        r"|\bsets the date|\bis set by|\bdate is set|\brather than sunrise|\bbecause\b|\bdiffer(?:s|ent|ence)? from drik"
        r"|\bsources? (?:differ|disagree)|\btwo dates|\bthe two sources|\bdoes not choose|\bchooses\b|\bchoose between|\bboth dates",
        ("Drik Panchang uses the sunrise rule", "Drik Panchang applies the sunrise rule", "Drik Panchang follows a rule",
         "Drik uses a rule", "Drik sets the day by pre-dawn", "Drik is wrong", "Drik Panchang is right", "Drik’s rule",
         "Drik Panchang’s method", "the rule is", "the rule says", "the sunrise rule says Thursday", "the sunrise rule decides",
         "the sunrise rule is correct", "kshaya", "vriddhi", "viddha", "vyapini", "udaya tithi", "every year", "each year",
         "always", "annual", "usually", "normally", "generally", "in 2026", "in 2028", "in every year", "the calendar follows",
         "a calendar that uses another test", "another rule", "other calendars", "it follows", "followed by", "follow the moon",
         "more important", "belongs to Friday", "therefore Thursday", "a mistake", "an error", "wrong", "more accurate",
         "the official date", "hence Thursday", "thus Wednesday", "the correct day", "the date is set by pre-dawn",
         "rather than sunrise", "because Drik uses pre-dawn", "the two sources differ", "two dates", "does not choose",
         "both dates", "chooses Wednesday"),
    ),
    # cities, regions, schools, every month and year but the page's own date, ordinals but "29th", weekdays but Wednesday and
    # Thursday (printed as weekday names only), and the other limbs, lords and indices
    "geography_dates_limbs": (
        r"\bkolkata|\bcalcutta|\bguwahati|\bmumbai|\bbombay|\bchennai|\bbengaluru|\bbangalore|\bhyderabad|\bpune\b|\bjaipur"
        r"|\blondon|\bnew york|\babroad|\bnepal|\bkerala|\bbengal|\bodisha|\bbihar|\bmathura|\bvrindavan|\bvaranasi|\bgujarat"
        r"|\bmaharashtra|\bpunjab|\bharyana|\brajasthan|\buttar pradesh|\bnorth|\beast(?:ern)?\b|\bwest(?:ern)?\b|\bsouth"
        r"|\bindia\b|\bregions?\b|\b(?:every|each|all|other|these|some|many) states?\b|\bsmarta|\bvaishnava|\bhindu|\bsects?\b|\bcommunit|\bschools?\b|\bjan(?:uary)?\b"
        r"|\bfebruary|\bmarch\b|\bapril|\bjune\b|\bjuly\b|\baugust|\bsept(?:ember)?\b|\bnov(?:ember)?\b|\bdec(?:ember)?\b"
        r"|\bmay \d|\boct\b|\b(?!28\b)\d{1,2}\s+october|\boctober\s+(?!2027\b)\d|\b(?!2027\b)20\d\d\b|\b\d{4}-\d{2}-\d{2}\b"
        r"|\b(?!29th\b)\d{1,2}(?:st|nd|rd|th)\b|\bmonday|\btuesday|\bfriday|\bsaturday|\bsunday"
        r"|\bnakshatra|\byoga\b|\bkarana|\bvikram|\bsamvat|\badhik|\bintercalary|\bmalmas|\bkharmas|\bpanchak|\bgochar|\bdasha\b"
        r"|\brashi\b|\bsaturn|\bshani\b|\bketu|\brahu|\bvenus|\bjupiter|\bmercury|\bmars\b|\bindex\b|\bindices\b|\b0-based"
        r"|\bzero-based|\bruler|\bruled by|\bruling|\bashwini|\bvishti|\bbhadra\b|\bpaksha\b",
        ("Kolkata", "Calcutta", "Guwahati", "Mumbai", "Bombay", "Chennai", "Bengaluru", "Hyderabad", "Pune", "Jaipur", "London",
         "New York", "abroad", "Nepal", "Kerala", "Bengal", "Mathura", "Vrindavan", "Gujarat", "Maharashtra", "Punjab", "Haryana",
         "Rajasthan", "Uttar Pradesh", "north India", "eastern India", "western India", "southern India", "India", "a region",
         "every state", "Smarta", "Vaishnava", "Hindu", "a sect", "communities", "a school", "January", "February", "March", "April",
         "June", "July", "August", "September", "November", "December", "27 October", "29 October", "October 28", "2026", "2028",
         "2026-11-08", "the 28th", "Monday", "Tuesday", "Friday", "Saturday", "Sunday", "nakshatra", "Yoga", "karana",
         "Vikram Samvat", "Adhik maas", "intercalary", "Malmas", "Kharmas", "Panchak", "Gochar", "Dasha", "the rashi", "Saturn",
         "Shani", "Ketu", "Rahu", "Venus", "Jupiter", "Mercury", "Mars", "index 28", "indices", "0-based", "zero-based", "ruler",
         "ruled by", "Ashwini nakshatra", "Vishti", "Krishna paksha"),
    ),
}
NC_BAN = re.compile("|".join(f"(?:{rx})" for rx, _ in NC_CLASSES.values()), re.IGNORECASE)
# Words the page DOES print: not caught by any class, and each printed (page or registry entry).
_SURVIVORS = (
    "Narak Chaturdashi", "Chaturdashi", "Chaturdasi", "Trayodashi", "Kartika", "Ashwina", "Krishna Chaturdashi",
    "Krishna Trayodashi", "the waning, Krishna, fortnight", "amanta", "purnimanta", "suklanta", "Shukla fortnight", "New Moon",
    "Full Moon", "Moon", "Sun", "late on Wednesday evening", "late in the evening on Thursday", "a little under 22 hours",
    "Wednesday", "Thursday", "29th", "30 tithis", "12 degrees", "thirteenth", "fourteenth", "lunar month", "Drik Panchang",
    "New Delhi", "ephemeris", "sunrise", "sunset", "fortnight", "waning", "classical table", "classical text", "festivals page",
    "festival", "panchang", "Panchang", "Change city", "clock time", "28 October 2027", "suit any rite", "window for any rite",
    "sunrise rule", "which hours of any day", "civil days", "tithi", "what is done on it", "the days around it",
    "a local panchang", "which reckoning to follow", "the only sunrise inside it", "computed here", "own computation",
    "sourced statement", "sunrise-rule placement", "the same day", "Wednesday’s", "Thursday’s", "after Wednesday’s sunset",
    "after Thursday’s sunset",
)
# Names the page must not carry in any form (lower-case substrings of the rendered page, the template's visible text and the
# registry entry). "night" is not here: "fortnight" is printed, and `\bnights?\b` in the class carries it. "narak" alone is not
# here (the page's own name); "naraka" and "narakasura" are.
_NAMES_ABSENT = (
    "dhanvantari", "dhanwantari", "ayurved", "amrit", "churn", "ocean", "physician", "health", "medicine", "metal", "gold",
    "silver", "brass", "diya", "deepam", "deepak", "lamp", "yama", "untimely", "south", "lakshmi", "kubera", "pradosh",
    "muhurat", "muhurta", "vrishabha", "dusk", "auspicious", "favourable", "shubh", "puja", "pooja", "vrat", "diwali", "deepavali",
    "naraka", "narakasura", "satyabhama", "sixteen", "ganga", "hanuman", "kali chaudas", "kali puja", "roop chaudas", "chhoti",
    "choti", "tamil", "abhyanga", "ubtan", "apamarga", "oil bath", "pre-dawn", "predawn", "massage", "dhanteras", "dhantrayodashi",
    "dwadashi", "amavasya", "govardhan", "bhai dooj", "karva", "karwa", "first day", "last day", "kolkata", "mumbai", "guwahati",
    "2026", "2028", "monday", "tuesday", "friday", "saturday", "sunday", "remed", "lord", "jupiter", "mercury", "rahu", "saturn",
    "venus", "observance_window", "goddess", "jayanti", "wealth", "money", "worship", "tithis to", "kartik ", "ashwin ",
    "purnima ", "govatsa", "gujarat", "maharashtra", "every state", "chaturdashi prevailing", "sacred", "popular", "buy", "rikta",
    "thirteen ",
)


def _nc_iso(slug: str = "narak-chaturdashi", year: int = 2027) -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == slug).dates[year]


def _thu() -> date:
    return date.fromisoformat(_nc_iso())


def _wed() -> date:
    return _thu() - timedelta(days=1)


def _fri() -> date:
    return _thu() + timedelta(days=1)


def _day(d: date) -> str:
    """'Thursday, 28 October 2027' from a date, with no zero-padded day."""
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


def _nc_bounds() -> tuple[datetime, datetime]:
    """The 2027 Chaturdashi (index 28), found from Thursday's own New Delhi sunrise (the one sunrise inside it)."""
    return _bounds(_sun(_thu())[0], _CHATURDASHI)


def _sunrise_idx(day: date, where=_DELHI) -> int:
    return _idx(_sun(day, where)[0])


def _first_sunrise_day(year_day: date) -> date:
    """The first of registry-1 .. registry+1 whose New Delhi sunrise tithi is the Chaturdashi (index 28): what a sunrise-rule
    resolver would return. Used only to record that the registry and the sunrise day agree in all three registry years."""
    return next(d for d in (year_day + timedelta(days=k) for k in (-1, 0, 1)) if _sunrise_idx(d) == _CHATURDASHI)


def _start_words(start: datetime) -> str:
    """The page's start words, DERIVED from the instant and that day's New Delhi sunrise and sunset (the verdict is the
    inequalities, never the page text). A start after midnight is a different civil day, so it names that day."""
    d = start.date()
    sunrise, sunset = _sun(d)
    a = f"{start:%A}"
    if start < sunrise:
        return f"the early hours of {a}, before {a}’s sunrise in New Delhi"
    if start <= sunset:
        return f"{a} before {a}’s sunset"
    if start - sunset <= timedelta(hours=4):
        return f"{a} evening, shortly after {a}’s sunset"
    return f"late on {a} evening, after {a}’s sunset"


def _end_words(end: datetime) -> str:
    """The page's end words, DERIVED from the instant and that day's own sunset."""
    sunset = _sun(end.date())[1]
    a = f"{end:%A}"
    if end <= sunset:
        return f"on {a} before {a}’s sunset"
    if end - sunset <= timedelta(hours=2):
        return f"on {a} evening, just after {a}’s sunset"
    return f"late in the evening on {a}, after {a}’s sunset"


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
        "verify_learn_article_dates_nc", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_nc"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_nc_registry_row_the_weekdays_the_ephemeris_and_the_year_agreement():
    from astro_ai import adhik_maas, chart
    from astro_ai.festival_registry import FESTIVALS

    assert chart._TITHI_NAMES[_TRAYODASHI] == "Trayodashi" and chart._TITHI_NAMES[_CHATURDASHI] == "Chaturdashi"
    assert chart._TITHI_NAMES[_AMAVASYA] == "Amavasya"
    row = next(f for f in FESTIVALS if f.slug == "narak-chaturdashi")
    assert _nc_iso() == "2027-10-28" and row.name_en == "Narak Chaturdashi (Choti Diwali)"
    assert row.dates == {2026: "2026-11-08", 2027: "2027-10-28", 2028: "2028-10-17"}
    assert row.rule == "Kartika Krishna Chaturdashi (purnimanta), as listed by Drik Panchang (New Delhi)"
    assert json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["narak-chaturdashi"]["dates"]["2027"] == _nc_iso()
    wed, thu, fri = _wed(), _thu(), _fri()
    assert [d.strftime("%A") for d in (wed, thu, fri)] == ["Wednesday", "Thursday", "Friday"]
    assert (wed, thu, fri) == (date(2027, 10, 27), date(2027, 10, 28), date(2027, 10, 29))
    # The page's own words follow the registry date and weekday, so a moved registry date turns this red.
    assert CI1.startswith(f"Drik Panchang (New Delhi) lists Narak Chaturdashi on {_day(thu)}, in Kartika, Krishna Chaturdashi")
    assert CI1.endswith("Kartika, Krishna Chaturdashi.") and row.rule.startswith("Kartika Krishna Chaturdashi")
    # The festival is named as the page's own "Narak Chaturdashi"; the registry's "(Choti Diwali)" alias is deliberately NOT
    # printed (verify_learn_article_dates.py's HAND_ALIASES maps it to this festival, and the page says nothing of Diwali).
    assert "Narak Chaturdashi" in D2 and "Choti" not in D2 and "Diwali" not in D2 and "(Choti Diwali)" in row.name_en
    # No Adhik month in 2027: Kartika is a nija month. DATA only.
    assert adhik_maas.intercalary_months(2027) == ()
    # THE FINDING (#2048), never printed as a claim: in 2027 the registry's day (Drik's) IS the day whose New Delhi sunrise
    # carries the Chaturdashi, and the Trayodashi is running the morning before and the Amavasya the morning after.
    assert (_sunrise_idx(wed), _sunrise_idx(thu), _sunrise_idx(fri)) == (_TRAYODASHI, _CHATURDASHI, _AMAVASYA)
    assert _first_sunrise_day(thu) == thu
    # ... and (UNLIKE Dhanteras) in 2026 and 2028 as well, which the page does not say: the page carries 2027 only and says "every
    # year" nowhere. DATA: the registry day is the sunrise-Chaturdashi day in all three years.
    for year, weekday in ((2026, "Sunday"), (2027, "Thursday"), (2028, "Tuesday")):
        d = date.fromisoformat(row.dates[year])
        assert d.strftime("%A") == weekday, year
        assert (_sunrise_idx(d - timedelta(days=1)), _sunrise_idx(d), _sunrise_idx(d + timedelta(days=1))) == (27, 28, 29), year
        assert _first_sunrise_day(d) == d, year
    # DATA FLAG 3 (resolved by #2122): the registry's window was "pre-dawn, Chaturdashi prevailing", an unsourced rule; it is now
    # Drik's attribution, never printed. The ephemeris facts below still hold, as DATA: the Chaturdashi had begun (Wednesday night)
    # before Thursday's dawn and had not before Wednesday's.
    assert row.observance_window == "Chaturdashi tithi, as listed by Drik Panchang (New Delhi)"
    start, end = _nc_bounds()
    assert _idx(_sun(thu)[0] - timedelta(minutes=90)) == _CHATURDASHI and _idx(_sun(wed)[0] - timedelta(minutes=90)) == _TRAYODASHI
    assert start < _sun(thu)[0] < end
    # DATA FLAG 1 (resolved by #2122): the registry copy is Drik's attribution and a no-source line, and none of it is on the page
    # (pinned in the hygiene test).
    assert row.note_en.startswith("Listed by Drik Panchang (New Delhi)")
    assert "oil bath" not in row.note_en and "Narakasura" not in row.significance and "ubtan" not in row.observance
    # Drik's own listings for the neighbouring days (hinducalendar, New Delhi, fetched 2026-12-23, HTTP 200): Kali Chaudas on the
    # Wednesday, Kali Puja and Tamil Deepavali on the Thursday, Lakshmi Puja and Diwali on the Friday. DATA only: the page names
    # none of them, so none of those words is asserted here beyond the ban list.
    # Controls: the weekday and date checks are not vacuous.
    assert _day(thu + timedelta(days=-1)) == "Wednesday, 27 October 2027" and _day(thu) != _day(fri)
    assert _sunrise_idx(thu + timedelta(days=3)) != _CHATURDASHI and _sunrise_idx(thu - timedelta(days=2)) != _CHATURDASHI
    assert _first_sunrise_day(thu - timedelta(days=1)) == thu and _first_sunrise_day(thu + timedelta(days=1)) == thu


def test_nc_the_sunrise_tithi_table_exactly_one_new_delhi_sunrise_falls_in_the_chaturdashi_and_other_cities_agree():
    wed, thu, fri = _wed(), _thu(), _fri()
    # R2B and CI2: the tithi at each sunrise, by the site's own names, Krishna paksha.
    got = [(_sunrise_idx(d), _name(_sun(d)[0]), _paksha(_sun(d)[0])) for d in (wed, thu)]
    assert got == [(27, "Trayodashi", "Krishna"), (28, "Chaturdashi", "Krishna")]
    assert R2B == (f"By that rule, in New Delhi the tithi at {wed:%A}’s sunrise is Krishna {got[0][1]}, the thirteenth tithi of "
                   f"the waning fortnight, and at {thu:%A}’s sunrise it is Krishna {got[1][1]}, the fourteenth.")
    assert R2C == f"So by the sunrise rule, the Chaturdashi tithi falls on {thu:%A} in New Delhi."
    assert 15 <= _sunrise_idx(wed) <= 29 and 15 <= _sunrise_idx(thu) <= 29  # both in the Krishna half (index 15..29)
    # R1B: Chaturdashi is the 14th (Shukla column) and 29th (Krishna column) tithi: index 28 is the 29th of 30, 0-based; the
    # Trayodashi is the 13th and the 28th.
    assert _CHATURDASHI + 1 == 29 and _TRAYODASHI + 1 == 28 and 14 + 15 == 29 and 13 + 15 == 28
    # CI2, R2C and T1: of every New Delhi sunrise from three days before to three days after exactly one has the Chaturdashi.
    days = [thu + timedelta(days=k) for k in range(-3, 4)]
    start, end = _nc_bounds()
    inside = [d for d in days if start <= _sun(d)[0] <= end]
    assert inside == [thu] and [d for d in days if _sunrise_idx(d) == _CHATURDASHI] == [thu]
    assert _sun(wed)[0] < start < _sun(thu)[0] < end < _sun(fri)[0]
    # T1: the Chaturdashi BEGINS ON WEDNESDAY AND ENDS ON THURSDAY (the Trayodashi spans Wednesday's sunrise, the Amavasya
    # Friday's).
    assert start.date() == wed and end.date() == thu
    # The margins: the start is more than four hours after Wednesday's sunset (5 h 09 m measured) and the end is more than two
    # hours after Thursday's sunset (3 h 09 m measured), both before midnight; Friday's sunrise is more than nine hours after the
    # end.
    assert timedelta(hours=4) < start - _sun(wed)[1] < timedelta(hours=6) and start < _at(thu, 0)
    assert timedelta(hours=2) < end - _sun(thu)[1] < timedelta(hours=4) and end < _at(fri, 0)
    assert timedelta(hours=9) < _sun(fri)[0] - end < timedelta(hours=11)
    # The Trayodashi is the tithi at Wednesday's sunrise and ends the instant the Chaturdashi starts: data, never printed.
    t_start, t_end = _bounds(start - timedelta(minutes=5), _TRAYODASHI)
    assert t_start < _sun(wed)[0] < t_end and abs((t_end - start).total_seconds()) <= 2
    # W1B's "computed here": Drik's printed times (day pages, New Delhi, fetched 2026-12-23, HTTP 200: "Tithi Trayodashi upto
    # 10:49 PM" on 27 October, "Tithi Chaturdashi upto 08:47 PM" on 28 October, "Tithi Amavasya upto 07:05 PM" on 29 October) are
    # earlier than the site's by under two minutes. DATA only: the page prints none and does not say the two agree.
    drik_t_end, drik_c_end = _at(wed, 22, 49), _at(thu, 20, 47)
    assert timedelta(0) < start - drik_t_end < timedelta(minutes=2)
    assert timedelta(0) < end - drik_c_end < timedelta(minutes=2)
    a_start, a_end = _bounds(_sun(fri)[0], _AMAVASYA)
    assert timedelta(0) < a_end - _at(fri, 19, 5) < timedelta(minutes=2), a_end
    # The tithi after the Chaturdashi (Amavasya, index 29) holds Friday's sunrise and is never named; it begins as the Chaturdashi
    # ends.
    assert _idx(end + timedelta(seconds=2)) == _AMAVASYA and _idx(end - timedelta(seconds=2)) == _CHATURDASHI
    assert abs((a_start - end).total_seconds()) <= 2 and _sunrise_idx(fri) == _AMAVASYA
    # The site's own sunrise and sunset against Drik's day pages (06:29 AM / 05:40 PM on the 27th, 06:30 AM / 05:39 PM on the
    # 28th, printed to the minute, fetched 2026-12-23): within a minute.
    for d, rise, sett in ((wed, _at(wed, 6, 29), _at(wed, 17, 40)), (thu, _at(thu, 6, 30), _at(thu, 17, 39))):
        assert abs(_sun(d)[0] - rise) < timedelta(minutes=1) and abs(_sun(d)[1] - sett) < timedelta(minutes=1), d
    # CONTROL: other cities. Kolkata, Guwahati and Mumbai give the same Wednesday 27 / Thursday 28 / Friday 29, and exactly one of
    # their sunrises is inside the Chaturdashi (so the "exactly one" holds in each).
    for where in (_KOLKATA, _GUWAHATI, _MUMBAI):
        assert (_sunrise_idx(wed, where), _sunrise_idx(thu, where), _sunrise_idx(fri, where)) == (27, 28, 29), where
        assert [d for d in days if start <= _sun(d, where)[0] <= end] == [thu], where
    # ... and the control is not vacuous: New Delhi's own Wednesday and Friday sunrise tithis are NOT the Chaturdashi.
    assert _sunrise_idx(wed) != _CHATURDASHI and _sunrise_idx(fri) != _CHATURDASHI


def test_nc_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move():
    wed, thu = _wed(), _thu()
    start, end = _nc_bounds()
    sunset_w, sunset_t = _sun(wed)[1], _sun(thu)[1]
    # "beginning late on Wednesday evening, after Wednesday's sunset": on Wednesday, more than four hours after sunset and before
    # midnight.
    assert start.date() == wed and timedelta(hours=4) < start - sunset_w and start < _at(thu, 0)
    assert _idx(start - timedelta(seconds=2)) == _TRAYODASHI and _idx(start + timedelta(seconds=2)) == _CHATURDASHI
    # "ending late in the evening on Thursday, after Thursday's sunset": on Thursday, after sunset (by more than two hours) and
    # before midnight.
    assert end.date() == thu and timedelta(hours=2) < end - sunset_t and end < _at(thu + timedelta(days=1), 0)
    assert _idx(end - timedelta(seconds=2)) == _CHATURDASHI and _idx(end + timedelta(seconds=2)) != _CHATURDASHI
    # "a little under 22 hours": at least 21 h 30 m and under 22 h (the margin to 22 h is under two minutes, so the page never
    # says "22 hours" alone or "about 22 hours").
    assert timedelta(hours=21, minutes=30) <= end - start < timedelta(hours=22)
    assert timedelta(hours=22) - (end - start) < timedelta(minutes=2)
    # The words, derived from the numbers, are the words the page and the FAQ print.
    sw, ew, dw = _start_words(start), _end_words(end), _duration_words(start, end)
    assert (sw, ew, dw) == ("late on Wednesday evening, after Wednesday’s sunset",
                            "late in the evening on Thursday, after Thursday’s sunset", "a little under 22 hours")
    assert f"reads the Chaturdashi as beginning {sw}, and ending {ew}, so it lasts {dw}." in W1
    a2 = _article().faqs[1]["a"].replace("'", "’")
    assert f"reads the Chaturdashi as beginning {sw}, and ending {ew}, so it lasts {dw} (computed here, not taken from Drik Panchang)" in a2
    # The same ephemeris, to the second (the ONE place exact instants are pinned): Wed 22:50:22 -> Thu 20:48:36 IST.
    assert abs((start - datetime(2027, 10, 27, 22, 50, 22, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 10, 28, 20, 48, 36, tzinfo=_IST)).total_seconds()) <= 2
    # Controls: the words are DERIVED from the instants, so moving an instant across a bound moves the words and the
    # inequalities above go red. A page that kept these words while the ephemeris moved would be caught.
    assert _start_words(start - timedelta(hours=2)) == "Wednesday evening, shortly after Wednesday’s sunset"
    assert _start_words(_sun(wed)[0] + timedelta(hours=1)) == "Wednesday before Wednesday’s sunset"
    assert _start_words(_sun(wed)[0] - timedelta(hours=1)) == "the early hours of Wednesday, before Wednesday’s sunrise in New Delhi"
    assert _start_words(start + timedelta(hours=2)) == "the early hours of Thursday, before Thursday’s sunrise in New Delhi"
    assert _start_words(start + timedelta(minutes=30)) == sw
    assert not (timedelta(hours=4) < (start - timedelta(hours=2)) - sunset_w)
    assert not ((start + timedelta(hours=2)).date() == wed)
    assert _end_words(end - timedelta(hours=4)) == "on Thursday before Thursday’s sunset"
    assert _end_words(sunset_t + timedelta(hours=1)) == "on Thursday evening, just after Thursday’s sunset"
    assert _end_words(sunset_t + timedelta(hours=3)) == ew == _end_words(end + timedelta(minutes=30))
    assert not (timedelta(hours=2) < (sunset_t + timedelta(hours=1)) - sunset_t)
    assert not ((end + timedelta(hours=4)).date() == thu)  # an end after midnight is no longer "in the evening on Thursday"
    assert _duration_words(start, end + timedelta(hours=1)) == "over 22 hours"
    assert _duration_words(start, end - timedelta(hours=1)) == "under 21 hours"
    assert _duration_words(start, end - timedelta(minutes=30)) == "under 22 hours"
    assert not (timedelta(hours=21, minutes=30) <= (end + timedelta(hours=1)) - start < timedelta(hours=22))
    assert not (timedelta(hours=21, minutes=30) <= (end - timedelta(hours=1)) - start < timedelta(hours=22))
    # 22 h exactly is OUT of the band: the page's wording cannot say "22 hours" and be true (the margin is 1 m 45 s).
    assert not (timedelta(hours=21, minutes=30) <= timedelta(hours=22) < timedelta(hours=22))


def test_nc_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these(client):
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


def test_nc_the_page_states_its_one_date_on_its_own_line_with_one_source():
    # The date gate attributes a date by its physical source line, so the ONE dated line names ONE source, carries ONE date, and
    # no other line carries an October date. Written as raw lines of the template (comments removed).
    body = _template_nocomment()
    lines = [ln.strip() for ln in body.splitlines() if "October" in ln]
    assert lines == [DATE_LINE], lines
    assert len(re.findall(r"\b\d{1,2} October 2027\b", lines[0])) == 1 and len(re.findall(r"\b20\d\d\b", lines[0])) == 1
    low = _html.unescape(lines[0]).lower()
    assert "narak chaturdashi" in low and "drik panchang" in low
    # The only other sentence naming the festival (D2) carries no date on its line, so the gate reads no second claim from it.
    named = [ln for ln in body.splitlines() if "Narak Chaturdashi" in ln and "October" not in ln]
    assert len(named) == 1 and "festivals page" in named[0] and "Choti" not in named[0]
    assert not re.search(r"\b20\d\d\b|\b\d{1,2} October\b", named[0]), named[0]
    # HAND_ALIASES in the date gate maps "chhoti diwali", "naraka chaturdashi" and "kali chaudas" to THIS festival, so a line
    # carrying one with a date would be read as a claim; none of them is on any line of the page.
    low_body = _html.unescape(body).lower()
    for alias in ("chhoti diwali", "choti diwali", "naraka chaturdashi", "kali chaudas", "roop chaudas"):
        assert alias not in low_body, alias
    gate = _gate()
    for alias in ("chhoti diwali", "naraka chaturdashi", "kali chaudas", "choti diwali", "narak chaturdashi"):
        assert gate.SOURCES[alias].key == "registry:narak-chaturdashi", alias
    # CI2 and every weekday-only sentence carry no date at all.
    for s in (CI2, R2B, R2C, W1, T1, C4, C5, D2):
        assert "October" not in s and not re.search(r"\b\d{1,2} \w+ 20\d\d\b", s), s
    assert "2027" not in CI2 and "2027" in C5  # C5's "carries 2027 only" is a year, not a dated claim
    # The sunrise-agreement sentence prints no date of its own: it is the line the gate must NOT read as a claim, so the page has no
    # ComputedSource phrase on it ("sunrise reckoning" is nowhere on the page).
    assert "sunrise reckoning" not in _visible_template_text().lower()
    # Control: the pattern catches a second dated line.
    assert len([ln for ln in (DATE_LINE + "\n" + DATE_LINE.replace("Thursday, 28", "Friday, 29")).splitlines() if "October" in ln]) == 2


def test_nc_the_date_gate_reads_the_date_from_the_registry_source_and_the_controls_turn_it_red(tmp_path, monkeypatch):
    gate = _gate()
    claims, unclaimed, _n, _bare = gate.collect_claims()
    mine = [c for c in claims if c.path.name == f"{SLUG}.html"]
    assert len(mine) == 1 and not [u for u in unclaimed if u.path.name == f"{SLUG}.html"]
    (thu,) = mine
    assert thu.source.kind == "registry" and thu.day == date(2027, 10, 28) and thu.weekday == "Thursday"
    assert "narak chaturdashi" in thu.text.lower()
    assert gate.gate_1_source_agreement(mine) == [] and gate.gate_2_weekday_agreement(mine) == []
    assert gate.gate_3_strict_attribution(mine) == []
    # NO ComputedSource was added for this slice: the Chaturdashi agrees with the registry, so there is nothing to attribute to a
    # computation, and no key of the gate's phrase map mentions the Chaturdashi or this festival other than the registry's.
    computed = gate.computed_sources()
    assert not [k for k in computed if any(w in k.lower() for w in ("chaturdashi", "narak", "trayodashi", "chaudas"))], list(computed)
    by_lower = {k.lower(): v for k, v in gate.SOURCES.items()}
    assert by_lower["narak chaturdashi"].kind == "registry" and by_lower["narak chaturdashi"].key == "registry:narak-chaturdashi"
    # CONTROLS on a copy of the REAL page (gate.LEARN_DIR pointed at it), each of which must turn the gate red:
    real = _template_source()
    page = tmp_path / f"{SLUG}.html"
    monkeypatch.setattr(gate, "LEARN_DIR", tmp_path)

    def run(body: str):
        page.write_text(body, encoding="utf-8")
        return gate.collect_claims()[0]

    assert gate.gate_1_source_agreement(run(real)) == []
    # (a) the date moved to the next day: the registry source disagrees.
    assert real.count("Thursday, 28 October") == 1
    assert gate.gate_1_source_agreement(run(real.replace("Thursday, 28 October", "Friday, 29 October")))
    # (b) the date moved to 27 October (the Trayodashi day).
    assert gate.gate_1_source_agreement(run(real.replace("Thursday, 28 October", "Wednesday, 27 October")))
    # (c) the weekday changed, the date kept: Gate 2 sees the weekday disagree.
    assert gate.gate_2_weekday_agreement(run(real.replace("Thursday, 28 October", "Friday, 28 October")))
    # (d) the festival phrase dropped from the dated line: the date is no longer attributed (Gate 3).
    old = "<p>Drik Panchang (New Delhi) lists Narak Chaturdashi on"
    assert real.count(old) == 1
    assert gate.gate_3_strict_attribution(run(real.replace(old, "<p>Drik Panchang (New Delhi) lists the day on")))
    # (e) the year moved: the registry's 2028 date is 17 October, so 28 October 2028 disagrees.
    assert gate.gate_1_source_agreement(run(real.replace("28 October 2027", "28 October 2028")))
    # Control: the real page is clean again.
    assert gate.gate_3_strict_attribution(run(real)) == []


def test_nc_the_page_attributes_the_date_to_drik_agrees_with_the_sunrise_rule_and_claims_no_rule_for_drik(client):
    text = _text(client)
    visible, registry = _visible_template_text(), _registry_text()
    for s in (CI1, CI2, D2, R2C, W1B, T1, C4, C5, M1C, M1D):
        assert s in text, s
    assert text.count("Thursday, 28 October 2027") == 1 and text.count("28 October") == 1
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
        assert not re.search(NC_CLASSES["rule_claims"][0], body, re.IGNORECASE), body
        assert not re.search(r"drik[^.;]{0,40}\b(?:rule|reckon|chooses|counts|applies|uses|follows|wrong|right|correct|error)",
                             body, re.IGNORECASE), body
    # Drik's own claims are the Thursday date, the tithi it prints and the two month names; the page says Drik LISTS the day and
    # NAMES the month, and never that Drik reckons by anything, nor that it places any other festival (Kali Chaudas, Kali Puja)
    # on any other day. The sunrise rule is the page's own ("This site's own ...").
    assert text.count("lists") == 2 == CI1.count("lists") + D2.count("lists")
    both = [x for x in re.split(r"(?<=\.)\s+", text) if "Drik" in x and "sunrise rule" in x]
    assert both == []
    assert "calendar follows" not in text and "more important" not in text and "spiritual" not in text and "mundane" not in text
    # Controls: the check does catch a rule given, and does not catch what the page says.
    for bad in ("so the sunrise rule says Thursday", "Drik Panchang applies the sunrise rule", "a calendar that uses another test",
                "so Drik is wrong", "Drik is right", "the two sources differ", "this page does not choose", "the day you choose between",
                "Drik Panchang follows the pre-dawn rule"):
        assert re.search(NC_CLASSES["rule_claims"][0], bad, re.IGNORECASE), bad
    assert not re.search(NC_CLASSES["rule_claims"][0], " ".join((CI1, CI2, R2C, W1B, T1, D2, C4, C5, M1B, M1C, M1D)), re.IGNORECASE)
    # The corpus lines the page rests on, as printed (1-based line numbers in the module docstring; 0-based here).
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "Look at the sunrise to determine a Tithi." in ref[2378] and "span 2 civil days" in ref[2379]
    assert "changes by exactly 12°" in ref[2111] and "tithis 1–15 are Shukla" in ref[2119] and ref[2120].startswith("16–30 Krishna")
    assert "Krishna/Bahula" in ref[2118] and "waning" in ref[2119]
    # Rao Table 3: the Trayodasi row is the 13th tithi in the Shukla column and the 28th in the Krishna column, the Chaturdasi row
    # the 14th and the 29th, the Amavasya row the 30th.
    assert ref[2140] == "| 13th | 28th | Trayodasi | Jupiter |"
    assert ref[2141] == "| 14th | 29th | Chaturdasi | Venus |"
    assert ref[2143] == "| — | 30th | Amavasya (New Moon) | Rahu |"
    assert "lord" not in text.lower() and "Venus" not in text and "Venus" not in registry and "Jupiter" not in text
    assert "Rahu" not in text and "Rikta" not in text and "Rikta" not in registry
    assert ref[2145].startswith("**Naming convention**") and "paksha first" in ref[2145]
    assert "A tithi can exceed 24 hours" in ref[2387]
    # R1/R1B/R2B: "the fourteenth tithi", "the 29th of the lunar month's 30 tithis" and "Chaturdasi" are Table 3's row; "the
    # thirteenth tithi" is the Trayodasi row.
    assert R1.startswith("Chaturdashi is the fourteenth tithi") and "the 29th of the lunar month" in R1B and "spells it Chaturdasi" in R1B
    assert "the thirteenth tithi" in R2B and R2B.endswith("Krishna Chaturdashi, the fourteenth.")


def test_nc_only_28_october_2027_and_these_digits_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        # One month name on the page, October, only ever after 28.
        assert set(_MONTHS.findall(body)) == {"October"}, where
        assert set(re.findall(r"\b(\d{1,2}) October\b", body)) == {"28"}, where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        assert not re.search(r"\d:\d\d|\b\d{1,2}\.\d{2}\b", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(minutes?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body.replace("29th", "")), where
        assert set(re.findall(r"\b(\d+) hours?\b", body)) <= {"22"}, where
        for other in ("27 October", "29 October", "6 November", "7 November", "8 November", "16 October", "17 October", "Monday",
                      "Tuesday", "Friday", "Saturday", "Sunday"):
            assert other not in body, (where, other)
    # The digits: the date and the year, "12 degrees", "22 hours", "the 29th of the lunar month's 30 tithis"; nothing else.
    assert set(re.findall(r"\d+", text)) == {"28", "2027", "29", "12", "30", "22"}
    assert set(re.findall(r"\d+", template)) == {"28", "2027", "29", "12", "30", "22"}
    assert set(re.findall(r"\d+", registry)) == {"28", "2027", "22"}
    # The date is on the page once in the callout and nowhere else; "October" appears exactly once on the page.
    assert text.count("28 October") == 1 == template.count("28 October") and text.count("October") == 1 and template.count("October") == 1
    assert text.count("28 October 2027") == 1
    # "2027": the dated line and the closing callout's "carries 2027 only".
    assert text.count("2027") == 2 == template.count("2027")
    assert text.count("12 degrees") == 1 and text.count("22 hours") == 1 and text.count("29th") == 1 and text.count("30 tithis") == 1
    # "22 hours" only ever follows "a little under": the margin to a full 22 hours is 1 m 45 s, so the page never says "22 hours"
    # alone, "about 22 hours" or "22 hours" without the qualifier.
    for body in (text, template, registry):
        assert body.count("22 hours") == body.count("a little under 22 hours"), body.count("22 hours")
    assert "about 22" not in text and "exactly 22" not in text and "twenty-two" not in text.lower()
    # The weekdays: Wednesday and Thursday only.
    assert {d for d in _WEEKDAYS if d in text} == {"Wednesday", "Thursday"}
    assert {d for d in _WEEKDAYS if d in template} == {"Wednesday", "Thursday"}
    assert {d for d in _WEEKDAYS if d in registry} == {"Wednesday", "Thursday"}
    for body in (text, template):
        for day in ("Wednesday", "Thursday"):
            assert body.count(day) == sum(s.count(day) for s in _PIECES), day
    assert re.findall(r"(Tuesday|Wednesday|Monday|Thursday|Friday), \d+ \w+ \d{4}", text) == ["Thursday"]
    # No clock time of any kind and no minute or second count: "22 hours" is the only time figure.
    assert "midnight" not in text and "small hours" not in text and "midnight" not in registry
    # Controls: the patterns catch what they forbid.
    assert set(re.findall(r"\d+", "28 October 2027 and 27 October")) == {"28", "2027", "27"}
    assert re.findall(r"\b(\d{1,2}) October\b", "27 October") == ["27"]
    assert _MONTHS.search("in March") and _MONTHS.search("28 October") and not _MONTHS.search("may differ")
    assert re.search(r"\d:\d\d", "at 22:50") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 5 pm", re.IGNORECASE)
    assert re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "the 28th") and not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "twenty-ninth")
    assert "about 22 hours".count("22 hours") != "about 22 hours".count("a little under 22 hours")  # the equality above has teeth


def test_nc_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    # Computed from the pinned sentences, then pinned as literals so a miscount of either shows.
    expected = {"Narak Chaturdashi": 2, "Chaturdashi": 9, "Chaturdasi": 1, "Trayodashi": 1, "Kartika": 2, "Ashwina": 1, "Krishna": 4,
                "Wednesday": 4, "Thursday": 9, "New Delhi": 6, "Drik Panchang": 7, "sunrise": 9, "sunset": 3, "tithi": 9,
                "festivals page": 2, "Panchang": 9, "panchang": 1, "classical": 3, "29th": 1, "rite": 1, "clock time": 1,
                "fortnight": 4, "sunrise rule": 2, "sunrise-rule": 1, "evening": 2, "Full Moon": 1, "New Moon": 1, "civil days": 1,
                "amanta": 3, "purnimanta": 2, "suklanta": 1, "lists": 2, "gives the same day": 1, "differs": 1, "differ": 2,
                "thirteenth": 1, "fourteenth": 2}
    for word, n in expected.items():
        assert sum(s.count(word) for s in _PIECES) == n, (word, sum(s.count(word) for s in _PIECES))
        assert text.count(word) == n, (word, text.count(word))
        assert template.count(word) == n, (word, template.count(word))
    # "Narak Chaturdashi" is the page's NAME: in CI1 and D2; the registry entry carries it in the title, the summary, the SEO fields
    # and the FAQs; "(Choti Diwali)" is the festival list's alias, said nowhere on the page or in the entry.
    assert text.count("Narak Chaturdashi") == 2 == CI1.count("Narak Chaturdashi") + D2.count("Narak Chaturdashi")
    assert "Narak Chaturdashi" in registry and "Choti" not in registry and "Choti" not in text and "Choti" not in template
    # Kartika is named in CI1 and M1C only (both Drik's naming); Ashwina in M1C only (Drik's amanta name): no other month is named.
    assert text.count("Kartika") == 2 == CI1.count("Kartika") + M1C.count("Kartika")
    assert text.count("Ashwina") == 1 == M1C.count("Ashwina") and "Ashwina" not in registry
    assert "Kartika" in registry
    # Trayodashi is named in R2B only (the tithi at Wednesday's sunrise); the tithi after the Chaturdashi (Amavasya) is never named,
    # and nor is the Dwadashi before the Trayodashi.
    assert text.count("Trayodashi") == 1 == R2B.count("Trayodashi") and "Trayodashi" in registry
    assert "Amavasya" not in text and "Amavasya" not in registry and "Dwadashi" not in text and "Dwadashi" not in registry
    assert "<a" not in re.search(r"<p>A tithi belongs.*?</p>", _template_nocomment(), flags=re.S).group(0)
    # "classical" is in R1B ("the classical table"), M1B ("the classical text") and M1D ("not a classical statement") only; the page
    # never says the site follows a classical rule.
    assert text.count("classical") == 3 == R1B.count("classical") + M1B.count("classical") + M1D.count("classical")
    assert "classical rule" not in text
    # "evening" is the window's two ends (W1), and "sunset" is the tip's and the two ends' anchor.
    assert text.count("evening") == 2 == W1.count("evening")
    assert text.count("sunset") == 3 == TIP.count("sunset") + W1.count("sunset")
    # A stray extra mention fails the count rather than hiding.
    assert (text + " Narak Chaturdashi").count("Narak Chaturdashi") == 3 != 2
    # No other month name, no school, no deity, no sibling festival (the related slugs carry them).
    for word in ("Bhadrapada", "Chaitra", "Margashirsha", "Adhik", "adhika", "nija", "smarta", "vaishnava", "sect", "Vishnu", "Shiva",
                 "Ganesh", "Lakshmi", "Kubera", "Navratri", "Dussehra", "Diwali", "Karva", "Sharad", "Mahalaya", "Pitru", "Naraka",
                 "Narakasura", "Govardhan", "Chhoti", "Dhanteras", "Dhantrayodashi", "Dhanvantari", "Yama", "Satyabhama", "Gujarat",
                 "Maharashtra", "southern"):
        assert word not in text and word not in registry and word not in template, word
    # "Krishna" is the paksha's name here, in "Krishna Trayodashi" (R2B), "Krishna Chaturdashi" (CI1, R2B) and "the waning, Krishna,
    # fortnight" (R1B): never a deity, which the banned-classes test catches by the lookahead.
    assert text.count("Krishna Chaturdashi") == 2 and text.count("Krishna Trayodashi") == 1 and text.count("Krishna, fortnight") == 1


def test_nc_banned_classes_are_absent_in_the_rendered_body_the_template_and_the_registry_entry(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        for cls, (rx, _positives) in NC_CLASSES.items():
            found = re.search(rx, body, re.IGNORECASE)
            assert not found, (where, cls, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
        found = NC_BAN.search(body)
        assert not found, (where, found.group(0))
        low = body.lower() + " "
        for name in _NAMES_ABSENT:
            assert name not in low, (where, name)
        # Only October, and only 28: the other months are caught by the months pattern too.
        assert not _MONTHS.search(body.replace("October", "")), where
    # The audit comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    src = _template_source()
    for word in ("Narakasura", "Kali Chaudas", "Diwali"):
        assert word in src and word not in rendered, word
    # Positive controls: every class catches every word it exists for.
    for cls, (rx, positives) in NC_CLASSES.items():
        assert len(positives) >= 15, cls
        for written in positives:
            assert re.search(rx, written, re.IGNORECASE), (cls, written)
            assert NC_BAN.search(written), (cls, written)
    # Survivor controls: the words the page DOES print trip no class, and each is printed on the page or the entry.
    whole = rendered + " " + registry
    for survivor in _SURVIVORS:
        assert not NC_BAN.search(survivor), survivor
        assert survivor.lower() in whole.lower(), survivor
    for sentence in SENTENCES + (TIP,) + LABELS + tuple(HEADINGS):
        assert not NC_BAN.search(sentence), sentence
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "ravine", "festival", "Moon", "Wednesday", "Thursday", "Trayodashi", "Chaturdashi", "civil days",
                 "ephemeris", "the sunrise rule gives the same day", "late on Wednesday evening", "a little under 22 hours",
                 "29th", "Narak Chaturdashi 2027", "message", "writer", "flourishing", "dependent", "the Full Moon", "Shukla",
                 "waning", "fortnight", "a time that differs by city", "a local panchang", "suit any rite", "Kartika", "Ashwina",
                 "Krishna Chaturdashi", "Krishna Trayodashi", "the waning, Krishna, fortnight", "which reckoning to follow",
                 "purnimanta", "amanta", "suklanta", "Chaturdasi", "Trayodasi", "late in the evening on Thursday", "thirteenth",
                 "fourteenth", "Thursday’s is the only sunrise inside it"):
        assert not NC_BAN.search(safe), safe
    # Deliberate hazard probes: bare "Krishna" is banned, "Krishna Chaturdashi" is not; "Narak Chaturdashi" is not, "Narakasura" is;
    # "a rite" is banned, "suit any rite" is not.
    assert NC_BAN.search("Krishna") and not NC_BAN.search("Krishna Chaturdashi") and NC_BAN.search("Krishna and the gopis")
    assert not NC_BAN.search("Narak Chaturdashi") and NC_BAN.search("Narakasura") and NC_BAN.search("Naraka Chaturdashi")
    assert NC_BAN.search("Narak the demon") and NC_BAN.search("Narak") and NC_BAN.search("Narak Chaturthi")
    assert NC_BAN.search("a rite") and not NC_BAN.search("suit any rite") and NC_BAN.search("these rites suit it")
    assert NC_BAN.search("window of time") and not NC_BAN.search("window for any rite") and NC_BAN.search("fourteen diyas")
    assert not NC_BAN.search("fourteenth tithi") and NC_BAN.search("at the pradosh") and NC_BAN.search("the night")
    assert not NC_BAN.search("fortnight") and NC_BAN.search("midnight") and NC_BAN.search("a little under 23 hours")
    assert NC_BAN.search("at 22:50") and NC_BAN.search("a few minutes") and NC_BAN.search("about an hour")
    # A constructed bad page: each of these, appended to a good sentence, is caught.
    for bad in ("Krishna and Satyabhama killed Narakasura, freeing sixteen thousand.", "An oil bath before dawn with abhyanga.",
                "Light the Yama deepak facing south.", "An ubtan of haldi and apamarga leaves.", "A bath in the Ganga.",
                "Kali Chaudas and Roop Chaudas are its names.", "It is Choti Diwali.", "Kali Puja is the same night.",
                "Tamil Deepavali is the same day.", "It is the first or last day of Diwali.", "It is pre-dawn.",
                "It is the auspicious time to bathe.", "The muhurat is short.", "Dhanteras comes before.", "It begins at 22:50 IST.",
                "Friday is the day after.", "In 2028 it is the seventeenth.", "The lord of the tithi is Venus.", "Drik is wrong.",
                "Drik Panchang uses the pre-dawn rule.", "It is kept every year.", "Hanuman is remembered.",
                "Chaturdasi is Rikta.", "A puja and a vrat are kept.", "In Kolkata it is the same.", "Avoid a wedding."):
        assert NC_BAN.search(CI2 + " " + bad), bad


def test_nc_the_month_names_are_drik_s_and_the_amanta_and_suklanta_fork_rests_on_the_corpus(client):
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
    assert M1C == "Drik Panchang names the month of this day Kartika in the purnimanta reckoning and Ashwina in the amanta reckoning."
    assert M1D.startswith("These are Drik Panchang’s names, not a classical statement")
    assert text.index(M1C) < text.index(M1D) and text.index(M1B) < text.index(M1C)
    # The page never says which reckoning to follow, never calls the amanta or purnimanta month by a classical voice, never says
    # "in every state" (nothing was fetched for that for this day) and never asserts a month name outside a sentence naming Drik.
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


def test_nc_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert 3 <= len(a.faqs) <= 4
    assert a.title == "Narak Chaturdashi 2027: Date and How the Day Is Reckoned"
    assert a.seo_title == "Narak Chaturdashi 2027: Thursday, 28 October"
    assert a.seo_description == ("Narak Chaturdashi 2027: Drik Panchang lists Thursday, 28 October, and the sunrise rule in New Delhi "
                                 "gives the same day. How the day is reckoned.")
    assert a.summary == ("Drik Panchang (New Delhi) lists Narak Chaturdashi on Thursday, 28 October 2027; this site's own sunrise "
                         "rule for New Delhi gives the same day. This page states the date and how the sunrise rule is applied, "
                         "with no clock time and no window for any rite.")
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    # The related cards are the registry's own, each a page that exists, and NOT the older diwali-muhurat-2026 or karva-chauth-2026
    # pages (their copy is unsourced rite copy), NOT Navratri, NOT a puja or a Lakshmi page -- except govardhan-puja-2027, the fourth
    # card since slice 32 (the inbound edge to the next 2027 page; this template is not edited, and the card renders outside <article>).
    assert a.related == ("dhanteras-2027", "diwali-2027", "karva-chauth-2027", "govardhan-puja-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert not [s for s in a.related if s in ("karva-chauth-2026", "diwali-muhurat-2026") or s.startswith("navratri")
                or "lakshmi" in s or ("puja" in s and s != "govardhan-puja-2027")]
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # Appended after Dhanteras 2027 (the registry order the festivals card depends on); Govardhan Puja 2027 was appended after it, so
    # this page is the SECOND-TO-LAST article. The stem "narak-chaturdashi" is nothing else's prefix, so `learn_article_for` finds
    # this page and no other.
    assert [x.slug for x in ARTICLES if x.slug.startswith("narak-chaturdashi")] == [SLUG]
    # Chhath Puja 2027 (slice 34) is now the LAST article: any "last", "second-to-last" or "before those" in the comment above
    # predates it, and the pins below are the authority.
    assert ARTICLES[-1].slug == "chhath-puja-2027"  # slice 34; every pin below shifted by one again
    assert ARTICLES[-2].slug == "bhai-dooj-2027"  # slice 33; every pin below shifted by one again
    assert ARTICLES[-3].slug == "govardhan-puja-2027"  # slice 32; the pins below shifted by one
    assert ARTICLES[-4] is a and ARTICLES[-5].slug == "dhanteras-2027" and ARTICLES[-6].slug == "karva-chauth-2027"
    assert ARTICLES[-7].slug == "sharad-purnima-2027" and ARTICLES[-8].slug == "mahalaya-amavasya-2027"
    assert len(ARTICLES) == 116
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence.
    row = next(f for f in FESTIVALS if f.slug == "narak-chaturdashi")
    page = (_visible_template_text() + " " + _registry_text()).lower().replace("’", "'")
    n_sentences = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_sentences += 1
            assert not s or s not in page, sentence
    # MEASURED 2026-12-23 after #2122: the row has 7 fragments (four fields split on . ; and the dash: 1 + 2 + 3 + 1); a row that
    # shrank would lower this floor on purpose. It was 10+ before the row was rewritten to Drik's attribution.
    assert n_sentences >= 7
    for word in ("narakasura", "satyabhama", "abhyanga", "ubtan", "apamarga", "yama", "deepak", "kali chaudas", "roop chaudas",
                 "sixteen thousand", "ganga", "oil bath", "massage", "threshold", "dusk", "pre-dawn", "lamp"):
        assert word not in page, word
    # The registry's observance_window and rule are data here, never printed or repeated; neither is the code comment's rule.
    assert row.observance_window == "Chaturdashi tithi, as listed by Drik Panchang (New Delhi)"
    assert row.rule == "Kartika Krishna Chaturdashi (purnimanta), as listed by Drik Panchang (New Delhi)"
    assert "observance_window" not in page and "kartika krishna chaturdashi (purnimanta)" not in page and "prevailing" not in page
    assert "fixed by the chaturdashi prevailing" not in page and "rather than at sunrise" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert not getattr(a, "llm_summary", "")
    # The registry copy was rewritten to Drik's attribution by #2122 (a #2087-style follow-up), not by this slice; the code
    # comment's old claim that the day is "fixed by the Chaturdashi prevailing before dawn rather than at sunrise" went with it.
    assert row.note_en.startswith("Listed by Drik Panchang (New Delhi)")
    assert "fixed by the Chaturdashi prevailing before dawn" not in " ".join(row.significance.split())
    # Controls: a copied registry sentence would be caught by the comparison above.
    first = " ".join(re.split(r"(?<=[.;—।])\s+", row.significance)[0].lower().split())
    assert first and first in (first + " " + page)


def test_nc_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them(client):
    from astro_ai.learn_registry import ARTICLES

    a = _article()
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert (q1["q"], q2["q"], q3["q"]) == FAQ_Q
    # 1: the one date with its source and the same-day statement: CI1 and CI2.
    assert q1["a"] == (CI1 + " " + CI2).replace("’", "'")
    assert q1["a"].startswith(f"Drik Panchang (New Delhi) lists Narak Chaturdashi on {_day(_thu())}, in Kartika, Krishna Chaturdashi.")
    # 2: the rule, the sunrise tithis, the window words, the source of the window and the one sunrise: R2, R2B, W1, T1.
    start, end = _nc_bounds()
    sw, ew, dw = _start_words(start), _end_words(end), _duration_words(start, end)
    assert q2["a"] == " ".join((R2, R2B, W1[:-1] + " (computed here, not taken from Drik Panchang).", T1)).replace("’", "'")
    assert (f"reads the Chaturdashi as beginning {sw}, and ending {ew}, so it lasts {dw} (computed here, not taken from Drik "
            "Panchang).").replace("’", "'") in q2["a"]
    assert q2["a"].startswith("A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days.")
    assert q2["a"].endswith("so Thursday's is the only sunrise inside it.")
    assert "rule Drik" not in q2["a"] and "Drik Panchang applies" not in q2["a"] and "because" not in q2["a"]
    # 3: what the page does not give, in its own words (the page's closing callout, condensed).
    assert q3["a"] == " ".join((C1, C2, "This site has no sourced statement of any of these.", C4,
                                "The sunrise-rule placement on Thursday, and the start and end of the Chaturdashi, are this site’s "
                                "own computation.")).replace("’", "'")
    for f in a.faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        for other in ("2026", "2028", "27 October", "29 October", "Monday", "Tuesday", "Friday", "Sunday"):
            assert other not in both, other
        assert not NC_BAN.search(both.replace("'", "’")), (f["q"], NC_BAN.search(both.replace("'", "’")).group(0))
        assert set(re.findall(r"\d+", both)) <= {"2027", "28", "22"}, f["q"]
    # `because` appears nowhere in the entry.
    assert sum((f["q"] + " " + f["a"]).lower().count("because") for f in a.faqs) == 0
    # Textually distinct from every other article's FAQ answers, and from each other. FAQ 3 opens with the same two sentences as
    # the Dhanteras 2027 entry's FAQ 3 (the page's closing callout does too: the pages say the same thing about themselves), so
    # the mutation rows on either quote the tail that names their own weekday, and must stay unique (the preflight checks it).
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not ({f["a"] for f in a.faqs} & others)
    assert len({f["a"] for f in a.faqs}) == len(a.faqs)
    kc = next(x for x in ARTICLES if x.slug == "karva-chauth-2027")
    dh = next(x for x in ARTICLES if x.slug == "dhanteras-2027")
    assert not q3["a"].startswith("It does not describe what is kept on this day")
    assert not kc.faqs[2]["a"].startswith(q3["a"][:60]) and not q3["a"].startswith(kc.faqs[2]["a"][:60])
    assert dh.faqs[2]["a"].startswith(q3["a"][:100]) and dh.faqs[2]["a"] != q3["a"]
    assert "The Wednesday date" in dh.faqs[2]["a"] and "The Wednesday date" not in q3["a"]
    # Controls: the distinctness test would catch a copied answer (Dhanteras' FAQ 3 is the nearest neighbour).
    assert dh.faqs[2]["a"] not in {f["a"] for f in a.faqs}
    assert ({dh.faqs[2]["a"]} & others) and not ({dh.faqs[2]["a"]} & {f["a"] for f in a.faqs})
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


def test_nc_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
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
    assert "Narak Chaturdashi 2027" in r.text
    # Control: the patch is live (a patched storage call raises), so a page that called it would have failed.
    with pytest.raises(AssertionError):
        storage.get("x")
    with pytest.raises(AssertionError):
        llm.generate_reading()


def test_nc_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 0
    # The links are the festivals page twice (D2, the closing callout) and the Panchang twice (the tip, the city sentence).
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 2
    assert 'href="/learn/' not in _template_nocomment() and "|safe" not in _template_source()
    low = html.lower()
    for word in ("diwali", "navratri", "karva", "sharad", "dhanteras", "lakshmi", "kubera", "pitru", "dosh", "vivah", "muhurat",
                 "remed", "saturn", "jupiter", "manglik", "griha", "wedding", "gochar", "hartalika", "onam", "mahalaya", "vrat",
                 "diwali-muhurat-2026", "karva-chauth-2026", "dhanteras-2027"):
        assert word not in low, word


def test_nc_dhanteras_links_here_the_edge_reaches_the_sitemap_the_index_and_there_is_no_shadow(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for, next_with_articles
    from astro_ai.learn_registry import get_article
    from astro_ai.routes import festivals as festivals_route

    dh = get_article("dhanteras-2027")
    assert SLUG in dh.related and dh.related[-1] == SLUG
    assert dh.related == ("karva-chauth-2027", "diwali-2027", "sharad-purnima-2027", SLUG)
    # The inbound edge is a related card on Dhanteras's page: a crawlable link, once, with no edit to its template.
    host = client.get("/learn/dhanteras-2027/")
    assert host.status_code == 200 and host.text.count(f'href="/learn/{SLUG}/"') == 1
    dh_src = _source_of("dhanteras-2027")
    assert f'href="/learn/{SLUG}/"' not in dh_src and SLUG not in dh_src and dh_src.startswith("{# lastmod: 2026-12-23 #}")
    # Dhanteras's page still names Narak Chaturdashi nowhere in its body (its own claims test pins the bans): the card renders
    # outside <article>.
    host_text = _html.unescape(_squash(_article_element(host.text))).lower()
    assert "narak" not in host_text and "narak" not in _nocomment(dh_src).lower()
    # This page links to Dhanteras, Diwali, Karva Chauth and (slice 32) Govardhan Puja 2027 as related cards, once each, and not to
    # the older pages. The Govardhan card renders OUTSIDE the <article>, so this page's own body still never names Govardhan (the
    # banned-classes test reads the <article> and this template's SOURCE, neither edited by slice 32).
    page = _page(client)
    for slug in ("dhanteras-2027", "diwali-2027", "karva-chauth-2027", "govardhan-puja-2027"):
        assert page.count(f'href="/learn/{slug}/"') == 1, slug
    assert "govardhan" not in _article_element(page).lower() and "govardhan" not in _template_nocomment().lower()
    assert "govardhan" not in _html.unescape(_squash(_article_element(page))).lower()
    assert "karva-chauth-2026" not in page and "diwali-muhurat-2026" not in page
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text
    # Controls: no other 2027 festival page's template was edited to link here.
    # #1636: the Diwali/Navratri host that links here once, on words it already printed, is left out of this loop.
    for other in ("dhanteras-2027", "dussehra-2027", "navratri-2027", "onam-2027", "pongal-2027",
                  "krishna-janmashtami-2027", "hartalika-teej-2027", "rishi-panchami-2027", "anant-chaturdashi-2027",
                  "pitru-paksha-2027", "mahalaya-amavasya-2027", "sharad-purnima-2027", "karva-chauth-2027", "karva-chauth-2026",
                  "pitru-dosh", "vivah-muhurat-2027"):
        assert f'href="/learn/{SLUG}/"' not in _source_of(other), other
    # NO SHADOW (unlike Diwali and Karva Chauth, #1764): `learn_article_for` matches by slug prefix and returns the FIRST article, and
    # no older narak-chaturdashi page exists, so the /festivals card and the homepage strip link THIS page from the day it lands.
    row = next(f for f in FESTIVALS if f.slug == "narak-chaturdashi")
    assert learn_article_for(row).slug == SLUG
    assert get_article("narak-chaturdashi-2026") is None
    # /festivals cuts its cards to six months ahead, so the card for 28 October 2027 is on the page from late April 2027: `today`
    # is pinned, so the test does not depend on the date it runs. MEASURED (2026-12-23, today pinned to 2027-05-15): the card shows
    # the REGISTRY's day, "28 October 2027 · Thursday", and links this page.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 5, 15))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2027-10-28" in r.text and f"/learn/{SLUG}/" in r.text
    flat = _flat(r.text)
    assert re.search(r"Narak Chaturdashi \(Choti Diwali\) नरक चतुर्दशी \(छोटी दीवाली\) .{0,40}?28 October 2027 · Thursday", flat)
    assert "Read the full guide: Narak Chaturdashi 2027: Date and How the Day Is Reckoned" in flat
    # DATA FLAG 1 (resolved by #2122): the card carries the registry's Drik-attributed copy and its no-source observance line.
    assert row.observance in flat and row.significance in flat
    assert "The abhyanga snan is the central act" not in flat and "Yama deepak" not in flat
    # The homepage "Coming up" strip uses the same helper. MEASURED (2026-12-23): from 1 August 2027 the order is (date, priority,
    # slug); Dussehra (2027-10-09) is the TWELFTH, Sharad Purnima (2027-10-14) the THIRTEENTH, Karva Chauth's page karva-chauth-2027
    # (2027-10-18; karva-chauth-2026 before #2123 made the lookup year-aware) the FOURTEENTH, Dhanteras (2027-10-27) the FIFTEENTH and THIS page (2027-10-28) the SIXTEENTH.
    strip15 = [(str(d), art.slug) for d, _f, art in next_with_articles(date(2027, 8, 1), 15)]
    assert strip15[-1] == ("2027-10-27", "dhanteras-2027") and SLUG not in [s for _d, s in strip15]
    strip16 = [(str(d), art.slug) for d, _f, art in next_with_articles(date(2027, 8, 1), 16)]
    assert strip16[-5:] == [("2027-10-09", "dussehra-2027"), ("2027-10-14", "sharad-purnima-2027"),
                            ("2027-10-18", "karva-chauth-2027"), ("2027-10-27", "dhanteras-2027"), ("2027-10-28", SLUG)]
    # Year-blindness of the card, as for every festival: once 2027's day has passed the card carries 2028's date (17 October 2028)
    # and still links the 2027 page (the page says 2027 only), recorded as data.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 4, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2028-10-17" in r.text and "2027-10-28" not in r.text
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert f"/learn/{SLUG}/" not in r.text and row.dates[2028] == "2028-10-17"
    assert re.search(r"Narak Chaturdashi \(Choti Diwali\) नरक चतुर्दशी \(छोटी दीवाली\) .{0,40}?17 October 2028 · Tuesday", _flat(r.text))
    # Control: the page itself prints neither of the other years' dates.
    body = _text(client)
    assert "2026" not in body and "2028" not in body and "17 October" not in body and "8 November" not in body


def test_nc_the_panchang_pages_show_the_chaturdashi_at_sunrise_on_the_thursday_and_the_registry_copy_as_it_ships(client):
    # DATA (measured 2026-12-23, New Delhi): /panchang/2027-10-28 reads Krishna Chaturdashi at sunrise and carries the registry's
    # Drik-attributed note_en in its festival box (unsourced rite copy before #2122); the Wednesday reads Krishna Trayodashi and the Friday Krishna Amavasya at sunrise and
    # carry no Narak Chaturdashi box. This page states the Thursday and the Chaturdashi, and none of the registry copy.
    wed = _flat(client.get("/panchang/2027-10-27?city=New Delhi").text)
    thu = _flat(client.get("/panchang/2027-10-28?city=New Delhi").text)
    fri = _flat(client.get("/panchang/2027-10-29?city=New Delhi").text)
    assert "Krishna Trayodashi at sunrise" in wed and "Krishna Chaturdashi at sunrise" in thu and "Krishna Amavasya at sunrise" in fri
    assert "Narak Chaturdashi" in thu and "Narak Chaturdashi" not in wed and "Narak Chaturdashi" not in fri
    from astro_ai.festival_registry import FESTIVALS

    row_note = next(f for f in FESTIVALS if f.slug == "narak-chaturdashi").note_en
    assert row_note.startswith("Listed by Drik Panchang (New Delhi)")
    assert row_note in thu and row_note not in wed and row_note not in fri
    assert "oil bath" not in thu and "oil bath" not in wed and "oil bath" not in fri
    # The same registry note_en ships to the emails and the rashifal prompt through FESTIVALS_BY_DATE (festivals.py); DATA.
    from astro_ai import festivals

    entries = festivals.FESTIVALS_BY_DATE[2027]["2027-10-28"]
    assert [e["slug"] for e in entries if e["slug"] == "narak-chaturdashi"] == ["narak-chaturdashi"]
    for day in ("2027-10-27", "2027-10-29"):
        assert day not in festivals.FESTIVALS_BY_DATE[2027] or not [
            e for e in festivals.FESTIVALS_BY_DATE[2027][day] if e["slug"] == "narak-chaturdashi"]
    # Controls: the page the new article describes is none of that copy.
    text = _text(client)
    assert "oil bath" not in text and "Yama" not in text and "Narakasura" not in text and "lamp" not in text.lower()


def test_nc_the_hero_is_three_gold_ticks_and_one_short_dark_bar_lying_across_only_the_middle_one(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert 'id="title-nc27"' in svg and 'id="desc-nc27"' in svg and 'aria-labelledby="title-nc27 desc-nc27"' in svg
    nocomment = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    assert "Narak Chaturdashi 2027" in svg and "Dhanteras" not in nocomment and "Karva" not in nocomment
    assert "Diwali" not in svg and "Lakshmi" not in svg and "Narakasura" not in svg and "Sharad" not in nocomment
    assert "<text" not in svg and "<image" not in svg and "<circle" not in svg and "<ellipse" not in svg
    # The header comment says what the picture is NOT.
    header = re.search(r"<!--(.*?)-->", svg, flags=re.S).group(1)
    assert "states no date, time or verdict" in " ".join(header.split())
    visible = nocomment.lower()
    for word in ("flame", "lamp", "diya", "pot", "bath", "oil", "face", "figure", "star", "bow", "arrow", "deity", "text", "image",
                 "circle", "moon", "sun", "leaf", "grain", "wave", "thread", "knot", "idol", "bowl", "night", "disc", "demon"):
        assert not re.search(rf"\b{word}\b", visible), word
    # Palette: only the three brand colours.
    colours = {c.upper() for c in re.findall(r"#[0-9a-fA-F]{6}\b", visible)}
    assert colours == {"#C8A44D", "#140F1C", "#FAF6EF"}, colours
    # Geometry, derived rather than typed: THREE gold vertical ticks (three sunrises) and one dark bar that begins BETWEEN the first
    # two and ends BETWEEN the last two (a span that holds exactly one sunrise, Thursday's, with margin on both sides).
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


def test_nc_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # The page asserts no rule of its own for the festival because knowledge/*.md has none: a zero for the TERMS, not the concept,
    # and data/ was absent (no source book was present, so scripts/corpus_search.py --absent could not run): this is a
    # word-bounded scan of the 11 knowledge/*.md files only. When a source lands this turns red and the page's claim that it gives
    # the Thursday as Drik's is to be revisited, not edited around.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\bnarak\b", r"\bnaraka", r"\bnarakasura", r"\bchaturdashi", r"\bkali chaudas", r"\broop chaudas", r"\babhyang",
                 r"\bubtan", r"\bdeepam", r"\bdeepak", r"\bapamarga", r"\bashwina?\b", r"\bdiwali", r"\bdeepavali", r"\bsatyabhama",
                 r"\bganga\b", r"\bchhoti", r"\bchoti", r"\bpradosh", r"\bdhantrayodashi", r"\bdhanvantari", r"\bkarva",
                 r"\bnavratri", r"\bdussehra", r"\bsharad", r"\bmahalaya"):
        assert not re.search(term, whole), term
    # "Chaturdasi" (the table's spelling) is on exactly THREE lines: the Table 3 row (L2142) and two lines of a muhurat statement
    # (L2479-2480, Rikta, "usually not considered auspicious"): a tithi classification, never a festival source, and the page says
    # nothing of it.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    hits = [n for n, ln in enumerate(ref.splitlines(), 1) if re.search(r"\bchaturdasi\b", ln, re.I)]
    assert hits == [2142, 2479, 2480] and len(re.findall(r"\bchaturdasi\b", whole)) == 3
    # "Yama" is on two lines, neither a lamp: Bharani's deity (L1670) and Yama Ghantaka (L1820).
    yama = [n for n, ln in enumerate(ref.splitlines(), 1) if re.search(r"\byama\b", ln, re.I)]
    assert yama == [1670, 1820]
    assert "Bharani" in ref.splitlines()[1669] and "Yama Ghantaka" in ref.splitlines()[1819]
    # "Dhanteras" is on exactly ONE line (L3117), an audit row that says it is UNSOURCED (absent): not a source.
    d_hits = [n for n, ln in enumerate(ref.splitlines(), 1) if re.search(r"\bdhanteras\b", ln, re.I)]
    assert len(re.findall(r"\bdhanteras\b", whole)) == 1 and d_hits == [3117]
    # "Kartika" is on exactly ONE line (L3111, three mentions in the Chaturmas row: a Raman marriage and house-building month list),
    # never for this day.
    assert len(re.findall(r"\bkartika\b", whole)) == 3 and len([ln for ln in whole.splitlines() if re.search(r"\bkartika\b", ln)]) == 1
    # "Purnimanta" is in the corpus only in an editorial heading (L2406), an audit row (L2955) and the #2133 derived addendum (L3568+,
    # not a quoted source), never in a quoted source.
    assert len(re.findall(r"\bpurnimanta\b", whole)) == 3 and "**Purnimanta vs amanta is a real, sourced fork**" in ref
    # Table 3 (the Trayodasi, Chaturdasi and Amavasya rows), the sunrise rule and the 12 degree definition.
    assert "| 13th | 28th | Trayodasi | Jupiter |" in ref and "| 14th | 29th | Chaturdasi | Venus |" in ref
    assert "| — | 30th | Amavasya (New Moon) | Rahu |" in ref
    assert len(re.findall(r"\btrayodasi\b", whole)) == 1
    assert "Look at the sunrise to determine a Tithi." in ref and "a Tithi may span 2 civil days" in ref
    assert "paksha first, then tithi name" in ref and "tithis 1–15 are Shukla and\n16–30 Krishna" in ref
    assert "A tithi can exceed 24 hours" in ref and "changes by exactly 12°" in ref
    assert "AMANTA and SUKLANTA" in ref and "In\n> AMANTA, new months starts just after AMAVASYA" in ref
    # Controls: the scan does find terms that ARE there.
    assert any("tithi" in t for t in texts) and any("amanta" in t for t in texts) and any("chaturdasi" in t for t in texts)
    assert re.search(r"\bpitru dosh\b", whole) and re.search(r"\bpitris\b", whole) and re.search(r"\bsuklanta\b", whole)


def test_nc_the_chaturdashi_starts_when_dhanteras_trayodashi_ends_and_ends_when_diwali_amavasya_begins():
    """The site's three consecutive tithis are one chain: the Trayodashi the Dhanteras page describes ends at the instant the
    Chaturdashi here begins, and the Amavasya the Diwali page describes begins at the instant the Chaturdashi ends. Each instant is
    DERIVED here by bisection (no shared helper module), and the other pages' own words are read from their templates, so a page
    that moved its wording off its own numbers turns this red."""
    wed, thu, fri = _wed(), _thu(), _fri()
    start, end = _nc_bounds()
    # Dhanteras: the Trayodashi is the tithi at Wednesday's sunrise; it ENDS (page: "ending late on Wednesday evening, after
    # Wednesday's sunset") when the Chaturdashi begins.
    t_start, t_end = _bounds(_sun(wed)[0], _TRAYODASHI)
    assert abs((t_end - start).total_seconds()) <= 2
    assert t_end.date() == wed and timedelta(hours=4) < t_end - _sun(wed)[1] and t_end < _at(thu, 0)
    dh_text = _html.unescape(_squash(_nocomment(_source_of("dhanteras-2027"))))
    assert "ending late on Wednesday evening, after Wednesday’s sunset" in dh_text
    own = _visible_template_text()  # this page's own words, read from its template (W1 is only the contract's copy)
    assert f"reads the Chaturdashi as beginning {_start_words(start)}" in own and _start_words(t_end) == _start_words(start)
    # Diwali: the Amavasya is the tithi at Friday's sunrise; it BEGINS (page: "beginning in the late evening on Thursday") when the
    # Chaturdashi ends.
    a_start, a_end = _bounds(_sun(fri)[0], _AMAVASYA)
    assert abs((a_start - end).total_seconds()) <= 2
    assert a_start.date() == thu and timedelta(hours=2) < a_start - _sun(thu)[1] and a_start < _at(fri, 0)
    dv_text = _html.unescape(_squash(_nocomment(_source_of("diwali-2027"))))
    assert "beginning in the late evening on Thursday" in dv_text
    assert f"ending {_end_words(end)}," in own and _end_words(a_start) == _end_words(end)
    assert f"reads the Chaturdashi as beginning {_start_words(start)}" in W1 and f"ending {_end_words(end)}," in W1
    # The three pages never name one another's tithis in their own bodies (Dhanteras says no Chaturdashi, this page no Trayodashi
    # beyond R2B): the agreement is in the instants, not in cross-reference.
    assert "Chaturdashi" not in dh_text and "Amavasya" in dv_text
    assert W1.count("Wednesday") == 2 and W1.count("Thursday") == 2
    # Controls: an instant moved by a minute still agrees; one moved by an hour does not, so the 2 s bound is not vacuous.
    assert abs(((t_end + timedelta(minutes=1)) - start).total_seconds()) > 2
    assert abs(((a_start + timedelta(hours=1)) - end).total_seconds()) > 2
