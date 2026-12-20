# Analyst report — 2026-12-20

**Windows.** W = **2026-11-20 → 2026-12-17** (28 days, ends 3 days back; GSC lags 2–3 days, GA4 24–48h). P = **2026-10-23 → 2026-11-19** (the previous 28 days, from `gsc-trend-page.json` / `ga4-trend.json`). Every number below was read from the files in `/tmp` this run.

**Coverage, read first.**

| export | dimension | coverage | truncated |
|---|---|---|---|
| `gsc-band.json` / `gsc-all.json` / `gsc-trend-page.json` | page | 100% of 46,626 impressions (band prints 111 rows = 69%, 32,296 impr) | no |
| `gsc-trend-query.json` / `gsc-query-page.json` | query | **19%** of impressions (Google withholds the rest; unrecoverable) | no |
| `ga4.json` | landing × channel | 100% of 1,248 sessions (216 rows, 147 landings; 126 distinct paths after folding query string and trailing slash) | no |
| `ga4-trend.json`, `ga4-cohorts.json`, `ga4-page-locations.json` | | 100% | no |

---

## 0. The one-paragraph answer

Organic is growing; some of the headline growth is not people. W vs P: GA4 sessions **1,248 vs 799 (+56.2%)**, GSC impressions **46,626 vs 30,013 (+55.4%)**, clicks **609 vs 399 (+52.6%)**. Organic Search carries **+292 of the +449** sessions and **+127 of the +121 engaged-session** gain (Direct engaged sessions *fell* 59 → 50). **200 of 457 Direct sessions (43.8%)** sit in two cohorts of ≥ 20 sessions at 0% engagement (Chrome/desktop/Singapore 178, Android WebView/China 22). Not growth. The best new search lever is not the 6–20 band but `/hi/rashifal`: **2,556 impressions, 23 clicks, position 31.0, up from 13 impressions in P**. The post-ship record is still mostly misses (§2).

---

## 1. The 6–20 band against OBJECTIVE.md

Page mode (`--by page`): `position` is the page's **average across its queries**, not any one query's. W, 100% coverage; band prints 111 pages, 32,296 impressions, 435 clicks. 63 of the 111 have under 20 impressions, so only the top rows carry a conclusion. Band median CTR among the 23 pages with ≥ 300 impressions: **1.19%** (weighted 1.39%).

| # | page | impr (W) | clicks | CTR | avg pos | impr P | pos P | band_opportunity | read |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `/learn/7th-lord-placement-marriage-guide/` | 5,363 | 82 | 1.53% | 6.9 | 1,461 | 7.3 | 239.8 | **+267% impr.** CTR above band median. Also the page most hit by automated sessions (§4.1) |
| 2 | `/learn/jupiter-in-10th-house-career/` | 3,939 | 47 | 1.19% | 6.7 | 2,047 | 7.0 | 189.3 | at the median |
| 3 | `/learn/planets-in-7th-house-marriage/` | 2,482 | 19 | **0.77%** | 6.6 | 1,345 | 6.8 | 129.9 | **CTR outlier, below median** at position 6.6 |
| 4 | `/learn/sade-sati/` | 2,146 | 12 | **0.56%** | 12.2 | — | — | 116.8 | page 2; CTR outlier low |
| 5 | `/learn/debilitated-sun-career/` | 1,727 | 15 | **0.87%** | 6.4 | 3,006 | 6.5 | 88.6 | **impressions −43%** at flat position (decay, §3) |
| 6 | `/learn/panch-mahapurush-yoga/` | 1,190 | 9 | **0.76%** | 7.6 | — | — | 62.4 | CTR outlier low |
| 7 | `/learn/rahu-mahadasha-ketu-antardasha/` | 1,656 | 38 | 2.29% | 7.3 | 3,642 | 6.4 | 61.4 | **impr −55%, position 6.4 → 7.3** (decay) |
| 8 | `/muhurat/griha-pravesh` | 1,470 | 37 | 2.52% | 6.7 | 379 | 6.3 | 51.2 | +288% impr; strongest converter in the band |
| 9 | `/learn/saturn-in-10th-house-career/` | 1,190 | 28 | 2.35% | 6.5 | 454 | 7.6 | 43.4 | healthy |
| 10 | `/learn/kundali-matching-ashtakoot-guna-milan/` | 700 | 7 | 1.00% | 7.0 | 124 | 7.7 | 35.0 | +465% impr, tool-adjacent |

