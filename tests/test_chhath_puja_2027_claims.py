"""#2048 (slice 34): /learn/chhath-puja-2027/ states ONE date for Chhath Puja 2027, Thursday 4 November 2027 (Drik Panchang, New Delhi;
the registry's `chhath-puja` row, "Kartika Shukla Shashthi"), says that this site's own sunrise rule for New Delhi gives the SAME
day, how the sunrise rule is applied (Panchami at Wednesday's sunrise, Shashthi at Thursday's, exactly one sunrise inside the
Shashthi), the window of the Shashthi in WORDS only, the month name Drik prints for the day (Kartika, the same in both reckonings),
and nothing else.

THIS FILE IS THE SPEC the page template (templates/learn/chhath-puja-2027.html) and hero (static/learn/chhath-puja-2027/hero.svg)
are written to. They did not exist when this file landed, so every test that renders the page or reads the template or the hero is
RED until the frontend dispatch writes them; every other test is green from the start. The PAGE CONTRACT block below is what the
frontend engineer implements; the sentence constants further down are the text to copy, character for character.

THE FINDING (#2048), recorded, never printed as a claim: in 2027 the registry's day and this site's sunrise rule AGREE. Shukla
Panchami (0-based `chart._tithi_at` index 4) is running at Wednesday's New Delhi sunrise and Shukla Shashthi (index 5) at
Thursday's, with exactly ONE sunrise inside the Shashthi. MEASURED 2026-12-23 (chart._tithi_at, chart._sunrise_sunset at New
Delhi 28.6139 N 77.2090 E, bisected to 1 s): the Shashthi runs Wednesday 2027-11-03 19:32:16 IST to Thursday 2027-11-04 21:38:28
IST (26 h 06 m 12 s), so it BEGINS ON WEDNESDAY AND ENDS ON THURSDAY. The start is 1 h 57 m 10 s after Wednesday's sunset
17:35:06 (before midnight) and the end is 4 h 04 m 05 s after Thursday's sunset 17:34:23 (before midnight): so the page says
"after Wednesday's sunset" and "after Thursday's sunset" and NEVER "just after", "shortly after" or "evening" (the start is nearly
two hours past sunset). The duration is "more than 24 hours", 2 h 06 m 12 s over the bound; the page NEVER says "more than 26
hours" (only 6 m 12 s over it). Thursday's sunrise is 06:34:44; Wednesday's is 06:34:00. Kolkata, Mumbai and Guwahati give the same
Wednesday 4 / Thursday 5 / Friday 6, and exactly one of their sunrises (Thursday's) is inside the Shashthi; none differs from New
Delhi.

THE 2026 / 2028 DATA (pinned, never printed; the page is 2027-only and says "every year" nowhere): the sunrise rule's day equals
the registry's day in all three years: 2026-11-15 (Sunday), 2027-11-04 (Thursday), 2028-10-23 (Monday): the Shashthi (index 5) is
running at that day's New Delhi sunrise and on no other sunrise within three days either side (no kshaya). The Shashthi is also
running at that day's SUNSET (index 5): kept as DATA only, never printed, because "Shashthi is running at sunrise and at sunset"
would read as a second placement rule.

Drik Panchang, New Delhi (geoname-id 1261481), fetched 2026-12-23 (ALL HTTP 200): the monthly calendar pages for November 2026,
November 2027 and October 2028 print "Chhath Puja" on Sunday 15 November 2026, Thursday 4 November 2027 and Monday 23 October
2028, each "Kartika, Shukla Shashthi"; the day pages for 3, 4 and 5 November 2027 print "Tithi Panchami upto 07:31 PM" (sunrise
06:34, sunset 05:35 PM), "Tithi Shashthi upto 09:37 PM" (sunrise 06:35, sunset 05:34 PM) and "Saptami upto 12:09 AM" (sunrise
06:36, sunset 05:33 PM), Chandramasa "Kartika - Purnimanta, Kartika - Amanta" on each; the festival's own page
(festivals/chhath-puja/chhath-puja-date-time.html?year=2027&geoname-id=1261481, HTTP 200, titled "2027 Chhath Puja | Surya Shashti
date and time") prints "Chhath Puja on Thursday, November 4, 2027", "Shashthi Tithi Begins - 07:31 PM on Nov 03, 2027" and
"Ends - 09:37 PM on Nov 04, 2027", with story and rite prose. ALL of that is DATA here and NONE of it is printed: the page claims no
rule for Drik, no clock time, and does not cite the festival page. The site's instants are LATER than Drik's printed minutes by 1
m 16 s (the start, against 07:31 PM) and 1 m 28 s (the end, against 09:37 PM); Saptami's end is 0 m 42 s after Drik's 12:09 AM.
Drik's other names (Surya Shashti, Dala Chhath, Chhathi, Chhath Parv) and the different festivals it lists nearby (Skanda Sashti
on 4 November 2027; Yamuna Chhath, a Chaitra festival, on the same month pages) are said NOWHERE on the page or in the entry.

Corpus (src/astro_ai/knowledge/*.md, 11 files; data/ was ABSENT on the runner, so every absence is against these 11 only and
scripts/corpus_search.py --absent proves nothing here): Panchami is on L2133 and Shashti on L2134 of vedic_reference.md ("| 5th |
20th | Panchami | Jupiter |", "| 6th | 21st | Shashti | Venus |": the corpus spells it "Shashti", the repo, Drik and Raman "Shashthi";
the lords are never printed); a tithi is a 12 degree change L2108-2112; the 30 tithis L2114-2121; paksha-first naming L2146-2148;
the sunrise rule and "a Tithi may span 2 civil days" L2379-2384; a tithi can exceed 24 hours L2388; amanta and suklanta
L2406-2418. Word-bounded zero hits in knowledge/*.md: Chhath, Chhathi, arghya, usha, sandhya, nahay, kharna, nirjala, thekua, soop,
sugarcane, Skanda, Yamuna, Bihar, Jharkhand, Terai, Kartik. Surya is on 9 lines (10 hits), all the Sun as a graha or Surya Namaskar,
none about a festival. "Shashthi" is on 3 lines of the audit tables (L2982, L3016, L3088: Raman "highly auspicious" for education
against Rao's omission, CONTESTED), so the page NEVER calls the Shashthi auspicious or inauspicious. "Kartika" is on ONE line
(L3111). The page is therefore Drik-attributed for the date and the month and this site's own computation for the rest.

NO derived sentence: the Govardhan page's "carries the same month name under both counts" sentence is OMITTED here ([UNSOURCED-
derived] there; #2133); the audit comment carries no [UNSOURCED-derived] tag and instead an "UNSOURCED, 0 hits" line.

======================================================================================================================================
PAGE CONTRACT (what the frontend engineer writes; every line below is asserted by a test in this file)
======================================================================================================================================
Template header, first line:                  {# lastmod: 2026-12-24 #}      (a date on or after 2026-12-24)
  The header is the UTC date of the frontend commit: run `uv run python scripts/sync_learn_lastmod.py` after writing the body.
  scripts/verify_learn_lastmod.py requires it to be at least the UTC date of the newest body-changing commit, so a commit made
  after midnight UTC on 2026-12-24 carries the LATER date; this file's check is the lower bound `>= 2026-12-24`, never a literal.
Then `{% extends "learn_article_base.html" %}` and `{% block article_body %}`, an AUDIT COMMENT (a Jinja `{# ... #}`, never
rendered), the three callouts and the three H2s, as in templates/learn/bhai-dooj-2027.html, whose structure this page copies.
Every paragraph is ONE physical line `<p>...</p>`; typographic apostrophes are written `&rsquo;` (the rendered text has ’).
Callout 1 (class "callout callout-insight", label "In short"):
  <p>Drik Panchang (New Delhi) lists Chhath Puja on <strong>Thursday, 4 November 2027</strong>, in Kartika, Shukla Shashthi.</p>
  <p>This site&rsquo;s own sunrise rule, applied for New Delhi, gives the same day.</p>
Callout 2 (class "callout callout-tip", label "Sunrise in YOUR city"), verbatim as the Bhai Dooj page:
  <p>A tithi starts and ends at a clock time, and sunrise moves a little from city to city. <a href="/panchang">Open the Panchang</a>
  and use its <em>Change city</em> box to see sunrise and sunset for your city and any date you choose.</p>
<h2>The date, and where it comes from</h2>
  <p>This site&rsquo;s <a href="/festivals">festivals page</a> lists the same day as Chhath Puja, as Drik Panchang does.</p>
<h2>How the day is reckoned</h2>
  <p>Shashthi is the sixth tithi of the waxing, Shukla, fortnight. In the reference works this site draws on, which number the 30
  tithis of a lunar month from the waxing fortnight, it is the 6th. A tithi is a period in which the difference between the
  longitudes of the Moon and the Sun changes by exactly 12 degrees.</p>
  <p>A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days. By that rule, in New Delhi
  the tithi at Wednesday&rsquo;s sunrise is Shukla Panchami, the 5th, and at Thursday&rsquo;s sunrise it is Shukla Shashthi, the
  6th. So by the sunrise rule, Thursday is the day assigned to the Shashthi in New Delhi.</p>
  <p>This site&rsquo;s ephemeris reads the Shashthi as beginning on Wednesday, after Wednesday&rsquo;s sunset, and ending on
  Thursday, after Thursday&rsquo;s sunset, so it lasts more than 24 hours. These times are computed here, not taken from Drik
  Panchang. The Shashthi begins on Wednesday and ends on Thursday, so Thursday&rsquo;s is the only sunrise inside it.</p>
<h2>The month of this day</h2>
  <p>A lunar month can be reckoned in two ways. In the amanta reckoning a month begins just after the New Moon; in the other, which
  the reference works this site draws on call suklanta and Drik Panchang calls purnimanta, a month ends with the Shukla fortnight, at
  the Full Moon. Drik Panchang names the month of this day Kartika in both the purnimanta and the amanta reckoning. These are Drik
  Panchang&rsquo;s names.</p>
  <p>This page reads New Delhi only; for another city, use the <a href="/panchang">Panchang</a>.</p>
Callout 3 (class "callout callout-classic", label "What this page does not give"):
  <p>It does not explain what the festival is, what is done on it, or how it relates to the days around it. It does not say which
  hours of any day suit any rite. This site has no sourced statement of any of these, and a time that differs by city is better read
  from a local panchang than from a general page. The Thursday date is Drik Panchang&rsquo;s for New Delhi. The sunrise-rule placement
  on Thursday, and the start and end of the Shashthi, are this site&rsquo;s own computation, and the page carries 2027 only. For the
  other dates this site tracks, see the <a href="/festivals">festivals page</a>.</p>
The word "classical" is NOWHERE on the page, the template or the registry entry, and nor is the #2133 sentence "The waxing fortnight
carries the same month name under both counts ..." (pinned absent). Plural verbs ("works ... call", "which number") are required: the
passages come from two works. The only "just after" on the page is M1B's "just after the New Moon"; there is none about a sunset.
The ten paragraphs are exactly PARAS below. Links in <article>: /festivals twice, /panchang twice, no /learn link, no external
link, no |safe. Digits: 4, 2027, 30 ("30 tithis"), 12 ("12 degrees"), 24 ("more than 24 hours"), 5 and 6 (the 5th, the 6th); no
clock time. Weekdays: Wednesday and Thursday ONLY (never Friday, never Saptami).

AUDIT COMMENT REQUIRED STRINGS (the comment is a Jinja `{# ... #}` that must not contain `#}` before its end). After whitespace is
collapsed to single spaces, the template source must contain ALL of:
  1. `geoname-id 1261481`, `HTTP 200` and the fetch date `2026-12-23`;
  2. the three monthly calendar URLs, each written in full (a line break after `geoname-id=` is fine, as in 4):
     `hinducalendar.html?year=2026&geoname-id=1261481&month=11`, `hinducalendar.html?year=2027&geoname-id=1261481&month=11` and
     `hinducalendar.html?year=2028&geoname-id=1261481&month=10`;
  3. the three day-page URLs, each written in full: `day-panchang.html?geoname-id=1261481&date=03/11/2027`,
     `day-panchang.html?geoname-id=1261481&date=04/11/2027` and `day-panchang.html?geoname-id=1261481&date=05/11/2027`;
  4. the festival page's own record: `chhath-puja-date-time.html?year=2027&geoname-id=1261481 returned HTTP 200` (a line break after
     `geoname-id=` is fine: the test collapses whitespace and allows one optional space after the `=`);
  5. `4 November 2027` and `Kartika, Shukla Shashthi`, the measured instants `19:32:16` and `21:38:28`, and the data-only Drik times
     `07:31 PM` and `09:37 PM`;
  6. the sentence `UNSOURCED, 0 hits in knowledge/*.md (11 files, word-bounded): ` followed by a list up to the next period that
     names Chhath, Chhathi, arghya, nahay, kharna, nirjala, thekua, Skanda and Kartik
     (for example `... word-bounded): Chhath, Chhathi, arghya, nahay, kharna, nirjala, thekua, Skanda and Kartik.`);
  7. the corpus line numbers `L2108-2112`, `L2114-2121`, `L2129-2134` (or any range holding L2133 and L2134 as the Panchami and
     Shashti rows; the literal `L2129-2134` is what the test reads), `L2146-2148`, `L2379-2388` and `L2406-2418`; and the words
     `data/ ABSENT`;
  8. the word `FORBIDDEN`, and after it, each of: Surya, Chhathi, arghya, nahay, kharna, nirjala, Skanda Sashti, Yamuna Chhath,
     Surya Shashti, Chhath Parv, Dala Chhath, Chhath Devi, Bihar, Jharkhand, Diwali, Bhai Dooj, Friday, Saptami, evening, kshaya,
     2026, 2028 and classical;
  9. NO `[UNSOURCED-derived]` tag anywhere (no derived sentence exists).
None of those strings may reach the rendered page (`geoname-id`, `HTTP`, `FORBIDDEN`, `UNSOURCED` are asserted absent from it).

HERO (static/learn/chhath-puja-2027/hero.svg), copy of the Bhai Dooj hero with new ids and bar: header comment containing "states no
date, time or verdict"; `<svg ... viewBox="0 0 320 320" role="img" aria-labelledby="title-ch27 desc-ch27" ...>`; `<title
id="title-ch27">Chhath Puja 2027</title>`; `<desc id="desc-ch27">`; a `<rect ... fill="#FAF6EF"/>` background; ONE
`<g fill="none" stroke="#C8A44D" stroke-width="4" stroke-linecap="round">` holding three `<path d="M70 70L70 250"/>`,
`M170 70L170 250`, `M270 70L270 250` (the Wednesday, Thursday and Friday sunrises, one day = 100 px, no text on them); ONE
`<rect x="124" y="150" width="109" height="20" rx="10" ry="10" fill="#140F1C"/>` lying across ONLY the middle tick, TO SCALE: it
begins 12.97 h after the first tick (x about 124.0) and ends 39.07 h after it (x about 232.7), at 100 px per 24.0123 h
(Wednesday's sunrise to Thursday's), tolerance 3 px; no text, circle, ellipse or image; colours only #C8A44D, #140F1C, #FAF6EF.
"""
from __future__ import annotations

import html as _html
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

SLUG = "chhath-puja-2027"
REG = "chhath-puja"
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
_PANCHAMI, _SHASHTHI, _SAPTAMI = 4, 5, 6  # 0-based `chart._tithi_at` index; the names are asserted below
# `chart._TITHI_NAMES[5]` is "Shashti", the spelling of Table 3 (vedic_reference.md L2134); the page, the registry, Drik and Raman say
# "Shashthi". The page's spelling is the repo's; the chart's is mapped to it explicitly, never by accident.
_PAGE_SPELLING = {"Shashti": "Shashthi"}

# ======================================================================================================================
# THE TEMPLATE CONTRACT. The page's sentences, verbatim (typographic apostrophes, as the page renders them; inline tags <strong>,
# <em>, <a> removed). Each sentence is printed exactly once; PARAS shows how they group into the ten paragraphs.
# ======================================================================================================================
LABELS = ("In short", "Sunrise in YOUR city", "What this page does not give")
HEADINGS = ["The date, and where it comes from", "How the day is reckoned", "The month of this day"]
CI1 = "Drik Panchang (New Delhi) lists Chhath Puja on Thursday, 4 November 2027, in Kartika, Shukla Shashthi."
CI2 = "This site’s own sunrise rule, applied for New Delhi, gives the same day."
TIP = ("A tithi starts and ends at a clock time, and sunrise moves a little from city to city. Open the Panchang and use "
       "its Change city box to see sunrise and sunset for your city and any date you choose.")
D2 = "This site’s festivals page lists the same day as Chhath Puja, as Drik Panchang does."
R1 = "Shashthi is the sixth tithi of the waxing, Shukla, fortnight."
R1B = ("In the reference works this site draws on, which number the 30 tithis of a lunar month from the waxing fortnight, it is "
       "the 6th.")
R1C = ("A tithi is a period in which the difference between the longitudes of the Moon and the Sun changes by exactly 12 "
       "degrees.")
R2 = "A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days."
R2B = ("By that rule, in New Delhi the tithi at Wednesday’s sunrise is Shukla Panchami, the 5th, and at Thursday’s sunrise it is "
       "Shukla Shashthi, the 6th.")
R2C = "So by the sunrise rule, Thursday is the day assigned to the Shashthi in New Delhi."
W1 = ("This site’s ephemeris reads the Shashthi as beginning on Wednesday, after Wednesday’s sunset, and ending on Thursday, after "
      "Thursday’s sunset, so it lasts more than 24 hours.")
W1B = "These times are computed here, not taken from Drik Panchang."
T1 = "The Shashthi begins on Wednesday and ends on Thursday, so Thursday’s is the only sunrise inside it."
M1 = "A lunar month can be reckoned in two ways."
M1B = ("In the amanta reckoning a month begins just after the New Moon; in the other, which the reference works this site draws "
       "on call suklanta and Drik Panchang calls purnimanta, a month ends with the Shukla fortnight, at the Full Moon.")
M1C = "Drik Panchang names the month of this day Kartika in both the purnimanta and the amanta reckoning."
M1D = "These are Drik Panchang’s names."
# The #2133 sentence the Govardhan page carries: OMITTED here, pinned absent, and tripped by the check that pins it.
DERIVED = ("The waxing fortnight carries the same month name under both counts, so Kartika Shukla Shashthi is the same tithi "
           "under either.")
