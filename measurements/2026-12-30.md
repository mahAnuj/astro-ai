# Analyst report, 2026-12-30

**Windows.** W = 2026-11-30 → 2026-12-27 (GSC and GA4 both end 3 days back). P = 2026-11-02 → 2026-11-29, the 28 days before (`window_prev` in `gsc-trend-page.json` and `ga4-trend.json`). Every number is from the files named in the run prompt, read this run, unless it says "issue comment" (read from `gh` this run). W is entirely after the 11-29 deploys of #1602 and #1607, so it is the first clean window for them.

**Coverage, stated once.**

| source | W coverage | note |
|---|---|---|
| GSC page mode (`gsc-all.json`, `gsc-band.json`) | 100% of 68,317 impressions, 813 clicks, not truncated | `--band` printed 137 pages at position 6-20 = 53,142 impressions = **78%** (`emitted_coverage_pct`) |
| GSC P (`gsc-trend-page.json`) | rows sum to 34,582 impressions, 489 clicks; the file gives no P coverage figure | P/W comparisons use row sums on both sides (W rows sum to 68,512 and 813) |
| GSC query mode (`gsc-query-page.json`) | **30%** of impressions (20,319 of 68,317) | a partial view; Google withholds the rest. Nothing below generalises from it to the whole band |
| GA4 (`ga4.json`) | 100% of 1,563 sessions, 262 landing x channel rows, 186 landings, not truncated | |
| Discover (`gsc-discover.json`) | 0 clicks, 0 impressions on all 28 days | |

**Headline.**
1. Search is growing: GSC impressions +98.1% (34,582 → 68,512) and clicks +66.3% (489 → 813) against P. Organic Search sessions +50.9% (603 → 910), engaged +46.0% (335 → 489).
2. Most of the new impressions are one page. `/hi/rashifal` went from 46 impressions and 0 clicks (P) to 12,772 and 160 (W), at average position 19.5 (P 37.6). It is 12,726 of the +33,930 new impressions (37%) and 160 of the +324 new clicks (49%). Without it: impressions +17,204 and clicks +164 (about +50% and +34%).
3. GA4 sessions +68.1% and users +70.4% are inflated by Direct. Direct is 635 sessions vs 322 (+97.2%) and adds 26 engaged sessions (77 vs 51); 300 of its 635 sessions (47.2%) sit in flagged zero-engagement cohorts against 102 of 322 (31.7%), **+15.5 points**. Total engagement time is +3.9% (105,151 vs 101,194 seconds) on +68.1% sessions.
4. **0 of the 10 highest-impression visible queries are in the top 5** (§1). Eight of the ten are Hindi-rashifal queries on `/hi/rashifal` at 10-25.
5. **Scored this run, clean window: #1600 MISS** (CTR 0.28% vs ≥ 1.5%; position moved the right way and CTR did not) **and #1606 MET** (the 2027 gochar page was crawled 2026-12-13, is indexed and has 193 impressions). #2345 posted pending. Both scores are on the issues.

---

## 1. The 6-20 band against OBJECTIVE.md

OBJECTIVE.md's lever: *move the 6-20 band into the top 5 on the ten highest-impression queries.* North star: organic sessions.

