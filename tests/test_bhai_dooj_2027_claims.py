"""#2048 (slice 33): /learn/bhai-dooj-2027/ states ONE date for Bhai Dooj 2027, Sunday 31 October 2027 (Drik Panchang, New Delhi;
the registry's `bhai-dooj` row, "Kartika Shukla Dwitiya"), says that this site's own sunrise rule for New Delhi gives the SAME day,
how the sunrise rule is applied (Pratipada at Saturday's sunrise, Dwitiya at Sunday's, exactly one sunrise inside the Dwitiya), the
window of the Dwitiya in WORDS only, the month name Drik prints for the day (Kartika, the same in both reckonings), and nothing else.

THIS FILE IS THE SPEC the page template (templates/learn/bhai-dooj-2027.html) and hero (static/learn/bhai-dooj-2027/hero.svg) are
written to. They did not exist when this file landed, so every test that renders the page or reads the template or the hero is RED
until the frontend dispatch writes them; every other test is green from the start. The PAGE CONTRACT block below is what the
frontend engineer implements.

THE FINDING (#2048), recorded, never printed as a claim: in 2027 the registry's day and this site's sunrise rule AGREE. Shukla
Pratipada (0-based `chart._tithi_at` index 0) is running at Saturday's New Delhi sunrise and Shukla Dwitiya (index 1) at Sunday's,
with exactly ONE sunrise inside the Dwitiya. MEASURED 2026-12-23 (chart._tithi_at, chart._sunrise_sunset at New Delhi 28.6139 N
77.2090 E, bisected to 1 s): the Dwitiya runs Saturday 2027-10-30 17:52:24 IST to Sunday 2027-10-31 17:13:35 IST (23 h 21 m 11 s),
so it BEGINS ON SATURDAY AND ENDS ON SUNDAY; the start is 14 m 13 s after Saturday's sunset 17:38:11 (before midnight: THE
TIGHTEST MARGIN on the page, pinned 0 < start - sunset <= 30 min for "just after") and the end is 23 m 48 s BEFORE Sunday's sunset
17:37:23. Sunday's sunrise is 06:31:51; Saturday's is 06:31:09. The duration is "more than 23 hours", pinned as [23 h, 24 h), 21 m
11 s over the lower bound and 38 m 49 s under the upper one. Kolkata, Mumbai and Guwahati give the same Saturday 0 / Sunday 1 /
Monday 2, and exactly one of their sunrises (Sunday's) is inside the Dwitiya; none differs from New Delhi.

THE 2026 / 2028 DATA (pinned, never printed; the page is 2027-only and says "every year" nowhere): the sunrise rule's day equals the
registry's day in all three years: 2026-11-11 (Wednesday), 2027-10-31 (Sunday), 2028-10-19 (Thursday): the Dwitiya (index 1) is
running at that day's New Delhi sunrise and on no other sunrise within three days either side. (In 2028 the day before is Krishna
Amavasya, index 29, a fact about Govardhan Puja's kshaya and never printed here.)

THE CHAIN (pinned, never printed): the Dwitiya's START is the same instant as the Govardhan Puja Pratipada's END (index 0 -> 1
boundary, within 2 s), and this page's start words read from its own template equal the words the Govardhan page's template uses
for that end.

Drik Panchang, New Delhi (geoname-id 1261481), fetched by dev-lead 2026-12-23 (ALL HTTP 200): the October 2027 month page prints
"Bhaiya Dooj / October 31, 2027, Sunday / Kartika, Shukla Dwitiya" (the month and day pages say "Bhaiya Dooj"; the festival page's
title says "Bhai Dooj | Bhau Beej"); the day pages print 30/10 "Pratipada upto 05:51 PM" (sunrise 06:31, sunset 05:38), 31/10 sunrise
06:32 AM, sunset 05:37 PM, "Dwitiya upto 05:12 PM", Chandramasa "Kartika - Purnimanta, Kartika - Amanta", and 01/11 "Tritiya upto
05:15 PM". The festival's OWN page (festivals/bhai-dooj/bhai-dooj-date-time.html?year=2027&geoname-id=1261481, HTTP 200) prints
"Bhai Dooj on Sunday, October 31, 2027; Aparahna Time 01:11 PM to 03:24 PM; Dwitiya Tithi Begins 05:51 PM on Oct 30, 2027; Ends 05:12
PM on Oct 31, 2027" plus story and rite prose. ALL of that is DATA here and NONE of it is printed: the page claims no rule for Drik,
no aparahna window, no clock time, and does not cite the festival page. The site's instants are LATER than Drik's printed minutes by
1 m 24 s (the start, against 05:51 PM) and 1 m 35 s (the end, against 05:12 PM); the Tritiya's end is 1 m 0 s after Drik's 05:15 PM.
Drik's month pages for November 2026 and October 2028 print Bhaiya Dooj Wednesday 11 November 2026 and Thursday 19 October 2028,
both "Kartika, Shukla Dwitiya". Drik's other names (Bhaiya Dooj, Bhau Beej, Yama Dwitiya, Chitragupta) are said NOWHERE on the page
or in the registry entry, pinned.

Corpus (src/astro_ai/knowledge/*.md, 11 files; data/ was ABSENT, so every absence is against these 11 only and
scripts/corpus_search.py --absent could not run): Dwitiya and Vidiya are on ONE line, vedic_reference.md L2130 ("| 2nd | 17th |
Dwitiya / Vidiya | Moon |"; the lord is never printed); Table 3's Pratipada row is L2129 and Dwitiya's L2130; a tithi is a 12 degree
change L2108-2112; the 30 tithis L2114-2116; Shukla 1-15, Krishna 16-30 L2118-2121; paksha-first naming L2146-2148; the sunrise rule
and "a Tithi may span 2 civil days" L2379-2384; a tithi can exceed 24 hours L2388; amanta and suklanta L2406-2418. Word-bounded
zero hits in knowledge/*.md: Bhai, Dooj, Bhaiya, Yamuna, tilak, Raksha, Chitragupta, Aparahna, Kartik, Diwali, Deepavali, Bhau (and
"Bhau Beej"). Yama is on 2 lines (L1670 the Bharani deity, L1820 the Yama Ghantaka upagraha); "Tika" on 15 lines of Hindi commentary
(matching.md 13, SOURCES.md 2); "Kartika" on ONE line (L3111); brother / sister / Bhratri / sibling words are natal-chart
significations, never a festival. The page is therefore Drik-attributed for the date and the month and this site's own computation
for the rest, and says so.

NO derived sentence: the Govardhan page's "carries the same month name under both counts" sentence is OMITTED here (it was
[UNSOURCED-derived]); the audit comment carries no [UNSOURCED-derived] tag because no derived sentence exists, and instead an
"UNSOURCED, 0 hits" line.

======================================================================================================================================
PAGE CONTRACT (what the frontend engineer writes; every line below is asserted by a test in this file)
======================================================================================================================================
Template header, first line:                  {# lastmod: 2026-12-23 #}      (a date on or after 2026-12-23)
Then `{% extends "learn_article_base.html" %}` and `{% block article_body %}`, an AUDIT COMMENT (a Jinja `{# ... #}`, never
rendered), the three callouts and the three H2s, as in templates/learn/govardhan-puja-2027.html, whose structure this page copies.
Every paragraph is ONE physical line `<p>...</p>`; typographic apostrophes are written `&rsquo;` (the rendered text has ’).
Callout 1 (class "callout callout-insight", label "In short"):
  <p>Drik Panchang (New Delhi) lists Bhai Dooj on <strong>Sunday, 31 October 2027</strong>, in Kartika, Shukla Dwitiya.</p>
  <p>This site&rsquo;s own sunrise rule, applied for New Delhi, gives the same day.</p>
Callout 2 (class "callout callout-tip", label "Sunrise in YOUR city"), verbatim as the Govardhan page:
  <p>A tithi starts and ends at a clock time, and sunrise moves a little from city to city. <a href="/panchang">Open the Panchang</a>
  and use its <em>Change city</em> box to see sunrise and sunset for your city and any date you choose.</p>
<h2>The date, and where it comes from</h2>
  <p>This site&rsquo;s <a href="/festivals">festivals page</a> lists the same day as Bhai Dooj, as Drik Panchang does.</p>
<h2>How the day is reckoned</h2>
  <p>Dwitiya is the second tithi of the waxing, Shukla, fortnight. In the reference works this site draws on, which number the 30
  tithis of a lunar month from the waxing fortnight, it is the 2nd. A tithi is a period in which the difference between the
  longitudes of the Moon and the Sun changes by exactly 12 degrees.</p>
  <p>A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that rule, in New Delhi
  the tithi at Saturday&rsquo;s sunrise is Shukla Pratipada, the 1st, and at Sunday&rsquo;s sunrise it is Shukla Dwitiya, the 2nd.
  So by the sunrise rule, Sunday is the day assigned to the Dwitiya in New Delhi.</p>
  <p>This site&rsquo;s ephemeris reads the Dwitiya as beginning on Saturday evening, just after Saturday&rsquo;s sunset, and ending on
  Sunday, before Sunday&rsquo;s sunset, so it lasts more than 23 hours. These times are computed here, not taken from Drik Panchang.
  The Dwitiya begins on Saturday and ends on Sunday, so Sunday&rsquo;s is the only sunrise inside it.</p>
<h2>The month of this day</h2>
  <p>A lunar month can be reckoned in two ways. In the amanta reckoning a month begins just after the New Moon; in the other, which
  the reference works this site draws on call suklanta and Drik Panchang calls purnimanta, a month ends with the Shukla fortnight, at
  the Full Moon. Drik Panchang names the month of this day Kartika in both the purnimanta and the amanta reckoning. These are Drik
  Panchang&rsquo;s names.</p>
  <p>This page reads New Delhi only; for another city, use the <a href="/panchang">Panchang</a>.</p>
Callout 3 (class "callout callout-classic", label "What this page does not give"):
  <p>It does not explain what the festival is, what is done on it, or how it relates to the days around it. It does not say which
  hours of any day suit any rite. This site has no sourced statement of any of these, and a time that differs by city is better read
  from a local panchang than from a general page. The Sunday date is Drik Panchang&rsquo;s for New Delhi. The sunrise-rule placement
  on Sunday, and the start and end of the Dwitiya, are this site&rsquo;s own computation, and the page carries 2027 only. For the
  other dates this site tracks, see the <a href="/festivals">festivals page</a>.</p>
The word "classical" is NOWHERE on the page, the template or the registry entry. Plural verbs ("works ... call", "which number") are
required: the passages come from two works (Rao's textbook and Rao's Lessons). The ten paragraphs are exactly PARAS below.
Links in <article>: /festivals twice, /panchang twice, no /learn link, no external link, no |safe. Digits: 31, 2027, 30 ("30 tithis"),
12 ("12 degrees"), 23 ("23 hours"), 1 and 2 (the 1st, the 2nd); no clock time. Weekdays: Saturday and Sunday ONLY.

AUDIT COMMENT REQUIRED STRINGS (the comment is a Jinja `{# ... #}` that must not contain `#}` before its end). After whitespace is
collapsed to single spaces, the template source must contain ALL of:
  1. `geoname-id 1261481` and `HTTP 200`;
  2. the festival page's own record: `bhai-dooj-date-time.html?year=2027&geoname-id=1261481 returned HTTP 200` (a line break after
     `geoname-id=` is fine: the test collapses whitespace and allows one optional space after the `=`);
  3. `31 October 2027` and `Kartika, Shukla Dwitiya`, and the measured instants `17:52:24` and `17:13:35`;
  4. the sentence `UNSOURCED, 0 hits in knowledge/*.md (11 files, word-bounded): ` followed by a list up to the next period that names
     Bhai, Dooj, Yamuna, tilak, Raksha, Chitragupta, aparahna, Diwali and Kartik
     (for example `... word-bounded): Bhai, Dooj, Yamuna, tilak, Raksha, Chitragupta, aparahna, Diwali and Kartik.`);
  5. the word `FORBIDDEN`, and after it, each of: Bhaiya, Bhau Beej, Yama Dwitiya, Chitragupta, Yamuna, tilak, aparahna, Diwali,
     Govardhan, kshaya, 2026, 2028 and classical;
  6. NO `[UNSOURCED-derived]` tag anywhere (no derived sentence exists).
None of those strings may reach the rendered page (`geoname-id`, `HTTP`, `FORBIDDEN`, `UNSOURCED` are asserted absent from it).

HERO (static/learn/bhai-dooj-2027/hero.svg), copy of the Govardhan hero with new ids and bar: header comment containing "states no
date, time or verdict"; `<svg ... viewBox="0 0 320 320" role="img" aria-labelledby="title-bd27 desc-bd27" ...>`; `<title
id="title-bd27">Bhai Dooj 2027</title>`; `<desc id="desc-bd27">`; a `<rect ... fill="#FAF6EF"/>` background; ONE
`<g fill="none" stroke="#C8A44D" stroke-width="4" stroke-linecap="round">` holding three `<path d="M70 70L70 250"/>`,
`M170 70L170 250`, `M270 70L270 250` (the Saturday, Sunday and Monday sunrises, one day = 100 px); ONE
`<rect x=".." y="150" width=".." height="20" rx="10" ry="10" fill="#140F1C"/>` lying across ONLY the middle tick, TO SCALE: it
begins 11.35 h after the first tick (x about 117.3) and ends 34.71 h after it (x about 214.6), tolerance 6 px; no text, circle,
ellipse or image; colours only #C8A44D, #140F1C, #FAF6EF.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "bhai-dooj-2027"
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
_PRATIPADA, _DWITIYA, _TRITIYA = 0, 1, 2  # 0-based `chart._tithi_at` index; the names are asserted below
_AMAVASYA = 29

# ======================================================================================================================
# THE TEMPLATE CONTRACT. The page's sentences, verbatim (typographic apostrophes, as the page renders them; inline tags <strong>,
# <em>, <a> removed). Each sentence is printed exactly once; PARAS shows how they group into the ten paragraphs.
# ======================================================================================================================
LABELS = ("In short", "Sunrise in YOUR city", "What this page does not give")
HEADINGS = ["The date, and where it comes from", "How the day is reckoned", "The month of this day"]
CI1 = "Drik Panchang (New Delhi) lists Bhai Dooj on Sunday, 31 October 2027, in Kartika, Shukla Dwitiya."
CI2 = "This site’s own sunrise rule, applied for New Delhi, gives the same day."
TIP = ("A tithi starts and ends at a clock time, and sunrise moves a little from city to city. Open the Panchang and use "
       "its Change city box to see sunrise and sunset for your city and any date you choose.")
D2 = "This site’s festivals page lists the same day as Bhai Dooj, as Drik Panchang does."
R1 = "Dwitiya is the second tithi of the waxing, Shukla, fortnight."
R1B = ("In the reference works this site draws on, which number the 30 tithis of a lunar month from the waxing fortnight, it is "
       "the 2nd.")
R1C = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly 12 "
       "degrees.")
R2 = "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
R2B = ("By that rule, in New Delhi the tithi at Saturday’s sunrise is Shukla Pratipada, the 1st, and at Sunday’s sunrise it is "
       "Shukla Dwitiya, the 2nd.")
R2C = "So by the sunrise rule, Sunday is the day assigned to the Dwitiya in New Delhi."
W1 = ("This site’s ephemeris reads the Dwitiya as beginning on Saturday evening, just after Saturday’s sunset, and ending on "
      "Sunday, before Sunday’s sunset, so it lasts more than 23 hours.")
W1B = "These times are computed here, not taken from Drik Panchang."
T1 = "The Dwitiya begins on Saturday and ends on Sunday, so Sunday’s is the only sunrise inside it."
M1 = "A lunar month can be reckoned in two ways."
M1B = ("In the amanta reckoning a month begins just after the New Moon; in the other, which the reference works this site draws "
       "on call suklanta and Drik Panchang calls purnimanta, a month ends with the Shukla fortnight, at the Full Moon.")
M1C = "Drik Panchang names the month of this day Kartika in both the purnimanta and the amanta reckoning."
M1D = "These are Drik Panchang’s names."
N1 = "This page reads New Delhi only; for another city, use the Panchang."
C1 = "It does not explain what the festival is, what is done on it, or how it relates to the days around it."
C2 = "It does not say which hours of any day suit any rite."
C3 = ("This site has no sourced statement of any of these, and a time that differs by city is better read from a local "
      "panchang than from a general page.")
C4 = "The Sunday date is Drik Panchang’s for New Delhi."
C5 = ("The sunrise-rule placement on Sunday, and the start and end of the Dwitiya, are this site’s own computation, and "
      "the page carries 2027 only.")
C6 = "For the other dates this site tracks, see the festivals page."
CLOSE = " ".join((C1, C2, C3, C4, C5, C6))
# The paragraphs of the <article>, in order: nothing else is a <p>. Each is the WHOLE text of its own paragraph.
PARAS = [CI1, CI2, TIP, D2, " ".join((R1, R1B, R1C)), " ".join((R2, R2B, R2C)), " ".join((W1, W1B, T1)),
         " ".join((M1, M1B, M1C, M1D)), N1, CLOSE]
SENTENCES = (CI1, CI2, D2, R1, R1B, R1C, R2, R2B, R2C, W1, W1B, T1, M1, M1B, M1C, M1D, N1, C1, C2, C3, C4, C5, C6)
_PIECES = SENTENCES + (TIP,) + LABELS + tuple(HEADINGS)
# The raw template line the date gate reads (comments removed): the ONE dated line, on its own physical line.
DATE_LINE = ('<p>Drik Panchang (New Delhi) lists Bhai Dooj on <strong>Sunday, 31 October 2027</strong>, in Kartika, '
             'Shukla Dwitiya.</p>')
# The registry entry's FAQ answers are these sentences with straight apostrophes.
FAQ_Q = ("When is Bhai Dooj in 2027?", "Why is Bhai Dooj 2027 on a Sunday?", "What does this page not give?")
# The rest of the contract, as structure (asserted below): three callouts (In short, Sunrise in YOUR city, What this page does not
# give; classes callout callout-insight / callout-tip / callout-classic), the three H2s above in that order, the paragraph list
# PARAS, links /festivals twice (D2, C6) and /panchang twice (TIP, N1), no external link, no |safe, no /learn link in the body.
# Hero contract (asserted below): three gold vertical ticks (the Saturday, Sunday and Monday sunrises), one short dark rounded bar
# lying across ONLY the middle one, to scale (it begins 11.35 h after the first tick and ends 34.71 h after it); ids title-bd27 /
# desc-bd27; "Bhai Dooj 2027" in the title.

_MONTHS = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# The ban list, class by class. Adapted from the Govardhan Puja page's, never loosened except where this page PRINTS the word (the
# festival's own name "Bhai Dooj", "Dwitiya", "Pratipada", "Kartika", the weekdays Saturday and Sunday, the date 31 October, the
# ordinals 1st and 2nd, "second" in "the second tithi" and "23 hours" in "more than 23 hours"), each with survivor controls. Words
# the page does not print stay banned, including "classical" (the Govardhan page's three uses are NOT carried over).
BD_CLASSES = {
    # rites, worship, giving, fasting, bathing: "rite" is printed in "suit any rite" (page and FAQ 3) and "window for any rite" (the
    # entry's summary) only; "puja" is not printed at all on this page
    "ritual": (
        r"(?<!suit any )(?<!window for any )\brites?\b|\britual|\bpuja\b|\bpooja|\bpujan|\bvrat\b|\bvrata\b"
        r"|\bfast(?:s|ed|ing)?\b|\bworship|\bprayer|\bpray\b|\bmantra|\bceremon|\bsnan|\bdaan|\bdan\b|\bcharity|\bdonat|\bgift"
        r"|\boffer|\bbath|\baarti|\bbhog|\bprasad|\bkatha|\bvow|\binvok|\bdevotee|\bdevotion|\bsacred|\bholy|\bhoma|\bhavan"
        r"|\bkeeps? a\b|\bpilgrim|\bpuran|\bstor(?:y|ies)\b|\bhonou?r|\bcelebrat|\bobserv|\bperform|\bkept\b|\bkeep\b",
        ("the rite", "rites", "a rite is kept", "ritual", "puja", "Pooja", "pujan", "Yama puja", "vrat", "vrata", "a fast",
         "fasting", "worship", "a prayer", "a mantra", "a ceremony", "snan", "daan", "charity", "a donation", "a gift",
         "an offering", "a bath", "aarti", "prasad", "the katha", "a vow", "invoked", "devotees", "a sacred", "a holy",
         "celebrated", "observed", "performed", "is kept", "to keep"),
    ),
    # food, cleaning, the household and the body
    "household": (
        r"\boil\b|\bmassage|\babhyang|\bubtan|\bhaldi|\bflowers?\b|\bgrass\b|\bcourtyard|\bdecorat|\bgarland|\bearth\b|\bclay\b"
        r"|\bsesame|\bcoconut|\bwash|\bscrub|\bbathing|\bpre-?dawn|\bbefore (?:dawn|sunrise|daybreak)|\bdaybreak|\bbrahma"
        r"|\bhaircut|\bfood\b|\bmeals?\b|\bfeed|\bfeast|\bscent|\bperfume|\bclean|\bfinished for|\bhouse\b|\bhome\b|\bhousehold"
        r"|\bthreshold|\bdoorway|\bkitchen|\bsweets?\b|\bgrains?\b|\brice\b|\bmilk\b|\bghee\b|\bvermilion|\bkumkum|\bplate\b"
        r"|\bthali\b",
        ("oil", "an oil bath", "massage", "abhyanga", "ubtan", "haldi", "flowers", "grass", "the courtyard", "decorated", "garlanded",
         "earth", "clay", "sesame", "coconut oil", "wash", "scrub", "bathing", "pre-dawn", "predawn", "before dawn",
         "before sunrise", "Brahma muhurta", "a haircut", "light food", "the meal", "feeding", "a feast", "perfume",
         "clean the house", "the household", "the threshold", "the kitchen", "sweets", "rice", "milk", "a full meal", "a thali"),
    ),
    # THIS festival's story, rite and customs (all 0 hits against this day in knowledge/*.md): the siblings, the river and the god
    # of the tale, the forehead mark, the gift, the boon, the meal, the cousin and the riverbank of the substitute rite
    "festival_story": (
        r"\byama\b|\byam\b|\byamuna|\byamraj|\byami\b|\btilak|\btika\b|\btikka\b|\bsisters?\b|\bbrothers?\b|\bsiblings?\b|\braksha"
        r"|\bbandhan|\baarti|\baarati|\broli\b|\bgifts?\b|\blong life\b|\blongevity|\bdirgh|\bdeergh|\buntimely|\bfear"
        r"|\bboon|\bmeal|\bfeed|\bcousin|\briverbank|\briver\b|\bbathing|\bbless|\bfamil|\bdaughter|\bson\b|\bpromise"
        r"|\bforehead|\bvisit|\binvit|\bsweets?\b|\bdeath|\bdie\b",
        ("Yama", "Yam", "Yamuna", "Yamraj", "Yami", "tilak", "tika", "a sister", "her brother", "siblings", "Raksha Bandhan", "aarti",
         "roli", "a gift", "long life", "longevity", "an untimely end", "no fear", "a boon", "a meal", "feeding", "a cousin",
         "the riverbank", "a river", "bathing", "blessings", "family", "a daughter", "a promise", "the forehead", "a visit",
         "an invitation", "sweets", "death"),
    ),
    # Drik's own names for the festival, in every spelling: the page says "Bhai Dooj" and nothing else ("Bhai" and "Dooj" only
    # together, as the festival's own name)
    "drik_aliases": (
        r"\bbhaiya\b|\bbhaiyya|\bbhau\b|\bbhaubeej|\bbeej\b|\bbhatri|\bbhratri|\bbhrata|\bbhai\b(?!\s+dooj\b)|(?<!bhai )\bdooj\b"
        r"|\bduj\b|\bdwij|\byama dwitiya|\byam dwitiya|\bchitragupta|\bchitragupt|\bkalam|\bdawat|\binkpot|\bphonta|\bphota"
        r"|\bbhai tika|\bbhai tilak|\bbhatru|\bbhaubij|\bbhai bij|\bbhaiduj",
        ("Bhaiya Dooj", "Bhaiya", "Bhaiyya Dooj", "Bhau Beej", "Bhaubeej", "Beej", "Bhatri Dwitiya", "Bhratri Dwitiya", "Bhratri",
         "Bhrata", "Bhai", "Dooj", "Duj", "Dwij", "Yama Dwitiya", "Yam Dwitiya", "Chitragupta", "Chitragupta Puja", "Kalam Dawat",
         "Bhai Phonta", "Bhai Phota", "Bhai Tika", "Bhatru Dwitiya", "Bhaubij", "Bhai Bij", "Bhaiduj", "Bhai Tilak"),
    ),
    # the physician, the churning and the health reading (Dhanteras's words)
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
    # lamps and the south and the threshold (Yama's words are in festival_story; lamps are Narak's and Dhanteras's)
    "diya_yama": (
        r"\bdiyas?\b|\bdeepam|\bdeepak|\bdipak|\bdipdan|\blamps?\b|\blit\b|\blight(?:s|ed)?\b|\byama\b|\byam\b|\bsouth|\buntimely"
        r"|\bdeath|\bdie\b|\bthreshold|\bdoor|\bnightfall|\bthirteen\b|\bfourteen\b|\bfacing\b|\bprotect|\bsafety|\bshelter",
        ("a diya", "diyas", "yama deepam", "deepak", "dipdan", "lamps", "a lamp is lit", "lit", "lights", "light a lamp", "Yama",
         "Yam", "the Yama deepak", "facing south", "south", "untimely death", "death", "the threshold", "the door", "nightfall",
         "fourteen diyas", "thirteen diyas", "protection", "safety", "the doorstep", "shelter"),
    ),
    # deities, lords and Krishna: the page prints no Krishna at all ("Shukla Dwitiya" and "Shukla Pratipada" are its only tithi
    # names), so the bare name is banned everywhere
    "lakshmi_kubera": (
        r"\blakshmi|\blaxmi|\bkubera|\bkuber\b|\bganesh|\bganapati|\bvishnu|\bnarayan|\bgoddess|\bdeit|\bgod\b|\bgods\b|\blord"
        r"|\bkrishna|\bmata\b|\bmaa\b|\bdevi\b|\bdeva\b|\bshiv|\bdurga|\bkalika|\bindra|\bvamana|\bbali\b|\brama\b|\bsurya\b"
        r"|\bsun god|\bsanjna|\bsandhya devi|\bshani\b",
        ("Lakshmi", "Laxmi", "Kubera", "Kuber", "Ganesha", "Ganapati", "Vishnu", "Narayan", "the goddess", "a deity", "a god",
         "the gods", "the lord of the day", "Lord Krishna", "Krishna", "Krishna Dwitiya", "Mata", "Maa", "Devi", "Deva", "Shiva",
         "Durga", "Kalika", "Indra", "Vamana", "Bali", "Rama", "Surya", "the Sun god", "Sanjna", "Shani"),
    ),
    # the pradosh window, the muhurat and every other part of the day (aparahna is Drik's festival-page window and is data only)
    "pradosh_muhurat": (
        r"\bpradosh|\bpradosha|\bmuhurt|\bmuhurat|\bdusk|\btwilight|\bvrishabha|\bsthir|\blagna|\babhijit|\bchoghadiya|\bhora\b"
        r"|\bmadhyahn|\baparahn|\bnoon\b|\bforenoon|\bmidday|\bmorning|\bafternoon|\bdawn|\bprevailing|\bprevails?\b"
        r"|\bafter dark|\bnights?\b|\bovernight|\btonight|\bvigil|\bnishita|\bmidnight|\bwindow(?! for any rite)|\bpratahkala"
        r"|\bsayankala|\bsandhya|\bsunrise time|\bhours of the day|\bsangava",
        ("pradosh", "pradosha", "a muhurat", "muhurta", "at dusk", "twilight", "Vrishabha", "sthir lagna", "lagna", "Abhijit",
         "Choghadiya", "hora", "madhyahna", "aparahna", "Aparahna Time", "at noon", "forenoon", "midday", "the morning",
         "the afternoon", "late afternoon", "at dawn", "prevailing", "Dwitiya prevailing", "after dark", "the night", "tonight",
         "overnight", "a vigil", "Nishita", "midnight", "the pradosh window", "a window of time", "Pratahkala", "Sayankala"),
    ),
    # the clock; digits for any hour; the one "23 hours" the page prints (only as "more than 23 hours"), the tip's "clock time" and
    # the one "second" in "the second tithi"
    "clock": (
        r"\b\d{1,2}[:.]\d{2}\b|\b\d{1,2}\s?(?:am|pm)\b|\b\d+\s*(?:minutes?|seconds?)\b|\b(?!23\b)\d+\s+hours?\b"
        r"|\b(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|several|few|many|half)"
        r"\s+(?:an\s+)?hours?\b|\ban hour\b|\bclock (?!time)|\bminutes?\b|\bseconds?\b(?! tithi)|\bmoment|\bhrs?\b|\bist\b|\bo'clock"
        r"|\bo’clock|\bhalf past\b|\bquarter\b|\ba little (?:under|over)\b|\babout\b|\bapproximately\b|\bnearly\b|\balmost\b"
        r"|\bearly evening\b|\bshortly\b|\baround (?:\d|sun)|\broughly\b|\btwenty-three\b|\blate afternoon\b|\blate evening\b",
        ("at 17:52", "ends at 17.13", "at 5 pm", "6 am", "30 minutes", "5 seconds", "2 hours", "an hour", "three hours",
         "twenty hours", "half an hour", "a clock hour", "for a minute", "22 hours", "24 hours", "a few minutes", "IST",
         "o'clock", "half past ten", "a quarter past", "a moment", "5 hrs", "about two hours", "a little under 24 hours",
         "about 23 hours", "nearly 24 hours", "almost a day", "early evening", "shortly after sunset", "shortly before sunset",
         "twenty-three hours", "around sunset", "late afternoon", "a second", "two seconds", "late evening"),
    ),
    # verdicts, prescriptions and what to do or avoid
    "verdicts": (
        r"\bauspicious|\binauspicious|\bshubh(?!\s*bhagya)|\bbest time|\bgood time|\blucky|\bunlucky|\bfavou?rable|\bmust\b"
        r"|\bshould\b|\bavoid|\bforbidden|\btaboo|\brecommend|\bprefer|\bcustom|\btradition|\bpopular|\bbelieved|\bsaid to\b"
        r"|\bmarriage|\bwedding|\bgriha|\bvehicle|\bproperty|\bnew ventures?|\bideal|\bblessed|\bimportant|\bsignifican"
        r"|\bspecial\b|\bbest\b|\bthe day belongs|\bmany keep|\bwidely|\bcommonly|\bstrict|\brikta|\blesson|\bmiracle"
        r"|\bsustenance|\bgratitude|\bprosperity|\bpurity|\bpure\b|\bbond\b|\bbonds\b|\blove\b|\baffection",
        ("auspicious", "inauspicious", "shubh", "the best time", "a good time", "lucky", "unlucky", "favourable", "must",
         "should", "avoid", "forbidden", "taboo", "recommended", "preferred", "by custom", "tradition", "popular", "believed",
         "is said to", "marriage", "a wedding", "griha pravesh", "a vehicle", "property", "new ventures", "ideal", "blessed",
         "important", "significance", "a special day", "the best", "many keep", "widely", "commonly", "strict", "Rikta",
         "a lesson", "a miracle", "sustenance", "gratitude", "the bond", "love", "affection"),
    ),
    # sibling festivals and the Diwali week, other tithis, other months and season words: the page names no other festival (it prints
    # Dwitiya and Pratipada, the tithis at the two sunrises, and the festival's own name; everything else of the sequence is banned)
    "sibling_festivals": (
        r"\bdiwali|\bdeepavali|\bdeepawali|\bdewali|\bchoti|\bchhoti|\bkali chaudas|\bdhanteras|\bdhantrayodashi|\bdwadashi|\bnarak"
        r"|\bgovardhan|\bannakut|\bbali pratipada|\bgovatsa|\bkarva|\bkarwa|\bsharad|\bnavratri|\bdussehra|\bkojagar|\bchhath"
        r"|\btulsi|\bdevuthani|\bdev uthani|\bekadashi|\bgita|\bdattatreya|\bfive days|\bfive-day|\bfirst day|\blast day"
        r"|\bfirst or last|\bopens the|\bends the|\bcloses the|\bfestival of lights|\bfestival season|\bpitru|\bmahalaya|\bonam"
        r"|\bhartalika|\banant|\bkartik\b|\bashwin\b|\bashvin|\bbhadrapada|\bmargashirsha|\bchaitra|\bautumn|\bwinter|\bspring"
        r"|\bmonsoon|\bseason|\bharvest|\bsequence|\bdays? (?:to|until|before|after) diwali|\bday after|\bday before|\bnext day"
        r"|\btritiya|\bchaturthi|\bchaturdashi|\btrayodashi|\bamavasya|\bpurnima\b|\bnew year|\bdyuta|\bkrida|\bishti\b|\bgujarat"
        r"|\bsamvat|\btamil",
        ("Diwali", "Deepavali", "Deepawali", "Choti Diwali", "Chhoti Diwali", "Kali Chaudas", "Dhanteras", "Dhantrayodashi",
         "Dwadashi", "Narak Chaturdashi", "Chaturdashi", "Trayodashi", "Tritiya", "Chaturthi", "Annakut", "Govardhan Puja",
         "Bali Pratipada", "Dyuta Krida", "Ishti", "Gujarati New Year", "Karva Chauth", "Karwa Chauth", "Sharad Purnima",
         "Navratri", "Dussehra", "Kojagari", "Chhath", "Tulsi Vivah", "Devuthani Ekadashi", "Ekadashi", "Gita Jayanti",
         "Dattatreya", "five days of Diwali", "the five-day", "the first day of Diwali", "the last day of Diwali",
         "the first or last day", "it opens the", "it ends the", "it closes the five days", "festival of lights", "Pitru Paksha",
         "Mahalaya", "Onam", "Hartalika Teej", "Anant Chaturdashi", "Kartik", "Ashwin", "Ashvin", "Bhadrapada", "Margashirsha",
         "autumn", "winter", "the season", "harvest", "the sequence", "Govatsa Dwadashi", "Amavasya", "Purnima",
         "the day after", "the day before", "the next day", "Tamil Deepavali", "Vikram Samvat", "the new year"),
    ),
    # other years, the Ashwina month of Friday, kshaya and its kin, and the word "classical" (not printed anywhere on this page)
    "years_kshaya": (
        r"\bkshaya|\bskipped|\bvriddhi|\bviddha|\b2026\b|\b2028\b|\bevery year|\beach year|\bdisagree|\bashwina|\bclassical"
        r"|\bscripture|\bshastra|\bveda|\bvedic\b|\bancient",
        ("kshaya", "skipped", "vriddhi", "viddha", "2026", "2028", "every year", "each year", "disagree", "disagrees", "Ashwina",
         "classical", "the classical table", "a classical statement", "classically", "scripture", "shastra", "Vedic", "ancient",
         "the Vedas", "not a classical statement"),
    ),
    # reckoning claims the page must not make: a rule for Drik, a verdict on Drik, another test, a generalisation, any other year or
    # date, and Drik's own placement conditional. The sunrise rule is the page's own and may be said to "give" a day and to
    # "assign" a tithi, nothing stronger.
    "rule_claims": (
        r"\bdrik(?: panchang)?\s+(?:uses|applies|follows|takes|counts|reckons|goes|chooses|is wrong|is right|is correct|errs"
        r"|differs because|rule is|prefers|picks|selects|sets)\b|drik(?: panchang)?['’]s (?:rule|method|test|reckoning|error"
        r"|mistake)|\bthe rule is\b|\bthe rule says|sunrise rule (?:says|puts|assigns|selects|picks|makes|names"
        r"|chooses|yields|would give|is clear|decides|settles|shows|proves|confirms|is right|is wrong|is correct)|\bkshaya"
        r"|\bvriddhi|\bviddha|\bvyapini|\budaya|\bevery year|\beach year|\balways\b|\bannual|\busually\b|\bnormally\b"
        r"|\bgenerally\b|\bin 2026\b|\bin 2028\b|\bin every|\bcalendar follows|\bcalendar that uses|\banother test"
        r"|\banother rule|\bdifferent rule|\bother calendars?|\bfollows\b|\bfollowed\b|\bfollow\b|\bagree"
        r"|\bmore important|\bbelongs to (?:monday|tuesday|wednesday|thursday|friday)|\btherefore|\bincorrect|\bmistake"
        r"|\berror\b|\bwrong\b|\bmore (?:correct|accurate|reliable)|\bofficial|\bhence\b|\bthus\b|\bwhich is right|\bthe correct"
        r"|\bsets the date|\bis set by|\bdate is set|\brather than sunrise|\bbecause\b|\bdiffer(?:s|ent|ence)? from drik"
        r"|\bsources? (?:differ|disagree)|\btwo dates|\bthe two sources|\bdoes not choose|\bchooses\b|\bchoose between|\bboth dates"
        r"|\bmight\b|\bmay fall\b|\bcould fall\b|\bone day (?:earlier|later)\b|\bearlier\b|\bdepend(?:s|ing)?\b|\bwhich reckoning"
        r"|\bdisagree",
        ("Drik Panchang uses the sunrise rule", "Drik Panchang applies the sunrise rule", "Drik Panchang follows a rule",
         "Drik uses a rule", "Drik sets the day by Pratipada at dusk", "Drik is wrong", "Drik Panchang is right", "Drik’s rule",
         "Drik Panchang’s method", "the rule is", "the rule says", "the sunrise rule says Sunday", "the sunrise rule decides",
         "the sunrise rule is correct", "kshaya", "vriddhi", "viddha", "vyapini", "udaya tithi", "every year", "each year",
         "always", "annual", "usually", "normally", "generally", "in 2026", "in 2028", "in every year", "the calendar follows",
         "a calendar that uses another test", "another rule", "other calendars", "it follows", "followed by", "follow the moon",
         "the two sources agree", "more important", "belongs to Friday", "therefore Sunday", "a mistake", "an error", "wrong",
         "more accurate", "the official date", "hence Sunday", "thus Saturday", "the correct day", "the date is set by the evening",
         "rather than sunrise", "because Drik uses the evening", "the two sources differ", "two dates", "does not choose",
         "both dates", "chooses Saturday", "it might fall one day earlier", "it depends on when it begins",
         "the sources disagree", "which reckoning to follow"),
    ),
    # cities, regions, schools, every month and year but the page's own date, ordinals but 1st and 2nd, weekdays but Saturday and
    # Sunday (printed as weekday names only), and the other limbs, lords and indices
    "geography_dates_limbs": (
        r"\bkolkata|\bcalcutta|\bguwahati|\bmumbai|\bbombay|\bchennai|\bbengaluru|\bbangalore|\bhyderabad|\bpune\b|\bjaipur"
        r"|\blondon|\bnew york|\babroad|\bnepal|\bkerala|\bbengal|\bodisha|\bbihar|\bmathura|\bvrindavan|\bvaranasi|\bgujarat"
        r"|\bmaharashtra|\bpunjab|\bharyana|\brajasthan|\buttar pradesh|\bnorth|\beast(?:ern)?\b|\bwest(?:ern)?\b|\bsouth"
        r"|\bindia\b|\bregions?\b|\b(?:every|each|all|other|these|some|many) states?\b|\bsmarta|\bvaishnava|\bhindu|\bsects?\b"
        r"|\bcommunit|\bschools?\b|\bjan(?:uary)?\b|\bfebruary|\bmarch\b|\bapril|\bjune\b|\bjuly\b|\baugust|\bsept(?:ember)?\b"
        r"|\bnov(?:ember)?\b|\bdec(?:ember)?\b|\bmay \d|\boct\b|\b(?!31\b)\d{1,2}\s+october|\boctober\s+(?!2027\b)\d"
        r"|\b(?!2027\b)20\d\d\b|\b\d{4}-\d{2}-\d{2}\b|\b(?!(?:1st|2nd)\b)\d{1,2}(?:st|nd|rd|th)\b|\bmonday|\btuesday"
        r"|\bwednesday|\bthursday|\bfriday|\bnakshatra|\byoga\b|\bkarana|\bvikram|\badhik|\bintercalary|\bmalmas|\bkharmas"
        r"|\bpanchak|\bgochar|\bdasha\b|\brashi\b|\bsaturn|\bshani\b|\bketu|\brahu|\bvenus|\bjupiter|\bmercury|\bmars\b"
        r"|\bindex\b|\bindices\b|\b0-based|\bzero-based|\bruler|\bruled by|\bruling|\bashwini|\bvishti|\bbhadra\b|\bpaksha\b"
        r"|\bkrishna paksha|\bamanta month",
        ("Kolkata", "Calcutta", "Guwahati", "Mumbai", "Bombay", "Chennai", "Bengaluru", "Hyderabad", "Pune", "Jaipur", "London",
         "New York", "abroad", "Nepal", "Kerala", "Bengal", "Mathura", "Vrindavan", "Gujarat", "Maharashtra", "Punjab", "Haryana",
         "Rajasthan", "Uttar Pradesh", "north India", "eastern India", "western India", "southern India", "India", "a region",
         "every state", "Smarta", "Vaishnava", "Hindu", "a sect", "communities", "a school", "January", "February", "March", "April",
         "June", "July", "August", "September", "November", "December", "29 October", "30 October", "1 November", "October 31",
         "2026", "2028", "2026-11-11", "the 30th", "the 3rd", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "nakshatra",
         "Yoga", "karana", "Vikram Samvat", "Adhik maas", "intercalary", "Malmas", "Kharmas", "Panchak", "Gochar", "Dasha",
         "the rashi", "Saturn", "Shani", "Ketu", "Rahu", "Venus", "Jupiter", "Mercury", "Mars", "index 1", "indices", "0-based",
         "zero-based", "ruler", "ruled by", "Ashwini nakshatra", "Vishti", "Shukla paksha"),
    ),
}
BD_BAN = re.compile("|".join(f"(?:{rx})" for rx, _ in BD_CLASSES.values()), re.IGNORECASE)
# Words the page DOES print: not caught by any class, and each printed (page or registry entry).
_SURVIVORS = (
    "Bhai Dooj", "Dwitiya", "Shukla Dwitiya", "Pratipada", "Shukla Pratipada", "Kartika", "Shukla", "the waxing, Shukla, fortnight",
    "amanta", "purnimanta", "suklanta", "Shukla fortnight", "New Moon", "Full Moon", "Moon", "Sun", "on Saturday evening",
    "just after Saturday’s sunset", "before Sunday’s sunset", "more than 23 hours", "Saturday", "Sunday", "the 1st", "the 2nd",
    "30 tithis", "12 degrees", "second tithi", "lunar month", "Drik Panchang", "New Delhi", "ephemeris", "sunrise", "sunset",
    "fortnight", "waxing", "reference works this site draws on", "festivals page", "festival", "panchang", "Panchang", "Change city",
    "clock time", "31 October 2027", "suit any rite", "window for any rite", "sunrise rule", "which hours of any day", "civil days",
    "tithi", "what is done on it", "the days around it", "a local panchang", "the only sunrise inside it", "computed here",
    "own computation", "sourced statement", "sunrise-rule placement", "the same day", "Saturday’s", "Sunday’s",
    "assigned to the Dwitiya", "the day assigned", "These are Drik Panchang’s names", "Drik Panchang calls purnimanta",
)
# Names the page must not carry in any form (lower-case substrings of the rendered page, the template's visible text and the registry
# entry). "night" is not here: "fortnight" is printed. "tika" is not here: "Kartika" contains it (the regex has `\btika\b`).
# "kartik " carries its space for the same reason.
_NAMES_ABSENT = (
    "dhanvantari", "dhanwantari", "ayurved", "amrit", "churn", "ocean", "physician", "health", "medicine", "metal", "gold",
    "silver", "brass", "diya", "deepam", "deepak", "lamp", "yama", "yamuna", "yamraj", "tilak", "untimely", "south", "lakshmi",
    "kubera", "pradosh", "muhurat", "muhurta", "aparahna", "vrishabha", "dusk", "auspicious", "favourable", "shubh", "pooja",
    "vrat", "diwali", "deepavali", "narak", "satyabhama", "sixteen", "ganga", "hanuman", "kali chaudas", "roop chaudas", "chhoti",
    "choti", "tamil", "dhanteras", "dhantrayodashi", "dwadashi", "trayodashi", "chaturdashi", "tritiya", "amavasya", "govardhan",
    "annakut", "bali pratipada", "dyuta", "krida", "ishti", "gujarat", "gujarati", "samvat", "new year", "kshaya", "padyami",
    "pratipat", "ashwina", "indra", "braj", "vraj", "krishna", "bhaiya", "bhau", "beej", "bhratri", "bhrata", "yama dwitiya",
    "chitragupta", "sister", "brother", "sibling", "raksha", "bandhan", "aarti", "aarati", "roli", "gift", "long life",
    "longevity", "fear", "boon", "meal", "feed", "cousin", "riverbank", "bathing", "blessing", "forehead", "daughter",
    "karva", "karwa", "first day", "last day", "kolkata", "mumbai", "guwahati", "2026", "2028", "monday", "tuesday", "wednesday",
    "thursday", "friday", "remed", "lord", "jupiter", "mercury", "rahu", "saturn", "venus", "observance_window", "goddess",
    "jayanti", "wealth", "money", "worship", "kartik ", "ashwin ", "purnima ", "govatsa", "maharashtra", "every state", "sacred",
    "popular", "buy", "rikta", "thirteen ", "lesson", "miracle", "sustenance", "day after", "day before", "next day", "early evening",
    "a little under", "late afternoon", "shortly", "pratahkala", "sayankala", "earlier", "classical", "disagree", "agree",
    "five days", "closes the", "same month name", "both counts", "same tithi",
)


def _bd_iso(slug: str = "bhai-dooj", year: int = 2027) -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == slug).dates[year]


def _sun_day() -> date:
    """The registry's day (Sunday)."""
    return date.fromisoformat(_bd_iso())


