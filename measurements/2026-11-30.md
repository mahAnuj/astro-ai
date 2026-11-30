# Analyst report — 2026-11-30

**Windows used on every number.** W = 2026-10-31 → 2026-11-27 (28 days; the last 3 days are excluded, GA4 lags 24–48 h and GSC 2–3 days). P = 2026-10-03 → 2026-10-30 (the 28 days before). Anything else is labelled.

**Coverage, read before any number.**

| export | dimension | coverage | truncated |
|---|---|---|---|
| `gsc-all.json`, `gsc-band.json`, `gsc-trend-page.json` | page | 100% of 33,673 property impressions (page rows sum to 33,774) | no |
| `gsc-band.json` | page, position 6–20 only | printed 98 rows = 23,876 impressions = 71% of the fetch (`emitted_coverage_pct`) | no |
| `gsc-trend-query.json` | query | **14%** (partial view, Google withholds the rest) | no |
| `gsc-daily.json` | date | 100% | no |
| `ga4.json` | landing × channel | 100% of 879 sessions, 168 rows, 111 landings (101 distinct paths after folding query strings and slashes) | no |
| `ga4-daily.json` | date | 28 of 28 days with traffic; sums to 882 sessions against 879 in `ga4.json` (3-session gap, not reconciled) | – |
| `ga4-trend.json`, `ga4-events.json` | totals/channel, event | present | no |
| `gsc-discover.json` | Discover | 0 clicks, 0 impressions every day of W | – |
| `measure/index-status.json` | 214 sitemap URLs | 214 of 214 inspected, generated 2026-11-30T02:47Z | – |
| `measure/llm-usage.json` | app LLM calls | 7 days (2026-11-24 → 11-30), 5xx recorded on **3 of 7** days | – |
| `measure/kundli-submissions.json` | server-side kundli | window 2026-11-03 → 11-30, `today_partial` | – |

---

## 1. The 6–20 band against OBJECTIVE.md

OBJECTIVE.md: *move the 6–20 position band into the top 5 on the ten highest-impression queries.*

| measure (W, page mode unless stated) | value |
|---|---|
| Pages at position 6–20 | 98 pages, 23,876 impressions, 329 clicks, CTR 1.38% (band aggregate) |
| Ten highest-impression **pages**, average position | 4.6, 6.6, 6.8, 6.4, 6.9, 6.5, 7.4, 5.4, 5.8, 7.3 |
| …of which at position ≤ 5.0 | **1 of 10** (`gochar-2026`, 4.6) |
| Ten highest-impression **queries** | **not determinable**: the query export sees 14% of impressions, so the ten cannot be named. Among the ten largest *visible* queries, 1 sits ≤ 5 ("yes", 134 impressions at 3.8, which is not an astrology query and has no page I can name) |

Page position is the page's **average across its queries**, not any one query's. The page proxy is the only readable form of the objective.

**Band list, top 12 by `band_opportunity` (GSC page mode, W, coverage 100%, 98 rows emitted of the fetch):**

| # | page | impressions | clicks | CTR | position | opportunity |
|---|---|---:|---:|---:|---:|---:|
| 1 | `/learn/debilitated-sun-career/` | 2,556 | 14 | **0.55%** | 6.4 | 139.4 |
| 2 | `/learn/jupiter-in-10th-house-career/` | 2,590 | 33 | 1.27% | 6.8 | 122.4 |
| 3 | `/learn/rahu-mahadasha-ketu-antardasha/` | 2,810 | 51 | 1.81% | 6.6 | 117.6 |
| 4 | `/learn/7th-lord-placement-marriage-guide/` | 2,161 | 24 | 1.11% | 6.9 | 105.7 |
| 5 | `/learn/planets-in-7th-house-marriage/` | 1,974 | 19 | 0.96% | 6.5 | 99.4 |
| 6 | `/learn/sade-sati/` | 1,953 | 18 | **0.92%** | 7.4 | 99.2 |
| 7 | `/learn/panch-mahapurush-yoga/` | 1,199 | 18 | 1.50% | 7.3 | 53.9 |
| 8 | `/learn/mangal-mars-in-vedic-astrology/` | 666 | 3 | **0.45%** | 7.6 | 37.0 |
| 9 | `/learn/saturn-in-10th-house-career/` | 677 | 10 | 1.48% | 7.4 | 30.6 |
| 10 | `/learn/sun-in-10th-house-career/` | 577 | 8 | 1.39% | 6.1 | 26.6 |
| 11 | `/learn/manglik-dosh/` | 486 | 4 | 0.82% | 7.1 | 25.2 |
| 12 | `/learn/shukra-venus-in-vedic-astrology/` | 443 | 3 | **0.68%** | 6.1 | 23.6 |

