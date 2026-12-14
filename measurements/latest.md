# Analyst report — 2026-12-13

**Windows.** W = 2026-11-13 → 2026-12-10 (28 d). P = 2026-10-16 → 2026-11-12 (the previous 28 d). The last 3 days are excluded for GA4/GSC lag, and no window includes today.
**Coverage.** GSC page dimension 100% of 40,988 impressions (page rows sum to 41,105; not truncated). GSC query dimension **15%** (partial; Google withholds the rest). GA4 landing × channel 100% of 1,087 sessions (not truncated). GA4 events 22 names, not truncated. Index status 225 of 225 sitemap URLs inspected, 0 errors.
**Read-only on code.** Written this run: **one new issue (#1861)** and `/tmp/analyst-timers.txt` (26 lines). **No issue comments were posted.** Every ship that is clean today was already scored, and every pending one already carries its single note. I read each thread first.

## 1. The 6–20 band against OBJECTIVE.md (W 2026-11-13 → 12-10, GSC page mode)

OBJECTIVE: *move the 6–20 band into the top 5 on the ten highest-impression queries.* Queries cannot be named (15% visible), so the proxy is the ten highest-impression **pages**. Their position is a page average, not any one query's.

| Measure | W | P | Read |
|---|---:|---:|---|
| Site impressions (page rows) | 41,105 | 25,880 | +58.8% |
| Site clicks | 551 | 341 | +61.6% |
| Site CTR | 1.34% | 1.32% | flat |
| Pages at position 6–20 (`--band`) | 82 pages, 28,210 impressions, 385 clicks (emitted coverage 69%) | n/a | impression-weighted CTR 1.36%; **median 1.15%** (30 pages with ≥100 impressions) |
| Top-10 pages by impressions at position ≤ 5.0 | **1 of 10** (gochar-2026, 4.1) | 0 of 10 | objective not met; one page crossed |

Weekly (weeks starting 11-13, 11-20, 11-27, 12-04): GSC impressions 7,190 → 9,581 → 11,215 → 13,002; clicks 96 → 136 → 146 → 173. Every week is up on the last.

### Band list, ranked by `band_opportunity` (top 12; W)

| # | Page | Impr | Clicks | CTR | Pos | Note |
|---|---|---:|---:|---:|---:|---|
| 1 | /learn/7th-lord-placement-marriage-guide/ | 3,945 | 59 | 1.50% | 6.8 | impressions ×2.8 vs P (1,420) |
| 2 | /learn/jupiter-in-10th-house-career/ | 3,577 | 46 | 1.29% | 6.7 | ×2.1 vs P (1,743) |
| 3 | /learn/planets-in-7th-house-marriage/ | 2,329 | 17 | **0.73%** | 6.7 | CTR below the band median; 31 sessions, 74% bounce, 12 s per session engaged (§4.2) |
| 4 | /learn/sade-sati/ | 2,189 | 18 | **0.82%** | **12.0** | position 6.6 → 12.0 (§3) |
| 5 | /learn/debilitated-sun-career/ | 2,093 | 16 | 0.76% | 6.3 | impressions −20% vs P (2,602); #835 pending |
| 6 | /learn/rahu-mahadasha-ketu-antardasha/ | 1,639 | 34 | 2.07% | 7.2 | impressions −57% vs P (3,839); #1791 open |
| 7 | /learn/panch-mahapurush-yoga/ | 1,204 | 11 | 0.91% | 8.0 | position 6.8 → 8.0 |
| 8 | /learn/saturn-in-10th-house-career/ | 1,108 | 24 | 2.17% | 6.7 | ×3.7 vs P (302) |
| 9 | /learn/rahu-in-vedic-astrology/ | 746 | 3 | **0.40%** | 8.4 | CTR outlier; position 6.3 → 8.4 |
| 10 | /learn/mangal-mars-in-vedic-astrology/ | 723 | 6 | 0.83% | 7.8 | |
| 11 | /muhurat/griha-pravesh | 1,109 | 35 | 3.16% | 6.7 | best CTR in the band; ×3.5 vs P (319) |
| 12 | /learn/mercury-remedies/ | 707 | 11 | 1.56% | 6.2 | |

Other band CTR outliers (≥300 impressions, CTR under 0.85%):

| Page | Impr | CTR | Pos |
|---|---:|---:|---:|
| /learn/kundali-matching-ashtakoot-guna-milan/ | 596 | 0.84% | 7.1 |
| /learn/shukra-venus-in-vedic-astrology/ | 484 | 0.83% | 6.2 |
| /learn/vimshottari-dasha-explained/ | 441 | 0.68% | 10.9 |
| /learn/guru-jupiter-in-vedic-astrology/ | 314 | **0.00%** (0 clicks) | 7.2 |

**Largest CTR outlier outside the band: `/learn/gochar-2026-planetary-transits/`.** It has 5,894 impressions (the most on the site) at position 4.1 and 27 clicks, **0.46% CTR**, against the band median of 1.15%.

## 2. Post-ship scores (issues closed in the last 45 days with `thesis:` and `metric:`)

Rule applied: score once, when today−31 days is on or after the deploy. **Today (2026-12-13) that means a deploy on or before 2026-11-12.** No new ship became clean today. **Nothing is posted.** Nearly all of the 301 closed issues that carry both fields are correctness or QA follow-ups with a deterministic metric and no GA4/GSC claim; the traffic-bearing ones are listed here.

### 2a. Already scored; verdict unchanged by this run's data (not re-posted)

| Issue | Metric | Verdict on the thread | This run (W) |
|---|---|---|---|
| #426 | /learn/sade-sati position within ±1 of 6.2; impressions not down >20% | **MISS** (2026-12-03) | position **12.0** (P 6.6), impressions 2,189 vs 2,041. Daily positions (`gsc-page-daily.json`): 7.3 over the first 14 days, **15.0 / 24.5 / 25.8 / 31.4 on 11-27 → 11-30**, then 8.1 over the rest of W excluding those 4 days and 9.0 over the last 10 days. The MISS stands on any cut, since 8.1 is outside 5.2–7.2 |
| #685 | sade-sati CTR ≥1.2% on ≥1,200 impr, position within ±1 of 6.4 | **INCONCLUSIVE** (2026-12-04) | CTR 0.82% (18/2,189), position 12.0, outside the ±1 band |
| #508 | /matching CTR ≥1.0% on ≥300 impr | **INCONCLUSIVE** (2026-12-04) | 115 impressions, 4 clicks, position 11.2: below the floor |
| #553 | panch-mahapurush pages/session ≥1.30 on ≥10 sessions | **HIT** (2026-12-01) | Organic Search 13 sessions, 2.15 pages/session |
| #570 | `cta_click` events by from/to | **HIT** (2026-12-04) | 31 events, 19 from/to pairs, `split_available: true` |
| #735 | `/admin*` landings 14 → 0 | **MET** | `admin_sessions` 0 on 28 of 28 days; 0 `/admin` landings in `ga4.json` |
| #528 | visitor `q=` in a GA4 landing | **MET** (2026-12-10) | 0 landings carry `q=` (only `/ask?c=general` ×7 and `/ask?c=career` ×2, a category param) |
| #1277, #1641, #1115, #1205, #1217, #782, #1408, #1409 | analytics presence tests | MET | files present |
| #843, #1178 | not scoreable from GA4/GSC | recorded | |

**Misses, as plainly as the hits:** #426 is a MISS, #685 and #508 are inconclusive because the position moved out of the tested band, and every title or description ship scored so far moved nothing measurable (#311 MISS, #426 MISS, #685 and #508 INCONCLUSIVE). A fifth would be the same bet.

### 2b. Pending — one note each is on the thread; nothing posted; a timer line per issue is in `/tmp/analyst-timers.txt`

Early reads are **not scores**. W starts before most of these deploys.

| Issue | Due (deploy + 31 d) | Early read from this run's data |
|---|---|---|
| #835 debilitated-sun-career | 2026-12-14 | 16 query rows matching sun + debilitat + sign/where/libra: 386 impressions, **2 clicks**, weighted position 6.5 (P: 601 impressions, 0 clicks). Bar: ≥6 clicks on ≥300 impressions with position within ±1.5 of 7.5. Impressions are falling (head query "sun debilitated in which sign" 162 vs 253) |
| #1066, #1093 privacy `city=` / `email=` | 2026-12-16 | `ga4-page-locations.json`: `email=` **0**, `token=` 0; `city=` **23** (22 on /panchang, 1 on /muhurat) of 5,508 events. W holds only 2 pre-deploy days (deploys 11-15), so `city=` at 22 is **not** explained by the deploy date. If the first clean window still shows `city=` on /panchang, the #1066 fix is incomplete. Not a verdict yet |
| #1075 rahu-ketu effects/remedies | 2026-12-17 | page 34 clicks at 7.2 (P: 60 at 6.5); the 7 effects/remedies query rows: 97 impressions, 4 clicks, position 8.0 (P: 119, 2, 8.0). Bar: position ≤7.0 and ≥5 clicks. Not reached; impressions −57% |
| #1073 jupiter-in-10th | 2026-12-17 | page 3,577 impressions, 46 clicks, 6.7 (P: 1,743, 16, 6.9). My regex (90 jupiter/guru + 10th rows): 1,041 impressions, 4 clicks, weighted position 8.1 (P: 365, 1, 9.1). Page-level bar met, query-level position bar (≤7.5) not yet |
| #1074 dated /panchang titles | 2026-12-17 | 38 dated /panchang pages: 482 impressions, 2 clicks (0.41%). The largest is 2026-12-02 with 153. Bar: ≥4.0% on ≥150 impressions across dated URLs combined; the floor is reached, the CTR is nowhere near it |
| #1072 mahadasha-for-career | 2026-12-18 | "which mahadasha is best for career" 72 impressions at 8.3 (P: 27 at 9.2), 0 clicks; the serving page is not the one changed (mapping fact on the thread, 12-09) |
| #1071 gochar-2027 / guard | guard 2026-12-18; main 2027-02-28 | guard page gochar-2026 at position 4.1 (bar ≤7.2): leading. gochar-2027 index status is now **"Submitted and indexed", last crawl 2026-12-13**, 0 GSC impressions; GA4 shows 12 sessions landing there (10 Direct with 0 engaged, 2 AI Assistant) |
| #1068 kundli ratio | 2026-12-18 | **not computable** (§4.4) |
| #1226, #1229, #1217 | 2026-12-19 | `tool_submitted` 196; `share` 15, `language_switched` 3, **`login` absent** (filed as #1861); `matching_completed` 7, `numerology_completed` 6, `muhurat_searched` 44, `dosha_check_completed` 5 (all four since 2026-11-18, partial history) |
| #1065 index-status | 2026-12-20 | the file exists; 225 of 225 inspected (§4.7). Metric (≥5 of 14 zero-impression URLs gain impressions) is not read from this run |
| #1336, #1325, #1322 muhurat | 2026-12-22 | /muhurat/griha-pravesh: 1,109 impressions, 35 clicks, **3.16% CTR**, position 6.7 (P: 319, 18, 6.1); GA4 50 sessions, bounce 28% (organic 44 sessions, 25%). The #1325 bar (position ≤5.0 and CTR ≥5.9%) is **not reached so far**; impressions ×3.5 |
| #1411, #1416 `tool_error` | 2026-12-24 | `tool_error` 1 event in W, with no per-tool split (custom dimensions unregistered; #1834) |
| #1070 funnels | 2026-12-25 | `tool` / `event_type` / `mode` splits `unregistered` (#1834 open) |
| #1017 muhurat finder | 2026-12-26 | same /muhurat/griha-pravesh read as above; /muhurat/vidyarambh 206 impressions, 8 clicks, 3.88%, position 5.3 (P: 126, position 6.8) |
| #1600 gochar-2026 title | 2026-12-30 | see the early read below |
| #1606 gochar-2027 crawl | 2026-12-30 | first clause ("Submitted and indexed" with a `lastCrawlTime`) **is met on the 2026-12-13 capture**; the second (impressions > 0 in the following window) is not. This is a change from "Discovered - currently not indexed" in the previous capture. Not posted |
| #1771 /ask `q=` leak | 2027-01-09 | `q=` on **136 events, all /ask** in W; only 2 post-deploy days (12-09) are in W, so this says nothing about the fix |
| #1639 makar-sankranti, #1690 four stalled pages | 2027-01-31 | makar-sankranti-2027 is "Discovered - currently not indexed" (was unknown to Google earlier); the four stalled pages are not re-scored until January |
| #1571 | 2027-02-28 | n/a |

**#1600 early read, not a score.** From `gsc-page-daily.json`, split at the 2026-11-29 deploy of PR #1602, with 11-29 itself excluded:

| segment | days | impressions | clicks | CTR | impressions-weighted position |
|---|---:|---:|---:|---:|---:|
| before, 2026-11-13 → 11-28 | 16 | 3,010 | 18 | 0.60% | 4.20 |
| after, 2026-11-30 → 12-10 | 11 | 2,769 | 9 | **0.33%** | 3.87 |

The bar is ≥1.5% on ≥1,000 impressions at position within ±1.5 of 4.7. Both segments are far below it, and the direction is down, on 9 clicks. This is the fourth band or title ship in a row where CTR did not move. The note stays pending and the verdict comes at 2026-12-30. Confound: impressions rose from 1,627 in P to 5,894 in W, so the query mix changed and page CTR is diluted whatever the title says.

## 3. Decay and CTR outliers (W vs P, GSC page mode, pages with ≥100 impressions in both windows)

| Page | Position P → W | Impressions P → W | Finding |
|---|---|---|---|
| /learn/sade-sati/ | 6.6 → **12.0** | 2,041 → 2,189 | largest position loss on a page above 1,000 impressions. **Partly an excursion**: 11-27 → 11-30 daily positions 15.0–31.4, back to 8–10 since; the first 14 days of W were 7.3 and the last 10 days 9.0, so it has not recovered. `index-status`: changed 2026-12-11, last crawled 2026-12-10, so the #1809 H2 is not yet in the index |
| /learn/rahu-mahadasha-ketu-antardasha/ | 6.5 → 7.2 | 3,839 → 1,639 | impressions −57%, clicks 60 → 34; head query 404 → 128 impressions. #1791 is open |
| /learn/rahu-in-vedic-astrology/ | 6.3 → 8.4 | 100 → 746 | position fell as impressions rose ×7.5; CTR 0.40% |
| /numerology | 6.0 → 8.1 | 137 → 316 | |
| /learn/vimshottari-dasha-explained/ | 7.2 → 10.9 | 328 → 441 | |
| /learn/kaal-sarp-dosh/ | 5.5 → 7.9 | 141 → 199 | |
| /matching | 7.8 → 11.2 | 106 → 115 | |
| /learn/ (hub) | 10.0 → 12.2 | 140 → 161 | |
| /learn/debilitated-sun-career/ | 6.6 → 6.3 | 2,602 → 2,093 | position steady, impressions −20% |

Pages that lost all impressions (P → W): pushya-nakshatra 149 → 0, ashwini-nakshatra 98 → 0, rohini-nakshatra 47 → 0, vivah-muhurat-2027 44 → 0, jupiter-remedies 44 → 1, dhana-yoga 39 → 0, swati-nakshatra 35 → 7. Ashwini, rohini, vivah-muhurat-2027 and dhana-yoga are "Crawled - currently not indexed" (§4.7). diwali-muhurat-2026 (74 → 4) is past its date, which is seasonal.

## 4. The owner's levers

### 4.1 Growth (GA4 W vs P, `ga4-trend.json`)

| | W | P | Δ |
|---|---:|---:|---:|
| Sessions | 1,087 | 723 | **+50.3%** |
| Active users | 902 | 599 | +50.6% |
| New users | 905 | 588 | +53.9% |
| Engaged sessions | 437 | 305 | +43.3% |
| Engagement rate | 40.2% | 42.2% | −2.0 pp |
| Engagement seconds per session | 100 | 101 | flat |

| Channel (W vs P) | Sessions | Engaged sessions | Engaged rate |
|---|---:|---:|---:|
| Organic Search | 699 vs 413 (**+69.2%**) | 387 vs 227 | 55.4% vs 55.0% |
| Direct | 381 vs 294 (+29.6%) | 48 vs 70 | **12.6% vs 23.8%** |
| AI Assistant | 6 vs 11 (−45.5%) | 2 vs 7 | 33.3% vs 63.6% |
| Unassigned | 2 vs 5 | 0 vs 1 | |

Organic Search accounts for 286 of the 364 added sessions (79%) at an unchanged engaged rate. It is the real growth. GA4 weekly sessions (weeks starting 11-13, 11-20, 11-27, 12-04): 211 → 228 → 274 → 377. The last week is the largest, up 38% on the week before.

**Returning users (user-days, both windows status ok, both ≥50 user-days):** W 96 of 997 active user-days, **9.6%**; P 90 of 679, **13.3%**; `share_delta_pp` −3.7. The returning share is **down 3.7 pp** because new traffic grew faster than returning (count 90 → 96). The daily file reads 10.1% on a different base (user-days with newVsReturning set), so the trend file is the one quoted for the comparison.

**Admin leak.** `admin_sessions` is 0 on 28 of 28 days (`admin_status: ok`). Nothing to file.

**Discover.** `gsc-discover.json` has 0 clicks and 0 impressions on all 28 days. The anomaly text's "google / organic with flat Search Console clicks usually means Google Discover" does **not** apply here; these days are ordinary organic.

**Spikes and watch days** (`ga4-anomalies.json`): `spikes` is empty. `watch` has 7 days (the file omits 1 more). Median active users is 32.

| Date | Active users | Source named | Automated share | GSC clicks that day | Verdict |
|---|---:|---|---|---:|---|
| 2026-12-05 | 62 | google / organic, jupiter-in-10th (5 sessions) | 15 of 45 sessions zero-engagement: Chrome desktop Singapore 8, Indonesia 3, Vietnam 2 | 29 | mixed; part automated |
| 2026-12-08 | 60 | (direct) on planets-in-7th-house-marriage (5 sessions) | 20 of 55: Singapore 8, US 7, China 3 | 31 | mixed; part automated |
| 2026-12-06 | 52 | google / organic, saturn-in-10th | none flagged (engaged 37%, 93.6 s) | 27 | real readers |
| 2026-11-15 | 51 | google / organic, rahu-ketu page (6 sessions) | none flagged (engaged 30%, 52.9 s) | 14 | real readers |
| 2026-11-28 | 48 | (direct) /matching | 20 of 41: **Singapore 17** | 16 | **mostly automated** |
| 2026-12-02 | 43 | google / organic, 7th-lord | 16 of 41: Singapore 6, China 3 | 29 | mixed |
| 2026-12-09 | 43 | google / organic, career-during-sade-sati | none flagged (engaged 38%, 50.9 s) | 19 | real readers |

**Automated Direct traffic is reported as such, not as growth.** `ga4-cohorts.json` (W only): the file's own headline is **127 of 381 Direct sessions (33%)** in 2 cohorts of ≥20 sessions with 0% engagement (Chrome desktop Singapore, 101 sessions; Android Webview mobile China, 26). Looser, my own reading of the top-50 rows: Direct cohorts with ≥10 sessions and ≤3 engaged also include Chrome desktop US (50, 3 engaged), Chrome desktop China 17, Chrome mobile China 15, (not set) 17, Netherlands 11 (2 engaged) and Brazil 10, which brings Direct to roughly 247 of 381 sessions with almost no engagement. That reading is not the file's flag and GA4 cannot prove automation. Organic Search has 0 flagged cohorts. **Direct's fall from 23.8% to 12.6% engaged is the automated share growing; it is not a change in readers.**

### 4.2 Where time is spent (`verify-first.json`, `ga4.json`, W)

| Page (landing sessions) | Engaged / rate | Avg engagement per session | GSC impr / pos | Read |
|---|---|---:|---|---|
| /muhurat/griha-pravesh (50) | 36 / 72% | 68 s | 1,109 / 6.7 | best page; 1.9 pages/session; 28% bounce |
| / (67) | 40 / 60% | **223 s** | 275 / 5.9 | 4.46 pages/session |
| /learn/7th-lord-placement-marriage-guide (70) | 26 / 37% | 81 s | 3,945 / 6.8 | most sessions, low engagement |
| /learn/jupiter-in-10th-house-career (54) | 25 / 46% | 64 s | 3,577 / 6.7 | |
| /learn/rahu-mahadasha-ketu-antardasha (51) | 25 / 49% | 127 s | 1,640 / 7.2 | |
| /learn/career-during-sade-sati (42) | 23 / 55% | **246 s** | 1,604 / 5.3 | longest-read article, 2.31 pages/session |
| /learn/10th-lord-in-6th-house-career (32) | 20 / 62% | 133 s | 774 / 6.9 | |
| /learn/gochar-2026-planetary-transits (46) | 12 / **26%** | **25 s** | 5,894 / 4.1 | top impressions, worst engagement; 74% bounce |
| /learn/planets-in-7th-house-marriage (31) | 8 / 26% | **12 s** | 2,329 / 6.7 | 74% bounce, 1.03 pages/session |

Learn articles as a whole: 805 of 1,087 sessions landed on `/learn/*` (74%) at 1.51 pages/session (Organic Search only: 515 sessions, 1.78). The home page lands at 4.46. #518's secondary bar (≥2.0 on `/learn/*`) is **not met** on either cut.

Short-stay landings: GA4's `scroll` event fires at 90% depth only, and `ga4-journeys.json` carries it. Sessions reaching it, of landing sessions: gochar-2026 2 of 46, planets-in-7th 2 of 31, jupiter-in-10th 4 of 54, 7th-lord 10 of 70, rahu-ketu 16 of 51. A low 90% rate cannot separate "broken page" from "bad-intent query" on a long article; it only says almost nobody reads gochar-2026 and planets-in-7th to the end. The first-screen measurement is still missing (#1638 is open as a partial slice).

### 4.3 Errors

| Source | Count (window) | Tracked by |
|---|---|---|
| `llm-usage.json` (7 d, 2026-12-07 → 12-13) | 111 LLM calls, 72 cache hits (64%), **0 fallbacks**, 0 HTTP 5xx | n/a |
| Tokens (7 d) | 255,791 in / 26,097 out; peak measured day 72,291 (2026-12-10) | within the CLAUDE.md budget |
| 5xx record | 6 of 7 days recorded | gap: 1 day has no data |
| `ga4-events` `tool_error` | 1 event in W | none; one event is not a defect |
| `verify-production.yml`, last 30 runs | 25 success, 3 cancelled, **2 failure** (2026-12-10 02:54Z, 2026-12-11 20:23Z) | not tracked; the same two failures as the last report, so no new ones |

By route (7 d): natal 54 calls (78% hit, 6,619 tokens per measured call), rashifal 28 (100% hit, 4,246), ask 22 (0% hit, 1,989), today 4, matching 1, dasha_deep_dive 1, monthly 1. `ask` is uncached by nature (personal). No route has errors or fallbacks.

### 4.4 Funnel (`ga4-events.json`, `kundli-submissions.json`)

| Event (W) | Count |
|---|---:|
| page_view / sessions | 1,941 / 1,093 (events file) |
| tool_submitted | 196 (25 sessions from `/`, 21 from /muhurat/griha-pravesh, 5 from /learn/career-during-sade-sati) |
| ask_answered | 111 |
| kundli_generated | 56 |
| muhurat_searched | 44 (began 2026-11-18, partial history) |
| cta_click | 31 (19 distinct from/to pairs, mostly /learn → `/` or a tool) |
| form_start | 19 |
| share | 15 |
| matching_completed / numerology_completed / dosha_check_completed | 7 / 6 / 5 |
| subscribe_completed | **0** |
| login | **absent** (#1861 filed) |

`kundli_generated` per 1,087 sessions is 5.2%. **Kundli ratio (#1068): not computable.** The collector's `non_probe_dates` run 2026-11-24 → 12-12, and the GA4 events window starts 2026-11-13, so the window does not fit. I take no ratio and promise no date. `totals.fresh_generations` is 57 over the collector's own window 2026-11-16 → 12-13 and is not divided by GA4.

### 4.5 Search demand (GSC query dimension, **15% coverage, partial**; serving pages from `gsc-query-page.json` and the page-level data above)

| Query | Impr W (P) | Pos | Serving page |
|---|---:|---:|---|
| jupiter in 10th house | 303 (96) | 8.1 | /learn/jupiter-in-10th-house-career/ (siblings "guru in 10th house" 115, "jupiter 10th house" 68) |
| sun debilitated in which sign | 162 (253) | 6.6 | /learn/debilitated-sun-career/ (falling; "sun is debilitated in which sign" 73 vs 116, position 5.2) |
| rahu mahadasha ketu antardasha | 128 (404) | 7.0 | /learn/rahu-mahadasha-ketu-antardasha/ |
| which mahadasha is best for career | 72 (27) | 8.3 | /learn/rahu-mahadasha-career-problems/ (not the page #1072 changed) |
| 7th house lord saturn in 12th house spouse | 57 (0) | 8.4 | /learn/7th-lord-placement-marriage-guide/ |
| aries sade sati start and end date | 52 (0) | 10.2 | /learn/sade-sati/ |
| sun mahadasha | 47 (8) | 11.0 | /learn/sun-mahadasha/ |
| bhagya chart | 54 (21) | 5.6 | home (4 clicks; the only brand-adjacent query) |
| rashifal | 55 (0) | **41.0** | /rashifal (and /hi/rashifal at 42.8, 180 impressions) |

Every query with demand has an existing page, except as noted below. **No page is proposed.** The one query that is a position problem rather than a content problem is "rashifal" (55 impressions at 41.0, plus "rashi bhavishya" 30 at 49.8); `/rashifal` itself is at 7.4 on 142 impressions. Which page is serving the 41.0 query was not checked. Product-manager decides.

### 4.6 Content opportunities (time-bound; dates from `festival_registry.py` only)

| Event | Date in registry | Existing page | Index status (2026-12-13 capture) |
|---|---|---|---|
| Vivah Panchami | 2026-12-14 | none in `templates/learn/` | n/a, tomorrow |
| Gita Jayanti | 2026-12-20 | none in `templates/learn/` | n/a |
| Dattatreya Jayanti | 2026-12-23 | none in `templates/learn/` | n/a |
| Makar Sankranti / Pongal | 2027-01-15 | `/learn/makar-sankranti-2027/` | Discovered, not indexed; 2 GA4 sessions in W |
| Vasant Panchami | 2027-02-11 | `/learn/vasant-panchami-2027/` | Submitted and indexed (crawled 2026-12-12), 0 impressions |
| Maha Shivratri | 2027-03-06 | `/learn/maha-shivratri-2027/` | Discovered, not indexed |
| Holi | 2027-03-22 | `/learn/holi-2027/` | URL is unknown to Google |
| Ugadi / Gudi Padwa | 2027-04-07 | `/learn/ugadi-gudi-padwa-2027/` | Submitted and indexed (crawled 2026-12-12) |
| Ram Navami / Hanuman Jayanti / Akshaya Tritiya | 2027-04-15 / 04-20 / 05-09 | pages exist | Discovered, not indexed (all three) |
| Vat Savitri | 2027-06-04 | `/learn/vat-savitri-2027/` | Discovered, not indexed |
| Ganga Dussehra / Devshayani Ekadashi | 2027-06-13 / 2027-07-14 | pages exist | URL is unknown to Google (both) |
| gochar-2026 | year ends 2026-12-31 (the site's #1 page by impressions, 5,894) | `/learn/gochar-2027-planetary-transits/` exists | **Submitted and indexed**, crawled 2026-12-13, 0 impressions |

The three December festivals have no /learn page; whether one is worth building is for product-manager. The 6–8 week window ends about 2027-02-07; Sankranti is the one dated page inside it that Google has not indexed. The /muhurat landings (`/muhurat/griha-pravesh` 1,109 impressions, vidyarambh 206, vivah 33) carry the live time-bound demand.

### 4.7 Index status (`measurements/index-status.json`, generated 2026-12-13, 225 sitemap URLs)

| | Count |
|---|---:|
| Inspected | 225 |
| Indexed | 183 |
| **Not indexed** | **42** (22 "Crawled - currently not indexed", 12 "Discovered", 8 "unknown to Google") |
| Stale ("changed after Google's last crawl") | **112** (54 with impressions) |
| Canonical mismatch / blocked / errors | 0 / 0 / 0 |

Highest-value stale pages (impressions in W, changed → last crawled): planets-in-7th-house-marriage 2,329 (12-01 → 11-25), sade-sati 2,189 (12-11 → 12-10), saturn-in-10th-house-career 1,108 (11-27 → 11-04), rahu-in-vedic-astrology 746 (11-14 → 11-11), vimshottari-dasha-explained 441 (11-17 → 10-24). Not indexed with value lost: ashwini-nakshatra (98 → 0), rohini-nakshatra (47 → 0), vivah-muhurat-2027 (44 → 0; last crawled 2026-10-01, changed 2026-12-13), dhana-yoga (39 → 0), santan-prapti (21 → 0), all "Crawled - currently not indexed". #1636 is open on the two muhurat pages.

### 4.8 The five newer exports (#1432, #953, #1237, #1534, #1364)

| Export | Present | Read |
|---|---|---|
| `gsc-query-page.json` | yes | used in §4.5; partial, 15% of impressions |
| `gsc-page-daily.json` | yes (121 pages, 100% coverage) | used for #1600 and #426 above, split at each deploy date |
| `ga4-page-locations.json` | yes | 445 of 5,508 events (8.1%) carry a query string. `q=` 136 (all /ask), `city=` 23, `email=` 0, `token=` 0. W starts before the #1773 deploy (12-09) and holds only 2 days after the #1066/#1093 deploys' start (11-15), so these zeros are not yet evidence of a fix |
| `ga4-journeys.json` | yes | `tool`, `event_type`, `mode` splits unavailable (unregistered; #1834); the `scroll` event is now in the totals (233) |
| `ga4-cohorts.json` | yes | §4.1; W only, so Direct net of automation cannot yet be compared with P |

## 5. Confounds, stated before any delta

| Confound | What I checked |
|---|---|
| Concurrent ships | `git log origin/main` over 2026-11-13 → 12-10: 521 commits, 296 of them not measurement or report commits (clone is not shallow). Content ships in W: gochar-2026 title (#1602, 11-29), seven 2027 festival pages (12-01 → 12-10), 7th-lord and planets-in-7th lead rewrites (#1643, 12-01), plain-word titles for Mangal, Shukra and Rahu (#1647, 12-01), four stalled-page links (#1693, 12-04), in-body /muhurat and /dasha links (#1716, 12-05), sade-sati H2 (#1809, 12-11, after W). Several landed inside W, so **no site-level delta is attributed to any one of them** |
| Seasonality | December: festival and muhurat queries (griha-pravesh ×3.5 impressions) and gochar-2026 (×3.6) are calendar-driven. The seasonal share of growth is **not determined** (no year-earlier window exists) |
| Page reachable | `verify-production` 25 of 30 success; the 2 failures are the same ones as the last report. 0 HTTP 5xx and 0 LLM fallbacks in the 7 days to 2026-12-13. No evidence of a broken page in W |
| Bot traffic | 33% of Direct is flagged automated by the file's own test, and up to about 65% on my looser reading (§4.1). Organic Search has 0 flagged cohorts. Automated sessions are in the +50.3% total, so the organic channel is the growth figure to quote |
| Sample | most pages have under 50 sessions in W. A page-level engagement figure under about 30 sessions is not a conclusion; the CTR checks on #1074 (dated panchang) and #508 (/matching) sit under their own floors |

## 6. What the numbers say

1. **Growth is real and it is organic.** Organic Search sessions +69.2% at an unchanged engaged rate (55.4% vs 55.0%), impressions +58.8%, clicks +61.6%. All four weeks of W rose on the one before.
2. **The objective is moving by one page.** One of the ten highest-impression pages is at ≤5.0 (gochar-2026, 4.1). Everything else in the band is at 6–8 or worse, and sade-sati has fallen out of it to 12.0 (partly a 4-day excursion, but 9.0 over the last 10 days, not the 6.6 it held).
3. **Titles and descriptions have not moved CTR in any scored ship** (#311, #426, #685, #508). The early read on #1600 is the same direction (0.60% → 0.33%). Do not file a fifth.
4. **The best lever visible is engagement on pages that already rank:** gochar-2026 (25 s per session), planets-in-7th (12 s), 7th-lord (81 s) and jupiter-in-10th (64 s) bring 15,745 of the 41,105 impressions between them and lose most readers.
5. **Returning share fell 3.7 pp** (13.3% → 9.6%) while the returning count was flat (90 → 96), so the new-visitor base is not coming back. Sign-in cannot be measured (#1861).
6. **The loss in Direct's engaged rate (23.8% → 12.6%) is the automated share, not a change in readers.**

## 7. What I could not determine

| Item | The one measurement that settles it |
|---|---|
| Which single band query reached the top 5 | not available: 85% of impressions are hidden by Google |
| Whether Direct growth net of automation is positive | a P-window `ga4-cohorts.json` (#1364 open) |
| Broken page vs bad-intent query for the short-stay pages | first-screen visibility per page (#1638 open, partial) |
| Per-tool funnel | register `tool`, `event_type`, `mode` as GA4 custom dimensions (owner step; #1834 open) |
| Seasonal vs structural growth | a year-earlier window; none exists |
| `login` unused or broken | a server-side sign-in count beside the GA4 event (**#1861 filed this run**) |
| `kundli_generated` vs server fresh generations | a GA4 events window that starts on or after 2026-11-24 |
| Whether the `city=` events in W are pre-deploy residue or an incomplete #1066 fix | the first window that starts on or after 2026-11-15 (the due date 2026-12-16) |
| Which page serves "rashifal" at position 41.0 | `gsc-query-page.json` row for that query (not read this run) |
| Cause of the 2 `verify-production` failures | the run logs (cause class last read: deploy lag; not re-read) |
| Whether #1809 moved sade-sati | #1748's own window, readable 2027-01-11 |

**Issues filed this run: 1 — #1861** (`login` event absent from GA4 and no server-side sign-in count; the gap was in the 2026-12-10, 12-11 and 12-12 reports with no open issue). Measurement gaps already covered by open issues: #1834 (per-tool), #1638 (first-screen), #1364 (Direct automation).
**Comments posted: 0.** **Timers:** `/tmp/analyst-timers.txt` holds 26 lines, one per issue still pending (#1400 is already scored and is dropped).
