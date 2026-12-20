# Analyst report — 2026-12-20 run

**Windows.** W = 2026-11-19 → 2026-12-16 (28 days). P = 2026-10-22 → 2026-11-18. The GSC and GA4 files in `/tmp` were fetched 2026-12-19 23:42Z, so **W is the same window the 2026-12-19 report read, and every GSC and GA4 figure below is the same data**. They are repeated, not new. New this run: `index-status.json` (generated 2026-12-20T00:07Z), `llm-usage.json` (2026-12-19T23:42Z), `kundli-submissions.json`, and one score (#1065).
**Coverage.** GSC page mode 100% of 45,844 impressions (page rows sum 45,981). GA4 landing × channel 100% of 1,231 sessions. GSC query exports are a **partial view: 18%** (`gsc-trend-query`, `gsc-query-page`). `truncated` is false on every file read.
**Consequence of the repeated window.** The last report's watch item (non-Hindi impressions down on the last three days) **cannot be resolved this run**: W still ends 12-16. The fetch that ends 12-17 or later is the next chance.

---

## 0. Objective check — "move the 6–20 band into the top 5 on the ten highest-impression queries"

The ten queries cannot be named (query view = 18% of impressions). Proxy: the ten highest-impression **pages** in W (`gsc-all.json`; page position = average across its queries).

| # | page | impr W | impr P | clicks W | CTR W | pos W | pos P |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | gochar-2026-planetary-transits | 5,454 | 2,873 | 21 | 0.39% | **4.0** | 5.0 |
| 2 | 7th-lord-placement-marriage-guide | 5,089 | 1,478 | 75 | 1.47% | 6.9 | 7.3 |
| 3 | jupiter-in-10th-house-career | 3,925 | 2,005 | 48 | 1.22% | 6.7 | 7.0 |
| 4 | planets-in-7th-house-marriage | 2,477 | 1,305 | 19 | 0.77% | 6.6 | 6.8 |
| 5 | /hi/rashifal | 2,228 | 14 | 22 | 0.99% | 31.6 | 9.4 |
| 6 | sade-sati | 2,185 | 2,135 | 13 | 0.59% | 12.1 | 6.6 |
| 7 | debilitated-sun-career | 1,748 | 2,979 | 15 | 0.86% | 6.4 | 6.6 |
| 8 | career-during-sade-sati | 1,650 | 1,308 | 38 | 2.30% | 5.3 | 5.4 |
| 9 | rahu-mahadasha-ketu-antardasha | 1,623 | 3,751 | 38 | 2.34% | 7.3 | 6.4 |
| 10 | muhurat/griha-pravesh | 1,446 | 381 | 37 | 2.56% | 6.7 | 6.1 |

- **1 of 10 is in the top 5** (gochar-2026). Impressions grew on most; position did not cross into the top 5 for the other nine. Unchanged from the 12-19 read, because it is the same window.

## 1. The 6–20 band (W, page mode, `gsc-band.json`)

102 pages at average position 6–20; emitted **31,541 of 45,981 impressions (69%)**; band clicks = sum of the rows (423 per the 12-19 report; I did not re-sum them this run).

| rank | page | impr | clicks | CTR | pos | opportunity |
|---:|---|---:|---:|---:|---:|---:|
| 1 | 7th-lord-placement-marriage-guide | 5,089 | 75 | 1.47% | 6.9 | 230.3 |
| 2 | jupiter-in-10th-house-career | 3,925 | 48 | 1.22% | 6.7 | 187.5 |
| 3 | planets-in-7th-house-marriage | 2,477 | 19 | 0.77% | 6.6 | 129.6 |
| 4 | sade-sati | 2,185 | 13 | 0.59% | 12.1 | 118.1 |
| 5 | debilitated-sun-career | 1,748 | 15 | 0.86% | 6.4 | 89.9 |
| 6 | panch-mahapurush-yoga | 1,180 | 9 | 0.76% | 7.6 | 61.8 |
| 7 | rahu-mahadasha-ketu-antardasha | 1,623 | 38 | 2.34% | 7.3 | 59.4 |
| 8 | muhurat/griha-pravesh | 1,446 | 37 | 2.56% | 6.7 | 49.8 |
| 9 | saturn-in-10th-house-career | 1,167 | 27 | 2.31% | 6.5 | 43.0 |
| 10 | rahu-in-vedic-astrology | 800 | 8 | 1.00% | 8.6 | 40.0 |

**CTR outliers.** Band pages with the most impressions and lowest CTR: `planets-in-7th-house-marriage` 0.77% at 6.6 (2,477 impr), `panch-mahapurush-yoga` 0.76% at 7.6 (1,180), `debilitated-sun-career` 0.86% at 6.4 (1,748). Outside the band, **`gochar-2026` at position 4.0 has 0.39% CTR** (21 clicks on 5,454 impr), the largest CTR gap at a top-5 position; tracked by #1922 (open). Compare `career-during-sade-sati` 2.30% at 5.3 and `chronic-health-issues-kundli` 2.99% at 4.7.

## 2. Post-ship scoring

A window is clean when it starts on or after the deploy. **Scored this run (one comment):**

| issue | thesis | predicted | actual (W) | verdict |
|---|---|---|---|---|
| **#1065** index-status + request-indexing list (deploy PR #1264, 2026-11-19) | requesting indexing recovers impressions on pages that show none | ≥ 5 of the 14 non-panchang zero-impression sitemap URLs show impressions | the issue does not name all 14; reconstructed from the baseline file (`measurements/gsc-all.json` at `432e0bc7`, 2026-10-16..11-12) it is **15 URLs with zero impressions; 4 now have some** (`career-not-progressing` 66; `/rashifal/virgo` 1; `/rashifal/capricorn` 1; `/hi/rashifal/sagittarius` 1). `/muhurat`, `/dasha`, `/panchang` still 0 and not indexed | **MISS** (4 < 5; the same for 14 or 15). **Not a verdict on the thesis**: no evidence the owner's manual "Request indexing" clicks happened, site impressions +54.7%, many concurrent ships. Second half of the metric (median crawl lag) **not computed**: `changed_at` is a sitewide commit time for 91 + 91 pages |

**Already on record, not re-posted (from the 2026-12-19 report and issue threads; not re-measured, the window is unchanged):** misses #1075, #1074, #1073, #1072 (all heading or title edits on pages already at 6–9; none reached its position target); #835, #518, #1066, #1093 misses; #1229 partial; #1226 blocked on #1834; #1068 ratio not computable; #1071 guard met, primary pending. Nothing was scored twice.

**Pending** (verified in each issue thread this run, one note already on each; timers re-written to `/tmp/analyst-timers.txt`, 16 lines, nothing re-scored):

| issue | scoreable from |
|---|---|
| #1325, #1322, #1336 | 2026-12-22 |
| #1411, #1416 | 2026-12-24 |
| #1430, #1070 | 2026-12-25 |
| #1017 (thread carries two dates, 12-22 and 12-26; the later note says 12-26) | 2026-12-26 |
| #1600, #1606 | 2026-12-30 |
| #1771 | 2027-01-09 |
| #1861 | 2027-01-15 |
| #1639, #1690 | 2027-01-31 |
| #1571 and #1071 primary (key `score-1071-primary`) | 2027-02-28 |

## 3. Confounds, before any delta

| confound | reading |
|---|---|
| Other ships | `git log origin/main --since=2026-11-19`: **511 commits** (this run's count; the 12-19 report said 481). Recent: Rashifal 2027 hub and Hindi hub (#1925, #1935), 2027 festival pages, tool-page and `/learn` title shortening (#1982, #1985), homepage Yearly card link (#1999, #2003). A site-level delta cannot be attributed to any one. |
| Seasonality | Cannot be netted: no year-earlier window (repo begins 2026-06-26). `gochar-2026` (+2,581 impr) is a year-end topic. |
| Was the page reachable? | `llm-usage.json` (7 days, 2026-12-13 → 12-19): `http_5xx_total` 0, `fallbacks` 0, 7 of 7 days recorded. `verify-production.yml`, last 30 runs (2026-12-18 18:10Z → 12-19 20:48Z): **29 success, 1 cancelled, 0 failed**. |
| Site position mix | Site daily position 6.5–6.8 on 12-08..12-10, then **11.2, 10.2, 10.6, 11.9, 10.5, 11.9 on 12-11..12-16** (`gsc-daily.json`). Cause: `/hi/rashifal` went from ≤ 19 impressions/day to **347, 358, 306, 355, 265, 417** at position 27–35 (`gsc-page-daily.json`). A mix shift of low-ranked impressions, **not decay**. |
| `sade-sati` 6.6 → 12.1 | Four-day excursion: daily position 5.6–9.0 on 11-19..11-26, **15.0, 24.5, 25.8, 31.4 on 11-27..11-30**, then 4.3–10.7. |
| **Watch (unresolved)** | Excluding `/hi/*`, daily impressions were 1,687–1,961 on 12-04..12-13 and **1,365, 1,284, 1,274 on 12-14..12-16** (re-summed this run from `gsc-page-daily.json`; same as the 12-19 read). Three days, GSC finality not ruled out. Not filed. A window ending after 12-16 settles it. |
| Sample size | 600 clicks in W; per-page clicks of 1–10 carry no conclusion. |

## 4. The owner's levers

### 4.1 Growth (W vs P; `ga4-trend.json`, `gsc-trend-page.json`)

| metric | W | P | change |
|---|---:|---:|---:|
| GA4 sessions | 1,231 | 787 | +444 (**+56.4%**) |
| GA4 active users | 1,025 | 666 | +53.9% |
| GA4 new users | 1,028 | 661 | +55.5% |
| GA4 engaged sessions | 452 | 338 | +33.7% |
| GA4 engagement s / session | 90.7 | 105.7 | **−14.2%** (111,623 / 1,231 vs 83,189 / 787) |
| GSC impressions (page-row sum) | 45,981 | 29,715 | +54.7% |
| GSC clicks (page-row sum) | 600 | 394 | +52.3% |
| GSC CTR | 1.30% | 1.33% | flat |

| channel (GA4) | sessions W | P | change | engaged W (P) | engaged rate W |
|---|---:|---:|---:|---:|---:|
| Organic Search | 760 | 481 | +58.0% | 397 (277) | 52.2% |
| Direct | 458 | 303 | +51.2% | **51 (59)** | **11.1%** |
| AI Assistant | 7 | 5 | +40% | 3 (2) | 42.9% |
| Unassigned / Organic Social / Referral | 3 / 1 / 1 | 1 / 0 / 0 | too small | | |

- **Organic is the real growth** (+279 sessions, +120 engaged). **Direct grew +155 sessions while its engaged sessions fell 59 → 51.**
- **Page groups** (impressions W/P; clicks W/P): `/learn/*` 40,024 / 27,924 and 493 / 337 (87% of W impressions, 82% of clicks); `/hi/*` 2,241 / 77 and 22 / 0; `/muhurat*` 1,818 / 470 and 52 / 25; `/panchang*` 536 / 96 and 2 / 2; `/festivals` 222 / 281 and 0 / 0. Biggest gainers: 7th-lord +3,611, gochar-2026 +2,581, `/hi/rashifal` +2,214, jupiter-10th +1,920, planets-in-7th +1,172, griha-pravesh +1,065. Biggest losers: rahu-mahadasha-ketu-antardasha −2,128 (#1791, open), debilitated-sun-career −1,231.
- **Seasonal vs structural: not determined.**
- **Returning users** (user-days, not people; both windows `status: ok`, ≥ 50): W **110 user-days, 9.7% of 1,133**; P 84, 11.3% of 745; **share down 1.6 points** (`ga4-daily.json` reads 10.1% for W). The new-user inflow outgrew the return rate.
- **Discover:** 0 clicks, 0 impressions on all 28 days. No day is explained by Discover.
- **Internal-traffic leak (#735):** `admin_sessions` = 0 on all 28 days.

**`spikes` is empty; `watch` days** (median 40, bar 50 active users; `ga4-anomalies.json`): only **2026-12-15** (67 users) is returned in `watch` in this file's first entry (top source Direct → `7th-lord-placement-marriage-guide`, 11 sessions at 0 engagement; 18 of 56 sessions with zero engagement, 14 of them Chrome / desktop / Singapore; the rest look like real readers). The 12-19 report listed six watch days (12-05, 06, 08, 11, 15, 16); I read only the first entry of the file this run, so the other five are **not re-verified here**.

**Automated share of Direct** (`ga4-cohorts.json`, W only; no P cohort file, so no change is netted): Chrome / desktop / **Singapore 167 sessions, 0 engaged**; Android WebView / mobile / **China 23, 0**; (not set) / desktop / (not set) 20, 0 → **210 of 458 Direct sessions (45.9%)** in cohorts of ≥ 20 sessions at 0% engagement, a lower bound (167 more sit in smaller cohorts). Organic Search: 0 of 760. **Excluding the 210, Direct is 248 sessions with 51 engaged (20.6%).** None of that is growth. #1364 (open) is the issue for this.

### 4.2 Where time is spent (`ga4.json` folded for query string and trailing slash; `verify-first.json`; W)

| landing | sessions | engaged | engaged rate | avg engagement s per engaged session |
|---|---:|---:|---:|---:|
| `/` | 73 | 44 | 60% | 404 (verify-first: 244 per session) |
| `/muhurat/griha-pravesh` | 53 | 38 | 72% | 90 (64 per session) |
| 7th-lord-placement-marriage-guide | 108 | 37 | 34% | 212 (73) |
| jupiter-in-10th-house-career | 56 | 27 | 48% | 197 (95) |
| career-during-sade-sati | 45 | 24 | 53% | 393 (210) |
| rahu-mahadasha-ketu-antardasha | 44 | 19 | 43% | 256 (111) |
| planets-in-7th-house-marriage | 49 | 10 | **20%** | 79 |
| gochar-2026-planetary-transits | 41 | 7 | **17%** | 133 |

- The two highest-volume `/learn` landings convert worst: `planets-in-7th-house-marriage` (33 of its 49 sessions are Direct, 2 engaged) and `gochar-2026` (21 Direct, 0 engaged). Their Organic visitors engage at the site norm, so these are automated or bad-intent Direct visits rather than broken pages. I did not re-check the `ga4-journeys.json` event rows for them this run.
- **Tool funnels** (events in W, `ga4-events.json`; not additive): `tool_submitted` 260 (per-tool split **unavailable**, #1834 open); `ask_answered` 117; `kundli_generated` 62; `muhurat_searched` 52; `cta_click` 35 (top: `chronic-health-issues-kundli` → `/` 5, `name-numerology-explained` → `/numerology` 4); `share` 23; matching 9 / numerology 6 / dosha 7; `subscribe_completed` 1; `tool_error` 1; **`login` absent from all 22 event names**.

### 4.3 Errors per route (`llm-usage.json`, 7 days 2026-12-13 → 12-19)

| route | calls | cache hits | hit rate | tokens per measured call |
|---|---:|---:|---:|---:|
| natal | 104 | 84 | 80% | 6,672 |
| rashifal | 29 | 25 | 86% | 4,361 |
| ask | 28 | 0 | **0%** | 2,006 |
| today | 4 | 1 | 25% | 1,979 |
| dasha_deep_dive | 4 | 3 | 75% | 1,504 |
| matching | 1 | 0 | 0% | 1,884 |
| **total** | **170** | **113** | **66%** | |

- **0 fallbacks, 0 HTTP 5xx** (7 of 7 days recorded). Tokens: 504,263 in / 60,623 out. `peak_day_measured_tokens` **172,741** on 2026-12-15; `peak_day_model_tokens` 87,939 (`openai/gpt-oss-20b`, same day) = 44% of the ~200,000 TPD ceiling in `CLAUDE.md` for one model. `peak_day_tokens` (21,083) vs `peak_day_measured_tokens` is an 8× gap the file does not define. No fallback occurred.
- `verify-production.yml`: 29 success, 1 cancelled, 0 failed in the last 30. **No tracking issue is needed: zero errors measured.**

### 4.4 Search demand (visible query share only, 18% of impressions; W; pages named exist)

| theme | impressions | position | existing page | note |
|---|---:|---:|---|---|
| `rashifal`, `aaj ka rashifal`, `today rashifal`, `आज का राशिफल`, `rashifal today`, `राशिफल`, `rashi bhavishya` | **~1,769** (783 + 545 + 143 + 94 + 85 + 63 + 56) | 24.8–47.0 | `/hi/rashifal`, `/rashifal` | largest visible cluster, all new in W (P: 0). `/hi/rashifal`: 22 clicks on 2,228 impr at 31.6. URL structure is #124 (open). #1920 (Rashifal 2027 hub) is open |
| `jupiter in 10th house`, `guru in 10th house`, `jupiter 10th house` | 524 | 7.8–8.7 | jupiter-in-10th-house-career | |
| `sun debilitated in which sign` (2 forms) | 141 | 7.0–7.7 | debilitated-sun-career | |
| `rahu mahadasha ketu antardasha` (+ effects) | 171 | 8.0–8.6 | rahu-mahadasha-ketu-antardasha | head query 6.5 → 8.6, impressions 397 → 118 (#1075, #1791) |
| `7th house lord saturn in 12th house spouse`, `7th lord`, `7th lord in 7th house spouse meeting` | 224 | 7.4–9.1 | 7th-lord-placement-marriage-guide | new in W |
| `yes` | 107 | 3.5 | gochar-2026 and others | **not demand**; the 18% view cannot net it out of gochar-2026's 5,454 |

(The counts in this table are carried from the same-window 12-19 report and spot-checked only for the `rashifal` cluster against `gsc-trend-query.json`: `rashifal` 783 and `aaj ka rashifal` 545 match. The rest were not re-summed this run.)

- **Queries with no page:** not determinable: every row of `gsc-query-page.json` has a serving page by construction.
- **Position fallers** (`gsc-trend-page.json`, impr ≥ 100 now and ≥ 50 before): `vimshottari-dasha-explained` 7.2 → 11.0, `kaal-sarp-dosh` 5.6 → 8.3, `manglik-dosh` 6.5 → 8.7, `numerology` 6.2 → 7.8, `magha-nakshatra` 7.4 → 8.7, `rahu-in-vedic-astrology` 7.7 → 8.6.

### 4.5 Content opportunities (dates read this run from `festival_registry.py`; index status from `index-status.json`, 2026-12-20T00:07Z)

| festival | date | page | index status | days from today |
|---|---|---|---|---:|
| Gita Jayanti (Mokshada Ekadashi) | **2026-12-20** | `/learn/gita-jayanti-2026/` | Discovered - currently not indexed, no crawl | **0 (today)** |
| Dattatreya Jayanti (Margashirsha Purnima) | 2026-12-23 | `/learn/dattatreya-jayanti-2026/` | Discovered - currently not indexed | 3 |
| Makar Sankranti and Pongal | 2027-01-15 | `/learn/makar-sankranti-2027/` | Discovered - currently not indexed | 26 |
| Vasant Panchami | 2027-02-11 | `/learn/vasant-panchami-2027/` | indexed, crawled 2026-12-12; 17 impr in W | 53 |
| Maha Shivratri (outside the 6–8 week window) | 2027-03-06 | `/learn/maha-shivratri-2027/` | indexed; 2 impr in W | 76 |

- Gita Jayanti and Dattatreya Jayanti will likely pass unseen by search this year: Google has found the URLs but not fetched them. The loop's URL Inspection access cannot submit a request.
- **Annual pages whose year is ending:** `gochar-2026` (5,454 impr, position 4.0); `gochar-2027-planetary-transits` is indexed (crawled 2026-12-13) with **67 impr** in W. `/learn/rashifal-2027/` is indexed (crawled 2026-12-16, 0 impr yet). `/hi/learn/rashifal-2027/` is "URL is unknown to Google" and is first in `request_indexing`, followed by `dussehra-2027`, `ganesh-chaturthi-2027`, `griha-pravesh-muhurat-2026-2027` and `hanuman-jayanti-2027`.

### 4.6 Index status (`index-status.json`, generated 2026-12-20T00:07Z; 238 of 238 inspected, 0 errors, 238 of 2,000 daily calls)

| | now | 12-19 report (00:29Z) |
|---|---:|---:|
| URLs in sitemap | 238 | 237 |
| Submitted and indexed | **198** | 197 |
| Crawled - currently not indexed | 19 | 20 |
| Discovered - currently not indexed | 11 | 12 |
| URL is unknown to Google | 10 | 8 |
| not indexed, total | **40** | 40 |
| `stale` flagged | 173 | 121 |
| canonical mismatch / blocked | 0 / 0 | 0 / 0 |

- **`stale: 173` overstates real staleness**: the 12-19 report found 91 pages sharing one `changed_at` of 2026-12-15T18:38:56Z (sitewide commit). The jump from 121 to 173 follows that sort of commit, not 52 content edits; I did not re-derive the cause this run.
- **Not indexed and lost impressions** (P > 0, W = 0): `ashwini-nakshatra` 88 → 0, `dhana-yoga-wealth-combinations` 28 → 0, and the others listed in the 12-19 report (not re-listed). `/muhurat` and `/panchang` read "Discovered - currently not indexed", `/dasha` "URL is unknown to Google" (#1714, open).
- **The one owner act this section produces:** Search Console → URL Inspection → Request indexing (about 10 a day), for the top of `request_indexing`.

### 4.7 The exports wired 2026-12-08 (all present)

| export | reading |
|---|---|
| `gsc-query-page.json` (#1432) | 1,794 rows, 18% coverage; used in §4.4 |
| `gsc-page-daily.json` (#953) | 140 pages, 100% coverage; used for `/hi/rashifal`, sade-sati and the late-window watch. `watchlist: null` |
| `ga4-page-locations.json` (#1237) | **507 of 5,715 events (8.9%)** carry a query string. Watched: `q` 151 (all `/ask`), `city` 30 (28 `/panchang`), `email` 1, `token` 0. The export has no date and W starts before the 2026-12-09 `q` fix, so `q` = 151 is **not** a verdict on that fix (timer on #1771) |
| `ga4-journeys.json` (#1534) | 54 landings, 138 rows; tool / event_type / mode splits unavailable (unregistered custom dimensions, #1834) |
| `ga4-cohorts.json` (#1364) | 180 cohorts, 100% coverage; §4.1 |

## 5. Funnel

| step | reading (W) |
|---|---|
| Landing → tool submit | `tool_submitted` 260 events; landing-level step-through **not recomputed this run** |
| Submit → result | `kundli_generated` 62 (GA4); `muhurat_searched` 52; matching 9, numerology 6, dosha 7 |
| Server side (`kundli-submissions.json`, 2026-11-22 → 12-19, today partial) | 68 fresh generations over all known days; **64 non-probe** over `non_probe_dates` 2026-11-24 → 12-19 (26 days) |

**GA4 vs server ratio (#1068): not computable.** The GA4 window starts 2026-11-19, five days before the first marked date (2026-11-24), so no GA4 events window fits inside `non_probe_dates`. I did not divide `fresh_generations` by GA4.

## 6. What I could not determine, and the measurement that would settle it

| gap | why | the measurement |
|---|---|---|
| Whether the last-three-days impression drop is real | this run read the same window as the last | a fetch whose window ends after 12-16 |
| Ten highest-impression queries | query export is 18% of impressions | none available (Google withholds the rest) |
| #1068 ratio | GA4 window starts before `non_probe_dates` | a GA4 events window inside `non_probe_dates` |
| Per-tool funnel (#1070, #1226) | custom dimensions unregistered | register them (owner step, #1834 open) |
| `q` / `city` / `email` leak status | export has no date; W starts before the fixes | the export over a window starting after 2026-12-10 (timer on #1771) |
| Seasonal vs structural | no year-earlier window | not obtainable |
| #1065's exact 14 URLs | the issue gives counts, not the signs | the file the issue was written from (recovered from git for this score) |
| #1065 second metric, crawl lag | `changed_at` is a sitewide commit time for many pages | a content-only change time per page |
| Real `stale_in_index` count | same cause | same |
| Five of six watch days (12-05, 06, 08, 11, 16) | I read only the first entry of the anomalies file this run | re-read `watch` in full next run |

**Gaps present in the last three reports** (12-15, 12-16, 12-19): ten-queries (structural), seasonality (structural), per-tool split (#1834 open), automated Direct (#1364 open), `page_location` date split (timer on #1771). Each is structural or has an open issue, so **no new gap issue is filed.**

## 7. Actions taken this run

| action | where |
|---|---|
| Scored once: **#1065 MISS** (4 of 15 reconstructed zero-impression URLs, floor 5; not a verdict on the thesis) | comment on #1065 |
| Timers: 16 pending scores written | `/tmp/analyst-timers.txt` (keys `score-<n>`; #1071 primary under `score-1071-primary`) |
| Not posted (already on record): every other score and pending note | issue threads |
| Not filed: `/hi/rashifal` demand (named in §4.4 for `discover`; #124 and #1920 are open); the late-window drop (unresolved watch item); Gita Jayanti page not indexed on its day (loop cannot request indexing; owner act in §4.6) | |