def _sat() -> date:
    return _sun_day() - timedelta(days=1)


def _mon() -> date:
    return _sun_day() + timedelta(days=1)


def _day(d: date) -> str:
    """'Sunday, 31 October 2027' from a date, with no zero-padded day."""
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


def _contract_text() -> str:
    """The whole contract as one line of text: the paragraphs, the labels and the headings."""
    return " ".join(list(PARAS) + list(LABELS) + list(HEADINGS))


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


def _bd_bounds() -> tuple[datetime, datetime]:
    """The 2027 Dwitiya (index 1), found from Sunday's own New Delhi sunrise (the one sunrise inside it)."""
    return _bounds(_sun(_sun_day())[0], _DWITIYA)


def _gv_end() -> datetime:
    """The END of the 2027 Govardhan Puja Pratipada (index 0), found from Saturday's sunrise: the Dwitiya's start instant,
    derived independently, with no import from the Govardhan test."""
    return _bounds(_sun(_sat())[0], _PRATIPADA)[1]


def _sunrise_idx(day: date, where=_DELHI) -> int:
    return _idx(_sun(day, where)[0])


def _first_sunrise_day(year_day: date, index: int = _DWITIYA) -> date | None:
    """The first of registry-1 .. registry+1 whose New Delhi sunrise tithi is `index`: what a sunrise-rule resolver would return,
    or None when none of the three has it. Used only to record the three-year agreement as data."""
    return next((d for d in (year_day + timedelta(days=k) for k in (-1, 0, 1)) if _sunrise_idx(d) == index), None)


