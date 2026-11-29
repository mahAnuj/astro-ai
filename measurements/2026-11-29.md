# Analyst report — 2026-11-29

**Windows used everywhere unless a row says otherwise.** W = 2026-10-30 → 2026-11-26 (28 days, ends 3 days back). P = 2026-10-02 → 2026-10-29. GSC and GA4 both cover 100% of their property's rows in W (GSC 33,135 impressions; GA4 860 sessions). Query-mode GSC covers only **14%** of W impressions (1,105 query keys), so nothing below says anything about the whole query set. `llm-usage.json` is a separate 7-day window ending 2026-11-29 (5xx recorded for 3 of those 7 days). `kundli-submissions.json` is 2026-11-02 → 2026-11-29 (today partial).

**Filed this run:** #1600 (gochar-2026 CTR). **Posted on issues this run:** nothing — every scoreable-later issue already carries its one "pending" note and #1068 already carries its one "ratio not computable" note. **Timers:** 21 lines written to `/tmp/analyst-timers.txt`.

---

## 1. The 6–20 position band against OBJECTIVE.md

Objective (OBJECTIVE.md): *move the 6–20 band into the top 5 on the ten highest-impression queries.*

| measure | W (2026-10-30 → 2026-11-26) | source |
|---|---|---|
| pages with average position 6–20 | 99 pages, 24,145 impressions (73% of the 33,229 page-row impressions), 335 clicks, aggregate CTR **1.39%** | `gsc-band.json` (`emitted_*`; whole-fetch coverage 100%, `truncated: false`) |
| the objective's proxy: top-10 pages by impressions at position ≤ 5.0 | **1 of 10** (gochar-2026 at 4.7). Same as the 2026-11-28 report | `gsc-trend-page.json` |
| the objective itself (ten highest-impression **queries**) | **not determinable** — 86% of W impressions are withheld from the query export | `gsc-trend-query.json`, coverage 14% |

Band pages ranked by `band_opportunity` (page mode: position is the page's average across its queries, not any one query's):

| # | page | impressions | clicks | CTR | position | opportunity |
|---:|---|---:|---:|---:|---:|---:|
| 1 | /learn/debilitated-sun-career/ | 2,601 | 17 | 0.65% | 6.4 | 139.1 |
| 2 | /learn/rahu-mahadasha-ketu-antardasha/ | 2,897 | 51 | 1.76% | 6.6 | 122.8 |
| 3 | /learn/jupiter-in-10th-house-career/ | 2,528 | 29 | 1.15% | 6.9 | 122.7 |
| 4 | /learn/sade-sati/ | 1,954 | 17 | 0.87% | 7.0 | 100.2 |
| 5 | /learn/7th-lord-placement-marriage-guide/ | 2,056 | 27 | 1.31% | 6.9 | 96.4 |
| 6 | /learn/planets-in-7th-house-marriage/ | 1,868 | 18 | 0.96% | 6.5 | 94.1 |
| 7 | /learn/panch-mahapurush-yoga/ | 1,184 | 17 | 1.44% | 7.3 | 54.0 |
| 8 | /learn/mangal-mars-in-vedic-astrology/ | 668 | 3 | 0.45% | 7.6 | 37.1 |
| 9 | /learn/saturn-in-10th-house-career/ | 642 | 10 | 1.56% | 7.2 | 28.5 |
| 10 | /learn/sun-in-10th-house-career/ | 559 | 8 | 1.43% | 6.1 | 25.5 |

The band's median CTR is 0 (many zero-click rows), so I compare against the aggregate 1.39% instead.

**CTR outliers (band pages ≥ 240 impressions, W):**