N1 = "This page reads New Delhi only; for another city, use the Panchang."
C1 = "It does not explain what the festival is, what is done on it, or how it relates to the days around it."
C2 = "It does not say which hours of any day suit any rite."
C3 = ("This site has no sourced statement of any of these, and a time that differs by city is better read from a local "
      "panchang than from a general page.")
C4 = "The Thursday date is Drik Panchang’s for New Delhi."
C5 = ("The sunrise-rule placement on Thursday, and the start and end of the Shashthi, are this site’s own computation, and "
      "the page carries 2027 only.")
C6 = "For the other dates this site tracks, see the festivals page."
CLOSE = " ".join((C1, C2, C3, C4, C5, C6))
# The paragraphs of the <article>, in order: nothing else is a <p>. Each is the WHOLE text of its own paragraph.
PARAS = [CI1, CI2, TIP, D2, " ".join((R1, R1B, R1C)), " ".join((R2, R2B, R2C)), " ".join((W1, W1B, T1)),
         " ".join((M1, M1B, M1C, M1D)), N1, CLOSE]
SENTENCES = (CI1, CI2, D2, R1, R1B, R1C, R2, R2B, R2C, W1, W1B, T1, M1, M1B, M1C, M1D, N1, C1, C2, C3, C4, C5, C6)
_PIECES = SENTENCES + (TIP,) + LABELS + tuple(HEADINGS)
# The raw template line the date gate reads (comments removed): the ONE dated line, on its own physical line.
DATE_LINE = ('<p>Drik Panchang (New Delhi) lists Chhath Puja on <strong>Thursday, 4 November 2027</strong>, in Kartika, '
             'Shukla Shashthi.</p>')
# The registry entry's FAQ answers are these sentences with straight apostrophes.
FAQ_Q = ("When is Chhath Puja in 2027?", "Why is Chhath Puja 2027 on a Thursday?", "What does this page not give?")
# The rest of the contract, as structure (asserted below): three callouts (In short, Sunrise in YOUR city, What this page does not
# give; classes callout callout-insight / callout-tip / callout-classic), the three H2s above in that order, the paragraph list
# PARAS, links /festivals twice (D2, C6) and /panchang twice (TIP, N1), no external link, no |safe, no /learn link in the body.
# Hero contract (asserted below): three gold vertical ticks (the Wednesday, Thursday and Friday sunrises), one short dark rounded bar
# lying across ONLY the middle one, to scale (it begins 12.97 h after the first tick and ends 39.07 h after it); ids title-ch27 /
# desc-ch27; "Chhath Puja 2027" in the title.

_MONTHS = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b")
_WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

# The ban list, class by class. Adapted from the Bhai Dooj page's and the auditor's list for this slice (/tmp/ch_audit.md), never
# loosened except where this page PRINTS the word (the festival's own name "Chhath Puja", "Shashthi", "Panchami", "Kartika", the
# weekdays Wednesday and Thursday, the date 4 November, the ordinals 5th and 6th, "sixth" in "the sixth tithi", "just after the New
# Moon" and "more than 24 hours"), each with survivor controls. Words the page does not print stay banned, including "classical".
CH_CLASSES = {
    # rites, worship, giving, fasting, bathing: "rite" is printed in "suit any rite" (page and FAQ 3) and "window for any rite" (the
    # entry's summary) only; "puja" is printed only in the festival's own name
    "ritual": (
        r"(?<!suit any )(?<!window for any )\brites?\b|\britual|(?<!chhath )\bpuja\b|\bpooja|\bpujan|\bvrat\b|\bvrata\b|\bvrati\b"
        r"|\bvratin|\bfast(?:s|ed|ing)?\b|\bworship|\bprayer|\bpray\b|\bmantra|\bceremon|\bsnan|\bdaan|\bdan\b|\bcharity|\bdonat"
        r"|\bgift|\boffer|\bbath|\baarti|\bbhog|\bprasad|\bkatha|\bvow|\binvok|\bdevotee|\bdevotion|\bsacred|\bholy|\bhoma|\bhavan"
        r"|\bkeeps? a\b|\bpilgrim|\bpuran|\bhonou?r|\bcelebrat|\bobserv|\bperform|\bkept\b|\bkeep\b|\bpenance|\bausterit|\bpurif",
        ("the rite", "rites", "a rite is kept", "ritual", "puja", "Pooja", "Surya puja", "pujan", "vrat", "vrata", "a vrati", "a fast",
         "fasting", "worship", "a prayer", "a mantra", "a ceremony", "snan", "daan", "charity", "a donation", "an offering", "a bath",
         "aarti", "prasad", "the katha", "a vow", "invoked", "devotees", "a sacred", "a holy", "celebrated", "observed",
         "performed", "is kept", "to keep", "a penance", "austerity", "purified"),
    ),
    # food, the household and what the vessel holds: the offering's contents are Chhath's customs, none sourced
    "household_food": (
        r"\boil\b|\bmassage|\bflowers?\b|\bgrass\b|\bcourtyard|\bdecorat|\bgarland|\bearth\b|\bclay\b|\bsesame|\bcoconut|\bwash"
        r"|\bscrub|\bbathing|\bpre-?dawn|\bbefore (?:dawn|sunrise|daybreak)|\bdaybreak|\bbrahma|\bhaircut|\bfood\b|\bmeals?\b|\bfeed"
        r"|\bfeast|\bscent|\bperfume|\bclean|\bhouse\b|\bhome\b|\bhousehold|\bthreshold|\bdoorway|\bkitchen|\bsweets?\b|\bgrains?\b"
        r"|\brice\b|\bmilk\b|\bghee\b|\bvermilion|\bplate\b|\bthali\b|\bstove|\bsalt\b|\bonion|\bturmeric|\bsugar\s?cane|\bsoop\b"
        r"|\bthekua|\bfruits?\b|\bwater\b|\bbasket|\bbamboo|\bjaggery|\bwheat|\bflour\b|\bladoo|\bbanana|\bcoal\b|\bcharcoal"
        r"|\bmango|\bwood\b",
        ("oil", "massage", "flowers", "grass", "the courtyard", "decorated", "garlanded", "earth", "clay", "sesame", "coconut", "wash",
         "scrub", "bathing", "pre-dawn", "before dawn", "before sunrise", "Brahma muhurta", "a haircut", "light food", "the meal",
         "feeding", "a feast", "perfume", "clean the house", "the household", "the kitchen", "sweets", "rice", "milk", "a mud stove",
         "no salt", "onion", "turmeric", "sugarcane", "a bamboo soop", "thekua", "fruit", "a basket of fruits", "jaggery", "wheat flour",
         "ladoo", "mango wood"),
    ),
    # THIS festival's customs and deity (all 0 hits against this day in knowledge/*.md): the god of the festival and his sister, the
    # four-day sequence, the fast, the offering to the Sun, the river, and who may keep it. "Sun" is printed once, in "the Moon and
    # the Sun" (the 12 degree sentence), and "Moon" only there, in "New Moon" and in "Full Moon".
    "chhath_customs_deity": (
        r"\bsurya\b|\bvrati\b|\bvrat\b|\bchhathi|\bmaiya|\bmaa\b|\barghya|\barghy|\busha\b|\bushas\b|\bsandhya|\bnahay|\bnahai|\bkhay\b|\bkharna|\bkharn"
        r"|\bnirjala|\bnirjal|\bthirty-six|\b36\s+hours?|\bsoop\b|\bthekua|\bsugarcane|\bcoconut|\bturmeric|\bprasad|\bmud\b"
        r"|\bchulha|\bhardest|\bsetting\b|\brising\b|\briver|\bpond\b|\bghat\b|\bghats\b|\bmilk\b|\bchildren|\bchild\b|\bprotector"
        r"|\bprotect|\bpriest|\bidol|\blay\b|\blaity|\bfruit|\bbamboo|\bsisters?\b|\bsun god|\bmother|\bdevasena|\bkartikeya"
        r"|\bmurugan|\bsubrahmanya|\bwaist|\bknee|\bstanding in|(?<!the Moon and the )\bsun\b"
        r"|(?<!New )(?<!Full )(?<!of the )\bmoon\b",
        ("Surya", "Surya Dev", "Chhathi Maiya", "Chhathi", "arghya", "usha arghya", "sandhya arghya", "nahay-khay", "kharna",
         "nirjala", "thirty-six hours", "36 hours", "a bamboo soop", "thekua", "sugarcane", "coconut", "turmeric", "prasad", "a mud stove",
         "the hardest vrat", "a vrati", "the setting Sun", "the rising Sun", "the Sun god", "the Sun", "by a river", "a pond", "milk",
         "protector of children", "a priest", "an idol", "a lay observance", "his sister", "the Moon", "a mother", "standing in water"),
    ),
    # the story the festival's own page tells (Drik's festival page, DATA only): none of it sourced
    "festival_story": (
        r"\bsukanya|\bnaga\b|\bkanya|\bdraupadi|\bdhaumya|\bsage\b|\bkatha|\bpriyavrat|\bchyavan|\blegend|\btale\b|\bmyth|\bepic"
        r"|\bmahabharat|\bramayan|\bpandava|\bsita\b|\bkarna\b|\bking\b|\bqueen|\bstor(?:y|ies)\b|\bnarrat|\brecit|\bfolklore",
        ("Sukanya", "Naga Kanya", "Kanya", "Draupadi", "Dhaumya", "a sage", "the katha", "Priyavrat", "Chyavan", "the legend", "a tale",
         "a myth", "an epic", "the Mahabharata", "the Ramayana", "the Pandavas", "Sita", "Karna", "a king", "the queen", "the story",
         "narrated", "recited", "folklore"),
    ),
    # cities, regions, states, countries: this page reads New Delhi only
    "regions": (
        r"\bbihar|\bjharkhand|\beastern up\b|\bwestern up\b|\buttar pradesh|\bpurvanchal|\bterai|\bnepal|\bmithila|\bbhojpur|\bmagadh"
        r"|\bpatna|(?<!New )\bdelhi\b|\bmumbai|\bbombay|\bkolkata|\bcalcutta|\bguwahati|\bchennai|\bbengaluru|\bbangalore"
        r"|\bhyderabad|\bpune\b|\bjaipur|\blondon|\bnew york|\babroad|\bdiaspora|\bkerala|\bbengal|\bodisha|\bgujarat|\bmaharashtra"
        r"|\bpunjab|\bharyana|\brajasthan|\bnorth|\beast(?:ern)?\b|\bwest(?:ern)?\b|\bsouth|\bindia\b|\bregions?\b"
        r"|\b(?:every|each|all|other|these|some|many) states?\b|\bsmarta|\bvaishnava|\bhindu|\bsects?\b|\bcommunit|\bschools?\b"
        r"|\bmauritius|\bnepali",
        ("Bihar", "Jharkhand", "eastern UP", "eastern Uttar Pradesh", "Uttar Pradesh", "Purvanchal", "the Nepal Terai", "Terai", "Nepal",
         "Mithila", "Bhojpur", "Magadh", "Patna", "Delhi", "Mumbai", "Kolkata", "Guwahati", "Chennai", "Bengaluru", "London", "abroad",
         "the diaspora", "Kerala", "Bengal", "Gujarat", "Maharashtra", "Punjab", "north India", "eastern India", "western India",
         "southern India", "India", "a region", "every state", "Smarta", "Vaishnava", "Hindu", "a sect", "communities", "a school",
         "Mauritius"),
    ),
    # every other part of the day and the sunset-as-rule wording the registry row used to carry ("sunset, Shashthi prevailing"):
    # the window is in words only, "after Wednesday's sunset" and "after Thursday's sunset", never a rule
    "window_words": (
        r"\bpradosh|\bpradosha|\bmuhurt|\bmuhurat|\bevening|\bdusk|\btwilight|\bafternoon|\bsandhya|\bsayankala|\bpratahkala"
        r"|\bmadhyahn|\baparahn|\bnoon\b|\bforenoon|\bmidday|\bmorning|\bdawn|\bprevailing|\bprevails?\b|\bafter dark|\bnights?\b"
        r"|\bovernight|\btonight|\bvigil|\bnishita|\bmidnight|\bwindow(?! for any rite)|\bday three\b|\bthird day\b|\bday 3\b"
        r"|\bday-three|\bsunset (?:rule|window|time|prevail)|\bat sunset\b|\bby sunset\b|\bafter sunset\b|\bbefore sunset\b"
        r"|\bboth sunrise|\brunning at (?!sunrise)|\bsunset tithi|\bjust after\b(?! the New Moon)|\bshortly|\bsoon after"
        r"|\bimmediately|\bsangava|\bchoghadiya|\bhora\b|\babhijit|\blagna|\bsthir|\bhours of the day|\bsunset arghya",
        ("pradosh", "pradosha", "a muhurat", "muhurta", "in the evening", "Wednesday evening", "at dusk", "twilight", "the afternoon",
         "sandhya", "Sayankala", "Pratahkala", "madhyahna", "aparahna", "at noon", "forenoon", "midday", "the morning", "at dawn",
         "prevailing", "Shashthi prevailing", "sunset, Shashthi prevailing", "after dark", "the night", "tonight", "overnight",
         "a vigil", "Nishita", "midnight", "a window of time", "day three", "the third day", "sunset rule", "the sunset window",
         "at sunset", "by sunset", "after sunset", "before sunset", "running at both sunrise and sunset", "both sunrise and sunset",
         "the sunset tithi", "just after Wednesday’s sunset", "just after Thursday’s sunset", "shortly after sunset", "soon after",
         "immediately after", "Choghadiya", "Abhijit", "lagna", "sthir lagna"),
    ),
    # the clock; digits for any hour; the one "24 hours" the page prints (only as "more than 24 hours"), the tip's "clock time" and
    # the one "second" in "the second tithi" is NOT printed here (the sixth tithi is)
    "clock": (
        r"\b\d{1,2}[:.]\d{2}\b|\b\d{1,2}\s?(?:am|pm)\b|\b\d+\s*(?:minutes?|seconds?)\b|\b(?!24\b)\d+\s+hours?\b"
        r"|(?<!more than )\b24\s+hours?\b"
        r"|\b(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|several|few|many|half)"
        r"\s+(?:an\s+)?hours?\b|\ban hour\b|\bclock (?!time)|\bminutes?\b|\bseconds?\b(?! tithi)|\bmoment|\bhrs?\b|\bist\b|\bo'clock"
        r"|\bo’clock|\bhalf past\b|\bquarter\b|\ba little (?:under|over)\b|\babout\b|\bapproximately\b|\bnearly\b|\balmost\b"
        r"|\bearly evening\b|\bshortly\b|\baround (?:\d|sun)|\broughly\b|\btwenty-(?:three|four|five|six|seven)\b"
        r"|\blate afternoon\b|\blate evening\b|\bjust (?:under|over)\b|\bexactly 2[4-9]\b",
        ("at 19:32", "ends at 21.38", "at 7 pm", "9 am", "30 minutes", "5 seconds", "2 hours", "an hour", "three hours",
         "twenty hours", "half an hour", "a clock hour", "for a minute", "26 hours", "more than 26 hours", "24 hours",
         "exactly 24 hours", "over 24 hours", "a few minutes", "IST", "o'clock", "half past ten", "a quarter past", "a moment",
         "5 hrs", "about two hours", "a little under 26 hours", "about 26 hours", "nearly 26 hours", "almost a day",
         "early evening", "shortly after sunset", "twenty-six hours", "around sunset", "late afternoon", "a second", "two seconds",
         "late evening", "just over 26 hours"),
    ),
    # verdicts, prescriptions and what to do or avoid; Shashthi is never called auspicious (Raman L2982 against Rao L3016: CONTESTED)
    "verdicts": (
        r"\bauspicious|\binauspicious|\bshubh(?!\s*bhagya)|\bbest time|\bgood time|\blucky|\bunlucky|\bfavou?rable|\bmust\b"
        r"|\bshould\b|\bavoid|\bforbidden|\btaboo|\brecommend|\bprefer|\bcustom|\btradition|\bpopular|\bbelieved|\bsaid to\b"
        r"|\bmarriage|\bwedding|\bgriha|\bvehicle|\bproperty|\bnew ventures?|\bideal|\bblessed|\bblessing|\bimportant|\bsignifican"
        r"|\bspecial\b|\bbest\b|\bthe day belongs|\bmany keep|\bwidely|\bcommonly|\bstrict|\brikta|\blesson|\bmiracle|\bhardest"
        r"|\bholiest|\bgreat(?:est)?\b|\bmajor\b|\bsustenance|\bgratitude|\bprosperity|\bpurity|\bpure\b|\bbond\b|\bbonds\b"
        r"|\blove\b|\baffection|\beducation|\bcommenc",
        ("auspicious", "inauspicious", "highly auspicious", "shubh", "the best time", "a good time", "lucky", "unlucky",
         "favourable", "must", "should", "avoid", "forbidden", "taboo", "recommended", "preferred", "by custom", "tradition",
         "popular", "believed", "is said to", "marriage", "a wedding", "griha pravesh", "a vehicle", "property", "new ventures",
         "ideal", "blessed", "blessings", "important", "significance", "a special day", "the best", "many keep", "widely",
         "commonly", "strict", "Rikta", "a lesson", "a miracle", "the hardest day", "the holiest day", "the greatest festival",
         "a major festival", "sustenance", "gratitude", "purity", "the bond", "love", "affection", "for education", "commencing"),
    ),
    # deities, lords and the planets of the tithi's lord (Table 3's lords are never printed)
    "deity_lords": (
        r"\blakshmi|\blaxmi|\bkubera|\bganesh|\bganapati|\bvishnu|\bnarayan|\bgoddess|\bdeit|\bgod\b|\bgods\b|\blord|\bkrishna|\bmata\b"
        r"|\bdevi\b|\bdeva\b|\bdevta|\bshiv|\bdurga|\bindra|\bkartikeya|\bmurugan|\brama\b|\bbali\b|\bshukra\b|\bvenus|\bsanjna"
        r"|\bshani\b|\bdivine|\bjupiter|\bsaturn|\bmars\b|\bmercury|\brahu|\bketu",
        ("Lakshmi", "Laxmi", "Kubera", "Ganesha", "Ganapati", "Vishnu", "Narayan", "the goddess", "a deity", "a god", "the gods",
         "the lord of the day", "Krishna", "Mata", "Devi", "Deva", "Shiva", "Durga", "Indra", "Kartikeya", "Murugan", "Rama", "Bali",
         "Shukra", "Venus", "Sanjna", "Shani", "divine", "Jupiter", "Saturn", "Mars", "Mercury", "Rahu", "Ketu"),
    ),
    # Drik's own names for the festival, in every spelling, and the different festivals it lists nearby: the page says "Chhath Puja"
    # and nothing else ("Chhath" only together with "Puja", as the festival's own name)
    "drik_aliases": (
        r"\bskanda|\bsashti\b|\bshashti\b|\bsasthi\b|\bshasthi\b|\byamuna chhath|\bsurya shash|\bsurya sash|\bchhath parv"
        r"|\bparv\b|\bparva\b|\bdala chhath|\bdala\b|\bdaala|\bchhathi|\bchhath devi|\bchhath mata|\bchhath maiya|\bchhath vrat"
        r"|\bchhath pooja|\bchhath\b(?!\s+puja\b)|\bchath\b|\bchhat\b|\bchhatth|\bpratihar|\bshashthi devi|\bshashthi vrat"
        r"|\bskanda shashthi|\bsubrahmanya|\bchhath puja vrat|\bdevi\b",
        ("Skanda Sashti", "Skanda Shashthi", "Sashti", "Shashti", "Sasthi", "Shasthi", "Yamuna Chhath", "Surya Shashthi",
         "Surya Shashti", "Surya Sashti", "Chhath Parv", "Chhath Parva", "Parv", "Dala Chhath", "Dala", "Chhathi Maiya", "Chhathi",
         "Chhath Devi", "Chhath Mata", "Chhath Maiya", "Chhath Vrat", "Chhath Pooja", "Chhath", "the Chhath festival", "Chhath Parv 2027",
         "Pratihar Shashthi", "Shashthi Devi"),
    ),
    # sibling festivals and the Diwali week, other tithis, other months and season words: the page names no other festival (it prints
    # Shashthi and Panchami, the tithis at the two sunrises, and the festival's own name; everything else of the sequence is banned)
    "sibling_festivals": (
        r"\bdiwali|\bdeepavali|\bdeepawali|\bdewali|\bchoti|\bchhoti|\bkali chaudas|\bdhanteras|\bdhantrayodashi|\bnarak|\bgovardhan"
        r"|\bannakut|\bgovatsa|\bbhai\b|\bdooj|\bbhaiya|\bbhau\b|\bkarva|\bkarwa|\bsharad|\bnavratri|\bdussehra|\bkojagar|\btulsi"
        r"|\bdevuthani|\bdev uthani|\bdevutthana|\bprabodhini|\bekadashi|\bgita\b|\bdattatreya|\bkalabhairav|\bvivah|\bfive days"
        r"|\bfive-day|\bfour days|\bfour-day|\bfirst day|\blast day|\bsecond day|\bfourth day|\bfestival of lights|\bfestival season"
        r"|\bpitru|\bmahalaya|\bonam|\bhartalika|\banant|\bkartik\b|\bashwin\b|\bashvin|\bbhadrapada|\bmargashirsha|\bchaitra"
        r"|\bautumn|\bwinter|\bspring|\bmonsoon|\bseason|\bharvest|\bsequence|\bday after|\bday before|\bnext day|\bpratipada"
        r"|\bdwitiya|\btritiya|\bchaturthi|\bchaturdashi|\btrayodashi|\bdwadashi|\bsaptami|\bashtami|\bamavasya|\bpurnima\b"
        r"|\bnew year|\bsamvat|\bvivah|\bchhath\b(?!\s+puja\b)",
        ("Diwali", "Deepavali", "Choti Diwali", "Kali Chaudas", "Dhanteras", "Dhantrayodashi", "Narak Chaturdashi", "Govardhan Puja",
         "Annakut", "Bhai Dooj", "Bhaiya Dooj", "Bhau Beej", "Karva Chauth", "Sharad Purnima", "Navratri", "Dussehra", "Tulsi Vivah",
         "Devuthani Ekadashi", "Devutthana Ekadashi", "Prabodhini", "Ekadashi", "Gita Jayanti", "Dattatreya", "Kalabhairav Jayanti",
         "five days of Diwali", "the five-day", "the four days", "the first day", "the last day", "the second day", "the fourth day",
         "festival of lights", "Pitru Paksha", "Mahalaya", "Onam", "Hartalika Teej", "Anant Chaturdashi", "Kartik", "Ashwin",
         "Bhadrapada", "Margashirsha", "autumn", "winter", "the season", "harvest", "the sequence", "the day after", "the day before",
         "the next day", "Pratipada", "Dwitiya", "Tritiya", "Chaturthi", "Chaturdashi", "Saptami", "Ashtami", "Amavasya",
         "Kartika Purnima", "the new year", "Vikram Samvat"),
    ),
    # other years, kshaya and its kin, "every year" and the word "classical" (not printed anywhere on this page)
    "years_kshaya": (
        r"\bkshaya|\bskipped|\bvriddhi|\bviddha|\b2026\b|\b2028\b|\bevery year|\beach year|\bdisagree|\bashwina|\bclassical"
        r"|\bscripture|\bshastra|\bveda|\bvedic\b|\bancient|\bannual|\bcenturies|\bhistoric",
        ("kshaya", "skipped", "vriddhi", "viddha", "2026", "2028", "every year", "each year", "disagree", "disagrees", "Ashwina",
         "classical", "the classical table", "a classical statement", "classically", "scripture", "shastra", "Vedic", "ancient",
         "the Vedas", "annual", "for centuries", "historic", "not a classical statement"),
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
        r"|\bdisagree|\bis the same tithi|\bsame month name|\bboth counts|\bunder either",
        ("Drik Panchang uses the sunrise rule", "Drik Panchang applies the sunrise rule", "Drik Panchang follows a rule",
         "Drik uses a rule", "Drik sets the day by Panchami at sunset", "Drik is wrong", "Drik Panchang is right", "Drik’s rule",
         "Drik Panchang’s method", "the rule is", "the rule says", "the sunrise rule says Thursday", "the sunrise rule decides",
         "the sunrise rule is correct", "kshaya", "vriddhi", "viddha", "vyapini", "udaya tithi", "every year", "each year",
         "always", "annual", "usually", "normally", "generally", "in 2026", "in 2028", "in every year", "the calendar follows",
         "a calendar that uses another test", "another rule", "other calendars", "it follows", "followed by", "follow the moon",
         "the two sources agree", "more important", "belongs to Friday", "therefore Thursday", "a mistake", "an error", "wrong",
         "more accurate", "the official date", "hence Thursday", "thus Wednesday", "the correct day", "the date is set by the sunset",
         "rather than sunrise", "because Drik uses the evening", "the two sources differ", "two dates", "does not choose",
         "both dates", "chooses Wednesday", "it might fall one day earlier", "it depends on when it begins",
         "the sources disagree", "which reckoning to follow", "the same month name under both counts",
         "is the same tithi under either"),
    ),
    # every month and year but the page's own date, ordinals but 5th and 6th, weekdays but Wednesday and Thursday (printed as weekday
    # names only), and the other limbs, lords and indices
    "geography_dates_limbs": (
        r"\bjan(?:uary)?\b|\bfebruary|\bmarch\b|\bapril|\bjune\b|\bjuly\b|\baugust|\bsept(?:ember)?\b|\boct(?:ober)?\b"
        r"|\bdec(?:ember)?\b|\bnov\b|\bmay \d|\b(?!4\b)\d{1,2}\s+november|\bnovember\s+(?!2027\b)\d|\b(?!2027\b)20\d\d\b"
        r"|\b\d{4}-\d{2}-\d{2}\b|\b(?!(?:5th|6th)\b)\d{1,2}(?:st|nd|rd|th)\b|\bmonday|\btuesday|\bfriday|\bsaturday|\bsunday"
        r"|\bnakshatra|\byoga\b|\bkarana|\bvikram|\badhik|\bintercalary|\bmalmas|\bkharmas|\bpanchak|\bgochar|\bdasha\b|\brashi\b"
        r"|\bashwini|\bvishti|\bbhadra\b|\bindex\b|\bindices\b|\b0-based|\bzero-based|\bruler|\bruled by|\bruling|\bpaksha\b"
        r"|\bkrishna paksha|\bamanta month",
        ("January", "February", "March", "April", "June", "July", "August", "September", "October", "December", "Nov", "15 November",
         "23 October", "November 2026", "2026", "2028", "2026-11-15", "the 30th", "the 3rd", "the 21st", "the 15th", "Monday", "Tuesday",
         "Friday", "Saturday", "Sunday", "nakshatra", "Yoga", "karana", "Vikram Samvat", "Adhik maas", "intercalary", "Malmas",
         "Kharmas", "Panchak", "Gochar", "Dasha", "the rashi", "Ashwini nakshatra", "Vishti", "index 5", "indices", "0-based",
         "zero-based", "ruler", "ruled by", "Shukla paksha"),
    ),
}
CH_BAN = re.compile("|".join(f"(?:{rx})" for rx, _ in CH_CLASSES.values()), re.IGNORECASE)
# Words the page DOES print: not caught by any class, and each printed (page or registry entry).
_SURVIVORS = (
    "Chhath Puja", "Chhath Puja 2027", "Shashthi", "Shukla Shashthi", "Panchami", "Shukla Panchami", "Kartika", "Shukla",
    "the waxing, Shukla, fortnight", "amanta", "purnimanta", "suklanta", "Shukla fortnight", "New Moon", "Full Moon",
    "of the Moon and the Sun", "just after the New Moon", "after Wednesday’s sunset", "after Thursday’s sunset",
    "more than 24 hours", "Wednesday", "Thursday", "the 5th", "the 6th", "30 tithis", "12 degrees", "sixth tithi", "lunar month",
    "Drik Panchang", "New Delhi", "ephemeris", "sunrise", "sunset", "fortnight", "waxing", "reference works this site draws on",
    "festivals page", "festival", "panchang", "Panchang", "Change city", "clock time", "4 November 2027", "suit any rite",
    "window for any rite", "sunrise rule", "which hours of any day", "civil days", "tithi", "what is done on it",
    "the days around it", "a local panchang", "the only sunrise inside it", "computed here", "own computation",
    "sourced statement", "sunrise-rule placement", "the same day", "Wednesday’s", "Thursday’s", "assigned to the Shashthi",
    "the day assigned", "These are Drik Panchang’s names", "Drik Panchang calls purnimanta", "running at sunrise",
    "Thursday, 4 November 2027", "as Drik Panchang does",
)
# Names the page must not carry in any form (lower-case substrings of the rendered page, the template's visible text and the registry
# entry). "night" is not here: "fortnight" is printed. "tika" is not here: "Kartika" contains it. "kartik " carries its space for the
# same reason. "shashti" is the corpus spelling and a substring of no printed word ("Shashthi" has an h before the t).
_NAMES_ABSENT = (
    "surya", "chhathi", "maiya", "arghya", "nahay", "kharna", "nirjala", "thirty-six", "36 hour", "soop", "thekua", "sugarcane",
    "coconut", "turmeric", "prasad", "mud stove", "onion", "hardest", "vrat", "pooja", "skanda", "sashti", "shashti", "yamuna",
    "parv", "dala", "chhath devi", "chhath mata", "chhath vrat", "bihar", "jharkhand", "terai", "nepal", "purvanchal", "diwali",
    "deepavali", "bhai", "dooj", "govardhan", "narak", "dhanteras", "karva", "karwa", "tulsi", "devuthani", "devutthana",
    "ekadashi", "purnima ", "five days", "four days", "kshaya", "2026", "2028", "monday", "tuesday", "friday", "saturday", "sunday",
    "saptami", "pratipada", "dwitiya", "tritiya", "amavasya", "evening", "dusk", "afternoon", "muhurat", "muhurta", "sandhya",
    "prevailing", "pradosh", "aparahna", "classical", "every year", "each year", "auspicious", "favourable", "river", "pond",
    "milk", "priest", "idol", "mother", "child", "sister", "brother", "protector", "agree", "disagree", "earlier", "shortly",
    "same month name", "both counts", "same tithi", "under either", "kartik ", "ashwina", "remed", "observance_window", "lord",
    "just after wednesday", "just after thursday", "more than 26", "about 26", "26 hours", "midnight", "sacred", "fruit", "salt ",
    "story", "legend", "sukanya", "draupadi", "worship", "ritual", "kolkata", "mumbai", "guwahati", "hindu ", "dosh",
)


