# Analyst report, 2026-12-29

**Windows.** W = 2026-11-29 → 2026-12-26 (GSC and GA4 both end 3 days back). P = 2026-11-01 → 2026-11-28, the 28 days before. Every number below is from the files named in the run prompt, read this run, unless it says "issue comment" (read from `gh` this run).

**Coverage, stated once.**

| source | W coverage | note |
|---|---|---|
| GSC page mode (`gsc-all.json`, `gsc-band.json`) | 100% of 62,279 impressions, 768 clicks, not truncated | `--band` printed 132 pages at position 6-20 = 38,866 impressions = **62%** (`emitted_coverage_pct`) |
| GSC P (`gsc-trend-page.json`) | rows sum to 34,216 impressions, 480 clicks; the file gives no P coverage figure | P/W comparisons use row sums on both sides |
| GSC query mode (`gsc-trend-query.json`, `gsc-query-page.json`) | **27%** of impressions (17,012 of 62,279) | a partial view; Google withholds the rest. Nothing below generalises from it to the whole band |
| GA4 (`ga4.json`) | 100% of 1,505 sessions, 248 landing x channel rows, 170 landings, not truncated | landings folded for query strings and trailing slashes: 145 paths |
| Discover (`gsc-discover.json`) | 0 clicks, 0 impressions on all 28 days | |

**Headline.**
1. Search is growing for real: GSC impressions +82.6% and clicks +60.0% against P. Organic Search sessions are +46.9% and its engaged sessions +39.5%.
2. A third of the new impressions (+9,754 of +28,249) and 48% of the new clicks (+137 of +288) are one page, `/hi/rashifal`, which had 40 impressions and 0 clicks in P and has 9,794 impressions and 137 clicks in W, at average position 21.8. Without it, impressions are +54.1% and clicks +31.5%.
3. The GA4 headline (sessions +65.6%, users +69.3%) is inflated by Direct. Direct is 613 sessions vs 311 (+97.1%), and the flagged zero-engagement share of Direct went from 30.9% to 50.1%, **+19.2 points**. GA4 engaged sessions are +40.3% and total engagement time is **+0.2%**. Neither is growth in the same sense as the session count.
4. 0 of the 10 highest-impression visible queries sit in the top 5 (§1). Eight of the ten are Hindi-rashifal queries on `/hi/rashifal`.
5. Scored this run: #2307 MET (presence test), #2245 MET on the code half. 29 timer lines are written (28 pending issues plus #2228) in `/tmp/analyst-timers.txt`. #1600 and #1606 become scoreable tomorrow, 2026-12-30.

---

## 1. The 6-20 band against OBJECTIVE.md

OBJECTIVE.md's lever: *move the 6-20 band into the top 5 on the ten highest-impression queries.* North star: organic sessions.

