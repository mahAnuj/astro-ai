# Analyst report — 2026-12-27

**Windows.** W = **2026-11-27 → 2026-12-24** (28 days, ends 3 days back). P = **2026-10-30 → 2026-11-26** (previous 28 days). Every number below is W unless it says P. GSC and GA4 both cover 100% of their property totals (GSC page mode 53,917 impressions / 647 clicks, GA4 1,368 sessions), neither truncated. The query view covers **24%** of impressions (partial; Google withholds the rest).

**Headline.** Impressions +63% and sessions +59% against P, but the quality of that growth is thin: (1) a third of the extra impressions are one new page, `/hi/rashifal`; (2) over half of the extra sessions are Direct, and Direct's flagged-automated share of sessions doubled; (3) clicks +39% and engaged sessions +29%, against sessions +59%. Engagement time in total is **down** 3.4%. 12-24 is a one-day impression jump (4,662) whose cause is not determined.

---

## 1. The 6–20 band against OBJECTIVE.md (window W, GSC page mode, `gsc-band.json`)

Band = pages at average position 6–20: **122 pages, 35,792 impressions = 66% of the property's impressions, 441 clicks (68% of clicks), weighted CTR 1.23%** (`emitted_coverage_pct` 66). In page mode `position` is the page's average across its queries.

| # | Page | Impr | Clicks | CTR | Pos | Read |
|---|---|---:|---:|---:|---:|---|
| 1 | /learn/7th-lord-placement-marriage-guide/ | 6,459 | 97 | 1.50% | 7.2 | near band weighted CTR; 2,056 → 6,459 impressions vs P |
| 2 | /learn/jupiter-in-10th-house-career/ | 3,730 | 44 | 1.18% | 6.7 | at band CTR |
| 3 | /learn/planets-in-7th-house-marriage/ | 2,557 | 11 | **0.43%** | 6.6 | CTR outlier |
| 4 | /learn/sade-sati/ | 1,753 | 8 | **0.46%** | 13.6 | position fell from 7.0 (P); decay |
| 5 | /learn/debilitated-sun-career/ | 1,693 | 13 | **0.77%** | 6.7 | impressions 2,601 → 1,693 |
| 6 | /learn/panch-mahapurush-yoga/ | 1,296 | 5 | **0.39%** | 7.7 | CTR outlier |
| 7 | /learn/rahu-mahadasha-ketu-antardasha/ | 1,793 | 37 | 2.06% | 7.1 | impressions 2,897 → 1,793, clicks 51 → 37 |
| 8 | /learn/saturn-in-10th-house-career/ | 1,496 | 29 | 1.94% | 6.1 | impressions 642 → 1,496 |
| 9 | /muhurat/griha-pravesh | 1,256 | 29 | 2.31% | 7.1 | healthy |
| 10 | /learn/10th-lord-in-6th-house-career/ | 983 | 21 | 2.14% | 6.7 | healthy |

Ranked by the band's own `impressions × achievable CTR gain` (`band_opportunity` 290.5 for #1 down to 36.8 for the 11th, `/learn/rahu-in-vedic-astrology/`). Not in the table, same list: sun-mahadasha 786, sun-in-10th 705, mercury-remedies 738, pushya-nakshatra 589 (CTR 0.51%), the-9-grahas-overview 555 (0.54%).

**CTR outliers.** Outliers against the band's own weighted 1.23%: `planets-in-7th` 0.43% (2,557), `panch-mahapurush-yoga` 0.39% (1,296), `sade-sati` 0.46% (1,753), `debilitated-sun-career` 0.77% (1,693) against peers at 1.5–2.3% (`7th-lord` 1.50%, `rahu-mahadasha-ketu-antardasha` 2.06%, `saturn-in-10th` 1.94%, `griha-pravesh` 2.31%). Whether that is a title problem or a query-mix problem **cannot be settled from a 24% query view**.
**Outside the band, a top-5 outlier:** `/learn/gochar-2026-planetary-transits/` **5,516 impressions, 16 clicks, CTR 0.29% at position 3.7** (P: 3,953 impr, 32 clicks, pos 4.7). Year-bound page with 4 days of 2026 left; clicks fell 32 → 16 while impressions rose 40%. Tracked by #1922 (open); #1600 scores the title change on 2026-12-30.

