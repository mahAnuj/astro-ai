# Analyst report — 2026-12-25

**Windows.** W = 2026-11-25 → 2026-12-22 (28 days, last 3 days excluded). P = 2026-10-28 → 2026-11-24 (28 days). Every number below carries one of these unless it names its own. A "clean" scoring window starts on or after the deploy date (today − 31 = 2026-11-24).

**Coverage, read before any number.** GSC page mode: 100% of 49,703 impressions (`gsc-all.json`, `truncated: false`). GSC query mode: **21%** (10,668 of 49,703 impressions in `gsc-query-page.json`), a partial view, so nothing about the whole band is concluded from queries. GA4 landing × channel: 100% of 1,334 sessions (`ga4.json`, 231 rows, 159 landings, 139 distinct paths once query strings and trailing slashes fold; not truncated). GA4 cohorts: 101% (W) and 101% (P), not truncated. GA4 page-locations: 100% of 5,883 events. Index status: 252 of 252 URLs inspected, 0 errors. `gsc-discover.json`: 0 impressions and 0 clicks on all 28 days.

---

## 0. The answer

| | W (2026-11-25 → 12-22) | P (2026-10-28 → 11-24) | change |
|---|---:|---:|---:|
| GA4 sessions | 1,334 | 834 | **+500 (+60.0%)** |
| GA4 active users | 1,140 | 692 | +448 (+64.7%) |
| GA4 engaged sessions | 458 | 359 | +99 (+27.6%) |
| Engaged rate (engaged ÷ sessions) | 34.3% | 43.0% | **−8.7 pp** |
| GA4 engagement seconds | 96,149 | 101,451 | −5,302 (−5.2%) |
| GSC impressions (page-row sum) | 49,865 | 31,974 | **+55.9%** |
| GSC clicks (page-row sum) | 612 | 445 | +37.5% |
| Returning share of user-days (`ga4-trend.json`, both windows status ok, ≥ 50 user-days) | 8.8% (109 of 1,243) | 11.7% (91 of 775) | **−2.9 pp, down** |