def _ch_iso(slug: str = REG, year: int = 2027) -> str:
    from astro_ai.festival_registry import FESTIVALS

    return next(f for f in FESTIVALS if f.slug == slug).dates[year]


def _thu_day() -> date:
    """The registry's day (Thursday)."""
    return date.fromisoformat(_ch_iso())


def _wed() -> date:
    return _thu_day() - timedelta(days=1)


def _fri() -> date:
    return _thu_day() + timedelta(days=1)


def _day(d: date) -> str:
    """'Thursday, 4 November 2027' from a date, with no zero-padded day."""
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


def _ch_bounds() -> tuple[datetime, datetime]:
    """The 2027 Shashthi (index 5), found from Thursday's own New Delhi sunrise (the one sunrise inside it)."""
    return _bounds(_sun(_thu_day())[0], _SHASHTHI)


def _sunrise_idx(day: date, where=_DELHI) -> int:
    return _idx(_sun(day, where)[0])


def _first_sunrise_day(year_day: date, index: int = _SHASHTHI) -> date | None:
    """The first of registry-1 .. registry+1 whose New Delhi sunrise tithi is `index`: what a sunrise-rule resolver would return,
    or None when none of the three has it. Used only to record the three-year agreement as data."""
    return next((d for d in (year_day + timedelta(days=k) for k in (-1, 0, 1)) if _sunrise_idx(d) == index), None)


def _page_name(chart_name: str) -> str:
    """The page's spelling of a tithi name the chart returns (the chart says Shashti, Table 3's spelling)."""
    return _PAGE_SPELLING.get(chart_name, chart_name)


def _when(t: datetime) -> str:
    """The page's words for an instant, DERIVED from the instant and that day's New Delhi sunrise and sunset (the verdict is the
    inequalities, never the page text): after sunset on the same civil day is "on {day}, after {day}'s sunset"; between sunrise
    and sunset is "on {day}, before {day}'s sunset"; before sunrise is "in the early hours of {day}, ...". An instant past
    midnight is a different civil day, so it names that day. There is NO "just after", "shortly after" or "evening" wording: the
    Shashthi's start is 1 h 57 m after sunset and its end 4 h 04 m after it, so no such band is claimed."""
    sunrise, sunset = _sun(t.date())
    a = f"{t:%A}"
    if t < sunrise:
        return f"in the early hours of {a}, before {a}’s sunrise in New Delhi"
    if t <= sunset:
        return f"on {a}, before {a}’s sunset"
    return f"on {a}, after {a}’s sunset"


def _start_words(start: datetime) -> str:
    return _when(start)


def _end_words(end: datetime) -> str:
    return _when(end)


