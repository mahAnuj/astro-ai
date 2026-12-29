# /discover report — 2026-12-29

Order followed: analyst data (`/tmp/measure/report.md` of 12-28, `gsc-band.json`, `ga4.json`, `leave-check.json`), `lessons.md`, `chief-guidance.md`; then `seo-growth` (foreground, 57 tool calls), then `product-manager` (foreground, 36 tool calls). I did neither role's work myself. I checked that #2345 exists, and that the two comments claimed on #1922 exist (2026-12-29T02:49Z seo-growth, 02:53Z product-manager).

## What the numbers say (analyst, 12-28, not re-derived)

- Organic Search is the real growth: sessions 811 vs 584 (+39%), engaged 425 vs 326. The headline +63% sessions is inflated by Direct, where 308 of 602 sessions sit in zero-engagement cohorts (Singapore, 224 sessions).
- 6-20 band: 124 pages, 36,650 impressions (63% of the total), weighted CTR 1.21%. 0 of the top 10 pages are in the top 5.
- Returning share fell to 8.4% from 11.0%.
- `/hi/rashifal` went from about 13 to about 340 impressions a day from 12-11 and to about 1,245 from 12-23. The cause is not determined, and it is Google-side.
- `lessons.md`: page-edit work has 15 MISS against 2 HIT, and the analyst counts 13 MISS and 0 clean HIT on page edits. Repeated QA-FAIL themes are regression (13), i18n (9), tests (5) and grounding (4).

## Filed this run

| # | Issue | Why |
|---|---|---|
| **#2345** (seo-growth, `growth`) | `/hi/rashifal` has no Latin-script name in its title or description, yet 91% (6,827 of 7,537) of its query-visible impressions are Latin-script queries, position 19-28 | `aaj ka rashifal` has 1,447 impressions at position 28.1, while the English `/rashifal` ranks 9.6 for bare "rashifal". The fix is one transliteration in the `<title>` and `<meta description>`. `scripts/verify_issue_evidence.py` passes. **Why this differs from the MISS pattern:** the MISSes were CTR rewrites of titles that already carried the query words, on pages at positions 6-9. This is a rank problem at position 22-28. **Caveat stated in the issue:** the page's unexplained rise confounds a page-level read, so the metric judges the `aaj ka rashifal` row, with guards on the Devanagari rows and page clicks. |

No other issue was filed (cap 30; filing few is deliberate). The comment on #1922 below is the only other output.

## Comment, not an issue

