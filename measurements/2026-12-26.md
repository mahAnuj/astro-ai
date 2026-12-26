# Analyst report — 2026-12-26

Windows: **W = 2026-11-26 → 2026-12-23** (28 days, last 3 excluded); **P = 2026-10-29 → 2026-11-25**. Every number below is read from the files in `/tmp` this run.

Coverage: GSC page mode 100% of 50,847 impressions (`gsc-all.json`, `gsc-daily.json`); GSC query mode **23%** (`gsc-query-page.json` 11,576 of 50,847; `gsc-trend-query.json` coverage 23%), so no query-level conclusion describes the whole band. GA4 landing rows 100% of 1,342 sessions, `truncated: false`; cohort rows 101% (1,355 vs 1,344 sessions, a session can sit in two rows).

## 0. The answer

| | W | P | change | read |
|---|---|---|---|---|
| GSC impressions (page rows, `gsc-trend-page.json`) | 51,009 | 32,680 | +18,329 | two new surfaces and two year-bound pages, see §1 |
| GSC clicks | 628 | 454 | +174 | |
| GA4 sessions | 1,342 | 848 | +494 (+58.3%) | **276 of the +494 are Direct** |
| GA4 engaged sessions | 457 | 374 | +83 (+22.2%) | the real growth number |
| GA4 active users | 1,147 | 703 | +444 (+63.2%) | |
| Organic Search sessions / engaged | 766 / 396 | 555 / 318 | +211 / +78 | engaged rate 51.7% vs 57.3% |
| Direct sessions / engaged | 564 / 56 | 288 / 55 | +276 / +1 | **not growth**, see §4.1 |