### CTR outliers (against the band's own aggregate, 1.38%; the band median CTR is 0.0 and is useless)

| page (W) | impressions | clicks | CTR | position | gap at 1.38% (ceiling, not a forecast) |
|---|---:|---:|---:|---:|---|
| `/learn/debilitated-sun-career/` | 2,556 | 14 | 0.55% | 6.4 | about 21 clicks |
| `/learn/gochar-2026-planetary-transits/` | 4,042 | 33 | **0.82%** at position **4.6**, better than the band | 4.6 | about 23 clicks. #1600 is open for it and its fix shipped 2026-11-29 (PR #1602), after W |
| `/learn/sade-sati/` | 1,953 | 18 | 0.92% | 7.4 | about 9 clicks |
| `/learn/planets-in-7th-house-marriage/` | 1,974 | 19 | 0.96% | 6.5 | about 8 clicks |
| `/learn/mangal-mars-in-vedic-astrology/` | 666 | 3 | 0.45% | 7.6 | about 6 clicks |
| `/learn/guru-jupiter-in-vedic-astrology/` | 256 | 0 | 0.00% | 7.6 | about 3.5 clicks |
| `/learn/rahu-in-vedic-astrology/` | 351 | 1 | 0.28% | 7.9 | about 4 clicks |

Those under 500 impressions are single-digit clicks, so their rates are indicative only.

### Decay (GSC page trend, W vs P)

| page | impressions P → W | clicks P → W | position P → W | note |
|---|---|---|---|---|
| `/matching` | 343 → 112 | 1 → 3 | **4.4 → 10.5** | the only page on the list with impressions ≥ 100 that lost more than 1.5 positions besides `/festivals`. **Confounded**: #508 shortened its title on 2026-11-03, inside W. Onset undatable without the per-day export (#1076, #953). Cause not determined |
| `/festivals` | 245 → 225 | 0 → 0 | 28.4 → 42.2 | position beyond page 4; not a band page |
| `/learn/pushya-nakshatra/` | 177 → 13 | 2 → 0 | 7.3 → 7.8 | impressions collapsed, cause not determined |
| `/learn/jupiter-remedies/` | 75 → 4 | 0 → 0 | 7.4 → 2.8 | |
| `/learn/vivah-muhurat-2027/` | 54 → 12 | 0 → 0 | 9.4 → 10.0 | Google status: Crawled - currently not indexed |

No band page with ≥ 500 impressions lost position by 1.5 or more. Risers dominate (section 4).

---

## 2. Scores — closed issues with a `thesis:` and a `metric:`, last 45 days

**Rule applied.** A window is clean when its start is on or after the deploy date. The window these files hold starts 2026-10-31. Every traffic-metric issue below was deployed after that, so **none has a clean window today**. Nothing is scored, and none is posted again.

**No verdict was posted on an old issue this run.** Two new "pending" notes were posted, because neither issue had one: #1606 and #1571. #782 and #397 were already closed out with a result, so nothing was added.

### Pending, scoreable from (timers written to `/tmp/analyst-timers.txt`, 21 lines)

| issue | page / metric | deploy | scoreable from | note on issue |
|---|---|---|---|---|
| #553 | `/learn/panch-mahapurush-yoga/` pages/session | 2026-10-31 (PR #615) | **2026-12-01** (tomorrow) | existing |
| #426 | sade-sati position guard | 2026-11-02 | 2026-12-03 | existing |
| #508 | `/matching` CTR | 2026-11-03 | 2026-12-04 | existing |
| #685 | `/learn/sade-sati/` CTR | 2026-11-03 | 2026-12-04 | existing + 2 confound notes |
| #570 | `cta_click` by from/to path | 2026-11-03 | 2026-12-04 | existing |
| #518 | learn → tool routes, pages/session | final slice 2026-11-06 | 2026-12-07 | existing |
| #528 | `q=` in GA4 landings | 2026-11-09 | 2026-12-10 | existing |
| #735 | `/admin*` landings in GA4 | 2026-11-11 | 2026-12-12 | existing |
| #835 | debilitated-sun "which sign" clicks | 2026-11-13 | 2026-12-14 | existing |
| #1073, #1074, #1075 | jupiter-10th, dated panchang, rahu-ketu | 2026-11-16 | 2026-12-17 | existing |
| #1071, #1072 | gochar-2027 guard, "which mahadasha is best for career" | 2026-11-17 | 2026-12-18 (#1071's main metric reads 2027-02-28) | existing |
| #1322, #1325, #1336 | griha-pravesh bounce/position, share URL | 2026-11-21 | 2026-12-22 | existing |
| #1070 | journeys export and ratios | last slice 2026-11-24 | 2026-12-25, **blocked**: `ga4-journeys.json` is written by nothing (#1534 open) | existing |
| #1600 (open, shipped) | gochar-2026 CTR 0.81% → ≥ 1.5% | 2026-11-29 (PR #1602) | 2026-12-30 | none on the issue; its owner issue is still open |
| **#1606** | gochar-2027 crawled and indexed | 2026-11-29 12:44Z (PR #1607) | 2026-12-30 | **posted this run** |
| **#1571** | gochar-2027 impressions ≥ 300 at ≤ 10, window ending 2027-02-25 | 2026-11-28 (PR #1574) | 2027-02-28 | **posted this run** |