**Decay (`gsc-trend-page.json`, W vs P, ≥200 P impressions):**

| Page | Impr W / P | Clicks W / P | Pos W / P |
|---|---:|---:|---:|
| /learn/sade-sati/ | 1,753 / 1,954 | 8 / 17 | **13.6 / 7.0** |
| /learn/vimshottari-dasha-explained/ | 361 / 437 | 5 / 3 | 11.2 / 7.6 |
| /learn/manglik-dosh/ | 487 / 490 | 5 / 4 | 9.9 / 7.1 |
| /learn/rahu-mahadasha-ketu-antardasha/ | 1,793 / 2,897 | 37 / 51 | 7.1 / 6.6 |
| /learn/debilitated-sun-career/ | 1,693 / 2,601 | 13 / 17 | 6.7 / 6.4 |

Query-level fall (24% view): "sun debilitated in which sign" 285 → 48 impressions, "sun is debilitated in which sign" 144 → 28; these two explain most of the `debilitated-sun-career` drop. Decay confound: a #267 slice for `sade-sati` (#2176, deployed 2026-12-25) and `gochar-2026` (#2203) landed at the very end of W, so neither is in these numbers.

---

## 2. Post-ship scoring (issues closed in the last 45 days with `thesis:` and `metric:`)

`gh issue list --state closed` since 2026-11-12 returned 300 issues; **84** carry both fields after dropping QA follow-ups, main-red and INFRA/CHORE tickets. Most are code, gate or copy metrics that GA4/GSC cannot score; I scored only those whose metric names a traffic or analytics surface. Clean-window rule: window start (today − 31 = 2026-11-26) on or after the deploy.

### Posted this run

| Issue | Ship (merge date) | Verdict | Where |
|---|---|---|---|
| #2230 | ga4-cohorts small-cohort engaged sessions (PR #2246, 2026-12-26) | **MET** — fields on every channel row, both windows; Direct automated floor 51.3% (P 26.0%), ceiling 89.8% | comment posted |
| #2267 | Sade Sati "which signs now" block (PR #2268, 2026-12-26) | **pending — scoreable from 2027-01-26** | comment posted + timer |
| #2243 | 10th lord in 6th page (PR #2244, 2026-12-26) | **pending — scoreable from 2027-01-26**; sample-floor warning (72 visible impressions for the target query) | comment posted + timer |
| #2074 (open) | n/a, measurement | the ex-`/hi/rashifal` fall is real (−19%/day 12-14 → 12-21) and reversed at the window's tail | comment posted |

### Scored earlier, unchanged this run (not re-posted)

| Issue | Earlier verdict | Date |
|---|---|---|
| #1336 muhurat share URL | **MISS** (0 share-URL landings vs floor 10) | 2026-12-22 |
| #1325 muhurat landing dates | **MISS** on all three bars | 2026-12-22 |
| #1322 muhurat honest count | **MISS** on bounce bar; cause not separable | 2026-12-22 |
| #1771 /ask `q=` out of GA4 `page_location` | **MISS** | 2026-12-26 |
| #1229, #1469, #1534, #1411, #1416 | PARTIAL | 2026-12-19 → 12-24 |
| #1226 | cannot be scored as written | 2026-12-19 |
| #1436, #1437, #1448, #1641, #1692, #2099, #2179, #2050, #2051, #1217, #1236, #1277, #1432, #1506 | MET | various |

**Re-read this run, verdict unchanged:** #1771. `ga4-page-locations.json` `by_day` (complete): `q=` events 2026-12-10 → 12-24 = **78 over 15 days (5.2/day)** against **63 over 12 days (5.3/day)** for 2026-11-27 → 12-08 (12-09, the deploy day, 0). The fix did not move the rate; the MISS stands, and #2228 (open) is the follow-up. `email=` shows 1 event on 2026-12-13, **before** the #1912 deploy (2026-12-18); #1912 cannot be scored until a window starts after 12-18.

