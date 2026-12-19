# Analyst report — 2026-12-19 run

**Windows.** W = 2026-11-19 → 2026-12-16 (28 days, last 3 excluded for GSC/GA4 lag). P = 2026-10-22 → 2026-11-18. Every number below was read from `/tmp/*.json`, `/tmp/measure/*.json` or `gh` in this run, unless marked "issue thread".
**Coverage.** GSC page mode 100% of 45,844 impressions (page rows sum 45,981; a page can appear under more than one URL form). GA4 landing × channel 100% of 1,231 sessions. GSC query exports are a **partial view: 18%** (`gsc-trend-query`, `gsc-query-page`); Google withholds the rest and it cannot be recovered. `truncated` is false on every file.
**Scope of this run.** Eight scores became scoreable on 2026-12-17..19 and none had been posted (their timers fired and queued, but the thread held only "pending" notes). All eight are posted this run, below. Nothing was posted twice.

---

## 0. Objective check — "move the 6–20 band into the top 5 on the ten highest-impression queries"

**The ten queries cannot be named** (the query view is 18% of impressions). Proxy: the ten highest-impression **pages** in W (position = the page's average across its queries).

| # | page | impr W | impr P | clicks W | CTR W | pos W | pos P | in top 5? |
|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | `/learn/gochar-2026-planetary-transits/` | 5,454 | 2,873 | 21 | 0.39% | 4.0 | 5.0 | **yes** (P: 5.0, at the edge) |
| 2 | `/learn/7th-lord-placement-marriage-guide/` | 5,089 | 1,478 | 75 | 1.47% | 6.9 | 7.3 | no |
| 3 | `/learn/jupiter-in-10th-house-career/` | 3,925 | 2,005 | 48 | 1.22% | 6.7 | 7.0 | no |
| 4 | `/learn/planets-in-7th-house-marriage/` | 2,477 | 1,305 | 19 | 0.77% | 6.6 | 6.8 | no |
| 5 | `/hi/rashifal` | 2,228 | 14 | 22 | 0.99% | **31.6** | 9.4 | no — a new arrival far outside the band (§4.1) |
| 6 | `/learn/sade-sati/` | 2,185 | 2,135 | 13 | 0.59% | 12.1 | 6.6 | no — see §3 (four-day excursion 11-27..11-30) |
| 7 | `/learn/debilitated-sun-career/` | 1,748 | 2,979 | 15 | 0.86% | 6.4 | 6.6 | no |
| 8 | `/learn/career-during-sade-sati/` | 1,650 | 1,308 | 38 | 2.30% | 5.3 | 5.4 | no (0.3 away) |
| 9 | `/learn/rahu-mahadasha-ketu-antardasha/` | 1,623 | 3,751 | 38 | 2.34% | 7.3 | 6.4 | no |
| 10 | `/muhurat/griha-pravesh` | 1,446 | 381 | 37 | 2.56% | 6.7 | 6.1 | no |

- Top-10 pages = **60.5%** of W page-row impressions (27,825 of 45,981). **1 of 10 is in the top 5** (gochar-2026). Impressions grew; position did not cross into the top 5 for the other nine. The quarter's lever is not moving on this proxy.

## 1. The 6–20 band — ranked by `band_opportunity` (W, page mode, `gsc-band.json`)

`gsc-band.json`: 102 pages at average position 6–20, emitted **31,541 of 45,981 impressions = 69%**; band clicks 423.

| rank | page | impr | clicks | CTR | pos | opportunity |
|---:|---|---:|---:|---:|---:|---:|
| 1 | `/learn/7th-lord-placement-marriage-guide/` | 5,089 | 75 | 1.47% | 6.9 | 230.3 |
| 2 | `/learn/jupiter-in-10th-house-career/` | 3,925 | 48 | 1.22% | 6.7 | 187.5 |
| 3 | `/learn/planets-in-7th-house-marriage/` | 2,477 | 19 | 0.77% | 6.6 | 129.6 |
| 4 | `/learn/sade-sati/` | 2,185 | 13 | 0.59% | 12.1 | 118.1 |
| 5 | `/learn/debilitated-sun-career/` | 1,748 | 15 | 0.86% | 6.4 | 89.9 |
| 6 | `/learn/panch-mahapurush-yoga/` | 1,180 | 9 | 0.76% | 7.6 | 61.8 |
| 7 | `/learn/rahu-mahadasha-ketu-antardasha/` | 1,623 | 38 | 2.34% | 7.3 | 59.4 |
| 8 | `/muhurat/griha-pravesh` | 1,446 | 37 | 2.56% | 6.7 | 49.8 |
| 9 | `/learn/saturn-in-10th-house-career/` | 1,167 | 27 | 2.31% | 6.5 | 43.0 |
| 10 | `/learn/rahu-in-vedic-astrology/` | 800 | 8 | 1.00% | 8.6 | 40.0 |

The remaining 92 band pages are in `/tmp/gsc-band.json`.

**CTR outliers** (band median CTR on pages ≥ 300 impressions = **1.18%**, n = 23). Pages below 60% of it (< 0.71%):

| page | impr | clicks | CTR | pos | reading |
|---|---:|---:|---:|---:|---|
| `/learn/sade-sati/` | 2,185 | 13 | 0.59% | 12.1 | position is the four-day excursion (§3); CTR at the recovered position 7–9 is not separable here |
| `/learn/guru-jupiter-in-vedic-astrology/` | 306 | 1 | 0.33% | 7.0 | small n (1 click) |

Outside the band: **gochar-2026 at position 4.0 has 0.39% CTR** (21 clicks on 5,454 impressions), the site's largest CTR gap at a top-5 position; tracked by #1922.

## 2. Post-ship scoring — issues closed with a `thesis:` and `metric:`

A window is clean when its start (W starts 2026-11-19) is on or after the deploy. Every issue scored today deployed on 2026-11-16..18, so W is clean for all eight.

**Misses and failures first.**

| issue | thesis | predicted | actual (W) | verdict | posted |
|---|---|---|---|---|---|
| **#1075** rahu-mahadasha-ketu-antardasha headings | naming effects/remedies lifts those queries | position ≤ 7.0 and ≥ 5 clicks | 7 rows, 138 impr, **4 clicks, position 8.62** (P 8.54). Head query 6.5 → **8.6 (guard ≤ 7.6 tripped)**. Page impressions 3,751 → 1,623, clicks 62 → 38 | **MISS**; guard tripped but the decline began 2026-11-15 (#1791), a day before the deploy, so not attributable | comment on #1075 |
| **#1074** `/panchang/{date}` titles | a date-correct snippet earns the click | ≥ 4.0% CTR on ≥ 150 impr | 536 impr, **2 clicks, 0.37%** (P 96 / 2 / 2.08%) | **MISS** (floor reached) | comment on #1074 |
| **#1073** jupiter-in-10th headings | headings lift the long-tail position | position ≤ 7.5 and ≥ 4 clicks | 80 rows, 1,137 impr, **6 clicks, position 7.77** (P 9.53). Guards held (page 6.7; CTR 1.22%) | **MISS** by 0.27 on position; clicks met; unattributable (site +54.8% impr) | comment on #1073 |
| **#1072** which-mahadasha-for-career section | the page with the rule ranks for the question | impr-weighted position ≤ 6.0 and ≥ 2 clicks | 68 impr, **0 clicks, position 8.82**; both queries are served by `rahu-mahadasha-career-problems`, not the page edited. Guard `vimshottari-dasha-explained` 7.2 → **11.0 (≤ 8.2 tripped)** | **MISS**; guard tripped | comment on #1072 |
| earlier misses (not re-posted) | | | | #835 MISS on clicks; #685, #508 INCONCLUSIVE; #518 MISS; #528 metric met / thesis not; #1066 MISS (city 30 events in W); #1093 MISS by 1 (email 1 event) | issue threads |

**Partial or blocked.**

| issue | reading | posted |
|---|---|---|
| **#1229** login / language / share events | `share` 23, `language_switched` 4 (met); **`login` absent from all 22 event names (not met in GA4)**; `subscribe_completed` split by `from_path` not measured (1 event, dimension unregistered, #1834). Server-side sign-ins (#1861) are a separate pending score | comment on #1229 |
| **#1226** `tool_submitted` ≥ 6 of 9 tools | `tool_submitted` = **260 events** in W, but the per-tool split is **unavailable** (`customEvent:tool` unregistered, HTTP 400). Not scoreable as written; blocked on #1834 | comment on #1226 |
| **#1068** GA4 vs server kundli ratio | GA4 `kundli_generated` 62 in 2026-11-19 → 12-16; collector `non_probe_dates` start 2026-11-24, so 5 GA4 days are unmarked. **Ratio not computable**; I did not divide `fresh_generations` (67) by GA4 | comment on #1068 |
| **#1071** (guard half only) | gochar-2026 position 5.0 → **4.0** (guard ≤ 7.2 met). Primary (gochar-2027 ≥ 300 impr at position ≤ 10) still pending; W reads 67 impr at 4.9 | comment on #1071 |

**Hits / met (earlier, not re-posted):** #553 (weak), #735 (`admin_sessions` = 0 on all 28 days of W this run), #570 (`cta_click` 35 events, `split_available` true), #1217 (matching 9, numerology 6, muhurat_searched 52, dosha_check 7), #1115 / #1205, #1277 / #1641, #1409 / #1408, #1692, #1436.

**The pattern in the four misses today:** all four are heading or title edits on pages that already ranked 6–9, and none moved the targeted queries' position by the amount predicted (best case #1073, 9.5 → 7.8). Site impressions rose +54.7% over the same windows, so every one of these pages grew in impressions without the edit being the cause. Heading edits have now missed their position target at #1075, #1073 and #1072. That is a measured result, and I do not read it as proof the lever never works: the three tests rest on 68 to 1,137 query impressions in an 18% view.

**Pending (one note already on each issue; timers re-written to `/tmp/analyst-timers.txt`, 17 lines).** Not rescored.

| issue | metric | scoreable from |
|---|---|---|
| #1065 index-status | ≥ 5 of 14 zero-impression URLs get impressions | 2026-12-20 |
| #1325 / #1322 / #1336 | griha-pravesh position ≤ 5.0 and CTR ≥ 5.9%; bounce ≤ 20% | 2026-12-22 |
| #1411 / #1416 `tool_error` | countable in GA4 | 2026-12-24 |
| #1430, #1070 | 7th-house pair; funnel (blocked on #1834) | 2026-12-25 |
| #1017 muhurat shareable URLs | | 2026-12-26 |
| #1600 / #1606 gochar-2026 CTR / gochar-2027 index | CTR ≥ 1.5% on ≥ 1,000 impr | 2026-12-30 |
| #1771 `q` stripped on pushState | `watch.q` = 0 over a window starting after 2026-12-09 | 2027-01-09 |
| #1861 server-side sign-ins | | 2027-01-15 |
| #1639, #1690 | impressions in a fixed window | 2027-01-31 |
| #1571 / #1071 primary | ≥ 300 impr at position ≤ 10 | 2027-02-28 |

(The timer for #1071's primary metric uses key `score-1071-primary`, because `score-1071` is already spent. The dates are carried from the 2026-12-16 report's pending table, not re-derived; I did not re-open each issue.)

**Not scoreable from GA4/GSC (grep or gate metrics):** #1178, #1324, the Manglik / festivals copy corrections, #959, #978, #990, #992, #993.

## 3. Confounds, before any delta

| confound | reading |
|---|---|
| Other ships in W | `git log origin/main --since=2026-11-19`: **481 commits**. Examples I could name from subjects: `/learn/rashifal-2027/` hub (#1925, 12-16), Hindi hub `/hi/learn/rashifal-2027/` (#1935, 12-17), gochar-2026 title/description (#1602, 11-29), gochar-2027 links (#1607). With this many concurrent ships, a site-level delta cannot be attributed to any one. |
| Seasonality | **Cannot be netted**: the repo's first commit is 2026-06-26, so there is no year-earlier window. `gochar-2026` (+2,581 impr) is a year-end topic; its rise is the calendar until shown otherwise. |
| Was the page reachable? | `llm-usage.json` (7 days to 2026-12-19): `http_5xx_total` 0, `fallbacks` 0. `verify-production.yml` last 30 runs (2026-12-14 → 12-18): **29 success, 1 cancelled, 0 failed**. |
| Mix effect in site position | Site daily position moved from 6.5–6.8 (12-08..12-10) to **11.2, 10.2, 10.6, 11.9, 10.5, 11.9 on 12-11..12-16** (`gsc-daily.json`). Cause: `/hi/rashifal` went from ≤ 19 impressions/day to **347, 358, 306, 355, 265, 417 on 12-11..12-16** at position ~28–35 (`gsc-page-daily.json`). A mix shift of low-ranked impressions, **not decay of ranking pages**. |
| `/learn/sade-sati/` 6.6 → 12.1 | Four-day excursion, not a steady loss. Daily position: 5.6–9.0 on 11-19..11-26, **15.0, 24.5, 25.8, 31.4 on 11-27..11-30**, then 4.3–10.7 on 12-01..12-16. |
| **Watch: non-Hindi impressions fell on the last three days** | Excluding `/hi/*`, daily impressions were 1,687–1,961 on 12-04..12-13 and **1,365, 1,284, 1,274 on 12-14..12-16** (−27% vs the 12-08..12-13 mean). Pages: gochar-2026 213 → 91/day, jupiter-10th 157 → 85, sade-sati 82 → 24, planets-in-7th 111 → 64, griha-pravesh 78 → 37. **Three days; GSC finality of the last days is not ruled out, and the first of the three is a Monday.** Not filed. The next run reads 12-17..12-19. If it persists, it is a decay finding. |
| Sample size | 600 clicks in W. Per-page clicks of 1–10 carry no conclusion; flagged where used. |

## 4. The owner's levers

### 4.1 Growth (W vs P)

| metric | W | P | change |
|---|---:|---:|---:|
| GA4 sessions (`ga4-trend.json`) | 1,231 | 787 | +444 (**+56.4%**) |
| GA4 active users | 1,025 | 666 | +359 (+53.9%) |
| GA4 new users | 1,028 | 661 | +367 (+55.5%) |
| GA4 engaged sessions | 452 | 338 | +114 (+33.7%) |
| GA4 engagement seconds / session | 90.7 | 105.7 | **−14.2%** |
| GSC impressions (page-row sum) | 45,981 | 29,715 | +16,266 (+54.7%) |
| GSC clicks (page-row sum) | 600 | 394 | +206 (+52.3%) |
| GSC CTR | 1.30% | 1.33% | flat |

| channel (GA4) | sessions W | sessions P | change | engaged W (P) | engaged rate W |
|---|---:|---:|---:|---:|---:|
| Organic Search | 760 | 481 | +58.0% | 397 (277) | 52.2% |
| Direct | 458 | 303 | +51.2% | **51 (59)** | **11.1%** |
| AI Assistant | 7 | 5 | +40.0% | 3 (2) | 42.9% |
| Unassigned / Organic Social / Referral | 3 / 1 / 1 | 1 / 0 / 0 | n too small | | |

- **Organic is the real growth** (+279 sessions, +120 engaged). **Direct grew +155 sessions while its engaged sessions fell 59 → 51 (−13.6%)**: Direct growth is not engagement.
- **Page groups driving the GSC change** (`gsc-trend-page.json`, impr W/P, clicks W/P): `/learn/*` 40,024 / 27,924 impr and 493 / 337 clicks (**87% of W impressions, 82% of clicks**); `/hi/*` 2,241 / 77 and 22 / 0; `/muhurat*` 1,818 / 470 and 52 / 25; `/panchang*` 536 / 96 and 2 / 2; `/festivals*` 222 / 281 and 0 / 0. Of the +16,266, `/learn` is +12,100 and `/hi/*` is +2,164. The biggest gainers: 7th-lord +3,611, gochar-2026 +2,581, `/hi/rashifal` +2,214, jupiter-10th +1,920, planets-in-7th +1,172, griha-pravesh +1,065. The biggest losers: rahu-mahadasha-ketu-antardasha −2,128, debilitated-sun-career −1,231.
- **Seasonal vs structural: not determined** (no year-earlier window).
- **Returning users** (user-days, not people; both windows `status: ok`, ≥ 50): W **110 user-days, 9.7% of 1,133** (`ga4-trend.json`; `ga4-daily.json` reads 10.1%); P 84 user-days, 11.3% of 745. **Share is down 1.6 points** while the count rose 84 → 110: the new-user inflow outgrew the return rate.
- **Discover:** `gsc-discover.json` total 0 clicks, 0 impressions on all 28 days. No day in W is explained by Discover.
- **Internal-traffic leak (#735):** `admin_sessions` = 0 on all 28 days.

**Days in `watch`** (`spikes` is empty; rule ≥ max(2 × median, median + 10, 15); median 40, bar 50 active users). From `ga4-anomalies.json`:

| date | active users | top source → landing | zero-engagement share | verdict |
|---|---:|---|---|---|
| 2026-12-05 | 62 | google / organic → `jupiter-in-10th-house-career` (5) | 15 of 45; Singapore 8, Indonesia 3, Vietnam 2 | mixed; the rest real readers; Discover = 0 that day, so it is search |
| 2026-12-06 | 52 | google / organic → `saturn-in-10th-house-career` (5) | engaged rate 37%, 93.6 s | looks like real readers |
| 2026-12-08 | 60 | Direct → `planets-in-7th-house-marriage` (5) | 20 of 55; Singapore 8, United States 7, China 3 | mixed; part automated |
| 2026-12-11 | 52 | google / organic → `7th-lord-placement-marriage-guide` (7) | **30 of 48; Singapore 16**, Cyprus 4, US 3 | **mostly automated** |
| 2026-12-15 | 67 | Direct → `7th-lord-placement-marriage-guide` (11, 0 engaged) | 18 of 56; Singapore 14 | mixed; the Direct landings on the 7th-lord and planets-in-7th pages are 21 sessions at 0 engagement |
| 2026-12-16 | 51 | google / organic → `7th-lord-placement-marriage-guide` (8) | 26 of 39; Singapore 12 | **mostly automated**; also bing / organic → `/learn/rashifal-2027/` 5 sessions, 0 engaged |

**Automated share of Direct** (`ga4-cohorts.json`, W only; no P cohort file, so no change can be netted): Chrome / desktop / **Singapore 167 sessions, 0 engaged**; Android WebView / mobile / **China 23, 0 engaged**; (not set) / desktop / (not set) 20, 0 engaged → **210 of 458 Direct sessions (45.9%)** in cohorts of ≥ 20 sessions at 0% engagement. A lower bound: 167 more Direct sessions sit in smaller cohorts and are not judged. Organic Search: 0 of 760 in zero-engagement cohorts. **Excluding the 210, Direct is 248 sessions with 51 engaged (20.6%).** None of this is growth. It is also why the two highest-impression pages show Direct sessions at 0 engagement.

### 4.2 Where time is spent (`ga4.json`, landing folded for query string and trailing slash; `verify-first.json`; W)

| landing group | sessions | engaged | engaged rate | engagement s / session |
|---|---:|---:|---:|---:|
| `/learn/*` (86 landings) | 920 (74.8% of 1,230) | 289 | **31.4%** | 83 |
| `/muhurat*` | 73 | 49 | **67.1%** | 57 |
| `/` | 73 | 44 | 60.3% | **244** |
| `/hi/*` | 17 | 8 | 47.1% | 38 |
| other tools and pages | 147 | 62 | 42.2% | 86 |

Top landings by engaged sessions (`verify-first.json`): `/` (44 of 73, 244 s), `/muhurat/griha-pravesh` (38 of 53, 72%, 64 s), `7th-lord-placement-marriage-guide` (37 of 108, 34%, 73 s), `jupiter-in-10th-house-career` (27 of 56, 95 s), `career-during-sade-sati` (24 of 45, **210 s**), `rahu-mahadasha-ketu-antardasha` (19 of 44, 111 s). Low-yield landings with volume: `planets-in-7th-house-marriage` (49 sessions, 10 engaged, 16 s/session; 33 are Direct with 2 engaged), `gochar-2026-planetary-transits` (41 sessions, 7 engaged; 23 Direct, 0 engaged).

**Tool funnels** (events in W, `ga4-events.json`; not additive across events):

| step | count | note |
|---|---:|---|
| `tool_submitted` | 260 | per-tool split **unavailable** (`customEvent:tool` unregistered, #1834) |
| `ask_answered` | 117 | |
| `kundli_generated` | 62 | server count in §5 |
| `muhurat_searched` | 52 | `/muhurat/griha-pravesh` is the best tool-conversion landing named in the last report; not recomputed this run |
| `cta_click` | 35 | top: `chronic-health-issues-kundli` → `/` 5, `name-numerology-explained` → `/numerology` 4 |
| `share` | 23 | |
| `matching_completed` / `numerology_completed` / `dosha_check_completed` | 9 / 6 / 7 | |
| `language_switched` / `subscribe_completed` / `tool_error` | 4 / 1 / 1 | |
| `login` | **absent** | #1861 counts it server-side |

**Short-stay landings, classed** (`ga4-journeys.json` events; `ga4.json` Organic rows on the same landing): the zero-engagement Direct sessions on `planets-in-7th-house-marriage` carry `scroll` only (3 sessions); `gochar-2026` `scroll` (1); `rahu-in-vedic-astrology` `scroll` (4); `gochar-2027` and `shukra-venus-in-vedic-astrology` have **no event rows**. The same landings engage their Organic visitors: planets-in-7th 8 of 16, gochar-2026 7 of 18, 7th-lord 37 of 88, rahu-in-vedic 6 of 9 (shukra: 4 sessions, 0 engaged, too small). So these are **bad-intent / automated, not broken pages**.

### 4.3 Errors per route

| source | reading |
|---|---|
| `llm-usage.json` (7 days, window to 2026-12-19) | 137 calls, 81 cache hits (**59%**), **0 fallbacks**, **0 HTTP 5xx** (6 of 7 days recorded) |
| by route | `natal` 75 calls, 74% hits, ~6,669 tokens per measured call; `ask` 28 calls, **0% hits**, ~2,006 tokens/call; `rashifal` 25 calls, 84% hits, ~4,361 tokens/measured call; `today` 4 (25%); `dasha_deep_dive` 4 (75%); `matching` 1 (0%) |
| token ceiling | `peak_day_measured_tokens` **172,741** on 2026-12-15; the file now also reports `peak_day_model_tokens` **87,939** (`openai/gpt-oss-20b`, the same day). The 8× gap between `peak_day_tokens` (21,083) and `peak_day_measured_tokens` (172,741) is **still undefined in the file**; the new per-model peak does not explain it. 87,939 is 44% of the ~200,000 TPD ceiling in `CLAUDE.md` for one model. No fallback occurred |
| `verify-production.yml` | last 30 runs 2026-12-14 → 12-18: 29 success, 1 cancelled, 0 failed |
| tracking issue | none needed: zero errors and zero fallbacks measured |

### 4.4 Search demand

**Coverage caveat: the query exports are 18% of impressions; every statement is about the visible share only.** Pages named below exist; no new page is proposed.

| theme (visible queries, W) | impressions | position | existing page | observation |
|---|---:|---:|---|---|
| `rashifal` 783, `aaj ka rashifal` 545, `today rashifal` 143, `आज का राशिफल` 94, `rashifal today` 85, `राशिफल` 63, `rashi bhavishya` 56 | **1,769** | **24.8–47.0** | `/hi/rashifal` (and `/rashifal`) | the largest visible demand cluster, all new this window (P: 0). `/hi/rashifal` earned 22 clicks on 2,228 impressions at position 31.6. English `/rashifal` is in the band at 7.6 on 147 impressions. `/hi/` URL structure is #124 |
| `jupiter in 10th house` 321, `guru in 10th house` 128, `jupiter 10th house` 75 | 524 | 7.8–8.7 | `jupiter-in-10th-house-career` | position 11.0 → 7.8 on the head term (P 116 impr) |
| `sun debilitated in which sign` 90, `sun is debilitated in which sign` 51 | 141 | 7.7 / 7.0 | `debilitated-sun-career` | impressions fell from 338 and 149 (P); #835's thesis |
| `rahu mahadasha ketu antardasha` 118 (+ effects 53) | 171 | 8.6 / 8.0 | `rahu-mahadasha-ketu-antardasha` | head query 397 → 118 impressions, 6.5 → 8.6 (#1075, #1791) |
| `which mahadasha is best for career` 58 | 58 | 8.6 | `rahu-mahadasha-career-problems` | served by a page other than the one #1072 edited |
| `7th house lord saturn in 12th house spouse` 94, `7th lord` 75, `7th lord in 7th house spouse meeting` 55 | 224 | 7.4–9.1 | `7th-lord-placement-marriage-guide` | new this window |
| `aries sade sati start and end date` 53 | 53 | 10.2 | `sade-sati` | |
| `moon gochar 2026` 52 | 52 | 9.5 | `gochar-2026-planetary-transits` | |
| `bhagya chart` 57 | 57 | 5.0 | `/` | brand |
| `yes` (non-topical) 107 | 107 | 3.5 | `gochar-2026` and other pages | **not demand**; the 18% view cannot net it out of gochar-2026's 5,454 |

- **Queries with no page: not determinable.** Every row of `gsc-query-page.json` has a serving page by construction; none of the top 22 queries is served by an off-topic page except `yes`.
- **Risers in position:** `vimshottari-dasha-explained` 7.2 → 11.0 (437 impr; head query `vimshottari dasha` position 49.3), `manglik-dosh` 6.5 → 8.7 (594 impr), `numerology` 6.2 → 7.8 (377 impr), `sade-sati` (§3).

### 4.5 Content opportunities (time-bound; dates from `festivals.py` via `festivals_for_date()`, queried this run for 2026-12-19 → 2027-02-13)

The registry returns exactly four dated entries (five rows; two on 2027-01-15). My accessor did not return their names, so I matched them by date to the pages of the same slug from the 2026-12-16 report.

| festival (matched by date) | date (registry) | page | index status (`index-status.json`, 2026-12-19T00:29Z) | days from today |
|---|---|---|---|---:|
| Gita Jayanti | 2026-12-20 | `/learn/gita-jayanti-2026/` | **"Discovered - currently not indexed"**, no crawl | 1 |
| Dattatreya Jayanti | 2026-12-23 | `/learn/dattatreya-jayanti-2026/` | **"Discovered - currently not indexed"** | 4 |
| Makar Sankranti / Pongal (2 entries) | 2027-01-15 | `/learn/makar-sankranti-2027/` | **"Discovered - currently not indexed"** | 27 |
| Vasant Panchami | 2027-02-11 | `/learn/vasant-panchami-2027/` | indexed, crawled 2026-12-12; **17 impr** in W | 54 |

- The first two fall before a Googlebot visit is likely; they will probably pass unseen by search this year. The pages exist; the missing step is a request for indexing, which the loop's URL Inspection access cannot submit. (Since 2026-12-16 their status moved from "URL is unknown to Google" to "Discovered", so Google has found the URLs.)
- **Annual pages whose year is ending:** `gochar-2026` (5,454 impr, position 4.0) ends with the year; `gochar-2027-planetary-transits` has **67 impr at position 4.9** in W. `/learn/rashifal-2027/` is indexed (crawled 2026-12-16, 0 impressions yet); `/hi/learn/rashifal-2027/` is "URL is unknown to Google" and is first in `request_indexing`. `griha-pravesh-muhurat-2026-2027` is "Crawled - currently not indexed" with a crawl dated 2026-08-11.

### 4.6 Index status (`index-status.json`, generated 2026-12-19T00:29Z; 237 of 237 inspected, 0 errors, 237 of 2,000 daily calls)

| | count |
|---|---:|
| Submitted and indexed | **197** |
| Crawled - currently not indexed | 20 |
| Discovered - currently not indexed | 12 |
| URL is unknown to Google | 8 |
| not indexed, total | **40** |
| `stale_in_index` true | 121 |
| canonical mismatch / blocked | 0 / 0 |

- **Not indexed and lost their impressions** (P > 0, W = 0; `gsc-trend-page.json`): `ashwini-nakshatra` 88 → 0, `dhana-yoga-wealth-combinations` 28 → 0, `marriage-delayed` 22 → 0, `rahu-remedies` 15 → 0, `ketu-remedies` 14 → 0, `santan-prapti-children-in-kundli` 14 → 0, `chandra-moon-in-vedic-astrology` 13 → 0, `punarvasu-nakshatra` 12 → 0, `surya-sun-in-vedic-astrology` 11 → 0, `hasta-nakshatra` 10 → 0, `mrigashira-nakshatra` 9 → 0. All are "Crawled - currently not indexed". `venus-remedies` is "Crawled - currently not indexed" yet shows 57 impressions in W.
- **Core pages:** `/panchang`, `/muhurat` and `/dasha` read **"Discovered - currently not indexed"** (previously "URL is unknown to Google"); #1714 tracks them. `/panchang` had 5 sessions landing from google / organic on 2026-12-05 (`ga4-anomalies.json`), so the inspected URL form may differ from the one Google serves; I did not resolve that.
- **`stale: 121` overstates real staleness:** 91 pages share `changed_at` 2026-12-15T18:38:56Z and another 91 share 2026-11-23T04:36:21Z, a sitewide commit each time. Real content edits are not separable in this file.

### 4.7 The five exports wired 2026-12-08 (each present this run)

| export | reading |
|---|---|
| `gsc-query-page.json` (#1432) | 1,794 rows, **18%** coverage; serving page shown in §4.4. Top visible query `rashifal` (771 impr in this file) is served by `/hi/rashifal` at 26.9 |
| `gsc-page-daily.json` (#953) | 140 pages, coverage 100%; used to explain `/hi/rashifal`, sade-sati and the late-window drop (§3). `watchlist: null` |
| `ga4-page-locations.json` (#1237) | **507 of 5,715 events (8.9%)** carry a query string. Watched: **`q` 151 events (all on `/ask`)**, `city` 30 (28 `/panchang`, 1 `/`, 1 `/muhurat`), `email` 1 (`/`), `token` 0. The export has **no date**, and W starts 2026-11-19, before the 2026-12-09 `q` fix (#1773), so `q` = 151 is **not** a verdict on it. The first clean window is the one starting 2026-12-10 (timer on #1771) |
| `ga4-journeys.json` (#1534) | 54 landings, 138 rows; tool / event_type / mode splits **unavailable** (unregistered custom dimensions, #1834) |
| `ga4-cohorts.json` (#1364) | 180 cohorts, coverage 100%; automated share in §4.1 |

## 5. Funnel (landing → form → result → second page)

| step | reading (W) |
|---|---|
| Landing → tool submit | `tool_submitted` 260 events; landing-level step-through was read last run at homepage 46%, griha-pravesh 48%, `/learn` 3.0%; **not recomputed this run** |
| Submit → result | `kundli_generated` 62; `muhurat_searched` 52; matching 9, numerology 6, dosha 7 |
| Server-side check | `kundli-submissions.json` (window 2026-11-22 → 12-19, today partial): 67 fresh generations over all known days; 63 non-probe on `non_probe_dates` 2026-11-24 → 12-18 (25 days); **not comparable to GA4's 62** (§2, #1068) |

## 6. What I could not determine, and the one measurement that would settle each

| gap | why | the measurement |
|---|---|---|
| **The ten highest-impression queries** | query export is 18% of impressions | none available: Google withholds the remainder. Page proxy used in §0 |
| **#1068 GA4 vs server kundli ratio** | GA4 window starts 2026-11-19; marked non-probe dates start 2026-11-24 | a GA4 events window whose every date is in `non_probe_dates` |
| **Per-tool funnel (#1070, #1226)** | `customEvent:tool` / `event_type` / `mode` unregistered (HTTP 400) | registering the custom dimensions in GA4 Admin (owner step, #1834) |
| **Whether `q` / `city` / `email` leaks persist** | `ga4-page-locations.json` has no date and W starts before the fixes | the same export over a window starting after 2026-12-10 (timer on #1771) |
| **Seasonal vs structural** | no year-earlier window; repo begins 2026-06-26 | not obtainable |
| **Whether the last-three-days impression drop is real** (§3) | 3 days, finality not ruled out | the same export in the next run |
| **Which gochar-2026 query lost its clicks** | the page's visible queries are a small share of its impressions | none available (#1922) |
| **Real `stale_in_index` count** | `changed_at` is a sitewide timestamp for 91 + 91 pages | a content-only change time per page |
| **GA4 `login` vs sign-ins** | GA4 has no `login` event | `measurements/signins.json` (#1861) |
| **Names of the registry's festivals** | `festivals_for_date()` returned entries whose name field my accessor did not read | read `festivals.py` directly, name field |
| **Discover** | `gsc-discover.json` reads 0 for all 28 days | n/a: a zero is a measurement here |

**Gaps present in the last three reports** (2026-12-14, 12-15, 12-16): ten-queries (structural), seasonality (structural), #1226 per-tool split (**open #1834**), automated Direct (**open #1364**), `page_location` date split (**open #1237 / #1448**, timered on #1771). Each is structural or already has an open issue, so **no new gap issue is filed**. The token-peak gap from the 12-16 report is only partly narrowed: the file now carries a per-model peak, but still does not define `peak_day_tokens` versus `peak_day_measured_tokens`.

## 7. Actions taken this run

| action | where |
|---|---|
| Scored once: **#1075 MISS (guard tripped, decline predates the deploy)**, **#1074 MISS**, **#1073 MISS (clicks met)**, **#1072 MISS (guard tripped)** | one comment each |
| Scored once: **#1229 PARTIAL**, **#1226 cannot be scored (blocked on #1834)**, **#1068 ratio not computable**, **#1071 guard met (primary pending)** | one comment each |
| Timers: 17 pending scores written | `/tmp/analyst-timers.txt` (keys `score-<n>`, idempotent; #1071 primary under `score-1071-primary`) |
| Not posted (already on record): #1066, #1093, #528, #685, #508, #835, #553, #735, #1436 and every pending note | issue threads |
| Not filed (no action beyond what is open): `/hi/rashifal` demand (1,769 visible impressions at 24.8–47.0, 22 clicks on 2,228 page impressions) — named in §4.4 for `discover` / product-manager, URL structure is #124. Decay of `rahu-mahadasha-ketu-antardasha` is #1791. The late-window drop (§3) is a watch item, not a finding | |