def _duration_words(start: datetime, end: datetime) -> str:
    """"more than N hours" with N a multiple of 12 that is at least 2 hours under the measured duration: the page claims a bound with
    a real margin (2 h 06 m 12 s for 24), never the nearer 26 (6 m 12 s), so it says "more than 24 hours"."""
    hours = (end - start).total_seconds() / 3600
    n = int((hours - 2) // 12) * 12
    return f"more than {n} hours" if n > 0 else "under 14 hours"


def _gate():
    import importlib.util
    import sys

    spec = importlib.util.spec_from_file_location(
        "verify_learn_article_dates_ch", _ROOT / "scripts" / "verify_learn_article_dates.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_learn_article_dates_ch"] = mod
    spec.loader.exec_module(mod)
    return mod


def _check_clean(where: str, body: str) -> None:
    """The ban classes, the combined pattern, the name list and the month list over one body of visible text."""
    for cls, (rx, _positives) in CH_CLASSES.items():
        found = re.search(rx, body, re.IGNORECASE)
        assert not found, (where, cls, found.group(0), body[max(0, found.start() - 40): found.end() + 40])
    found = CH_BAN.search(body)
    assert not found, (where, found.group(0))
    low = body.lower() + " "
    for name in _NAMES_ABSENT:
        assert name not in low, (where, name)
    # Only November, and only 4: the other months are caught by the months pattern too.
    assert not _MONTHS.search(body.replace("November", "")), where


def test_ch_registry_row_the_weekdays_the_ephemeris_and_the_year_agreement():
    from astro_ai import adhik_maas, chart
    from astro_ai.festival_registry import FESTIVALS

    assert chart._TITHI_NAMES[_PANCHAMI] == "Panchami" and chart._TITHI_NAMES[_SAPTAMI] == "Saptami"
    # The chart spells the sixth tithi "Shashti" (Table 3's spelling); the page's spelling is "Shashthi", mapped explicitly.
    assert chart._TITHI_NAMES[_SHASHTHI] in ("Shashti", "Shashthi") and _page_name(chart._TITHI_NAMES[_SHASHTHI]) == "Shashthi"
    assert _page_name("Panchami") == "Panchami" and "Shashti" not in _contract_text()
    row = next(f for f in FESTIVALS if f.slug == REG)
    assert _ch_iso() == "2027-11-04" and row.name_en == "Chhath Puja"
    assert row.dates == {2026: "2026-11-15", 2027: "2027-11-04", 2028: "2028-10-23"}
    assert row.rule == "Kartika Shukla Shashthi, as listed by Drik Panchang (New Delhi)"
    assert row.observance_window == "Shashthi tithi, as listed by Drik Panchang (New Delhi)"
    assert json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"][REG]["dates"]["2027"] == _ch_iso()
    wed, thu, fri = _wed(), _thu_day(), _fri()
    assert [d.strftime("%A") for d in (wed, thu, fri)] == ["Wednesday", "Thursday", "Friday"]
    assert (wed, thu, fri) == (date(2027, 11, 3), date(2027, 11, 4), date(2027, 11, 5))
    # The page's own words follow the registry date and weekday, so a moved registry date turns this red.
    assert CI1.startswith(f"Drik Panchang (New Delhi) lists Chhath Puja on {_day(thu)}, in Kartika, Shukla Shashthi")
    assert CI1.endswith("Kartika, Shukla Shashthi.") and row.rule.startswith("Kartika Shukla Shashthi")
    # The festival is named as the page's own "Chhath Puja"; Drik's aliases (Surya Shashti on its festival page, Dala Chhath, Chhathi,
    # Chhath Parv) and the different festivals it lists nearby (Skanda Sashti, Yamuna Chhath) are said nowhere on the page.
    assert "Chhath Puja" in D2 and "Surya" not in D2 and "Dala" not in D2 and "Skanda" not in D2
    # No Adhik month in 2027: Kartika is a nija month. DATA only.
    assert adhik_maas.intercalary_months(2027) == ()
    # THE FINDING (#2048), never printed as a claim: in 2027 the registry's day (Drik's) IS the day whose New Delhi sunrise carries
    # the Shashthi, and the Panchami is running the morning before and the Saptami the morning after.
    assert (_sunrise_idx(wed), _sunrise_idx(thu), _sunrise_idx(fri)) == (_PANCHAMI, _SHASHTHI, _SAPTAMI)
    assert _first_sunrise_day(thu) == thu
    # The row's own copy (rewritten in this slice, tests/test_festival_copy_2048_chhath_puja.py) is a Drik attribution and a no-source
    # line.
    assert row.note_en.startswith("Listed by Drik Panchang (New Delhi)")
    assert "Surya" not in row.significance and "Chhathi" not in row.significance and "arghya" not in row.note_en.lower()
    # Controls: the weekday and date checks are not vacuous.
    assert _day(thu + timedelta(days=-1)) == "Wednesday, 3 November 2027" and _day(wed) != _day(thu)
    assert _sunrise_idx(thu + timedelta(days=3)) != _SHASHTHI and _sunrise_idx(thu - timedelta(days=2)) != _SHASHTHI
    assert _first_sunrise_day(thu - timedelta(days=1)) == thu and _first_sunrise_day(thu + timedelta(days=1)) == thu
    assert _first_sunrise_day(wed - timedelta(days=3)) is None


def test_ch_the_sunrise_rule_gives_the_registry_day_in_2026_2027_and_2028_pinned_as_data():
    """Drik's days (2026-11-15 Sunday, 2027-11-04 Thursday, 2028-10-23 Monday) and this site's sunrise rule AGREE in all three
    years: the Shashthi is running at that day's New Delhi sunrise and at no other sunrise within three days either side (no
    kshaya). DATA only: the page carries 2027 only (see test_ch_the_other_years_are_never_printed...)."""
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == REG)
    for year, iso, weekday in ((2026, "2026-11-15", "Sunday"), (2027, "2027-11-04", "Thursday"), (2028, "2028-10-23", "Monday")):
        d = date.fromisoformat(row.dates[year])
        assert d == date.fromisoformat(iso) and d.strftime("%A") == weekday
        assert _sunrise_idx(d) == _SHASHTHI and _first_sunrise_day(d) == d
        window = [d + timedelta(days=k) for k in range(-3, 4)]
        assert [x for x in window if _sunrise_idx(x) == _SHASHTHI] == [d], year
        assert _sunrise_idx(d + timedelta(days=1)) == _SAPTAMI and _sunrise_idx(d - timedelta(days=1)) == _PANCHAMI, year
        # The Shashthi is ALSO running at that day's sunset in every year: DATA only, never printed (a sentence saying so would read as
        # a second placement rule; the page says only that Thursday's is the only sunrise inside the Shashthi).
        assert _idx(_sun(d)[1]) == _SHASHTHI, year
    # The JSON fixture records the agreement and the instants as data.
    note = json.loads(_EXPECTED.read_text(encoding="utf-8"))["festivals"][REG]["note"]
    assert "agrees in all three years" in note and "19:32:16" in note and "21:38:28" in note and "index 5" in note
    # Drik's month pages for November 2026 and October 2028 print the same two days (DATA, fetched 2026-12-23, HTTP 200): the
    # registry carries them, and nothing on the page names either.
    assert row.dates[2026] == "2026-11-15" and row.dates[2028] == "2028-10-23"
    # Control: a day that is not the Shashthi's has no such agreement.
    assert _first_sunrise_day(date(2027, 11, 3)) == date(2027, 11, 4) != date(2027, 11, 3)


def test_ch_the_other_years_are_never_printed_and_the_registry_copy_stays_off_the_page(client):
    """The page carries 2027 only: neither 2026 nor 2028, no other date, no "every year", no kshaya, no "disagree" (the sunrise rule
    and Drik agree in all three years, so there is nothing to say), and none of the registry row's own copy."""
    body = _text(client) + " " + _visible_template_text() + " " + _registry_text()
    assert "2026" not in body and "2028" not in body and "kshaya" not in body.lower()
    assert "disagree" not in body.lower() and "every year" not in body.lower() and "each year" not in body.lower()
    assert "October" not in body and "15 November" not in body and "23 October" not in body and "3 November" not in body
    assert "5 November" not in body
    # The same registry note_en ships to /panchang; it is not repeated on the page.
    from astro_ai.festival_registry import FESTIVALS

    row = next(f for f in FESTIVALS if f.slug == REG)
    text = _text(client)
    assert row.note_en not in text and "Listed by Drik Panchang" not in text and "need not be the same" not in text
    assert "paksha" not in text
    # Control: the check can fail (a page that printed 2028 would carry it).
    assert "2028" in (body + " 2028")


def test_ch_the_sunrise_tithi_table_exactly_one_new_delhi_sunrise_falls_in_the_shashthi_and_other_cities_agree():
    wed, thu, fri = _wed(), _thu_day(), _fri()
    # R2B and CI2: the tithi at each sunrise, by the site's own names (the page's spelling of the sixth is Shashthi).
    got = [(_sunrise_idx(d), _page_name(_name(_sun(d)[0])), _paksha(_sun(d)[0])) for d in (wed, thu, fri)]
    assert got == [(4, "Panchami", "Shukla"), (5, "Shashthi", "Shukla"), (6, "Saptami", "Shukla")]
    assert R2B == (f"By that rule, in New Delhi the tithi at {wed:%A}’s sunrise is {got[0][2]} {got[0][1]}, the 5th, and at "
                   f"{thu:%A}’s sunrise it is {got[1][2]} {got[1][1]}, the 6th.")
    assert R2C == f"So by the sunrise rule, {thu:%A} is the day assigned to the {got[1][1]} in New Delhi."
    assert _sunrise_idx(wed) <= 14 and _sunrise_idx(thu) <= 14  # both sunrise tithis are in the Shukla half (1-15)
    # R1B and R2B: Panchami is the 5th tithi and Shashthi the 6th (Shukla column): index 4 is the 5th, index 5 the 6th, 0-based.
    assert _PANCHAMI + 1 == 5 and _SHASHTHI + 1 == 6
    # CI2, R2C and T1: of every New Delhi sunrise from three days before to three days after exactly one has the Shashthi.
    days = [thu + timedelta(days=k) for k in range(-3, 4)]
    start, end = _ch_bounds()
    inside = [d for d in days if start <= _sun(d)[0] <= end]
    assert inside == [thu] and [d for d in days if _sunrise_idx(d) == _SHASHTHI] == [thu]
    assert _sun(wed)[0] < start < _sun(thu)[0] < end < _sun(fri)[0]
    # T1: the Shashthi BEGINS ON WEDNESDAY AND ENDS ON THURSDAY (the Panchami spans Wednesday's sunrise, the Saptami Friday's).
    assert start.date() == wed and end.date() == thu
    # The margins: the start is after Wednesday's sunset (1 h 57 m 10 s measured) and before midnight; the end is after Thursday's
    # sunset (4 h 04 m 05 s measured) and before midnight; Thursday's sunrise is 11 h 02 m after the start and 15 h 04 m before the end.
    assert timedelta(hours=1) < start - _sun(wed)[1] < timedelta(hours=3) and start < _at(thu, 0)
    assert timedelta(hours=3) < end - _sun(thu)[1] < timedelta(hours=5) and end < _at(fri, 0)
    assert timedelta(hours=11) < _sun(thu)[0] - start < timedelta(hours=13)
    assert timedelta(hours=14) < end - _sun(thu)[0] < timedelta(hours=16)
    # The Panchami is the tithi at Wednesday's sunrise and ends the instant the Shashthi starts; the Saptami (index 6) holds Friday's
    # sunrise and begins as the Shashthi ends: data, never printed.
    p_start, p_end = _bounds(_sun(wed)[0], _PANCHAMI)
    assert p_start < _sun(wed)[0] < p_end and abs((p_end - start).total_seconds()) <= 2
    assert _idx(start - timedelta(seconds=2)) == _PANCHAMI and _idx(start + timedelta(seconds=2)) == _SHASHTHI
    assert _idx(end - timedelta(seconds=2)) == _SHASHTHI and _idx(end + timedelta(seconds=2)) == _SAPTAMI
    s_start, s_end = _bounds(_sun(fri)[0], _SAPTAMI)
    assert abs((s_start - end).total_seconds()) <= 2
    # W1B's "computed here": Drik's printed times (the day pages and the festival's own page, New Delhi, fetched 2026-12-23, HTTP 200:
    # "Shashthi Tithi Begins 07:31 PM on Nov 03, 2027 / Ends 09:37 PM on Nov 04, 2027"; "Saptami upto 12:09 AM" on 5 November) are
    # earlier than the site's by 1 m 16 s, 1 m 28 s and 0 m 42 s. DATA only: the page prints none and does not say the two agree.
    drik_start, drik_end = _at(wed, 19, 31), _at(thu, 21, 37)
    assert timedelta(seconds=70) < start - drik_start < timedelta(seconds=90)  # 1 m 16 s
    assert timedelta(seconds=80) < end - drik_end < timedelta(seconds=100)  # 1 m 28 s
    assert timedelta(0) < s_end - _at(fri + timedelta(days=1), 0, 9) < timedelta(minutes=2)
    # The site's own sunrise and sunset against Drik's day pages (3/11 06:34 and 05:35 PM; 4/11 06:35 AM and 05:34 PM; 5/11 06:36 and
    # 05:33 PM), printed to the minute: within a minute.
    for d, rise, sett in ((wed, _at(wed, 6, 34), _at(wed, 17, 35)), (thu, _at(thu, 6, 35), _at(thu, 17, 34)),
                          (fri, _at(fri, 6, 36), _at(fri, 17, 33))):
        assert abs(_sun(d)[0] - rise) < timedelta(minutes=1) and abs(_sun(d)[1] - sett) < timedelta(minutes=1), d
    # CONTROL: other cities. Kolkata, Mumbai and Guwahati give the same Wednesday 4 / Thursday 5 / Friday 6 (MEASURED 2026-12-23: none
    # differs from New Delhi), and exactly one of their sunrises is inside the Shashthi (so the "exactly one" holds in each).
    for where in (_KOLKATA, _MUMBAI, _GUWAHATI):
        assert (_sunrise_idx(wed, where), _sunrise_idx(thu, where), _sunrise_idx(fri, where)) == (4, 5, 6), where
        assert [d for d in days if start <= _sun(d, where)[0] <= end] == [thu], where
    # ... and the control is not vacuous: New Delhi's own Wednesday and Friday sunrise tithis are NOT the Shashthi.
    assert _sunrise_idx(wed) != _SHASHTHI and _sunrise_idx(fri) != _SHASHTHI