### Running figures against each bar. NOT scores: every window below contains its deploy

| issue | bar | W reading (GSC, 2026-10-31 → 11-27) | read |
|---|---|---|---|
| #508 `/matching` | CTR ≥ 1.0% on ≥ 300 impressions at position within ±1.5 of 4.3 | 112 impressions, 3 clicks, position **10.5** | the position guard is **already outside**, and impressions are under the 300 floor. **A miss on its own guard, so far.** Confounded by the deploy inside W and by Google's index (changed after last crawl). Earlier comment on the issue (2026-11-19) already says this |
| #685 sade-sati | CTR ≥ 1.2% on ≥ 1,200 impressions, position within ±1 of 6.4 | 1,953 impressions, 18 clicks, **0.92%**, position **7.4** | below the bar and 1.0 off position. **Not a pass so far.** Deploy 2026-11-03 is in W, and Google last crawled the page 2026-11-20 and the page changed 2026-11-26 |
| #835 debilitated-sun | ≥ 6 clicks on ≥ 300 impressions, "which sign" queries | 16 matching query rows: **623 impressions, 2 clicks** (query view, 14% coverage); P: 271 impressions, 0 clicks | **below the bar so far**; deploy 2026-11-13 is in W. Whole-page CTR is 0.55%, the largest CTR gap on the site |
| #1325 griha-pravesh | position ≤ 5.0, CTR ≥ 5.9% on ≥ 200 impressions | 803 impressions, 31 clicks, **3.86%**, position 6.3 | below the bar so far; impressions grew 52 → 803 (P → W) for a page whose deploy is 2026-11-21, inside W. Not attributable to the ship |
| #1075 rahu-ketu | guard: head query ≤ 7.6, page CTR ≥ 1.4% | head query "rahu mahadasha ketu antardasha" 6.4; page CTR 1.81%, 51 clicks, position 6.6 | **guards hold**, the target (rows' weighted position ≤ 7.0 and ≥ 5 clicks) is not computable from a 14% query view |
| #1073 jupiter-10th | guard: page position ≤ 7.4, CTR ≥ 0.92% | position 6.8, CTR 1.27% | **guards hold**; the target needs the 46-row jupiter+10th set, not readable here |
| #1072 | weighted position ≤ 6.0 and ≥ 2 clicks | "which mahadasha is best for career": 72 impressions (P: 4), position 8.5, 0 clicks. The page `/learn/vimshottari-dasha-explained/` went 114 → 432 impressions, position 6.7 → 7.9 | **not met so far**; guard (page position ≤ 8.2) holds at 7.9 |
| #1074 dated panchang | ≥ 4.0% CTR on ≥ 150 impressions | all dated `/panchang/YYYY-MM-DD`: 171 impressions, 2 clicks = **1.2%** (P: 69, 1) | below the bar so far, over the floor |
| #570 `cta_click` | ≥ 1 event row per tool-linked article that received a click | 32 `cta_click` events, 15 from/to rows, 8 of them `(not set)` | the instrument works (flips #570's "export missing" confound). Event exists only from 2026-11-03, so a window starting before 2026-12-01 holds partial history. Formal score still 2026-12-04 |
| #1071 gochar-2027 | ≥ 300 impressions at ≤ 10 (window ending 2027-02-25) | **0 impressions** in W, 2 GA4 sessions (both Direct, 0 engaged). Index status: Discovered - currently not indexed, `lastCrawlTime` null | no movement yet; the ship is 13 days old |

### Closed with a non-GA4 metric, already answered earlier

| issue | status |
|---|---|
| #397 | PASS on the countable clause (earlier comment) |
| #843, #1178 | not scoreable from GA4/GSC (earlier comments) |
| #1277, #1115, #1205 | MET (earlier comments); this run reconfirms #1277: `ga4-daily.json` carries `returning.user_days` 89, share 11.4%, status ok, and `admin_sessions` is 0 on every day from 2026-11-12 |
| #782 | closed with AC1–AC3 verified live on 2026-11-09; `ga4-events.json` is present again this run |
| #1400 | delivered (earlier comment) |
| #618 | metric is "zero owner alerts across 10 verify-production runs". Alerts are in no export I read, so **not determined**. The last 30 `verify-production` runs are all `success` (latest 2026-11-29T20:01Z) |
| #1068 | not computable, see section 8; already posted once on the issue on 2026-11-26 |