| finding | evidence | comparison |
|---|---|---|
| debilitated-sun-career 0.65% on 2,601 | 17 clicks at 6.4 | aggregate band 1.39% → ~36 clicks at the band rate. Largest absolute gap on the band list |
| sade-sati 0.87% on 1,954; planets-in-7th 0.96% on 1,868 | 17 and 18 clicks | the same comparison: ~27 and ~26 at band rate |
| mangal-mars 0.45% on 668; shukra-venus 0.68% on 438; vimshottari 0.69% on 437; manglik-dosh 0.82% on 490; rahu-in-vedic 0.30% on 328; guru-jupiter 0% on 247 | 3, 3, 3, 4, 1, 0 clicks | below the band rate; clicks are single digits, so the rates are indicative, not measured |
| **gochar-2026 0.81% on 3,953 at 4.7 (outside the band, top page)** | 32 clicks | `chronic-health-issues-kundli` 2.97% at 4.5, `career-during-sade-sati` 2.01% at 5.3. **Filed as #1600** |
| winners | griha-pravesh 3.76% (744, 6.4), 10th-lord-in-6th 3.39% (768, 7.2), numerology 4.44% (225, 6.1) | not outliers to fix |

**Visible query head (14% coverage; W vs P):** "rahu mahadasha ketu antardasha" 296 impr (P 315), position 6.4 (P 8.7), 10 clicks. "sun debilitated in which sign" 285 (P 101), 7.2 (P 7.6), 1 click. "jupiter in 10th house" 178 (P 25), 9.9 (P 11), 0 clicks. "yes" 129 (no page; one-word, not a theme).

**Decay (page mode, W vs P; each needs the confound beside it):**

| page | impressions P → W | position P → W | clicks P → W | confound |
|---|---|---|---|---|
| /matching | 348 → 110 | 4.4 → 10.6 | 1 → 3 | #508 shortened its title on 2026-11-03 (inside W; carried from the 11-28 report, not re-read). Index capture: indexed, crawled 2026-11-22, **changed 2026-11-27, after that crawl**. Onset cannot be dated without the per-day export (#1076, #953, both open) |
| /festivals | 252 → 230 | 28.8 → 41.1 | 0 → 0 | below the band; never ranked |
| pushya-nakshatra, jupiter-remedies, vivah-muhurat-2027, rohini-nakshatra, santan-prapti, chandra-moon | 168 → 23, 77 → 4, 55 → 12, 54 → 17, 41 → 4, 36 → 5 | n/a | 0 clicks in W | **all six are "Crawled - currently not indexed"** in `index-status.json`. Linking the loss to de-indexing is plausible; **not shown**, because the file is one capture, not a before/after |
| ketu-in-vedic-astrology, financial-struggles | 28 → 0, 27 → 0 | gone | | `is_gone: true` |

---

## 2. Scores — issues closed in the last 45 days with a `thesis:` and a `metric:`

Clean window rule: the window's start (today − 31 days) is **2026-10-29**; a window is clean only for a deploy on or before that date. `git log origin/main --since=2026-10-28 --until=2026-10-30` shows PRs #549, #556, #572, #579, #587 merging on 10-28 and 10-29. None is among the issues below that carried a measurable traffic thesis.