def test_ch_the_window_words_are_the_ephemeris_and_move_when_the_numbers_move():
    wed, thu = _wed(), _thu_day()
    start, end = _ch_bounds()
    sunset_wed, sunset_thu = _sun(wed)[1], _sun(thu)[1]
    # "beginning on Wednesday, after Wednesday's sunset": on Wednesday, after the sunset (1 h 57 m 10 s measured) and before midnight.
    # NOT "just after", "shortly after" or "evening": the start is nearly two hours past sunset.
    assert start.date() == wed and start > sunset_wed and start < _at(thu, 0)
    assert start - sunset_wed > timedelta(hours=1, minutes=30)
    assert _idx(start - timedelta(seconds=2)) == _PANCHAMI and _idx(start + timedelta(seconds=2)) == _SHASHTHI
    # "ending on Thursday, after Thursday's sunset": on Thursday, after the sunset (4 h 04 m 05 s measured) and before midnight.
    assert end.date() == thu and end > sunset_thu and end < _at(_fri(), 0) and end - sunset_thu > timedelta(hours=3)
    assert _idx(end - timedelta(seconds=2)) == _SHASHTHI and _idx(end + timedelta(seconds=2)) != _SHASHTHI
    # "more than 24 hours": over 24 h by 2 h 06 m 12 s. The page never says "more than 26 hours" (6 m 12 s over: too near), "26
    # hours", "about 26", "a little under" or "exactly".
    assert end - start > timedelta(hours=24) and (end - start) - timedelta(hours=24) > timedelta(hours=2)
    assert (end - start) - timedelta(hours=26) < timedelta(minutes=10)
    # The words, derived from the numbers, are the words the page and the FAQ print.
    sw, ew, dw = _start_words(start), _end_words(end), _duration_words(start, end)
    assert (sw, ew, dw) == ("on Wednesday, after Wednesday’s sunset", "on Thursday, after Thursday’s sunset", "more than 24 hours")
    assert f"reads the Shashthi as beginning {sw}, and ending {ew}, so it lasts {dw}." in W1
    a2 = _article().faqs[1]["a"].replace("'", "’")
    assert (f"reads the Shashthi as beginning {sw}, and ending {ew}, so it lasts {dw}. These times are computed here, not taken from "
            "Drik Panchang.") in a2
    # The same ephemeris, to the second (the ONE place exact instants are pinned): Wed 19:32:16 -> Thu 21:38:28 IST.
    assert abs((start - datetime(2027, 11, 3, 19, 32, 16, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((end - datetime(2027, 11, 4, 21, 38, 28, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((sunset_wed - datetime(2027, 11, 3, 17, 35, 6, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((sunset_thu - datetime(2027, 11, 4, 17, 34, 23, tzinfo=_IST)).total_seconds()) <= 2
    assert abs((_sun(thu)[0] - datetime(2027, 11, 4, 6, 34, 44, tzinfo=_IST)).total_seconds()) <= 2
    # Controls: the words are DERIVED from the instants, so moving an instant across a bound moves the words and the inequalities
    # above go red. A page that kept these words while the ephemeris moved would be caught.
    # start: the page's, then before sunset (1 h 58 m earlier), after (1 h 56 m earlier), the late evening, then after midnight, and
    # before sunrise.
    assert _start_words(start - timedelta(hours=1, minutes=58)) == "on Wednesday, before Wednesday’s sunset" != sw
    assert _start_words(start - timedelta(hours=3)) == "on Wednesday, before Wednesday’s sunset"
    assert _start_words(start - timedelta(hours=1, minutes=56)) == sw == _start_words(start + timedelta(hours=4, minutes=27))
    assert _start_words(start + timedelta(hours=4, minutes=29)) == "in the early hours of Thursday, before Thursday’s sunrise in New Delhi"
    assert _start_words(_sun(wed)[0] - timedelta(hours=1)) == "in the early hours of Wednesday, before Wednesday’s sunrise in New Delhi"
    assert not (start - timedelta(hours=1, minutes=58) > sunset_wed)
    assert not ((start + timedelta(hours=4, minutes=29)).date() == wed)  # a start after midnight is no longer on Wednesday
    # end: before sunset (4 h 05 m earlier), after (4 h 03 m earlier), still after at 23:58, and after midnight (the next day).
    assert _end_words(end - timedelta(hours=4, minutes=5)) == "on Thursday, before Thursday’s sunset" != ew
    assert _end_words(end - timedelta(hours=8)) == "on Thursday, before Thursday’s sunset"
    assert _end_words(end - timedelta(hours=4, minutes=3)) == ew == _end_words(end + timedelta(hours=2, minutes=20))
    assert _end_words(end + timedelta(hours=2, minutes=22)) == "in the early hours of Friday, before Friday’s sunrise in New Delhi"
    assert _end_words(end - timedelta(hours=16)) == "in the early hours of Thursday, before Thursday’s sunrise in New Delhi"
    assert not (end - timedelta(hours=4, minutes=5) > sunset_thu) and not ((end + timedelta(hours=2, minutes=22)).date() == thu)
    # The helper never produces the banned wordings, at any instant over the days around the Shashthi.
    t = start - timedelta(hours=30)
    while t < end + timedelta(hours=30):
        words = _when(t)
        assert "evening" not in words and "just after" not in words and "shortly" not in words and "late in" not in words, words
        t += timedelta(minutes=20)
    # duration: "more than 24 hours" is a bound at least 2 h under the measured duration and a multiple of 12 h: it holds from 26 h
    # (6 m 12 s below the page's) up to (not including) 38 h, so the page's own duration has 6 m 12 s of margin before the words
    # change DOWN to "more than 12 hours" and 11 h 54 m before they change UP; the nearer "more than 26 hours" is never said.
    assert _duration_words(start, end - timedelta(minutes=7)) == "more than 12 hours" != dw
    assert _duration_words(start, end - timedelta(minutes=6)) == dw
    assert _duration_words(start, end + timedelta(hours=11, minutes=53)) == dw
    assert _duration_words(start, end + timedelta(hours=12)) == "more than 36 hours" != dw
    assert _duration_words(start, end - timedelta(hours=12)) == "more than 12 hours"
    assert _duration_words(start, start + timedelta(hours=13)) == "under 14 hours"
    assert not (end - timedelta(minutes=7) - start > timedelta(hours=26))
    assert "26" not in dw and "26" not in W1 and "26" not in a2


def test_ch_the_page_states_each_sentence_once_and_the_paragraphs_are_exactly_these(client):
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
    # lastmod header: a date on or after the day this slice landed (verify_learn_lastmod.py is the real gate, and it raises the
    # floor to the UTC date of the frontend commit, so this is a lower bound and never a literal).
    m = re.match(r"\{# lastmod: (\d{4}-\d{2}-\d{2}) #\}", _template_source())
    assert m and m.group(1) >= "2026-12-24"
    # Nothing of the audit comment reaches the page.
    assert "geoname-id" not in text and "HTTP" not in text and "FORBIDDEN" not in text and "frontend-engineer" not in text
    assert "UNSOURCED" not in text and "drikpanchang" not in text.lower() and "date-time" not in text
    assert "geoname-id" not in html and "FORBIDDEN" not in html and "UNSOURCED" not in html
    # Control: the paragraph pin is the whole text, so a sentence inside a longer paragraph, or a dropped one, is red.
    assert (N1 + " More.") not in _paragraphs(client) and N1 in _paragraphs(client)
    assert _paragraphs(client).count(CI1) == 1 and _paragraphs(client).count(D2) == 1 and _paragraphs(client).count(N1) == 1


def test_ch_the_audit_comment_records_the_sources_the_absences_and_the_forbidden_words():
    """The audit comment sits next to the dates, as a Jinja comment that never renders. Its required strings are listed in the
    module docstring (AUDIT COMMENT REQUIRED STRINGS): the Drik fetch and its HTTP 200s, the three month pages, the three day pages,
    the festival page's own record, the measured instants, the data-only Drik times, the corpus line numbers, the 'UNSOURCED, 0
    hits' list and the FORBIDDEN list. There is NO [UNSOURCED-derived] tag: this page has no derived sentence."""
    raw = _template_source()
    src = " ".join(raw.split())
    assert src.startswith("{# lastmod: ") and "geoname-id 1261481" in src and "HTTP 200" in src and "2026-12-23" in src
    for url in ("hinducalendar.html?year=2026&geoname-id=1261481&month=11", "hinducalendar.html?year=2027&geoname-id=1261481&month=11",
                "hinducalendar.html?year=2028&geoname-id=1261481&month=10",
                "day-panchang.html?geoname-id=1261481&date=03/11/2027", "day-panchang.html?geoname-id=1261481&date=04/11/2027",
                "day-panchang.html?geoname-id=1261481&date=05/11/2027"):
        assert url in src or url.replace("geoname-id=", "geoname-id= ") in src, url
    assert re.search(r"chhath-puja-date-time\.html\?year=2027&geoname-id= ?1261481 returned HTTP 200", src), "the festival page record"
    assert "4 November 2027" in src and "Kartika, Shukla Shashthi" in src
    assert "19:32:16" in src and "21:38:28" in src and "07:31 PM" in src and "09:37 PM" in src
    for lines in ("L2108-2112", "L2114-2121", "L2129-2134", "L2146-2148", "L2379-2388", "L2406-2418"):
        assert lines in src, lines
    assert "data/ ABSENT" in src
    m = re.search(r"UNSOURCED, 0 hits in knowledge/\*\.md \(11 files, word-bounded\): ([^.]*)\.", src)
    assert m, "the 'UNSOURCED, 0 hits' line"
    for word in ("Chhath", "Chhathi", "arghya", "nahay", "kharna", "nirjala", "thekua", "Skanda", "Kartik"):
        assert re.search(rf"\b{word}\b", m.group(1)), word
    assert "FORBIDDEN" in src
    forbidden = src.split("FORBIDDEN", 1)[1]
    for word in ("Surya", "Chhathi", "arghya", "nahay", "kharna", "nirjala", "Skanda Sashti", "Yamuna Chhath", "Surya Shashti",
                 "Chhath Parv", "Dala Chhath", "Chhath Devi", "Bihar", "Jharkhand", "Diwali", "Bhai Dooj", "Friday", "Saptami",
                 "evening", "kshaya", "2026", "2028", "classical"):
        assert word in forbidden, word
    # No derived sentence exists, so no derived tag exists.
    assert "[UNSOURCED-derived]" not in raw and "UNSOURCED-derived" not in raw
    # The comment is a comment: it closes before the first callout, and holds no `#}` inside.
    comment = re.search(r"\{# dates:.*?#\}", raw, flags=re.S) or re.search(r"\{#(?! lastmod).*?#\}", raw, flags=re.S)
    assert comment and "UNSOURCED, 0 hits" in " ".join(comment.group(0).split())
    assert raw.index("#}") < raw.index("callout-insight") and raw.count("{#") == raw.count("#}")
    # Control: the extractor reads a list and would not read a missing one.
    sample = "UNSOURCED, 0 hits in knowledge/*.md (11 files, word-bounded): Chhath, Chhathi and Kartik. Next."
    assert re.search(r"UNSOURCED, 0 hits in knowledge/\*\.md \(11 files, word-bounded\): ([^.]*)\.", sample).group(1) == \
        "Chhath, Chhathi and Kartik"
    assert not re.search(r"\bnirjala\b", "Chhath, Chhathi and Kartik")


def test_ch_the_page_states_its_one_date_on_its_own_line_with_one_source():
    # The date gate attributes a date by its physical source line, so the ONE dated line names ONE source, carries ONE date, and no
    # other line carries a November date. Written as raw lines of the template (comments removed).
    body = _template_nocomment()
    lines = [ln.strip() for ln in body.splitlines() if "November" in ln]
    assert lines == [DATE_LINE], lines
    assert len(re.findall(r"\b\d{1,2} November 2027\b", lines[0])) == 1 and len(re.findall(r"\b20\d\d\b", lines[0])) == 1
    low = _html.unescape(lines[0]).lower()
    assert "chhath puja" in low and "drik panchang" in low
    # The only other sentence naming the festival (D2) carries no date on its line, so the gate reads no second claim from it.
    named = [ln for ln in body.splitlines() if "Chhath Puja" in ln and "November" not in ln]
    assert len(named) == 1 and "festivals page" in named[0] and "Surya" not in named[0]
    assert not re.search(r"\b20\d\d\b|\b\d{1,2} November\b", named[0]), named[0]
    # Drik's own aliases for the festival (its festival page says "Surya Shashti", and it lists Dala Chhath, Chhathi, Skanda Sashti
    # and Yamuna Chhath nearby) are DATA: none of them is on any line of the page, and the date gate has no alias for any of them, so a
    # line carrying one with a date would not be attributed (it is kept off the page rather than relied on).
    low_body = _html.unescape(body).lower()
    for alias in ("surya", "shashti", "dala", "chhathi", "skanda", "sashti", "yamuna", "parv", "chhath devi", "chhath mata"):
        assert alias not in low_body, alias
    gate = _gate()
    gate_names = {k.lower() for k in gate.SOURCES}
    assert "chhath puja" in gate_names and gate.SOURCES["chhath puja"].key == "registry:chhath-puja"
    for alias in ("surya shashti", "surya shashthi", "dala chhath", "chhathi", "chhath parv", "skanda sashti", "yamuna chhath"):
        assert alias not in gate_names, alias
    assert REG not in gate.HAND_ALIASES.values() and "chhath" not in gate.HAND_ALIASES and "surya shashti" not in gate.HAND_ALIASES
    # CI2 and every weekday-only sentence carry no date at all.
    for s in (CI2, R2B, R2C, W1, T1, C4, C5, D2):
        assert "November" not in s and not re.search(r"\b\d{1,2} \w+ 20\d\d\b", s), s
    assert "2027" not in CI2 and "2027" in C5  # C5's "carries 2027 only" is a year, not a dated claim
    # The sunrise-agreement sentence prints no date of its own: it is the line the gate must NOT read as a claim, so the page has no
    # ComputedSource phrase on it.
    assert "sunrise reckoning" not in _visible_template_text().lower()
    # Control: the pattern catches a second dated line.
    assert len([ln for ln in (DATE_LINE + "\n" + DATE_LINE.replace("Thursday, 4", "Friday, 5")).splitlines() if "November" in ln]) == 2


def test_ch_the_date_gate_reads_the_date_from_the_registry_source_and_the_controls_turn_it_red(tmp_path, monkeypatch):
    gate = _gate()
    claims, unclaimed, _n, _bare = gate.collect_claims()
    mine = [c for c in claims if c.path.name == f"{SLUG}.html"]
    assert len(mine) == 1 and not [u for u in unclaimed if u.path.name == f"{SLUG}.html"]
    (thu,) = mine
    assert thu.source.kind == "registry" and thu.source.key == "registry:chhath-puja"
    assert thu.day == date(2027, 11, 4) and thu.weekday == "Thursday"
    assert "chhath puja" in thu.text.lower()
    assert gate.gate_1_source_agreement(mine) == [] and gate.gate_2_weekday_agreement(mine) == []
    assert gate.gate_3_strict_attribution(mine) == []
    # NO ComputedSource was added for this slice: the Shashthi agrees with the registry, so there is nothing to attribute to a
    # computation, and no key of the gate's phrase map mentions the Shashthi or this festival other than the registry's.
    computed = gate.computed_sources()
    assert not [k for k in computed if any(w in k.lower() for w in ("shashthi", "shashti", "chhath", "surya"))], list(computed)
    by_lower = {k.lower(): v for k, v in gate.SOURCES.items()}
    assert by_lower["chhath puja"].kind == "registry" and by_lower["chhath puja"].key == "registry:chhath-puja"
    # CONTROLS on a copy of the REAL page (gate.LEARN_DIR pointed at it), each of which must turn the gate red:
    real = _template_source()
    page = tmp_path / f"{SLUG}.html"
    monkeypatch.setattr(gate, "LEARN_DIR", tmp_path)

    def run(body: str):
        page.write_text(body, encoding="utf-8")
        return gate.collect_claims()[0]

    assert gate.gate_1_source_agreement(run(real)) == []
    # (a) the date moved to the day before: the registry source disagrees.
    assert real.count("Thursday, 4 November") == 1
    assert gate.gate_1_source_agreement(run(real.replace("Thursday, 4 November", "Wednesday, 3 November")))
    # (b) the date moved to 5 November (the Saptami day).
    assert gate.gate_1_source_agreement(run(real.replace("Thursday, 4 November", "Friday, 5 November")))
    # (c) the weekday changed, the date kept: Gate 2 sees the weekday disagree.
    assert gate.gate_2_weekday_agreement(run(real.replace("Thursday, 4 November", "Friday, 4 November")))
    # (d) the festival phrase dropped from the dated line: the date is no longer attributed (Gate 3).
    old = "<p>Drik Panchang (New Delhi) lists Chhath Puja on"
    assert real.count(old) == 1
    assert gate.gate_3_strict_attribution(run(real.replace(old, "<p>Drik Panchang (New Delhi) lists the day on")))
    # (e) the year moved: the registry's 2028 date is 23 October, so 4 November 2028 disagrees.
    assert gate.gate_1_source_agreement(run(real.replace("4 November 2027", "4 November 2028")))
    # (f) the festival given Drik's alias: the gate has no such name, so the date is not attributed.
    assert gate.gate_3_strict_attribution(run(real.replace(old, "<p>Drik Panchang (New Delhi) lists Surya Shashti on")))
    # Control: the real page is clean again.
    assert gate.gate_3_strict_attribution(run(real)) == []


def test_ch_the_page_attributes_the_date_to_drik_agrees_with_the_sunrise_rule_and_claims_no_rule_for_drik(client):
    text = _text(client)
    visible, registry = _visible_template_text(), _registry_text()
    for s in (CI1, CI2, D2, R2C, W1B, T1, C4, C5, M1C, M1D):
        assert s in text, s
    assert text.count("Thursday, 4 November 2027") == 1 and text.count("4 November") == 1
    assert text.count("sunrise rule") == 2 == CI2.count("sunrise rule") + R2C.count("sunrise rule")
    assert text.count("sunrise-rule") == 1 == C5.count("sunrise-rule")
    assert text.count("running at sunrise") == 1 == R2.count("running at sunrise")
    # The page says the sunrise rule "gives the same day" once (CI2) and never says "differ" of the two sources, "disagree",
    # "agree", "two dates", never why Drik lists anything, never "because", never calls Drik right or wrong, never says Drik "uses"/
    # "follows" anything. And it never says the Shashthi is running at sunset (a second placement rule): "at sunset" and "both" are
    # absent.
    assert text.count("gives the same day") == 1 == CI2.count("gives the same day")
    # "differs by city" (C3) and "the difference between the longitudes" (R1C) are the only two; "disagree" is nowhere.
    assert text.lower().count("differs") == 1 == C3.lower().count("differs")
    assert text.lower().count("differ") == 2 == C3.lower().count("differ") + R1C.lower().count("differ")
    assert "disagree" not in text.lower() and "agree" not in text.lower() and "agree" not in registry.lower()
    assert "two dates" not in text and "both dates" not in text and "does not choose" not in text and "two sources" not in text
    assert text.lower().count("because") == 0 and visible.lower().count("because") == 0 and text.lower().count("why") == 0
    assert "might" not in text.lower() and "earlier" not in text.lower() and "one day" not in text.lower()
    assert "depend" not in text.lower() and "classical" not in text.lower() and "classical" not in registry.lower()
    assert "at sunset" not in text and "both" not in text.replace("in both the purnimanta", "") and "at both" not in text
    for body in (text, visible, registry):
        assert not re.search(CH_CLASSES["rule_claims"][0], body, re.IGNORECASE), body
        assert not re.search(r"drik[^.;]{0,40}\b(?:rule|reckon|chooses|counts|applies|uses|follows|wrong|right|correct|error)",
                             body, re.IGNORECASE), body
    # Drik's own claims are the Thursday date, the tithi it prints and the month name; the page says Drik LISTS the day and NAMES
    # the month, and never that Drik reckons by anything. The sunrise rule is the page's own ("This site's own ...").
    assert text.count("lists") == 2 == CI1.count("lists") + D2.count("lists")
    both = [x for x in re.split(r"(?<=\.)\s+", text) if "Drik" in x and "sunrise rule" in x]
    assert both == []
    assert "calendar follows" not in text and "more important" not in text and "spiritual" not in text and "mundane" not in text
    # Controls: the check does catch a rule given, and does not catch what the page says.
    for bad in ("so the sunrise rule says Thursday", "Drik Panchang applies the sunrise rule", "a calendar that uses another test",
                "so Drik is wrong", "Drik is right", "the two sources differ", "this page does not choose", "the day you choose between",
                "Drik Panchang follows the evening rule", "the day might fall one day earlier", "it depends on when it begins",
                "the two sources agree", "the sources disagree", "this page does not say which reckoning to follow"):
        assert re.search(CH_CLASSES["rule_claims"][0], bad, re.IGNORECASE), bad
    assert not re.search(CH_CLASSES["rule_claims"][0],
                         " ".join((CI1, CI2, R2C, W1, W1B, T1, D2, C4, C5, M1B, M1C, M1D)), re.IGNORECASE)
    # The corpus lines the page rests on, as printed (1-based line numbers in the module docstring; 0-based here).
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8").splitlines()
    assert "Look at the sunrise to determine a Tithi." in ref[2378] and "span 2 civil days" in ref[2379]
    assert "pick the civil day where, at the" in ref[2382] and "time of sunrise, the Tithi has already occurred" in ref[2383]
    assert "changes by exactly 12°" in ref[2111] and "tithis 1–15 are Shukla" in ref[2119] and ref[2120].startswith("16–30 Krishna")
    assert "Krishna/Bahula" in ref[2118] and "waning" in ref[2119] and "Sukla/Suddha" in ref[2118] and "waxing" in ref[2118]
    assert "a lunar month is 30 tithis" in ref[2117] and "the result is 1..30" in ref[2115]
    # Rao Table 3: the Panchami row is the 5th tithi in the Shukla column and the Shashti row the 6th (the Krishna column's 20th
    # and 21st are never printed), and the lord (Jupiter and Venus) is never printed.
    assert ref[2132] == "| 5th | 20th | Panchami | Jupiter |"
    assert ref[2133] == "| 6th | 21st | Shashti | Venus |"
    assert "lord" not in text.lower() and "Venus |" not in text and "Jupiter" not in text and "Venus" not in text
    assert ref[2145].startswith("**Naming convention**") and "paksha first" in ref[2145]
    assert "A tithi can exceed 24 hours" in ref[2387]
    # R1/R1B/R2B: "the sixth tithi" and "the 6th" are Table 3's Shashti row, "30 tithis" the month's count, "the 5th" the Panchami
    # row.
    assert R1.startswith("Shashthi is the sixth tithi") and "30 tithis of a lunar month" in R1B and R1B.endswith("it is the 6th.")
    assert R2B.endswith("Shukla Shashthi, the 6th.") and "Shukla Panchami, the 5th" in R2B
    # "the reference works this site draws on ... number": plural, because the passages come from two works (Rao's textbook and
    # Rao's Lessons); the singular "reference text" was ruled untrue by the astro-auditor (2026-12-23).
    assert "the reference works this site draws on, which number the 30 tithis" in R1B
    assert "reference text" not in text and "reference works" in text and text.count("reference works") == 2
    assert "Krishna" not in text and "Krishna" not in registry


def test_ch_only_4_november_2027_and_these_digits_are_printed(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("text", text), ("template", template), ("registry", registry)):
        assert set(re.findall(r"\b20\d\d\b", body)) == {"2027"}, where
        # One month name on the page, November, only ever after 4.
        assert set(_MONTHS.findall(body)) == {"November"}, where
        assert set(re.findall(r"\b(\d{1,2}) November\b", body)) == {"4"}, where
        assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", body), where
        assert not re.search(r"\d:\d\d|\b\d{1,2}\.\d{2}\b", body), where
        assert not re.search(r"\b\d{1,2}\s?(am|pm)\b|\b\d+\s*(minutes?|seconds?)\b", body, re.IGNORECASE), where
        assert not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", body.replace("5th", "").replace("6th", "")), where
        assert set(re.findall(r"\b(\d+) hours?\b", body)) <= {"24"}, where
        for other in ("3 November", "5 November", "15 November", "23 October", "October", "Monday", "Tuesday", "Friday", "Saturday",
                      "Sunday"):
            assert other not in body, (where, other)
    # The digits: the date and the year, "30 tithis", "the 5th", "the 6th", "12 degrees", "24 hours"; nothing else.
    assert set(re.findall(r"\d+", text)) == {"4", "30", "2027", "5", "6", "12", "24"}
    assert set(re.findall(r"\d+", template)) == {"4", "30", "2027", "5", "6", "12", "24"}
    assert set(re.findall(r"\d+", registry)) == {"4", "2027", "5", "6", "24"}
    # The date is on the page once in the callout and nowhere else; "November" appears exactly once on the page.
    assert text.count("4 November") == 1 == template.count("4 November") and text.count("November") == 1 and template.count("November") == 1
    assert text.count("4 November 2027") == 1
    # "2027": the dated line and the closing callout's "carries 2027 only".
    assert text.count("2027") == 2 == template.count("2027")
    assert text.count("12 degrees") == 1 and text.count("24 hours") == 1 and text.count("30 tithis") == 1
    assert text.count("5th") == 1 == template.count("5th") and text.count("6th") == 2 == template.count("6th")
    assert "30th" not in text and "30th" not in registry and "22" not in text and "26" not in text and "26" not in registry
    # "24 hours" only ever follows "more than": the lower bound is 24 h with 2 h 06 m 12 s of margin, so the page never says "24 hours"
    # alone, "about 24 hours", "exactly 24 hours" or any other figure; and never "26 hours" (6 m 12 s of margin).
    for body in (text, template, registry):
        assert body.count("24 hours") == body.count("more than 24 hours"), body.count("24 hours")
    assert "about 24" not in text and "exactly 24" not in text and "twenty-four" not in text.lower() and "26 hours" not in text
    assert "a little under" not in text and "a little under" not in registry and "a little under" not in template
    assert "a little over" not in text and "early evening" not in text and "evening" not in registry and "evening" not in text
    # The weekdays: Wednesday and Thursday only.
    assert {d for d in _WEEKDAYS if d in text} == {"Wednesday", "Thursday"}
    assert {d for d in _WEEKDAYS if d in template} == {"Wednesday", "Thursday"}
    assert {d for d in _WEEKDAYS if d in registry} == {"Wednesday", "Thursday"}
    for body in (text, template):
        for day in ("Wednesday", "Thursday"):
            assert body.count(day) == sum(s.count(day) for s in _PIECES), day
    assert re.findall(r"(Tuesday|Wednesday|Monday|Thursday|Friday|Saturday|Sunday), \d+ \w+ \d{4}", text) == ["Thursday"]
    # No clock time of any kind and no minute or second count: "24 hours" is the only time figure.
    assert "midnight" not in text and "small hours" not in text and "midnight" not in registry
    assert "shortly" not in text and "late afternoon" not in text and "shortly" not in registry
    # "just after" is M1B's "just after the New Moon" and nothing else: never a word about a sunset.
    for body in (text, template, registry):
        assert body.count("just after") == body.count("just after the New Moon")
    assert text.count("just after") == 1 == M1B.count("just after the New Moon") and "just after" not in registry
    # Controls: the patterns catch what they forbid.
    assert set(re.findall(r"\d+", "4 November 2027 and 3 November")) == {"4", "2027", "3"}
    assert re.findall(r"\b(\d{1,2}) November\b", "3 November") == ["3"]
    assert _MONTHS.search("in March") and _MONTHS.search("4 November") and not _MONTHS.search("may differ")
    assert re.search(r"\d:\d\d", "at 19:32") and re.search(r"\b\d{1,2}\s?(am|pm)\b", "at 7 pm", re.IGNORECASE)
    assert re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "the 31st") and not re.search(r"\b\d{1,2}(st|nd|rd|th)\b", "twenty-ninth")
    assert "about 24 hours".count("24 hours") != "about 24 hours".count("more than 24 hours")  # the equality above has teeth
    assert "a little under 26 hours".count("26 hours") != "a little under 26 hours".count("more than 26 hours")
    assert "just after Wednesday’s sunset".count("just after") != "just after Wednesday’s sunset".count("just after the New Moon")


def test_ch_counted_words_are_printed_exactly_as_often_as_the_sentences_print_them(client):
    text = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    # Computed from the pinned sentences, then pinned as literals so a miscount of either shows.
    expected = {"Chhath Puja": 2, "Shashthi": 7, "Panchami": 1, "Kartika": 2, "Shukla": 5, "Wednesday": 4, "Thursday": 9,
                "New Delhi": 6, "Drik Panchang": 7, "sunrise": 9, "sunset": 3, "tithi": 7, "festivals page": 2, "Panchang": 9,
                "panchang": 1, "5th": 1, "6th": 2, "sixth": 1, "rite": 1, "clock time": 1, "fortnight": 3, "sunrise rule": 2,
                "sunrise-rule": 1, "after Wednesday’s sunset": 1, "after Thursday’s sunset": 1, "Full Moon": 1, "New Moon": 1,
                "civil days": 1, "amanta": 2, "purnimanta": 2, "suklanta": 1, "lists": 2, "gives the same day": 1, "differs": 1,
                "differ": 2, "lunar month": 2, "waxing": 2, "both": 1, "reference works": 2, "assigned": 1, "computed here": 1,
                "the only sunrise": 1, "the Moon and the Sun": 1, "just after": 1, "Shukla Shashthi": 2, "Shukla Panchami": 1,
                "Wednesday’s": 2, "Thursday’s": 3}
    for word, n in expected.items():
        assert sum(s.count(word) for s in _PIECES) == n, (word, sum(s.count(word) for s in _PIECES))
        assert text.count(word) == n, (word, text.count(word))
        assert template.count(word) == n, (word, template.count(word))
    # "Chhath Puja" is the page's NAME: in CI1 and D2; the registry entry carries it in the title, the summary, the SEO fields and the
    # FAQs; the festival's other names are said nowhere on the page or in the entry.
    assert text.count("Chhath Puja") == 2 == CI1.count("Chhath Puja") + D2.count("Chhath Puja")
    assert "Chhath Puja" in registry
    for body in (text, template, registry):
        assert body.lower().count("chhath") == body.lower().count("chhath puja")
        assert body.lower().count("puja") == body.lower().count("chhath puja")
    assert (text + " Chhath Puja").count("Chhath Puja") == 3 != 2
    # Kartika is named in CI1 and M1C only, both Drik's naming (every sentence naming it names Drik Panchang); no other month is
    # named, and there is no derived "same tithi" sentence.
    assert text.count("Kartika") == 2 == CI1.count("Kartika") + M1C.count("Kartika")
    assert [x for x in re.split(r"(?<=\.)\s+", text) if "Kartika" in x and "Drik Panchang" not in x] == []
    assert "Ashwina" not in text and "Ashwina" not in template and "Ashwina" not in registry and "Kartika" in registry
    # Panchami is named once, in R2B ("Shukla Panchami", the tithi at Wednesday's sunrise); the Saptami after the Shashthi is never
    # named (Friday and Saptami are on no part of the page), and nor are the other limbs of the Diwali week.
    assert text.count("Panchami") == 1 == R2B.count("Panchami") and "Panchami" in registry
    assert "Saptami" not in text and "Saptami" not in registry and "Saptami" not in template
    assert "Friday" not in text and "Friday" not in registry and "Friday" not in template
    assert "Amavasya" not in text and "Amavasya" not in registry and "Amavasya" not in template
    assert "<a" not in re.search(r"<p>A tithi belongs.*?</p>", _template_nocomment(), flags=re.S).group(0)
    # "classical" is NOWHERE on this page, template or entry: M1B says "the reference works this site draws on" and R1B the same;
    # there is no statement that anything is classical.
    for body in (text, template, registry):
        assert "classical" not in body.lower(), body.lower().count("classical")
    assert (text + " classical").lower().count("classical") == 1 != 0  # the check above has teeth
    # "sunset" is the tip's and the two window sentences' anchor; "after" the window's: each "after" is the window's or M1B's "just
    # after the New Moon"; "evening" is nowhere.
    assert text.count("sunset") == 3 == TIP.count("sunset") + W1.count("sunset")
    assert text.count("after") == 3 == W1.count("after") + M1B.count("after") and "evening" not in text
    assert text.count("before") == 0 and "before" not in registry
    # A stray extra mention fails the count rather than hiding.
    assert (text + " Shashthi").count("Shashthi") == text.count("Shashthi") + 1
    # No other month name, no school, no deity, no sibling festival (the related slugs carry them).
    for word in ("Bhadrapada", "Chaitra", "Margashirsha", "Adhik", "adhika", "nija", "smarta", "vaishnava", "sect", "Vishnu", "Shiva",
                 "Ganesh", "Lakshmi", "Kubera", "Navratri", "Dussehra", "Diwali", "Karva", "Sharad", "Mahalaya", "Pitru", "Narak",
                 "Naraka", "Annakut", "Govardhan", "Bhai", "Dooj", "Dhanteras", "Dhantrayodashi", "Tulsi", "Devuthani", "Ekadashi",
                 "Surya", "Chhathi", "Skanda", "Yamuna", "Bihar", "Jharkhand", "Terai", "Gujarat", "Maharashtra", "southern", "Indra",
                 "Krishna", "Venus", "Jupiter"):
        assert word not in text and word not in registry and word not in template, word
    # "Shukla" is the waxing fortnight's name (CI1, R1, M1B and R2B twice).
    assert text.count("Shukla Shashthi") == 2 and text.count("Shukla Panchami") == 1 and text.count("Shukla, fortnight") == 1
    # The #2133 sentence is OMITTED: it is printed nowhere, and the check that pins it catches it when it is reinserted.
    for body in (text, template, registry):
        assert DERIVED not in body and "carries the same month name" not in body
    assert DERIVED in (text + " " + DERIVED) and "carries the same month name" in DERIVED


def test_ch_banned_classes_have_controls_and_the_contract_and_registry_entry_are_clean():
    """The ban list proves itself, and the contract and the registry entry (which exist already) are clean of it. The rendered page
    and the template are checked against the same list in the next test."""
    registry = _registry_text()
    contract = _contract_text()
    for where, body in (("contract", contract), ("registry", registry)):
        _check_clean(where, body)
    # Positive controls: every class catches every word it exists for.
    for cls, (rx, positives) in CH_CLASSES.items():
        assert len(positives) >= 15, cls
        for written in positives:
            assert re.search(rx, written, re.IGNORECASE), (cls, written)
            assert CH_BAN.search(written), (cls, written)
    # The audit's classes are all present, each with its own controls.
    assert set(CH_CLASSES) >= {"ritual", "household_food", "chhath_customs_deity", "festival_story", "regions", "window_words",
                               "clock", "verdicts", "deity_lords", "drik_aliases", "sibling_festivals", "years_kshaya",
                               "rule_claims", "geography_dates_limbs"}
    # Survivor controls: the words the page DOES print trip no class, and each is printed in the contract or the registry entry.
    whole = contract + " " + registry
    for survivor in _SURVIVORS:
        assert not CH_BAN.search(survivor), survivor
        assert survivor.lower() in whole.lower(), survivor
    for sentence in SENTENCES + (TIP,) + LABELS + tuple(HEADINGS):
        assert not CH_BAN.search(sentence), sentence
    for para in PARAS:
        assert not CH_BAN.search(para), para
    # `\b` bounds keep the substring hazards from false positives.
    for safe in ("potential", "ravine", "festival", "Wednesday", "Thursday", "Panchami", "Shashthi", "Shukla Shashthi",
                 "civil days", "ephemeris", "the sunrise rule gives the same day", "after Wednesday’s sunset",
                 "more than 24 hours", "after Thursday’s sunset", "the 5th", "the 6th", "Chhath Puja 2027", "message", "writer",
                 "flourishing", "dependent", "the Full Moon", "Shukla", "waxing", "fortnight", "a time that differs by city",
                 "a local panchang", "suit any rite", "Kartika", "Shukla Panchami", "the waxing, Shukla, fortnight", "purnimanta",
                 "amanta", "suklanta", "sixth tithi", "Thursday is the day assigned", "Thursday’s is the only sunrise inside it",
                 "the reference works this site draws on", "Kartika, Shukla Shashthi", "just after the New Moon"):
        assert not CH_BAN.search(safe), safe
    assert CH_BAN.search("Moon") and not CH_BAN.search("the Full Moon") and not CH_BAN.search("the New Moon")
    # Deliberate hazard probes: bare "Chhath" is banned, "Chhath Puja" is not; "puja" alone is banned; "tika" is banned and "Kartika" is
    # not; a "rite" is banned and "suit any rite" is not; "Sun" is banned outside the 12 degree sentence; "classical" is banned.
    assert CH_BAN.search("Chhath") and CH_BAN.search("the Chhath festival") and not CH_BAN.search("Chhath Puja")
    assert CH_BAN.search("Surya puja") and CH_BAN.search("puja") and not CH_BAN.search("Kartika")
    assert CH_BAN.search("a rite") and not CH_BAN.search("suit any rite") and CH_BAN.search("these rites suit it")
    assert CH_BAN.search("a second") and CH_BAN.search("five seconds") and not CH_BAN.search("the sixth tithi")
    assert CH_BAN.search("window of time") and not CH_BAN.search("window for any rite") and CH_BAN.search("the classical table")
    assert CH_BAN.search("the Sun") and not CH_BAN.search("of the Moon and the Sun") and CH_BAN.search("the Moon")
    assert CH_BAN.search("just after Wednesday’s sunset") and not CH_BAN.search("just after the New Moon")
    assert CH_BAN.search("Wednesday evening") and CH_BAN.search("shortly after sunset") and CH_BAN.search("after sunset")
    assert not CH_BAN.search("after Wednesday’s sunset") and not CH_BAN.search("after Thursday’s sunset")
    assert CH_BAN.search("more than 26 hours") and CH_BAN.search("about 24 hours") and CH_BAN.search("a little under 24 hours")
    assert not CH_BAN.search("more than 24 hours") and CH_BAN.search("24 hours") and CH_BAN.search("exactly 24 hours")
    assert CH_BAN.search("Friday") and CH_BAN.search("Saptami") and CH_BAN.search("Monday") and not CH_BAN.search("Wednesday")
    assert CH_BAN.search("3 November") and CH_BAN.search("5 November") and CH_BAN.search("15 November") and not CH_BAN.search("4 November")
    assert CH_BAN.search("23 October") and CH_BAN.search("the 21st") and not CH_BAN.search("the 5th") and not CH_BAN.search("the 6th")
    assert CH_BAN.search("Diwali") and CH_BAN.search("Bhai Dooj") and CH_BAN.search("Govardhan Puja") and CH_BAN.search("Karva Chauth")
    assert CH_BAN.search("Skanda Sashti") and CH_BAN.search("Surya Shashthi") and CH_BAN.search("Yamuna Chhath")
    assert CH_BAN.search("Shashti") and not CH_BAN.search("Shashthi")  # the corpus spelling is not the page's
    assert CH_BAN.search("Tritiya") and CH_BAN.search("Amavasya") and CH_BAN.search("Ashwina") and CH_BAN.search("Kartik")
    assert CH_BAN.search("running at both sunrise and sunset") and not CH_BAN.search("running at sunrise")
    # A constructed bad page: each of these, appended to a good sentence, is caught.
    for bad in ("Surya is worshipped.", "Chhathi Maiya is his sister.", "Arghya is offered to the setting Sun.",
                "Nahay-khay begins the four days.", "Kharna comes on the second day.", "A nirjala fast of thirty-six hours.",
                "A bamboo soop holds thekua, sugarcane, coconut and turmeric.", "A mud stove, no salt or onion.",
                "It is the hardest vrat in the calendar.", "Bihar, Jharkhand, eastern UP and the Nepal Terai.",
                "A lay observance, with no priest and no idol.", "Sandhya arghya on day three.", "The sunset window, Shashthi prevailing.",
                "It begins just after Wednesday’s sunset.", "It begins on Wednesday evening.", "It lasts more than 26 hours.",
                "It begins at 19:32 IST.", "Shashthi is running at both sunrise and sunset on Thursday.",
                "It is also called Surya Shashthi.", "Skanda Sashti is the same day.", "Yamuna Chhath is in Chaitra.",
                "Chhath Parv and Dala Chhath are its names.", "Diwali is four days earlier.", "Bhai Dooj comes before it.",
                "Friday’s sunrise has the Saptami.", "In 2028 it is the twenty-third.", "It is kept every year.",
                "A highly auspicious day.", "This is a classical statement.", "Shashti is the corpus spelling.",
                "Tulsi Vivah follows.", "Devuthani Ekadashi follows.", "Kartika Purnima follows."):
        assert CH_BAN.search(CI2 + " " + bad), bad
    # Control: the contract text is the only place the survivors are checked, and an unprinted survivor would be caught.
    assert "Saptami".lower() not in whole.lower() and "Surya".lower() not in whole.lower()
    assert "Friday".lower() not in whole.lower() and "evening" not in whole.lower()


def test_ch_banned_classes_are_absent_in_the_rendered_body_and_the_template(client):
    rendered = _text(client)
    template = _visible_template_text()
    registry = _registry_text()
    for where, body in (("rendered", rendered), ("template", template), ("registry", registry)):
        _check_clean(where, body)
    # The rendered body and the template carry exactly the contract's words, and the contract itself is clean (the previous test).
    # The audit comment names the forbidden words to record why; it is not rendered, so the rendered body is clean of it.
    src = _template_source()
    for word in ("Surya", "Chhathi", "arghya", "nahay", "Skanda", "Diwali", "Saptami"):
        assert word in src and word not in rendered, word
    # Survivor controls on the page itself: each survivor is printed on the page or the entry.
    whole = rendered + " " + registry
    for survivor in _SURVIVORS:
        assert survivor.lower() in whole.lower(), survivor
    for sentence in SENTENCES + (TIP,) + LABELS + tuple(HEADINGS):
        assert sentence in rendered or sentence in registry, sentence
    assert "tika" not in re.sub(r"kartika", "", rendered.lower())


def test_ch_the_month_names_are_drik_s_and_there_is_no_derived_sentence(client):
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
    # M1C and M1D: the month name Kartika is DRIK's (its day pages, New Delhi, fetched 2026-12-23: the 3, 4 and 5 November pages print
    # "Kartika - Purnimanta, Kartika - Amanta"; the month page prints "Kartika, Shukla Shashthi"). The page ATTRIBUTES it, says it is
    # the same in both reckonings, and the next sentence says they are Drik's names. It does not say they are classical.
    assert M1C == "Drik Panchang names the month of this day Kartika in both the purnimanta and the amanta reckoning."
    assert M1D == "These are Drik Panchang’s names."
    assert text.index(M1B) < text.index(M1C) < text.index(M1D)
    # NO derived sentence: the Govardhan page's "carries the same month name under both counts, so ... is the same tithi under
    # either" is OMITTED (it was the site's own inference, [UNSOURCED-derived]; #2133). Nothing like it is on the page, the template
    # or the registry entry, and nothing says which reckoning to follow (no choice exists, so no sentence asks for one).
    template, registry = _visible_template_text(), _registry_text()
    for body in (text, template, registry):
        low = " ".join(body.split())
        assert "same month name" not in low and "both counts" not in low and "same tithi" not in low and "under either" not in low
        assert "carries the same" not in low and DERIVED not in low and "waxing fortnight carries" not in low
        assert "follow" not in low and "which reckoning" not in low and "every state" not in low and "Gujarat" not in body
    assert "[UNSOURCED-derived]" not in _template_source()
    assert [x for x in re.split(r"(?<=\.)\s+", text) if "Kartika" in x and "Drik Panchang" not in x] == []
    # Control: the omitted sentence, reinserted, trips the checks that pin it (the rule-claims class and the name list).
    assert re.search(CH_CLASSES["rule_claims"][0], DERIVED, re.IGNORECASE) and CH_BAN.search(DERIVED)
    assert "same month name" in DERIVED.lower() and "under either" in DERIVED.lower()
    assert "same month name" in " ".join((text + " " + DERIVED).lower().split())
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


def test_ch_registry_entry_hygiene_and_all_four_registry_fields_are_pinned_absent():
    from astro_ai.festival_registry import FESTIVALS
    from astro_ai.learn_registry import ARTICLES, get_article

    a = _article()
    assert a.llm_summary == "" and a.qa_status == "unaudited"
    assert len(_html.unescape(a.seo_title)) <= 60
    assert 50 <= len(_html.unescape(a.seo_description)) <= 160
    assert 3 <= len(a.faqs) <= 4
    assert a.title == "Chhath Puja 2027: Date and How the Day Is Reckoned"
    assert a.seo_title == "Chhath Puja 2027: Thursday, 4 November"
    assert a.seo_description == ("Chhath Puja 2027: Drik Panchang lists Thursday, 4 November, and the sunrise rule in New Delhi "
                                 "gives the same day. How the day is reckoned.")
    assert a.summary == ("Drik Panchang (New Delhi) lists Chhath Puja on Thursday, 4 November 2027; this site's own sunrise "
                         "rule for New Delhi gives the same day. This page states the date and how the sunrise rule is applied, "
                         "with no clock time and no window for any rite.")
    assert a.category == "Life Questions" and a.read_time == "3 min" and a.last_updated == "2026-12"
    # The related cards are the registry's own, each a page that exists, and NOT the older diwali-muhurat-2026 or karva-chauth-2026
    # pages (their copy is unsourced rite copy).
    assert a.related == ("bhai-dooj-2027", "diwali-2027", "narak-chaturdashi-2027")
    assert all(get_article(s) is not None for s in a.related)
    assert not [s for s in a.related if s in ("karva-chauth-2026", "diwali-muhurat-2026", "dhanteras-2027", "govardhan-puja-2027")]
    assert a.hero_image == f"/static/learn/{SLUG}/hero.svg"
    # Appended after Bhai Dooj 2027 (the registry order the festivals card depends on): this page is the LAST article. The stem
    # "chhath-puja" is nothing else's prefix, so `learn_article_for` finds this page and no other.
    assert [x.slug for x in ARTICLES if x.slug.startswith("chhath-puja")] == [SLUG]
    assert ARTICLES[-1] is a and ARTICLES[-1].slug == "chhath-puja-2027"
    assert ARTICLES[-2].slug == "bhai-dooj-2027" and ARTICLES[-3].slug == "govardhan-puja-2027"
    assert ARTICLES[-4].slug == "narak-chaturdashi-2027" and ARTICLES[-5].slug == "dhanteras-2027"
    assert ARTICLES[-6].slug == "karva-chauth-2027"
    assert len(ARTICLES) == 115
    # The registry row's own copy is not reused, in ALL FOUR fields, sentence by sentence (the page never repeats the card's
    # Drik-attributed note, its tithi sentence or its no-source lines, and none of the OLD copy survives anywhere).
    row = next(f for f in FESTIVALS if f.slug == REG)
    page = (_contract_text() + " " + _registry_text()).lower().replace("’", "'")
    n_fragments = 0
    for field in (row.note_en, row.note_hi, row.significance, row.observance):
        assert field.strip()
        for sentence in re.split(r"(?<=[.;—।])\s+", field):
            s = " ".join(sentence.lower().split()).strip()
            n_fragments += 1
            assert not s or s not in page, sentence
    # MEASURED 2026-12-24 after this slice: the row has 7 fragments (four fields split on . ; and the dash: 1 + 2 + 3 + 1, the dash
    # in note_hi); a row that shrank would lower this floor on purpose.
    assert n_fragments >= 7, n_fragments
    for word in ("surya", "chhathi", "arghya", "nahay", "kharna", "nirjala", "thekua", "soop", "sugarcane", "coconut", "turmeric",
                 "the hardest", "bihar", "jharkhand", "terai", "no priest", "no idol", "mud stove", "protector of children",
                 "skanda", "sashti", "yamuna", "dala", "day three", "sandhya", "prevailing"):
        assert word not in page, word
    # The registry's observance_window and rule are data here, never printed or repeated.
    assert row.observance_window == "Shashthi tithi, as listed by Drik Panchang (New Delhi)"
    assert row.rule == "Kartika Shukla Shashthi, as listed by Drik Panchang (New Delhi)"
    assert "observance_window" not in page and "kartika shukla shashthi, as listed" not in page and "prevailing" not in page
    assert "need not be the same" not in page and "we cite no source" not in page
    # The entry stays out of the LLM path: an empty `llm_summary` is what `topic_summaries_for_chart` skips.
    from astro_ai import chart

    assert 'getattr(art, "llm_summary", "")' in Path(chart.__file__).read_text(encoding="utf-8")
    assert not getattr(a, "llm_summary", "")
    # The registry copy was rewritten to Drik's attribution in this slice; the old claims went with it.
    assert row.note_en.startswith("Listed by Drik Panchang (New Delhi)")
    assert "Surya" not in row.significance and "arghya" not in row.significance and "sandhya" not in row.observance.lower()
    # Controls: a copied registry sentence would be caught by the comparison above.
    first = " ".join(re.split(r"(?<=[.;—।])\s+", row.significance)[0].lower().split())
    assert first and first in (first + " " + page)


def test_ch_faqs_state_the_date_the_sunrise_answer_and_what_the_page_does_not_give_and_json_ld_carries_them(client):
    from astro_ai.learn_registry import ARTICLES

    a = _article()
    assert len(a.faqs) == 3
    q1, q2, q3 = a.faqs
    assert (q1["q"], q2["q"], q3["q"]) == FAQ_Q
    # 1: the one date with its source, the gloss of the tithi and the same-day statement: CI1 and CI2.
    assert q1["a"] == (CI1[:-1] + ", the 6th tithi of the waxing fortnight. " + CI2).replace("’", "'")
    assert q1["a"].startswith(f"Drik Panchang (New Delhi) lists Chhath Puja on {_day(_thu_day())}, in Kartika, Shukla Shashthi,")
    assert "the 6th tithi of the waxing fortnight" in q1["a"]
    # 2: the rule, the sunrise tithis, the window words, the source of the window and the one sunrise: R2, R2B, R2C, W1, W1B, T1.
    start, end = _ch_bounds()
    sw, ew, dw = _start_words(start), _end_words(end), _duration_words(start, end)
    assert q2["a"] == " ".join((R2, R2B, R2C, W1, W1B, T1)).replace("’", "'")
    assert f"reads the Shashthi as beginning {sw}, and ending {ew}, so it lasts {dw}. These times are computed here, not taken from Drik Panchang.".replace("’", "'") in q2["a"]
    assert q2["a"].startswith("A tithi belongs to the day on which it is running at sunrise, and a tithi can span two civil days.")
    assert q2["a"].endswith("so Thursday's is the only sunrise inside it.")
    assert "rule Drik" not in q2["a"] and "Drik Panchang applies" not in q2["a"] and "because" not in q2["a"]
    # 3: what the page does not give, in its own words (the page's closing callout, condensed).
    assert q3["a"] == " ".join((C1, C2, "This site has no sourced statement of any of these.", C4,
                                "The sunrise-rule placement on Thursday, and the start and end of the Shashthi, are this site’s "
                                "own computation.")).replace("’", "'")
    for f in a.faqs:
        both = f["q"] + " " + f["a"]
        assert not re.search(r"\d{1,2}:\d{2}", both)
        for other in ("2026", "2028", "3 November", "5 November", "15 November", "23 October", "Monday", "Tuesday", "Friday",
                      "Saptami", "evening", "just after", "26 hours"):
            assert other not in both, other
        assert not CH_BAN.search(both.replace("'", "’")), (f["q"], CH_BAN.search(both.replace("'", "’")).group(0))
        assert set(re.findall(r"\d+", both)) <= {"2027", "4", "24", "5", "6"}, f["q"]
    # `because` appears nowhere in the entry.
    assert sum((f["q"] + " " + f["a"]).lower().count("because") for f in a.faqs) == 0
    # Textually distinct from every other article's FAQ answers, and from each other. FAQ 3 opens with the same two sentences as the
    # Govardhan, Bhai Dooj, Narak and Dhanteras 2027 entries' FAQ 3, so the mutation rows on any of them quote the tail that names
    # their own weekday, and must stay unique (the preflight checks it).
    others = {f["a"] for x in ARTICLES if x.slug != SLUG for f in x.faqs}
    assert not ({f["a"] for f in a.faqs} & others)
    assert len({f["a"] for f in a.faqs}) == len(a.faqs)
    bd = next(x for x in ARTICLES if x.slug == "bhai-dooj-2027")
    assert bd.faqs[2]["a"].startswith(q3["a"][:100]) and bd.faqs[2]["a"] != q3["a"]
    assert "The Sunday date" in bd.faqs[2]["a"] and "The Sunday date" not in q3["a"]
    # Controls: the distinctness test would catch a copied answer (Bhai Dooj's FAQ 3 is the nearest neighbour).
    assert bd.faqs[2]["a"] not in {f["a"] for f in a.faqs}
    assert ({bd.faqs[2]["a"]} & others) and not ({bd.faqs[2]["a"]} & {f["a"] for f in a.faqs})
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


def test_ch_rendering_the_page_makes_no_llm_or_storage_call(client, monkeypatch):
    import pytest

    from astro_ai import llm, storage

    def boom(*a, **k):
        raise AssertionError("the Chhath Puja page must not call the LLM or storage")

    for mod, names in ((storage, ("get", "put", "get_json", "put_json", "update_json", "delete", "_client")),
                       (llm, ("generate_reading", "generate_outlook_reading", "generate_ask_answer",
                              "generate_dasha_deep_dive", "generate_rashifal_for_rashi"))):
        for name in names:
            assert hasattr(mod, name), name
            monkeypatch.setattr(mod, name, boom)
    r = client.get(f"/learn/{SLUG}/")
    assert r.status_code == 200
    assert "Chhath Puja 2027" in r.text
    # Control: the patch is live (a patched storage call raises), so a page that called it would have failed.
    with pytest.raises(AssertionError):
        storage.get("x")
    with pytest.raises(AssertionError):
        llm.generate_reading()


def test_ch_the_page_links_exactly_the_hub_and_the_panchang_and_no_learn_page(client):
    html = _article_element(_page(client))
    assert set(re.findall(r'href="(/[^"]*)"', html)) == {"/festivals", "/panchang"}
    assert not [h for h in re.findall(r'href="([^"]*)"', html) if h.startswith("http")]
    assert len(re.findall(r'href="/learn/', html)) == 0
    # The links are the festivals page twice (D2, the closing callout) and the Panchang twice (the tip, the city sentence).
    assert html.count('href="/festivals"') == 2 and html.count('href="/panchang"') == 2
    assert 'href="/learn/' not in _template_nocomment() and "|safe" not in _template_source()
    low = html.lower()
    for word in ("diwali", "navratri", "karva", "sharad", "dhanteras", "narak", "govardhan", "bhai", "dooj", "lakshmi", "kubera",
                 "pitru", "dosh", "vivah", "muhurat", "remed", "saturn", "jupiter", "manglik", "griha", "wedding", "gochar",
                 "hartalika", "onam", "mahalaya", "vrat", "diwali-muhurat-2026", "karva-chauth-2026", "dhanteras-2027",
                 "narak-chaturdashi-2027", "govardhan-puja-2027", "bhai-dooj-2027", "surya", "arghya", "chhathi", "skanda"):
        assert word not in low, word


def test_ch_bhai_dooj_links_here_once_the_edge_reaches_the_sitemap_the_index_and_the_related_cards(client):
    from astro_ai.learn_registry import ARTICLES, get_article

    bd = get_article("bhai-dooj-2027")
    assert SLUG in bd.related and bd.related[-1] == SLUG
    assert bd.related == ("govardhan-puja-2027", "diwali-2027", "narak-chaturdashi-2027", SLUG)
    # The inbound edge is a related card on Bhai Dooj's page: a crawlable link, once, outside <article>, with no edit to its template.
    host = client.get("/learn/bhai-dooj-2027/")
    assert host.status_code == 200 and host.text.count(f'href="/learn/{SLUG}/"') == 1
    assert f'href="/learn/{SLUG}/"' not in _article_element(host.text)
    bd_src = _source_of("bhai-dooj-2027")
    assert f'href="/learn/{SLUG}/"' not in bd_src and SLUG not in bd_src and bd_src.startswith("{# lastmod: 2026-12-23 #}")
    # Bhai Dooj's page still names Chhath Puja and the Shashthi nowhere in its body (its own claims test pins the bans): the card
    # renders outside <article>, and its template names neither outside its audit comment.
    host_text = _html.unescape(_squash(_article_element(host.text))).lower()
    assert "chhath" not in host_text and "shashthi" not in host_text
    assert "chhath" not in _nocomment(bd_src).lower() and "shashthi" not in _nocomment(bd_src).lower()
    # Bhai Dooj's entry is the one that was EDITED to carry this page; devuthani-ekadashi-2027 (#2048 slice 35) lists it in its own
    # related tuple at birth, so it is the only other article that does.
    # diwali-2027 carries it as a third inbound card since #1636 slice 2 (an indexed host; template not edited).
    assert sorted(x.slug for x in ARTICLES if SLUG in x.related) == ["bhai-dooj-2027", "devuthani-ekadashi-2027", "diwali-2027"]
    # Controls: no other learn template links here (the edge is the registry's `related` tuple only).
    for p in sorted(_TEMPLATES.glob("*.html")):
        if p.stem != SLUG:
            assert f'href="/learn/{SLUG}/"' not in p.read_text(encoding="utf-8"), p.name
    # This page links to Bhai Dooj, Diwali and Narak Chaturdashi as related cards, once each, outside <article>, and not to the older
    # pages.
    page = _page(client)
    for slug in ("bhai-dooj-2027", "diwali-2027", "narak-chaturdashi-2027"):
        assert page.count(f'href="/learn/{slug}/"') == 1, slug
        assert f'href="/learn/{slug}/"' not in _article_element(page), slug
    assert "karva-chauth-2026" not in page and "diwali-muhurat-2026" not in page and "govardhan-puja-2027" not in page
    r = client.get("/sitemap.xml")
    assert r.status_code == 200 and r.text.count(f"/learn/{SLUG}/</loc>") == 1
    idx = client.get("/learn/")
    assert idx.status_code == 200 and f"/learn/{SLUG}/" in idx.text


def test_ch_there_is_no_shadow_the_festivals_card_and_the_homepage_strip_link_the_page(client, monkeypatch):
    from astro_ai.festival_registry import FESTIVALS, learn_article_for, next_with_articles
    from astro_ai.learn_registry import get_article
    from astro_ai.routes import festivals as festivals_route

    # NO SHADOW (unlike Diwali and Karva Chauth, #1764): `learn_article_for` matches by slug prefix and returns the FIRST article, and
    # no older chhath-puja page exists, so the /festivals card and the homepage strip link THIS page from the day it lands.
    row = next(f for f in FESTIVALS if f.slug == REG)
    assert learn_article_for(row).slug == SLUG
    assert get_article("chhath-puja-2026") is None
    # /festivals cuts its cards to six months ahead, so the card for 4 November 2027 is on the page from May 2027: `today` is pinned,
    # so the test does not depend on the date it runs. MEASURED (2026-12-24, today pinned to 2027-05-15): the card shows the
    # REGISTRY's day, "4 November 2027 · Thursday", and links this page.
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2027, 5, 15))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2027-11-04" in r.text and f"/learn/{SLUG}/" in r.text
    flat = _flat(r.text)
    assert re.search(r"Chhath Puja छठ पूजा 4 November 2027 · Thursday", flat)
    assert "Read the full guide: Chhath Puja 2027: Date and How the Day Is Reckoned" in flat
    # The card carries the registry's Drik-attributed copy and its no-source observance line, and none of the OLD copy.
    assert row.observance in flat and row.significance in flat
    guide = flat.index("Read the full guide: Chhath Puja 2027")
    card = flat[flat.rindex("Chhath Puja छठ पूजा 4 November 2027", 0, guide): guide]  # this card only
    assert row.significance in card and row.observance in card
    for old in ("Surya", "Chhathi", "arghya", "hardest", "Bihar", "Jharkhand", "nirjala", "kharna", "sandhya", "prevailing", "day three"):
        assert old not in card, old
    # The homepage "Coming up" strip uses the same helper. MEASURED (2026-12-24): from 1 August 2027 the order is (date, priority,
    # slug); Govardhan Puja (2027-10-30) is the EIGHTEENTH, Bhai Dooj (2027-10-31) the NINETEENTH and THIS page (2027-11-04) the
    # TWENTIETH; before #2123 the next article-bearing festival was gita-jayanti-2026 (2027-12-09), now none.
    strip19 = [(str(d), art.slug) for d, _f, art in next_with_articles(date(2027, 8, 1), 19)]
    assert strip19[-1] == ("2027-10-31", "bhai-dooj-2027") and SLUG not in [s for _d, s in strip19]
    strip20 = [(str(d), art.slug) for d, _f, art in next_with_articles(date(2027, 8, 1), 20)]
    assert strip20[-3:] == [("2027-10-30", "govardhan-puja-2027"), ("2027-10-31", "bhai-dooj-2027"), ("2027-11-04", SLUG)]
    assert len(strip20) == 20 and strip20[-1][1] == SLUG
    # #2123 changed this: the lookup is year-aware, so gita-jayanti-2026 no longer follows on the card printing 2027-12-09
    # (it was the 21st before): this page is now the LAST article-bearing festival in the six-month window.
    strip21 = [(str(d), art.slug) for d, _f, art in next_with_articles(date(2027, 8, 1), 21)]
    # #2048 slice 35: devuthani-ekadashi-2027 (2027-11-10) is now the 21st, so this page is the last of the first twenty only.
    assert strip21[:20] == strip20 and strip21[-1] == ("2027-11-10", "devuthani-ekadashi-2027") and len(strip21) == 21
    # Year-blindness of the card, as for every festival: once 2027's day has passed the card carries 2028's date (23 October 2028)
    # and still links the 2027 page (the page says 2027 only), recorded as data (#2123).
    monkeypatch.setattr(festivals_route, "reading_today", lambda: date(2028, 4, 20))
    r = client.get("/festivals")
    assert r.status_code == 200 and "2028-10-23" in r.text and "2027-11-04" not in r.text
    # #2123 changed this: `learn_article_for` is now year-aware, so the card printing the other year's date carries NO
    # link to this one-year page (it used to link it, the shadow described above). Nothing else on the card changed.
    assert f"/learn/{SLUG}/" not in r.text and row.dates[2028] == "2028-10-23"
    assert re.search(r"Chhath Puja छठ पूजा 23 October 2028 · Monday", _flat(r.text))


def test_ch_the_panchang_pages_show_the_shashthi_at_sunrise_on_the_thursday_and_the_registry_copy_as_it_ships(client):
    from astro_ai import chart

    # DATA (measured 2026-12-24, New Delhi): /panchang/2027-11-04 reads Shukla Shashti at sunrise (the chart's spelling of the
    # sixth tithi, Table 3's; the learn page spells it Shashthi, as the registry and Drik do) and carries the registry's Drik-attributed
    # note_en in its festival box; the Wednesday reads Shukla Panchami and the Friday Shukla Saptami at sunrise and carry no Chhath Puja
    # box. This page states the Thursday and the Shashthi, and none of the registry copy.
    wed = _flat(client.get("/panchang/2027-11-03?city=New Delhi").text)
    thu = _flat(client.get("/panchang/2027-11-04?city=New Delhi").text)
    fri = _flat(client.get("/panchang/2027-11-05?city=New Delhi").text)
    sixth = chart._TITHI_NAMES[_SHASHTHI]
    assert "Shukla Panchami at sunrise" in wed and f"Shukla {sixth} at sunrise" in thu and "Shukla Saptami at sunrise" in fri
    assert "Chhath Puja" in thu and "Chhath Puja" not in wed and "Chhath Puja" not in fri
    from astro_ai.festival_registry import FESTIVALS

    row_note = next(f for f in FESTIVALS if f.slug == REG).note_en
    assert row_note.startswith("Listed by Drik Panchang (New Delhi)")
    assert row_note in thu and row_note not in wed and row_note not in fri
    low = thu.lower()
    for old in ("surya", "chhathi", "arghya", "hardest", "bihar", "nirjala", "kharna", "sandhya", "prevailing", "day three"):
        assert old not in low, old
    # The same registry note_en ships to the emails and the rashifal prompt through FESTIVALS_BY_DATE (festivals.py); DATA.
    from astro_ai import festivals

    entries = festivals.FESTIVALS_BY_DATE[2027]["2027-11-04"]
    assert [e["slug"] for e in entries if e["slug"] == REG] == [REG]
    for day in ("2027-11-03", "2027-11-05"):
        assert day not in festivals.FESTIVALS_BY_DATE[2027] or not [
            e for e in festivals.FESTIVALS_BY_DATE[2027][day] if e["slug"] == REG]


def test_ch_the_hero_is_three_gold_ticks_and_one_dark_bar_to_scale_lying_across_only_the_middle_one(client):
    path = _STATIC / f"learn/{SLUG}/hero.svg"
    svg = path.read_text(encoding="utf-8")
    assert "<title" in svg and "<desc" in svg and 'role="img"' in svg
    assert 'id="title-ch27"' in svg and 'id="desc-ch27"' in svg and 'aria-labelledby="title-ch27 desc-ch27"' in svg
    nocomment = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    assert "Chhath Puja 2027" in svg and "Bhai" not in nocomment and "Diwali" not in nocomment and "Surya" not in nocomment
    assert "Arghya" not in nocomment and "Saptami" not in nocomment and "Friday" not in nocomment and "Skanda" not in nocomment
    assert "<text" not in svg and "<image" not in svg and "<circle" not in svg and "<ellipse" not in svg
    # The header comment says what the picture is NOT.
    header = re.search(r"<!--(.*?)-->", svg, flags=re.S).group(1)
    assert "states no date, time or verdict" in " ".join(header.split())
    visible = nocomment.lower()
    for word in ("flame", "lamp", "diya", "pot", "bath", "oil", "face", "figure", "star", "bow", "arrow", "deity", "text", "image",
                 "circle", "moon", "sun", "leaf", "grain", "wave", "thread", "knot", "idol", "bowl", "night", "disc", "river",
                 "pond", "water", "basket", "soop", "bamboo", "sugarcane", "offering", "fire", "ghat", "mountain", "hand", "sister"):
        assert not re.search(rf"\b{word}\b", visible), word
    # Palette: only the three brand colours.
    colours = {c.upper() for c in re.findall(r"#[0-9a-fA-F]{6}\b", visible)}
    assert colours == {"#C8A44D", "#140F1C", "#FAF6EF"}, colours
    # Geometry, derived rather than typed: THREE gold vertical ticks (three sunrises: Wednesday, Thursday, Friday) and one dark bar
    # that begins BETWEEN the first two and ends BETWEEN the last two (a span that holds exactly one sunrise, Thursday's, with margin
    # on both sides), TO SCALE: the tick spacing is one day (Wednesday's sunrise to Thursday's is 24.0123 h), so the bar's left edge
    # is the start's distance after Wednesday's sunrise and its right edge the end's.
    ticks = [tuple(map(float, m)) for m in re.findall(r'<path d="M(-?\d+\.?\d*) (-?\d+\.?\d*)L(-?\d+\.?\d*) (-?\d+\.?\d*)"', svg)]
    assert len(ticks) == 3 and len(re.findall(r"<path ", svg)) == 3
    for x1, y1, x2, y2 in ticks:
        assert x1 == x2 and y1 != y2  # vertical
    ticks.sort()
    (t1, ya1, _a, yb1), (t2, ya2, _b, yb2), (t3, ya3, _c, yb3) = ticks
    assert t1 < t2 < t3 and (ya1, yb1) == (ya2, yb2) == (ya3, yb3)  # the same span, side by side
    assert abs((t2 - t1) - (t3 - t2)) < 0.5  # one day apart, evenly
    assert (t1, t2, t3) == (70.0, 170.0, 270.0)  # the contract's x positions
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
    assert bx + bw < t3 - half - 10  # ... and short of the THIRD tick: only the middle tick is inside
    top, bottom = min(ya1, yb1), max(ya1, yb1)
    assert top < by and by + bh < bottom  # the bar sits inside the ticks' span
    assert bw > bh  # a bar, not a square or a disc
    assert f'rx="{bh / 2:g}"' in svg  # fully rounded ends
    # To scale, from the ephemeris: Wednesday's sunrise to the start is 12.97 h and to the end 39.07 h, at 100 px per 24.0123 h
    # (x about 124.0 and 232.7 with the ticks at 70, 170 and 270).
    start, end = _ch_bounds()
    day_px = t2 - t1
    rise_wed, rise_thu = _sun(_wed())[0], _sun(_thu_day())[0]
    day_s = (rise_thu - rise_wed).total_seconds()
    want_left = t1 + day_px * (start - rise_wed).total_seconds() / day_s
    want_right = t1 + day_px * (end - rise_wed).total_seconds() / day_s
    assert 12.5 < (start - rise_wed).total_seconds() / 3600 < 13.5 and 38.5 < (end - rise_wed).total_seconds() / 3600 < 39.5
    assert abs(day_s / 3600 - 24.0123) < 0.001 and abs(want_left - 124.0) < 0.2 and abs(want_right - 232.7) < 0.3
    assert abs(bx - want_left) <= 3 and abs(bx + bw - want_right) <= 3, (bx, want_left, bx + bw, want_right)
    # The bar lies across the middle tick only: Thursday's sunrise (one day, 100 px) is inside it, Wednesday's and Friday's are not.
    assert bx < t2 < bx + bw and not (bx < t1 < bx + bw) and not (bx < t3 < bx + bw)

    # Controls: a bar that starts at a tick, covers two ticks, or ends before the middle tick, would fail the checks above.
    def begins_ok(x):
        return t1 + half + 20 < x < t2 - half - 20

    def ends_ok(e):
        return t2 + half + 10 < e < t3 - half - 10

    assert begins_ok(bx) and not begins_ok(t1) and not begins_ok(t2) and not begins_ok(t2 + 10)
    assert ends_ok(bx + bw) and not ends_ok(t2) and not ends_ok(t3) and not ends_ok(bx + 10) and not ends_ok(t3 + bw)
    assert not (abs(t1 + day_px * 0.25 - want_left) <= 3) and not (abs(t1 + day_px * 1.0 - want_right) <= 3)
    assert not (abs(t1 + day_px * (start - rise_wed).total_seconds() / 86400 - want_left) > 3)  # 86400 s and 24.0123 h agree
    assert f"/static/learn/{SLUG}/hero.svg" in _page(client)
    assert client.get(f"/static/learn/{SLUG}/hero.svg").status_code == 200


def test_ch_the_corpus_has_no_source_for_the_festival_so_the_page_cites_drik_for_it():
    # The page asserts no rule of its own for the festival because knowledge/*.md has none: a zero for the TERMS, not the concept, and
    # data/ was ABSENT on the runner (no source book was present, so scripts/corpus_search.py --absent could not run and PROVES
    # NOTHING here): this is a word-bounded scan of the 11 knowledge/*.md files only. When a source lands this turns red and the
    # page's claim that it gives the Thursday as Drik's is to be revisited, not edited around.
    texts = [p.read_text(encoding="utf-8").lower() for p in sorted(_KNOWLEDGE.glob("*.md"))]
    assert len(texts) == 11
    whole = "\n".join(texts)
    for term in (r"\bchhath", r"\bchhathi", r"\bmaiya\b", r"\barghya", r"\busha\b", r"\bsandhya\b", r"\bnahay", r"\bnahai", r"\bkharna",
                 r"\bnirjala", r"\bthekua", r"\bsoop\b", r"\bsugarcane", r"\bskanda", r"\bsashti\b", r"\byamuna", r"\bdala\b",
                 r"\bparv\b", r"\bterai", r"\bbihar", r"\bjharkhand", r"\bpurvanchal", r"\bnepal", r"\bkartik\b", r"\bashwina?\b",
                 r"\bkshaya", r"\bdiwali", r"\bdeepavali", r"\bbhai\b", r"\bdooj\b", r"\bgovardhan", r"\bvrati\b", r"\bkharn"):
        assert not re.search(term, whole), term
    # "Surya" is on 9 lines (10 hits), all the Sun as a graha (grahas, numerology, vedic_reference's "Surya (Sun) Yogas") or the Surya
    # Namaskar audit (SOURCES, remedies): none is about a festival, a tithi or Shashthi, so the page does not use it.
    surya = [(p.name, n, ln.strip().lower()) for p in sorted(_KNOWLEDGE.glob("*.md"))
             for n, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1) if re.search(r"\bsurya\b", ln, re.I)]
    assert len(surya) == 9 and len(re.findall(r"\bsurya\b", whole)) == 10, (len(surya), len(re.findall(r"\bsurya\b", whole)))
    assert not [x for x in surya if re.search(r"chhath|arghya|festival|shashth|shashti|tithi|puja", x[2])]
    # Panchami is on TWO lines (L2133, Table 3's row, and L3117, an audit row for Basant Panchami) and "Shashti" on ONE (L2134): a
    # tithi classification, never a festival source. "Shashthi" is on THREE lines of the audit tables (L2982, L3016 and L3088):
    # Raman's "highly auspicious" for education against Rao's omission (CONTESTED), so the page never calls the Shashthi auspicious.
    ref = (_KNOWLEDGE / "vedic_reference.md").read_text(encoding="utf-8")
    ref_lines = ref.splitlines()
    assert [n for n, ln in enumerate(ref_lines, 1) if re.search(r"\bpanchami\b", ln, re.I)] == [2133, 3117]
    assert [n for n, ln in enumerate(ref_lines, 1) if re.search(r"\bshashti\b", ln, re.I)] == [2134]
    assert [n for n, ln in enumerate(ref_lines, 1) if re.search(r"\bshashthi\b", ln, re.I)] == [2982, 3016, 3088]
    assert len(re.findall(r"\bshashti\b", whole)) == 1 and len(re.findall(r"\bshashthi\b", whole)) == 3
    assert ref_lines[2132] == "| 5th | 20th | Panchami | Jupiter |" and ref_lines[2133] == "| 6th | 21st | Shashti | Venus |"
    assert "highly auspicious" in ref_lines[2981] and "CONTESTED" in ref_lines[2981]
    # "Saptami" is on FOUR lines (Table 3, the naming example, an audit line and the tables): never a festival.
    saptami = [n for n, ln in enumerate(ref_lines, 1) if re.search(r"\bsaptami\b", ln, re.I)]
    assert len(saptami) == 4 and 2135 in saptami and 2982 in saptami, saptami
    # "Kartika" is on exactly ONE line (L3111, three mentions in the Chaturmas row: a Raman marriage and house-building month list),
    # never for this day.
    assert len(re.findall(r"\bkartika\b", whole)) == 3 and len([ln for ln in whole.splitlines() if re.search(r"\bkartika\b", ln)]) == 1
    # Table 3, the sunrise rule, the 12 degree definition, the paksha-first naming and the amanta naming.
    assert "| 5th | 20th | Panchami | Jupiter |" in ref and "| 6th | 21st | Shashti | Venus |" in ref
    assert "Look at the sunrise to determine a Tithi." in ref and "a Tithi may span 2 civil days" in ref
    assert "paksha first, then tithi name" in ref and "tithis 1–15 are Shukla and\n16–30 Krishna" in ref
    assert "A tithi can exceed 24 hours" in ref and "changes by exactly 12°" in ref
    assert "AMANTA and SUKLANTA" in ref and "In\n> AMANTA, new months starts just after AMAVASYA" in ref
    # "Purnimanta" is in the corpus only in an editorial heading (L2406), an audit row (L2955) and the #2133 derived addendum (L3568+,
    # not a quoted source), never in a quoted source.
    assert len(re.findall(r"\bpurnimanta\b", whole)) == 3 and "**Purnimanta vs amanta is a real, sourced fork**" in ref
    # Controls: the scan does find terms that ARE there.
    assert any("tithi" in t for t in texts) and any("amanta" in t for t in texts) and any("panchami" in t for t in texts)
    assert re.search(r"\bpitru dosh\b", whole) and re.search(r"\bpitris\b", whole) and re.search(r"\bsuklanta\b", whole)
    assert re.search(r"\bsurya\b", whole) and re.search(r"\bshashthi\b", whole) and re.search(r"\bshashti\b", whole)


def test_ch_the_panchami_and_saptami_are_data_only_and_the_page_claims_no_chain_with_any_other_day(client):
    """The Shashthi starts the instant the Panchami ends and ends the instant the Saptami begins: DATA, derived by bisection, never
    printed. The page names Panchami once (the tithi at Wednesday's sunrise), names Saptami and Friday nowhere, and says nothing
    that links this day to Bhai Dooj, Diwali or any other (no chain: 'starts when ... ends' and its kin are pinned absent)."""
    wed, thu, fri = _wed(), _thu_day(), _fri()
    start, end = _ch_bounds()
    p_start, p_end = _bounds(_sun(wed)[0], _PANCHAMI)
    s_start, s_end = _bounds(_sun(fri)[0], _SAPTAMI)
    assert abs((p_end - start).total_seconds()) <= 2 and abs((s_start - end).total_seconds()) <= 2
    assert p_end.date() == wed and s_start.date() == thu and s_end.date() == fri + timedelta(days=1)
    assert p_end < _at(thu, 0) and s_start < _at(fri, 0) and s_end - s_start > timedelta(hours=26)
    # Friday's sunrise tithi is the Saptami, and Friday is the one weekday of the three days the page never names.
    assert _sunrise_idx(fri) == _SAPTAMI and fri.strftime("%A") == "Friday"
    # Bhai Dooj's Dwitiya ended on 31 October (2027), four days before this day: DATA, never printed ("four days", "Bhai Dooj" and
    # "Diwali" are banned; the registry gap is not a claim the corpus can source).
    from astro_ai.festival_registry import FESTIVALS

    bd_day = date.fromisoformat(next(f for f in FESTIVALS if f.slug == "bhai-dooj").dates[2027])
    assert (thu - bd_day).days == 4
    text, template, registry = _text(client), _visible_template_text(), _registry_text()
    for body in (text, template, registry):
        low = body.lower()
        assert "saptami" not in low and "friday" not in low and "bhai" not in low and "diwali" not in low
        assert "four days" not in low and "days after" not in low and "days before" not in low and "the day after" not in low
        for chain in ("starts when", "begins when", "ends when", "same instant", "the moment", "as the panchami", "after the panchami",
                      "before the saptami", "follows", "followed", "preceded", "the next tithi", "the previous tithi"):
            assert chain not in low, chain
    assert text.count("Panchami") == 1 == R2B.count("Panchami")
    # Controls: the chain words are what the checks look for, and a page that said them would be caught.
    for bad in ("The Shashthi starts when the Panchami ends.", "It ends the moment the Saptami begins.", "Friday’s sunrise is the Saptami.",
                "It is four days after Bhai Dooj."):
        assert CH_BAN.search(bad) or re.search(r"starts when|ends the moment|four days", bad), bad