**Band, W, page mode (`gsc-band.json`; a page's `position` is its average across its queries).**

| | W |
|---|---:|
| Pages at average position 6-20 | 137 |
| Their impressions | 53,142 (78% of 68,512 row impressions) |
| Their clicks | 632 (78% of 813) |
| Band weighted CTR | 1.19% |
| Median CTR of band pages with ≥ 100 impressions (41 pages) | 0.92% |
| Pages at position ≤ 10 / > 10 | 112 pages, 37,123 impressions / 25 pages, 16,019 impressions |
| Impressions on pages at position ≤ 8 | 33,576 |
| Band without `/hi/rashifal` | 40,370 impressions, 472 clicks |

`/hi/rashifal` is 12,772 of the 16,019 impressions on pages at position > 10: the band's "far" half is one page.

**Top 12 by the file's `band_opportunity` (W; P from `gsc-trend-page.json`).**

| # | page | impr W (P) | clicks W (P) | CTR | pos W (P) | read |
|---|---|---:|---:|---:|---|---|
| 1 | /hi/rashifal | 12,772 (46) | 160 (0) | 1.25% | 19.5 (37.6) | new surface; see §5 |
| 2 | /learn/7th-lord-placement-marriage-guide/ | 7,670 (2,359) | 124 (27) | 1.62% | 7.2 (6.9) | best band CTR among big pages |
| 3 | /learn/jupiter-in-10th-house-career/ | 3,977 (2,651) | 47 (33) | 1.18% | 6.7 (6.8) | at band CTR |
| 4 | /learn/planets-in-7th-house-marriage/ | 2,949 (2,126) | 10 (20) | **0.34%** | 6.5 (6.4) | **CTR outlier**; clicks halved on 39% more impressions |
| 5 | /learn/sade-sati/ | 1,736 (1,932) | 9 (16) | **0.52%** | 11.0 (9.4) | **decay**: position -1.6, clicks -44% |
| 6 | /learn/debilitated-sun-career/ | 1,848 (2,469) | 19 (14) | 1.03% | 6.6 (6.4) | impressions -25% |
| 7 | /learn/panch-mahapurush-yoga/ | 1,614 (1,241) | 5 (17) | **0.31%** | 7.1 (7.4) | **CTR outlier**; clicks 17 → 5 |
| 8 | /learn/rahu-mahadasha-ketu-antardasha/ | 2,014 (2,620) | 43 (50) | 2.14% | 6.7 (6.6) | healthy CTR; impressions -23% |
| 9 | /muhurat/griha-pravesh | 1,532 (876) | 22 (37) | 1.44% | 7.1 (6.3) | impressions +75%, clicks -41% |
| 10 | /learn/rahu-in-vedic-astrology/ | 1,012 (393) | 10 (1) | 0.99% | 8.9 (7.9) | impressions x2.6 |
| 11 | /learn/pushya-nakshatra/ | 931 (0) | 8 (0) | 0.86% | 6.3 (none) | new in W |
| 12 | /learn/sun-mahadasha/ | 844 (655) | 8 (16) | 0.95% | 6.6 (6.5) | clicks halved |

**The ten highest-impression queries in the 30% query view (`gsc-query-page.json`, queries summed over pages), W.**

| query | serving page | impr | clicks | pos |
|---|---|---:|---:|---:|
| rashifal | /hi/rashifal | 4,546 | 59 | 16.9 |
| aaj ka rashifal | /hi/rashifal | 2,106 | 31 | 24.9 |
| rashifal today | /hi/rashifal | 875 | 10 | 16.4 |
| today rashifal | /hi/rashifal | 793 | 9 | 19.3 |
| आज का राशिफल | /hi/rashifal | 487 | 2 | 22.3 |
| today rashi bhavishya | /hi/rashifal | 402 | 0 | 10.8 |
| राशिफल | /hi/rashifal | 260 | 3 | 20.6 |
| today's rashi bhavishya | /hi/rashifal | 251 | 4 | 10.0 |
| rahu mahadasha ketu antardasha | /learn/rahu-mahadasha-ketu-antardasha/ | 200 | 8 | 6.6 |
| jupiter in 10th house | /learn/jupiter-in-10th-house-career/ | 198 | 0 | 8.2 |

**Against the lever: 0 of the 10 are in the top 5** (best: position 6.6), in a view that covers 30% of impressions. The English head query `rashifal` also appears on `/rashifal` (141 impressions, position 9.9, 0 clicks): the two pages split the same demand, and the page at position 9.9 gets none of it.

---

## 2. CTR outliers and decay

**CTR outliers, W, against the band median of 0.92% (weighted 1.19%), pages with ≥ 500 impressions.**

| page | impr | clicks (P) | CTR | pos | note |
|---|---:|---:|---:|---:|---|
| /learn/gochar-2026-planetary-transits/ | 6,451 | 18 (29) | **0.28%** | 3.5 | top-5 page, the largest CTR gap. **This is the #1600 MISS** (§3) |
| /learn/panch-mahapurush-yoga/ | 1,614 | 5 (17) | 0.31% | 7.1 | pending slice #2217 (due 2027-01-25) |
| /learn/planets-in-7th-house-marriage/ | 2,949 | 10 (20) | 0.34% | 6.5 | pending slice #2240 (due 2027-01-26) |
| /learn/sade-sati/ | 1,736 | 9 (16) | 0.52% | 11.0 | pending slices #2176, #2267 |
| /learn/kundali-matching-ashtakoot-guna-milan/ | 561 | 3 (4) | 0.53% | 6.5 | |
| /learn/the-9-grahas-overview/ | 554 | 3 (0) | 0.54% | 7.0 | impressions 90 → 554 |
| /learn/mangal-mars-in-vedic-astrology/ | 754 | 5 (3) | 0.66% | 7.0 | |
| /learn/manglik-dosh/ | 577 | 4 (5) | 0.69% | 9.6 | |

Whether these are title problems or query-mix problems cannot be settled from a 30% query view. #1600 is the test: the title was rewritten, position improved and CTR fell.

**Decay, W vs P (`gsc-trend-page.json`; largest impression falls and position losses).**

| page | impr W / P | clicks W / P | pos W / P |
|---|---:|---:|---:|
| /learn/sade-sati/ | 1,736 / 1,932 | 9 / 16 | 11.0 / 9.4 |
| /learn/debilitated-sun-career/ | 1,848 / 2,469 | 19 / 14 | 6.6 / 6.4 |
| /learn/rahu-mahadasha-ketu-antardasha/ | 2,014 / 2,620 | 43 / 50 | 6.7 / 6.6 |
| /festivals | 167 / 260 | 0 / 0 | 15.8 / 39.3 |
| /matching | 89 / 116 | 2 / 3 | 12.3 / 11.0 |
| /learn/vimshottari-dasha-explained/ | 370 / 428 | 5 / 3 | 9.8 / 8.5 |

**Clicks lost on pages whose impressions rose:** gochar-2026 29 → 18, planets-in-7th 20 → 10, panch-mahapurush 17 → 5, muhurat/griha-pravesh 37 → 22, sun-mahadasha 16 → 8.

---

## 3. Post-ship scoring

Scope: closed in the last 45 days with a `thesis:` and a `metric:`. The window is clean for #1600 and #1606 as of today (deploy 2026-11-29, window starts 2026-11-30).

### Posted this run (both on the issue)

| issue | verdict | predicted | actual |
|---|---|---|---|
| **#1600** gochar-2026 title and description | **MISS** | CTR 0.81% → ≥ 1.5%, position within 3.2-6.2, ≥ 1,000 impressions | **CTR 0.28%** (18 clicks / 6,451 impressions), position 3.5, impressions met. P was 0.69% (29 / 4,187) at position 4.6. CTR fell while position rose |
| **#1606** links to gochar-2027 | **MET** | `lastCrawlTime` non-null and `Submitted and indexed` by 2026-12-27, then impressions > 0 | crawled **2026-12-13T08:53Z**, `Submitted and indexed` (`index-status.json`, generated 2026-12-30T02:17Z), **193 impressions, 1 click, position 4.6**; first impression day 12-13 |
| **#2345** `/hi/rashifal` Latin title | pending, scoreable **2027-01-29** | | baseline `aaj ka rashifal` 2,106 impr, 31 clicks, position 24.9 (30% query view); deploy 2026-12-29T11:29Z |

**#1600 in detail (the miss).** No sub-window is near the bar: 11-30 → 12-10 0.33% (9 / 2,769), 12-11 → 12-22 0.19% (3 / 1,588), 12-23 → 12-27 0.29% (6 / 2,094) (`gsc-page-daily.json`). #2204 changed the page on 12-25 and the pre-12-25 sub-windows are no better, so it is not the cause of the miss. In the 30% query view only 510 of 6,451 impressions are visible (1 click), and rows such as `yes` (45 impressions, position 3.4), `ha`, `all` and `yes please` are in them: not transit-article intent. 92% of the page's impressions have no visible query, so "the extra impressions are low-intent" is a lead, not a finding. This is the second recorded miss for "rewrite the title of a page already ranking" (#311 was the first). The rewrite did what it set out to do for position and nothing for clicks.

**#1606 in detail (the hit).** It is a hit on the metric as written. Causation is not shown: the page was in the sitemap, #1602 and #1612 changed the 2026 page that links to it in the same days, and Google crawled it 14 days after the links shipped. The page is indexed at position 4.6 and has 193 impressions and 1 click; GA4 sessions on it are 24 Direct (1 engaged), 2 AI Assistant (1 engaged), 2 Organic Search (0 engaged).

### Pending, one note already on each issue (nothing re-posted); timers written to `/tmp/analyst-timers.txt` (28 lines, same set as 12-29 plus #2345, minus #1600 and #1606)

| issue | due | issue | due |
|---|---|---|---|
| #2228 `q=` reaches GA4 | 2027-01-06 | #2176, #2191, #2194, #2198, #2203, #2205, #2207, #2212, #2214, #2217, #2220 (eleven #267 slices) | 2027-01-25 |
| #1861 server sign-in count | 2027-01-15 | #2238, #2240, #2243, #2267 (four #267 slices) | 2027-01-26 |
| #1912 newsletter form method | 2027-01-18 | #2345 | 2027-01-29 |
| #1969 Rashifal table at 375px | 2027-01-19 | #1639, #1690, #1920, #1926 | 2027-01-31 |
| #2163 /hi/rashifal HTML readings | 2027-01-24 | #1071, #1571 | 2027-02-28 |
| #2048 (first half) | 2027-10-16 | | |

Due dates are carried from the 2026-12-29 report and the issue notes; I did not recompute each deploy date this run. The 12-29 report notes that `score-1071` fired once on 2026-12-18; whether `timers.py set` treats it as done was not checked.

**Power warning, unchanged.** The fifteen "Slice of #267" metrics move 0 → 2 or 3 clicks on query subsets of 20-150 visible impressions in a 30% view; a result will probably read inconclusive.

### The record, misses first (issue comments from earlier runs; not re-scored)

| verdict | issues |
|---|---|
| **MISS** | **#1600 (today)**, #1075, #1073, #1074, #1072, #1336, #1325, #1322, #1017 (primary page), #1065, #1771 |
| PARTIAL | #1229, #1411, #1416, #1070, #1534, #1469 |
| MET | **#1606 (today)**, #1217, #1115, #1277, #1408, #1436, #1641, #953, #1437, #1448, #2179, #2230, #2307, #2245 (code half) |

Of the SEO ships whose thesis was "a page-level rewrite moves CTR or position", the record is now 11 MISS to 2 hits on the traffic metric. The only hit-type ships are crawl and index ships (#1606, #2307).

---

## 4. Confounds

| confound | read |
|---|---|
| Concurrent ships | `git log origin/main --since=2026-11-28`: **578 commits**. Rashifal, answer-first, title, linking and the "Mool and Tika" look (steps 1-7 of 8, 12-29 and 12-30) landed on or near band pages. No holdout exists, so no site-level delta in §1 can be pinned on one ship. The look change deployed 2026-12-29 and 12-30 is **after** W ends and shows in no W number |
| Seasonality | Year-end transit and yearly-forecast demand. Impressions jump on **12-24 (4,662), 12-25 (5,444), 12-26 (5,967), 12-27 (7,632)** against 1,527-2,208 on 12-14 → 12-22 (`gsc-daily.json`); clicks 85, 78, 68 on 12-25 → 12-27 against a 12-14 → 12-22 range of 12-26. 12-25 is also Christmas Day. One year of data: season cannot be separated from ships |
| `/hi/rashifal` cause | Position per `gsc-daily.json` for the whole site moved from ~6.5-7 to ~10-12 on 12-11 (when `/hi/rashifal` started getting impressions) and back to 8.4-9.1 on 12-24 → 12-27. The page's own ranking move predates the 12-24 #2165 deploy. Cause **not determined** from our files |
| Page reachable | `verify-production.yml`, last 100 runs 2026-12-25 → 12-30: 99 success, **1 failure** (2026-12-27T03:17Z). LLM: 0 fallbacks, 0 HTTP 5xx on all 7 days to 12-30 (`llm-usage.json`). No band page was unreachable in W |
| Sample size | Most page-level clicks are 5-50 in 28 days. A CTR move under about 1 point on under 2,000 impressions is within noise. GA4 per-page engaged sessions are tens |
| Automated traffic | 47.2% of Direct sessions are in flagged zero-engagement cohorts (§5, lever 6c). GA4 sessions and users are inflated by it; GSC is not |

---

## 5. The owner's levers

### Lever 1: Growth, W vs P

| metric | W | P | change |
|---|---:|---:|---:|
| GA4 sessions (`ga4-trend.json`) | 1,563 | 930 | +68.1% |
| GA4 active users | 1,331 | 781 | +70.4% |
| GA4 new users | 1,331 | 771 | +72.6% |
| GA4 engaged sessions | 572 | 387 | **+47.8%** |
| GA4 engagement seconds | 105,151 | 101,194 | **+3.9%** |
| GSC impressions (page-row sums) | 68,512 | 34,582 | +98.1% |
| GSC clicks (page-row sums) | 813 | 489 | +66.3% |
| Returning share (`ga4-trend.json`, status ok both, ≥ 50 user-days both) | **9.1%** (133 of 1,455) | **10.2%** (88 of 860) | **-1.1 points: down** |
| Returning share, `ga4-daily.json` (W only) | 9.5% (133 user-days), status ok | | |
| Discover | 0 clicks, 0 impressions | not read | none on any day |
| `admin_sessions` per day | 0 on all 28 days | | no internal-traffic leak since #735 |

**By channel (`ga4-trend.json`, sessions W / P; engaged W / P).**

| channel | sessions | engaged | read |
|---|---|---|---|
| Organic Search | 910 / 603 (+50.9%) | 489 / 335 (+46.0%) | real; 0 flagged cohorts in both windows; engaged rate 53.7% (P 55.6%) |
| Direct | 635 / 322 (+97.2%) | 77 / 51 (+51%) | **+313 sessions add 26 engaged ones**; engaged rate 12.1% (P 15.8%) |
| AI Assistant | 8 / 5 | 5 / 0 | too small to read |
| Organic Social, Unassigned, Referral | 4, 4, 3 / 0 | 1, 0, 0 | too small to read |

**Which page groups drive the change (GSC impressions W vs P).** `/hi/rashifal` 46 → 12,772 (clicks 0 → 160); `7th-lord` 2,359 → 7,670 (clicks 27 → 124); `gochar-2026` 4,187 → 6,451 (clicks 29 → 18); `jupiter-in-10th` 2,651 → 3,977; `saturn-in-10th` 767 → 1,997 (clicks 13 → 39); `pushya-nakshatra` 0 → 931. Falls: `debilitated-sun-career` -621, `rahu-mahadasha-ketu-antardasha` -606, `sade-sati` -196. 182 page rows in W vs 135 in P. **Seasonal vs structural:** `/hi/rashifal` is a new surface and structural so far, but two windows cannot say whether it lasts; the 12-24 → 12-27 lift is at least partly seasonal (§4).

**Every spike and watch day named (`ga4-anomalies.json`; median 43 active users; spike bar 86; watch bar 53). Discover is 0 on all of them. `watch_omitted` is 0.**

| date | users | GSC clicks that day | source | read |
|---|---:|---:|---|---|
| 12-26 (spike) | 109 | 78 | google / organic: `/hi/rashifal` 28 sessions (54% engaged), plus `/`, 7th-lord, rahu-ketu; mostly Chrome / mobile / India | **real organic readers**. The explainer's "flat Search Console clicks usually means Discover" does not hold: clicks were 78 and Discover is 0 |
| 12-25 (spike) | 93 | 85 | google / organic: `/hi/rashifal` 20 sessions (50% engaged), 7th-lord 9, jupiter-in-10th 6 | **real organic**, the day with the highest clicks in W |
| 12-27 (spike) | 88 | 68 | google / organic: `/hi/rashifal` 21 sessions (62% engaged), 7th-lord 10 | **real organic** |
| 12-24 (watch) | 56 | 41 | google / organic: `/hi/rashifal` 15 sessions (73% engaged), 7th-lord 8 | real readers |
| 12-22 (watch) | 60 | 24 | (direct) → `/learn/sade-sati/` 9 sessions, 0 engaged; "18 of 48 sessions zero engagement (Singapore 6, Android Webview / China 5)" | **mixed; the automated share is not growth** |
| 12-15 (watch) | 67 | 24 | (direct) → 7th-lord 11 and planets-in-7th 10, both 0 engaged; "18 of 56 zero engagement (Singapore 14)" | **mixed; automated share not growth** |
| 12-08 (watch) | 60 | 31 | (direct) → planets-in-7th 5; "20 of 55 zero engagement (Singapore 8, US 7, China 3)" | **mixed** |
| 12-05 (watch) | 62 | 29 | google / organic → jupiter-in-10th 5; "15 of 45 zero engagement (Singapore 8, Indonesia 3, Vietnam 2)" | **mixed**: real readers plus an automated cohort |

Compared with 12-29's report, the three W-end days (12-25, 12-26, 12-27) are all real organic, and 12-27 is new to the spike list because W moved one day.

### Lever 2: Where time is spent (`verify-first.json`, `ga4.json`; W)

| page | sessions | engaged | engaged rate | avg engagement | GSC impr, pos |
|---|---:|---:|---:|---:|---|
| /learn/7th-lord-placement-marriage-guide | 153 | 66 | 43% | 74 s | 7,670, 7.2 |
| /hi/rashifal | 129 | 75 | 58% | **22 s** | 12,772, 19.5 |
| / | 103 | 54 | 52% | **170 s** | 341, 6.3 |
| /learn/jupiter-in-10th-house-career | 55 | 28 | 51% | 116 s | 3,977, 6.7 |
| /learn/rahu-mahadasha-ketu-antardasha | 49 | 26 | 53% | 162 s | 2,014, 6.7 |
| /learn/saturn-in-10th-house-career | 45 | 20 | 44% | 115 s | 1,997, 5.9 |
| /muhurat/griha-pravesh | 43 | 29 | **67%** | 55 s | 1,532, 7.1 |
| /learn/career-during-sade-sati | 43 | 20 | 47% | 148 s | 1,737, 5.1 |
| /learn/debilitated-sun-career | 26 | 15 | 58% | 123 s | 1,848, 6.6 |
| /panchang | 33 | 15 | 45% | 70 s | 0 impressions (no search traffic) |

The home page holds readers longest (170 s). `/hi/rashifal` is the biggest search surface and holds readers 22 s on average.

**Tool funnel, W (`ga4-events.json`, 1,563 sessions, 6,928 events).**

| event | count | note |
|---|---:|---|
| tool_submitted | 249 | |
| ask_answered | 111 | |
| kundli_generated | 73 | 4.7% of sessions |
| cta_click | 40 | at 2026-12-28 the event began to count rashifal clicks; W ended 12-27 so every row is from `/learn/`; the 12-28 → 12-30 rashifal rows are **not measured** here, never zero |
| muhurat_searched | 35 | |
| share | 34 | |
| matching_completed / dosha_check_completed / numerology_completed | 8 / 7 / 7 | |
| subscribe_completed, tool_error, language_switched | 1, 2, 3 | |
| `login` | 0 | |

Server side (`kundli-submissions.json`, window 2026-12-03 → 12-30): 86 fresh kundlis on the days listed, 25 non-probe dates, `probe` null, 3 days unknown (12-23, 12-25, 12-30 partial). **GA4 ratio not computable**: the GA4 window starts 11-30, before the collector's `window.from` of 12-03. Sign-ins (`signins.json`, instrumented from 12-17): 0 on all 11 known days; GA4 `login` is 0 too, so both say 0 sign-ins.

**Steps inside tools (`ga4-funnels.json`):** `status: not_measured`, every step `sessions: null`; the first figure exists from 2026-12-30. Not measured, never zero. Scoring from it can start once a window passes 12-30.

**Second page (`ga4-leaving.json`, Direct and Unassigned left out; 78 landings; the busiest).**

| landing | sessions | went on | rate | avg engagement |
|---|---:|---:|---:|---:|
| /learn/jupiter-in-10th-house-career | 51 | 0 | **0.0%** | 124 s |
| /hi/rashifal | 128 | 4 | **3.1%** | 22 s |
| /learn/saturn-in-10th-house-career | 40 | 2 | 5.0% | 90 s |
| /learn/7th-lord-placement-marriage-guide | 125 | 8 | 6.4% | 90 s |
| /learn/rahu-mahadasha-ketu-antardasha | 40 | 8 | 20.0% | 198 s |
| /learn/career-during-sade-sati | 37 | 9 | 24.3% | 171 s |
| /panchang | 32 | 9 | 28.1% | 65 s |
| /muhurat/griha-pravesh | 36 | 15 | 41.7% | 60 s |
| / | 35 | 23 | 65.7% | 231 s |

Of the three busiest landings, the lowest `went_on_rate` are `/hi/rashifal` (4 of 128), 7th-lord (8 of 125) and jupiter-in-10th (0 of 51; it is the 3rd busiest). No open issue carries a `<!-- leave-check -->` marker I could find this run, so nothing is scored from this file.

### Lever 3: Errors

| source | read |
|---|---|
| `llm-usage.json`, 7 days 2026-12-24 → 12-30 | 264 calls, 181 cache hits (68%), **0 fallbacks, 0 HTTP 5xx** on all 7 recorded days. 312,551 input and 66,611 output tokens. Peak day 2026-12-29: 95,014 measured tokens; peak model-day 54,768 tokens on `openai/gpt-oss-20b` (12-28). The file also reports `peak_day_tokens` 15,981; I do not reconcile the two |
| by route | natal 182 calls, 150 hits (82%), 6,653 tokens/call over 32 measured calls; **ask 39 calls, 1 hit (2%), 1,986 tokens/call**; rashifal 29 calls, 29 hits, tokens not measured; matching 9, 0 hits, 1,883/call; dasha_deep_dive 2; today 2; monthly 1 |
| `verify-production.yml`, last 100 runs | 99 success, **1 failure**: 2026-12-27T03:17Z, the same natal-reading HTTP 400 noted on 12-29. Every run since is green. I did not trace the cause and no issue for it was found; one self-cleared failure in 100 is a lead, not a finding |
| GA4 `tool_error` | 2 events in W |
| privacy | `q=` in GA4 `page_location`: 149 events in W, `city=` 32, `email=` 0, `token=` 0 (`ga4-page-locations.json`; 545 of 6,928 events, 7.9%, carry a query string). `q` by day in W is nonzero from 12-02; whether #2228's fix (merged 12-27) holds cannot be read from W; due 2027-01-06 |

### Lever 4: Search demand (`gsc-query-page.json`: **30% coverage**, partial)

| theme | visible impr | clicks | wtd pos | existing page |
|---|---:|---:|---:|---|
| rashifal / horoscope today (English and Hindi script) | 12,235 | 155 | 19.5 | `/hi/rashifal` serves nearly all; `/rashifal` serves the English `rashifal` query (141 impr, pos 9.9, 0 clicks). #2345 (Latin-script name in the title) merged 12-29, scoreable 2027-01-29 |
| 7th lord / 7th house | 1,725 | 26 | 9.1 | `/learn/7th-lord-placement-marriage-guide/`, `planets-in-7th-house-marriage` |
| 10th house / 10th lord | 1,125 | 8 | 8.4 | `jupiter-in-10th-house-career`, `10th-lord-in-6th-house-career` |
| Jupiter / guru | 913 | 4 | 8.4 | same Jupiter page |
| mahadasha | 880 | 19 | 8.6 | rahu and marriage-timing pages |
| sade sati | 370 | 1 | 23.3 | `/learn/sade-sati/`; largest query "aries sade sati start and end date", 52 impr, pos 10.4, 0 clicks (slice #2176 shipped 12-25) |
| 2027 (festival and year queries) | 290 | 0 | 18.9 | "holi 2027" 28 impr pos 13.6, "malamas 2027" 28 impr pos 8.6 → `vivah-muhurat-2027`, "pongal sankranti 2027" 13 pos 10.9 |

**Queries with no page:** none found in the visible rows; every row names a serving page. The question is rank, not absence. The bulk of `gochar-2026`'s impressions (92%) are not visible in any query row.

### Lever 5: Content opportunities (dates from `festival_registry.py`, read this run, for 2026-12-30 → 2027-02-24)

| date | festival | page | status |
|---|---|---|---|
| 2027-01-15 | Makar Sankranti and Pongal | `/learn/makar-sankranti-2027/`, `/learn/pongal-2027/` exist | W: 91 impressions at position 9.3 and 73 at position 17.6, 0 clicks. #1639's score is due 2027-01-31 |
| 2027-02-11 | Vasant Panchami | `/learn/vasant-panchami-2027/` exists | W: 34 impressions, position 9.7, 0 clicks |

No other registry date falls in the 8 weeks. **Annual pages whose year is ending:** `gochar-2026` has its successor `gochar-2027` (193 impressions, position 4.6, indexed since the 12-13 crawl; #1606 MET). `rashifal-2027` (`/learn/`) has 10 impressions at position 6.6; `/rashifal/2027` and `/hi/rashifal/2027` are **still "URL is unknown to Google"** a day after #2307's request listing, on a page changed 12-26.

### Lever 6: Index status (`index-status.json`, generated 2026-12-30T02:17Z, 258 of 258 inspected, not partial)

| | count |
|---|---:|
| Submitted and indexed | 213 |
| Crawled, currently not indexed | 23 |
| URL unknown to Google | 14 |
| Discovered, currently not indexed | 8 |
| Changed after Google's last crawl (`stale`) | **200** |
| 2027 pages indexed | 83 of 103 |

Not indexed with impressions in W: `venus-remedies` 37, `budha-mercury-in-vedic-astrology` 34, `second-marriage-yoga-kundli` 19, `chandra-moon-remedies` 15, `11th-lord-placement-gains-guide` 12, `love-vs-arranged-marriage-kundli` 11. `/hi/rashifal` was last crawled 2026-12-10 (`Submitted and indexed`). The request list holds 10 URLs, including both `/rashifal/2027` hubs and `dattatreya-jayanti-2027`.

### Lever 6b: The five exports

| export | read |
|---|---|
| `gsc-query-page.json` (#1432) | present; 2,585 rows, 30% coverage; used in §1 and lever 4 |
| `gsc-page-daily.json` (#953) | present; 182 pages, 100% coverage; used to split #1600 and #1606 by day. A day with no row is not a measured zero |
| `ga4-page-locations.json` (#1237) | present, `by_day_complete` true: `q` 149, `city` 32. **No fix after 12-27 can be scored from this window** |
| `ga4-journeys.json` (#1534) | present, 147 rows over 52 landings. **The splits `tool`, `event_type`, `mode`, `check`, `kind`, `trigger` and `site_lang` are all `(not set)`**: the file says the custom dimensions were registered **2026-12-29** and never fill backwards. So #1834's registration step is done in GA4; the first usable split needs a window after 12-29 |
| `ga4-cohorts.json` (#1364) | present, see lever 6c |

**Short-stay landings, classed.** The pages with the most zero-engagement sessions are Direct, not broken: the cohorts with ≥ 20 sessions and 0% engagement are all Direct (Chrome / desktop / Singapore 235 sessions, Android Webview / mobile / China 38, Chrome / desktop / China 27). The same pages hold Organic readers at 44-67% engaged, so the pages work. The short stays are automated or bad-intent Direct. The landing-by-event file shows no tool events on them.

### Lever 6c: Direct's automated share in both windows (`ga4-cohorts.json`, `ga4-cohorts-prev.json`)

A cohort is flagged at ≥ 20 sessions with 0% engagement. The flagged share is a **floor**.

| | W | P | change |
|---|---:|---:|---|
| Direct sessions | 635 | 322 | +97.2% |
| In flagged zero-engagement cohorts | **300 (47.2%)** | **102 (31.7%)** | **+15.5 points** (+198 sessions) |
| Flagged cohorts | 3 | 3 | |
| Largest cohort | Chrome / desktop / Singapore, **235** sessions, 0 engaged | Chrome / desktop / Singapore, 55, 0 engaged | x4.3 |
| Other flagged W cohorts | Android Webview / mobile / China 38, Chrome / desktop / China 27 | (not set) / desktop / US 24, Android Webview / mobile / China 23 | |
| Direct outside flagged cohorts | 335 | 220 | +52% |
| Of which in unjudged small cohorts (< 20 sessions) | 232 sessions, **43 engaged (18.5%)** | 136 sessions, 21 engaged (15.4%) | |
| Direct engaged rate | 12.1% (77 / 635) | 15.8% (51 / 322) | |

Of the **+313 Direct sessions, +198 are in flagged cohorts**; Direct adds 26 engaged sessions. Organic Search has 0 flagged cohort sessions in both windows. **Direct is not growth.** Real growth is Organic Search, and `/hi/rashifal` inside it.

### Lever 6d: Second page

See lever 2. No `leave-check` issue is open that I found, so nothing is scored from it.

### Lever 6e: Steps inside tools

`ga4-funnels.json` is `not_measured` (first figures from 2026-12-30). No `funnels` file in `growth.json` read this run. Nothing to score.

### Lever 7: Measurement gaps (my last three reports: 2026-12-27, -28, -29; I read the 12-29 one this run)

| gap | in the reports? | open issue |
|---|---|---|
| GA4 custom dimensions `tool`, `event_type`, `mode` unregistered | yes, three runs | **#1834 open**. **Changed today:** `ga4-journeys.json` says the dimensions were registered 2026-12-29. They fill forward only, so the first split is readable for a window after that day. The issue stays open until then; I did not file anything |
| Query view covers only 23-30% of impressions | yes | none; Google withholds the rest and it cannot be recovered |
| Cause of the `/hi/rashifal` rise and of the 12-23 → 12-27 lift | yes | no single measurement settles it: the Search Console performance page filtered to `/hi/rashifal` by query and country would; these exports cannot |
| Rashifal `cta_click` | tracking began 12-28 | a start date, not a gap: first readable once a window ends after 12-28 |
| Steps inside tools | new: first figures 2026-12-30 | a start date, not a gap |

No new issue is filed this run. Each repeated gap is tracked (#1834), unrecoverable, or has no measurement this repo can take.

---

## 6. Not determined, and the one measurement that would settle it

| question | what would settle it |
|---|---|
| Did the 12-24 → 12-27 impression lift come from season, Google, or the ships? | the same dates a year earlier, which this property does not hold; or a holdout page |
| Why `/hi/rashifal` moved from position ~30 to ~13 starting 12-23 | Search Console query-and-country rows for that page on 12-22 vs 12-23 |
| Why gochar-2026's CTR fell to 0.28% while its position improved to 3.5 | the page's query rows by country, 12-11 → 12-22; the query view shows 8% of its impressions |
| Whether the 12-27 `verify-production` failure (natal reading HTTP 400) has a cause beyond one bad call | the run log of that run in detail; I read only the conclusion |
| Kundli GA4 vs server ratio | a GA4 window that starts on or after 2026-12-03 and ends on a date in the server's known days |
| Whether the #2228 `q=` fix holds | `by_day` `q` summed over 12-28 → 01-03, readable 2027-01-06 (timer written) |
| Whether the Mool and Tika look (deployed 12-29 → 12-30) changed engagement | a window starting after the last step deploys; none of W contains it |