| issue | state | verdict | basis | action |
|---|---|---|---|---|
| #311 | closed | **MISS** (posted 2026-11-13) | four pages CTR 0.937% against ≥ 1.5% | none |
| #276 | closed | **bar met, not attributable to the CTA** (posted 2026-11-14) | 1.42 pages/session vs ≥ 1.20 on 55 organic sessions; page also gained from search | none |
| #329 | closed | **unscoreable at this traffic: 3 vs 10** (posted 2026-11-14) | organic sessions on `/learn/manglik-dosh/` | none |
| #515 | closed | unscoreable at this traffic (posted 2026-11-09) | 1 organic session on `/rashifal*` | none |
| #508 | closed | **thesis already contradicted on position** (pending note only) | `/matching` position 4.4 → 10.6, its own guard (±1.5 of 4.3) is already outside. Cause not determined (see §1) | timer 2026-12-04 |
| #835 | closed | pending. Deployed 2026-11-13 (`git log --grep '#835'`: "debilitated-sun-career: answer-first lede…" 2026-11-13) | **No response visible, and none possible yet**: CTR is 0.65% on 2,601 in W, which still contains pre-edit days. Google **re-crawled the page on 2026-11-28 14:36Z**, after its 2026-11-22 edit, so the first post-crawl data is outside W (ends 11-26) | timer 2026-12-14 |
| #685 | closed | pending | sade-sati CTR 0.87% on 1,954 in W, the second-largest band CTR gap. Index: `sade-sati` was crawled 2026-11-20, **changed 2026-11-26** — flagged stale | timer 2026-12-04 |
| 18 others | closed | pending, one note each already posted | #553, #426, #518, #528, #735, #1073, #1075, #1074, #1072, #1071, #1175, #1068, #1325, #1322, #1336, #1416, #1411, #1070 | timers below |

**Misses, stated plainly.** #311 missed its bar. #329 never reached a sample. #276's bar was met but the lift is not attributable to its CTA. #508's thesis (position held near 4.3) is contradicted on the numbers. **The two largest CTR gaps on the site (debilitated-sun 0.65%, sade-sati 0.87%) show no response from #835 and #685, and cannot yet:** their windows are not clean. I am not calling either a miss.