def _when(t: datetime) -> str:
    """The page's words for an instant, DERIVED from the instant and that day's New Delhi sunrise and sunset (the verdict is the
    inequalities, never the page text): after sunset by 0 < d <= 30 min is "{day} evening, just after ...'s sunset"; later in the
    evening is "{day} evening, after ...'s sunset" (and "late in the evening on ..." past four hours); between sunrise and sunset is
    "{day}, before ...'s sunset"; before sunrise is "the early hours of ...". An instant past midnight is a different civil day, so it
    names that day."""
    sunrise, sunset = _sun(t.date())
    a = f"{t:%A}"
    if t < sunrise:
        return f"in the early hours of {a}, before {a}’s sunrise in New Delhi"
    if t <= sunset:
        return f"on {a}, before {a}’s sunset"
    if t - sunset <= timedelta(minutes=30):
        return f"on {a} evening, just after {a}’s sunset"
    if t - sunset <= timedelta(hours=4):
        return f"on {a} evening, after {a}’s sunset"
    return f"late in the evening on {a}, after {a}’s sunset"


def _start_words(start: datetime) -> str:
    return _when(start)


def _end_words(end: datetime) -> str:
    return _when(end)


def _duration_words(start: datetime, end: datetime) -> str:
    hours = (end - start).total_seconds() / 3600
    if hours >= 23:
        return f"more than {int(hours)} hours"
    return f"under {int(hours) + 1} hours"


