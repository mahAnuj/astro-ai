# Analyst report — 2026-12-28

**Windows.** **W** = 2026-11-28 → 2026-12-25 (28 days, last 3 days excluded; fetched 2026-12-28). **P** = 2026-10-31 → 2026-11-27 (the 28 days before). Every number below is W unless it says P, or names its own window.
**Coverage.** GSC page mode: rows account for 100% of 57,787 property impressions (57,962 by page rows; P rows sum to 33,774). GSC query×page: 26% of impressions (14,863 of 57,787), a partial view. GA4: 1,430 sessions, 100% (landing × channel rows sum to 1,431; cohorts 101% because a session can fall in two rows). Nothing truncated.

## Headline

| | W | P | change | read |
|---|---:|---:|---:|---|
| GSC impressions (page rows) | 57,962 | 33,774 | **+71.6%** | 7,950 of the W total (and 32 of P) are one page, `/hi/rashifal`; excluding it 50,012 vs 33,742 (+48.2%) |
| GSC clicks (page rows) | 706 | 477 | **+48.0%** | excluding `/hi/rashifal` 593 vs 477 (+24.3%) |
| GA4 sessions | 1,430 | 879 | **+62.7%** | |
| GA4 active users | 1,235 | 731 | +68.9% | |
| GA4 engaged sessions | 492 | 380 | **+29.5%** | sessions grew twice as fast as engaged sessions |
| GA4 engagement seconds, total | 92,750 | 102,169 | **−9.2%** | more visitors, less time in total |
| Organic Search sessions | 811 | 584 | +38.9% | engaged 425 vs 326 (+30.4%); engaged rate 52.4% vs 55.8% |
| Direct sessions | 602 | 291 | **+106.9%** | engaged 61 vs 53 (+15.1%); this is where the extra sessions went, see Lever 1 |

**What it means:** organic search is growing, about +39% in sessions at a flat engaged rate. The headline +63% sessions overstates it: Direct added 311 of the 551 extra sessions and half of Direct sits in zero-engagement cohorts. **The growth is real in Search and inflated in Direct.**

---

## 1. The 6–20 band against OBJECTIVE.md

OBJECTIVE: *move the 6–20 position band into the top 5 on the ten highest-impression queries.* Page mode only (no per-query band exists; the query export sees 26% of impressions), so this is the ten highest-impression **pages** in the band.

Band, W: **124 pages, 36,650 impressions (63% of the 57,962), weighted CTR 1.21%, 84 of the 124 with 0 clicks.** The median CTR of the band is 0.0%, so the "compare to the band's median" test is uninformative; the weighted CTR is the reference. P: 100 pages at average position 6–20 carried 24,489 impressions.

| # | page | impr W | clicks | CTR | pos W | pos P | impr P | in top 5? |
|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | `/learn/7th-lord-placement-marriage-guide/` | 6,807 | 107 | 1.57% | 7.2 | 6.9 | 2,161 | no |
| 2 | `/learn/jupiter-in-10th-house-career/` | 3,825 | 44 | 1.15% | 6.7 | 6.8 | 2,590 | no |
| 3 | `/learn/planets-in-7th-house-marriage/` | 2,630 | 10 | **0.38%** | 6.6 | 6.5 | 1,974 | no |
| 4 | `/learn/rahu-mahadasha-ketu-antardasha/` | 1,862 | 42 | 2.26% | 7.0 | 6.6 | 2,810 | no |
| 5 | `/learn/debilitated-sun-career/` | 1,750 | 15 | 0.86% | 6.6 | 6.4 | 2,556 | no |
| 6 | `/learn/sade-sati/` | 1,724 | 7 | **0.41%** | 13.3 | 7.4 | 1,953 | no (see below) |
| 7 | `/learn/panch-mahapurush-yoga/` | 1,388 | 5 | **0.36%** | 7.4 | 7.3 | 1,199 | no |
| 8 | `/muhurat/griha-pravesh` | 1,318 | 26 | 1.97% | 7.2 | 6.3 | 803 | no |
| 9 | `/learn/rahu-mahadasha-career-problems/` | 1,145 | 22 | 1.92% | 6.0 | 5.8 | 1,203 | no |
| 10 | `/learn/10th-lord-in-6th-house-career/` | 1,001 | 18 | 1.80% | 6.6 | 7.2 | 764 | no |