- **Organic Search is the real growth:** 770 sessions vs 542 (+228, +42.1%), engaged 398 vs 304 (+30.9%), engaged rate 51.7% vs 56.1%.
- **Direct is mostly not growth** (first run with both windows, #2099): Direct 551 sessions vs 287 (+264, +92.0%), engaged 55 vs 54. **262 of 551 (47.6%) sit in 3 cohorts of ≥ 20 sessions at 0% engagement in W, against 69 of 287 (24.0%) in P: +23.5 pp.** 193 of the +264 extra Direct sessions are in those flagged cohorts (73%). Both shares are lower bounds (203 W and 132 P Direct sessions are in cohorts under 20 sessions and not judged). Organic Search has 0 flagged sessions in both windows. Detail in §4.1.
- **Sessions with the flagged Direct cohorts removed** (lower-bound adjustment): 1,072 vs 765 (+307, +40.1%); engaged rate 42.7% (458 of 1,072) vs 46.9% (359 of 765). The site's engaged-rate drop is mostly the flagged Direct cohorts, not a worse experience for readers.
- **New search surface:** `/hi/rashifal` 4,235 impressions, 46 clicks, position 30.4 in W, from 14 impressions and 0 clicks in P. Its daily impressions step from 19 (2026-12-10) to 347 (12-11) and hold 265–483 a day after. The site's daily average position jumps from 6.8 (12-10) to 11.2 (12-11) for that reason: a new low-position surface, not a ranking loss.
- **Excluding `/hi/rashifal`:** impressions 45,630 vs 31,960 (+42.8%), clicks 566 vs 445 (+27.2%).
- **Open decay, tracked (#2074):** excluding `/hi/rashifal`, impressions a day run 1,633 (11-25..12-04) → 1,778 (12-05..12-14) → 1,441 (12-15..12-22), clicks a day 20.3 → 23.2 → 16.4. The last four days read 1,526 / 1,530 / 1,638 / 1,733 against 1,264–1,285 on 12-15..12-18, so the dip may be ending; four days is not a trend. `/learn/sade-sati/` is the sharpest single fall (§5).
- **Against OBJECTIVE.md ("ten highest-impression queries from the 6–20 band into the top 5"):** this export is by page, so I score pages. **1 of the 10 highest-impression pages is at position ≤ 5.0** (`gochar-2026`, 3.8); `career-during-sade-sati` (5.2) misses by 0.2. 0 of the 10 highest-opportunity band pages is in the top 5 (§1).
- **Scoring this run:** nothing new is clean today. #2163 got its one pending note; #2099 is MET (§2). Every other closed issue with a traffic `thesis:` is scored or pending with a timer.

---

## 1. The 6–20 position band against OBJECTIVE.md

`gsc-band.json`, W, page dimension, `coverage_pct` 100 for the fetch; **emitted 122 rows = 35,267 impressions = 71% of the property's 49,703** (quote the emitted figures for a band list). A page's `position` is its average across its queries, not any one query's.

| band summary (W) | pages | impressions | clicks | CTR |
|---|---:|---:|---:|---:|
| Band pages (position 6–20, `gsc-band.json`) | 122 | 35,267 | 458 | 1.30% (impression-weighted position 7.64) |

All pages in `gsc-all.json` by position (W, 165 rows, 49,865 impressions):

| position | pages | impressions | clicks |
|---|---:|---:|---:|
| ≤ 5.0 | 16 | 6,467 | 40 |
| 5.0–10 | 114 | 35,378 | 503 |
| 10–20 | 23 | 3,704 | 22 |
| > 20 | 12 | 4,316 | 47 (of which `/hi/rashifal` 4,235 / 46) |

Top 12 of the band by `impressions × achievable CTR gain` (`band_opportunity`), W:

| page | impressions | clicks | CTR | position | opportunity | change vs P |
|---|---:|---:|---:|---:|---:|---|
| `/learn/7th-lord-placement-marriage-guide/` | 5,943 | 93 | 1.56% | 7.2 | 263.6 | impressions ×3.3 (1,827), clicks 20 → 93 |
| `/learn/jupiter-in-10th-house-career/` | 3,760 | 42 | 1.12% | 6.8 | 183.6 | impressions +58% (2,379), clicks 29 → 42 |
| `/learn/planets-in-7th-house-marriage/` | 2,576 | 13 | 0.50% | 6.5 | 141.6 | impressions +58% (1,634), clicks 16 → 13 |
| `/learn/sade-sati/` | 1,854 | 9 | 0.49% | 13.2 | 102.2 | position 6.8 → 13.2, clicks 17 → 9 |
| `/learn/debilitated-sun-career/` | 1,648 | 13 | 0.79% | 6.6 | 85.9 | impressions −40% (2,738), clicks 18 → 13 |
| `/learn/panch-mahapurush-yoga/` | 1,232 | 6 | 0.49% | 7.8 | 67.9 | impressions +11% (1,114), clicks 16 → 6 |
| `/learn/rahu-mahadasha-ketu-antardasha/` | 1,729 | 37 | 2.14% | 7.2 | 66.7 | impressions −44% (3,076), clicks 57 → 37 |
| `/learn/saturn-in-10th-house-career/` | 1,330 | 29 | 2.18% | 6.3 | 50.8 | impressions ×2.3 (571), clicks 9 → 29 |
| `/muhurat/griha-pravesh` | 1,366 | 32 | 2.34% | 6.9 | 50.0 | impressions ×2.4 (571), clicks 25 → 32 |
| `/learn/rahu-mahadasha-career-problems/` | 1,142 | 21 | 1.84% | 6.0 | 47.5 | impressions −6%, clicks 22 → 21 |
| `/learn/sun-mahadasha/` | 776 | 11 | 1.42% | 6.8 | 35.6 | impressions +46% (533), clicks 13 → 11 |
| `/learn/sun-in-10th-house-career/` | 718 | 8 | 1.11% | 6.1 | 35.1 | not read |

Queries behind the biggest rows, `gsc-query-page.json`, W, **21% coverage, partial**:

| query | serving page | impressions | clicks | position |
|---|---|---:|---:|---:|
| jupiter in 10th house | `jupiter-in-10th-house-career` | 286 | 1 | 8.1 |
| rahu mahadasha ketu antardasha | `rahu-mahadasha-ketu-antardasha` | 168 | 7 | 7.5 |
| 7th house lord saturn in 12th house spouse | `7th-lord-placement-marriage-guide` | 148 | 0 | 8.5 |
| 7th lord | `7th-lord-placement-marriage-guide` | 105 | 0 | 8.4 |
| guru in 10th house | `jupiter-in-10th-house-career` | 100 | 0 | 8.0 |
| jupiter 10th house | `jupiter-in-10th-house-career` | 72 | 0 | 9.2 |
| 10th lord in 6th house | `10th-lord-in-6th-house-career` | 66 | 1 | 7.6 |

Read: the band is where the clicks are (503 of 612 W clicks come from pages at 5–10). The pages with the most to gain are the ones with ≥ 1,000 impressions and CTR under 1% at position 6–8: `planets-in-7th-house-marriage` 0.50%, `panch-mahapurush-yoga` 0.49%, `debilitated-sun-career` 0.79%, `sade-sati` 0.49%. Their band peers at the same position sit at 1.56% to 2.34% (`7th-lord`, `rahu-mahadasha-ketu-antardasha`, `saturn-in-10th`, `griha-pravesh`). Whether that gap is a title and snippet problem or a query-mix problem cannot be settled from a 21% query view.

---

## 2. Post-ship scoring

Closed in the last 45 days with a `thesis:` and a `metric:` that reads a traffic or analytics surface. Window rule applied: clean means the window starts on or after the deploy date. The fetch reads one trailing 28-day window and cannot split a page at its deploy date (#490).

### Posted this run

| issue | what | where |
|---|---|---|
| **#2163** `/hi/rashifal` 12 readings in the HTML (PR #2165 merged 2026-12-24 19:33Z; `/health` build_sha `545f94ba` contains it) | **pending, scoreable from 2027-01-24** (first clean window 2026-12-25 → 2027-01-21). Baseline W: 4,235 impressions, 46 clicks, position 30.4; the 12 days 12-11 → 12-22 hold 4,059 impressions (about 338 a day) and 45 clicks. Bar: position ≤ 20 and ≥ 200 clicks in the 28 days after live. **Confound named on the issue:** Google's last crawl of the page is 2026-12-10 and it changed 12-24, so Google still serves the old copy until it re-crawls. | #2163, one comment (a first draft carried a wrong impression sum, 4,157, and was corrected in place the same run) |
| **#2099** previous-window cohort export (PR #2150) | **MET.** Automated share of Direct, both windows, with the change in points (§0 and §4.1). Pass bar was "both numbers with their windows in `measurements/<date>.md` within 7 days of deploy". | #2099, one comment |

### Already scored earlier, verdict unchanged, not re-posted

| issue | verdict | note |
|---|---|---|
| #835 | MISS on the clicks bar; position held | `debilitated-sun-career` impressions are −40% vs P this run, clicks 18 → 13 (§5) |
| #1072, #1073, #1074, #1075 | MISS (all four) | content edits to ranking pages moved nothing measurable; this run's page rows agree: `rahu-mahadasha-ketu-antardasha` clicks 57 → 37, `jupiter-in-10th-house-career` impressions up but CTR 1.12% (#1073's bar was ≥ 4 clicks on its query rows; the page itself is +13 clicks, from more impressions, not a better CTR) |
| #1322, #1325 | MISS | `/muhurat/griha-pravesh` position 6.9 (P 6.4), CTR 2.34%; the bar was position ≤ 5.0 with CTR ≥ 5.9% |
| #1336 | MISS | 0 share-URL landings against a floor of 10 |
| #1065, #1066, #1093 | MISS | #1066 `city=` 31 events again in W (29 on `/panchang`), #1093 `email=` 1 event again; both windows still hold the later fixes' deploys, so no new verdict |
| #1071 (guard half) | MET | `gochar-2026` position 3.8 in W, better than the ≤ 7.2 guard. Primary half pending to 2027-02-28 |
| #1115, #1205, #1432, #1436, #1437, #1448, #1534, #953 and the other measurement wirings | MET or PARTIAL as posted | every export in the list at the top of this task exists in this run |

**Misses stay as prominent as hits.** The posted verdicts I re-read on the issues this run for ships whose metric is a traffic number are 8 MISS: edits to pages that already rank (#835, #1072, #1073, #1074, #1075) and the muhurat-finder changes (#1322, #1325, #1336). The only traffic-metric half I found MET this run is #1071's guard (`gochar-2026` stays at position 3.8). I did not recount hits from the earlier lessons file, so I make no ratio claim.

### Pending, one note each already on the issue (timers written, 19 lines)

| issue | scoreable from | metric (short) | read this run |
|---|---|---|---|
| #1070, #1430 | 2026-12-25 | analytics umbrella / per its note | #1070 blocked on unregistered custom dimensions (#1834) |
| #1017 | 2026-12-26 | muhurat finder, 28 days after the last slice (PR #1342, 2026-11-25 14:10Z) | **not clean today**: W starts 2026-11-25, the deploy day. `/muhurat/griha-pravesh` W: 1,366 impressions, 32 clicks, position 6.9, 55 GA4 sessions, 41 engaged (75%), 63 s |
| #1600 | 2026-12-30 | `gochar-2026` CTR 0.81% → ≥ 1.5% on ≥ 1,000 impressions, position ±1.5 of 4.7 | **early look, not a score:** W CTR 0.37% (19 clicks on 5,200 impressions) at position 3.8; P 0.73% (27 on 3,675) at 4.8. The window holds the 2026-11-29 deploy and the year-end falloff; #1922 tracks it |
| #1606 | 2026-12-30 | `gochar-2027` crawled and indexed within 28 days, impressions > 0 next window | `index-status.json`: "Submitted and indexed", last crawl 2026-12-13; **145 impressions in W** (first appearing 12-13, 5–32 a day after) |
| #1634, #1637 | 2027-01-01 | per their notes | |
| #1771 | 2027-01-09 | `watch.q.events` = 0 from a window starting after 2026-12-09 | **not scoreable**: W holds the deploy, the export has no date; 142 `q=` events on `/ask`. Filed #2179 |
| #1748, #1905 | 2027-01-11 | `makar-sankranti-2027` crawled by 2027-01-10 | structural half already reads true: indexed, crawled 2026-12-22, 2 impressions |
| #1861, #1898 | 2027-01-15 | sign-ins | see §4.7 |
| #1912 | 2027-01-18 | `watch.email.events` = 0 from a window starting after 2026-12-18 | W shows 1 `email=` event; W starts before the deploy, so it does not count |
| #1969 | 2027-01-19 | mobile engagement on `/learn/rashifal-2027/` | likely unscoreable: 6 impressions in W |
| **#2163** | **2027-01-24** | see above | new this run |
| #1639, #1690, #1926 | 2027-01-31 | window 2027-01-01..01-28 | seasonal, cannot be scored earlier. `pongal-2027` 5 and `makar-sankranti-2027` 2 impressions in W |
| #1571, #1071 (primary) | 2027-02-28 | `gochar-2027` ≥ 300 impressions at position ≤ 10 in the window ending 2027-02-25 | 145 impressions already in W, not the window |

---

## 3. Confounds, before any delta

| confound | what I found |
|---|---|
| Concurrent ships in W | 495 commits on `origin/main` since 2026-11-25, almost all measurement, QA follow-up and festival-registry slices. Ones that touch search surfaces: gochar-2026 Moon-sign title (#1602, 11-29), ten `/learn` seo_titles ≤ 60 chars (#1985), Rashifal 2027 hubs and links from `gochar-2026` and `sade-sati` (#2060, 12-21), width/height on thumbnails (#1998), `/hi/rashifal` HTML (#2165, 12-24). **No single ship can be credited with a W movement**, so the page-level deltas in §1 and §5 are associations. |
| Seasonality | `gochar-2026` is a year-bound page (2026 transits) and its demand ends with the year; year-end and Sade Sati queries are calendar-driven. The 1.56× rise in impressions may be partly seasonal; I cannot separate it from the ships. |
| Was the page working? | `/health` ok at `545f94ba`. `verify-production.yml`: last 60 runs (2026-12-20 05:15Z → 12-24 23:48Z) 57 success, 2 failure (2026-12-20 13:22Z, 2026-12-21 04:27Z), 1 cancelled (2026-12-24 10:27Z). I did not read the failure logs this run, so I do not state their cause. `llm-usage.json` (7 days to 2026-12-25): 0 fallbacks, 0 HTTP 5xx (6 of 7 days recorded). |
| Sample size | 612 clicks and 1,334 sessions in 28 days. A page with fewer than about 30 sessions or a query with fewer than about 50 impressions carries no conclusion. Direct-cohort shares are lower bounds. |
| Automated traffic | 47.6% of Direct is flagged (§0). It inflates sessions, depresses engaged rate and lands on the same few `/learn` pages. |
| GSC lag | the last three GSC days are excluded; the last four days in the window are still moving. |

---

## 4. The owner's levers

### 4.1 Growth

Previous-window comparison, W vs P (§0 has the headline). Sources: `ga4-trend.json`, `gsc-trend-page.json`, `ga4-daily.json`, `ga4-anomalies.json`, `gsc-discover.json`.

| channel (GA4 sessions) | W | P | change | engaged W / P |
|---|---:|---:|---:|---:|
| Organic Search | 770 | 542 | +228 (+42.1%) | 398 / 304 |
| Direct | 551 | 287 | +264 (+92.0%) | 55 / 54 |
| AI Assistant | 8 | 5 | +3 | 4 / 1 |
| Unassigned | 4 | 1 | +3 | 0 / 0 |
| Referral | 2 | 0 | +2 (new) | 0 / 0 |
| Organic Social | 1 | 0 | +1 (new) | 1 / 0 |

Automated share of Direct, both windows (`ga4-cohorts.json`, `ga4-cohorts-prev.json`, cohorts of ≥ 20 sessions at 0% engagement):

| | W 2026-11-25 → 12-22 | P 2026-10-28 → 11-24 | change |
|---|---:|---:|---:|
| Direct sessions | 551 | 287 | +264 |
| In flagged cohorts | 262 (47.6%) | 69 (24.0%) | **+23.5 pp** |
| Not flagged | 289 | 218 | +71 (+32.6%) |
| Flagged cohorts | Chrome/desktop/Singapore **207**, Android Webview/mobile/China 35, Chrome/desktop/China 20 | (not set)/desktop/United States 24, Android Webview/mobile/China 24, Chrome/desktop/Singapore 21 | the Singapore cohort alone is 10× larger |

The flag is a cohort property, not proof of automation. Direct is not reported as growth. Where Organic Search comes from: India 418, United States 168, Canada 12, Malaysia 10, Australia 9 sessions in W (cohort rows, top 50 of 190 only, so partial) vs India 301, United States 92, Indonesia 25, Canada 16 in P.

Which page groups drive the change (GSC, W vs P): `7th-lord-placement-marriage-guide` +4,116 impressions, `/hi/rashifal` +4,221, `gochar-2026` +1,525, `jupiter-in-10th-house-career` +1,381, `planets-in-7th-house-marriage` +942, `saturn-in-10th-house-career` +759, `griha-pravesh` +795. Falls: `rahu-mahadasha-ketu-antardasha` −1,347, `debilitated-sun-career` −1,090. **Seasonal vs structural:** the growth in impressions is structural in the sense that it comes from more pages and queries appearing (165 page rows in W vs 141 in P), plus one new surface (`/hi/rashifal`). Whether it persists cannot be said from two windows.

Daily spike check (`ga4-anomalies.json`: rule active users ≥ max(2 × median, median + 10, 15); median 41; **`spikes`: none**). Every day in `watch` (≥ median + 10), source named:

| date | active users | top source / landing | engagement | GSC clicks that day | read |
|---|---:|---|---|---:|---|
| 2026-12-05 | 62 | google / organic → `jupiter-in-10th-house-career` (5) | 15 of 45 sessions zero engagement; Chrome/desktop/Singapore 8 | 29 | mixed; Discover 0 |
| 2026-12-06 | 52 | google / organic → `saturn-in-10th-house-career` (5) | engaged 37%, 93.6 s, mostly India mobile | 27 | real readers |
| 2026-12-08 | 60 | (direct) → `planets-in-7th-house-marriage` (5) | 20 of 55 zero engagement; Singapore 8, United States 7, China 3 | 31 | mixed, partly automated |
| 2026-12-11 | 52 | google / organic → `7th-lord-placement-marriage-guide` (7) | **30 of 48 zero engagement**; Singapore 16 | 23 | mostly automated; the day `/hi/rashifal` appears |
| 2026-12-15 | 67 | (direct) → `7th-lord-placement-marriage-guide` (11) | 18 of 56 zero engagement; Singapore 14 | 24 | mixed, partly automated |
| 2026-12-16 | 51 | google / organic → `7th-lord-placement-marriage-guide` (8) | **26 of 39 zero engagement**; Singapore 12 | 21 | mostly automated |
| 2026-12-22 | 60 | (direct) → `sade-sati` (9) | 18 of 48 zero engagement; Singapore 6, China 5 | 24 | mixed, partly automated |

Discover: 0 impressions and 0 clicks on every day of W (`gsc-discover.json`), so no watch day is Discover. **None of these seven days is growth**; each is a mix of real readers and the Singapore / China zero-engagement cohorts, and 12-11 and 12-16 are mostly the latter. Note the anomaly explainer labels some of the zero-engagement sessions "google / organic"; Search Console clicks that day are flat (21–31), so those organic labels are not matched by clicks.

Returning users: `ga4-trend.json` 8.8% (109 of 1,243 user-days) W vs 11.7% (91 of 775) P, **−2.9 pp, down** (both status ok, ≥ 50 user-days). `ga4-daily.json` reports 9.1% for the same W (different denominator: daily active users, not `active_user_days`); I use the trend file for the two-window comparison.

`admin_sessions`: 0 on all 28 days of W (`ga4-daily.json`, `admin_status` ok). No internal-traffic leak since 2026-11-12.

### 4.2 Where time is spent (`verify-first.json`, `ga4.json`; W)

GA4 totals W: 1,336 rows-sessions, 457 engaged (34.2%), 96,149 engagement seconds = **72.0 s a session**. Top pages by engaged sessions:

| page | sessions | engaged | engaged rate | avg engagement | GSC impressions / position |
|---|---:|---:|---:|---:|---|
| `/learn/7th-lord-placement-marriage-guide` | 132 | 51 | 39% | 71 s | 5,943 / 7.2 |
| `/` | 90 | 46 | 51% | 186 s | 319 / 6.3 |
| `/muhurat/griha-pravesh` | 55 | 41 | **75%** | 63 s | 1,366 / 6.9 |
| `/learn/jupiter-in-10th-house-career` | 53 | 27 | 51% | 106 s | 3,760 / 6.8 |
| `/hi/rashifal` | 38 | 23 | 61% | **26 s** | 4,235 / 30.4 |
| `/learn/rahu-mahadasha-ketu-antardasha` | 44 | 20 | 45% | 153 s | 1,729 / 7.2 |
| `/learn/career-during-sade-sati` | 41 | 20 | 49% | 192 s | 1,640 / 5.2 |
| `/panchang` | 30 | 13 | 43% | 61 s | 0 matched (see below) |
| `/learn/debilitated-sun-career` | 19 | 12 | 63% | 159 s | 1,648 / 6.6 |
| `/learn/10th-lord-in-6th-house-career` | 26 | 12 | 46% | 89 s | 936 / 6.7 |

- Time is spent on the `/learn` pages that rank and on `/muhurat/griha-pravesh` (75% engaged, the best rate among pages with ≥ 50 sessions). The home page holds readers longest (186 s) and has 62 of 90 sessions from Direct.
- `/hi/rashifal`: 61% engaged but only 26 s average. The page that people searched "rashifal" for, before #2165, had 12 buttons and no readings; 26 s is consistent with a tap-and-leave visit. Whether #2165 changes that is #2163's score.
- `/panchang` has 30 Organic Search sessions in GA4 and **no `/panchang` row in `gsc-all.json`**; the dated `/panchang/YYYY-MM-DD` URLs carry the impressions (for example 2026-12-02: 139 impressions, 1 click, position 10.3). Why organic sessions land on the undated page while Google lists the dated ones is **not determined** from these files.
- Tool funnels visible in `ga4-events.json` W: `tool_submitted` 240, `ask_answered` 106, `kundli_generated` 64, `muhurat_searched` 48, `cta_click` 32, `share` 27, `numerology_completed` 7, `dosha_check_completed` 4, `matching_completed` 4, `subscribe_completed` 1, `tool_error` 1 (all event counts, not sessions). Of 1,334 sessions, 240 `tool_submitted` events is not 240 users. `cta_click` top routes: `chronic-health-issues-kundli` → `/` 5, `name-numerology-explained` → `/numerology` 4, `rahu-mahadasha-ketu-antardasha` → `/dasha` 3. Open: #2069 (75% of sessions land on `/learn`, 3.0% reach a tool).
- Short-stay landings with ≥ 20 sessions and engaged rate under 30% (`ga4.json` + `ga4-journeys.json`), classed:

| landing | sessions (engaged) | Direct | Organic Search | class |
|---|---:|---:|---:|---|
| `/learn/planets-in-7th-house-marriage` | 50 (9, 18%) | 38 (3) | 12 (6) | **automated Direct**, not broken: organic arrivals engage at 50% |
| `/learn/gochar-2026-planetary-transits` | 40 (6, 15%) | 23 (1) | 17 (5) | **automated Direct**; organic 29% is weak but the sample is 17 |
| `/learn/rahu-mahadasha-career-problems` | 35 (8, 23%) | 11 (0) | 24 (8) | mostly automated Direct; organic 33% |
| `/learn/sade-sati` | 25 (7, 28%) | 14 (0) | 11 (7) | automated Direct; organic 64% |

None looks broken: the journeys file shows scrolls and a few tool events on these landings, and the organic arrivals on the same URLs engage. The low engaged rates are the Direct cohorts of §4.1.

### 4.3 Errors

| source | read |
|---|---|
| `llm-usage.json` (7 days to 2026-12-25) | 147 calls, 117 cache hits (**79%**), 30 misses, 97,582 input + 17,028 output tokens, **0 fallbacks**, **0 HTTP 5xx** (6 of 7 days recorded) |
| by route | `natal` 99 calls, 91% hit, 6,685 tokens per measured call (8 measured); `rashifal` 26 calls, 100% hit, tokens not measured on cache hits; `ask` 19 calls, 0% hit, 2,021 tokens/call; `today` 3 calls, 0% hit, 1,896 tokens/call |
| peak day | 2026-12-20: 46,032 measured tokens against the ~200,000 TPD ceiling (23%); peak model-day 32,474 on `openai/gpt-oss-20b` |
| `verify-production.yml` | last 60 runs: 57 success, 2 failure, 1 cancelled; causes not read this run (see §3) |
| GA4 `tool_error` | 1 event in W; the tool is not attributable (custom dimension unregistered) |
| Tracking | no route has errors or fallbacks, so none needs an issue. `ask` at 0% hit rate is by design (personal question). |

### 4.4 Search demand (`gsc-query-page.json` 21% of impressions; `gsc-all.json` page-level 100%)

| theme | impressions W (visible) | position | serving page | read |
|---|---:|---:|---|---|
| "rashifal", "aaj ka rashifal", "today rashifal", "rashifal today", "आज का राशिफल", "राशिफल", "rashi bhavishya", "horoscope in hindi" | 3,246 of the page's 4,235 | 25.6 – 48.1 | `/hi/rashifal` (46 clicks) | the largest unmet demand on the site: "rashifal" 1,589 impressions, 22 clicks, position 25.6; "aaj ka rashifal" 664, 3, 36.0; "today rashifal" 282, 3, 31.7. The page exists and ranks on page 3–4; **no new page**. #2163 is the open work. |
| "jupiter in 10th house", "guru in 10th house", "jupiter 10th house" | 458 | 8.0 – 9.2 | `jupiter-in-10th-house-career` | 1 click on 286 impressions for the head query |
| "7th lord", "7th house lord saturn in 12th house spouse", "7th lord in 7th house spouse meeting" | 314 | 8.4 – 9.3 | `7th-lord-placement-marriage-guide` | 0–1 clicks per query |
| "rahu mahadasha ketu antardasha" (+ "…effects", "what happens in …") | 269 | 7.5 – 9.2 | `rahu-mahadasha-ketu-antardasha` | 9 clicks; the page fell 3,076 → 1,729 impressions (#1791) |
| "sun debilitated in which sign" / "sun debilitated sign" | 89 | 8.2 – 9.0 | `debilitated-sun-career` | 0 clicks (#835 MISS) |
| "aries sade sati start and end date" | 53 | 10.2 | `sade-sati` | 0 clicks; open #2176 |
| "after how many years sade sati comes", "next sade sati", "sade sati periods" | 107 | 21 – 59 | `sade-sati` | far off page one |
| "moon gochar 2026" | 50 | 9.6 | `gochar-2026-planetary-transits` | 0 clicks |

**Queries with no page:** none found in the visible 21%. Every visible query maps to an existing page, so the gap is rank, not coverage; I propose no page. Cannibalisation risk: `/hi/rashifal` and `/rashifal/*` both match "rashifal"; do not add a third page.

### 4.5 Content opportunities (festival dates from `festival_registry.py`, next 8 weeks to 2027-02-19)

| date | festival | page | state in `index-status.json` |
|---|---|---|---|
| 2027-01-15 | Makar Sankranti | `/learn/makar-sankranti-2027/` | indexed, last crawl 2026-12-22, 2 impressions in W |
| 2027-01-15 | Pongal | `/learn/pongal-2027/` | indexed, last crawl 2026-12-22, 5 impressions in W |
| 2027-02-11 | Vasant Panchami | `/learn/vasant-panchami-2027/` | indexed, last crawl 2026-12-12, changed 12-15, 26 impressions in W |

The registry holds only these three dated rows in the window; all three have a page. Dates are as `festival_registry.py` records them (its own attribution); other observances in the window (ekadashis and the like) are not in the registry and I did not verify any date for them.

**Annual pages whose year is ending:** `gochar-2026` (5,200 impressions W, position 3.8, 6 days of 2026 left; its daily impressions climbed to 269 on 12-22 at position 2.8 as the year-end approached) and its successor `gochar-2027` (145 impressions W, indexed, crawled 12-13). `rashifal-2027` hubs: `/learn/rashifal-2027/` 6 impressions, `/hi/learn/rashifal-2027/` 0, both indexed. **Not indexed with "2027" in the path:** 22 of the 51 not-indexed URLs; `request_indexing` leads with `bhai-dooj-2027`, `chhath-puja-2027`, `devuthani-ekadashi-2027`, `dhanteras-2027` (all "URL is unknown to Google") and `ganesh-chaturthi-2027` (discovered, not indexed). Tracked by #2048 and #1636.

### 4.6 Index status (`index-status.json`, generated 2026-12-25T01:28Z; 252 inspected, 0 errors, quota 252 of 2,000)

| read | count |
|---|---:|
| Submitted and indexed | 201 |
| Crawled – currently not indexed | 25 |
| Discovered – currently not indexed | 12 |
| URL unknown to Google | 14 |
| **Not indexed, total** | **51** (10 with impressions in W; 22 carry "2027") |
| Changed after Google's last crawl (`stale_in_index`) | 180 |

Not indexed, ranked by W impressions: `2nd-lord-placement-wealth-guide` 57 (P 74), `venus-remedies` 48 (P 36), `budha-mercury-in-vedic-astrology` 38 (P 32), `second-marriage-yoga-kundli` 23 (P 18), `chandra-moon-remedies` 16, `11th-lord-placement-gains-guide` 15, `love-vs-arranged-marriage-kundli` 14, `ashlesha-nakshatra` 12. Tracked by #2070 and #1636.

**Stale on the highest-value pages:** `/hi/rashifal` last crawled 2026-12-10, changed 12-24 (Google still serves the pre-#2165 copy); `sade-sati` crawled 12-10, changed 12-15; `jupiter-in-10th-house-career` crawled 12-11, changed 12-15; `gochar-2027` crawled 12-13, changed 12-16. `7th-lord-placement-marriage-guide` (the top page) was re-crawled 2026-12-23 after its 12-15 change and is not stale. The `sade-sati` fall begins 12-14, the day before its content changed and four days after its last crawl; the cause is not determined.

### 4.7 The exports wired 2026-12-08, and 2026-12-24

| export | read |
|---|---|
| `gsc-query-page.json` (#1432) | the serving page beside each query in §1 and §4.4; 21% of impressions |
| `gsc-page-daily.json` (#953) | dates the `/hi/rashifal` onset to **2026-12-11** (19 → 347 impressions in one day) and the `sade-sati` collapse: 12-11..12-13 about 86 a day (88, 81, 88), 12-14 37, 12-15 23, 12-16 13, 12-17 6, then 6–16 a day to 12-22 (8-day mean 11.3); position 4.3–8.8 on 12-11..12-16, then 14–26 on 12-17..12-22. `7th-lord` runs 179–293 impressions a day from 12-04, with no single-day step. |
| `ga4-page-locations.json` (#1237) | **472 of 5,883 events (8.0%)** carry a query string in `page_location`; `q=` **142** (all on `/ask`), `city=` **31** (29 on `/panchang`), `email=` **1** (on `/`), `token=` 0. W holds the deploys of #1771 (12-09) and #1912 (12-18), the export has no date column, so I cannot say whether any of these leaked after a fix. **#2179 filed** (the gap was in the last three reports with no open issue). |
| `ga4-journeys.json` (#1534) | used in §4.2; `tool`, `event_type`, `mode` splits all "unregistered" (GA4 HTTP 400) |
| `ga4-cohorts.json`, `ga4-cohorts-prev.json` (#1364, #2099) | §4.1 |
| `signins.json` (#1861, wired 2026-12-24) | instrumented from 2026-12-17; the 7 days with a non-null count (2026-12-17 to 12-22, and 12-24) are all **0** sign-ins; the other days are null (before instrumentation, or no events), never 0. GA4 has no `login` event in W (20 event names listed, none is `login`). Over the six dates both cover (12-17..12-22) server and GA4 both read 0. Six days is too few to say sign-in is unused rather than rare. |
| `kundli-submissions.json` (#1272) | 64 fresh generations over 2026-11-28 → 12-25 (26 listed days, probe null, 2 days unknown). GA4 `kundli_generated` is 64 over 2026-11-25 → 12-22. **The windows differ**: GA4 starts 11-25, the collector's `window.from` is 11-28, and 11-25..11-27 are not in `non_probe_dates`, so **ratio not computable** (#1068). The two 64s are a coincidence of different windows and are not divided. |

---

## 5. Decay and CTR outliers

Decay, W vs P (`gsc-trend-page.json`, page dimension):

| page | impressions W / P | clicks W / P | position W / P | comparison that makes it a finding |
|---|---:|---:|---:|---|
| `/learn/sade-sati/` | 1,854 / 1,949 | 9 / 17 | **13.2 / 6.8** | daily impressions 86 a day (12-11..12-13) → 11.3 a day (12-15..12-22), −87%; position 4.3–8.8 on 12-11..12-16, then 14–26 on 12-17..12-22. Page changed 12-15 (not re-crawled in the capture). Tracked in #2074 and #2176; not newly filed. |
| `/learn/rahu-mahadasha-ketu-antardasha/` | 1,729 / 3,076 | 37 / 57 | 7.2 / 6.5 | −44% impressions, −35% clicks; #1791 open |
| `/learn/debilitated-sun-career/` | 1,648 / 2,738 | 13 / 18 | 6.6 / 6.4 | −40% impressions at flat position; #835 MISS |
| `/learn/vimshottari-dasha-explained/` | 377 / 435 | 5 / 3 | 11.2 / 7.7 | position −3.5 |
| `/numerology` | 396 / 207 | 10 / 9 | 9.3 / 6.1 | impressions up, position −3.2 |
| `/learn/manglik-dosh/` | 491 / 489 | 5 / 4 | 9.6 / 6.9 | position −2.7 |
| `/learn/ashwini-nakshatra/` | 0 / 70 | 0 / 1 | none / 7.8 | lost all impressions; crawled-not-indexed (#2070) |
| `/learn/dhana-yoga-wealth-combinations/` | 0 / 22 | 0 / 0 | none / 5.7 | lost all impressions |
| `/festivals` | 203 / 250 | 0 / 0 | 19.9 / 40.7 | position better, still far off page one |

CTR outliers (the band's impression-weighted CTR is 1.30%; ≥ 5.0 position compared with the band, not with a table):

| page | position | impressions | clicks | CTR | read |
|---|---:|---:|---:|---:|---|
| `/learn/gochar-2026-planetary-transits/` | 3.8 | 5,200 | 19 | **0.37%** | the biggest outlier: position 3.8 at a third of the band's CTR. W vs P: impressions +41%, clicks 27 → 19, CTR 0.73% → 0.37% at a better position (4.8 → 3.8). Its visible top queries are junk ("yes" 47 impressions at 3.2, "ha" 8), which can inflate impressions without clickable intent; "moon gochar 2026" 50 impressions at 9.6, 0 clicks. Tracked #1922; #1600 scores 2026-12-30. |
| `/learn/planets-in-7th-house-marriage/` | 6.5 | 2,576 | 13 | 0.50% | the same position as `jupiter-in-10th` (1.12%) with half the CTR; 38 of its 50 GA4 sessions are flagged Direct |
| `/learn/panch-mahapurush-yoga/` | 7.8 | 1,232 | 6 | 0.49% | clicks 16 → 6 on +11% impressions |
| `/learn/the-9-grahas-overview/` | 6.8 | 554 | 3 | 0.54% | impressions 29 → 554 as it entered the band |
| `/learn/pushya-nakshatra/` | 6.6 | 448 | 2 | 0.45% | impressions 45 → 448 |
| `/learn/marriage-mahadasha-timing/` | 5.2 | 1,150 | 11 | 0.96% | position 5.2, CTR below the band |

I name these as title and snippet candidates; I do not propose the edit. The record of #1072–#1075 (content edits to ranking pages that moved nothing) is relevant to anyone proposing one.

---

## 6. What I could not determine, and the single measurement that would settle it

| question | why not | what would settle it |
|---|---|---|
| Whether `q=`, `city=`, `email=` still leak after their fixes | no date column in `ga4-page-locations.json`; W holds both deploys | a `by_day` split, **#2179 filed** |
| Whether the Direct increase includes any people | cohorts under 20 sessions are not judged (203 W, 132 P); the flag is a cohort property | relax `MIN_COHORT_SESSIONS` and report both; the 289 unflagged Direct sessions in W are the upper bound of people |
| Whether the impression dip of 12-15..12-18 (#2074) is Google-side, seasonal or page decay | 21% query view; last GSC days non-final; 495 commits in W | the 2026-12-23 → 12-29 daily series on the next run |
| Why `sade-sati` fell from 12-14 | page changed 12-15 and has not been re-crawled in the capture; 21% query view | the next `index-status.json` crawl time for the page |
| Why `/panchang` has 30 organic sessions and no GSC row | dated panchang URLs carry the impressions | the landing → page-view path from `ga4-journeys.json` for `/panchang` |
| Per-tool completion rate and which tool emitted the 1 `tool_error` | custom dimensions `tool`, `event_type`, `mode` unregistered | register them (**#1834**, owner step) |
| Whether sign-in is unused or rare | 6 comparable days, all 0 | 28 days of `signins.json` (instrumented from 2026-12-17; about 2027-01-15) |
| Whether the `verify-production` failures of 12-20 and 12-21 are deploy lag | I did not read the run logs | the two run logs |
| Whether `gochar-2026`'s 0.37% CTR is a title problem or a junk-query artefact | 21% query coverage; top visible rows are `yes` and `ha` | #1600's score on 2026-12-30 |
| Which ship moved `7th-lord`'s impressions ×3.3 | 495 commits in W; no per-page deploy date in the export | its own daily series against `git log -- <template>` (the daily file shows no single-day step; 179–293 a day from 12-04) |

---

## 7. Filed / posted this run

| action | where |
|---|---|
| Pending note posted (once; one wrong number corrected in the same run) | #2163, comment 8052256763 |
| Score posted: MET | #2099, comment 8052261978 |
| **Issue filed** | **#2179** — `ga4-page-locations` has no date column, so a privacy fix cannot be scored until a window starts after its deploy. Filed because the gap is in all three previous reports (2026-12-22, -23, -24) and in today's, and no open issue covers it (#1237, #1448, #1771 are closed). Evidence Block included. |
| Issues not filed | every other finding that needs action is already tracked: #2074 (impressions fall), #2176 (sade-sati queries), #1922 (gochar-2026 CTR), #1791 (rahu-mahadasha), #2069 (funnel), #2070 and #1636 (indexing), #1834 (custom dimensions), #2048 (2027 pages). The previous-window cohort gap (#2099) and the sign-in export (#1895) are now closed. |
| Repeated gaps, all three previous reports | query coverage ~21% (Google withholds; not fileable); per-tool funnel (#1834 open); #1068 kundli ratio (windows differ by design); page-locations date (**now #2179**). |
| Timers written | `/tmp/analyst-timers.txt`, **19 lines**: #1070, #1430 (12-25), #1017 (12-26), #1600, #1606 (12-30), #1634, #1637 (2027-01-01), #1771 (01-09), #1748, #1905 (01-11), #1861, #1898 (01-15), #1912 (01-18), #1969 (01-19), **#2163 (01-24, new)**, #1639, #1690, #1926 (01-31), #1571 (02-28). Due dates are the ones already on each issue's note; #2163's is its deploy (2026-12-24) + 31 days. The primary half of #1071 (2027-02-28) shares #1571's date and its own `score-1071` key already fired once, so I did not write a second line for it. |