### Pending, scoreable on the date shown (timers written to `/tmp/analyst-timers.txt`, 26 lines)

| Date | Issues |
|---|---|
| 2026-12-30 | #1600 (gochar-2026 title), #1606 (gochar-2027 links) — **3 days away** |
| 2027-01-11 | #1905 |
| 2027-01-15 | #1861 |
| 2027-01-18 / 01-19 | #1912 / #1969 (#1969 "likely unscoreable at this traffic") |
| 2027-01-24 | #2163 (`/hi/rashifal` 12 readings) |
| 2027-01-25 | #2176, #2191, #2194, #2198, #2203, #2205, #2207, #2212, #2214, #2217, #2220 |
| 2027-01-26 | #2238, #2240, #2243, #2267 |
| 2027-01-31 | #1639, #1690, #1926 (the metric window is 2027-01-01..01-28) |
| 2027-02-28 | #1571 |

**Not scoreable by me, stated:** #2245 (`growth_split.py` key, measured from `/admin/ops`, not GA4/GSC); #1546 (count of 303 hrefs, a crawl not a traffic metric; no analyst note on it). **Combined #267 slice confound:** 13 slices landed 2026-12-25 / 12-26 on pages that share queries and inbound links; per-page deltas will be scored per page, but the group moves together with the seasonal demand on those queries.