def _gate():
    import importlib.util
    import sys

    spec = importlib.util.spec_from_file_location(
        "verify_learn_article_dates_bd", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_bd"] = mod
    spec.loader.exec_module(mod)
    return mod


def _check_clean(where: str, body: str) -> None:
    """The ban classes, the combined pattern, the name list and the month list over one body of visible text."""
    for cls, (rx, _positives) in BD_CLASSES.items():
        found = re.search(rx, body, re.IGNORECASE)
        assert not found, (where, cls, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
    found = BD_BAN.search(body)
    assert not found, (where, found.group(0))
    low = body.lower() + " "
    for name in _NAMES_ABSENT:
        assert name not in low, (where, name)
    # Only October, and only 31: the other months are caught by the months pattern too.
    assert not _MONTHS.search(body.replace("October", "")), where


def test_bd_registry_row_the_weekdays_the_ephemeris_and_the_year_agreement():
    from astro_ai import adhik_maas, chart
    from astro_ai.festival_registry import FESTIVALS

    assert chart._TITHI_NAMES[_PRATIPADA] == "Pratipada" and chart._TITHI_NAMES[_DWITIYA] == "Dwitiya"
    assert chart._TITHI_NAMES[_TRITIYA] == "Tritiya" and chart._TITHI_NAMES[_AMAVASYA] == "Amavasya"
    row = next(f for f in FESTIVALS if f.slug == "bhai-dooj")
    assert _bd_iso() == "2027-10-31" and row.name_en == "Bhai Dooj"
    assert row.dates == {2026: "2026-11-11", 2027: "2027-10-31", 2028: "2028-10-19"}
    assert row.rule == "Kartika Shukla Dwitiya, as listed by Drik Panchang (New Delhi)"
    assert row.observance_window == "Dwitiya tithi, as listed by Drik Panchang (New Delhi)"
    assert json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["bhai-dooj"]["dates"]["2027"] == _bd_iso()
    sat, sun, mon = _sat(), _sun_day(), _mon()
    assert [d.strftime("%A") for d in (sat, sun, mon)] == ["Saturday", "Sunday", "Monday"]
    assert (sat, sun, mon) == (date(2027, 10, 30), date(2027, 10, 31), date(2027, 11, 1))
    # The page's own words follow the registry date and weekday, so a moved registry date turns this red.
    assert CI1.startswith(f"Drik Panchang (New Delhi) lists Bhai Dooj on {_day(sun)}, in Kartika, Shukla Dwitiya")
    assert CI1.endswith("Kartika, Shukla Dwitiya.") and row.rule.startswith("Kartika Shukla Dwitiya")
    # The festival is named as the page's own "Bhai Dooj"; Drik's aliases (Bhaiya Dooj on its month and day pages, Bhau Beej on its
    # festival page, Yama Dwitiya, Chitragupta) are said nowhere on the page (pinned in the one-date test).
    assert "Bhai Dooj" in D2 and "Bhaiya" not in D2 and "Bhau" not in D2
    # No Adhik month in 2027: Kartika is a nija month. DATA only.
    assert adhik_maas.intercalary_months(2027) == ()
    # THE FINDING (#2048), never printed as a claim: in 2027 the registry's day (Drik's) IS the day whose New Delhi sunrise carries
    # the Dwitiya, and the Pratipada is running the morning before and the Tritiya the morning after.
    assert (_sunrise_idx(sat), _sunrise_idx(sun), _sunrise_idx(mon)) == (_PRATIPADA, _DWITIYA, _TRITIYA)
    assert _first_sunrise_day(sun) == sun
    # The row's own copy (rewritten in this slice, tests/test_festival_copy_2048_bhai_dooj.py) is a Drik attribution and a no-source line.
    assert row.note_en.startswith("Listed by Drik Panchang (New Delhi)")
    assert "Yama" not in row.significance and "Diwali" not in row.significance and "tilak" not in row.note_en.lower()
    # Controls: the weekday and date checks are not vacuous.
    assert _day(sun + timedelta(days=-1)) == "Saturday, 30 October 2027" and _day(sat) != _day(sun)
    assert _sunrise_idx(sun + timedelta(days=3)) != _DWITIYA and _sunrise_idx(sun - timedelta(days=2)) != _DWITIYA
    assert _first_sunrise_day(sun - timedelta(days=1)) == sun and _first_sunrise_day(sun + timedelta(days=1)) == sun
    assert _first_sunrise_day(sat - timedelta(days=3)) is None


def test_bd_the_sunrise_rule_gives_the_registry_day_in_2026_2027_and_2028_pinned_as_data():
    """Drik's days (2026-11-11 Wednesday, 2027-10-31 Sunday, 2028-10-19 Thursday) and this site's sunrise rule AGREE in all three
    years: the Dwitiya is running at that day's New Delhi sunrise and at no other sunrise within three days either side. DATA only:
    the page carries 2027 only (see test_bd_the_other_years_are_never_printed...)."""
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "bhai-dooj")
    for year, iso, weekday in ((2026, "2026-11-11", "Wednesday"), (2027, "2027-10-31", "Sunday"), (2028, "2028-10-19", "Thursday")):
        d = date.fromisoformat(row.dates[year])
        assert d == date.fromisoformat(iso) and d.strftime("%A") == weekday
        assert _sunrise_idx(d) == _DWITIYA and _first_sunrise_day(d) == d
        window = [d + timedelta(days=k) for k in range(-3, 4)]
        assert [x for x in window if _sunrise_idx(x) == _DWITIYA] == [d], year
        assert _sunrise_idx(d + timedelta(days=1)) == _TRITIYA, year
    # The day before differs by year: Pratipada in 2026 and 2027, Amavasya in 2028 (Govardhan Puja's kshaya, never printed here).
    assert [_sunrise_idx(date.fromisoformat(row.dates[y]) - timedelta(days=1)) for y in (2026, 2027, 2028)] == [0, 0, 29]
    # The JSON fixture records the agreement and the instants as data.
    note = json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"]["bhai-dooj"]["note"]
    assert "agrees in all three years" in note and "17:52:24" in note and "17:13:35" in note
    # Drik's month pages for November 2026 and October 2028 print the same two days (DATA, fetched 2026-12-23, HTTP 200): the
    # registry carries them, and nothing on the page names either.
    assert row.dates[2026] == "2026-11-11" and row.dates[2028] == "2028-10-19"
    # Control: a day that is not the Dwitiya's has no such agreement.
    assert _first_sunrise_day(date(2027, 10, 30)) == date(2027, 10, 31) != date(2027, 10, 30)


def test_bd_the_other_years_are_never_printed_and_the_registry_copy_stays_off_the_page(client):
    """The page carries 2027 only: neither 2026 nor 2028, no other date, no "every year", no kshaya, no "disagree" (the sunrise rule
    and Drik agree in all three years, so there is nothing to say), and none of the registry row's own copy."""
    body = _text(client) + " " + _visible_template_text() + " " + _registry_text()
    assert "2026" not in body and "2028" not in body and "kshaya" not in body.lower()
    assert "disagree" not in body.lower() and "every year" not in body.lower() and "each year" not in body.lower()
    assert "November" not in body and "19 October" not in body and "11 November" not in body
    # The same registry note_en ships to /panchang; it is not repeated on the page.
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == "bhai-dooj")
    text = _text(client)
    assert row.note_en not in text and "Listed by Drik Panchang" not in text and "need not be the same" not in text
    assert "paksha" not in text
    # Control: the check can fail (a page that printed 2028 would carry it).
    assert "2028" in (body + " 2028")


def test_bd_the_sunrise_tithi_table_exactly_one_new_delhi_sunrise_falls_in_the_dwitiya_and_other_cities_agree():
    sat, sun, mon = _sat(), _sun_day(), _mon()
    # R2B and CI2: the tithi at each sunrise, by the site's own names.
    got = [(_sunrise_idx(d), _name(_sun(d)[0]), _paksha(_sun(d)[0])) for d in (sat, sun, mon)]
    assert got == [(0, "Pratipada", "Shukla"), (1, "Dwitiya", "Shukla"), (2, "Tritiya", "Shukla")]
    assert R2B == (f"By that rule, in New Delhi the tithi at {sat:%A}’s sunrise is {got[0][2]} {got[0][1]}, the 1st, and at "
                   f"{sun:%A}’s sunrise it is {got[1][2]} {got[1][1]}, the 2nd.")
    assert R2C == f"So by the sunrise rule, {sun:%A} is the day assigned to the {got[1][1]} in New Delhi."
    assert _sunrise_idx(sat) <= 14 and _sunrise_idx(sun) <= 14  # both sunrise tithis are in the Shukla half (1-15)
    # R1B and R2B: Pratipada is the 1st tithi and Dwitiya the 2nd (Shukla column): index 0 is the 1st, index 1 the 2nd, 0-based.
    assert _PRATIPADA + 1 == 1 and _DWITIYA + 1 == 2
    # CI2, R2C and T1: of every New Delhi sunrise from three days before to three days after exactly one has the Dwitiya.
    days = [sun + timedelta(days=k) for k in range(-3, 4)]
    start, end = _bd_bounds()
    inside = [d for d in days if start <= _sun(d)[0] <= end]
    assert inside == [sun] and [d for d in days if _sunrise_idx(d) == _DWITIYA] == [sun]
    assert _sun(sat)[0] < start < _sun(sun)[0] < end < _sun(mon)[0]
    # T1: the Dwitiya BEGINS ON SATURDAY AND ENDS ON SUNDAY (the Pratipada spans Saturday's sunrise, the Tritiya Monday's).
    assert start.date() == sat and end.date() == sun
    # The margins: the start is just after Saturday's sunset and before midnight (14 m 13 s measured: THE TIGHTEST MARGIN on the
    # page); the end is before Sunday's sunset (23 m 48 s measured) and long after Sunday's sunrise.
    assert timedelta(minutes=10) < start - _sun(sat)[1] < timedelta(minutes=20) and start < _at(sun, 0)
    assert timedelta(minutes=20) < _sun(sun)[1] - end < timedelta(minutes=30)
    assert timedelta(hours=10) < end - _sun(sun)[0] < timedelta(hours=12)
    # The Pratipada is the tithi at Saturday's sunrise and ends the instant the Dwitiya starts; the Tritiya (index 2) holds Monday's
    # sunrise and begins as the Dwitiya ends: data, never printed.
    p_start, p_end = _bounds(_sun(sat)[0], _PRATIPADA)
    assert p_start < _sun(sat)[0] < p_end and abs((p_end - start).total_seconds()) <= 2
    assert _idx(start - timedelta(seconds=2)) == _PRATIPADA and _idx(start + timedelta(seconds=2)) == _DWITIYA
    assert _idx(end - timedelta(seconds=2)) == _DWITIYA and _idx(end + timedelta(seconds=2)) == _TRITIYA
    t_start, t_end = _bounds(_sun(mon)[0], _TRITIYA)
    assert abs((t_start - end).total_seconds()) <= 2
    # THE CHAIN: the Dwitiya starts when Govardhan Puja's Pratipada ends (derived independently, no shared helper).
    assert abs((_gv_end() - start).total_seconds()) <= 2
    # W1B's "computed here": Drik's printed times (the day pages and the festival's own page, New Delhi, fetched 2026-12-23, HTTP 200:
    # "Dwitiya Tithi Begins 05:51 PM on Oct 30, 2027 / Ends 05:12 PM on Oct 31, 2027"; "Tritiya upto 05:15 PM" on 1 November) are
    # earlier than the site's by 1 m 24 s, 1 m 35 s and 1 m 0 s. DATA only: the page prints none and does not say the two agree.
    drik_start, drik_end, drik_tritiya_end = _at(sat, 17, 51), _at(sun, 17, 12), _at(mon, 17, 15)
    assert timedelta(seconds=80) < start - drik_start < timedelta(seconds=90)  # 1 m 24 s
    assert timedelta(seconds=90) < end - drik_end < timedelta(seconds=100)  # 1 m 35 s
    assert timedelta(0) < t_end - drik_tritiya_end < timedelta(minutes=2)
    # Drik's festival page also prints an Aparahna window 01:11 PM to 03:24 PM on Sunday: DATA ONLY, never printed or relied on;
    # it lies between the sunrise and the sunset the page's sentences use.
    assert _sun(sun)[0] < _at(sun, 13, 11) < _at(sun, 15, 24) < _sun(sun)[1]
    # The site's own sunrise and sunset against Drik's day pages (30/10 06:31 and 05:38 PM; 31/10 06:32 AM and 05:37 PM), printed
    # to the minute: within a minute.
    for d, rise, sett in ((sat, _at(sat, 6, 31), _at(sat, 17, 38)), (sun, _at(sun, 6, 32), _at(sun, 17, 37))):
        assert abs(_sun(d)[0] - rise) < timedelta(minutes=1) and abs(_sun(d)[1] - sett) < timedelta(minutes=1), d
    # CONTROL: other cities. Kolkata, Mumbai and Guwahati give the same Saturday 0 / Sunday 1 / Monday 2 (MEASURED 2026-12-23: none
    # differs from New Delhi), and exactly one of their sunrises is inside the Dwitiya (so the "exactly one" holds in each).
    for where in (_KOLKATA, _MUMBAI, _GUWAHATI):
        assert (_sunrise_idx(sat, where), _sunrise_idx(sun, where), _sunrise_idx(mon, where)) == (0, 1, 2), where
        assert [d for d in days if start <= _sun(d, where)[0] <= end] == [sun], where
    # ... and the control is not vacuous: New Delhi's own Saturday and Monday sunrise tithis are NOT the Dwitiya.
    assert _sunrise_idx(sat) != _DWITIYA and _sunrise_idx(mon) != _DWITIYA