- **#1922 (gochar-2026), product-manager ruling:** keep the 2026 page at 200, no 301 on 01-01, no further title edit. Review the decision rule on 2027-01-15, with the successor `gochar-2027`'s impressions and clicks from 01-01 as the metric. Reasons:
  - the 2026 body states Jan-Jun 2027 dates that stay true;
  - the hero already links gochar-2027 (#1606);
  - the page earns about 15 clicks in 28 days;
  - 97 of its 443 query-visible impressions are chat fragments ("yes", "ha", "all", "1", "2") at position 1-5 with 0 clicks, so #1600's 1.5% CTR bar is partly unreachable by any snippet.
  - #1600 scores on 2026-12-30 and will probably read MISS.

## Where readers leave

- **Page:** `/learn/7th-lord-placement-marriage-guide`.
- **Numbers:** 4 of 70 sessions went on (6%), 2026-12-13 to 12-26, Direct left out. 66 left: 33 quickly, 33 after reading. `leave-check.json` `metric_line` target is at least 16% on at least 105 sessions.
- **Issue filed:** none. #2185 (the #2069 tool tips) already put a "Where is your 7th lord?" tip linking to `/kundli` straight after "In short". It deployed 12-25, so almost none of the window saw it, and it is unscored until 2027-01-25. Filing a second next-step now would confound it.
- **Next page in the file:** `/hi/rashifal` (4 of 103, 4%). #2318 merged 12-28 and makes every sign card a link to that sign's page. It is also unscored, so nothing was filed.

## Inbox: analyst "Search demand" and "Content opportunities", one line each

| Item | Outcome |
|---|---|
| Hindi-daily "rashifal" queries | Filed #2345. |
| Two pages rank for "rashifal" | **Not a defect.** Production `/rashifal` and `/hi/rashifal` each carry a self-canonical and reciprocal hreflang (`en-IN`, `hi-IN`, `x-default`). Google picking the Hindi variant is hreflang working. Nothing to merge or build. |
| 7th-lord, jupiter-in-10th, debilitated-sun, sade-sati-dates | Slices #2191, #2220, #2238 and #2176 shipped 12-25/26 and score 2027-01-25/26. A second edit would confound them, at single-digit clicks. Not filed. |
| "rashifal 2027" / "horoscope 2027" | Not visible in a 26% export, and both hubs were unknown to Google on 12-28. #2307 (indexing) is closed and owned that; the next step is indexing, not content. Revisit when impressions appear. |
| Holi 2027 (126 impressions, pos 23.5) | Not filed. `holi 2027` has 28 impressions at pos 13.6 and 0 clicks; the festival is 2027-03-22 and demand ramps in February. Another page edit is the MISS kind. **Revisit mid-February** from `gsc-page-daily`. |
| gochar-2026 vs gochar-2027 at year end | Specified as a no-build ruling on #1922 (above). |
| Makar Sankranti, Pongal, Vasant Panchami (Jan-Feb 2027) | Pages exist and are indexed (crawled 12-22, 12-22, 12-12). Nothing to file. |
| `rahu-in-vedic-astrology` | #1637 already covers it (scores 2027-01-01). |
| `the-9-grahas-overview` (552 impressions, pos 7.0, CTR 0.54%) | Not filed. Only 22 query-visible impressions, so no query to name, and it would be a MISS-kind edit. |
| Lohri / Uttarayan page | **Should not be built now.** The Lohri date is [UNSOURCED] (13 vs 14 Jan 2027, registry decision #1326), and a rival's date is not a source. A page started now would be indexed after the festival (makar-sankranti-2027 took 21 days to be crawled). No visible demand. Plan it for December 2027. |

## Rival step

16 pages fetched (AstroSage, Astrotalk, GaneshaSpeaks, Drik Panchang), all HTTP 200, no curl fallback needed. `gsc-query-page.json` `coverage_pct` = 26 (14,863 of 57,787 impressions, 2026-11-28 to 12-25). Our ten highest-impression queries, aggregated: rashifal 2,553; aaj ka rashifal 1,447; rashifal today 588; today rashifal 512; आज का राशिफल 314; jupiter in 10th house 229; rahu mahadasha ketu antardasha 186; राशिफल 176; today's rashi bhavishya 170; 7th lord 158. Six are daily-horoscope queries; the other four are `/learn` topics with no rival page in the fixed set, so daily, yearly, festival, panchang, muhurat and kundli pages were fetched.

**No `competitor-pattern` issue was filed.** Every gap was either something we already have or had no visible demand. Product-manager re-checked "kal ka rashifal", "tomorrow horoscope" and "weekly" in the query export and found only `aaj ka` variants, all on `/hi/rashifal`. The rival-set check that follows runs after this report.

## Rival gaps

| Rival | Page (URL) | Feature | Do we have it? (shubhagya.com URL or "no") | Buildable from knowledge/*.md? (file section, "structure only", or [UNSOURCED]) | Demand (our GSC impressions for the matching query and window, or "seasonal") | Disposition (filed #N, or "not filed: <one-line reason>") |
|---|---|---|---|---|---|---|
| AstroSage | https://www.astrosage.com/horoscope/daily-horoscope.asp | Daily page opens with a Moon-sign versus Sun-sign explainer and a Moon-sign calculator link; tomorrow, weekly and monthly links | /rashifal, /hi/rashifal (Moon-sign line and "don't know your Moon sign" link to the home-page form exist); no tomorrow, weekly or monthly page | structure only | rashifal 2,553 (2026-11-28..12-25); no visible query for weekly, monthly or tomorrow in the 26% view | not filed: no visible demand for tomorrow/weekly/monthly; the measured gap is rank, filed as #2345 |
| Astrotalk | https://astrotalk.com/horoscope/daily-horoscope | Four life-area sections (love, career, money, health), five-question FAQ, Hindi-version link | /rashifal/{rashi} has the four areas (#523); no FAQ on the hub | structure only | aaj ka rashifal 1,447; rashifal today 588 | not filed: no visible question-form query to answer; rank lever filed as #2345 |
| GaneshaSpeaks | https://www.ganeshaspeaks.com/horoscopes/daily-horoscope/ | Yesterday / Today / Tomorrow tabs and a sign-pair compatibility selector | no (no day tabs); /matching exists for pairs | structure only | rashifal today 588; today rashifal 512; no "kal ka rashifal" in the visible rows | not filed: no visible demand for yesterday/tomorrow |
| AstroSage | https://www.astrosage.com/2027/horoscope-2027.asp | Yearly page with an at-a-glance table, transit table with dates, six FAQs, per-sign "read in detail" links | https://shubhagya.com/rashifal/2027 (table, FAQ, per-sign pages, /rashifal/2027/planets) | structure only | seasonal; "rashifal 2027" not visible in the 26% view (page unknown to Google at 12-28) | not filed: we have it (#1920, #2307 closed) |
| Astrotalk | https://astrotalk.com/horoscope/yearly-horoscope | Twelve sign cards with date ranges, four-question FAQ, Hindi link | https://shubhagya.com/rashifal/2027 and https://shubhagya.com/hi/rashifal/2027 | structure only | seasonal | not filed: we have it |
| GaneshaSpeaks | https://www.ganeshaspeaks.com/horoscopes/yearly-horoscope/ | Yearly page with life-area links (love, health, money, career, education) | https://shubhagya.com/rashifal/2027 (life-area readings per sign, #1978 closed) | structure only | seasonal | not filed: we have it |
| Drik Panchang | https://www.drikpanchang.com/festivals/hindu-festivals.html | Festivals by Hindu month with an Amanta/Purnimanta switch; January lists Makar Sankranti, Thai Pongal, Pausha Putrada Ekadashi, Sakat Chauth, Shattila Ekadashi | https://shubhagya.com/festivals (names its convention); /learn/makar-sankranti-2027, /learn/pongal-2027; no page for the monthly Ekadashis or Sakat Chauth | structure only; monthly Ekadashis are outside the registry's inclusion rule (tests/festival_dates_expected.json late_year_note) | seasonal; 0 visible impressions for ekadashi or sakat queries | not filed: no visible demand and outside the registry's inclusion rule |
| AstroSage | https://www.astrosage.com/festival/ | Festival cards with images; Makar Sankranti card shows a 2016 date | no | structure only | seasonal | not filed: stale rival page, nothing to build |
| GaneshaSpeaks | https://www.ganeshaspeaks.com/festival-calendars/ | Month blocks Dec 2026 to Nov 2027 listing Lohri 14 Jan, Uttarayan 15 Jan, Makar Sankranti 15 Jan | Makar Sankranti only (/learn/makar-sankranti-2027); no Lohri or Uttarayan page | [UNSOURCED] for the Lohri date: Drik does not publish Lohri and two derivations disagree (13 vs 14 Jan 2027), per tests/festival_dates_expected.json | seasonal; 0 visible Lohri impressions; 16 days out, "late" | not filed: the Lohri date cannot be sourced (registry decision #1326); a rival's date is not a source |
| Drik Panchang | https://www.drikpanchang.com/calendars/indian/indiancalendar.html | Year calendar with year selector, category filters, Gregorian/lunar switch, PDF download, regional calendars | https://shubhagya.com/festivals (no PDF, no category filters) | structure only | seasonal; no visible query for a printable calendar | not filed: no visible demand |
| Drik Panchang | https://www.drikpanchang.com/muhurat/muhurat.html | Muhurat types: vivah, griha pravesh, vehicle purchase, property purchase | /muhurat/vivah, /muhurat/griha-pravesh, namkaran, vidyarambh, business; no vehicle or property | [UNSOURCED] unchecked: data/ is absent on this runner, so absence in the corpus cannot be shown | vehicle/property: 0 visible impressions | not filed: no visible demand and the corpus could not be searched |
| Astrotalk | https://astrotalk.com/panchang | Panchang with "What is Tithi / Nakshatra / Yog / Karan / Var" explainers and about 25 city links | https://shubhagya.com/panchang (city choice; no explainer headings found on the page) | structure only | /panchang/2026-12-02 102 impressions (rahu kaal queries, position 10.7), 0 clicks | not filed: the visible queries ask for a day's Rahu Kaal, not for definitions |
| AstroSage | https://www.astrosage.com/panchang/ | Yearly panchang page with links to Hora, Rahu Kalam, Choghadiya, Abhijit | https://shubhagya.com/panchang | structure only | see row above | not filed: nothing we lack with measured demand |
| AstroSage | https://www.astrosage.com/kundli/ | Free kundli form with mandatory birth time, North/South chart, optional sign-in | https://shubhagya.com/kundli (unknown-time handling and FAQ present) | structure only | kundali online 14, online kundali 10 | not filed: we have the form and the unknown-time path |
| Astrotalk | https://astrotalk.com/freekundli | Free kundli with optional birth time, FAQ on missing time, sample PDF | https://shubhagya.com/kundli | structure only | kundli online 9 | not filed: we have it; a PDF is a separate decision |
| GaneshaSpeaks | https://www.ganeshaspeaks.com/kundli/ | Free chart with a paid "Detailed Kundli Report" upgrade | no paid tier | n/a | n/a | not filed: pricing and upsell are the owner's undecided act #4 |

Blocked: none. All 16 fetches returned HTTP 200 through WebFetch; no curl fallback was needed.
Rival set changes: none to remove. AstroSage `/festival/` shows 2016 dates, so it is a weak source of current structure; keep it for the seasonal check but do not read dates from it.

## Social

**Not gathered.** Reddit, old.reddit, Quora and DuckDuckGo returned fetch refusals, 403 or a bot challenge. Bing returned only generic 2027 calendar pages with no r/vedicastrology hits. No social demand is inferred from that. The step has now been blocked on public fetches; a real social signal would need a search path that is not scraping, which this job does not have.

## Corpus

`data/` is absent on this runner, so no absence claim was made. Where a rule-shaped gap appeared (vehicle and property muhurat) it is reported as `[UNSOURCED, corpus not searchable]`, not as proven absence. No astrological claim was copied from a rival.

## Decided not to file, so it is not re-raised next week

1. **Any title, snippet or answer-first edit on a 6-20 band page** until the 12-25/26 slices score on 2027-01-25/26. Stacking edits confounds the score, and the record is 13 MISS and 0 clean HIT on page edits.
2. **Tomorrow, weekly and monthly horoscope pages:** two rivals have them, but our export shows no query for them. Revisit only if a "kal ka rashifal" or "weekly horoscope" row shows up.
3. **Merging or redirecting `/rashifal` and `/hi/rashifal`:** hreflang is correct and the split is working as intended.
4. **A 301 or title edit on gochar-2026:** ruled on #1922.
5. **Lohri, Uttarayan, monthly Ekadashi and Sakat Chauth pages:** unsourced date, outside the registry rule, and no demand.
6. **Direct-traffic automation and the 12-11 and 12-23 `/hi/rashifal` jump:** measured every run, with no code fix named and no measurement available to us.
7. **`the-9-grahas-overview`:** no query to name, MISS-kind edit.

## Gaps in this run (for the owner)

- No social signal for the second week running that depends on public fetch. This is a tooling limit, not a finding of no demand.
- Whether #2345 works is confounded by the unexplained `/hi/rashifal` rise. The issue says so and picks guard metrics.
- No chief-guidance row exists for `discover` or `product-manager`. The `seo-growth` row ("File 6-20 band page issues; one CTR test for gochar-2026") was read. I did not follow the first half. Every band page except two already has a shipped, unscored slice, and filing another would repeat the MISS pattern. The gochar-2026 CTR test is #1600's own score on 12-30.