**Outside the band (position ≤ 5, ≥ 500 impr):** `/learn/gochar-2026-planetary-transits/` **5,324 impr, 21 clicks, CTR 0.39% at position 4.0** (P: 3,066 impr, 26 clicks, position 5.0). That is the largest CTR gap at a top-5 position on the site; `chronic-health-issues-kundli` earns 3.01% at 4.7 and `career-during-sade-sati` 2.30% at 5.3 for comparison. Tracked by **#1922** (open). A title/meta problem, not a content one.

---

## 2. Post-ship scoring (issues closed since 2026-11-05 carrying `thesis:` and `metric:`)

**Rule applied.** A window is clean only if it starts on or after the deploy. W starts 2026-11-20, so a ship deployed on or before 2026-11-20 is scoreable; later ones get one "pending" note and a timer. I read every candidate thread before writing. **Nothing already scored was re-posted** — the window moved one day and no verdict or number crossed a materiality line.

### 2a. Posted this run (3 comments, 1 on a related thread)

| issue | state | what I posted |
|---|---|---|
| **#1912** newsletter form `method=post` (deploy PR #1949, 2026-12-18) | **pending, scoreable 2027-01-18** | W ends 2026-12-17, before the deploy. `watch.email.events` = **1** in W is a baseline, not a result. Timer written |
| **#1969** Rashifal 2027 table at 375px (deploy PR #1970, 2026-12-19) | **pending, scoreable 2027-01-19; likely unscoreable** | `/learn/rashifal-2027/` had **9 sessions, 0 engaged** and **2 GSC impressions** in W. If the clean window has < 10 mobile sessions I will post "unscoreable" once. Timer written |
| **#1926** Hindi Rashifal 2027 hub (deploy PR #1935, 2026-12-17) | **pending, scoreable 2027-01-31** | `/hi/learn/rashifal-2027/` is "URL is unknown to Google" (never crawled). Timer written |
| #1636 (related thread, not a score) | note | Makar Sankranti / Pongal 2027 index state, see §5 |

### 2b. Already on record — misses first, not re-posted

| issue | thesis | predicted | actual | verdict |
|---|---|---|---|---|
| **#1075** rahu-mahadasha-ketu-antardasha headings | naming effects/remedies lifts those queries | position ≤ 7.0 and ≥ 5 clicks | 4 clicks, position 8.62; head-query guard tripped | **MISS** (decline began 2026-11-15, before the deploy) |
| **#1074** `/panchang/{date}` titles | date-correct snippet earns the click | ≥ 4.0% CTR on ≥ 150 impr | **0.37%** on 536 impr | **MISS** |
| **#1073** jupiter-in-10th headings | headings lift long-tail position | position ≤ 7.5 and ≥ 4 clicks | position 7.77, 6 clicks; guards held | **MISS** by 0.27 |
| **#1072** which-mahadasha-for-career | the page with the rule ranks for the question | position ≤ 6.0, ≥ 2 clicks | position 8.82, 0 clicks; guard tripped | **MISS** |
| **#1065** index-status request list | requested pages get impressions | ≥ 5 of 14 zero-impression URLs | 4 | **MISS** (not a verdict on the thesis: no evidence the owner's manual requests happened) |
| **#835** debilitated-sun clicks | "which sign" answer earns clicks | ≥ 6 clicks | position held, clicks bar missed | **MISS** |
| **#518** learn → tool routes | pages/session up | secondary target | missed; primary unmeasured | **MISS** |
| **#1066** `/panchang?city=` privacy | 0 `city=` events | 0 | **30 events in this W** (28 on `/panchang`), the deploy was 2026-11-15, so W is clean | **MISS**, still leaking |
| **#1093** unsubscribe `email=` | 0 | 0 | **1 event** (on `/`) | **MISS by 1**; the path is not `/unsubscribe` |
| **#528 / #1771** `/ask` `q=` privacy | 0 | 0 | **143 events on `/ask` in this W** (`ga4-page-locations.json`); the W contains the #1771 deploy of 2026-12-09, so it mixes before and after | #528 metric met / thesis not; **#1771 pending to 2027-01-09** |