def test_bd_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move():
    sat, sun = _sat(), _sun_day()
    start, end = _bd_bounds()
    sunset_sat, sunset_sun = _sun(sat)[1], _sun(sun)[1]
    # "beginning on Saturday evening, just after Saturday's sunset": on Saturday, after sunset by no more than 30 minutes (14 m 13 s
    # measured: the tightest margin on the page) and before midnight.
    assert start.date() == sat and timedelta(0) < start - sunset_sat <= timedelta(minutes=30) and start < _at(sun, 0)
    assert _idx(start - timedelta(seconds=2)) == _PRATIPADA and _idx(start + timedelta(seconds=2)) == _DWITIYA
    # "ending on Sunday, before Sunday's sunset": on Sunday, before the sunset (23 m 48 s before it, measured), after the sunrise.
    assert end.date() == sun and _sun(sun)[0] < end <= sunset_sun and sunset_sun - end > timedelta(minutes=20)
    assert _idx(end - timedelta(seconds=2)) == _DWITIYA and _idx(end + timedelta(seconds=2)) != _DWITIYA
    # "more than 23 hours": at least 23 h and under 24 h (21 m 11 s over, 38 m 49 s under). The page never says "24 hours",
    # "a little over" or "about N hours".
    assert timedelta(hours=23) <= end - start < timedelta(hours=24)
    assert (end - start) - timedelta(hours=23) > timedelta(minutes=15) and timedelta(hours=24) - (end - start) > timedelta(minutes=30)
    # The words, derived from the numbers, are the words the page and the FAQ print.
    sw, ew, dw = _start_words(start), _end_words(end), _duration_words(start, end)
    assert (sw, ew, dw) == ("on Saturday evening, just after Saturday’s sunset", "on Sunday, before Sunday’s sunset",
                            "more than 23 hours")
    assert f"reads the Dwitiya as beginning {sw}, and ending {ew}, so it lasts {dw}." in W1
    a2 = _article().faqs[1]["a"].replace("'", "’")
    assert f"reads the Dwitiya as beginning {sw}, and ending {ew}, so it lasts {dw} (computed here, not taken from Drik Panchang)" in a2
    # The same ephemeris, to the second (the ONE place exact instants are pinned): Sat 17:52:24 -> Sun 17:13:35 IST.
    assert abs((start - datetime(2027, 10, 30, 17, 52, 24, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 10, 31, 17, 13, 35, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((sunset_sat - datetime(2027, 10, 30, 17, 38, 11, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((sunset_sun - datetime(2027, 10, 31, 17, 37, 23, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((_sun(sun)[0] - datetime(2027, 10, 31, 6, 31, 51, tzinfo=_IST)).total_seconds()) <= 2
    # Controls: the words are DERIVED from the instants, so moving an instant across a bound moves the words and the inequalities
    # above go red. A page that kept these words while the ephemeris moved would be caught.
    # start: the page's, then before sunset (15 minutes earlier), past the "just after" band (16 minutes later), later in the
    # evening, late in the evening, and after midnight, then before sunrise.
    assert _start_words(start - timedelta(minutes=15)) == "on Saturday, before Saturday’s sunset" != sw
    assert _start_words(start - timedelta(hours=3)) == "on Saturday, before Saturday’s sunset"
    assert _start_words(start + timedelta(minutes=15)) == sw == _start_words(start - timedelta(minutes=14))
    assert _start_words(start + timedelta(minutes=16)) == "on Saturday evening, after Saturday’s sunset" != sw
    assert _start_words(start + timedelta(hours=3)) == "on Saturday evening, after Saturday’s sunset"
    assert _start_words(start + timedelta(hours=6)) == "late in the evening on Saturday, after Saturday’s sunset"
    assert _start_words(start + timedelta(hours=7)) == "in the early hours of Sunday, before Sunday’s sunrise in New Delhi"
    assert _start_words(_sun(sat)[0] - timedelta(hours=1)) == "in the early hours of Saturday, before Saturday’s sunrise in New Delhi"
    assert not (start - timedelta(minutes=15) - sunset_sat > timedelta(0))
    assert not (start + timedelta(minutes=16) - sunset_sat <= timedelta(minutes=30))
    assert not ((start + timedelta(hours=7)).date() == sat)  # a start after midnight is no longer "Saturday evening"
    # end: before sunset (the page's), 25 minutes later (just after Sunday's sunset), past the band (55 minutes later), and after
    # midnight; and 12 hours earlier (before sunrise).
    assert _end_words(end - timedelta(minutes=10)) == ew == _end_words(end - timedelta(hours=5))
    assert _end_words(end + timedelta(minutes=25)) == "on Sunday evening, just after Sunday’s sunset" != ew
    assert _end_words(end + timedelta(minutes=50)) == "on Sunday evening, just after Sunday’s sunset"
    assert _end_words(end + timedelta(minutes=55)) == "on Sunday evening, after Sunday’s sunset" != ew
    assert _end_words(sunset_sun + timedelta(hours=3)) == "on Sunday evening, after Sunday’s sunset"
    assert _end_words(sunset_sun + timedelta(hours=5)) == "late in the evening on Sunday, after Sunday’s sunset"
    assert _end_words(end + timedelta(hours=8)) == "in the early hours of Monday, before Monday’s sunrise in New Delhi"
    assert _end_words(end - timedelta(hours=12)) == "in the early hours of Sunday, before Sunday’s sunrise in New Delhi"
    assert not (end + timedelta(minutes=25) <= sunset_sun) and not ((end + timedelta(hours=8)).date() == sun)
    # duration: "more than 23 hours" holds from 23 h up to (not including) 24 h, with 21 m 11 s and 38 m 49 s of margin.
    assert _duration_words(start, end - timedelta(minutes=22)) == "under 23 hours" != dw
    assert _duration_words(start, end - timedelta(minutes=21)) == dw
    assert _duration_words(start, end + timedelta(minutes=38)) == dw
    assert _duration_words(start, end + timedelta(minutes=39)) == "more than 24 hours" != dw
    assert _duration_words(start, end - timedelta(hours=1)) == "under 23 hours"
    assert not (timedelta(hours=23) <= (end - timedelta(minutes=22)) - start < timedelta(hours=24))
    assert not (timedelta(hours=23) <= (end + timedelta(minutes=39)) - start < timedelta(hours=24))


def test_bd_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these(client):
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
    # Every paragraph is ONE physical line of the template, printed once: ten `<p>` lines, each opening and closing on its own line.
    nc = _template_nocomment()
    p_lines = [ln.strip() for ln in nc.splitlines() if "<p>" in ln or "</p>" in ln]
    assert len(p_lines) == 10 and all(ln.startswith("<p>") and ln.endswith("</p>") for ln in p_lines)
    assert [_html.unescape(_squash(ln)).strip() for ln in p_lines] == PARAS
    assert nc.count("<p>") == 10 and nc.count("</p>") == 10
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
    order = [text.index(s) for s in (CI1, CI2, TIP, D2, R1, R2, W1, T1, M1, M1C, M1D, N1, C1)]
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
    # Nothing of the audit comment reaches the page.
    assert "geoname-id" not in text and "HTTP" not in text and "FORBIDDEN" not in text and "frontend-engineer" not in text
    assert "UNSOURCED" not in text and "drikpanchang" not in text.lower() and "date-time" not in text
    assert "geoname-id" not in html and "FORBIDDEN" not in html and "UNSOURCED" not in html
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph, or a dropped one, is red.
    assert (N1 + " More.") not in _paragraphs(client) and N1 in _paragraphs(client)
    assert _paragraphs(client).count(CI1) == 1 and _paragraphs(client).count(D2) == 1 and _paragraphs(client).count(N1) == 1


def test_bd_the_audit_comment_records_the_sources_the_absences_and_the_forbidden_words():
    """The audit comment sits next to the dates, as a Jinja comment that never renders. Its required strings are listed in the
    module docstring (AUDIT COMMENT REQUIRED STRINGS): the Drik fetch and its HTTP 200s, the festival page's own record, the measured
    instants, the 'UNSOURCED, 0 hits' list and the FORBIDDEN list. There is NO [UNSOURCED-derived] tag: this page has no derived
    sentence."""
    raw = _template_source()
    src = " ".join(raw.split())
    assert src.startswith("{# lastmod: ") and "geoname-id 1261481" in src and "HTTP 200" in src
    assert re.search(r"bhai-dooj-date-time\.html\?year=2027&geoname-id= ?1261481 returned HTTP 200", src), "the festival page record"
    assert "31 October 2027" in src and "Kartika, Shukla Dwitiya" in src
    assert "17:52:24" in src and "17:13:35" in src
    m = re.search(r"UNSOURCED, 0 hits in knowledge/\*\.md \(11 files, word-bounded\): ([^.]*)\.", src)
    assert m, "the 'UNSOURCED, 0 hits' line"
    for word in ("Bhai", "Dooj", "Yamuna", "tilak", "Raksha", "Chitragupta", "aparahna", "Diwali", "Kartik"):
        assert re.search(rf"\b{word}\b", m.group(1)), word
    assert "FORBIDDEN" in src
    forbidden = src.split("FORBIDDEN", 1)[1]
    for word in ("Bhaiya", "Bhau Beej", "Yama Dwitiya", "Chitragupta", "Yamuna", "tilak", "aparahna", "Diwali", "Govardhan",
                 "kshaya", "2026", "2028", "classical"):
        assert word in forbidden, word
    # No derived sentence exists, so no derived tag exists.
    assert "[UNSOURCED-derived]" not in raw and "UNSOURCED-derived" not in raw
    # The comment is a comment: it closes before the first callout, and holds no `#}` inside.
    comment = re.search(r"\{# dates:.*?#\}", raw, flags=re.S) or re.search(r"\{#(?! lastmod).*?#\}", raw, flags=re.S)
    assert comment and "UNSOURCED, 0 hits" in " ".join(comment.group(0).split())
    assert raw.index("#}") < raw.index("callout-insight") and raw.count("{#") == raw.count("#}")
    # Control: the extractor reads a list and would not read a missing one.
    sample = "UNSOURCED, 0 hits in knowledge/*.md (11 files, word-bounded): Bhai, Dooj and Kartik. Next."
    assert re.search(r"UNSOURCED, 0 hits in knowledge/\*\.md \(11 files, word-bounded\): ([^.]*)\.", sample).group(1) == \
        "Bhai, Dooj and Kartik"
    assert not re.search(r"\bYamuna\b", "Bhai, Dooj and Kartik")


def test_bd_the_page_states_its_one_date_on_its_own_line_with_one_source():
    # The date gate attributes a date by its physical source line, so the ONE dated line names ONE source, carries ONE date, and no
    # other line carries an October date. Written as raw lines of the template (comments removed).
    body = _template_nocomment()
    lines = [ln.strip() for ln in body.splitlines() if "October" in ln]
    assert lines == [DATE_LINE], lines
    assert len(re.findall(r"\b\d{1,2} October 2027\b", lines[0])) == 1 and len(re.findall(r"\b20\d\d\b", lines[0])) == 1
    low = _html.unescape(lines[0]).lower()
    assert "bhai dooj" in low and "drik panchang" in low
    # The only other sentence naming the festival (D2) carries no date on its line, so the gate reads no second claim from it.
    named = [ln for ln in body.splitlines() if "Bhai Dooj" in ln and "October" not in ln]
    assert len(named) == 1 and "festivals page" in named[0] and "Bhaiya" not in named[0]
    assert not re.search(r"\b20\d\d\b|\b\d{1,2} October\b", named[0]), named[0]
    # Drik's own aliases for the festival (its month and day pages say "Bhaiya Dooj", its festival page "Bhai Dooj | Bhau Beej", and it
    # lists Yama Dwitiya and Chitragupta) are DATA: none of them is on any line of the page, and the date gate has no alias for any of
    # them, so a line carrying one with a date would not be attributed (it is kept off the page rather than relied on).
    low_body = _html.unescape(body).lower()
    for alias in ("bhaiya", "bhau beej", "bhau", "beej", "yama dwitiya", "chitragupta", "bhratri", "bhai tika", "bhai phonta"):
        assert alias not in low_body, alias
    gate = _gate()
    gate_names = {k.lower() for k in gate.SOURCES}
    assert "bhai dooj" in gate_names and gate.SOURCES["bhai dooj"].key == "registry:bhai-dooj"
    for alias in ("bhaiya dooj", "bhaiya", "bhau beej", "bhratri dwitiya", "yama dwitiya", "chitragupta"):
        assert alias not in gate_names, alias
    assert "bhai-dooj" not in gate.HAND_ALIASES.values() and "bhaiya dooj" not in gate.HAND_ALIASES
    assert "bhau beej" not in gate.HAND_ALIASES
    # CI2 and every weekday-only sentence carry no date at all.
    for s in (CI2, R2B, R2C, W1, T1, C4, C5, D2):
        assert "October" not in s and not re.search(r"\b\d{1,2} \w+ 20\d\d\b", s), s
    assert "2027" not in CI2 and "2027" in C5  # C5's "carries 2027 only" is a year, not a dated claim
    # The sunrise-agreement sentence prints no date of its own: it is the line the gate must NOT read as a claim, so the page has no
    # ComputedSource phrase on it.
    assert "sunrise reckoning" not in _visible_template_text().lower()
    # Control: the pattern catches a second dated line.
    assert len([ln for ln in (DATE_LINE + "\n" + DATE_LINE.replace("Sunday, 31", "Monday, 1")).splitlines() if "October" in ln]) == 2


def test_bd_the_date_gate_reads_the_date_from_the_registry_source_and_the_controls_turn_it_red(tmp_path, monkeypatch):
    gate = _gate()
    claims, unclaimed, _n, _bare = gate.collect_claims()
    mine = [c for c in claims if c.path.name == f"{SLUG}.html"]
    assert len(mine) == 1 and not [u for u in unclaimed if u.path.name == f"{SLUG}.html"]
    (sun,) = mine
    assert sun.source.kind == "registry" and sun.source.key == "registry:bhai-dooj"
    assert sun.day == date(2027, 10, 31) and sun.weekday == "Sunday"
    assert "bhai dooj" in sun.text.lower()
    assert gate.gate_1_source_agreement(mine) == [] and gate.gate_2_weekday_agreement(mine) == []
    assert gate.gate_3_strict_attribution(mine) == []
    # NO ComputedSource was added for this slice: the Dwitiya agrees with the registry, so there is nothing to attribute to a
    # computation, and no key of the gate's phrase map mentions the Dwitiya or this festival other than the registry's.
    computed = gate.computed_sources()
    assert not [k for k in computed if any(w in k.lower() for w in ("dwitiya", "bhai", "dooj", "bhaiya", "bhau"))], list(computed)
    by_lower = {k.lower(): v for k, v in gate.SOURCES.items()}
    assert by_lower["bhai dooj"].kind == "registry" and by_lower["bhai dooj"].key == "registry:bhai-dooj"
    # CONTROLS on a copy of the REAL page (gate.LEARN_DIR pointed at it), each of which must turn the gate red:
    real = _template_source()
    page = tmp_path / f"{SLUG}.html"
    monkeypatch.setattr(gate, "LEARN_DIR", tmp_path)

    def run(body: str):
        page.write_text(body, encoding="utf-8")
        return gate.collect_claims()[0]

    assert gate.gate_1_source_agreement(run(real)) == []
    # (a) the date moved to the day before: the registry source disagrees.
    assert real.count("Sunday, 31 October") == 1
    assert gate.gate_1_source_agreement(run(real.replace("Sunday, 31 October", "Saturday, 30 October")))
    # (b) the date moved to 1 November (the Tritiya day).
    assert gate.gate_1_source_agreement(run(real.replace("Sunday, 31 October", "Monday, 1 November")))
    # (c) the weekday changed, the date kept: Gate 2 sees the weekday disagree.
    assert gate.gate_2_weekday_agreement(run(real.replace("Sunday, 31 October", "Monday, 31 October")))
    # (d) the festival phrase dropped from the dated line: the date is no longer attributed (Gate 3).
    old = "<p>Drik Panchang (New Delhi) lists Bhai Dooj on"
    assert real.count(old) == 1
    assert gate.gate_3_strict_attribution(run(real.replace(old, "<p>Drik Panchang (New Delhi) lists the day on")))
    # (e) the year moved: the registry's 2028 date is 19 October, so 31 October 2028 disagrees.
    assert gate.gate_1_source_agreement(run(real.replace("31 October 2027", "31 October 2028")))
    # (f) the festival given Drik's alias: the gate has no such name, so the date is not attributed.
    assert gate.gate_3_strict_attribution(run(real.replace(old, "<p>Drik Panchang (New Delhi) lists Bhaiya Dooj on")))
    # Control: the real page is clean again.
    assert gate.gate_3_strict_attribution(run(real)) == []


def test_bd_the_page_attributes_the_date_to_drik_agrees_with_the_sunrise_rule_and_claims_no_rule_for_drik(client):
    text = _text(client)
    visible, registry = _visible_template_text(), _registry_text()
    for s in (CI1, CI2, D2, R2C, W1B, T1, C4, C5, M1C, M1D):
        assert s in text, s
    assert text.count("Sunday, 31 October 2027") == 1 and text.count("31 October") == 1
    assert text.count("sunrise rule") == 2 == CI2.count("sunrise rule") + R2C.count("sunrise rule")
    assert text.count("sunrise-rule") == 1 == C5.count("sunrise-rule")
    assert text.count("running at sunrise") == 1 == R2.count("running at sunrise")
    # The page says the sunrise rule "gives the same day" once (CI2) and never says "differ" of the two sources, "disagree",
    # "agree", "two dates", never why Drik lists anything, never "because", never calls Drik right or wrong, never says Drik "uses"/
    # "follows" anything.
    assert text.count("gives the same day") == 1 == CI2.count("gives the same day")
    # "differs by city" (C3) and "the difference between the longitudes" (R1C) are the only two; "disagree" is nowhere.
    assert text.lower().count("differs") == 1 == C3.lower().count("differs")
    assert text.lower().count("differ") == 2 == C3.lower().count("differ") + R1C.lower().count("differ")
    assert "disagree" not in text.lower() and "agree" not in text.lower() and "agree" not in registry.lower()
    assert "two dates" not in text and "both dates" not in text and "does not choose" not in text and "two sources" not in text
    assert text.lower().count("because") == 0 and visible.lower().count("because") == 0 and text.lower().count("why") == 0
    assert "might" not in text.lower() and "earlier" not in text.lower() and "one day" not in text.lower()
    assert "depend" not in text.lower() and "classical" not in text.lower() and "classical" not in registry.lower()
    for body in (text, visible, registry):
        assert not re.search(BD_CLASSES["rule_claims"][0], body, re.IGNORECASE), body
        assert not re.search(r"drik[^.;]{0,40}\b(?:rule|reckon|chooses|counts|applies|uses|follows|wrong|right|correct|error)",
                             body, re.IGNORECASE), body
    # Drik's own claims are the Sunday date, the tithi it prints and the month name; the page says Drik LISTS the day and NAMES
    # the month, and never that Drik reckons by anything. The sunrise rule is the page's own ("This site's own ...").
    assert text.count("lists") == 2 == CI1.count("lists") + D2.count("lists")
    both = [x for x in re.split(r"(?<=\.)\s+", text) if "Drik" in x and "sunrise rule" in x]
    assert both == []
    assert "calendar follows" not in text and "more important" not in text and "spiritual" not in text and "mundane" not in text
    # Controls: the check does catch a rule given, and does not catch what the page says.
    for bad in ("so the sunrise rule says Sunday", "Drik Panchang applies the sunrise rule", "a calendar that uses another test",
                "so Drik is wrong", "Drik is right", "the two sources differ", "this page does not choose", "the day you choose between",
                "Drik Panchang follows the evening rule", "the day might fall one day earlier", "it depends on when it begins",
                "the two sources agree", "the sources disagree", "this page does not say which reckoning to follow"):
        assert re.search(BD_CLASSES["rule_claims"][0], bad, re.IGNORECASE), bad
    assert not re.search(BD_CLASSES["rule_claims"][0],
                         " ".join((CI1, CI2, R2C, W1B, T1, D2, C4, C5, M1B, M1C, M1D)), re.IGNORECASE)
    # The corpus lines the page rests on, as printed (1-based line numbers in the module docstring; 0-based here).
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "Look at the sunrise to determine a Tithi." in ref[2378] and "span 2 civil days" in ref[2379]
    assert "pick the civil day where, at the" in ref[2382] and "time of sunrise, the Tithi has already occurred" in ref[2383]
    assert "changes by exactly 12°" in ref[2111] and "tithis 1–15 are Shukla" in ref[2119] and ref[2120].startswith("16–30 Krishna")
    assert "Krishna/Bahula" in ref[2118] and "waning" in ref[2119] and "Sukla/Suddha" in ref[2118] and "waxing" in ref[2118]
    assert "a lunar month is 30 tithis" in ref[2117] and "the result is 1..30" in ref[2115]
    # Rao Table 3: the Pratipada row is the 1st tithi in the Shukla column and the Dwitiya row the 2nd (the Krishna column's 16th
    # and 17th are never printed), and the lord (the Moon, for the Dwitiya) is never printed.
    assert ref[2128] == "| 1st | 16th | Pratipat / Pratipada / Padyami | Sun |"
    assert ref[2129] == "| 2nd | 17th | Dwitiya / Vidiya | Moon |"
    assert "lord" not in text.lower() and "Moon |" not in text and "Sun |" not in text and "Rahu" not in text
    assert ref[2145].startswith("**Naming convention**") and "paksha first" in ref[2145]
    assert "A tithi can exceed 24 hours" in ref[2387]
    # R1/R1B/R2B: "the second tithi" and "the 2nd" are Table 3's Dwitiya row, "30 tithis" the month's count, "the 1st" the
    # Pratipada row.
    assert R1.startswith("Dwitiya is the second tithi") and "30 tithis of a lunar month" in R1B and R1B.endswith("it is the 2nd.")
    assert R2B.endswith("Shukla Dwitiya, the 2nd.") and "Shukla Pratipada, the 1st" in R2B
    # "the reference works this site draws on ... number": plural, because the passages come from two works (Rao's textbook and
    # Rao's Lessons); the singular "reference text" was ruled untrue by the astro-auditor (2026-12-23).
    assert "the reference works this site draws on, which number the 30 tithis" in R1B
    assert "reference text" not in text and "reference works" in text and text.count("reference works") == 2
    assert "Krishna" not in text and "Krishna" not in registry


def test_bd_only_31_october_2027_and_these_digits_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        # One month name on the page, October, only ever after 31.
        assert set(_MONTHS.findall(body)) == {"October"}, where
        assert set(re.findall(r"\b(\d{1,2}) October\b", body)) == {"31"}, where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        assert not re.search(r"\d:\d\d|\b\d{1,2}\.\d{2}\b", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(minutes?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body.replace("1st", "").replace("2nd", "")), where
        assert set(re.findall(r"\b(\d+) hours?\b", body)) <= {"23"}, where
        for other in ("29 October", "30 October", "1 November", "10 November", "11 November", "19 October", "Monday", "Tuesday",
                      "Wednesday", "Thursday", "Friday"):
            assert other not in body, (where, other)
    # The digits: the date and the year, "30 tithis", "the 1st", "the 2nd", "12 degrees", "23 hours"; nothing else.
    assert set(re.findall(r"\d+", text)) == {"31", "30", "2027", "1", "2", "12", "23"}
    assert set(re.findall(r"\d+", template)) == {"31", "30", "2027", "1", "2", "12", "23"}
    assert set(re.findall(r"\d+", registry)) == {"31", "2027", "1", "2", "23"}
    # The date is on the page once in the callout and nowhere else; "October" appears exactly once on the page.
    assert text.count("31 October") == 1 == template.count("31 October") and text.count("October") == 1 and template.count("October") == 1
    assert text.count("31 October 2027") == 1
    # "2027": the dated line and the closing callout's "carries 2027 only".
    assert text.count("2027") == 2 == template.count("2027")
    assert text.count("12 degrees") == 1 and text.count("23 hours") == 1 and text.count("30 tithis") == 1
    assert text.count("1st") == 1 == template.count("1st") and text.count("2nd") == 2 == template.count("2nd")
    assert "30th" not in text and "30th" not in registry and "24" not in text and "22" not in text
    # "23 hours" only ever follows "more than": the lower bound is 23 h with 21 m 11 s of margin and the upper one 24 h with 38 m 49 s,
    # so the page never says "23 hours" alone, "about 23 hours", "nearly 24 hours" or any other figure.
    for body in (text, template, registry):
        assert body.count("23 hours") == body.count("more than 23 hours"), body.count("23 hours")
    assert "about 23" not in text and "exactly 23" not in text and "twenty-three" not in text.lower() and "24 hours" not in text
    assert "a little under" not in text and "a little under" not in registry and "a little under" not in template
    assert "a little over" not in text and "early evening" not in text and "early evening" not in registry
    # The weekdays: Saturday and Sunday only.
    assert {d for d in _WEEKDAYS if d in text} == {"Saturday", "Sunday"}
    assert {d for d in _WEEKDAYS if d in template} == {"Saturday", "Sunday"}
    assert {d for d in _WEEKDAYS if d in registry} == {"Saturday", "Sunday"}
    for body in (text, template):
        for day in ("Saturday", "Sunday"):
            assert body.count(day) == sum(s.count(day) for s in _PIECES), day
    assert re.findall(r"(Tuesday|Wednesday|Monday|Thursday|Friday|Saturday|Sunday), \d+ \w+ \d{4}", text) == ["Sunday"]
    # No clock time of any kind and no minute or second count: "23 hours" is the only time figure.
    assert "midnight" not in text and "small hours" not in text and "midnight" not in registry
    assert "shortly" not in text and "late afternoon" not in text and "shortly" not in registry
    # Controls: the patterns catch what they forbid.
    assert set(re.findall(r"\d+", "31 October 2027 and 30 October")) == {"31", "2027", "30"}
    assert re.findall(r"\b(\d{1,2}) October\b", "30 October") == ["30"]
    assert _MONTHS.search("in March") and _MONTHS.search("31 October") and not _MONTHS.search("may differ")
    assert re.search(r"\d:\d\d", "at 17:52") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 5 pm", re.IGNORECASE)
    assert re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "the 31st") and not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "twenty-ninth")
    assert "about 23 hours".count("23 hours") != "about 23 hours".count("more than 23 hours")  # the equality above has teeth
    assert "a little under 24 hours".count("24 hours") != "a little under 24 hours".count("more than 24 hours")


def test_bd_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    # Computed from the pinned sentences, then pinned as literals so a miscount of either shows.
    expected = {"Bhai Dooj": 2, "Dwitiya": 7, "Pratipada": 1, "Kartika": 2, "Shukla": 5, "Saturday": 4, "Sunday": 9, "New Delhi": 6,
                "Drik Panchang": 7, "sunrise": 9, "sunset": 3, "tithi": 7, "festivals page": 2, "Panchang": 9, "panchang": 1,
                "1st": 1, "2nd": 2, "second": 1, "rite": 1, "clock time": 1, "fortnight": 3, "sunrise rule": 2, "sunrise-rule": 1,
                "evening": 1, "Full Moon": 1, "New Moon": 1, "civil days": 1, "amanta": 2, "purnimanta": 2, "suklanta": 1, "lists": 2,
                "gives the same day": 1, "differs": 1, "differ": 2, "lunar month": 2, "waxing": 2, "both": 1,
                "reference works": 2, "assigned": 1, "computed here": 1, "the only sunrise": 1}
    for word, n in expected.items():
        assert sum(s.count(word) for s in _PIECES) == n, (word, sum(s.count(word) for s in _PIECES))
        assert text.count(word) == n, (word, text.count(word))
        assert template.count(word) == n, (word, template.count(word))
    # "Bhai Dooj" is the page's NAME: in CI1 and D2; the registry entry carries it in the title, the summary, the SEO fields and the
    # FAQs; the festival's other names are said nowhere on the page or in the entry.
    assert text.count("Bhai Dooj") == 2 == CI1.count("Bhai Dooj") + D2.count("Bhai Dooj")
    assert "Bhai Dooj" in registry
    for body in (text, template, registry):
        assert body.lower().count("dooj") == body.lower().count("bhai dooj")
        assert body.lower().count("bhai") == body.lower().count("bhai dooj")
    assert (text + " Bhai Dooj").count("Bhai Dooj") == 3 != 2
    # Kartika is named in CI1 and M1C only, both Drik's naming (every sentence naming it names Drik Panchang); no other month is
    # named, and there is no derived "same tithi" sentence.
    assert text.count("Kartika") == 2 == CI1.count("Kartika") + M1C.count("Kartika")
    assert [x for x in re.split(r"(?<=\.)\s+", text) if "Kartika" in x and "Drik Panchang" not in x] == []
    assert "Ashwina" not in text and "Ashwina" not in template and "Ashwina" not in registry and "Kartika" in registry
    # Pratipada is named once, in R2B ("Shukla Pratipada", the tithi at Saturday's sunrise); the Tritiya after the Dwitiya and the
    # Amavasya before the Pratipada are never named, and nor are the other limbs of the Diwali week.
    assert text.count("Pratipada") == 1 == R2B.count("Pratipada") and "Pratipada" in registry
    assert "Tritiya" not in text and "Tritiya" not in registry and "Tritiya" not in template
    assert "Amavasya" not in text and "Amavasya" not in registry and "Amavasya" not in template
    assert "<a" not in re.search(r"<p>A tithi belongs.*?</p>", _template_nocomment(), flags=re.S).group(0)
    # "classical" is NOWHERE on this page, template or entry (the Govardhan page's three uses are not carried over): M1B says "the
    # reference works this site draws on" and R1B the same; there is no statement that anything is classical.
    for body in (text, template, registry):
        assert "classical" not in body.lower(), body.lower().count("classical")
    assert (text + " classical").lower().count("classical") == 1 != 0  # the check above has teeth
    # "evening" is the start's one use (W1), and "sunset" is the tip's and the two ends' anchor.
    assert text.count("evening") == 1 == W1.count("evening")
    assert text.count("sunset") == 3 == TIP.count("sunset") + W1.count("sunset")
    assert text.count("just after") == 2 == M1B.count("just after") + W1.count("just after")
    assert text.count("before") == 1 == W1.count("before")
    # A stray extra mention fails the count rather than hiding.
    assert (text + " Dwitiya").count("Dwitiya") == text.count("Dwitiya") + 1
    # No other month name, no school, no deity, no sibling festival (the related slugs carry them).
    for word in ("Bhadrapada", "Chaitra", "Margashirsha", "Adhik", "adhika", "nija", "smarta", "vaishnava", "sect", "Vishnu", "Shiva",
                 "Ganesh", "Lakshmi", "Kubera", "Navratri", "Dussehra", "Diwali", "Karva", "Sharad", "Mahalaya", "Pitru", "Narak",
                 "Naraka", "Annakut", "Govardhan", "Chhoti", "Dhanteras", "Dhantrayodashi", "Dhanvantari", "Yama", "Yamuna",
                 "Gujarat", "Maharashtra", "southern", "Indra", "Braj", "Bhaiya", "Bhau", "Chitragupta", "tilak", "Krishna"):
        assert word not in text and word not in registry and word not in template, word
    # "Shukla" is the waxing fortnight's name (CI1, R1, M1B and R2B twice).
    assert text.count("Shukla Dwitiya") == 2 and text.count("Shukla Pratipada") == 1 and text.count("Shukla, fortnight") == 1


def test_bd_banned_classes_have_controls_and_the_contract_and_registry_entry_are_clean():
    """The ban list proves itself, and the contract and the registry entry (which exist already) are clean of it. The rendered page
    and the template are checked against the same list in the next test."""
    registry = _registry_text()
    contract = _contract_text()
    for where, body in (("contract", contract), ("registry", registry)):
        _check_clean(where, body)
    # Positive controls: every class catches every word it exists for.
    for cls, (rx, positives) in BD_CLASSES.items():
        assert len(positives) >= 15, cls
        for written in positives:
            assert re.search(rx, written, re.IGNORECASE), (cls, written)
            assert BD_BAN.search(written), (cls, written)
    # Survivor controls: the words the page DOES print trip no class, and each is printed in the contract or the registry entry.
    whole = contract + " " + registry
    for survivor in _SURVIVORS:
        assert not BD_BAN.search(survivor), survivor
        assert survivor.lower() in whole.lower(), survivor
    for sentence in SENTENCES + (TIP,) + LABELS + tuple(HEADINGS):
        assert not BD_BAN.search(sentence), sentence
    for para in PARAS:
        assert not BD_BAN.search(para), para
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "ravine", "festival", "Moon", "Saturday", "Sunday", "Pratipada", "Dwitiya", "Shukla Dwitiya",
                 "civil days", "ephemeris", "the sunrise rule gives the same day", "on Saturday evening",
                 "more than 23 hours", "just after Saturday’s sunset", "before Sunday’s sunset", "the 2nd", "the 1st",
                 "Bhai Dooj 2027", "message", "writer", "flourishing", "dependent", "the Full Moon", "Shukla", "waxing", "fortnight",
                 "a time that differs by city", "a local panchang", "suit any rite", "Kartika", "Shukla Pratipada",
                 "the waxing, Shukla, fortnight", "purnimanta", "amanta", "suklanta", "second tithi", "Sunday is the day assigned",
                 "Sunday’s is the only sunrise inside it", "the reference works this site draws on", "Kartika, Shukla Dwitiya"):
        assert not BD_BAN.search(safe), safe
    # Deliberate hazard probes: bare "Bhai" and bare "Dooj" are banned, "Bhai Dooj" is not; "tika" is banned and "Kartika" is not;
    # a "rite" is banned and "suit any rite" is not; "a second" is banned and "the second tithi" is not; "classical" is banned.
    assert BD_BAN.search("Bhai") and BD_BAN.search("Dooj") and not BD_BAN.search("Bhai Dooj") and BD_BAN.search("Bhaiya Dooj")
    assert BD_BAN.search("Bhau Beej") and BD_BAN.search("Yama Dwitiya") and BD_BAN.search("Chitragupta")
    assert BD_BAN.search("tika") and BD_BAN.search("tilak") and not BD_BAN.search("Kartika")
    assert BD_BAN.search("a rite") and not BD_BAN.search("suit any rite") and BD_BAN.search("these rites suit it")
    assert BD_BAN.search("a second") and BD_BAN.search("five seconds") and not BD_BAN.search("the second tithi")
    assert BD_BAN.search("window of time") and not BD_BAN.search("window for any rite") and BD_BAN.search("the classical table")
    assert BD_BAN.search("Krishna") and BD_BAN.search("Krishna Dwitiya") and BD_BAN.search("Pratipada at dusk")
    assert not BD_BAN.search("fortnight") and BD_BAN.search("midnight") and BD_BAN.search("a little under 24 hours")
    assert not BD_BAN.search("more than 23 hours") and BD_BAN.search("more than 24 hours") and BD_BAN.search("about 23 hours")
    assert BD_BAN.search("early evening") and not BD_BAN.search("on Saturday evening") and BD_BAN.search("shortly after sunset")
    assert BD_BAN.search("shortly before sunset") and BD_BAN.search("late afternoon")
    assert not BD_BAN.search("just after Saturday’s sunset") and BD_BAN.search("at 17:52") and BD_BAN.search("about an hour")
    assert BD_BAN.search("Friday") and BD_BAN.search("Monday") and not BD_BAN.search("Saturday") and not BD_BAN.search("Sunday")
    assert BD_BAN.search("30 October") and BD_BAN.search("1 November") and BD_BAN.search("the 30th") and not BD_BAN.search("the 2nd")
    assert BD_BAN.search("Diwali") and BD_BAN.search("Govardhan Puja") and BD_BAN.search("Narak Chaturdashi")
    assert BD_BAN.search("Tritiya") and BD_BAN.search("Amavasya") and BD_BAN.search("Ashwina") and BD_BAN.search("Kartik")
    # A constructed bad page: each of these, appended to a good sentence, is caught.
    for bad in ("Yamuna fed her brother Yama.", "Sisters apply tilak on their brothers’ foreheads.", "Brothers give gifts in return.",
                "It closes the five days of Diwali.", "Pray for long life and no untimely end.", "A full meal is served.",
                "A brother without a sister goes to a cousin’s house.", "Bhaiya Dooj is the same day.", "It is also called Bhau Beej.",
                "Yama Dwitiya and Chitragupta Puja are its names.", "The aparahna window is 01:11 PM.", "Raksha Bandhan is the other.",
                "Light a diya at the door.", "It begins at 17:52 IST.", "Sunday is the day after Govardhan Puja.",
                "In 2028 it is the nineteenth.", "The lord of the tithi is the Moon.", "Drik is wrong.",
                "Drik Panchang uses the evening rule.", "It is kept every year.", "The muhurat is 06:31.",
                "It might fall one day earlier.", "Avoid a wedding.", "In Kolkata it is the same.",
                "It lasts a little under 24 hours.", "This is a classical statement.", "A day of love and affection.",
                "The Tritiya begins on Monday.", "Friday’s sunrise has the Amavasya.", "It is Narak Chaturdashi’s neighbour."):
        assert BD_BAN.search(CI2 + " " + bad), bad
    # Control: the contract text is the only place the survivors are checked, and an unprinted survivor would be caught.
    assert "Tritiya".lower() not in whole.lower() and "Bhaiya".lower() not in whole.lower()


def test_bd_banned_classes_are_absent_in_the_rendered_body_and_the_template(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        _check_clean(where, body)
    # The rendered body and the template carry exactly the contract's words, and the contract itself is clean (the previous test).
    # The audit comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    src = _template_source()
    for word in ("Bhaiya", "Yamuna", "tilak", "Chitragupta", "Diwali"):
        assert word in src and word not in rendered, word
    # Survivor controls on the page itself: each survivor is printed on the page or the entry.
    whole = rendered + " " + registry
    for survivor in _SURVIVORS:
        assert survivor.lower() in whole.lower(), survivor
    for sentence in SENTENCES + (TIP,) + LABELS + tuple(HEADINGS):
        assert sentence in rendered or sentence in registry, sentence
    assert "tika" not in re.sub(r"kartika", "", rendered.lower())


def test_bd_the_month_names_are_drik_s_and_there_is_no_derived_sentence(client):
    text = _text(client)
    # M1B: the amanta and suklanta definitions are the corpus's (Rao Lessons #5, as vedic_reference.md L2408-2411); the page says "the
    # reference works this site draws on call suklanta" (the corpus supports only that the reference works used here use the word
    # suklanta, L2408 and L2413; PLURAL, because the passages come from two works) and attributes "purnimanta" to Drik, because the
    # corpus has the word only in an editorial heading (L2406) and an audit row (L2955), never in a source quotation.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "AMANTA and SUKLANTA" in ref[2407] and "AMANTA, new months starts just after AMAVASYA" in ref[2408]
    assert "SUKLANTA, month ends" in ref[2408] + " " + ref[2409] and "with end of SUKLA PAKSHA" in ref[2409]
    assert ref[2405].startswith("**Purnimanta vs amanta is a real, sourced fork**")
    assert M1B.startswith("In the amanta reckoning a month begins just after the New Moon")
    assert "classical" not in text and "classical" not in M1B and "reference text" not in M1B
    assert "which the reference works this site draws on call suklanta and Drik Panchang calls purnimanta" in M1B
    assert M1B.endswith("a month ends with the Shukla fortnight, at the Full Moon.")
    # M1C and M1D: the month name Kartika is DRIK's (its day pages, New Delhi, fetched 2026-12-23: the 31 October page prints
    # "Kartika - Purnimanta, Kartika - Amanta"; the month page prints "Kartika, Shukla Dwitiya"). The page ATTRIBUTES it, says it is
    # the same in both reckonings, and the next sentence says they are Drik's names. It does not say they are classical.
    assert M1C == "Drik Panchang names the month of this day Kartika in both the purnimanta and the amanta reckoning."
    assert M1D == "These are Drik Panchang’s names."
    assert text.index(M1B) < text.index(M1C) < text.index(M1D)
    # NO derived sentence: the Govardhan page's "carries the same month name under both counts, so ... is the same tithi under
    # either" is OMITTED (it was the site's own inference, [UNSOURCED-derived]). Nothing like it is on the page, the template or the
    # registry entry, and nothing says which reckoning to follow (no choice exists, so no sentence asks for one).
    template, registry = _visible_template_text(), _registry_text()
    for body in (text, template, registry):
        low = " ".join(body.split())
        assert "same month name" not in low and "both counts" not in low and "same tithi" not in low and "under either" not in low
        assert "follow" not in low and "which reckoning" not in low and "every state" not in low and "Gujarat" not in body
    assert "[UNSOURCED-derived]" not in _template_source()
    assert [x for x in re.split(r"(?<=\.)\s+", text) if "Kartika" in x and "Drik Panchang" not in x] == []
    # The corpus has ONE line with a word-bounded "Kartika" (L3111, three mentions in the Chaturmas row: a Raman marriage and
    # house-building month list, never for this day) and none for "Ashwin(a)" or "Kartik": so the month name is not asserted as
    # classical, and the page does not call it so.
    whole = "\n".join(p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md")))
    assert len(re.findall(r"\bkartika\b", whole)) == 3 and not re.search(r"\bashwina?\b", whole) and not re.search(r"\bkartik\b", whole)
    hit_lines = [(p.name, n) for p in sorted(_KNOWLEDGE.glob("*.md"))
                 for n, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1) if re.search(r"\bkartika\b", ln, re.I)]
    assert hit_lines == [("vedic_reference.md", 3111)], hit_lines
    assert "Kartika" in ref[3110] and "Chaturmas" in ref[3110] and "House-building" in ref[3110]
    # Controls: "classical" is not said of Kartika, the purnimanta name or anything else; Kartika is only ever Drik's.
    assert "classical" not in CI1 and "classical" not in M1C and "Kartika" not in M1B and "Ashwina" not in M1B
    assert "purnimanta" not in M1B.replace("Drik Panchang calls purnimanta", "")
    assert "Kartika" in M1C and "Ashwina" not in M1C and "both" in M1C and "Drik Panchang" in M1C


def test_bd_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert 3 <= len(a.faqs) <= 4
    assert a.title == "Bhai Dooj 2027: Date and How the Day Is Reckoned"
    assert a.seo_title == "Bhai Dooj 2027: Sunday, 31 October"
    assert a.seo_description == ("Bhai Dooj 2027: Drik Panchang lists Sunday, 31 October, and the sunrise rule in New Delhi "
                                 "gives the same day. How the day is reckoned.")
    assert a.summary == ("Drik Panchang (New Delhi) lists Bhai Dooj on Sunday, 31 October 2027; this site's own sunrise "
                         "rule for New Delhi gives the same day. This page states the date and how the sunrise rule is applied, "
                         "with no clock time and no window for any rite.")
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    # The related cards are the registry's own, each a page that exists, and NOT the older diwali-muhurat-2026 or karva-chauth-2026
    # pages (their copy is unsourced rite copy).
    assert a.related == ("govardhan-puja-2027", "diwali-2027", "narak-chaturdashi-2027", "chhath-puja-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert not [s for s in a.related if s in ("karva-chauth-2026", "diwali-muhurat-2026", "dhanteras-2027")]
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # Appended after Govardhan Puja 2027 (the registry order the festivals card depends on): this page was the LAST article until
    # Chhath Puja 2027 (slice 34) was appended behind it, so it is the second-to-last. The stem "bhai-dooj" is nothing else's
    # prefix, so `learn_article_for` finds this page and no other.
    assert [x.slug for x in ARTICLES if x.slug.startswith("bhai-dooj")] == [SLUG]
    assert ARTICLES[-1].slug == "chhath-puja-2027"  # slice 34
    assert ARTICLES[-2] is a and ARTICLES[-3].slug == "govardhan-puja-2027" and ARTICLES[-4].slug == "narak-chaturdashi-2027"
    assert ARTICLES[-5].slug == "dhanteras-2027" and ARTICLES[-6].slug == "karva-chauth-2027"
    assert len(ARTICLES) == 116
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence (the page never repeats the card's
    # Drik-attributed note, its tithi sentence or its no-source lines, and none of the OLD copy survives anywhere).
    row = next(f for f in FESTIVALS if f.slug == "bhai-dooj")
    page = (_contract_text() + " " + _registry_text()).lower().replace("’", "'")
    n_fragments = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_fragments += 1
            assert not s or s not in page, sentence
    # MEASURED 2026-12-23 after this slice: the row has 7 fragments (four fields split on . ; and the dash: 1 + 2 + 3 + 1, the dash
    # in note_hi); a row that shrank would lower this floor on purpose.
    assert n_fragments >= 7, n_fragments
    for word in ("tilak", "yamuna", "yama ", "raksha", "aparahna", "long life", "untimely", "aarti", "roli", "cousin", "riverbank",
                 "the five days", "closes the five", "brothers gift", "apply tilak", "sister", "brother", "boon", "bhaiya", "bhau",
                 "chitragupta", "diwali"):
        assert word not in page, word
    # The registry's observance_window and rule are data here, never printed or repeated.
    assert row.observance_window == "Dwitiya tithi, as listed by Drik Panchang (New Delhi)"
    assert row.rule == "Kartika Shukla Dwitiya, as listed by Drik Panchang (New Delhi)"
    assert "observance_window" not in page and "kartika shukla dwitiya, as listed" not in page and "prevailing" not in page
    assert "need not be the same" not in page and "we cite no source" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert not getattr(a, "llm_summary", "")
    # The registry copy was rewritten to Drik's attribution in this slice; the old claims went with it.
    assert row.note_en.startswith("Listed by Drik Panchang (New Delhi)")
    assert "closes the five days" not in " ".join(row.significance.split()) and "Yama" not in row.significance
    # Controls: a copied registry sentence would be caught by the comparison above.
    first = " ".join(re.split(r"(?<=[.;—।])\s+", row.significance)[0].lower().split())
    assert first and first in (first + " " + page)


def test_bd_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them(client):
    from astro_ai.learn_registry import ARTICLES

    a = _article()
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert (q1["q"], q2["q"], q3["q"]) == FAQ_Q
    # 1: the one date with its source, the gloss of the tithi and the same-day statement: CI1 and CI2.
    assert q1["a"] == (CI1[:-1] + ", the 2nd tithi of the waxing fortnight. " + CI2).replace("’", "'")
    assert q1["a"].startswith(f"Drik Panchang (New Delhi) lists Bhai Dooj on {_day(_sun_day())}, in Kartika, Shukla Dwitiya,")
    assert "the 2nd tithi of the waxing fortnight" in q1["a"]
    # 2: the rule, the sunrise tithis, the window words, the source of the window and the one sunrise: R2, R2B, R2C, W1, T1.
    start, end = _bd_bounds()
    sw, ew, dw = _start_words(start), _end_words(end), _duration_words(start, end)
    assert q2["a"] == " ".join((R2, R2B, R2C, W1[:-1] + " (computed here, not taken from Drik Panchang).", T1)).replace("’", "'")
    assert (f"reads the Dwitiya as beginning {sw}, and ending {ew}, so it lasts {dw} (computed here, not taken from Drik "
            "Panchang).").replace("’", "'") in q2["a"]
    assert q2["a"].startswith("A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days.")
    assert q2["a"].endswith("so Sunday's is the only sunrise inside it.")
    assert "rule Drik" not in q2["a"] and "Drik Panchang applies" not in q2["a"] and "because" not in q2["a"]
    # 3: what the page does not give, in its own words (the page's closing callout, condensed).
    assert q3["a"] == " ".join((C1, C2, "This site has no sourced statement of any of these.", C4,
                                "The sunrise-rule placement on Sunday, and the start and end of the Dwitiya, are this site’s "
                                "own computation.")).replace("’", "'")
    for f in a.faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        for other in ("2026", "2028", "29 October", "30 October", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"):
            assert other not in both, other
        assert not BD_BAN.search(both.replace("'", "’")), (f["q"], BD_BAN.search(both.replace("'", "’")).group(0))
        assert set(re.findall(r"\d+", both)) <= {"2027", "31", "23", "1", "2"}, f["q"]
    # `because` appears nowhere in the entry.
    assert sum((f["q"] + " " + f["a"]).lower().count("because") for f in a.faqs) == 0
    # Textually distinct from every other article's FAQ answers, and from each other. FAQ 3 opens with the same two sentences as the
    # Govardhan, Narak and Dhanteras 2027 entries' FAQ 3, so the mutation rows on any of them quote the tail that names their own
    # weekday, and must stay unique (the preflight checks it).
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not ({f["a"] for f in a.faqs} & others)
    assert len({f["a"] for f in a.faqs}) == len(a.faqs)
    gv = next(x for x in ARTICLES if x.slug == "govardhan-puja-2027")
    assert gv.faqs[2]["a"].startswith(q3["a"][:100]) and gv.faqs[2]["a"] != q3["a"]
    assert "The Saturday date" in gv.faqs[2]["a"] and "The Saturday date" not in q3["a"]
    # Controls: the distinctness test would catch a copied answer (Govardhan's FAQ 3 is the nearest neighbour).
    assert gv.faqs[2]["a"] not in {f["a"] for f in a.faqs}
    assert ({gv.faqs[2]["a"]} & others) and not ({gv.faqs[2]["a"]} & {f["a"] for f in a.faqs})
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


def test_bd_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
    import pytest

    from astro_ai import llm, storage

    def boom(*a, **k):
        raise AssertionError("the Bhai Dooj page must not call the LLM or storage")

    for mod, names in ((storage, ("get", "put", "get_json", "put_json", "update_json", "delete", "_client")),
                       (llm, ("generate_reading", "generate_outlook_reading", "generate_ask_answer",
                              "generate_dasha_deep_dive", "generate_rashifal_for_rashi"))):
        for name in names:
            assert hasattr(mod, name), name
            monkeypatch.setattr(mod, name, boom)
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    assert "Bhai Dooj 2027" in r.text
    # Control: the patch is live (a patched storage call raises), so a page that called it would have failed.
    with pytest.raises(AssertionError):
        storage.get("x")
    with pytest.raises(AssertionError):
        llm.generate_reading()


def test_bd_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 0
    # The links are the festivals page twice (D2, the closing callout) and the Panchang twice (the tip, the city sentence).
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 2
    assert 'href="/learn/' not in _template_nocomment() and "|safe" not in _template_source()
    low = html.lower()
    for word in ("diwali", "navratri", "karva", "sharad", "dhanteras", "narak", "govardhan", "lakshmi", "kubera", "pitru", "dosh",
                 "vivah", "muhurat", "remed", "saturn", "jupiter", "manglik", "griha", "wedding", "gochar", "hartalika", "onam",
                 "mahalaya", "vrat", "diwali-muhurat-2026", "karva-chauth-2026", "dhanteras-2027", "narak-chaturdashi-2027",
                 "govardhan-puja-2027", "tilak", "yama"):
        assert word not in low, word


def test_bd_govardhan_links_here_once_the_edge_reaches_the_sitemap_the_index_and_the_related_cards(client):
    from astro_ai.learn_registry import ARTICLES, get_article

    gv = get_article("govardhan-puja-2027")
    assert SLUG in gv.related and gv.related[-1] == SLUG
    assert gv.related == ("diwali-2027", "narak-chaturdashi-2027", "navratri-2027", SLUG)
    # The inbound edge is a related card on Govardhan's page: a crawlable link, once, with no edit to its template.
    host = client.get("/learn/govardhan-puja-2027/")
    assert host.status_code == 200 and host.text.count(f'href="/learn/{SLUG}/"') == 1
    gv_src = _source_of("govardhan-puja-2027")
    assert f'href="/learn/{SLUG}/"' not in gv_src and SLUG not in gv_src and gv_src.startswith("{# lastmod: 2026-12-25 #}")
    # Govardhan's page still names Bhai Dooj and the Dwitiya nowhere in its body (its own claims test pins the bans): the card renders
    # outside <article>, and its template names neither outside its audit comment.
    host_text = _html.unescape(_squash(_article_element(host.text))).lower()
    assert "bhai dooj" not in host_text and "dwitiya" not in host_text
    assert "bhai dooj" not in _nocomment(gv_src).lower() and "dwitiya" not in _nocomment(gv_src).lower()
    # The only articles whose related cards carry this page are Govardhan's and Chhath Puja's (slice 34, whose own first card this
    # page is): no other registry entry was edited to add a third.
    assert [x.slug for x in ARTICLES if SLUG in x.related] == ["govardhan-puja-2027", "chhath-puja-2027"]
    # Controls: no other learn template links here (the edge is the registry's `related` tuple only).
    # #1636: diwali-2027 links here once on the words it already prints; every other template still must not.
    for p in sorted(_TEMPLATES.glob("*.html")):
        if p.stem not in (SLUG, "diwali-2027"):
            assert f'href="/learn/{SLUG}/"' not in p.read_text(encoding="utf-8"), p.name
    # This page links to Govardhan Puja, Diwali, Narak Chaturdashi and (slice 34, a registry-only edge with no edit to this
    # template) Chhath Puja 2027 as related cards, once each, and not to the older pages.
    page = _page(client)
    for slug in ("govardhan-puja-2027", "diwali-2027", "narak-chaturdashi-2027", "chhath-puja-2027"):
        assert page.count(f'href="/learn/{slug}/"') == 1, slug
        assert f'href="/learn/{slug}/"' not in _article_element(page), slug
    assert "karva-chauth-2026" not in page and "diwali-muhurat-2026" not in page
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text


def test_bd_there_is_no_shadow_the_festivals_card_and_the_homepage_strip_link_the_page(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for, next_with_articles
    from astro_ai.learn_registry import get_article
    from astro_ai.routes import festivals as festivals_route

    # NO SHADOW (unlike Diwali and Karva Chauth, #1764): `learn_article_for` matches by slug prefix and returns the FIRST article, and
    # no older bhai-dooj page exists, so the /festivals card and the homepage strip link THIS page from the day it lands.
    row = next(f for f in FESTIVALS if f.slug == "bhai-dooj")
    assert learn_article_for(row).slug == SLUG
    assert get_article("bhai-dooj-2026") is None
    # /festivals cuts its cards to six months ahead, so the card for 31 October 2027 is on the page from late April 2027: `today` is
    # pinned, so the test does not depend on the date it runs. MEASURED (2026-12-23, today pinned to 2027-05-15): the card shows the
    # REGISTRY's day, "31 October 2027 · Sunday", and links this page.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 5, 15))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2027-10-31" in r.text and f"/learn/{SLUG}/" in r.text
    flat = _flat(r.text)
    assert re.search(r"Bhai Dooj भाई दूज .{0,40}?31 October 2027 · Sunday", flat)
    assert "Read the full guide: Bhai Dooj 2027: Date and How the Day Is Reckoned" in flat
    # The card carries the registry's Drik-attributed copy and its no-source observance line, and none of the OLD copy.
    assert row.observance in flat and row.significance in flat
    guide = flat.index("Read the full guide: Bhai Dooj 2027")
    card = flat[flat.rindex("Bhai Dooj भाई दूज", 0, guide): guide]  # this card only
    assert row.significance in card and row.observance in card
    assert "tilak" not in card and "long life" not in card and "closes the five" not in card and "aparahna" not in card
    assert "Yama" not in card and "Yamuna" not in card and "Brothers gift" not in card
    # The homepage "Coming up" strip uses the same helper. MEASURED (2026-12-23): from 1 August 2027 the order is (date, priority,
    # slug); Narak Chaturdashi (2027-10-28) is the SIXTEENTH, Diwali's page diwali-2027 (2027-10-29; diwali-muhurat-2026 before #2123 made the lookup year-aware) the
    # SEVENTEENTH, Govardhan Puja (2027-10-30) the EIGHTEENTH and THIS page (2027-10-31) the NINETEENTH.
    strip18 = [(str(d), art.slug) for d, _f, art in next_with_articles(date(2027, 8, 1), 18)]
    assert strip18[-1] == ("2027-10-30", "govardhan-puja-2027") and SLUG not in [s for _d, s in strip18]
    strip19 = [(str(d), art.slug) for d, _f, art in next_with_articles(date(2027, 8, 1), 19)]
    assert strip19[-4:] == [("2027-10-28", "narak-chaturdashi-2027"), ("2027-10-29", "diwali-2027"),
                            ("2027-10-30", "govardhan-puja-2027"), ("2027-10-31", SLUG)]
    # Year-blindness of the card, as for every festival: once 2027's day has passed the card carries 2028's date (19 October 2028)
    # and still links the 2027 page (the page says 2027 only), recorded as data (#2123).
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 4, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2028-10-19" in r.text and "2027-10-31" not in r.text
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert f"/learn/{SLUG}/" not in r.text and row.dates[2028] == "2028-10-19"
    assert re.search(r"Bhai Dooj भाई दूज .{0,40}?19 October 2028 · Thursday", _flat(r.text))


def test_bd_the_panchang_pages_show_the_dwitiya_at_sunrise_on_the_sunday_and_the_registry_copy_as_it_ships(client):
    # DATA (measured 2026-12-23, New Delhi): /panchang/2027-10-31 reads Shukla Dwitiya at sunrise and carries the registry's
    # Drik-attributed note_en in its festival box; the Saturday reads Shukla Pratipada and the Monday Shukla Tritiya at sunrise and
    # carry no Bhai Dooj box. This page states the Sunday and the Dwitiya, and none of the registry copy.
    sat = _flat(client.get("/panchang/2027-10-30?city=New Delhi").text)
    sun = _flat(client.get("/panchang/2027-10-31?city=New Delhi").text)
    mon = _flat(client.get("/panchang/2027-11-01?city=New Delhi").text)
    assert "Shukla Pratipada at sunrise" in sat and "Shukla Dwitiya at sunrise" in sun and "Shukla Tritiya at sunrise" in mon
    assert "Bhai Dooj" in sun and "Bhai Dooj" not in sat and "Bhai Dooj" not in mon
    from astro_ai.festival_registry import FESTIVALS

    row_note = next(f for f in FESTIVALS if f.slug == "bhai-dooj").note_en
    assert row_note.startswith("Listed by Drik Panchang (New Delhi)")
    assert row_note in sun and row_note not in sat and row_note not in mon
    assert "tilak" not in sun.lower() and "long life" not in sun.lower() and "Yamuna" not in sun
    # The same registry note_en ships to the emails and the rashifal prompt through FESTIVALS_BY_DATE (festivals.py); DATA.
    from astro_ai import festivals

    entries = festivals.FESTIVALS_BY_DATE[2027]["2027-10-31"]
    assert [e["slug"] for e in entries if e["slug"] == "bhai-dooj"] == ["bhai-dooj"]
    for day in ("2027-10-30", "2027-11-01"):
        assert day not in festivals.FESTIVALS_BY_DATE[2027] or not [
            e for e in festivals.FESTIVALS_BY_DATE[2027][day] if e["slug"] == "bhai-dooj"]


def test_bd_the_hero_is_three_gold_ticks_and_one_dark_bar_to_scale_lying_across_only_the_middle_one(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert 'id="title-bd27"' in svg and 'id="desc-bd27"' in svg and 'aria-labelledby="title-bd27 desc-bd27"' in svg
    nocomment = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    assert "Bhai Dooj 2027" in svg and "Govardhan" not in nocomment and "Diwali" not in nocomment and "Narak" not in nocomment
    assert "Lakshmi" not in svg and "Yama" not in nocomment and "Tilak" not in nocomment and "Bhaiya" not in nocomment
    assert "<text" not in svg and "<image" not in svg and "<circle" not in svg and "<ellipse" not in svg
    # The header comment says what the picture is NOT.
    header = re.search(r"<!--(.*?)-->", svg, flags=re.S).group(1)
    assert "states no date, time or verdict" in " ".join(header.split())
    visible = nocomment.lower()
    for word in ("flame", "lamp", "diya", "pot", "bath", "oil", "face", "figure", "star", "bow", "arrow", "deity", "text", "image",
                 "circle", "moon", "sun", "leaf", "grain", "wave", "thread", "knot", "idol", "bowl", "night", "disc", "demon", "hill",
                 "mountain", "cow", "umbrella", "finger", "rain", "hand", "river", "sister", "brother", "forehead", "mark", "dot"):
        assert not re.search(rf"\b{word}\b", visible), word
    # Palette: only the three brand colours.
    colours = {c.upper() for c in re.findall(r"#[0-9a-fA-F]{6}\b", visible)}
    assert colours == {"#C8A44D", "#140F1C", "#FAF6EF"}, colours
    # Geometry, derived rather than typed: THREE gold vertical ticks (three sunrises: Saturday, Sunday, Monday) and one dark bar that
    # begins BETWEEN the first two and ends BETWEEN the last two (a span that holds exactly one sunrise, Sunday's, with margin on
    # both sides), TO SCALE: the tick spacing is one day, so the bar's left edge is the start's distance after Saturday's sunrise and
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
    # To scale, from the ephemeris: Saturday's sunrise to the start is 11.35 h and to the end 34.71 h of a 24 h tick spacing
    # (x about 117.3 and 214.6 with the ticks at 70, 170 and 270).
    start, end = _bd_bounds()
    day_px = t2 - t1
    want_left = t1 + day_px * (start - _sun(_sat())[0]).total_seconds() / 86400
    want_right = t1 + day_px * (end - _sun(_sat())[0]).total_seconds() / 86400
    assert 11.0 < (start - _sun(_sat())[0]).total_seconds() / 3600 < 11.7 and 34.4 < (end - _sun(_sat())[0]).total_seconds() / 3600 < 35.0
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


def test_bd_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # The page asserts no rule of its own for the festival because knowledge/*.md has none: a zero for the TERMS, not the concept, and
    # data/ was absent (no source book was present, so scripts/corpus_search.py --absent could not run): this is a word-bounded scan
    # of the 11 knowledge/*.md files only. When a source lands this turns red and the page's claim that it gives the Sunday as
    # Drik's is to be revisited, not edited around.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\bbhai\b", r"\bdooj\b", r"\bbhaiya\b", r"\byamuna\b", r"\btilak", r"\braksha\b", r"\bchitragupta", r"\baparahna",
                 r"\bkartik\b", r"\bdiwali", r"\bdeepavali", r"\bbhau\b", r"\bbhau beej\b", r"\byamraj", r"\byami\b", r"\bbandhan",
                 r"\baarti", r"\broli\b", r"\bgovardhan", r"\bannakut", r"\bkshaya", r"\bashwina?\b"):
        assert not re.search(term, whole), term
    # "Beej" is on ONE line (SOURCES.md L376, an audit row for the Shani Beej and Rahu Beej mantras): never "Bhau Beej".
    beej = [(p.name, n) for p in sorted(_KNOWLEDGE.glob("*.md"))
            for n, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1) if re.search(r"\bbeej\b", ln, re.I)]
    assert beej == [("SOURCES.md", 376)], beej
    # "Dwitiya" and "Vidiya" are on exactly ONE line (L2130, the Table 3 row, "| 2nd | 17th | Dwitiya / Vidiya | Moon |"): a tithi
    # classification, never a festival source, and the page says nothing of the other spelling.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    ref_lines = ref.splitlines()
    for term in (r"\bdwitiya\b", r"\bvidiya\b"):
        assert [n for n, ln in enumerate(ref_lines, 1) if re.search(term, ln, re.I)] == [2130], term
        assert len(re.findall(term, whole)) == 1, term
    assert ref_lines[2129] == "| 2nd | 17th | Dwitiya / Vidiya | Moon |" and ref_lines[2128].startswith("| 1st | 16th | Pratipat / Pratipada")
    # "Pratipada" is on exactly ONE line (L2129) and "Tritiya" on two (L2131, Table 3's next row, and L3117, an audit row).
    assert [n for n, ln in enumerate(ref_lines, 1) if re.search(r"\bpratipada\b", ln, re.I)] == [2129]
    assert [n for n, ln in enumerate(ref_lines, 1) if re.search(r"\btritiya\b", ln, re.I)] == [2131, 3117]
    # "Yama" is on exactly TWO lines (L1670, the Bharani deity, and L1820, the Yama Ghantaka upagraha): never a festival, never a
    # brother or the Yamuna.
    yama = [(p.name, n, ln.strip().lower()) for p in sorted(_KNOWLEDGE.glob("*.md"))
            for n, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1) if re.search(r"\byama\b", ln, re.I)]
    assert [(a, b) for a, b, _c in yama] == [("vedic_reference.md", 1670), ("vedic_reference.md", 1820)]
    assert "bharani" in yama[0][2] and "ghantaka" in yama[1][2]
    assert not [x for x in yama if re.search(r"yamuna|brother|sister|tilak|dwitiya|festival|dooj", x[2])]
    # "Tika" is on 15 lines (matching.md 13, SOURCES.md 2), Hindi commentary on the matching text and its audit: never a mark on a
    # forehead.
    tika = [(p.name, n, ln.strip().lower()) for p in sorted(_KNOWLEDGE.glob("*.md"))
            for n, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1) if re.search(r"\btika\b", ln, re.I)]
    assert len(tika) == 15 and sorted({a for a, _b, _c in tika}) == ["SOURCES.md", "matching.md"]
    assert [a for a, _b, _c in tika].count("matching.md") == 13 and [a for a, _b, _c in tika].count("SOURCES.md") == 2
    assert not [x for x in tika if re.search(r"forehead|tilak|dooj|sister|brother|festival|dwitiya", x[2])]
    # "Kartika" is on exactly ONE line (L3111, three mentions in the Chaturmas row: a Raman marriage and house-building month list),
    # never for this day.
    assert len(re.findall(r"\bkartika\b", whole)) == 3 and len([ln for ln in whole.splitlines() if re.search(r"\bkartika\b", ln)]) == 1
    # Brother, sister, Bhratri and sibling words are natal-chart significations (the 3rd house, Bhratri Karaka, the divisional charts),
    # never a festival: none of those lines names a tithi, a festival or a rite. MEASURED 2026-12-23: 7 lines with "brother", 2 with
    # "sister", 1 with "Bhratri", 27 with "sibling".
    kin = {}
    for word in ("brothers?", "sisters?", "bhratri", "siblings?"):
        kin[word] = [(p.name, n, ln.strip().lower()) for p in sorted(_KNOWLEDGE.glob("*.md"))
                     for n, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1)
                     if re.search(rf"\b{word}\b", ln, re.I)]
        assert not [x for x in kin[word] if re.search(r"tithi|festival|dwitiya|dooj|tilak|puja|raksha", x[2])], word
    assert [len(kin[w]) for w in ("brothers?", "sisters?", "bhratri", "siblings?")] == [7, 2, 1, 27]
    assert "Bhratri Karaka" in ref_lines[897]
    # Table 3, the sunrise rule, the 12 degree definition, the paksha-first naming and the amanta naming.
    assert "| 1st | 16th | Pratipat / Pratipada / Padyami | Sun |" in ref and "| 2nd | 17th | Dwitiya / Vidiya | Moon |" in ref
    assert "Look at the sunrise to determine a Tithi." in ref and "a Tithi may span 2 civil days" in ref
    assert "paksha first, then tithi name" in ref and "tithis 1–15 are Shukla and\n16–30 Krishna" in ref
    assert "A tithi can exceed 24 hours" in ref and "changes by exactly 12°" in ref
    assert "AMANTA and SUKLANTA" in ref and "In\n> AMANTA, new months starts just after AMAVASYA" in ref
    # "Purnimanta" is in the corpus only in an editorial heading (L2406), an audit row (L2955) and the #2133 derived addendum (L3568+,
    # not a quoted source), never in a quoted source.
    assert len(re.findall(r"\bpurnimanta\b", whole)) == 3 and "**Purnimanta vs amanta is a real, sourced fork**" in ref
    # Controls: the scan does find terms that ARE there.
    assert any("tithi" in t for t in texts) and any("amanta" in t for t in texts) and any("pratipada" in t for t in texts)
    assert re.search(r"\bpitru dosh\b", whole) and re.search(r"\bpitris\b", whole) and re.search(r"\bsuklanta\b", whole)
    assert re.search(r"\byama\b", whole) and re.search(r"\bsiblings?\b", whole) and re.search(r"\bdwitiya\b", whole)


def test_bd_the_dwitiya_starts_when_the_govardhan_pratipada_ends_and_the_pages_words_agree(client):
    """The Pratipada the Govardhan page describes ends at the instant the Dwitiya here begins. The instant is DERIVED by bisection
    (no shared helper module), and both pages' own words are read from their templates, so a page that moved its wording off its own
    numbers turns this red."""
    sat, sun = _sat(), _sun_day()
    start, end = _bd_bounds()
    gv_end = _gv_end()
    assert abs((gv_end - start).total_seconds()) <= 2
    assert gv_end.date() == sat and timedelta(0) < gv_end - _sun(sat)[1] <= timedelta(minutes=30) and gv_end < _at(sun, 0)
    # The Govardhan page's own words for that end ("ending on Saturday evening, just after Saturday's sunset") are the words this
    # page uses for this start ("beginning on Saturday evening, just after Saturday's sunset"): read from both templates.
    gv_text = _html.unescape(_squash(_nocomment(_source_of("govardhan-puja-2027"))))
    assert f"ending {_end_words(gv_end)}," in gv_text and _end_words(gv_end) == _start_words(start)
    own = _visible_template_text()  # this page's own words, read from its template (W1 is only the contract's copy)
    assert f"reads the Dwitiya as beginning {_start_words(start)}," in own and f"and ending {_end_words(end)}," in own
    assert f"so it lasts {_duration_words(start, end)}." in own
    assert f"reads the Dwitiya as beginning {_start_words(start)}," in W1 and f"and ending {_end_words(end)}," in W1
    assert _start_words(gv_end) == _start_words(start) == "on Saturday evening, just after Saturday’s sunset"
    # The Govardhan page already agrees with this one on the sunrise tithis ("at Saturday's sunrise it is Pratipada") and this page
    # says the same of the Pratipada, and the Dwitiya at Sunday's: the cross-page agreement is data. This page names neither
    # Govardhan Puja nor Diwali.
    assert "at Saturday’s sunrise it is Shukla Pratipada" in gv_text
    assert "Shukla Pratipada, the 1st, and at Sunday’s sunrise it is Shukla Dwitiya, the 2nd" in own
    assert "Govardhan" not in own and "Diwali" not in own and own.count("Pratipada") == 1
    assert W1.count("Saturday") == 2 and W1.count("Sunday") == 2
    # Controls: an instant moved by a minute still agrees; one moved by an hour does not, so the 2 s bound is not vacuous.
    assert abs(((gv_end + timedelta(minutes=1)) - start).total_seconds()) > 2
    assert abs(((start + timedelta(hours=1)) - gv_end).total_seconds()) > 2