**Timers written** (`/tmp/analyst-timers.txt`, 21 lines; dates carried from the 2026-11-28 report; I re-derived only #835: merge 2026-11-13 → due 2026-12-14. #553 gave no match for `git log --grep '#553'`, so its 2026-12-01 date is **not re-verified**):

| issue | due | issue | due | issue | due |
|---|---|---|---|---|---|
| #553 | 12-01 | #735 | 12-12 | #1075, #1074 | 12-17 |
| #426 | 12-03 | #835 | 12-14 | #1072, #1071, #1175, #1068 | 12-18 |
| #685, #508 | 12-04 | #1073 | 12-17 | #1325, #1322, #1336 | 12-22 |
| #518 | 12-07 | | | #1416, #1411 | 12-24 |
| #528 | 12-10 | | | #1070 | 12-25 |

Caveats: #1071's own metric (≥ 300 impressions for `gochar-2027` in a window ending 2027-02-25) is not readable until about 2027-02-28; its timer scores only its guard. #1070 is blocked on `ga4-journeys.json`, which nothing writes (#1534, open). #735 and #1068 are closed since the 11-28 report; they stay in the pending list because their windows are not clean.

---

## 3. Confounds, before any delta below

| confound | what the files say | consequence |
|---|---|---|
| Concurrent ships | `git log origin/main --since=2026-10-29` = **628 commits** (`--since=2026-10-30`: 621, including measurement commits). They touch `/learn` copy, titles and ledes (#835, #685, #1072–#1075), tool routes, muhurat rules, and 12+ `/learn` pages' price-and-motive claims (#1526, #1532) | no delta on a band page is attributable to one ship |
| Seasonality | `festival_registry.py` places Kalabhairav Jayanti 2026-12-01, Vivah Panchami 12-14, Gita Jayanti 12-20, Dattatreya Jayanti 12-23 and Makar Sankranti and Pongal 2027-01-15 ahead. The registry rows I read hold them; I did **not** check them against an almanac. The griha-pravesh tool page rose 53 → 744 impressions and gochar-2026 372 → 3,953. No year-earlier window exists to separate season from structure | seasonal share **not determined** |
| Was the page reachable | `verify-production.yml`, last 100 runs (2026-11-21 → 2026-11-29): **96 success, 3 cancelled, 1 failure** (run 45635418554, 2026-11-25 14:33Z; the 2026-11-26 report calls it a `DEPLOY_GATE: timeout`, not re-read this run). LLM `fallbacks: 0`, `http_5xx_total: 0` | pages were reachable; the 5xx figure covers 3 of 7 days |
| Index lag | 169 of 214 sitemap URLs are flagged changed after Google's last crawl | an edit Google has not re-fetched cannot have moved CTR |
| Sample size | 860 sessions in 28 days; most GA4 page figures rest on single digits; CTR on ≤ 4 clicks is not a rate | stated per row |
| Export mismatch | `ga4-daily.json` sums to 863 sessions, `ga4.json` and the trend file say 860 (3 apart; the 11-28 report saw 3, the 11-27 report 4). Not reconciled | I use 860 for totals |

---

## 4. Lever 1 — Growth against the previous window

| metric | W | P | change | source |
|---|---:|---:|---:|---|
| GSC clicks | 465 | 163 | **+185%** | `gsc-trend-page.json` (sum of page rows; W matches `gsc-daily.json` 465) |
| GSC impressions | 33,229 (page rows; property 33,135) | 15,339 | +117% | same |
| GA4 sessions | 860 | 468 | +83.8% | `ga4-trend.json` |
| GA4 active users | 712 | 359 | +98.3% | same |
| GA4 new users | 704 | 350 | +101.1% | same |
| engaged sessions | 369 (42.9%) | 205 (43.8%) | +80.0% | same |
| Organic Search sessions | 567 | 233 | **+143.3%** | `by_channel` |
| Direct sessions | 288 (53 engaged, 18.4%) | 209 (71 engaged, 34.0%) | +37.8%, engaged **−25.4%** | same |
| AI Assistant sessions | 5 | 20 | −75.0% | same |
| returning users (user-days) | 89 = 11.7% of daily active users (`status: ok`) | not in file | — | `ga4-daily.json` |
| Discover | 0 clicks, 0 impressions on all 28 days | — | — | `gsc-discover.json` |

**Which page groups drive it** (GSC impressions / clicks, W vs P, `gsc-trend-page.json`):

| group | impressions W (P) | clicks W (P) |
|---|---:|---:|
| /learn | 31,012 (14,082) | 401 (137) |
| /muhurat | 875 (177) | 32 (11) |
| tool and other pages | 821 (701) | 20 (5) |
| home | 215 (136) | 9 (9) |
| /panchang | 155 (68) | 2 (1) |
| /rashifal | 151 (175) | 1 (0) |

The change is /learn. Top contributors (impressions W vs P): gochar-2026 3,953 vs 372; jupiter-in-10th 2,528 vs 645; 7th-lord-guide 2,056 vs 443; planets-in-7th 1,868 vs 371; debilitated-sun 2,601 vs 1,815; career-during-sade-sati 1,390 vs 631; griha-pravesh tool page 744 vs 53. **Seasonal vs structural: not separable from these files** (§3). Average position across the site is 6.0–7.4 on every day of W, so the rise is breadth of impressions, not a rise in rank.

**Two non-growth things inside the growth:** (a) Direct engaged rate fell from 34.0% to 18.4% while its sessions rose, a sign of automated or bad-intent traffic that is **not sized** (#1364, open); (b) the daily series dips 2026-11-16 → 11-19 (GSC impressions 908, 811, 798, 815; GA4 sessions 14, 20, 21, 23) and recovers; not explained.

**Every day in `spikes` and `watch`** (`ga4-anomalies.json`; rule: active users ≥ max(2×median, median+10, 15); median 24):

| date | users | tier | source named | automated? | GSC clicks that day |
|---|---:|---|---|---|---:|
| 2026-11-06 | 57 | spike | top: (direct) → `/rashifal/aries` 6 sessions (17% engaged); google/organic → rahu-mahadasha-career-problems 4. 19 of 50 sessions had zero engagement, (not set)/Chrome desktop in the United States | **MIXED: part automated, not growth**; the rest look like readers | 17 |
| 2026-11-15 | 51 | spike | google/organic → `rahu-mahadasha-ketu-antardasha` 6 sessions, 83% engaged; plus (direct) → `/panchang/2026-12-02` 5 sessions, 0% engaged, 1.6 s; (direct) → `/kundli` 3 sessions, 0 engaged | **mostly readers on mobile in India; the Direct /panchang and /kundli sessions look automated.** `gsc-discover.json` is 0 on that date, so **not Discover**; GSC clicks were 14, ordinary. Why organic sessions rose with flat clicks: **not determined** | 14 |
| 2026-11-10 | 40 | watch | (direct) → `/matching` 5 sessions, 0% engaged; bing/organic → `/numerology` 4, 0% engaged. 21 of 35 sessions zero engagement, (not set)/desktop US | **automated, not growth** | 14 |
| 2026-11-23 | 38 | watch | google/organic → `/muhurat/griha-pravesh` 4 sessions (50% engaged), 159.6 s | real readers, mobile India | **36** (the window's highest; 2.86% CTR) |
| 2026-11-24 | 37 | watch | google/organic → `chronic-health-issues-kundli` 5 sessions (40% engaged), 61.1 s | real readers | 22 |
| 2026-11-12 | 34 | watch | google/organic → `/muhurat/griha-pravesh` 4 sessions, 100% engaged, 52.8 s | real readers | 24 |

**`admin_sessions`:** 7 sessions in W, on 2026-11-04 (2), 11-05 (3), 11-09 (2). **0 on every day from 2026-11-12** (#735's cut-over). No internal-traffic leak after the cut-over; nothing to file.

---

## 5. Lever 2 — Where time is spent

`verify-first.json` (the busiest pages by engaged sessions) and `ga4.json`, W, landing folded across query strings and channels:

| page | sessions | engaged | engaged rate | avg engagement | GSC impressions / position |
|---|---:|---:|---:|---:|---|
| /learn/rahu-mahadasha-ketu-antardasha | 66 | 38 | 58% | 106 s | 2,898 / 6.6 |
| / | 59 | 34 | 58% | **262 s** | 215 / 5.5 |
| /muhurat/griha-pravesh | 38 | 33 | **87%** | 90 s | 744 / 6.4 |
| /learn/10th-lord-in-6th-house-career | 27 | 19 | 70% | 187 s | 768 / 7.2 |
| /learn/gochar-2026-planetary-transits | 46 | 16 | 35% | **24 s** | 3,953 / 4.7 |
| /learn/career-during-sade-sati | 33 | 16 | 48% | 218 s | 1,390 / 5.3 |
| /learn/7th-lord-placement-marriage-guide | 42 | 14 | 33% | **44 s** | 2,056 / 6.9 |
| /learn/jupiter-in-10th-house-career | 35 | 13 | 37% | 70 s | 2,528 / 6.9 |
| /learn/mercury-remedies | 15 | 13 | 87% | **319 s** | 512 / 6.0 |
| /learn/debilitated-sun-career | 23 | 12 | 52% | 57 s | 2,601 / 6.4 |

**Tool funnels you can see (GA4 sessions, W):** /kundli 22 sessions, 10 engaged, 154 s; /numerology 18, 8, 108 s; /matching 12, **1**, 20 s; /muhurat/griha-pravesh 38, 33 engaged (the best-engaged landing at volume).

**Short-stay landings, not classed as broken or bad-intent without the landing × event export (#1534, open):** `chronic-health-issues-kundli` 28 sessions, 7 engaged, 19 s; `sun-mahadasha` 14 sessions, 3 engaged, 12 s (579 impressions, position 6.5, 13 clicks in W); `financial-struggles` 11 sessions, **all Direct, 0 engaged, 0 s** (GSC impressions now 0, P 27). Three of the pages with the largest band impressions (gochar-2026, 7th-lord-guide, jupiter-in-10th) engage under half their sessions.

**Funnel events, GA4 W (counts of events, not people; `ga4-events.json`):**

| event | count | note |
|---|---:|---|
| session_start | 861 | |
| form_start | 90 | |
| tool_submitted | 66 | all tools |
| kundli_generated | 45 | includes re-renders (#1068); never divide the server-side fresh count by this |
| ask_answered | 118 | |
| cta_click | 26 | exists only since 2026-11-03 (partial history). 8 have no from/to; learn → /kundli 5, → /sade-sati-check 3, → /dasha 2, → /kaal-sarp-check 1, → /numerology 1, → `/` 6 |
| matching_completed / dosha_check_completed / muhurat_searched | 5 / 4 / 11 | history only since 2026-11-18 |
| numerology_completed | **0** | since 2026-11-18, a measurement over 9 days; /numerology had 18 sessions in W |
| subscribe_completed | **0** | |

**Server-side vs GA4 kundli ratio: not computable.** The GA4 window (2026-10-30 → 2026-11-26) starts before the collector's `window.from` (2026-11-02), and only 2026-11-03, 11-08, 11-24, 11-25, 11-26, 11-27, 11-28 are in `totals.non_probe_dates`. Already stated once on #1068 (2026-11-26); not reposted. Server-side fresh generations: 43 over 2026-11-02 → 11-29 (today partial, 2 days unknown); I take no ratio.

---

## 6. Lever 3 — Errors

| route | calls | hits | tokens/call | errors or fallbacks | tracked |
|---|---:|---:|---:|---|---|
| natal | 99 | 88 | 6,708 (11 measured) | 0 | — |
| rashifal | 28 | 28 | not measured (100% cache hit) | 0 | — |
| ask | 23 | 0 | 2,443 | 0 | — |
| today | 10 | 4 | 1,919 | 0 | — |
| matching | 3 | 0 | 1,862 | 0 | — |
| monthly | 1 | 0 | 2,100 | 0 | — |
| **total (7 days to 2026-11-29)** | 164 | 120 (73%) | | **fallbacks 0; HTTP 5xx 0** (recorded for 3 of 7 days: 2026-11-23 → 11-29 window) | — |

| item | number |
|---|---|
| total tokens, 7 days | 149,195 in + 26,921 out |
| peak day | `peak_day_tokens` 6,170 vs `peak_day_measured_tokens` 42,994, both 2026-11-23; **I do not know how the two differ and have not reconciled them**. The larger is 21.5% of the 200,000 TPD figure in CLAUDE.md, taken across all routes |
| verify-production, last 100 runs | 96 success, 3 cancelled, 1 failure (§3) |

No route with errors; no issue to file. The 5xx counter has 3 of 7 days of history, so "0" is a measurement over those 3.

---

## 7. Lever 6 — Index status (`index-status.json`, captured 2026-11-29T02:12Z, 214 of 214 sitemap URLs inspected, 0 errors, quota 214 of 2,000)

| state | count |
|---|---:|
| indexed ("Submitted and indexed") | 166 |
| not indexed | **48** = 27 "Crawled - currently not indexed", 17 "Discovered - currently not indexed", 4 "URL is unknown to Google" |
| flagged changed after Google's last crawl | 169 (24 false, 21 null) |
| canonical mismatch / blocked | 0 / 0 |

Not-indexed by section: /learn 27, /panchang 17, /muhurat 2, /dasha 1, /hi 1.

**Ranked by value (impressions in W):**

| page | state | impressions | note |
|---|---|---:|---|
| /learn/7th-lord-placement-marriage-guide/ | indexed; crawled 2026-11-23, changed 2026-11-24 | 2,056 | stale; in `request_indexing` |
| /learn/sade-sati/ | indexed; crawled 11-20, **changed 11-26** | 1,954 | stale; the #685 edit target |
| /learn/planets-in-7th-house-marriage/ | crawled 11-25, changed 11-26 | 1,868 | stale |
| /learn/career-during-sade-sati/ | crawled 11-23, changed 11-27 | 1,390 | stale |
| /learn/rahu-mahadasha-career-problems/ | crawled 11-11, changed 11-27 | 1,208 | stale, 18 days since crawl |
| /muhurat/griha-pravesh | crawled 11-08, changed 11-28 | 744 | stale, 21 days since crawl |
| debilitated-sun-career | crawled **11-28 14:36Z**, changed 11-22 | 2,601 | **fresh**; the #835 effect is readable from the next window |
| rahu-mahadasha-ketu-antardasha; jupiter-in-10th; gochar-2026 | crawled 11-23, 11-25, 11-23 (after changes of 11-16, 11-16, 11-17) | 2,897; 2,528; 3,953 | fresh |
| /learn/vivah-muhurat-2027/ | Crawled - currently not indexed; changed 11-28 | 12 | names 2027 |
| /learn/griha-pravesh-muhurat-2026-2027/ | Crawled - currently not indexed; crawled 2026-08-09 | 0 in W | names 2027 |
| /learn/gochar-2027-planetary-transits/ | Discovered - currently not indexed, never crawled | 0 | the 2027 successor of the top page; in `request_indexing` |

`request_indexing` lists 10 URLs (`index-status.json`). Whether anyone has submitted them is not in the files.

---

## 8. Search demand

Query export covers **14%** of W impressions; every row below is the visible share only.

| theme (visible queries) | impressions W (P) | position | existing page |
|---|---|---|---|
| "sun debilitated in which sign" family (285 + 144 + 52 + 51 + 34 + 30 …) | 600+ (P 101 for the head query) | 6.0–8.7 | `/learn/debilitated-sun-career/` (CTR 0.65% on 2,601; #835 re-crawled 2026-11-28) |
| "sun debilitation degree" | 63 (P 0) | 6.5 | same page; whether it answers the query is **not determined** |
| "rahu mahadasha ketu antardasha" family (296, 50, 43, 38, 33, 31, 30 …) | 500+ (P ~315 for the head) | 6.4–10.6, head up 2.3 vs P | `/learn/rahu-mahadasha-ketu-antardasha/` (51 clicks, the top clicker) |
| "jupiter in 10th house", "guru in 10th house", "jupiter in pisces 10th house" | 178 (25) + 97 (19) + 35 (3) | 8.5–9.9 | `/learn/jupiter-in-10th-house-career/` |
| "10th lord in 6th house", "10th house lord in 6th house" | 71 (32) + 30 (3) | 8.7–8.8 | `/learn/10th-lord-in-6th-house-career/` |
| "which mahadasha is best for career" | 74 (1) | 8.5 | `/learn/vimshottari-dasha-explained/` or `/learn/marriage-mahadasha-timing/` — which page serves it is **not determined** without a query × page map (#1432 / #1437, open) |
| "7th lord in 12th house love or arranged marriage" | 29 (0) | 6.1 | 7th-lord guide family; page not confirmed |
| "yes" | 129 (23) | 3.9 | no page nameable; one-word, not a theme |
| griha pravesh dates (2026, January 2027, "muhurat today") | 1–9 each | 3–16 | `/muhurat/griha-pravesh` (744 impressions at 6.4) and `/learn/griha-pravesh-muhurat-2026-2027/` (Crawled - currently not indexed) |

No query with demand and no page was found other than "yes". I propose nothing; product-manager decides.

---

## 9. Content opportunities

Dates are as typed in `festival_registry.py` today, rule comments included; **not independently checked against an almanac this run**. Kalabhairav Jayanti's own comment says which Ashtami a temple counts is "NOT sourced in knowledge/*.md and is not asserted here".

| time-bound demand in the next 6–8 weeks | date in registry | page that exists |
|---|---|---|
| Kalabhairav Jayanti | 2026-12-01 | none in `templates/learn`. `/festivals` exists (230 impressions, position 41.1, 0 clicks). I found no per-festival route by grep over `src/astro_ai/*.py`; **not determined** whether one exists elsewhere |
| Vivah Panchami | 2026-12-14 | same |
| Gita Jayanti | 2026-12-20 | same |
| Dattatreya Jayanti | 2026-12-23 | same |
| Makar Sankranti, Pongal | 2027-01-15 | same |
| Gochar for the year to come | the 2026 article holds the impressions (3,953); `gochar-2027-planetary-transits` exists and is **not indexed** (Discovered, never crawled) | §7 |
| Vivah muhurat 2027 / Griha pravesh 2026-27 | pages exist; both **Crawled - currently not indexed** | §7 |
| Annual pages whose year is ending | `gochar-2026-planetary-transits` (the top page by impressions) ends its useful year in about five weeks; its 2027 successor is not indexed | #1600 covers its CTR |

Visible query demand for the five festivals in the window: **none** (a regex over `gsc-trend-query.json` for jayanti, panchami, sankranti, pongal, bhairav, gita, dattatreya returned no query). That is a partial view (14%). I report no demand for them, not that there is none.

---

## 10. Measurement gaps against my last three reports (2026-11-26, 11-27, 11-28)

| gap | in each of the last three? | this run | open issue |
|---|---|---|---|
| Per-page × per-day export (`/matching` fall, deploy splits) | yes | not in inputs | #953, #1076, #490 (open) |
| Share of Direct that is automated (`--cohorts`) | yes | no file; Direct engaged 18.4% vs 34.0% in P | #1364 (open) |
| Query → page map | yes | no file | #1432, #1437 (open) |
| `page_location` query strings in GA4 | yes | not read | #1237 (open) |
| Short-stay landings: broken / bad-intent / unrouted | yes | unresolved; adds `sun-mahadasha` (12 s) and `financial-struggles` (Direct, 0 s) | #1534 (open) |
| HTTP 5xx per route | 11-26, 11-27 | **present**, 3 of 7 days | #1506 closed |
| Index capture | partial | **present** (214 of 214) | — |
| GA4 vs ga4-daily session gap (863 vs 860) | 11-27 (4), 11-28 (3) | not reconciled | none needed |

Every gap in all three reports has an open issue, so none was filed.

**Filed this run:** **#1600** (https://github.com/mahAnuj/astro-ai/issues/1600) — gochar-2026 at 3,953 impressions, 0.81% CTR at position 4.7, with its Evidence Block. No open issue covered it: a search for "gochar-2026" returned only closed content issues (#1071, #1079, #1100) and the measurement gap #1534.

---

## 11. What I could not determine, and the one measurement that settles each

| not determined | measurement |
|---|---|
| Whether the objective (ten highest-impression queries into the top 5) is moving | not recoverable while 86% of impressions are withheld; the page proxy is 1 of 10 at ≤ 5.0 |
| How much of Direct (288 sessions, 18.4% engaged) is automated | the `--cohorts` export (#1364) |
| Why `/matching` lost 6.2 positions (4.4 → 10.6) | a per-page × per-day export (#953, #1076) |
| Why AI Assistant referrals fell from 20 to 5 | a daily landing × source export |
| Why 2026-11-15's organic sessions rose with ordinary GSC clicks (not Discover, which is 0) | a landing × source export for that date |
| Which query under-clicks on gochar-2026 | the query × page export (#1432 / #1437) |
| Whether low-engagement landings are broken, bad-intent or unrouted | landing × event export (#1534) |
| Whether the six lost pages (§1 decay) lost impressions because they were de-indexed | a second index capture to diff against the first |
| What `peak_day_tokens` vs `peak_day_measured_tokens` measure | the definition in the exporter; not in the JSON |
| Seasonal vs structural share of the +117% impressions | a year-earlier window; none exists |
| The 3-session gap between `ga4-daily.json` (863) and `ga4.json` (860) | not investigated |