**Misses outnumber hits on position/CTR theses.** All of #1072–#1075 are heading or title edits on pages already at 6–9, none reached target, and best case moved a position by 1.8. Site impressions rose +55% over the same time, so none of these pages was held back by the edit; none was moved by it either. Three of four tests rest on 68 to 1,137 query impressions in a 19% view.

**Hits / met (earlier, not re-posted):** #1229 partial (`share` 23, `language_switched` 4 met; `login` absent from GA4), #1217, #1115/#1205, #1277, #1641, #782, #735 (`admin_sessions` = 0 on all 28 days of this W, confirmed in §4.1), #1436, #1071 guard half (gochar-2026 position 4.0 vs ≤ 7.2).
**Not scoreable as written:** #1226 (per-tool split needs `customEvent:tool`, unregistered, #1834), #1068 (ratio not computable, see below), #1178, #843.

**#1068 GA4 vs server kundli ratio — not computable this run.** GA4 `kundli_generated` = **64** in W (2026-11-20 → 12-17). `kundli-submissions.json`: `window.from` 2026-11-23, `non_probe_dates` start 2026-11-24. W starts 2026-11-20, so **4 of W's 28 days (11-20 … 11-23) are not marked non-probe**, and `ga4-events.json` carries one total, no per-day split. I did not divide `fresh_generations` (65) by GA4.

### 2c. Pending, one note on each, timers re-written (19 lines in `/tmp/analyst-timers.txt`)

| issue | scoreable from | | issue | scoreable from |
|---|---|---|---|---|
| #1322, #1325, #1336 | 2026-12-22 | | #1861 | 2027-01-15 |
| #1411, #1416 | 2026-12-24 | | #1912 | 2027-01-18 |
| #1430, #1070 | 2026-12-25 | | #1969 | 2027-01-19 |
| #1017 | 2026-12-26 | | #1639, #1690, #1926 | 2027-01-31 |
| #1600, #1606 | 2026-12-30 | | #1571, #1071 primary | 2027-02-28 |
| #1771 | 2027-01-09 | | | |

Excluded from scoring (no GSC/GA4 metric, correctness or legibility only): #731, #618, #896, #921, #924, #959, #978, #838, #856, #1758, #1764, #1777–#1779.

---

## 3. Confounds, before any delta