- **Search growth is real**: clicks +38% (+174), Organic Search engaged sessions +25% (+78). It comes mostly from `/hi/rashifal` (a new surface at position about 30) and the 7th-house and Jupiter/Saturn-in-10th pages, not from the 6–20 band moving up.
- **The objective line is not met**: of the ten highest-impression visible queries, **0** are at position 5 or better (`gsc-trend-query.json`, 23% coverage). Eight of the ten are "rashifal" variants at positions 24–34.
- **The site-level average position went from about 6.8 to about 11 on 2026-12-11. That is dilution and not decay**: `/hi/rashifal` went from 19 impressions on 12-10 to 347 on 12-11 at position 32.7 (`gsc-page-daily.json`).
- **Direct is half bots**: 272 of 564 Direct sessions (48.2%) sit in cohorts of ≥ 20 sessions at 0% engagement, against 72 of 288 (25.0%) in P: **+23.2 points**. Filed **#2245**.
- **Scoring**: no new score was due on a clean window this run beyond the ones already posted (#1017 and #1070 were posted earlier today). Two new pending notes were posted (#2238, #2240). 22 timer lines written.

## 1. The 6–20 position band against OBJECTIVE.md

OBJECTIVE.md's line: *move the 6–20 position band into the top 5 on the ten highest-impression queries*. W, page dimension (`gsc-band.json`): 124 pages at 6–20 print 35,581 of 51,009 impressions (70%); 462 clicks. Median CTR of the band 1.25%.

Top of the band by opportunity (`band_opportunity`), W:

| page | impr | clicks | CTR | pos | vs P (impr → W, pos) |
|---|---|---|---|---|---|
| /learn/7th-lord-placement-marriage-guide/ | 5,999 | 93 | 1.55% | 7.2 | 1,978 → 5,999, 7.0 → 7.2 |
| /learn/jupiter-in-10th-house-career/ | 3,669 | 44 | 1.20% | 6.8 | 2,471 → 3,669 |
| /learn/planets-in-7th-house-marriage/ | 2,526 | 13 | **0.51%** | 6.5 | 1,755 → 2,526 |
| /learn/sade-sati/ | 1,771 | 9 | 0.51% | **13.5** | 1,959 → 1,771, pos 6.9 → 13.5 |
| /learn/debilitated-sun-career/ | 1,659 | 13 | 0.78% | 6.6 | 2,656 → 1,659 |
| /learn/panch-mahapurush-yoga/ | 1,229 | 6 | **0.49%** | 7.8 | |
| /learn/rahu-mahadasha-ketu-antardasha/ | 1,746 | 38 | 2.18% | 7.2 | 2,984 → 1,746 |
| /learn/saturn-in-10th-house-career/ | 1,380 | 29 | 2.10% | 6.3 | 600 → 1,380 |
| /muhurat/griha-pravesh | 1,314 | 30 | 2.28% | 7.1 | 657 → 1,314 |
| /learn/rahu-mahadasha-career-problems/ | 1,111 | 20 | 1.80% | 6.0 | 1,226 → 1,111 |

Outside the band (position ≤ 5): `/learn/gochar-2026-planetary-transits/` 5,263 impressions, 19 clicks, **CTR 0.36% at position 3.8** (P: 3,827 impr, 28 clicks, 4.7), the largest CTR gap at a top-5 position. Year-bound; its daily impressions ran 299 on 12-09, 63 on 12-17 and 292 on 12-23 (`gsc-page-daily.json`), so the end-of-year demand is not a clean decline. Tracked by #1922 (open); #1600 scores the title change on 2026-12-30.

**CTR outliers (against the band's own 1.25% median):** `planets-in-7th-house-marriage` 0.51% on 2,526 impressions, `panch-mahapurush-yoga` 0.49% on 1,229, `sade-sati` 0.51% on 1,771, `debilitated-sun-career` 0.78% on 1,659. Their band peers sit at 1.55–2.28%. Whether that is a title problem or a query-mix problem cannot be settled from a 23% query view. Both a ship for `planets-in-7th` (#2240) and for `panch-mahapurush-yoga` (#2217) have landed and are pending.

## 2. Post-ship scoring

Scope: issues closed since 2026-11-11 (457) whose body carries `thesis:` and `metric:` fields, narrowed to metrics that name a traffic or analytics surface: **48**. The other 293 that match `thesis:`/`metric:` are code, gate and UI metrics that GA4/GSC cannot score; I did not score those.

### Posted this run

| issue | deploy | status | note |
|---|---|---|---|
| #2238 Jupiter-in-10th "aspect" | PR #2239, 2026-12-26 03:37Z | **pending, scoreable 2027-01-26** | W baseline 55 impressions, 0 clicks on 6 queries (23% view) |
| #2240 planets-in-7th "7th lord" | PR #2242, 2026-12-26 03:48Z | **pending, scoreable 2027-01-26** | W baseline 20 impressions, 0 clicks on 8 queries |

I first wrote a confound into #2238's note that I had not checked, then checked it with `git log` and corrected both notes in place (#2238 now cites #2185 on 12-25 and #1902 on 12-15; #2240 cites #1643 on 12-01 and #2185 on 12-25).

### Already scored, not re-posted

| issue | verdict | scored |
|---|---|---|
| #735 | MET | 2026-12-12 |
| #835 | **MISS** (clicks bar; position held) | 2026-12-14 |
| #953 | MET | 2026-12-22 |
| #1017 | **MISS** on `/muhurat/griha-pravesh`, MET on the secondary page | 2026-12-26 (earlier today) |
| #1065 | **MISS** (4 of the baseline's zero-impression URLs gained impressions, floor 5) | 2026-12-20 |
| #1068 | ratio not computable | 2026-12-19; still not, see §4.7 |
| #1070 | PARTIAL | 2026-12-26 (earlier today) |
| #1071 | guard MET, primary pending | 2026-12-19 |
| #1072 | **MISS** (position 8.8, 0 clicks) | 2026-12-19 |
| #1073 | **MISS** (position 7.77 vs ≤ 7.5) | 2026-12-19 |
| #1074 | **MISS** (CTR 0.37% vs ≥ 4.0%) | 2026-12-19 |
| #1075 | **MISS** (head-query guard tripped) | 2026-12-19 |
| #1115, #1205, #1277 | MET | 2026-11-20 .. 11-26 |
| #1178 | not scoreable from GA4/GSC | 2026-11-19 |
| #1322, #1325, #1336 | **MISS** (all three) | 2026-12-22 |
| #1364, #1400, #1534 | reported | see issue threads |

**Misses are the majority of scored traffic theses**: of the traffic-metric scores above, #835, #1017 (primary), #1065, #1072, #1073, #1074, #1075, #1322, #1325 and #1336 are misses, against #735, #953, #1115, #1205, #1277 and the #1071 guard as hits, and most of the hits are measurement-tooling goals and not traffic. The Muhurat slices (#1322, #1325, #1336, #1017) did not move `/muhurat/griha-pravesh` toward position ≤ 5 / CTR ≥ 5.9%: it is at position 7.1, CTR 2.28% in W.

### Pending (one note each, none re-posted; timers written to `/tmp/analyst-timers.txt`, 22 lines)

| issue | scoreable from |
|---|---|
| #1600, #1606 | 2026-12-30 |
| #1969 (likely unscoreable at this traffic) | 2027-01-19 |
| #2163 | 2027-01-24 |
| #2176, #2191, #2194, #2198, #2203, #2205, #2207, #2212, #2214, #2217, #2220 | 2027-01-25 |
| #2238, #2240 | 2027-01-26 |
| #1639, #1690, #1926 | 2027-01-31 (window 2027-01-01..01-28, seasonal) |
| #1571, #1071 (primary) | 2027-02-28 (window ending 2027-02-25) |

#1071 is in the file for completeness: its key `score-1071` already fired once on 2026-12-18, so `timers.py set` may treat it as done; I could not check that.

**Power warning for the eleven "Slice of #267" metrics (#2176 .. #2220):** they ask for 2–3 clicks on query subsets that carry 20–150 visible impressions in a 23% view. For several the expected chance count is already near the bar, so a result will be reported as inconclusive and not as a hit.

## 3. Confounds

| confound | state |
|---|---|
| Concurrent ships | `git log origin/main` 2026-11-26 → 2026-12-23: 439 commits in the window, many of them automated measurement commits. 5 touched `rashifal` routes/templates (#1925, #1935, #1982, #2022, #2165). No holdout, so no site-level delta can be assigned to one ship. |
| `/hi/rashifal` | 5,151 impressions in W vs 22 in P; first jump on 2026-12-11 (347 impressions). Not caused by a commit listed in the log on that day that I could find. **Cause not determined.** |
| Seasonality | `gochar-2026` is a year-bound page; Sade Sati and year-end queries are calendar-driven. Only one year of data, so I cannot separate season from ships. |
| Was the page reachable | `verify-production.yml`: last 12 runs all `success` (2026-12-25 19:10Z → 2026-12-26 03:48Z, `workflow_dispatch`). `/health` on 2026-12-26 returns `build_sha` `bf9abfda`, which equals `origin/main`. LLM: 0 fallbacks, 0 5xx (§4.3). |
| Sample size | GA4 sessions per page are tens; most page-level GA4 deltas are noise. GSC page deltas of thousands of impressions are not. |
| Automated traffic | 48.2% of Direct sessions are zero-engagement cohorts. GA4 session and user counts are inflated by it; GSC is not. |

## 4. The owner's levers

### 4.1 Growth

| metric | W | P | change |
|---|---|---|---|
| GA4 sessions | 1,342 | 848 | +58.3% |
| GA4 active users | 1,147 | 703 | +63.2% |
| GA4 new users | 1,150 | 695 | +65.5% |
| GA4 engaged sessions | 457 | 374 | +22.2% |
| GA4 engagement seconds | 94,550 | 100,171 | −5.6% |
| GSC clicks / impressions (page rows) | 628 / 51,009 | 454 / 32,680 | +38% / +56% |
| Returning share (user-days, `ga4-trend.json`, status ok both) | 8.6% (108 of 1,251) | 11.5% (90 of 785) | **−2.9 points**. Both windows ≥ 50 user-days, so the fall is callable. `ga4-daily.json` says 9.0% over 108 of its own denominator. |
| Discover (`gsc-discover.json`) | 0 clicks, 0 impressions | not read | no Discover traffic on any day of W |
| `admin_sessions` per day | 0 on all 28 days | n/a | no internal-traffic leak after 2026-11-12 |

**By channel (sessions W / P):** Direct 564 / 288 (engaged 56 / 55), Organic Search 766 / 555 (396 / 318), AI Assistant 7 / 5 (4 / 0), Unassigned 4 / 1, Referral 2 / 0, Organic Social 1 / 0.

**Direct's automated share, both windows (`ga4-cohorts.json`, `ga4-cohorts-prev.json`):**

| | W | P | change |
|---|---|---|---|
| Direct sessions in cohorts ≥ 20 sessions at 0% engagement | 272 of 564 = **48.2%** | 72 of 288 = **25.0%** | **+23.2 points** |
| Largest cohort: Chrome / desktop / Singapore | 216 sessions, 0 engaged | 24 sessions, 0 engaged | +192 sessions |
| Android Webview / mobile / China | 36 | 24 | |
| Direct engaged rate | 9.9% | 19.1% | |

The share is a lower bound (203 more current Direct sessions sit in cohorts under 20 and are not judged). Of the +494 sessions, +276 are Direct and add one engaged session. **The Direct rise is not growth.** Organic Search has 0 flagged cohort sessions in either window. Filed as #2245: the growth goals' `metric_key`s are raw GA4 sessions and users.

**Which page groups drive the GSC change** (`gsc-trend-page.json`, impressions P → W): `/hi/rashifal` 22 → 5,151 (+5,129, position 25.7 → 28.6); `7th-lord-placement-marriage-guide` 1,978 → 5,999 (+4,021); `gochar-2026` 3,827 → 5,263 (+1,436); `jupiter-in-10th` +1,198; `saturn-in-10th` +780; `planets-in-7th` +771; `griha-pravesh` +657. Falls: `rahu-mahadasha-ketu-antardasha` −1,238 (clicks 55 → 38), `debilitated-sun-career` −997 (clicks 17 → 13), `sade-sati` clicks 17 → 9 at position 6.9 → 13.5. **Seasonal vs structural:** the `/hi/rashifal` and 7th-house gains are new surfaces and queries (165 page rows in W vs 142 in P), so structural so far; `gochar-2026` is calendar-driven. Whether either persists cannot be said from two windows.

**Anomaly days** (`ga4-anomalies.json`: `spikes` none; `watch` 7 days). Discover is 0 on every one of them, and GSC clicks were 12–32 a day on all.

| date | active users (median 41) | named source | what the explanation says | verdict |
|---|---|---|---|---|
| 2026-12-05 | 62 | google / organic → `jupiter-in-10th` | 15 of 45 sessions zero engagement (Singapore 8, Indonesia 3, Vietnam 2) | mixed; real readers on mobile India plus an automated cohort |
| 2026-12-06 | 52 | google / organic → `saturn-in-10th` | engaged rate 37%, 93.6 s average | real readers |
| 2026-12-08 | 60 | (direct) → `planets-in-7th` | 20 of 55 zero engagement (Singapore 8, US 7, China 3) | mixed |
| 2026-12-11 | 52 | google / organic → `7th-lord` | **30 of 48 zero engagement** (Singapore 16, Cyprus 4, US 3); the day `/hi/rashifal` appears in GSC | mostly automated |
| 2026-12-15 | 67 | (direct) → `7th-lord` (11) and `planets-in-7th` (10) | 18 of 56 zero engagement (Singapore 14) | mixed |
| 2026-12-16 | 51 | google / organic → `7th-lord` | **26 of 39 zero engagement** (Singapore 12) | mostly automated |
| 2026-12-22 | 60 | (direct) → `sade-sati` (9) | 18 of 48 zero engagement (Singapore 6, China 5) | mixed |

The explainer labels some zero-engagement sessions "google / organic" while GSC clicks that day are flat, so those labels are not matched by clicks. **None of the seven days is growth.**

### 4.2 Where time is spent (`verify-first.json`, `ga4.json`; W)

Landings folded by path (143 paths from 162 landings), sessions / engaged:

| path | sessions | engaged | avg engagement s (verify-first) | note |
|---|---|---|---|---|
| /learn/7th-lord-placement-marriage-guide | 133 | 53 (40%) | 75 | Organic 106 / 51 (48%); Direct 27, 2 engaged |
| / | 88 | 44 (50%) | 183 | home, longest dwell of the busy pages |
| /muhurat/griha-pravesh | 50 | 37 (**74%**) | 63 | best engagement; 22 sessions fired `muhurat_searched` |
| /learn/jupiter-in-10th-house-career | 51 | 26 (51%) | 95 | |
| /hi/rashifal | 45 | 26 (58%) | 25 | Organic 44 / 26; short dwell: the page now holds the readings |
| /learn/career-during-sade-sati | 43 | 20 | 182 | |
| /learn/rahu-mahadasha-ketu-antardasha | 43 | 20 | 148 | |
| /panchang | 30 | 13 | 61 | 30 GA4 organic sessions, **no `/panchang` row in `gsc-all.json`** |

Short-stay landings, classed from `ga4-journeys.json` and `ga4.json` channel rows (not from page size):

| landing | sessions | engaged | by channel | class |
|---|---|---|---|---|
| /learn/planets-in-7th-house-marriage | 50 | 9 | Direct 38 (3 engaged, 92% bounce); Organic 12 (6 engaged) | **bad-intent/automated**: the drop is the Direct cohort, Organic reads normally |
| /learn/gochar-2026-planetary-transits | 39 | 6 | Direct 22 (1); Organic 17 (5) | Direct automated; organic engagement 5 of 17 on a year-end page |
| /learn/sade-sati | 25 | 7 | Direct 14 (0); Organic 11 (7) | Direct automated |
| /learn/rahu-mahadasha-career-problems | 37 | 8 | Direct 12 (0); Organic 25 (8, 68% bounce) | mixed; the organic bounce is real |

None of these is classed as broken: each has `scroll` events, and the landings with tool events (`rahu-mahadasha-career-problems`, `7th-lord`, `sade-sati`) carry `kundli_generated` and `cta_click`.

Tool funnel (GA4 events, W, `ga4-events.json`; sessions 1,342): `tool_submitted` 229, `ask_answered` 101, `kundli_generated` 62, `muhurat_searched` 45, `cta_click` 33, `share` 26, `numerology_completed` 7, `dasha_deep_dive_viewed` 6, `matching_completed` 4, `dosha_check_completed` 3, `subscribe_completed` 1, `tool_error` 1. Top `cta_click` source: `/learn/chronic-health-issues-kundli/` → `/` (5). Home landing: 37 sessions with `tool_submitted`, 26 with `kundli_generated`. **The tool pages' conversion is not the bottleneck at this traffic; the cards that lead to them are only 33 clicks in 28 days.** Per-tool split cannot be read: the `tool`, `event_type` and `mode` dimensions are `unregistered` in `ga4-journeys.json` (#1834 open).

### 4.3 Errors (`llm-usage.json`, 7 days ending 2026-12-26; `verify-production.yml`)

| route | calls | cache hits | hit rate | input tokens | tokens/call |
|---|---|---|---|---|---|
| natal | 104 | 97 | 93% | 46,756 (7 measured calls) | 6,679 |
| rashifal | 29 | 29 | 100% | not measured (cache) | n/a |
| ask | 19 | 0 | 0% | 38,413 | 2,021 |
| today | 3 | 0 | 0% | 5,688 | 1,896 |

Total 155 calls, 81% hit rate, 90,857 input and 15,722 output tokens; peak day 2026-12-20 (46,032 measured tokens, 32,474 of them on `openai/gpt-oss-20b`). **Fallbacks 0; HTTP 5xx 0 on all 7 recorded days.** `verify-production.yml`: last 12 runs `success`. GA4 `tool_error`: 1 event in W. No route has errors, so there is no issue to file. `ask` is the route with no cache; at 19 calls a week it is far inside the 8,000 TPM ceiling.

### 4.4 Search demand (query view is 23% of impressions; page view 100%)

| theme | evidence (W) | existing page | note |
|---|---|---|---|
| "rashifal" family | `rashifal` 1,861 impr, 27 clicks, pos 24.4 (P: 2 impr, 36.5); `aaj ka rashifal` 846 at 34.2; `today rashifal` 345 at 28.8; `rashifal today` 324 at 24.1; `आज का राशिफल` 227 at 32.5; `राशिफल` 127 at 32.2 | `/hi/rashifal` (query-to-page: `rashifal` 1,847 there, 14 on `/rashifal`) | the largest demand on the site, at position 24–34. Do not add a third page: both `/hi/rashifal` and `/rashifal/*` match. |
| Jupiter in 10th | `jupiter in 10th house` 260 impr, 1 click, pos 8.1 (P 10.0) | `/learn/jupiter-in-10th-house-career/` | #2238 pending |
| 7th lord | `7th house lord saturn in 12th house spouse` 151, 0 clicks at 8.5; `7th lord` 110, 0 clicks at 8.5 | `/learn/7th-lord-placement-marriage-guide/` | #2191 and #2220 pending |
| Holi 2027 | 86 visible impressions across ~20 "holi 2027 date" variants, positions 4–75 | `/learn/holi-2027/` (102 impressions, indexed) | demand exists, page ranks at ~9 on the leading query |
| Malamas / adhik maas 2027 | `malamas 2027` 15 at 8.7; `adhik maas 2027` 1 | `/learn/vivah-muhurat-2027/` | covered |

No visible query lacks a page: every one of the top rows maps to an existing page. The gap is rank.

### 4.5 Content opportunities (dates read from `festivals.py` `festivals_for_date`, next 60 days to 2027-02-24; verified-source attribution is in `festival_registry.py`)

| date | festival | page | state in `index-status.json` |
|---|---|---|---|
| 2027-01-15 | Makar Sankranti and Pongal (Drik, same day) | `/learn/makar-sankranti-2027/`, `/learn/pongal-2027/` | indexed; 14 and 11 impressions; last crawl 2026-12-22 |
| 2027-02-11 | Vasant Panchami | `/learn/vasant-panchami-2027/` | indexed; 28 impressions; position 9.5; stale in index (changed after last crawl 2026-12-12) |

Every dated festival in the next 8 weeks has a page. **Annual pages whose year is ending:** `gochar-2026` (5,263 impressions, 5 days of 2026 left; `gochar-2027` is indexed with 157 impressions). The Maha Shivratri and Holi 2027 pages are indexed (13 and 102 impressions). Ekadashis and other lunar observances are not in the festival registry; I did not check them.

### 4.6 Index status (`index-status.json`, generated 2026-12-26T04:37Z; 253 inspected, 0 errors, quota 253 of 2,000)

| state | URLs |
|---|---|
| Submitted and indexed | 201 |
| Crawled – currently not indexed | 24 |
| URL is unknown to Google | 20 |
| Discovered – currently not indexed | 8 |
| changed after Google's last crawl (`stale`) | 195 |

Not-indexed URLs with impressions (8): `venus-remedies` 45, `budha-mercury-in-vedic-astrology` 37, `second-marriage-yoga-kundli` 22, `chandra-moon-remedies` 15, `11th-lord-placement-gains-guide` 15, `love-vs-arranged-marriage-kundli` 14, `ashlesha-nakshatra` 13, `pitru-dosh-remedies` 6. `/muhurat`, `/dasha` and `/panchang` are Discovered – not indexed (0 impressions; #1714). Request-indexing list holds 10, five of them 2027 festival pages (`bhai-dooj-2027`, `chhath-puja-2027`, `devuthani-ekadashi-2027`, `dhanteras-2027` unknown to Google; `ganesh-chaturthi-2027` Discovered – not indexed; tracked by #1636). The two highest-impression pages (`7th-lord` 5,999 and `gochar-2026` 5,263) were changed after the last crawl, which is why every ship today shows as "stale"; it is not a defect. **`sade-sati` last crawled 2026-12-10**, four days before its impressions collapsed from 88 to 37 a day and to 6–21 a day from 12-16 (#2074 open); the 12-25 ship cannot reach search before a recrawl.

### 4.7 The exports wired 2026-12-08 / 12-24

| export | read |
|---|---|
| `gsc-query-page.json` (#1432) | 23% view; mapping used in §4.4 |
| `gsc-page-daily.json` (#953) | used for `/hi/rashifal`, `sade-sati`, `gochar-2026` daily; 2026-12-11 onset of `/hi/rashifal` |
| `ga4-page-locations.json` (#1237) | 449 of 5,868 events (7.7%) carry a query string; `by_day_complete` true. **`q=` on `/ask`: 134 events in W, 68 from 12-10 onward (4.9 a day)** after the 12-09/10 #1773 deploy, so the fix **did not hold**; tracked by open #2228. `email=` 1 event on `/` on 2026-12-13, **before** #1912's deploy (2026-12-18 13:40Z); 0 on 12-19 → 12-23, a window of only 5 days, so not yet proven fixed. `city=` 31 events (29 on `/panchang`). `token=` 0. |
| `ga4-journeys.json` (#1534) | used in §4.2 |
| `ga4-cohorts.json` / `-prev.json` (#1364, #2099) | the Direct automated share in both windows, §4.1 |
| `kundli-submissions.json` (#1409) | server fresh kundlis **61** over `non_probe_dates` 2026-11-29 → 12-24 (25 listed dates, 3 unknown days). GA4 `kundli_generated` is **62** over 2026-11-26 → 12-23. **Ratio not computable**: the GA4 window starts 3 days before the collector's `window.from` (11-29) and the collector window includes 12-24 where GA4 does not. The two numbers are within one of each other, which is not a ratio. |
| `signins.json` (#1861) | server sign-ins are 0 on each of the 6 non-null days in W (12-17 → 12-22; 12-24 also 0, outside W); the other 23 days are `null` (not instrumented), not 0. GA4 shows no `login` event in W (20 event names listed, none truncated). The two agree on 6 days, which is too few to say login works. |

### 4.8 Measurement gaps (reports `2026-12-23.md`, `2026-12-24.md`, `2026-12-25.md`)

| gap | in all three? | open issue | action |
|---|---|---|---|
| Query export covers ~20–23% of impressions | yes | none possible (Google withholds) | page-level proxies used |
| Per-tool GA4 funnel (custom dimensions unregistered) | yes | **#1834 open** | none |
| #1068 server vs GA4 kundli ratio | yes | collector exists; no issue needed | the GA4 window never fits the collector window |
| `login` events: 0 in GA4 | recurring | #1895 closed (the server count is in `signins.json` now) | none; too few days |
| `q=` on `/ask` reaches GA4 | yes | **#2228 open** | none |
| `/panchang` organic sessions with no GSC row | 12-25 report only | none | not repeated three times; see §6 |

No gap that is in all three reports lacks an open issue.

## 5. Decay and CTR outliers

| page | P → W | note |
|---|---|---|
| /learn/sade-sati/ | impr 1,959 → 1,771; clicks 17 → 9; **position 6.9 → 13.5** | daily impressions 88 (12-13) → 37 (12-14) → 6–21 a day from 12-16; position 14–26 on most of those days; #2074 open. Real decay, onset 2026-12-14 |
| /learn/rahu-mahadasha-ketu-antardasha/ | impr 2,984 → 1,746; clicks 55 → 38; position 6.6 → 7.2 | the daily series is flat at 52–93 a day from 12-06; the fall is between windows, not inside W |
| /learn/debilitated-sun-career/ | 2,656 → 1,659; clicks 17 → 13 | position 6.4 → 6.6, so a demand or query-mix fall |
| /learn/vimshottari-dasha-explained/ | position 7.7 → 11.3; impr 438 → 366 | |
| /learn/kaal-sarp-dosh/ | position 5.4 → 10.6 (142 → 222 impr) | |
| /learn/manglik-dosh/ | position 6.8 → 9.7 (480 → 478) | |
| /kundli | position 8.0 → 12.1 (100 → 306 impr) | impressions tripled while position fell; query mix widened |
| /learn/ashwini-nakshatra/ | 67 → 0 impressions, gone | Crawled – not indexed |
| /learn/diwali-muhurat-2026/ | 73 → 1 | year-bound, expected |

## 6. What I could not determine, and the single measurement that would settle it

| question | what is missing | the measurement |
|---|---|---|
| Why `/hi/rashifal` appeared on 2026-12-11 at position ~30 | no commit on or near that date that I could connect | a search-appearance or index-coverage export dated 12-10..12-12 |
| Whether the Direct cohort will keep growing | two windows only | the next `ga4-cohorts.json` pair |
| Whether `planets-in-7th` (0.51% CTR) is a title or a query-mix problem | 23% query view | the query list for that page with ≥ 50% coverage, which Google does not give |
| Why 30 `/panchang` organic sessions have no GSC row | GSC lists the dated `/panchang/YYYY-MM-DD` URLs | a page-level GSC export grouped by path prefix (the dated pages' sum, not read this run) |
| Whether `email=` and `q=` fixes hold | post-deploy windows are 5 and 14 days | the same `by_day` export read again after 2027-01-08 |
| The 2026-11-26 → 12-23 GA4 kundli ratio | the GA4 events window starts before the collector's `window.from` | #1068 cannot be computed until a GA4 window starts on or after 2026-11-29 and carries `non_probe_dates` for every day |

## 7. Filed / posted this run

| what | where |
|---|---|
| Pending note, corrected once | #2238, #2240 |
| New issue: growth goals can name only raw GA4 sessions/users, 48.2% of Direct sessions are zero-engagement cohorts (25.0% a window ago) | **#2245** (Evidence Block: PASS) |
| Timer lines | `/tmp/analyst-timers.txt`, 22 lines |

No other issue is filed. Not filed on purpose: the `/hi/rashifal` position (a ship, #2165, landed 12-24 and is pending #2163), the `sade-sati` decay (#2074 open), the `gochar-2026` CTR (#1922 open), the `/ask` `q=` leak (#2228 open).