**Band, W, page mode (`gsc-band.json`; a page's `position` is its average across its queries).**

| | W |
|---|---:|
| Pages at average position 6-20 | 132 |
| Their impressions | 38,866 (62% of 62,279) |
| Their clicks | 470 (61% of 768) |
| Band weighted CTR | 1.21% |
| Median CTR of band pages with ≥100 impressions (39 pages) | 0.95% |
| Band pages at position ≤10 / >10 | 108 pages, 35,683 impressions / 24 pages, 3,183 impressions |

Almost all band weight is already 1-2 places from page one: 32,393 of 38,866 impressions are on pages at position ≤ 8.

**Ranked by the file's `band_opportunity` (W; P is `gsc-trend-page.json`).**

| # | page | impr | clicks | CTR | pos W (P) | read |
|---|---|---:|---:|---:|---|---|
| 1 | /learn/7th-lord-placement-marriage-guide/ | 7,212 | 116 | 1.61% | 7.2 (6.9) | impressions 2,257 → 7,212, clicks 24 → 116 |
| 2 | /learn/jupiter-in-10th-house-career/ | 3,932 | 47 | 1.20% | 6.7 (6.9) | at band CTR |
| 3 | /learn/planets-in-7th-house-marriage/ | 2,744 | 8 | **0.29%** | 6.5 (6.4) | **CTR outlier**; clicks 20 → 8 on more impressions |
| 4 | /learn/sade-sati/ | 1,710 | 9 | **0.53%** | 12.3 (8.3) | **decay**: position -4.0, clicks 17 → 9 |
| 5 | /learn/debilitated-sun-career/ | 1,789 | 17 | 0.95% | 6.7 (6.3) | impressions 2,517 → 1,789 |
| 6 | /learn/panch-mahapurush-yoga/ | 1,498 | 5 | **0.33%** | 7.2 | **CTR outlier**; clicks 17 → 5 |
| 7 | /learn/rahu-mahadasha-ketu-antardasha/ | 1,932 | 43 | 2.23% | 6.8 (6.6) | healthy CTR; impressions 2,731 → 1,932, clicks 52 → 43 |
| 8 | /muhurat/griha-pravesh | 1,400 | 26 | 1.86% | 7.2 (6.3) | impressions 845 → 1,400 |
| 9 | /learn/rahu-mahadasha-career-problems/ | 1,151 | 22 | 1.91% | 6.0 (5.8) | healthy |
| 10 | /learn/rahu-in-vedic-astrology/ | 930 | 10 | 1.08% | 9.0 (8.0) | impressions 370 → 930 |

**The ten highest-impression queries in the 27% query view (`gsc-query-page.json`), W.**

| query | serving page | impr | clicks | pos |
|---|---|---:|---:|---:|
| rashifal | /hi/rashifal | 2,961 | 51 | 20.3 |
| aaj ka rashifal | /hi/rashifal | 1,763 | 23 | 26.3 |
| rashifal today | /hi/rashifal | 704 | 8 | 17.5 |
| today rashifal | /hi/rashifal | 620 | 8 | 21.5 |
| आज का राशिफल | /hi/rashifal | 436 | 2 | 23.3 |
| today rashi bhavishya | /hi/rashifal | 266 | 0 | 11.7 |
| jupiter in 10th house | /learn/jupiter-in-10th-house-career/ | 219 | 0 | 8.1 |
| राशिफल | /hi/rashifal | 210 | 3 | 22.9 |
| today's rashi bhavishya | /hi/rashifal | 193 | 4 | 10.0 |
| rahu mahadasha ketu antardasha | /learn/rahu-mahadasha-ketu-antardasha/ | 189 | 8 | 6.9 |

**Against the lever: 0 of the 10 are in the top 5**, in a view that covers 27% of impressions. The lever as written is dominated by one page whose queries sit at position 10-26; that is a different problem from the one-place-off-page-one pages in the table above. Since the English head query `rashifal` (113 impressions, position 9.7, 0 clicks) is served by `/rashifal`, not `/hi/rashifal`, the two pages split the same demand.

---

## 2. CTR outliers and decay

**CTR outliers, W, against the band median of 0.95% (weighted 1.21%).**

| page | impr | clicks | CTR | pos | note |
|---|---:|---:|---:|---:|---|
| /learn/gochar-2026-planetary-transits/ | 6,145 | 17 | **0.28%** | 3.6 | top-5 page with the largest CTR gap; P was 4,129 impr, 30 clicks, 0.73%, pos 4.6. #1600 (title change, deployed 11-29) scores tomorrow; #1922 is open; product-manager ruled 12-29 to make no further edit |
| /learn/planets-in-7th-house-marriage/ | 2,744 | 8 | 0.29% | 6.5 | pending slice #2240 |
| /learn/panch-mahapurush-yoga/ | 1,498 | 5 | 0.33% | 7.2 | pending slice #2217 |
| /learn/sade-sati/ | 1,710 | 9 | 0.53% | 12.3 | pending slices #2176, #2267 |
| /learn/the-9-grahas-overview/ | 546 | 3 | 0.55% | 7.0 | |
| /learn/pushya-nakshatra/ | 856 | 6 | 0.70% | 6.4 | 5 → 856 impressions vs P; pending slice #2212 |

Whether these are title problems or query-mix problems cannot be settled from a 27% query view.

**Decay, W vs P (`gsc-trend-page.json`; P impressions ≥ 150, W ≥ 100, position worse by ≥ 1.5).**

| page | impr W / P | clicks W / P | pos W / P |
|---|---:|---:|---:|
| /learn/sade-sati/ | 1,710 / 1,947 | 9 / 17 | 12.3 / 8.3 |
| /numerology | 386 / 234 | 8 / 10 | 9.7 / 6.4 |
| /learn/kaal-sarp-dosh/ | 270 / 170 | 1 / 3 | 10.8 / 5.5 |
| /learn/manglik-dosh/ | 540 / 499 | 4 / 4 | 10.0 / 7.2 |
| /learn/vimshottari-dasha-explained/ | 368 / 440 | 5 / 3 | 10.0 / 8.4 |

**Clicks lost on pages whose impressions rose** (the CTR side of decay): gochar-2026 30 → 17, planets-in-7th 20 → 8, panch-mahapurush 17 → 5, 10th-lord-in-6th 29 → 20. Pages that lost impressions: rahu-mahadasha-ketu-antardasha -799, debilitated-sun-career -728.

---

## 3. Post-ship scoring

Scope: closed since 2026-11-14 (45 days) with a `thesis:` and a `metric:` in the body: 350 issues; 77 name a traffic or analytics surface. The other 273 are code, gate or copy metrics ("no GSC claim made") that GA4 and GSC cannot score; I did not score those. I read every analyst comment on the 77 this run.

### Posted this run

| issue | verdict | basis |
|---|---|---|
| #2307 (year-hub index requests) | **MET** on the presence test | `index-status.json` generated 2026-12-29T03:55Z, after the 12-28 deploy: `request_indexing` lists `/rashifal/2027` and `/hi/rashifal/2027` (0 of 2 before). Both are still "URL is unknown to Google", 0 impressions: a starting state, not a result |
| #2245 (bot-resistant goal metrics) | **MET** on the code half; `/admin/ops` display **not read** | `METRIC_KEYS` has `ga4_engaged_sessions_28d` and `ga4_organic_sessions_28d` (`scripts/growth_split.py:367`), value pinned at `tests/test_growth_split.py:598`. Before: `grep -c -i engaged` = 0 |
| #2228 (`q=` reaches GA4, open, partial slice merged 12-27) | **pending, scoreable from 2027-01-06** | W is entirely before the deploy. Baseline: `q` 145 events (all `/ask`, all `page_view`), `city` 31, `email` 1, `token` 0; `q` nonzero on 12-20, 12-22, 12-24, 12-26 |

### Pending, one note already on each issue (nothing re-posted), timers written to `/tmp/analyst-timers.txt`

| issue | due | issue | due |
|---|---|---|---|
| #1600 gochar-2026 title | **2026-12-30** | #2176, #2191, #2194, #2198, #2203, #2205, #2207, #2212, #2214, #2217, #2220 (eleven #267 slices) | 2027-01-25 |
| #1606 gochar-2027 crawl | **2026-12-30** | #2238, #2240, #2243, #2267 (four #267 slices) | 2027-01-26 |
| #1861 server sign-in count | 2027-01-15 | #2163 /hi/rashifal HTML readings | 2027-01-24 |
| #1912 newsletter form method | 2027-01-18 | #1639, #1690, #1920, #1926 | 2027-01-31 |
| #1969 Rashifal table at 375px | 2027-01-19 (likely unscoreable) | #1071, #1571 (gochar-2027 impressions) | 2027-02-28 |
| #2228 | 2027-01-06 | #2048 (first half) | 2027-10-16 |

The file has 29 lines. A note from 12-26 says `score-1071` already fired once on 2026-12-18, so `timers.py set` may treat it as done; I did not check that.

**Power warning for the fifteen "Slice of #267" metrics** (#2176 … #2267, 0 → 2 or 3 clicks on query subsets of 20-150 visible impressions in a 27% view): for several the chance count is already near the bar, so a result will read as inconclusive, not as a hit.

### Already scored by earlier runs (issue comments, read this run): the record, misses first

| verdict | issues |
|---|---|
| **MISS** | #1075 (rahu effects/remedies headings; head-query guard also tripped), #1073 (jupiter-in-10th headings; position 7.77 vs ≤ 7.5, clicks and guards met), #1074 (dated panchang titles; CTR 0.37% vs ≥ 4.0%), #1072 (best-mahadasha answer; position 8.8, 0 clicks), #1336 (muhurat share URL; 0 landings vs floor 10), #1325 (muhurat landing dates; all three bars), #1322 (bounce bar; cause not separable), #1017 (primary page; secondary page MET), #1065 (4 of 14 zero-impression URLs gained impressions vs ≥ 5), #1771 (`q=` privacy fix: 47 events in the 7 days after deploy vs 0) |
| **PARTIAL** | #1229 (`login` missed in GA4; `from_path` split unmeasured), #1411 and #1416 (tool_error), #1070 (journeys), #1534, #1469 |
| **MET** | #1217, #1115, #1277, #1408, #1436, #1641, #953, #1437, #1448, #2179, #2230, and #1071's guard half |
| not scoreable as written | #1178, #1226 |

Ten of the 77 traffic-surface ships are recorded MISSes; the page-level SEO ships among the earliest (#1072-#1075) all missed on their stated metric. The #267 answer-first slices are the next test of the same idea, and they are not yet scoreable.

---

## 4. Confounds

| confound | read |
|---|---|
| Concurrent ships | `git log origin/main --since=2026-11-29`: **520 commits**. Rashifal, answer-first, title and linking changes landed on band pages on 12-15, 12-19, 12-24, 12-25 (ten slices) and 12-26 (four slices). No holdout exists, so no site-level delta in §1 can be pinned on one ship |
| Seasonality | Year-end transit and yearly-forecast demand. Impressions jump on **12-24 (4,662), 12-25 (5,444), 12-26 (5,967)** against 1,527-2,208 on 12-14 → 12-22 (`gsc-daily.json`). The lift is broad: average daily impressions 12-15..12-22 → 12-24..12-26 rose on `/hi/rashifal` 337 → 1,555, `7th-lord` 216 → 583, `gochar-2026` 120 → 460, `jupiter-in-10th` 70 → 235, `saturn-in-10th` 46 → 199 (`gsc-page-daily.json`). 12-25 is also Christmas Day in the West. One year of data: season cannot be separated from ships |
| `/hi/rashifal` cause | impressions were 6-19 a day through 12-10, **347 on 12-11**, ~265-480 through 12-22, then 924 / 1,259 / 1,552 / 1,853 on 12-23..12-26. Position was 29-30 on 12-18..12-22, **20.7 on 12-23**, 13.2 on 12-26. The #2165 HTML change deployed 12-24 19:33Z, **after** the 12-23 jump began, so the move predates that ship. Cause **not determined** from our files |
| Page reachable | `verify-production.yml`, last 100 runs 2026-12-24 → 12-29: 98 success, **1 failure** (2026-12-27T03:17Z, run 52049560718 on `4e244eaf`, the #2286 commit: "could not reach the natal reading (HTTP 400) and it is not the over-quota page"), 1 cancelled (12-24). The 20 most recent runs, 12-27 → 12-29, are all success. LLM: 0 fallbacks, 0 HTTP 5xx over 12-23 → 12-29 (§6, lever 3). No band page was unreachable in W |
| Sample size | Most page-level clicks are 5-50 in 28 days. A CTR move under about 1 point on under 2,000 impressions is within noise. GA4 per-page engaged sessions are tens |
| Automated traffic | 50.1% of Direct sessions are in flagged zero-engagement cohorts (§6, lever 6b/6c). GA4 sessions and users are inflated by it; GSC is not |

---

## 5. The owner's levers

### Lever 1: Growth, W vs P

| metric | W | P | change |
|---|---:|---:|---:|
| GA4 sessions (`ga4-trend.json`) | 1,505 | 909 | +65.6% |
| GA4 active users | 1,288 | 761 | +69.3% |
| GA4 new users | 1,287 | 751 | +71.4% |
| GA4 engaged sessions | 540 | 385 | **+40.3%** |
| GA4 engagement seconds | 100,677 | 100,521 | **+0.2%** |
| GSC impressions (page-row sums) | 62,465 | 34,216 | +82.6% |
| GSC clicks (page-row sums) | 768 | 480 | +60.0% |
| GSC impressions / clicks without `/hi/rashifal` | 52,671 / 631 | 34,176 / 480 | +54.1% / +31.5% |
| Returning share (user-days, `ga4-trend.json`, status ok both, ≥ 50 user-days both) | **8.9%** (125 of 1,404) | **10.5%** (88 of 839) | **-1.6 points: down** |
| Returning share, `ga4-daily.json` (W only) | 9.2% (125 user-days), status ok | | |
| Discover | 0 clicks, 0 impressions | not read | no Discover traffic on any day |
| `admin_sessions` per day | 0 on all 28 days | | no internal-traffic leak since #735 |

**By channel (`ga4-trend.json`, sessions W / P; engaged W / P).**

| channel | sessions | engaged | read |
|---|---|---|---|
| Organic Search | 871 / 593 (+46.9%) | 463 / 332 (+39.5%) | real; 0 flagged cohorts in both windows; engaged rate 53.2% (P 56.0%) |
| Direct | 613 / 311 (+97.1%) | 71 / 52 (+36.5%) | **+302 sessions add 19 engaged ones**; engaged rate 11.6% (P 16.7%) |
| AI Assistant | 8 / 5 | 5 / 0 | too small to read |
| Organic Social, Unassigned, Referral | 4, 4, 3 / 0 | 1, 0, 0 | new channels, too small to read |

**Which page groups drive the change (GSC impressions W vs P).** `/hi/rashifal` 40 → 9,794 (+9,754; clicks 0 → 137; position 36.4 → 21.8); `7th-lord` 2,257 → 7,212; `gochar-2026` 4,129 → 6,145; `jupiter-in-10th` 2,587 → 3,932; `saturn-in-10th` 722 → 1,845; `pushya-nakshatra` 5 → 856. Falls: `rahu-mahadasha-ketu-antardasha` -799, `debilitated-sun-career` -728, `sade-sati` -237. 178 page rows in W vs 139 in P. **Seasonal vs structural:** `/hi/rashifal` is a new surface and structural so far, but whether it lasts is unread: two windows cannot say. The 12-24 → 12-26 lift is at least partly seasonal (§4).

**Every spike and watch day named (`ga4-anomalies.json`; median 43 active users; spike bar 86, watch bar 53). Discover is 0 on all of them.**

| date | users | GSC clicks that day | source | read |
|---|---:|---:|---|---|
| 12-26 (spike) | 109 | 78 | google / organic: `/hi/rashifal` 28 sessions (54% engaged), plus `/`, 7th-lord, rahu-ketu; tech: Chrome / mobile / India 52 sessions (58% engaged, 82 s) **and** Chrome / desktop / Singapore 16 sessions, 0 engaged | **real organic readers plus an automated cohort**. The explainer's "flat Search Console clicks usually means Discover" does not hold: clicks were 78 and Discover is 0 |
| 12-25 (spike) | 93 | 85 | google / organic: `/hi/rashifal` 20 sessions (50% engaged), 7th-lord 9, jupiter-in-10th 6; Chrome / mobile / India 41 sessions (37% engaged); Singapore desktop 9 and China desktop 8, both 0 engaged | **real organic, the one day with a clear click spike (median ~21)**; automated cohorts ride on it |
| 12-24 (watch) | 56 | 41 | google / organic: `/hi/rashifal` 15 sessions (73% engaged), 7th-lord 8 | real readers |
| 12-22 (watch) | 60 | 24 | (direct) → `/learn/sade-sati/` 9 sessions, 0 engaged; 18 of 48 sessions zero engagement (Singapore 6, Android Webview / China 5) | **mixed; the automated share is not growth** |
| 12-15 (watch) | 67 | 24 | (direct) → 7th-lord 11 and planets-in-7th 10, both 0 engaged; 18 of 56 zero engagement (Singapore 14) | **mixed; automated share not growth** |
| 12-08 (watch) | 60 | 31 | (direct) → planets-in-7th 5; 20 of 55 zero engagement (Singapore 8, US 7, China 3) | **mixed** |
| 12-05 (watch) | 62 | 29 | google / organic → jupiter-in-10th 5; 15 of 45 zero engagement (Singapore 8, Indonesia 3, Vietnam 2) | **mixed**: real readers plus an automated cohort |

`watch_omitted` is 0.

### Lever 2: Where time is spent (`verify-first.json`, `ga4.json` folded; W)

| page | sessions | engaged | engaged rate | avg engagement | GSC impr, pos |
|---|---:|---:|---:|---:|---|
| /learn/7th-lord-placement-marriage-guide | 148 | 61 | 41% | 76 s | 7,212, 7.2 |
| /hi/rashifal | 108 | 62 | 57% | **22 s** | 9,794, 21.8 |
| / | 102 | 52 | 51% | **164 s** | 329, 6.3 |
| /learn/jupiter-in-10th-house-career | 55 | 28 | 51% | 106 s | 3,932, 6.7 |
| /learn/rahu-mahadasha-ketu-antardasha | 47 | 26 | 55% | 169 s | 1,932, 6.8 |
| /muhurat/griha-pravesh | 45 | 31 | **69%** | 62 s | 1,400, 7.2 |
| /learn/career-during-sade-sati | 43 | 20 | 47% | 177 s | 1,706, 5.1 |
| /learn/saturn-in-10th-house-career | 43 | 17 | 40% | 111 s | 1,845, 6.0 |
| /learn/debilitated-sun-career | 24 | 14 | 58% | 133 s | 1,789, 6.7 |
| /panchang | 32 | 14 | 44% | 65 s | 0 impressions (no search traffic) |

The home page holds readers longest (164 s) with 102 landings. `/hi/rashifal` is the biggest search surface and holds readers 22 s on average.

**Tool funnel, W (`ga4-events.json`, 1,505 sessions).**

| event | count | note |
|---|---:|---|
| tool_submitted | 234 | |
| ask_answered | 108 | |
| kundli_generated | 66 | 4.4% of sessions |
| muhurat_searched | 41 | |
| cta_click | 30 | **all 30 from `/learn/` pages**; 0 from rashifal pages, because that tracking began 2026-12-28, after W ended. **Rashifal clicks: not measured**, never zero |
| share | 30 | |
| numerology_completed / matching_completed / dosha_check_completed | 6 / 3 / 3 | |
| subscribe_completed, tool_error, language_switched | 1, 1, 2 | |
| `login` | not in the 20 rows | 0 |

Server side (`kundli-submissions.json`): 79 fresh kundlis over 2026-12-02 → 12-29 on the 26 known days (12-23 and 12-25 unknown). **GA4 ratio not computable**: the GA4 window starts 11-29, before the collector's `window.from` of 12-02, and two dates in the server window are unknown. Sign-ins (`signins.json`, instrumented from 12-17): 0 on all 11 known days; over the 8 known days inside W (12-17..12-22, 12-24, 12-26) GA4 `login` is also absent, so both say 0 sign-ins.

**Second page (`ga4-leaving.json`, Direct and Unassigned left out; 15 busiest of 81 landings).**

| landing | sessions | went on | rate | avg engagement |
|---|---:|---:|---:|---:|
| /learn/jupiter-in-10th-house-career | 51 | 0 | **0.0%** | 114 s |
| /hi/rashifal | 107 | 4 | **3.7%** | 23 s |
| /learn/saturn-in-10th-house-career | 38 | 2 | 5.3% | 84 s |
| /learn/7th-lord-placement-marriage-guide | 118 | 8 | 6.8% | 95 s |
| /muhurat/griha-pravesh | 38 | 18 | 47.4% | 67 s |
| / | 34 | 22 | 64.7% | 219 s |

Of the three busiest landings, the lowest `went_on_rate` are jupiter-in-10th (0 of 51), `/hi/rashifal` (4 of 107, a "went on" there means a page that is not a sign's page) and 7th-lord (8 of 118). No open issue carries a `<!-- leave-check -->` marker, so nothing is scored from this file.

### Lever 3: Errors

| source | read |
|---|---|
| `llm-usage.json`, 7 days 2026-12-23 → 12-29 | 227 calls, 162 cache hits (71%), **0 fallbacks, 0 HTTP 5xx** on all 7 recorded days. 239,550 input and 50,196 output tokens. Peak day 2026-12-28: 85,475 measured tokens, 54,768 of them on `openai/gpt-oss-20b` (the file also reports `peak_day_tokens` 15,172; I do not reconcile the two) |
| by route | natal 158 calls, 134 hits (84%), 6,649 tokens/call over 24 measured calls; **ask 30 calls, 0 hits, 1,983 tokens/call**; rashifal 28 calls, 28 hits, tokens not measured; matching 8, 0 hits, 1,898/call; today 2; dasha_deep_dive 1 |
| `verify-production.yml` | see §4: 1 failure in the last 100 runs, 12-27 03:17Z, natal reading HTTP 400; the 20 most recent runs, 12-27 → 12-29, are green. I did not trace the cause of the 400 and no issue for it was found |
| GA4 `tool_error` | 1 event in W |
| privacy | `q=` in GA4 `page_location`: 145 events, all `/ask`, tracked by open #2228 (§3). `city=` 31, `email=` 1 |

### Lever 4: Search demand (`gsc-query-page.json`, `gsc-trend-query.json`: **27% coverage**, partial)

| theme | visible impr | clicks | wtd pos | existing page |
|---|---:|---:|---:|---|
| rashifal / horoscope today (English and Hindi script) | 7,191 | 108 | 21.6 | `/hi/rashifal` serves nearly all; `/rashifal` serves the English `rashifal` query (113 impr, pos 9.7, 0 clicks). Open: #2345 (no Latin-script name in `/hi/rashifal`'s title; 6,827 of 7,537 impressions are Latin-script queries at position 19-28) |
| 7th lord / 7th house | 1,590 | 24 | 9.2 | `/learn/7th-lord-placement-marriage-guide/` and `planets-in-7th-house-marriage` (slices shipped #2191, #2220, #2240) |
| 10th house / 10th lord | 1,140 | 8 | 8.2 | `jupiter-in-10th-house-career`, `10th-lord-in-6th-house-career` |
| Jupiter / guru | 797 | 5 | 8.2 | same Jupiter page |
| mahadasha | 682 | 16 | 8.0 | rahu and marriage-timing pages |
| sade sati | 408 | 1 | 25.0 | `/learn/sade-sati/`; the largest query is "aries sade sati start and end date", 52 impr, pos 10.4, 0 clicks (slice #2176 shipped) |
| 2027 (festival and year queries) | 252 | 0 | 20.0 | festival pages; "holi 2027" 28 impr pos 13.6, "malamas 2027" 23 pos 8.5 → `vivah-muhurat-2027`, "pongal sankranti 2027" 10 impr |

**Queries with no page:** none found. Every row in `gsc-query-page.json` names a serving page; the question is rank, not absence. The one new demand worth a name is the Latin-script `rashifal` family on a Hindi-titled page (#2345).

### Lever 5: Content opportunities (dates from `festival_registry.py`, read this run, for 2026-12-29 → 2027-02-23)

| date | festival | page | status |
|---|---|---|---|
| 2027-01-15 | Makar Sankranti and Pongal | `/learn/makar-sankranti-2027`, `/learn/pongal-2027` exist (Drik Panchang, New Delhi) | both "Submitted and indexed" (crawled 12-22); W impressions 69 and 52. Visible queries: "pongal sankranti 2027" 10, "sunrise 15 january 2027" 6, "pongal 2027" 5. #1639's score is due 2027-01-31 |
| 2027-02-11 | Vasant Panchami | `/learn/vasant-panchami-2027` exists | "Submitted and indexed", last crawled 2026-12-12, 33 impressions in W |

No other registry festival falls in the 8 weeks. **Annual pages whose year is ending:** `gochar-2026` (6,145 impressions, position 3.6, the top-5 CTR outlier) has a sibling, `gochar-2027` (185 impressions, "Submitted and indexed", last crawled 2026-12-13); GA4 landings: 26 sessions on gochar-2027, 22 of them Direct with 1 engaged. `rashifal-2027` has 10 impressions at position 6.6 on `/learn/rashifal-2027/`; `/rashifal/2027` and `/hi/rashifal/2027` are not known to Google yet (#2307 requests it).

### Lever 6: Index status (`index-status.json`, generated 2026-12-29T03:55Z, 258 of 258 inspected, not partial)

| | count |
|---|---:|
| Submitted and indexed | 214 |
| Crawled, currently not indexed | 23 |
| URL unknown to Google | 14 |
| Discovered, currently not indexed | 7 |
| Changed after Google's last crawl (`stale`) | **191** |
| 2027 pages indexed | 83 of 102 |

Not indexed by group: 23 `/learn` (none dated 2027), 19 pages whose path names 2027 (6 `/panchang/2027-*` dates; both `/rashifal/2027` hubs; 11 `/learn/*-2027` festival pages: kartika-purnima, kalabhairav-jayanti, vivah-panchami, gita-jayanti, dattatreya-jayanti, ganesh-chaturthi, nag-panchami, krishna-janmashtami, onam, rishi-panchami, plus `griha-pravesh-muhurat-2026-2027`, the only one "crawled, not indexed"), 1 dasha, 1 rashifal. Not-indexed pages with impressions: `venus-remedies` 39, `budha-mercury-in-vedic-astrology` 36, `second-marriage-yoga-kundli` 19, `chandra-moon-remedies` 16. Of the first 15 band pages by opportunity, 6 are stale (changed after the last crawl): `shukra-venus`, `sun-in-10th`, `rahu-mahadasha-career-problems`, `panch-mahapurush-yoga`, `7th-lord` and `pushya-nakshatra` (last crawled 2026-10-29, changed 2026-12-25). The request list holds 10 URLs: 5 "2027" pages, `dhana-yoga-wealth-combinations`, `ketu-remedies`, `rahu-remedies` (all crawled-not-indexed and losing impressions), `/hi/rashifal` and `7th-lord`.

### Lever 6b: The five exports

| export | read |
|---|---|
| `gsc-query-page.json` (#1432) | present; 2,449 rows, 27% coverage; used in §1 and lever 4 |
| `gsc-page-daily.json` (#953) | present; 178 pages, 100% coverage; used to date the `/hi/rashifal` and 12-24 moves in §4. A day with no row is not a measured zero |
| `ga4-page-locations.json` (#1237) | present, `by_day_complete` true: 497 of 6,490 events (7.7%) carry a query string; watched `q` 145, `city` 31, `email` 1, `token` 0. **No fix after 12-26 can be scored from this window** |
| `ga4-journeys.json` (#1534) | present, 131 rows over 51 landings. **tool / event_type / mode splits unavailable** (GA4 HTTP 400: not registered as custom dimensions; #1834 open) |
| `ga4-cohorts.json` (#1364) | present, see below |

**Short-stay landings, classed from their events and channel rows.** Pages with the most 0-engagement sessions are all on **Direct**, not broken: `planets-in-7th-house-marriage` Direct 39 sessions / 3 engaged (bounce 92%) vs Organic 9 / 5; `gochar-2026` Direct 26 / 2 vs Organic 14 / 4; `7th-lord` Direct 25 / 0 vs Organic 118 / 59; `gochar-2027` Direct 22 / 1; `shukra-venus` Direct 18 / 0; `marriage-mahadasha-timing` Direct 13 / 0 vs Organic 14 / 6. The same pages hold Organic readers at 44-57% engaged, so the page works; the short stays are **bad-intent or automated Direct**. The landing-by-event file shows only `scroll` for these pages (2 each for planets-in-7th and marriage-mahadasha-timing) and no tool events.

### Lever 6c: Direct's automated share in both windows (`ga4-cohorts.json`, `ga4-cohorts-prev.json`)

A cohort is flagged at ≥ 20 sessions with 0% engagement. The flagged share is a **floor**.

| | W | P | change |
|---|---:|---:|---|
| Direct sessions | 613 | 311 | +97.1% |
| In flagged zero-engagement cohorts | **307 (50.1%)** | **96 (30.9%)** | **+19.2 points** (+211 sessions) |
| Flagged cohorts | 4 | 3 | |
| Largest cohort | Chrome / desktop / Singapore, **223** sessions, 0 engaged | Chrome / desktop / Singapore, 48, 0 engaged | x4.6 |
| Other flagged W cohorts | Android Webview / mobile / China 36, Chrome / desktop / China 28, Chrome / mobile / China 20 | (not set) / desktop / US 24, Android Webview / mobile / China 24 | |
| Direct outside flagged cohorts | 306 | 215 | +42.3% |
| Of which in unjudged small cohorts (<20 sessions) | 205 sessions, **39 engaged (19.0%)** | 133 sessions, 21 engaged (15.8%) | |
| Direct engaged rate | 11.6% (71 / 613) | 16.7% (52 / 311) | |

Of the **+302 Direct sessions, +211 are in flagged cohorts** and about +91 elsewhere; Direct adds 19 engaged sessions. Organic Search has 0 flagged cohort sessions in both windows. **Direct is not growth.** Real growth is Organic Search, and `/hi/rashifal` inside it.

### Lever 6d: Second page

See lever 2. No `leave-check` issue exists to score.

### Lever 7: Measurement gaps (my last three reports, 2026-12-26, -27, -28)

| gap | in all three? | open issue |
|---|---|---|
| GA4 custom dimensions `tool`, `event_type`, `mode` unregistered, so no per-tool funnel number | yes | **#1834 open**; the registration is an owner console step |
| Query view covers only 23-27% of impressions | yes | none; Google withholds the rest and it cannot be recovered |
| Cause of the `/hi/rashifal` rise and of the 12-23 → 12-26 lift not determined | yes | no single measurement settles it. The Search Console performance page filtered to `/hi/rashifal` by query and country would show whether the 12-23 jump came from a ranking change; the exports here cannot |
| Rashifal `cta_click` clicks | new this run (tracking began 12-28) | not a gap, a start date: first readable once a window ends after 12-28, about 2027-01-01 |

No new issue is filed this run. Each repeated gap is either already tracked (#1834), unrecoverable, or has no measurement the repo can take.

---

## 6. Not determined, and the one measurement that would settle it

| question | what would settle it |
|---|---|
| Did the 12-23 → 12-26 impression lift on band pages come from season, Google, or the ships? | the same dates a year earlier, which this property does not hold; or a holdout page. Not available |
| Why `/hi/rashifal` moved from position 29 to 13 starting 12-23, before #2165 deployed | Search Console query-and-country rows for that page on 12-22 vs 12-23 |
| Whether `/admin/ops` now shows an engaged-sessions goal (#2245 half) | an authenticated read of `/admin/ops` |
| Whether the 12-27 `verify-production` failure (natal reading HTTP 400) has a cause beyond one bad call | the run log of 52049560718 in detail; I read only its error line |
| Kundli GA4 vs server ratio | a GA4 window that starts on or after 2026-12-02 and ends on a date in the server's known days |
| Whether the #2228 fix holds | `by_day` `q` summed over 12-28 → 01-03, readable 2027-01-06 (timer written) |
| Whether `/rashifal*` readers go on to another page | `cta_click` rashifal rows, first readable after a window ends beyond 2026-12-28 |

## 7. Issues filed

None. Issue comments posted: #2307, #2245, #2228. Timer lines: 29, in `/tmp/analyst-timers.txt`.