**Misses first.** The three muhurat ships (#1322, #1325, #1336) moved nothing measurable; #1771 left the `q=` rate unchanged. None of these has a traffic hit on record this window, which is the finding: **the only traffic movement in W comes from a new page (`/hi/rashifal`) and from queries the site already ranked for, not from any scored ship.**

---

## 3. Confounds (checked before every delta)

| Confound | Finding |
|---|---|
| Concurrent ships | `git log origin/main --since=2026-11-27`: **529 commits**. Those touching the top pages: #2163 `/hi/rashifal` 12 readings (2026-12-24 19:33Z), #2176 Sade Sati dates (12-25), 13 #267 slices (12-25/26), the Rashifal 2027 hub (12-22/26), #1602 gochar title (11-29). Movement on a page cannot be attributed to one of them. |
| `/hi/rashifal` appearance | 19 impressions on 12-10 → 347 on 12-11, avg position 6.8 → 11.2 site-wide on 12-11 (the rest of that move is this page entering the average at position ~30). **No commit that day names it; cause not determined.** |
| Seasonality | `gochar-2026` is year-bound; Sade Sati, 2027 and rashifal queries are calendar-driven. One year of data: season cannot be separated from ships. |
| Page reachable? | `llm-usage.json` (7 days, 2026-12-21 → 12-27): **0 fallbacks, 0 HTTP 5xx**, 5xx recorded for 6 of 7 days. `verify-production.yml`: last 100 runs since 2026-12-21T21:59Z, **99 success, 1 cancelled, 0 failed**. |
| Sample size | 28-day deltas of single-digit clicks are noise; most #267 slice bars are 0 → 2 clicks. |
| Automated traffic | See §4.1; Direct is not read as growth. |

---

## 4. The owner's levers

### 4.1 Growth (W vs P)

| Metric | W | P | Change |
|---|---:|---:|---:|
| GSC impressions (page-row sums) | 54,084 | 33,229 | +62.8% |
| GSC clicks | 647 | 465 | +39.1% |
| GSC CTR | 1.20% | 1.40% | −0.2 pp |
| Impressions excl. `/hi/rashifal` | 47,683 | 33,198 | +43.6% |
| Clicks excl. `/hi/rashifal` | 569 | 465 | +22.4% |
| GA4 sessions | 1,368 | 860 | +59.1% |
| GA4 active users | 1,179 | 712 | +65.6% |
| GA4 new users | 1,181 | 704 | +67.8% |
| GA4 engaged sessions | 477 | 369 | **+29.3%** |
| GA4 engagement seconds | 94,310 | 97,582 | **−3.4%** |
| Returning share (user-days, status ok, ≥50) | 8.5% (109) | 11.2% (89) | **−2.7 pp** (down) |

GSC clicks/day was 319 in the first 14 days and 328 in the last 14, while impressions rose 24,296 → 29,788; the click rate is flat while impressions grow. (`ga4-daily.json` states the returning share as 8.8% over its own user-day base; `ga4-trend.json` says 8.5%; I use the trend file for both windows.)

**By channel (`ga4-trend.json`, sessions W / P, engaged W / P):**

| Channel | Sessions | Engaged | Read |
|---|---:|---:|---|
| Organic Search | 778 / 567 (+37.2%) | 412 / 315 (+30.8%) | real; engaged rate 53.0% (P 55.6%) |
| Direct | 577 / 288 (**+100.3%**) | 59 / 53 (+11.3%) | **not growth**: 289 more sessions, 6 more engaged |
| AI Assistant | 8 / 5 | 5 / 0 | too small |
| Unassigned, Referral, Organic Social | 4, 2, 1 | 0, 0, 1 | too small |

**Direct's automated share, both windows (`ga4-cohorts.json`, `ga4-cohorts-prev.json`):**

| | W | P | Change |
|---|---:|---:|---:|
| Direct sessions | 577 | 288 | +289 |
| Sessions in cohorts ≥20 with 0% engagement (floor) | 296 (**51.3%**) | 75 (26.0%) | **+25.3 pp** |
| Unjudged small-cohort Direct sessions / engaged | 189 / 30 | 130 / 21 | |
| Organic Search in zero-engagement cohorts | 0 of 778 | 0 of 567 | |
| Flagged Direct cohorts (W, 4) | Chrome / desktop / **Singapore 221**, Android Webview / mobile / China 35, Chrome / desktop / China 20, Chrome / mobile / China 20 (all 0 engaged) | 3 cohorts, 75 sessions | Singapore cohort alone is 221 of 577 Direct sessions |

The flag is a lower bound and "a flag, not a proof" (GA4 cannot prove automation). Of the +289 Direct sessions, **+221 are in flagged cohorts.** The +467 active users in W includes them: call neither the +65.6% users nor the +100% Direct a user-base gain.

**Spike / watch days (`ga4-anomalies.json`; `spikes` is empty, **7 `watch` days** (12-15, 12-05, 12-08, 12-22, 12-24, 12-06, 12-11), Discover = 0 clicks and 0 impressions on every day of W):**

| Date | Active users (median 42) | Source named | Read |
|---|---:|---|---|
| 2026-12-05 | 62 | google / organic → jupiter-in-10th (5); 15 of 45 sessions zero engagement (Singapore 8, Indonesia 3, Vietnam 2) | mixed: organic readers plus an automated cohort |
| 2026-12-08 | 60 | (direct) → planets-in-7th; 20 of 55 zero engagement (Singapore 8, US 7, China 3) | mixed |
| 2026-12-11 | 52 | google / organic → 7th-lord; **30 of 48** zero engagement (Singapore 16) | mostly automated |
| 2026-12-15 | 67 | (direct) → 7th-lord (11) and planets-in-7th (10); 18 of 56 (Singapore 14) | mixed |
| 2026-12-06 | 52 | google / organic → saturn-in-10th (5); engaged rate 37%, 93.6 s | looks like real readers; GSC clicks 27 that day |
| 2026-12-24 | 56 | google / organic → /hi/rashifal (15); engaged 44%, 57.0 s | looks like real readers; GSC clicks 41, the window's highest day; Discover 0 |

Five of the seven (12-05, 12-08, 12-11, 12-15, 12-22) carry a zero-engagement automated cohort (Singapore in every case) and are not growth; 12-06 and 12-24 look like real organic readers, and 12-24 matches the day Search Console impressions and clicks peaked. The anomaly explainer labels some zero-engagement sessions "google / organic"; Search Console clicks that day are flat (21–31), so those labels are not matched by clicks. `admin_sessions` was **0 on all 28 days** (no internal-traffic leak after #735).

**Page groups driving GSC change (impressions W vs P):** `/hi/rashifal` 31 → 6,401 (+6,370; position 26.0), `7th-lord-placement-marriage-guide` 2,056 → 6,459 (+4,403), `gochar-2026` 3,953 → 5,516 (+1,563), `jupiter-in-10th` 2,528 → 3,730 (+1,202), `saturn-in-10th` 642 → 1,496 (+854), `planets-in-7th` 1,868 → 2,557. Falls: `rahu-mahadasha-ketu-antardasha` −1,104, `debilitated-sun-career` −908. **Seasonal vs structural:** 166 page rows in W vs 140 in P; `/hi/rashifal` is a new surface; `gochar-2026` is calendar-driven. Two windows cannot say whether any of it persists.

**12-23 / 12-24 impression jump:** site daily impressions 2,208 (12-22), 2,864 (12-23), **4,662 (12-24)**, against 1,500–2,000 earlier in W. On 12-24: `/hi/rashifal` 1,259, `7th-lord` 636 (vs 212 two days earlier), `gochar-2026` 440, `jupiter-in-10th` 215. Clicks that day were 41 (daily range 12–41, W median ~21). **Cause not determined**; the window ends on 12-24, so 12-25 and 12-26 are unread. Not reported as growth.

**Second-hand growth signal that is real:** Organic Search sessions +37.2% and engaged +30.8%, with the engaged rate flat to slightly down (53.0% vs 55.6%).

### 4.2 Where time is spent (`verify-first.json`, `ga4.json`, W; landings folded across query strings and trailing slash, 143 paths)

| Page | Sessions | Engaged | Engaged rate | Avg engagement (s) | GSC impr / pos |
|---|---:|---:|---:|---:|---|
| /learn/7th-lord-placement-marriage-guide | 134 | 57 | 43% | 79 | 6,459 / 7.2 |
| / | 92 | 46 | 50% | 183 | 326 / 6.3 |
| /hi/rashifal | 60 | 37 | 62% | 25 | 6,401 / 26.0 |
| /muhurat/griha-pravesh | 49 | 36 | **73%** | 63 | 1,256 / 7.1 |
| /learn/jupiter-in-10th-house-career | 53 | 26 | 49% | 88 | 3,730 / 6.7 |
| /learn/rahu-mahadasha-ketu-antardasha | 43 | 21 | 49% | 148 | 1,793 / 7.1 |
| /learn/career-during-sade-sati | 41 | 20 | 49% | 191 | 1,663 / 5.2 |
| /learn/saturn-in-10th-house-career | 36 | 13 | 36% | 82 | 1,496 / 6.1 |
| /learn/10th-lord-in-6th-house-career | 27 | 13 | 48% | 113 | 983 / 6.7 |
| /rashifal | 16 | 13 | 81% | 33 | 219 / 8.4 |

Organic Search alone (landing × Organic): `7th-lord` 108 sessions, 51% engaged; `/hi/rashifal` 59 (63%); `jupiter-in-10th` 48 (52%); `griha-pravesh` 42 (**76%**); `rahu-mahadasha-ketu-antardasha` 36 (58%).

**Short-stay landings classed (`ga4-journeys.json`, `ga4.json` channel split):**

| Landing | Sessions | Engaged | Class | Basis |
|---|---:|---:|---|---|
| /learn/planets-in-7th-house-marriage | 50 | 9 | **bad-intent / automated** | Direct 39 sessions, 3 engaged; Organic 11 sessions, 6 engaged (55%) |
| /learn/rahu-mahadasha-career-problems | 38 | 8 | **bad-intent / automated** | Direct 12, 0 engaged; Organic 26, 8 engaged (31%) |
| /learn/gochar-2026-planetary-transits | 38 | 6 | **bad-intent / automated** | Direct 22, 1 engaged; Organic 16, 5 engaged |
| /learn/sade-sati | 26 | 8 | mixed | Direct 15, 1 engaged; Organic 11, 7 engaged (64%) |

Not "broken": the organic arrivals on these pages engage at 31–64%; the low rate is the Direct arrivals. These landings' engaged rates are therefore not a content signal.

**Tool funnels (sessions with the event, by landing; sessions are additive across landings for one event, not across events):**

| Event (W) | Events | Sessions | Top landings |
|---|---:|---:|---|
| `tool_submitted` | 233 | 103 | `/` 39, `/muhurat/griha-pravesh` 21, rahu-mahadasha-ketu-antardasha 5, `/numerology` 5 |
| `kundli_generated` | 64 | 52 | `/` 28, rahu-mahadasha-ketu-antardasha 5, chronic-health-issues-kundli 4 |
| `ask_answered` | 105 | 40 | `/` 26, chronic-health-issues-kundli 3 |
| `muhurat_searched` | 43 | 27 | `/muhurat/griha-pravesh` 21 |
| `cta_click` | 34 | 24 | chronic-health-issues-kundli 4, rahu-mahadasha-ketu-antardasha 4 |
| `matching_completed` / `numerology_completed` / `dosha_check_completed` | 4 / 7 / 3 | n/a | too small |
| `subscribe_completed` | 1 | n/a | |

1,368 sessions → 52 sessions with a `kundli_generated` (3.8%). `/` is the converting page (28 of 52). 34 `cta_click` events from learn pages → /kundli, `/`, `/dasha`, `/numerology`; the top path, `chronic-health-issues-kundli` → `/`, 5 clicks. **Kundli ratio (server vs GA4): not computable.** The GA4 window starts 2026-11-27; the collector's `window.from` is 2026-11-30, so the GA4 window never fits inside the marked non-probe dates; I do not divide `totals.fresh_generations` (69, 25 known days, 3 unknown: 12-23, 12-25, 12-27) by GA4. Naming for #1068: GA4 window 2026-11-27 → 12-24 vs non-probe window starting 2026-11-30.
**Sign-ins:** GA4 has no `login` row in W; the server count is **0** on every known day (2026-12-17 → 12-22, 12-24, 12-26: 8 days) and null before 12-17 (not instrumented), 12-23 and 12-25 unknown. Both read zero on the dates they share; the sign-in funnel has no volume to analyse.

### 4.3 Errors

| Route / source | Count | Tracked |
|---|---|---|
| LLM fallbacks (7 days, 12-21 → 12-27) | **0** | n/a |
| HTTP 5xx (same window, 6 of 7 days recorded) | **0** | n/a |
| `tool_error` GA4 event (W) | 1 | no issue found by title; too small to act on |
| `verify-production.yml` (100 runs since 2026-12-21) | 99 success, 1 cancelled, 0 failure | n/a |
| `/ask` `q=` in GA4 `page_location` | 78 events 12-10 → 12-24 | #2228 (open) |

LLM usage (7 days): 176 calls, 142 hits (80%), 34 misses. `natal` 129 calls, 90% hit, 6,597 tokens/call over 12 measured; `ask` 20 calls, **0% hit**, 2,006 tokens/call; `today` 2 calls; `rashifal` 25 calls, 100% hit, tokens not recorded. Peak day 2026-12-26: 84,906 measured tokens, 54,037 on `openai/gpt-oss-20b` (the daily-TPD ceiling documented is 200,000 TPD per model; 54,037 is 27% of it).

### 4.4 Search demand (`gsc-all.json`, `gsc-trend-query.json`, `gsc-query-page.json`; **query coverage 24%**)

| Theme | Impressions (visible) | Page that serves it | Read |
|---|---:|---|---|
| "rashifal", "aaj ka rashifal", "rashifal today", "today rashifal", "आज का राशिफल", "राशिफल", "rashi bhavishya", "horoscope in hindi" | 2,125 + 1,104 + 438 + 417 + 261 + 141 + 101 + 86 | **/hi/rashifal** at positions 21–47; 78 clicks in W | the single largest demand on the site, ranked at position 26.0 |
| "jupiter in 10th house", "guru in 10th house", "jupiter 10th house" | 244 + 89 + 69, position 8.0–9.5 | jupiter-in-10th-house-career | 1 click on 244 |
| "7th lord", "7th house lord saturn in 12th house spouse", "7th lord in 7th house spouse meeting" | 142 + 152 + 67, position 8.5–8.9 | 7th-lord-placement-marriage-guide | 0 clicks on the first two |
| "rahu mahadasha ketu antardasha" | 181 (P 296) | rahu-mahadasha-ketu-antardasha | 7 clicks, position 7.3 |
| "10th lord in 6th house" | 72 | 10th-lord-in-6th-house-career | position 7.5 |

**Queries with no page:** none found in the visible 24%. Every visible query maps to an existing page. English "today rashifal" queries land on `/hi/rashifal`; `/rashifal` (219 impressions, position 8.4) and `/rashifal/<sign>` exist beside it. **Cannibalisation risk:** do not add a third page for "rashifal".
Query fall: "sun debilitated in which sign" 285 → 48; "which mahadasha is best for career" 74 → 32.

### 4.5 Content opportunities (dates from `festival_registry.py`, next 8 weeks: 2026-12-27 → 2027-02-21)

| Date | Festival | Page | W impressions | Index |
|---|---|---|---:|---|
| 2027-01-15 | Makar Sankranti | /learn/makar-sankranti-2027/ | 33 (pos 8.6) | submitted and indexed, crawled 2026-12-22 |
| 2027-01-15 | Pongal (Thai) | /learn/pongal-2027/ | 32 (pos 21.6) | indexed, crawled 2026-12-22 |
| 2027-02-11 | Vasant Panchami | /learn/vasant-panchami-2027/ | 28 (pos 9.5) | indexed, crawled 2026-12-12 |

All three dated festivals in the window have a page. Other lunar observances (ekadashis) are not in the registry and I did not verify any. **Annual pages whose year is ending:** `gochar-2026` (5,516 impressions, CTR 0.29%) has 4 days of 2026 left; `gochar-2027` is indexed and carries 164 impressions at position 4.6. Maha Shivratri 2027 and Holi 2027 are outside this 8-week window by registry date (Holi 2027 already has 120 impressions at position 23.3; Maha Shivratri 2027 15 at 7.7). The Rashifal 2027 pages: `/learn/rashifal-2027/` 9 impressions at 6.6; `/rashifal/2027` and `/hi/rashifal/2027` are **"URL is unknown to Google"** in `index-status.json`.

### 4.6 Index status (`index-status.json`, generated 2026-12-27T00:46Z; 254 sitemap URLs, 254 inspected, 0 errors, quota 254 of 2,000)

| Count | Value |
|---|---:|
| Indexed | 214 |
| **Not indexed** | **40** |
| Stale (changed after Google's last crawl) | 195 |
| Canonical mismatch / blocked | 0 / 0 |

Not-indexed pages by W impressions: `/learn/venus-remedies/` 44 (Crawled — currently not indexed, last crawl 2026-10-25), `/learn/budha-mercury-in-vedic-astrology/` 39 (2026-10-22), `/learn/second-marriage-yoga-kundli/` 21, `/learn/chandra-moon-remedies/` 16, `/learn/11th-lord-placement-gains-guide/` 14, `/learn/love-vs-arranged-marriage-kundli/` 13, `/learn/ashlesha-nakshatra/` 13. Core tool pages with no impressions: `/muhurat` (URL unknown to Google), `/dasha` and `/panchang` (Discovered — currently not indexed), `/rashifal/virgo` (Crawled — currently not indexed). `request_indexing` list (10 URLs) leads with 2027 pages: `ganesh-chaturthi-2027`, `griha-pravesh-muhurat-2026-2027` (changed 12-15, last crawled 2026-08-11), `kartika-purnima-2027`, `krishna-janmashtami-2027`, `nag-panchami-2027`. The 195 "stale" figure covers every page whose file changed since its crawl, including any edit to a shared file, so it is a count of changes, not of defects. The top pages are crawled 12-10 → 12-23 and changed 12-25/26: `7th-lord` (crawled 12-23, changed 12-26), `/hi/rashifal` (crawled 12-10, changed 12-26 — the 12-24 12-reading ship is not yet recrawled).

### 4.7 Wired exports (6b, 6c)

| Export | Finding (W) |
|---|---|
| `gsc-query-page.json` (#1432) | 2,196 rows, **24%** of impressions; the serving page is read per query in §4.4 |
| `gsc-page-daily.json` (#953) | used for the 12-11 and 12-24 days and the `/hi/rashifal` start; `watchlist` null |
| `ga4-page-locations.json` (#1237) | `by_day_complete` true. 467 of 5,999 events (7.8%) carry a query string: `q` 141, `city` 31, `email` 1, `token` 0. `city` (`/panchang?city=`) 31 events; scored from its deploy date for #1771 above |
| `ga4-journeys.json` (#1534) | splits `tool`, `event_type`, `mode` **unavailable** (customEvent dimensions unregistered, HTTP 400) → #1834 open |
| `ga4-cohorts.json` / `-prev.json` | §4.1 |
| `signins.json` (#1861) | §4.2 |
| `kundli-submissions.json` (#1409) | §4.2: ratio not computable |

---

## 5. What I could not determine, and the one measurement that settles each

| Gap | Measurement | Open issue |
|---|---|---|
| Cause of the 12-24 impression jump (4,662) | the next window (2026-12-25 → 2027-01-21) read from `gsc-page-daily.json` | none; **not filed**: one report old |
| Why `/hi/rashifal` first appeared on 12-11 | `gsc-query-page.json` with a date split, or Google's own cause | none; the 12-26 report also says "cause not determined"; the cause is outside our data, nothing to measure |
| Whether the CTR gap on `planets-in-7th`, `panch-mahapurush-yoga`, `sade-sati` is title or query mix | query-page coverage above 24% | #1922 for gochar only |
| Per-tool funnel (kundli vs matching vs numerology) | register `customEvent:tool`, `event_type`, `mode` in GA4 Admin | **#1834 open** |
| Server vs GA4 kundli ratio | a GA4 window whose first day is on or after the collector's `window.from` | #1068 (named above) |
| `/panchang` has 30 Organic sessions and no `/panchang` row in `gsc-all.json` (dated URLs carry impressions) | GSC page for `/panchang` not in an open issue; in the 12-25 report and here (30 Organic sessions, index `Discovered — currently not indexed`), not in 12-24 or 12-26 as far as I read: **two of three**, not filed |
| Ceiling of automated Direct | a bot-detected flag in GA4 | #2230 closed with floor/ceiling |

The same-gap-in-three-reports rule: I read the 12-24, 12-25 and 12-26 reports for gap wording only by search ("could not", "not determined", "cannot"), not in full. The gap that repeats in all three, per-tool funnel, is covered by open #1834. No issue filed.

---

## 6. Issues filed

None. Findings that need action are all already tracked: #1922 (gochar CTR), #2074 (impressions fall, comment added), #2228 (`/ask q=`), #1834 (GA4 custom dimensions), #1636 (2027 pages not indexed). The not-indexed pages with impressions (`venus-remedies` 44, `budha-mercury-in-vedic-astrology` 39) and the three core pages (`/muhurat`, `/dasha`, `/panchang`) are the candidates if a later report repeats them.

## 7. Comments posted and timers

- Comments: #2267 (pending), #2243 (pending), #2230 (MET), #2074 (measurement).
- Timers: `/tmp/analyst-timers.txt`, 26 lines, one per pending issue.