- Top ten together: **23,450 impressions, 296 clicks (1.26%)**. **0 of 10 are in the top 5.** The objective's number is 0 of 10 in W; in P the same pages were at 5.8–7.4, so nothing moved in either direction on position except `sade-sati` (below).
- Pages already in the top 5 with 300+ impressions: `/learn/gochar-2026-planetary-transits/` (3.6), `/learn/career-during-sade-sati/` (5.1, 1,673 impressions, 36 clicks), `/learn/chronic-health-issues-kundli/` (5.0), `/muhurat/vidyarambh` (5.2).
- `sade-sati` W average 13.3 is dragged by its first days: daily position (`gsc-page-daily.json`) is 25.1 on 11-28/29, 13.2 over 11-30..12-10, 8.9 over 12-11..12-22, 8.5 over 12-23..12-25. It is **recovering**, not decaying, inside the window. P was 7.4, so the page fell to the mid-20s in late November and has come back to about 8.5 without reaching P. Ships on it (#1809 on 12-11, #2177 on 12-25) are still pending.
- The site-level daily position average jumped from 6.8 (12-10) to 11.2 (12-11). That is `/hi/rashifal` entering the average at position ~30 (13 impressions a day to ~340 that day), **not a ranking loss**.

### Ranked by opportunity (`band_opportunity`, from `gsc-band.json`)

| page | impr | clicks | CTR | pos | opportunity |
|---|---:|---:|---:|---:|---:|
| `/learn/7th-lord-placement-marriage-guide/` | 6,807 | 107 | 1.57% | 7.2 | 301.4 |
| `/learn/jupiter-in-10th-house-career/` | 3,825 | 44 | 1.15% | 6.7 | 185.5 |
| `/learn/planets-in-7th-house-marriage/` | 2,630 | 10 | 0.38% | 6.6 | 147.8 |
| `/learn/sade-sati/` | 1,724 | 7 | 0.41% | 13.3 | 96.4 |
| `/learn/debilitated-sun-career/` | 1,750 | 15 | 0.86% | 6.6 | 90.0 |
| `/learn/panch-mahapurush-yoga/` | 1,388 | 5 | 0.36% | 7.4 | 78.3 |

### CTR outliers (position ≤ 10, ≥ 300 impressions; compared with the band's 1.21% weighted CTR)

| page | impr | clicks | CTR | pos | note |
|---|---:|---:|---:|---:|---|
| `/learn/gochar-2026-planetary-transits/` | 5,848 | 15 | **0.26%** | 3.6 | position 3.6 should earn several times that; **#1922 (open) tracks it**; #1600 scores on 2026-12-30 |
| `/learn/panch-mahapurush-yoga/` | 1,388 | 5 | 0.36% | 7.4 | #2217 shipped 12-25, pending |
| `/learn/planets-in-7th-house-marriage/` | 2,630 | 10 | 0.38% | 6.6 | 40 of its 50 GA4 sessions are Direct at 92.5% bounce, so its on-page numbers are mostly not readers; #2240 shipped 12-26 |
| `/learn/the-9-grahas-overview/` | 552 | 3 | 0.54% | 7.0 | not tracked by an issue I could find this run |
| `/learn/pushya-nakshatra/` | 727 | 4 | 0.55% | 6.4 | #2212 shipped 12-25, pending |

**gochar-2026 early read, not a score** (`gsc-page-daily.json`; #1600's title change deployed 2026-11-29 05:11Z, so a clean score is not due until 12-30): 0 clicks on 272 impressions on 11-28..11-29, then **15 clicks on 5,576 impressions (0.27%)** on 11-30..12-25, position 3.6 (P 4.6). #1600's baseline was 0.81% (P-like window) and its bar is ≥ 1.5% with position within ±1.5 of 4.7. Position is inside the band; CTR is far below the bar. **Confounds:** the impression count rose 45% (4,042 → 5,848) as the year-end transit season arrived, and the page was edited again after the title change (#1608 on 11-29, #1902 on 12-15), so attribution to the title is not established. #1922 already holds this; I post nothing new there.

### Decay (page-trend, P → W, pages with ≥ 300 impressions in P that lost ≥ 25% impressions or ≥ 1.5 positions)

| page | impr P → W | position P → W | clicks P → W |
|---|---|---|---|
| `/learn/rahu-mahadasha-ketu-antardasha/` | 2,810 → 1,862 (−34%) | 6.6 → 7.0 | 51 → 42 |
| `/learn/debilitated-sun-career/` | 2,556 → 1,750 (−32%) | 6.4 → 6.6 | 14 → 15 |
| `/learn/sade-sati/` | 1,953 → 1,724 (−12%) | 7.4 → 13.3 | 18 → 7 |
| `/learn/vimshottari-dasha-explained/` | 432 → 367 | 7.9 → 10.8 | 4 → 5 |
| `/learn/manglik-dosh/` | 486 → 512 | 7.1 → 10.2 | 4 → 4 |

The first two lose impressions at **unchanged position**: fewer searches or a different query mix, not a rank loss. This is the shape #2074 describes (impressions down about a fifth at flat position, from 12-14); I add no new comment there. Gone pages: 36 pages with 167 impressions in P and none in W; new pages: 67 pages with 1,128 impressions in W.

---

## 2. Post-ship scores (issues closed in the last 45 days with a `thesis:` and a `metric:`)

**Rule applied:** a window is clean only if it starts on or after the deploy. Today is 2026-12-28, so the earliest clean deploy date is 2026-11-27. Only deploys on or before that date can score now; every later one gets one "pending" note and a timer.

### Posted this run (one comment each, read my own earlier comments first)

| issue | action | verdict |
|---|---|---|
| #1749 festival pages indexed | **scored** (first half; read from `index-status.json` captures in git, 12-19 → 12-28) | **MISS by one day.** `makar-sankranti-2027` was still "Discovered - currently not indexed" on the 12-21 capture, crawled 12-22, indexed on the 12-23 capture. Ship-to-crawl: **21 days** for it, 1 day for `anant-chaturdashi-2027`, 4 days for `pitru-paksha-2027`, and `rishi-panchami-2027` is still unknown after 7 days. Clicks half pending to 2027-01-21 |
| #2048 19 festival pages | pending note + interim reading | index half scoreable 2027-10-16, clicks half 2028-01-13. Interim: 13 of 19 pages already indexed (bar is 10 of 19, 8–11 months before their dates); 6 unknown, five of them changed 12-26 or later |
| #1920 Rashifal 2027 | pending note | scoreable 2027-01-31 **on `/rashifal/2027` and `/hi/rashifal/2027`**, not the old `/learn/rashifal-2027*` path (now a 301). Both new paths are "URL is unknown to Google" at the 12-28 capture |
| #2069 learn-page tool tips | pending note + baseline | scoreable 2027-01-25. Baseline W: 291 sessions on the four pages, 6 with `tool_submitted` (2.1%, target above 5%) |
| #2070 five crawled-not-indexed pages | pending note + interim | scoreable 2027-01-25. Interim: 2 of 6 indexed; one flipped before the PR (marriage-delayed, 12-22), one after (ashwini, 12-27); 3 of the 4 unindexed have not been recrawled since October |

### Already scored earlier, read from the issue threads this run (not re-posted)

| verdict | issues |
|---|---|
| **MISS on the traffic metric** | #835 (debilitated-sun "which sign" FAQ: clicks bar missed, position held), #1074 (panchang date titles: CTR 0.37% vs 4.0%), #1072 (position 8.8, 0 clicks), #1073, #1075, #1017 (primary page), #1322, #1325 (all three bars), #1336 (0 share-URL landings vs floor 10), #1065 (4 vs floor 5), #1066, #1093, #1771 |
| **No measurable effect / inconclusive** | #1175 (tool-page links), #1430 (7th-house pair, impressions guard broken) |
| **MET** | #1071 (guard half only; primary still pending), #1017 (secondary page), and analytics or measurement work: #953, #1115, #1208, #1217, #1236, #1277, #1432, #1436, #1437, #1448, #1506, #1641, #1692, #2099, #2179, #2230, security #2050 and #2051 |
| **PARTIAL / not scoreable** | #1070, #1229, #1411, #1416, #1469, #1534; #1178, #1176, #1177, #1080, #1083 (structural, no GA4/GSC reading) |

**Plain reading:** among page-level SEO and UX ships with a traffic metric that have a verdict, **13 are MISS and none is a clean HIT on its traffic metric**. Every MET on that list is instrumentation or a structural check. This is the most useful finding in this report: on-page edits to pages already ranking at 6–7 have not moved clicks within a clean 28-day window, so the 14 "Slice of #267" answer-first ships of 12-25/26 (below) should be expected to show the same unless they differ in kind. The one difference I can name from the data: they target specific queries that already show impressions in `gsc-query-page.json`, which the earlier ships mostly did not.

### Pending (timers written to `/tmp/analyst-timers.txt`: 35 lines)

| scoreable from | issues |
|---|---|
| 2026-12-30 | #1600 (gochar-2026 title), #1606 (gochar-2027 crawl) |
| 2027-01-01 | #1634 (7th-lord CTR), #1637 |
| 2027-01-11 | #1748 (sade-sati H2), #1905 (Coming-up strip) |
| 2027-01-15 | #1861 (sign-ins), #1898 (lastmod) |
| 2027-01-18 / 19 | #1912, #1969 (likely unscoreable at this traffic) |
| 2027-01-21 | #1749 (clicks half) |
| 2027-01-24 / 25 | #2163 (/hi/rashifal HTML), #2176, #2191, #2194, #2198, #2203, #2205, #2207, #2212, #2214, #2217, #2220, #2069, #2070 |
| 2027-01-26 | #2238, #2240, #2243, #2267 |
| 2027-01-31 | #1639, #1690, #1920, #1926 |
| 2027-02-28 | #1571 |
| 2027-10-16 | #2048 (index half) |

**One confound the pending note on #2163 does not carry:** `/hi/rashifal` was already rising before #2165 deployed on 12-24 19:33Z. Daily position (`gsc-page-daily.json`): 30.3 on 12-20, 29.0 on 12-21, 29.2 on 12-22, **20.7 on 12-23**, 15.6 on 12-24, 14.7 on 12-25; impressions 483 → 924 → 1,259 → 1,552 over 12-22..12-25. The metric's baseline (position 30.6) is therefore already beaten before the ship, and the 28-day read starting 12-25 will measure a page that was moving for another reason. #2163's success bar (position ≤ 20 and ≥ 200 clicks) is likely to be met whether or not the HTML change did anything. The cause of the move is not determined from our data.

---

## 3. Confounds

| confound | read |
|---|---|
| Concurrent ships | `git log origin/main --since=2026-11-28`: 523 commits. On pages in the band: sitemap lastmod (#1902, 12-15), ten `/learn` titles shortened (#1985, 12-19), `/hi/rashifal` readings in HTML (#2165, 12-24), fourteen answer-first slices (ten on 12-25: #2191, #2194, #2198, #2203, #2205, #2207, #2212, #2214, #2217, #2220; four on 12-26: #2238, #2240, #2243, #2267), tool tips after "In short" on four top pages (#2185, 12-25). Any W-window movement on those pages cannot be pinned on one of them |
| Seasonality | Year-end transit and yearly-forecast demand (mid-December to mid-January per #1920). The impression jump of 12-24 (4,662) and 12-25 (5,444), site totals from `gsc-daily.json`, lifts many pages at once: `/hi/rashifal` 1,259 and 1,552, `7th-lord` 636 and 544, `gochar-2026` 440 and 487, `jupiter-in-10th` 215 and 262. 12-25 is also Christmas Day in the West. Not attributed to any ship |
| Page reachable? | `verify-production`: 29 of the last 30 runs succeeded; the one failure is 2026-12-27 03:17Z (run 52049560718): "could not reach the natal reading (HTTP 400) and it is not the over-quota page", smoke sweep 0 bad of 230; the six most recent runs passed. LLM 5xx: 0 on all 7 days to 12-28. No page in the band was unreachable in W |
| Sample size | Most single-page deltas here are 5–40 clicks. A page-level CTR move under about 1 percentage point on under 2,000 impressions is within noise. Query-level work is on a 26% view |

---

## 4. The owner's levers

### Lever 1 — Growth

| | W | P | change |
|---|---:|---:|---|
| Users (GA4 active) | 1,235 | 731 | +68.9% |
| Sessions | 1,430 | 879 | +62.7% |
| Impressions (GSC page rows) | 57,962 | 33,774 | +71.6% |
| Clicks | 706 | 477 | +48.0% |
| Returning share (user-days, `ga4-trend.json`) | **8.4%** (112 of 1,339) | **11.0%** (89 of 812) | **−2.6 pp**, both windows status ok with ≥ 50 user-days: **down** |
| `admin_sessions` per day (`ga4-daily.json`) | 0 on all 28 days | | no internal-traffic leak after #735 |
| Discover (`gsc-discover.json`) | 0 clicks, 0 impressions on all 28 days | | Discover is not a source |

**Which page groups drive it** (GSC impressions W; GA4 sessions W by landing folded for query strings): `/learn/*` 45,925 impressions and 514 clicks, 1,041 sessions; `/hi/rashifal*` 7,967 / 113 / 80; `/muhurat*` 1,786 / 41; everything else 1,989 / 35; `/rashifal*` (English) 295 impressions, 3 clicks. **Seasonal vs structural:** `/hi/rashifal` is structural so far (11-30..12-10 it had about 13 impressions a day; since 12-11 about 340; since 12-23 about 1,245), but its cause is **not determined** from our files, and a Google-side ranking test is possible. The rise of 12-23..12-25 on `/learn` pages is seasonal at least in part.

**Direct automation, both windows** (`ga4-cohorts.json` and `ga4-cohorts-prev.json`; a cohort is flagged at ≥ 20 sessions with 0% engagement; the flagged share is a **floor**):

| | W | P | change |
|---|---:|---:|---|
| Direct sessions | 602 | 291 | +106.9% |
| In flagged zero-engagement cohorts | **308 (51.2%)** | **78 (26.8%)** | **+24.4 points** |
| Largest cohort | Chrome / desktop / Singapore, **224** sessions, 0 engaged | Chrome / desktop / Singapore, 31 | ×7.2 |
| Other flagged W cohorts | Android Webview / mobile / China 36, Chrome / desktop / China 27, Chrome / mobile / China 21 | (not set) / desktop / United States 24, Android Webview / mobile / China 23 | |
| Unjudged small Direct cohorts | 195 sessions, **30 engaged (15.4%)** | 132 sessions, 21 engaged (15.9%) | |
| Direct sessions outside flagged cohorts | 294 | 213 | +38.0% |

Organic Search has 0 flagged cohorts in both windows (214 and 179 sessions sit in unjudged small cohorts, 110 and 103 engaged). So **the +311 Direct sessions are about 230 flagged-automated (308 − 78) plus about 81 other; Direct is not growth.** Real growth is Organic Search (+227 sessions, +99 engaged) and nothing else of size. AI Assistant: 8 sessions vs 5 (5 engaged vs 0), too small to read.

**Days at or above the spike and watch bars** (`ga4-anomalies.json`; median 43 active users a day; every day named with its source):

| date | users | source | read |
|---|---:|---|---|
| **12-25** (spike) | 93 | google / organic: `/hi/rashifal` 20 sessions (50% engaged), 7th-lord 9, jupiter-in-10th 6; direct landings on gochar-2027 (4, 25% engaged) and 7th-lord (3, 0%) | **real organic readers.** GSC clicks that day were **85** (12-22 had 24), so the explainer's "flat Search Console clicks, probably Discover" does not hold; Discover is 0. Not automated |
| 12-24 (watch) | 56 | google / organic: `/hi/rashifal` 15 sessions, 73% engaged | real; GSC clicks 41, impressions 4,662 |
| 12-22 (watch) | 60 | (direct) → `/learn/sade-sati/` 9 sessions, 0 engaged; "18 of 48 sessions zero engagement (Singapore 6, Android Webview/China 5)" | **mixed, automated share not growth** |
| 12-15 (watch) | 67 | (direct) → 7th-lord 11, planets-in-7th 10, both 0 engaged; "18 of 56 zero engagement (Singapore 14)" | **mixed, automated share not growth** |
| 12-08 (watch) | 60 | (direct) → planets-in-7th 5; "20 of 55 zero engagement (Singapore 8, US 7, China 3)" | **mixed** |
| 12-05 (watch) | 62 | google / organic → jupiter-in-10th 5; "15 of 45 zero engagement (Singapore 8, Indonesia 3, Vietnam 2)" | **mixed** |

Same-day GSC clicks for the five other days were 12-05: 29, 12-08: 31, 12-15: 24, 12-22: 24, 12-24: 41 (median of W ≈ 21). The only day with a clear search spike in clicks is 12-25.

### Lever 2 — Where time is spent (`verify-first.json`, `ga4.json` folded landings; W)

| page | sessions | engaged | engaged rate | avg engagement | GSC impr, pos |
|---|---:|---:|---:|---:|---|
| `/learn/7th-lord-placement-marriage-guide` | 142 | 58 | 41% | 78 s | 6,807, 7.2 |
| `/` | 93 | 45 | 48% | **175 s** | 326, 6.3 |
| `/hi/rashifal` | 80 | 47 | 59% | 24 s | 7,950, 23.8 |
| `/learn/jupiter-in-10th-house-career` | 55 | 28 | 51% | 93 s | 3,825, 6.7 |
| `/learn/planets-in-7th-house-marriage` | 50 | 9 | **18%** | 14 s | 2,630, 6.6 |
| `/muhurat/griha-pravesh` | 47 | 34 | **72%** | 64 s | 1,318, 7.2 |
| `/learn/rahu-mahadasha-ketu-antardasha` | 44 | 22 | 50% | **144 s** | 1,862, 7.0 |
| `/learn/career-during-sade-sati` | 43 | 20 | 47% | **173 s** | 1,673, 5.1 |

- Longest reads: `/` 175 s, `career-during-sade-sati` 173 s, `rahu-mahadasha-ketu-antardasha` 144 s, `chronic-health-issues-kundli` 269 s on 24 sessions (12 engaged). Shortest: `gochar-2026` (41 sessions, 7 engaged, 3 s), `gochar-2027` (26 sessions, 2 engaged, 5 s), `planets-in-7th` (14 s).
- **Short-stay landings classed from their events** (`ga4-journeys.json`, `ga4.json` by channel): `gochar-2026` Direct 24 of 39 sessions, 92% bounce, 0 journey events; `planets-in-7th` Direct 40 of 50, 92.5% bounce, only 2 `scroll`; `gochar-2027` Direct 22 of 26, 95% bounce. **All three are bad-intent / automated, not broken:** their Organic Search sessions engage normally (planets-in-7th Organic 10 sessions, 6 engaged; `7th-lord` Organic 113 sessions, 56 engaged, 50% bounce; `7th-lord` Direct 24 sessions, 0 engaged).
- **Tool funnel visible in W:** `tool_submitted` 223 events, `ask_answered` 101, `kundli_generated` 61, `muhurat_searched` 43, `cta_click` 28, `share` 27, `matching_completed` 4, `numerology_completed` 4, `dosha_check_completed` 3, `subscribe_completed` 1. By landing (sessions with `tool_submitted`, total 100): `/` 38, `/muhurat/griha-pravesh` 21, `rahu-mahadasha-ketu-antardasha` 5, `chronic-health-issues-kundli` 4, `/numerology` 4. **Learn landers: 1,041 sessions, 23 with `tool_submitted` (2.2%).** Different window from #2069's 3.0%, so the two are not a trend.
- **`cta_click` by from → to** (28 events): `chronic-health-issues-kundli` → `/` 5, `rahu-mahadasha-ketu-antardasha` → `/dasha` 3, `manglik-dosh` → `/manglik-check` 2, `planets-in-7th` → `/kundli` 2, `vimshottari-dasha-explained` → `/` 2.
- **The per-tool split is not readable:** GA4 answered 400 for `customEvent:tool`, `event_type` and `mode` (unregistered); open #1834 holds it.

### Lever 3 — Errors

| source | read |
|---|---|
| `llm-usage.json`, trailing 7 days to 2026-12-28 | 194 calls, 147 cache hits (**75%**), 47 misses; input 172,175 tokens, output 35,435; **fallbacks 0**; **HTTP 5xx 0** on all 7 recorded days |
| by route | `natal` 139 calls, 87% hit, 6,638 tokens per measured call (17 measured); `rashifal` 25 calls, 100% hit, tokens not measured on hits; `ask` 23 calls, **0% hit**, 2,000 tokens per call; `matching` 5 calls, 1,909; `today` 2 calls, 1,888 |
| Groq budget | peak day 2026-12-26: **84,906 measured tokens** (`peak_day_measured_tokens`), of which `openai/gpt-oss-20b` 54,037. Against the 200,000 TPD figure in CLAUDE.md that is 42% (my arithmetic). The file also carries `peak_day_tokens` 13,877 for the same date under a different definition; I quote the measured one |
| `verify-production.yml`, last 30 runs | 29 success, **1 failure**: 2026-12-27T03:17Z, "could not reach the natal reading (HTTP 400) and it is not the over-quota page" (`DEPLOY_REV bhagya-01184-44r`). The six runs after it passed. **No open issue tracks it.** One self-cleared failure is a lead, not a finding; if it recurs, the first question is whether the sweep's natal-reading probe input started returning 400. Not filed |
| `tool_error` in GA4 | 1 event in W (the only tool failure the instrumentation recorded) |

### Lever 4 — Search demand (query×page, **26% coverage**: a partial view)

| theme | visible impressions (W) | existing page | read |
|---|---:|---|---|
| Hindi-daily "rashifal" in Latin script and Devanagari | `rashifal` 2,553 (44 clicks, pos 21.9), `aaj ka rashifal` 1,447 (17, pos 28.1), `rashifal today` 588 (6, 18.8), `today rashifal` 512 (8, 23.7), `आज का राशिफल` 314 (1, 27.7), `राशिफल` 176 (2, 25.7) | **`/hi/rashifal`** serves all of them. Of its 7,537 query-visible impressions, 6,827 are Latin-script queries | **Two of our pages rank for the same query.** `rashifal` shows 2,470 impressions at pos 21.9 on `/hi/rashifal` and **83 impressions at pos 9.6 on the English `/rashifal`** (`gsc-query-page.json`: the English page has 146 query-visible impressions in all). Google sends 97% of that query's impressions to the lower-ranked Hindi page. Whether they cannibalise each other is **not determined** from a 26% view. Existing pages named; I do not propose a new one. This is the largest impression pool outside `/learn`, at position 15–28 |
| 7th-lord queries with no clicks | `7th lord` 158 (0 clicks, pos 9.0), `7th house lord saturn in 12th house spouse` 141 (0, 8.7), `7th lord in 7th house spouse meeting` 63 (1) | `/learn/7th-lord-placement-marriage-guide/` | answer-first slices #2191 and #2220 shipped 12-25 (pending) |
| Jupiter in 10th | `jupiter in 10th house` 229 (1 click, pos 8.0), `guru in 10th house` 82 (0), `jupiter 10th house` 68 (0) | `/learn/jupiter-in-10th-house-career/` | #2238 shipped 12-26 |
| Debilitated Sun | `sun debilitated sign` 54 + `sun debilitated in which sign` 53, 0 clicks | `/learn/debilitated-sun-career/` | the #835 FAQ has been live since 2026-11-13 and the queries still show 0 clicks: **MISS stands** |
| Sade Sati dates | `aries sade sati start and end date` 53 (0, pos 10.2) | `/learn/sade-sati/` | #2176 shipped 12-25 |
| "yes" | 85 impressions, 43 of them on `gochar-2026` at 3.6 | `/learn/gochar-2026-planetary-transits/` | non-topical; likely a weak query attached to a high-position page; not actionable |
| Brand | `shubh bhagya` 99 (3 clicks), `bhagya chart` 56 (3) | `/` (pos 1.5 and 4.8) | fine |
| "rashifal 2027" / "horoscope 2027" | **not visible** in the query export: 1 impression (`2027 planetary transits` → `/learn/rashifal-2027/`, pos 4) | `/rashifal/2027` (unknown to Google) | absence in a 26% view is a gap, not evidence of no demand |

### Lever 5 — Content opportunities (festival dates only from `festival_registry.py`, source "Drik Panchang")

Registry rows dated 2026-12-28 → 2027-02-22 (8 weeks): **only three**, each with a dated `/learn` page.

| date | festival | `/learn` page | index state, 2026-12-28 | W impressions |
|---|---|---|---|---:|
| 2027-01-15 | Makar Sankranti | `makar-sankranti-2027` | indexed (crawled 12-22) | 49, pos 8.6 |
| 2027-01-15 | Pongal | `pongal-2027` | indexed (crawled 12-22) | 42, pos 20.0 |
| 2027-02-11 | Vasant Panchami | `vasant-panchami-2027` | indexed (crawled 12-12; stale in index) | 32, pos 9.6 |

Next after the window: Maha Shivratri 2027 (page exists, 16 impressions, pos 7.6) and Holi 2027 (page exists, **126 impressions at pos 23.5**, queries `holi 2027` 28 impressions at pos 13.6). Holi is the largest dated-festival pool and it is on page 3. **Annual pages whose year is ending:** `gochar-2026-planetary-transits` is the site's #2 page by impressions (5,848) and its year ends in three days; its successor `gochar-2027-planetary-transits` has 168 impressions at pos 4.6 and is indexed (crawled 12-13). The year-bound page's CTR problem is #1922's; what the registry cannot tell me is whether the 2026 page should be kept or redirected at year end, which is a product call.

### Lever 6 — Index status (`index-status.json`, 2026-12-28T01:00Z, GSC URL Inspection, 258 inspected, 0 errors, quota 258 of 2,000)

| state | count |
|---|---:|
| Indexed | 215 |
| **Not indexed** | **43** |
| Changed after Google's last crawl ("stale") | 198 |
| Canonical mismatch / blocked / unknown | 0 / 0 / 0 |

Ranked by value (impressions, W):

| URL | state | impressions | read |
|---|---|---:|---|
| `/hi/rashifal` | indexed, changed 12-26, last crawled 12-10 | 7,950 | stale: Google's copy predates #2165 by 14 days |
| `/learn/7th-lord-placement-marriage-guide/` | indexed, changed after last crawl | 6,807 | stale |
| **`/rashifal/2027`, `/hi/rashifal/2027`** | **URL is unknown to Google** | 0 | changed 12-26 18:15Z; 2 days old. **Filed #2307**: `request_indexing` cannot list them because `_names_year()` matches only `/learn/` paths |
| `/learn/venus-remedies/`, `second-marriage-yoga-kundli/`, `dhana-yoga-wealth-combinations/`, `ketu-remedies/`, `hasta-nakshatra/` | Crawled - currently not indexed (last crawl 10-11 to 10-25) | 42 / 19 / 0 / 0 / 0 | #2070's pages; 3 not recrawled since October |
| `/learn/griha-pravesh-muhurat-2026-2027/` | Crawled - currently not indexed, changed after crawl | 0 | tracked by #1636 |
| 6 of the 19 pages in #2048 | URL is unknown to Google | 0 | `rishi-panchami-2027` 7 days; the other five are 1–2 days old |
| `/rashifal/virgo` | Crawled - currently not indexed | 0 | one of the 12 daily sign pages |

### Lever 6b/6c — The wired exports

| export | read |
|---|---|
| `gsc-query-page.json` (#1432) | present; coverage 26%; used in Lever 4 |
| `gsc-page-daily.json` (#953) | present; used above to split `gochar-2026`, `sade-sati` and `/hi/rashifal` at their dates |
| `ga4-page-locations.json` (#1237) | present, `by_day_complete: true`. 470 of 6,154 events (7.6%) carry a query string. Watched parameters over all of W: `q` 135 events (all `/ask`), `city` 31 (`/panchang` 29), `email` **1** (on `/`), `token` 0. `q` events per day after #1771's deploy (12-10 → 12-25, `by_day`): **78 over 16 days (4.9 a day)**; before it, 12-02 → 12-08 (seven days) shows 5, 9, 23, 5, 0, 6, 5 = 53 (7.6 a day, 11-28 adds 4 more, 11-29..12-01 are 0). The per-day maximum is 23 (12-04). **The `/ask?q=` leak is not fixed**, and nothing has moved since #1771's MISS. `email` = 1 on `/` is the newsletter-form leak #1912 closed on 12-18; one event in a window that starts before that deploy proves nothing either way, so #1912 stays pending to 2027-01-18 |
| `ga4-journeys.json` (#1534) | present; split by `tool` / `event_type` / `mode` unregistered (HTTP 400), see Lever 2 |
| `ga4-cohorts.json` and `-prev.json` | both present; Direct's automated share above |
| `signins.json` (#1861) | present, instrumented from 2026-12-17. Server sign-ins on the 9 known days since 12-17 are all **0**; `login` does not appear among GA4's 20 event rows in W. Compared over the 7 dates both cover (12-17..12-22 and 12-24): 0 and 0. A match at zero, with no sign-in activity to confirm either counter. 21 of the 30 days are null (not zero) |
| `kundli-submissions.json` | server fresh kundlis, non-probe, 73 over 25 known days 12-01..12-27 (3 unknown). **GA4-to-server ratio is not computable:** the GA4 window starts 11-28, before the collector's `window.from` (12-01), and 12-23 and 12-25 are unknown. GA4 `kundli_generated` was 61 in W; the two are not divided |

---

## 5. Filed this run

| # | issue | why |
|---|---|---|
| **#2307** | seo: `/rashifal/2027` and `/hi/rashifal/2027` are unknown to Google and missing from `request_indexing` | Evidence Block validated (PASS, `verify_issue_evidence.py 2307`). The defect in the list is measured; the harm is not yet shown, because the hubs are 2 days old and ship-to-crawl on this site has run 1 to 21 days. The issue says so |

No other issue filed. Not filed, with reason: the 12-27 `verify-production` failure (one, self-cleared); `/hi/rashifal` cause (outside our data); Direct-automation (already measured every run, no code fix is named); the two-pages-one-query split on "rashifal" (a finding for product-manager, not a defect, and not determined to be harm).

## 6. Measurement gaps (last three reports read: `measurements/2026-12-25.md`, `-26.md`, `-27.md`)

| gap | in all three? | covered |
|---|---|---|
| Per-tool funnel (custom dimensions unregistered) | yes | **open #1834**; no new issue |
| Why `/hi/rashifal` appeared on 12-11 and rose again on 12-23 | yes ("cause not determined" in the 12-26 and 12-27 reports; my 12-25 read of the same) | not measurable from our exports: the cause is Google-side. **No issue**: there is no measurement to ask for. The nearest one is a query×page export with a date split, which the GSC API does not offer at 26% coverage |
| 12-23/12-24 site-wide impression jump | 12-27 report only | **cause still not determined**; now four days of data show it persisting (4,662, 5,461). Same reason as above |
| GA4 to server kundli ratio | yes (not computable) | **open #1068 line**; the structural reason is stated in Lever 6b |
| Direct automated share, previous window | 12-25 report, now fixed by #2099 | MET, no longer a gap |

**What I could not determine, and the one measurement that would settle each:**

| unknown | the measurement |
|---|---|
| Whether the 12-25 answer-first slices move clicks | a clean 28-day window from 12-26; scoreable 2027-01-25/26 (35 timers set) |
| Whether #1600's title cost `gochar-2026` its clicks | the 12-30 score on a window starting after 11-29; the early read (0.27% vs 0.81% baseline) points to a miss but is confounded by season and two later edits |
| Why `/hi/rashifal` rose on 12-11 and 12-23 | not measurable by us |
| Whether Direct's flagged cohorts include any real users | GA4 cannot prove automation; the unjudged small cohorts engage at 15.4% |
| Demand for "rashifal 2027" / "horoscope 2027" | the query export sees 26%; the two hubs have no impressions yet because Google does not know them |