### Misses and contradictions, as plainly as hits

| ship | what it claimed | what the numbers say so far |
|---|---|---|
| #508 title/meta shortening | `/matching` position stays near 4.3 | position **4.4 → 10.5** and impressions 343 → 112. Contradicted on position, cause confounded. Not a verdict, the window is not clean |
| #685 sade-sati Moon-sign title | CTR ≥ 1.2% | 0.92% on 1,953 impressions, position slipped 6.4 → 7.4. Not met so far |
| #835 debilitated-sun lede | ≥ 6 clicks on "which sign" queries | 2 clicks on 623 impressions so far. Not met so far |
| #1072 "best mahadasha for career" | position ≤ 6.0 and ≥ 2 clicks | position 8.5, 0 clicks so far |

None of these is final. The windows contain their own deploys. They are listed because the same cluster of ideas (lede, title and snippet rewrites on band pages) has not yet moved CTR on the two largest gaps.

---

## 3. Confounds

| confound | finding |
|---|---|
| Concurrent ships | `git log origin/main` 2026-10-31 → 2026-11-27: **584 commits**, 387 after removing `measurement`/`sync report`/`design report`. 107 touch `/learn` templates, `learn_registry.py` or muhurat code, 73 of them `/learn` templates. Commits on the top pages' own templates in W: `jupiter-in-10th` 9, `planets-in-7th` 8, `debilitated-sun` 6, `sade-sati` 6, `rahu-mahadasha-ketu-antardasha` 5, `gochar-2026` 5, `7th-lord` 4. Many are claim-removal and grounding edits, not SEO edits. **With this many edits no single page's movement can be pinned on one ship** |
| Seasonality | `festival_registry.py` places Dhanteras 2026-11-06, Diwali 2026-11-08 and Chhath 2026-11-15 in W. No top-10 page is a festival page, but `gochar-2026` is year-bound and supplies **+3,604** of the **+17,796** page-row impression gain (20%). No year-earlier window exists, so the seasonal share is not determined |
| Index lag | 168 of 214 sitemap URLs are flagged "changed after Google's last crawl" (the file's note says commit staleness overstates `/rashifal*` and `/panchang*`). A title Google has not re-fetched cannot have moved CTR |
| Page working? | `/health` and `verify-production`: the last 30 runs all `success`. HTTP 5xx 0 over the 3 recorded days. LLM fallbacks 0 over 7 days. Pages were reachable |
| Sample size | most single-page deltas are under 30 clicks. Rates on under 500 impressions are indicative only |
| Automated traffic | 2026-11-06 and 2026-11-10 contain automated sessions (section 4). GA4 totals include them |

---

## 4. Lever 1 — Growth, W vs P (GA4 `--trend`, GSC page trend, 100% coverage)

| metric | W | P | change |
|---|---:|---:|---:|
| GA4 sessions | 879 | 479 | **+83.5%** |
| GA4 active users | 731 | 367 | +99.2% |
| GA4 new users | 723 | 358 | +102.0% |
| GA4 engaged sessions | 380 | 209 | +81.8% |
| engagement seconds per session | 116 | 96 | +21% (derived) |
| GSC impressions (page rows) | 33,774 | 15,978 | **+111%** |
| GSC clicks | 477 | 173 | **+176%** |
| GSC CTR | 1.41% | 1.08% | +0.33 pt |
| Returning user-days (`ga4-daily.json`, W only) | 89 = 11.4% | **not measured** (the daily export has one window) | – |

| GA4 channel | sessions W vs P | engaged W vs P | engaged rate W vs P |
|---|---|---|---|
| Organic Search | 584 vs 243 (**+140%**) | 326 vs 125 | 55.8% vs 51.4% |
| Direct | 291 vs 211 (+38%) | **53 vs 71 (−25%)** | **18.2% vs 33.6%** |
| AI Assistant | **5 vs 19 (−74%)** | 0 vs 12 | 0% vs 63% |
| Unassigned | 0 vs 7 | – | – |

Organic search accounts for 341 of the 400 added sessions (85%). **Direct added 80 sessions and lost 18 engaged ones: it is the weakest cohort, and its automated share is not determined** (no cohort file; #1364 open). The channel that went the wrong way is AI Assistant, with small numbers (cause not determined).

### Which page groups drive it (GSC page trend, impressions P → W / clicks P → W)

| group | impressions | clicks |
|---|---|---|
| `/learn/*` | 14,717 → 31,469 | 147 → 410 |
| `/muhurat/*` | 178 → 939 | 10 → 35 |
| `/numerology*` | 3 → 233 | 1 → 11 |
| `/panchang*` | 69 → 171 | 1 → 2 |
| `/matching` | 343 → 112 | 1 → 3 |
| home | 144 → 211 | 9 → 9 |

Biggest page risers by impressions (P → W): `gochar-2026` 438 → 4,042; `jupiter-in-10th` 738 → 2,590; `7th-lord` 523 → 2,161; `planets-in-7th` 369 → 1,974; `muhurat/griha-pravesh` 52 → 803. These five are 53% of the added impressions.

**Seasonal vs structural.** Mostly structural (a spread across ~130 `/learn` pages and the muhurat and numerology tools), except `gochar-2026` (20% of the gain, year-bound). No year-earlier window exists, so a seasonal share cannot be stated.

### Daily shape (W)

| item | reading |
|---|---|
| GSC impressions | 1,032–1,433 per day through 11-15, **798–908 on 2026-11-16 → 11-19** (position stayed 6.0–7.4), 1,594–1,720 on 11-24 → 11-26. Cause of the dip not determined |
| GSC clicks, best day | 2026-11-23: **36 clicks** (CTR 2.86%, impressions 1,260), the highest in W |
| Discover | **0 clicks and 0 impressions on every day**, so no spike in W is Discover |
| Median GA4 daily sessions | 30 |

### Every day in `spikes` and `watch` (GA4 `ga4-anomalies.json`, median 24 active users)

| date | users | tier | source and what it is | GSC clicks that day |
|---|---:|---|---|---:|
| 2026-11-06 | 57 | spike | **Mixed, 19 of 50 sessions with zero engagement**, mostly browser "(not set)" and Chrome desktop, United States, landings across `/rashifal/aries`, `/r/zzzzzz`, `/numerology`, `/kundli`. **Automated traffic, not growth**; the other ~31 look like readers (organic reading the rahu, 7th-lord, sade-sati pages) | 17 |
| 2026-11-15 | 51 | spike | google / organic on `rahu-mahadasha-ketu-antardasha` (6 sessions, 83% engaged, 242 s), plus Direct to `/panchang/2026-12-02` (5 sessions, 0% engaged, 1.6 s), Direct to `/kundli` (3, 0 engaged). Readers on mobile in India plus a small automated-looking Direct group. **The file's "likely Discover" reading does not hold: Discover is 0 that day** and GSC clicks were flat | 14 |
| 2026-11-10 | 40 | watch | **Mixed, 21 of 35 sessions with zero engagement**, US desktop, landings `/matching`, `/numerology`, `bing / organic` to `/numerology` (4 sessions, 0 engaged). **Automated**, not growth | 14 |
| 2026-11-23 | 38 | watch | google / organic, `/muhurat/griha-pravesh` (4 sessions, 50% engaged), mostly Chrome mobile India. **Real readers, search-driven**: matches the 36-click GSC day | 36 |
| 2026-11-27 | 38 | watch | google / organic on `7th-lord-placement-marriage-guide` (4 sessions, 50% engaged, 110 s). Real readers | 26 |
| 2026-11-24 | 37 | watch | google / organic on `chronic-health-issues-kundli` (5 sessions, 45% engaged, 61 s). Real readers | 22 |
| 2026-11-12 | 34 | watch | google / organic on `muhurat/griha-pravesh` (4 sessions, 38% engaged). Real readers | 24 |

`admin_sessions`: **7 in W, all before the fix** (2026-11-04: 2, 11-05: 3, 11-09: 2). **0 on every day from 2026-11-12 onward**. No internal-traffic leak after #735, so nothing to file.

---

## 5. Lever 2 — Where time is spent (`verify-first.json` and `ga4.json`, W, GA4 engaged sessions)

| page | sessions | engaged | engaged rate | avg engagement | GSC impressions | position |
|---|---:|---:|---:|---:|---:|---:|
| `/learn/rahu-mahadasha-ketu-antardasha` | 62 | 37 | 60% | 118 s | 2,811 | 6.6 |
| `/` | 59 | 34 | 58% | **255 s** | 211 | 5.4 |
| `/muhurat/griha-pravesh` | 38 | 33 | **87%** | 88 s | 803 | 6.3 |
| `/learn/10th-lord-in-6th-house-career` | 30 | 20 | 67% | 172 s | 764 | 7.2 |
| `/learn/gochar-2026-planetary-transits` | 48 | 17 | **35%** | **37 s** | 4,042 | 4.6 |
| `/learn/career-during-sade-sati` | 34 | 17 | 50% | 234 s | 1,402 | 5.4 |
| `/learn/7th-lord-placement-marriage-guide` | 44 | 16 | **36%** | 50 s | 2,161 | 6.9 |
| `/learn/jupiter-in-10th-house-career` | 39 | 15 | 38% | 68 s | 2,590 | 6.8 |
| `/learn/sade-sati` | 26 | 15 | 58% | 209 s | 1,953 | 7.4 |
| `/learn/mercury-remedies` | 16 | 13 | **81%** | **299 s** | 530 | 6.0 |

| group (GA4 landings, W) | sessions | engaged rate | avg engagement |
|---|---:|---:|---:|
| `/learn/*` | 612 | 43% | 115 s |
| home | 59 | 58% | 255 s |
| `/muhurat/*` | 52 | **79%** | 92 s |
| `/kundli` | 23 | 43% | 147 s |
| `/rashifal*` | 23 | 22% | 101 s |
| `/numerology` | 18 | 44% | 143 s |
| `/panchang*` | 16 | 19% | 81 s |
| `/matching` | 12 | **8%** | 20 s |
| `/ask` | 9 | 56% | 69 s |

Site-wide pages per session (session-weighted): **1.83**; organic only: 1.95. Short-stay pages with real volume: `gochar-2026` (37 s), `chronic-health-issues-kundli` (25 sessions, 6 engaged, 22 s), `sun-mahadasha` (15 sessions, 4 engaged, 13 s), `planets-in-7th-house` (22 sessions, 5 engaged, 54 s). Whether those are bad-intent or badly framed landings is **not determined** (#1534 is the open export). The best tool landing by quality is `/muhurat/griha-pravesh` (87% engaged), and it is the page growing fastest in the tool group.

**Tool funnel, W (`ga4-events.json`, 5,396 events).**

| event | count | note |
|---|---:|---|
| `form_start` | 86 | |
| `tool_submitted` | 76 | |
| `kundli_generated` | 48 | |
| `ask_answered` | 117 | |
| `cta_click` | 32 | 3.6% of 879 sessions; exists only since 2026-11-03 |
| `muhurat_searched` | 11 | partial history, since 2026-11-18 |
| `matching_completed` | 5 | partial history, since 2026-11-18 |
| `dosha_check_completed` | 4 | partial history |
| `numerology_completed` | 3 | partial history |
| `subscribe_completed` | **0** | measured zero over W |

---

## 6. Lever 3 — Errors

| source | reading |
|---|---|
| `llm-usage.json`, 7 days to 2026-11-30 | 148 calls, 114 cache hits (77%), **0 fallbacks**, 0 HTTP 5xx, but 5xx counter covers **3 of 7 days** (2026-11-24 → 11-30) |
| `verify-production.yml`, last 30 runs | 30 of 30 `success`; latest 2026-11-29T20:01Z. Earlier reports counted 10 failures; those runs are older than the last 30 and were **not read** |
| routes with errors or fallbacks | none in this file |

| route (7 days) | calls | hit rate | input tokens per measured call |
|---|---:|---:|---|
| `natal` | 92 | 89% | **6,695** (10 measured calls) |
| `rashifal` | 28 | 100% | not measured: all 28 were cache hits, so no provider call ran in this file |
| `ask` | 15 | 0% | 2,007 |
| `today` | 10 | 40% | 1,919 |
| `matching` | 2 | 0% | 1,838 |
| `monthly` | 1 | 0% | 2,100 |

Token budget reading: peak measured day 34,941 tokens (2026-11-27), against the 200,000 TPD ceiling for the daily path. One `natal` miss measures 6,695 input tokens, which is 84% of one model's 8,000 TPM bucket. Two natal misses inside a minute would overflow the first model, and the chain is built for that. Not a finding today (0 fallbacks), but the headroom per call is small. The rashifal nightly job's tokens are in no file I read.

---

## 7. Lever 4 — Search demand (query export, coverage **14%** of W impressions: partial view)

GSC query trend, W vs P. Pages are named by topic, because no query-to-page export exists (#1432, #1437 open).

| theme / query (W impressions, P) | position | clicks | existing page | read |
|---|---:|---:|---|---|
| "rahu mahadasha ketu antardasha" 288 (314) | 6.4 (P 8.6) | 10 | `/learn/rahu-mahadasha-ketu-antardasha/` | converts at 3.5%; the one query with real clicks; improving |
| "sun debilitated in which sign" 275 (113) | 7.2 | 1 | `/learn/debilitated-sun-career/` | the page with the biggest CTR gap, see #835 above |
| "sun is debilitated in which sign" 138 (45) | 6.1 | 0 | same | position 6.1, 0 clicks |
| "sun debilitation degree" 64 (0) | 6.5 | 0 | same page; whether its text answers the query is **not determined** | new demand this window |
| "jupiter in 10th house" 187 (31) | 9.8 | 0 | `/learn/jupiter-in-10th-house-career/` | impressions up 6×, position 9.8 |
| "guru in 10th house" 97 (26) | 8.4 | 0 | same | |
| "which mahadasha is best for career" 72 (4) | 8.5 | 0 | `/learn/vimshottari-dasha-explained/` (the #1072 target) | not moved to ≤ 6.0 |
| "10th lord in 6th house" 70 (35) | 8.8 | 1 | `/learn/10th-lord-in-6th-house-career/` | |
| "bhagya chart" 30 (15) | 6.7 | 3 | home | brand-adjacent, 10% CTR |
| "yes" 134 (24) | **3.8** | 0 | **no page I can name** | not an astrology query. Unexplained and not actionable until a query-to-page map exists |

Of 1,157 queries in W, 31 produced any click (44 clicks, 0.9% of visible impressions). **Queries with no page: not determinable from this export.** I name no new page. Every astrology theme above already has a page. The one pair that may cannibalise is `7th-lord-placement-marriage-guide` and `planets-in-7th-house-marriage` (1,974 and 2,161 impressions at 6.5 and 6.9): not measured.

---

## 8. Lever 5 — Content opportunities (dates from `festival_registry.py` only; not checked against an almanac this run)

Registry entries from 2026-11-30 to 2027-01-29 (`upcoming(…, months=2)`):

| date | festival (registry slug) | `/learn` article | other page |
|---|---|---|---|
| **2026-12-01 (tomorrow)** | kalabhairav-jayanti | none | `/festivals` (225 impressions in W, position **42.2**, 0 clicks) |
| 2026-12-14 | vivah-panchami | none | `/festivals`, `/learn/vivah-muhurat-2027/` (12 impressions, Crawled - currently not indexed) |
| 2026-12-20 | gita-jayanti | none | `/festivals` |
| 2026-12-23 | dattatreya-jayanti | none | `/festivals` |
| 2027-01-15 | makar-sankranti, pongal | none | `/festivals` |

The registry holds **6 entries in 8 weeks** and none has a learn article. It has no Ekadashi or Lohri row; absence from the registry is not absence from the calendar, and I assert no date outside it. Demand for any of them is **not measured** (the query export is 14% and shows none).

Time-bound pages that exist (W impressions): `/panchang/2026-12-02` 67 at position 9.1 (not a registry date; reason for demand not determined, and Direct sent 5 zero-engagement sessions to it on 2026-11-15), `/learn/vivah-muhurat-2027/` 12, `/learn/griha-pravesh-muhurat-2026-2027/` 0 (Crawled - currently not indexed).

**Annual page whose year is ending: `gochar-2026`.** 4,042 impressions at position 4.6, the top page, 12% of page-row impressions, 37 s average engagement. Its successor `gochar-2027-planetary-transits` (PR #1148, 2026-11-17) is **Discovered - currently not indexed**, `lastCrawlTime` null, 0 impressions. #1606 (in-body links, PR #1607) and #1571 (indexing request ordering, PR #1574) shipped 2026-11-28 and 11-29 and are pending. Nothing to add; product-manager decides.

---

## 9. Lever 6 — Index status (`measure/index-status.json`, generated 2026-11-30T02:47Z, 214 of 214 URLs inspected)

| status | URLs |
|---|---:|
| Submitted and indexed | 165 |
| Crawled - currently not indexed | 27 |
| Discovered - currently not indexed | 17 |
| URL is unknown to Google | 5 |
| flagged "changed after last crawl" | 168 |
| canonical mismatch / blocked / errors | 0 / 0 / 0 |

Not indexed, ranked by value:

| page | impressions (W) | status | note |
|---|---:|---|---|
| `/learn/ashwini-nakshatra/` | 61 | Crawled - currently not indexed (crawled 2026-09-18) | |
| `/learn/vivah-muhurat-2027/` | 12 | Crawled - currently not indexed | first on `request_indexing` |
| `/learn/gochar-2027-planetary-transits/` | 0 | Discovered, never crawled | second on `request_indexing`; pending #1606/#1571 |
| `/learn/griha-pravesh-muhurat-2026-2027/` | 0 | Crawled - currently not indexed | |
| **`/muhurat`, `/dasha`, `/panchang` hubs** | 0 | **Discovered, `lastCrawlTime` null** | each returns HTTP 200 on production with `<meta name="robots" content="index, follow">`, sits in the sitemap, and is linked from the home page 2, 2 and 4 times. So robots, status, sitemap and links are not the cause. Why Google has not crawled the three tool hubs is **not determined**. I could not name a repo-side lever, so no issue is filed; #1065 tracks the capture |

Changed after Google's last crawl, largest by impressions (all indexed, so the edit has not been re-fetched): `gochar-2026` (4,042; crawled 2026-11-23, changed 2026-11-29), `7th-lord` (2,161), `planets-in-7th-house` (1,974), `sade-sati` (1,953; crawled 11-20, changed 11-26), `career-during-sade-sati` (1,402), `rahu-mahadasha-career-problems` (1,203; crawled **11-11**, changed 11-27), `muhurat/griha-pravesh` (803; crawled **11-08**, changed 11-28). Any CTR or position change on these in W precedes Google reading the newest copy.

---

## 10. Lever 7 — Measurement gaps against my last three reports (2026-11-27, 11-28, 11-29)

| gap | in all three? | this run | open issue |
|---|---|---|---|
| objective's "ten highest-impression queries" cannot be named (query export is 14%) | yes | still true | none, and **none can fix it**: Google withholds the 86%. The page proxy in section 1 is the stand-in. The wording is chief's |
| per-page × per-day export (the `/matching` fall, deploy splits) | yes | not in this run's inputs | #953, #1076, #490 |
| share of Direct that is automated | yes | no cohort file; two days (11-06, 11-10) show it in the anomaly file, 40 of 85 sessions without engagement | #1364 |
| query-to-page map | yes | no file | #1432, #1437 |
| short-stay landings: broken, bad-intent, or unrouted | yes | unresolved; `chronic-health-issues-kundli` and `sun-mahadasha` repeat | #1534 |
| `page_location` query strings in GA4 | 11-29 only | not read | #1237 |
| HTTP 5xx per route | 11-27 only | **present, 3 of 7 days, 0 errors** | #1506 closed |
| rashifal token cost | in all three as "not measured" | all 28 calls were cache hits, so there is nothing to meter on the request path. The nightly job's tokens are unmeasured, and that is a **different** gap from the one the table has been recording | none; **not filed**, because I cannot show that a measurement is possible from files I read |
| index capture | partial earlier | **present**, 214 of 214 | – |
| GA4 vs `ga4-daily` session gap (882 vs 879) | yes, small | not reconciled | none needed |

Every gap in all three reports has an open issue, with the rashifal case discussed above. **No gap issue was filed.** No finding issue was filed either: #1600 already covers the `gochar-2026` CTR gap, #1076 covers `/matching`, and #1364 covers Direct.

### Funnel, kundli (#1068, #1272)

| item | reading |
|---|---|
| GA4 `kundli_generated`, W | 48 |
| server-side fresh generations (`kundli-submissions.json`, window 2026-11-03 → 11-30) | 41 over every known day; **10 non-probe over only 8 listed `non_probe_dates`** |
| ratio GA4 / server | **not computable**: the GA4 window starts 2026-10-31, before the collector's first day (2026-11-03), and only 8 dates are marked non-probe. The `non_probe_dates` do not cover the GA4 window. I do not divide `fresh_generations` by GA4 |

Already stated once on #1068 (2026-11-26); not repeated.

---

## 11. What I could not determine, and the one measurement that settles each

| not determined | measurement |
|---|---|
| the ten highest-impression queries | none exists; Google withholds 86%. Name the proxy in OBJECTIVE.md (chief) |
| cause of `/matching` falling 4.4 → 10.5 | per-page × per-day export (#953) |
| whether short-stay pages are bad-intent landings | landing × event export (`--journeys`, #1534) |
| automated share of Direct (291 sessions, 18% engaged) | a cohort file (#1364) |
| which page serves a given query | query × page export (#1432, #1437) |
| seasonal share of the +111% impressions | a year-earlier window: none exists (the site is too young) |
| cause of the 2026-11-16 → 11-19 impression dip (798–908 per day) | per-day × per-page GSC export |
| cause of AI Assistant sessions falling 19 → 5 | no landing split for that channel in this run |
| why Google has not crawled `/muhurat`, `/dasha`, `/panchang` | not a file I have; a URL Inspection of the live URL after a request, not available through this API |
| the "yes" query (134 impressions at 3.8) | query × page export |
| rashifal nightly job token cost | the job's own usage record, in no file here |
| the 2026-11-29 ships' effect (#1600, #1606) | W of 2026-11-30 → 2026-12-27, readable 2026-12-30 |

## 12. What I did this run

| action | detail |
|---|---|
| comments posted | **#1606** (pending, scoreable from 2026-12-30, with baseline index state and the #1602/#1612 confound) and **#1571** (pending, scoreable from 2027-02-28, with the structural read of `request_indexing`) |
| comments not posted | all other pending issues already hold their one note; nothing changed enough to post again. #508's contradiction on position is stated in this report and in the issue's 2026-11-19 comment |
| timers | `/tmp/analyst-timers.txt`, 21 lines: #426, #508, #553, #570, #685, #518, #528, #735, #835, #1073, #1074, #1075, #1071, #1072, #1322, #1325, #1336, #1070, #1600, #1606, #1571. #1600 is open (its ship merged 2026-11-29), included so its score is queued |
| issues filed | none |
| code changed | none |