| confound | reading |
|---|---|
| Other ships | `git log origin/main --since=2026-11-20`: **485 commits**. In the last ten days: Rashifal 2027 hub + Hindi hub (#1925, #1935), a dozen 2027 festival pages (slices of #1749), `/learn` title shortening (#1985, #1982), sitewide `lastmod` (#1902), homepage "Coming up" and Yearly card (#1906, #1999, #2003), `img` width/height (#1998). **No site-level delta can be attributed to one of these.** |
| Seasonality | Late November–December is the lead-in to the new year: "rashifal", "gochar 2026" and Hindi daily-horoscope queries rise with the calendar. The **+55% impressions** is at least partly demand, not the work |
| Mix effect on position | Daily average GSC position jumps **6.5 (12-10) → 11.2 (12-11)** and stays ~10.5–11.9. **Not a rank loss.** `/hi/rashifal` went from 93 impressions at 37.1 (12-04 → 12-10) to **2,376 at 30.1 (12-11 → 12-17)** and dilutes the site average; `7th-lord` moved 6.8 → 7.1, `jupiter-in-10th` 6.7 → 7.0, `gochar-2026` 3.7 → 3.6. Do not read the site-level position as decay |
| Was the page reachable? | `verify-production.yml`: **29 success, 1 cancelled (2026-12-18T23:28Z), 0 failed** of the last 30. `llm-usage.json`: 0 fallbacks, 0 HTTP 5xx over 2026-12-14 → 12-20 |
| Automated traffic | 200 Direct sessions are in zero-engagement cohorts (§4.1). Any Direct-based delta is suspect |
| Sample size | Per-page and per-event counts are small (kundli 64, matching 9, numerology 6, dosha 7, subscribe 1). Most deltas on them are noise |

---

## 4. The owner's levers

### 4.1 Growth

| metric | W (2026-11-20 → 12-17) | P (2026-10-23 → 11-19) | change |
|---|---:|---:|---:|
| GA4 sessions | 1,248 | 799 | **+449 (+56.2%)** |
| GA4 active users | 1,039 | 675 | +364 (+53.9%) |
| GA4 new users | 1,041 | 668 | +373 (+55.8%) |
| engaged sessions | 457 | 336 | +121 (+36.0%) |
| engaged rate | 36.6% | 42.1% | **−5.4 pp** (the fall is Direct) |
| GSC impressions | 46,626 | 30,013 | +55.4% |
| GSC clicks | 609 | 399 | +52.6% |
| GSC CTR | 1.31% | 1.33% | flat |
| Discover clicks / impressions | **0 / 0 on all 28 days** (`gsc-discover.json`) | — | none; a `google / organic` spike is search |

**By channel (`ga4-trend.json`; users not summed):**

| channel | sessions W | sessions P | engaged W | engaged P | engaged rate W / P |
|---|---:|---:|---:|---:|---:|
| Organic Search | 778 | 486 | 403 | 276 | 51.8% / 56.8% |
| Direct | 457 | 311 | **50** | **59** | **10.9% / 19.0%** |
| AI Assistant | 7 | 4 | 3 | 1 | — |
| Unassigned / Organic Social / Referral | 3 / 1 / 1 | 1 / 0 / 0 | 0 / 1 / 0 | 0 / 0 / 0 | too small |

**Which page groups drive it (`gsc-trend-page.json`, impressions W vs P):** `7th-lord-placement-marriage-guide` +3,902; `/hi/rashifal` **+2,543 (13 → 2,556; 23 clicks, 0 → 23)**; `gochar-2026` +2,258 (5,324 vs 3,066, but clicks 21 vs 26); `jupiter-in-10th` +1,892; `planets-in-7th-house` +1,137; `muhurat/griha-pravesh` +1,091; `saturn-in-10th` +736. **Fallers:** `rahu-mahadasha-ketu-antardasha` −1,986 (3,642 → 1,656; clicks 62 → 38; position 6.4 → 7.3, #1791 open), `debilitated-sun-career` −1,279 (3,006 → 1,727), `ashwini-nakshatra` 85 → 0, `diwali-muhurat-2026` 76 → 2 (seasonal, expected), `dhana-yoga-wealth-combinations` 28 → 0, `marriage-delayed` 22 → 0 (the last three are "Crawled – currently not indexed", §4.6).
**Seasonal vs structural:** impressions on pages that rank for evergreen queries (7th-lord, jupiter-in-10th, saturn-in-10th) rose, so part is structural. `/hi/rashifal` and `gochar-2026` are calendar-driven.

**Returning users (user-days, not people).** `ga4-trend.json`: W **108 user-days, 9.4%** vs P **88, 11.6%**, `share_delta_pp` **−2.2**; both windows `status: ok`, both ≥ 50 user-days, so I call the share **down**. `ga4-daily.json` states 9.8% for the same days (a different denominator; I use the trend figure for the comparison). 108 of 1,144 is a small base: a −2.2 pp move is a signal about direction, not size.

**`admin_sessions`:** **0 on all 28 days** of W (`ga4-daily.json`, `admin_status: ok`). No internal-traffic leak. No issue.

**Spike and watch days.** `spikes` is **empty** (rule: ≥ max(2 × median, median + 10, 15); median 40 active users). `watch` (≥ median + 10) has **6 days**:

| date | active users | top source → landing | automated share | GSC clicks that day | read |
|---|---:|---|---|---:|---|
| 2026-12-05 | 62 | google/organic → `jupiter-in-10th-house-career` (5) | 15 of 45 zero-engagement; Singapore 8, Indonesia 3, Vietnam 2 | 29 | mixed; Discover = 0, so the real part is search |
| 2026-12-06 | 52 | google/organic → `saturn-in-10th-house-career` (5) | engaged 37%, 93.6 s | 27 | **real readers** |
| 2026-12-08 | 60 | Direct → `planets-in-7th-house-marriage` (5) | 20 of 55; Singapore 8, US 7, China 3 | 31 | mixed; part automated |
| 2026-12-11 | 52 | google/organic → `7th-lord-placement-marriage-guide` (7) | **30 of 48; Singapore 16** | 23 | **mostly automated** |
| 2026-12-15 | 67 | Direct → `7th-lord-placement-marriage-guide` (11, 0 engaged) | 18 of 56; Singapore 14 | 24 | mixed; Direct 7th-lord and planets-in-7th landings are 0-engagement |
| 2026-12-16 | 51 | google/organic → `7th-lord-placement-marriage-guide` (8) | **26 of 39; Singapore 12** | 21 | **mostly automated** |

None is growth. GSC clicks on all six days are within the 11–36 daily range of the rest of W, so these are not search spikes.

**Automated share of Direct (`ga4-cohorts.json`, W only; no P cohort file so the change cannot be netted).** Headline: *200 of 457 Direct sessions fall in cohorts with ≥ 20 sessions and 0% engagement.*

| cohort (Direct) | sessions | engaged |
|---|---:|---:|
| Chrome / desktop / **Singapore** | 178 | 0 |
| Android WebView / mobile / **China** | 22 | 0 |
| Chrome / desktop / China | 19 | 0 (below the 20 floor, not counted) |
| (not set) / desktop / (not set) | 16 | 0 (below floor) |
| **Excluding the 200** | **257** | **50 (19.5%)** |

200 is a **lower bound** (180 more Direct sessions sit in cohorts under 20, not judged). Organic Search: **0 of 778** in zero-engagement cohorts, so the organic growth is not a bot effect. The Singapore cohort has read 131 → 167 → 178 across three consecutive runs (windows overlap, so this is a slide, not three independent counts). Tracked by **#1364** (open).

### 4.2 Where time is spent (`ga4.json` folded by landing; `verify-first.json`; W)

| landing | sessions | engaged | engaged rate | avg s per engaged session | Organic-only engaged rate |
|---|---:|---:|---:|---:|---:|
| `/` | 72 | 44 | 61% | 388 (verify-first: 237 / session) | 81% (17 of 21) |
| `/learn/7th-lord-placement-marriage-guide` | 116 | 40 | 34% | 204 | 42% (21 Direct sessions: 0 engaged) |
| `/learn/jupiter-in-10th-house-career` | 55 | 27 | 49% | 197 | 53% |
| `/muhurat/griha-pravesh` | 54 | 38 | **70%** | 90 | 72% |
| `/learn/career-during-sade-sati` | 44 | 23 | 52% | 389 | 57% |
| `/learn/rahu-mahadasha-ketu-antardasha` | 46 | 21 | 46% | 295 | 50% |
| `/learn/planets-in-7th-house-marriage` | 49 | 10 | **20%** | 79 | 50% (**33 of 49 are Direct, 2 engaged**) |
| `/learn/gochar-2026-planetary-transits` | 40 | 7 | **17%** | 134 | 37% (21 Direct, 0 engaged) |

**Short-stay landings, classed from their events (`ga4-journeys.json`).** `planets-in-7th-house`, `gochar-2026`, `7th-lord` and `shukra-venus-in-vedic-astrology` (21 sessions, **0 engaged**, 16 of them Direct) are **broken-or-automated, not bad-intent**: their low engagement sits in the Direct channel while Organic readers of the same page engage at 37–50%. Journeys shows only `scroll` (1–3 sessions each) for them, and no tool events. `rahu-mahadasha-career-problems` (32 sessions, 19% engaged; Organic 19 sessions, 32%) is the one that looks like real **weak match**: 1 `kundli_generated`, 1 `cta_click`, 3 `scroll` — a genuine reader leaves. The `/hi/rashifal` visitors (22 sessions, 55% engaged, **58 s**) engage but briefly, which matches a daily-horoscope intent.

**Tool funnels (W events, `ga4-events.json`; per-tool split unavailable, `customEvent:tool`/`event_type`/`mode` unregistered, #1834).**

| event | count | note |
|---|---:|---|
| `tool_submitted` | 256 | all tools; not splittable |
| `ask_answered` | 111 | |
| `kundli_generated` | 64 | 5.1 per 100 sessions, as events not sessions |
| `muhurat_searched` | 52 | since 2026-11-18 |
| `cta_click` | 36 | `split_available: true`, 23 from→to rows, since 2026-11-03 |
| `matching_completed` | 9 | since 2026-11-18 |
| `dosha_check_completed` | 7 | since 2026-11-18 |
| `numerology_completed` | 6 | since 2026-11-18 |
| `subscribe_completed` | **1** | |

Server-side fresh kundlis (`kundli-submissions.json`, 2026-11-23 → 12-20, last day partial): **64 non-probe**, all 26 marked days non-probe. Not compared with GA4 (see #1068).

### 4.3 Errors

| source | reading (7 days 2026-12-14 → 12-20 for `llm-usage.json`) | tracked? |
|---|---|---|
| LLM fallbacks | **0** | n/a |
| HTTP 5xx | **0** (7 of 7 days recorded) | n/a |
| `verify-production.yml`, last 30 | 29 success, 1 cancelled, 0 failed | no issue needed |
| LLM calls | 147 total, 106 cache hits (**72%**); 435,597 in / 50,742 out tokens | |
| By route (hit rate, tokens/call) | `natal` 93 calls (83%, 6,677), `rashifal` 28 (85%, 4,363), `ask` 17 (**0%**, 1,985), `today` 4 (25%), `dasha_deep_dive` 4 (75%), `matching` 1 (0%) | |
| Token ceiling | `peak_day_measured_tokens` **172,741** on 2026-12-15; `peak_day_model_tokens` **87,939** on `openai/gpt-oss-20b` the same day = **44%** of the ~200,000 TPD ceiling for one model | no fallback occurred |

`peak_day_measured_tokens` (172,741) vs `peak_day_tokens` (21,083) differ 8×; the file does not define the second. I do not call 172,741 a ceiling breach because the ceiling is per model. Two zero-error routes at 0% hit rate (`ask`, `matching`) are expected: per-visitor prompts.

### 4.4 Search demand (visible query share only, **19%** of impressions; partial; W)

| theme | impressions | position | existing page | note |
|---|---:|---:|---|---|
| `rashifal` (916), `aaj ka rashifal` (545), `today rashifal` (166), `rashifal today` (110), `आज का राशिफल` (107), `राशिफल` (74), `rashi bhavishya` (64) | **~1,982** | 26.2–46.6 | **`/hi/rashifal`** (also `/rashifal`, 156 impr at 7.5) | the largest visible cluster, all new in W (P: 0). `/hi/rashifal` is **2,556 impr, 23 clicks, position 31.0**. Hindi URL structure is #124 (open); the Rashifal 2027 hub is #1920/#1978 (open). Do not add a second page |
| `jupiter in 10th house`, `guru in 10th house`, `jupiter 10th house` | 322 + 125 + 75 = 522 | 7.8–8.7 | `jupiter-in-10th-house-career` | position 8 on a 6.7 page average, i.e. the head terms sit lower than the page |
| `7th lord…` (7th house lord saturn in 12th 100, 7th lord 81, 7th lord in 7th 56, 12th house 41) | ~278 | 5.0–8.9 | `7th-lord-placement-marriage-guide` | |
| `sun debilitated in which sign` (2 forms) | 126 | 7.4–7.9 | `debilitated-sun-career` | #835 scored a MISS on clicks here |
| `rahu mahadasha ketu antardasha` (+ effects) | 177 | 8.0–8.5 | `rahu-mahadasha-ketu-antardasha` | head query 124 impr at 8.5; page fell 55% (#1791) |
| `which mahadasha is best for career` | 56 | 8.8 | served by `rahu-mahadasha-career-problems`, **not** the page #1072 edited | #1072 MISS explained |
| `yes` → `gochar-2026` | 59 | 3.6 | | a one-word query at position 3.6: a Search Console artefact or a PAA/SERP feature; **not interpreted** |

Queries with **no page**: none found in the visible 19%. Every top query maps to an existing page.

### 4.5 Content opportunities (festival dates from `festivals.py` only)

`FESTIVALS_BY_DATE` holds **four** dates between 2026-12-20 and 2027-02-20. The registry does not hold Maha Shivratri or Holi in that range.

| date | festival (registry) | existing page | index state (`index-status.json`, 2026-12-20) | W impressions |
|---|---|---|---|---:|
| **2026-12-20 (today)** | Gita Jayanti (Mokshada Ekadashi) | `/learn/gita-jayanti-2026/` | **URL is unknown to Google** | 0 |
| 2026-12-23 | Dattatreya Jayanti | `/learn/dattatreya-jayanti-2026/` | **URL is unknown to Google** | 0 |
| **2027-01-15** | Makar Sankranti and Pongal | `/learn/makar-sankranti-2027/`, `/learn/pongal-2027/` | **Discovered – not indexed**; **unknown to Google** | 0 / 0 |
| 2027-02-11 | Vasant Panchami | `/learn/vasant-panchami-2027/` | Submitted and indexed, crawled 2026-12-12 | 20 at position 10.0 |

The pages exist for every date. The gap is **indexing, not content**: the two nearest pages cannot rank before their festival because Google has never crawled them. Makar Sankranti is 26 days out. **#1749** (festival pages) and **#1636** (indexing) are open and I added the Makar Sankranti / Pongal state to #1636.
**Annual pages whose year is ending:** `gochar-2026` (5,324 impr, position 4.0, CTR 0.39%) is the site's top page; its successor `gochar-2027-planetary-transits` is indexed and has **79 impr at position 4.9, 0 clicks** in W. `/festivals` (the hub that should link them): 217 impr at position 22.5, 0 clicks, **down from 275 at 37.7**.
`/learn/diwali-muhurat-2026` (76 → 2) is the expected seasonal fall. `/learn/vivah-muhurat-2027` (33 → 2) is not obviously seasonal; it is on #1636's crawled-not-indexed list, and I do not attribute the fall.

### 4.6 Index status (`index-status.json`, generated 2026-12-20T04:35Z; **238 of 238** inspected, 0 errors, 238 of 2,000 daily calls)

| coverageState | URLs |
|---|---:|
| Submitted and indexed | **197** |
| Crawled – currently not indexed | 19 |
| Discovered – currently not indexed | 11 |
| URL is unknown to Google | 11 |
| **not indexed, total** | **41** |
| canonical mismatch / blocked | 0 / 0 |

`stale_in_index` is **172 of 238**, but that figure is dominated by shared commit timestamps: **94 pages share `changed_at` 2026-12-19T05:42Z and 90 share 2026-12-15T18:38Z** (sitewide edits, e.g. the `lastmod` and title commits). It is not 172 independent content changes. 145 of the rows match an impression row.
Not-indexed pages by value: `/learn/venus-remedies/` (57 impr in W, 27 prev, Crawled – not indexed), `/learn/love-vs-arranged-marriage-kundli/` (11 / 18), `/learn/ashwini-nakshatra/`, `dhana-yoga-wealth-combinations`, `marriage-delayed` (all lost their impressions, Crawled – not indexed), then `/muhurat` and `/dasha` (Discovered – not indexed, 0 impressions, **#1714**), `/panchang` (unknown to Google), and 20 pages naming a year (8 `/panchang/<date>` pages and 12 `/learn/*-2026|2027` pages; the 2027 festival pages are listed in §4.5).

### 4.7 Privacy-fix state (`ga4-page-locations.json`, W; 485 of 5,728 events carry a query string)

| param | events in W | fix | read |
|---|---:|---|---|
| `q` (the /ask question) | **143**, all on `/ask` | #1771 / #528 | W straddles the 2026-12-09 deploy: **not a clean zero test**. Clean window from 2027-01-09 |
| `city` | 30 (28 on `/panchang`) | #1066, deployed 2026-11-15 | **W starts after it**: the fix is not holding (#1066 MISS) |
| `email` | 1 (on `/`) | #1093 / #1912 | the form-submit fix (#1912) deployed 2026-12-18, after W ends; baseline only |
| `token` | 0 | | |

### 4.8 The five exports wired 2026-12-08 (all present this run)

| export | used for |
|---|---|
| `gsc-query-page.json` (#1432) | serving page beside each top query, §4.4. Coverage 19% |
| `gsc-page-daily.json` (#953) | per-page daily series; used to explain the position jump in §3 |
| `ga4-page-locations.json` (#1237) | §4.7 |
| `ga4-journeys.json` (#1534) | §4.2 classing of short-stay landings; `tool`, `event_type` and `mode` splits **unavailable** (HTTP 400, unregistered) |
| `ga4-cohorts.json` (#1364) | §4.1 automated share |

### 4.9 Measurement gaps (last three reports: `2026-12-16.md`, `2026-12-19.md`, `2026-12-20.md`)

| gap | in all three? | open issue | action |
|---|---|---|---|
| Query export is 16–19% of impressions | yes | none possible (Google withholds) | none; page-level proxies used |
| Per-tool GA4 funnel (custom dimensions unregistered) | yes | **#1834** (open) | none |
| #1068 GA4-vs-server ratio not computable | yes | #1272 closed (collector exists) | **becomes computable** once the GA4 events window starts on or after the first marked non-probe day (2026-11-24); on the 28-day-ending-3-days-back window that is the run of 2026-12-25 or later. I make no promise beyond the rule |
| No previous-window cohort file (bot share cannot be netted) | yes | **#1364** (open) | none new; I did not file a duplicate |
| Per-day `kundli_generated` in GA4 | yes | #1068 closed | none new |

**No new gap issue filed.** Every repeated gap has an open issue or is not recoverable.

---

## 5. Decay and CTR outliers

| finding | comparison that makes it one | issue |
|---|---|---|
| `rahu-mahadasha-ketu-antardasha` | impr 3,642 → 1,656 (−55%), clicks 62 → 38, position 6.4 → 7.3 | **#1791** open |
| `debilitated-sun-career` | impr 3,006 → 1,727 (−43%), position 6.5 → 6.4 (flat) | none; flat position with falling impressions means demand or a lost query, **not a rank loss**. I cannot tell which from a 19% query view |
| `gochar-2026` CTR 0.39% at position 4.0 | vs 2.30% at 5.3 and 3.01% at 4.7 on peer pages | **#1922** open |
| `planets-in-7th-house-marriage` CTR 0.77% at 6.6 (2,482 impr) | band median 1.19% | none: a title/meta test candidate; I do not propose the change |
| `sade-sati` position 12.2, 2,146 impr, 0.56% | page 2 | none |

---

## 6. What I could not determine, and the single measurement that would settle it

| gap | why | measurement |
|---|---|---|
| Whether the +55% impressions is demand or work | 485 commits, seasonal calendar, no holdout | none; a page-level ship scored from its own deploy date (`gsc-page-daily.json`) is the only attributable read |
| Whether `debilitated-sun-career` lost a query or lost demand | the query export is 19% | none available |
| Share of Direct that is automated beyond the 200 | 180 Direct sessions sit in cohorts under 20 and are not judged | a GA4 export of Direct by country × browser with a lower floor, or the P-window cohort file |
| #1771 and #1912 privacy fixes | W does not start after either deploy | a W starting 2026-12-10 and 2026-12-18 (readable 2027-01-09 and 2027-01-18) |
| `/rashifal-2027` mobile engagement | 9 sessions in W | enough traffic; may never reach 10 |

---

## 7. Filed / posted this run

| action | where |
|---|---|
| pending note + timer line | #1912, #1969, #1926 |
| index-state note | #1636 (Makar Sankranti and Pongal 2027) |
| timers written | `/tmp/analyst-timers.txt`, 19 lines |
| issues filed | **none**: every finding is covered by an open issue (#1364, #1834, #1791, #1922, #1636, #1749, #1714, #124, #1920) |
