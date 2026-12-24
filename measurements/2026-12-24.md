# Analyst report — 2026-12-24

**Windows.** W = **2026-11-24 → 2026-12-21** (28 days, ends 3 days back; GSC lags 2–3 days, GA4 24–48h). P = **2026-10-27 → 2026-11-23** (previous 28 days; `ga4-trend.json` and `gsc-trend-page.json` state it). Every number below was read from the files in `/tmp` this run, except rows marked "as posted on the issue".

**Coverage, read first.**

| export | dimension | coverage | truncated |
|---|---|---|---|
| `gsc-band.json`, `gsc-all.json`, `gsc-trend-page.json`, `gsc-page-daily.json`, `gsc-daily.json` | page / date | 100% of 49,089 impressions (page rows sum to 49,244 because a query can sit on two pages; band prints 120 rows = 69%, 34,060 impr) | no |
| `gsc-query-page.json` | query × page | **21%** (Google withholds the rest; rows hold 10,185 impr) | no |
| `ga4.json` | landing × channel | 100% of 1,315 sessions (229 rows, 157 landings, 139 distinct paths after folding query string and trailing slash) | no |
| `ga4-daily.json` | date | 28 of 28 days with traffic; daily rows sum to 1,317 vs 1,315 in `ga4-trend.json` (GA4 per-day vs per-window dedupe) | no |
| `ga4-trend.json`, `ga4-cohorts.json` (101%), `ga4-page-locations.json`, `ga4-events.json`, `ga4-journeys.json`, `ga4-anomalies.json`, `gsc-discover.json` | | 100% | no |
| `index-status.json` | sitemap URL | 250 of 250 inspected, 0 errors; 250 of 2,000 daily calls | no |
| `kundli-submissions.json`, `llm-usage.json`, `verify-first.json` | | server-side / app | n/a |

All optional exports were present this run.

---

## 0. The answer

| | W (2026-11-24 → 12-21) | P (2026-10-27 → 11-23) | change |
|---|---:|---:|---:|
| GA4 sessions | 1,315 | 817 | **+498 (+61.0%)** |
| GA4 active users | 1,117 | 680 | +437 (+64.3%) |
| GA4 engaged sessions | 456 | 352 | +104 (+29.5%) |
| Engaged rate (engaged ÷ sessions) | 34.7% | 43.1% | **−8.4 pp** |
| GSC impressions (page-row sum) | 49,244 | 31,433 | **+56.7%** |
| GSC clicks (page-row sum) | 610 | 440 | +38.6% |
| Returning share of user-days (`ga4-trend.json`, both windows status ok, ≥ 50 user-days) | 8.9% (108 of 1,220) | 12.1% (92 of 763) | **−3.2 pp, down** |

- **Organic Search is the real growth:** 777 sessions vs 528 (+249, +47.2%), engaged 400 vs 297 (+103, +34.7%), engaged rate 51.5% (P 56.3%).
- **Direct is mostly not growth:** 526 sessions vs 284 (+242, +85.2%) while its engaged sessions are 51 vs 54 (flat). 256 of 526 Direct sessions (48.7%) sit in 3 cohorts of ≥ 20 sessions at 0% engagement (Chrome/desktop/Singapore 205, Android Webview/China 31, Chrome/desktop/China 20). 256 is a lower bound: 187 more Direct sessions sit in cohorts under 20 and are not judged. Organic Search has 0 of 777 in such cohorts.
- **New search surface:** `/hi/rashifal` has 3,753 impressions and 42 clicks at position 30.6 in W, from 13 impressions in P. Its daily impressions step from 19 (2026-12-10) to 347 (2026-12-11) and hold 265–417 a day after. This is also why the site's daily average position jumps from 6.8 (12-10) to 11.2 (12-11): a new low-position surface, not a ranking loss.
- **Excluding `/hi/rashifal`** impressions are 45,491 vs 31,420 (+44.8%) and clicks 568 vs 440 (+29.1%).
- **Open decay (tracked, #2074):** excluding `/hi/rashifal`, daily impressions run 1,608 (11-24..12-03) → 1,826 (12-04..12-13) → **1,395 (12-14..12-21, 8 days)**, and clicks 20.6 → 23.7 → 15.6 a day. The latest 8 days sit below even the first 10 (−13% impressions). Read in §5.
- **Against OBJECTIVE.md (ten highest-impression pages into the top 5):** 1 of the 10 busiest pages by impressions is at position ≤ 5.0 (`gochar-2026` at 3.9); `career-during-sade-sati` is next at 5.2. 0 of the 10 highest-opportunity band pages is in the top 5 (§1).
- **Scoring this run:** #1411 PARTIAL and #1416 PARTIAL (§2). Every other closed issue with a `thesis:` is either already scored or pending with a timer (18 timers written).

---

## 1. The 6–20 band against OBJECTIVE.md

Page mode, W = 2026-11-24 → 12-21. `gsc-band.json`: **120 pages at position 6–20, 34,060 impressions (69% of 49,244 page-row impressions), 441 clicks, weighted CTR 1.29%**; median CTR of the 30 band pages with ≥ 200 impressions is 1.19%. Position is the page's average across its queries, not any one query's. P columns from `gsc-trend-page.json`.

| # | page | impr (W) | clicks | CTR | pos W | pos P | impr P | read |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 1 | `/learn/7th-lord-placement-marriage-guide/` | 5,883 | 89 | 1.51% | 7.1 | 7.1 | 1,696 | impressions ×3.5 at flat position; weekly 1,250 / 1,575 / 1,543 / 1,515, so the step is early in W and held |
| 2 | `/learn/jupiter-in-10th-house-career/` | 3,845 | 45 | 1.17% | 6.8 | 6.9 | 2,353 | last week 498 impressions vs 1,153 / 1,162 / 1,032 in the first three (−52%) |
| 3 | `/learn/planets-in-7th-house-marriage/` | 2,580 | 16 | **0.62%** | 6.5 | 6.8 | 1,541 | CTR outlier (median 1.19%); GA4 18% engaged of 49 sessions |
| 4 | `/learn/sade-sati/` | 1,924 | 10 | 0.52% | **13.0** | 6.7 | 1,950 | position fell ~6 places; daily impressions 88 (12-13) → 6–16 (12-17..21) (§5) |
| 5 | `/learn/debilitated-sun-career/` | 1,658 | 13 | 0.78% | 6.6 | 6.5 | 2,791 | impressions −41%; weekly clicks 1 / 7 / 4 / 1 |
| 6 | `/learn/panch-mahapurush-yoga/` | 1,233 | 6 | **0.49%** | 7.9 | n/a | n/a | CTR outlier |
| 7 | `/learn/rahu-mahadasha-ketu-antardasha/` | 1,706 | 35 | 2.05% | 7.2 | 6.5 | 3,222 | impressions −47%, clicks 58 → 35; open #1791 |
| 8 | `/learn/saturn-in-10th-house-career/` | 1,311 | 28 | 2.14% | 6.3 | 7.4 | 541 | improved 1.1 places, impressions ×2.4 |
| 9 | `/muhurat/griha-pravesh` | 1,386 | 35 | 2.53% | 6.9 | 6.4 | 531 | impressions ×2.6; falls to 14–32 a day from 12-14 (position 8.6–14.2 from 12-17) |
| 10 | `/learn/sun-in-10th-house-career/` | 725 | 8 | 1.10% | 6.2 | n/a | n/a | |

**Outside the band:** `/learn/gochar-2026-planetary-transits/` 5,228 impressions, 19 clicks, **CTR 0.36% at position 3.9** (P: 3,472 impr, 29 clicks, position 4.9). The largest CTR gap at a top-5 position on the site. Weekly impressions 1,334 / 1,828 / 1,375 / 691 and clicks 10 / 4 / 3 / 2: year-end demand falling. Most visible query rows for it are junk (`yes` 92 impr across 17 pages' rows). Tracked by **#1922** (open); #1600 scores the title change on 2026-12-30.

**Top 5 or better:** 16 pages, 6,415 impressions, 42 clicks.

**Not claimed:** with `gsc-query-page.json` at 21% coverage I cannot rank the ten highest-impression *queries*, so this table is pages. The top visible queries (21% view, summed over pages): `rashifal` 1,450 impr, 21 clicks → `/hi/rashifal`; `aaj ka rashifal` 553 → `/hi/rashifal`; `jupiter in 10th house` 314 impr, 1 click at 8.2 → `jupiter-in-10th-house-career`; `today rashifal` 260; `rashifal today` 218; `आज का राशिफल` 176; `rahu mahadasha ketu antardasha` 159 impr, 6 clicks at 7.7; `7th house lord saturn in 12th house spouse` 137 impr, 0 clicks at 8.5; `guru in 10th house` 107, 0 clicks at 8.1; `7th lord` 101, 0 clicks at 8.1.

---

## 2. Post-ship scoring

Closed in the last 45 days with a `thesis:` and a `metric:` that reads a traffic or analytics surface. A window is clean when its start is on or after the deploy date (today − 31 = 2026-11-23).

### Scored this run (posted once on each issue)

| issue | thesis / metric | window | predicted | actual | verdict |
|---|---|---|---|---|---|
| **#1411** dosha-check `tool_error` marker (deploy 2026-11-23) | `tool_error` with tool in (manglik, sade_sati, kaal_sarp) countable in GA4 within 28 days | GA4 2026-11-24 → 12-21 | countable by tool | `tool_error` count **1** in `ga4-events.json`; the `tool` split is **unreadable** (`ga4-journeys.json`: `customEvent:tool` unregistered, GA4 HTTP 400) | **PARTIAL** |
| **#1416** matching `tool_error` marker (deploy 2026-11-23) | `tool_error` with tool = matching countable in GA4 within 28 days | same | countable by tool | same single event; cannot be assigned to #1411, #1416 or an earlier emitter | **PARTIAL** |

Confound on both: a sample of 1, over a window with 4 `matching_completed` and 5 `dosha_check_completed` events, tells nothing about the error rate. What settles it: register `tool` and `kind` as GA4 custom dimensions (**#1834**, owner step). I will not re-score these until that exists.

### Pending (one note each, already on the issue; timers written)

| issue | scoreable from | metric (short) | note |
|---|---|---|---|
| #1070 | 2026-12-25 | analytics slice umbrella | blocked on the unregistered custom dimensions (#1834) |
| #1017 | 2026-12-26 | per its note | |
| #1430 | 2026-12-25 | per its note | |
| #1600 | 2026-12-30 | gochar-2026 CTR 0.81% → ≥ 1.5% on ≥ 1,000 impressions, position ±1.5 of 4.7 | **early look, not a score:** W shows 0.36% at 3.9 on 5,228 impressions, a window that still holds the deploy. Year-end demand is falling (§1). |
| #1606 | 2026-12-30 | gochar-2027 crawled and indexed within 28 days; impressions > 0 next window | **early look:** `index-status.json` shows `/learn/gochar-2027-planetary-transits/` "Submitted and indexed", last crawl 2026-12-13, **129 impressions** in W. |
| #1634, #1637 | 2027-01-01 | per their notes | |
| #1771 | 2027-01-09 | `watch.q.events` = 0 over a window starting on or after 2026-12-10 | **not scoreable**: `ga4-page-locations.json` W holds the deploy and has no date column; 137 `q=` events on `/ask` in W (§4.7) |
| #1748, #1905 | 2027-01-11 | #1905: `makar-sankranti-2027` crawled on a capture dated on or before 2027-01-10 | **early look, not a score:** this capture (2026-12-24T01:33Z) shows `/learn/makar-sankranti-2027/` "Submitted and indexed", last crawl 2026-12-22T10:26Z, 0 impressions. The structural half already reads true. |
| #1861, #1898 | 2027-01-15 | | |
| #1912 | 2027-01-18 | `watch.email.events` = 0 from a window starting on or after deploy | W shows `email=` **1** event on `/`; W starts before the deploy, so it does not count |
| #1969 | 2027-01-19 | GA4 engagement on `/learn/rashifal-2027/` mobile 28 days after deploy | likely unscoreable at this traffic: index-status shows 6 impressions for the page in W |
| #1639, #1690, #1926 | 2027-01-31 | window 2027-01-01..01-28 | seasonal; cannot be scored earlier |
| #1571 | 2027-02-28 | gochar-2027 ≥ 300 impressions at position ≤ 10 in the window ending 2027-02-25 | W shows 129 impressions already (not the window) |

### Already scored earlier (latest verdicts, from `measurements/lessons.json`; not repeated)

MISS: #426, #518, #835, #1065, #1066, #1072, #1073, #1074, #1075, #1093, #1322, #1325, #1336. INCONCLUSIVE: #508, #685. PARTIAL: #1229, #1469, #1534. HIT: #553, #570. MET: #735, #782, #953, #1067, #1069, #1071, #1115, #1208, #1217, #1409, #1432, #1436, #1437, #1448, #1506, #1641, #1692, #2050, #2051 and more. **The misses are the majority of the traffic-claiming ships:** the content edits to ranking pages (#1072–#1075) and the muhurat-finder changes (#1322, #1325, #1336) moved nothing measurable or moved the wrong way. No new scores changed any of these this run.

---

## 3. Confounds, before any delta

| confound | state in W |
|---|---|
| **Concurrent ships** | `git log origin/main --since=2026-11-24` returns **489 commits** (453 up to 12-21); by subject, 235 of those 453 are not `measurement`/`infra`/`sync`/`discover`/`backlog` report commits. Among them: 2027 festival pages (#2048 slices 22–26, #1749 slices), Rashifal 2027 hub + Hindi hub (#1926, #1977, #1978, #2023, #2072), title ≤ 60 chars on ten `/learn` pages and tool pages (#1982, #1985), security headers / docs off / htmx self-hosted (#2056), registry-copy edits. No single ship can be credited with the W movement; I do not attribute any delta below to one ship. |
| **Seasonality** | Window runs to the week before Christmas. `gochar-2026` (year-in-review demand) and festival queries fall; `griha-pravesh` muhurat is wedding-season-sensitive. `/hi/rashifal` demand (aaj ka rashifal) is not seasonal. |
| **Was the page reachable?** | `llm-usage.json` (7 days to 2026-12-24): **0 fallbacks, 0 HTTP 5xx** (6 of 7 days recorded). `verify-production.yml`: last 60 runs (2026-12-19 → 12-23): 57 success, 2 failure, 1 cancelled; the failures (12-20 13:22Z, 12-21 04:27Z) are "/health never reported build_sha" for the commit under test while an earlier revision kept serving, i.e. a deploy lag, not an outage; the latest runs are green. |
| **Automated traffic** | Direct sessions are inflated by zero-engagement cohorts (§4.1). Every GA4 session figure above includes them. |
| **Sample size** | 1,315 sessions over 28 days; a page with < 30 sessions carries no conclusion. Most per-page engagement reads below are small. |

---

## 4. The owner's levers

### 4.1 Growth

**Site level (W vs P).** GA4 sessions 1,315 vs 817, users 1,117 vs 680, new users 1,118 vs 672. GSC impressions 49,244 vs 31,433, clicks 610 vs 440.

| channel | sessions W | sessions P | Δ | engaged W | engaged P |
|---|---:|---:|---:|---:|---:|
| Organic Search | 777 | 528 | +249 (+47.2%) | 400 | 297 |
| Direct | 526 | 284 | +242 (+85.2%) | 51 | 54 |
| AI Assistant | 7 | 5 | +2 | 4 | 1 |
| Unassigned | 4 | 1 | +3 | 0 | 0 |
| Referral | 2 | 0 | +2 (new) | 0 | 0 |
| Organic Social | 1 | 0 | +1 (new) | 1 | 0 |

Users per channel do not sum to the site total (one person can appear in two channels); I do not add them.

**GSC by page group (W vs P, `gsc-trend-page.json`):**

| group | impr W | impr P | clicks W | clicks P |
|---|---:|---:|---:|---:|
| `/learn/*` | 41,542 | 29,506 | 483 | 384 |
| `/hi/*` | 3,771 | 67 | 42 | 0 |
| `/muhurat*` | 1,794 | 638 | 50 | 27 |
| `/panchang*` | 589 | 110 | 2 | 2 |
| `/numerology*` | 395 | 201 | 10 | 10 |
| `/` | 313 | 219 | 15 | 8 |
| `/kundli*` | 254 | 99 | 2 | 4 |
| `/festivals*` | 211 | 248 | 0 | 0 |
| `/rashifal*` | 209 | 167 | 1 | 1 |
| `/matching*` | 91 | 116 | 3 | 3 |

**Drivers of the change.** `/learn/7th-lord-placement-marriage-guide/` +4,187 impressions, `/hi/rashifal` +3,740, `jupiter-in-10th` +1,492, `planets-in-7th` +1,039, `griha-pravesh` +855, `saturn-in-10th` +770. Biggest losers: `rahu-mahadasha-ketu-antardasha` −1,516, `debilitated-sun-career` −1,133, `diwali-muhurat-2026` −73 (festival over), `ashwini-nakshatra` −70 (not indexed now).

**Seasonal vs structural.** Structural: the `/hi/rashifal` surface and the 7th-lord step. Seasonal: `gochar-2026`, festival pages. Not separable from W alone: the 12-14 fall (§5).

**Every day in `watch` (median 41 active users, threshold 51); `spikes` is empty (0 spike days).** Discover: `gsc-discover.json` shows **0 clicks and 0 impressions on every day**, so none of these is Discover. None of these is reported as growth.

| date | active users | GSC clicks that day | top source, landing | automated share (zero-engagement) | read |
|---|---:|---:|---|---|---|
| 2026-12-05 | 62 | 29 | google / organic → jupiter-in-10th | 15 of 45 sessions; Chrome/desktop/Singapore 8, Indonesia 3, Vietnam 2 | mixed: real organic readers on mobile India **plus** an automated cohort |
| 2026-12-06 | 52 | 27 | google / organic → saturn-in-10th | engaged 37%, 93.6 s average | looks like real readers |
| 2026-12-08 | 60 | 31 | (direct) → planets-in-7th | 20 of 55; Singapore 8, US 7, China 3 | mixed |
| 2026-12-11 | 52 | 23 | google / organic → 7th-lord | **30 of 48**; Singapore 16, Cyprus mobile 4, US 3 | mostly automated |
| 2026-12-15 | 67 | 24 | (direct) → 7th-lord (11 sessions) | 18 of 56; Singapore 14, India 2, Germany 2 | mixed; Direct to `7th-lord` and `planets-in-7th` at 0 engagement |
| 2026-12-16 | 51 | 21 | google / organic → 7th-lord | **26 of 39**; Singapore 12, US 4 | mostly automated; `bing / organic` → `rashifal-2027` 5 sessions at 0 engagement |

The Singapore Chrome/desktop cohort is the repeat pattern: 205 sessions in W, 0 engaged. It is the same cohort `ga4-cohorts.json` flags (§4.7).

**Returning users.** `ga4-daily.json`: 108 user-days, 9.2% (status ok). `ga4-trend.json`: W 108 of 1,220 (8.9%) vs P 92 of 763 (12.1%), **−3.2 pp**; both windows status ok with ≥ 50 user-days, so the call is **down**. User-days, not people.

**Internal traffic.** `admin_sessions` is **0 on all 28 days** (sum 0). No leak after the 2026-11-12 fix (#735).

### 4.2 Where time is spent (`verify-first.json`, `ga4.json`; W)

Sessions folded across channels and trailing slash; average engagement = engagement seconds ÷ engaged sessions.

| page | sessions | engaged | engaged rate | avg engagement (s) | GSC impr | GSC pos |
|---|---:|---:|---:|---:|---:|---:|
| `/learn/7th-lord-placement-marriage-guide` | 126 | 48 | 38% | 192 | 5,883 | 7.1 |
| `/` | 85 | 45 | 53% | 365 | 313 | 6.3 |
| `/learn/jupiter-in-10th-house-career` | 56 | 29 | 52% | 197 | 3,845 | 6.8 |
| `/muhurat/griha-pravesh` | 54 | 40 | **74%** | 86 | 1,386 | 6.9 |
| `/learn/planets-in-7th-house-marriage` | 49 | 9 | **18%** | 77 | 2,580 | 6.5 |
| `/learn/career-during-sade-sati` | 42 | 20 | 48% | 409 | 1,649 | 5.2 |
| `/learn/rahu-mahadasha-ketu-antardasha` | 41 | 18 | 44% | 318 | 1,706 | 7.2 |
| `/learn/gochar-2026-planetary-transits` | 41 | 7 | **17%** | 115 | 5,228 | 3.9 |
| `/learn/rahu-mahadasha-career-problems` | 35 | 8 | 23% | 326 | 1,153 | 6.0 |
| `/hi/rashifal` | 33 | 18 | 55% | 44 | 3,753 | 30.6 |
| `/learn/saturn-in-10th-house-career` | 33 | 10 | 30% | 261 | 1,311 | 6.3 |
| `/panchang` | 30 | 13 | 43% | 141 | n/a | n/a |

- **Whole site:** engaged sessions 456, total engagement 96,350 s (≈ 211 s per engaged session) vs P 352 engaged, 99,719 s (≈ 283 s): **engagement time per engaged session −25%**, total −3.4% on +61% sessions. The added traffic is shallow: Direct adds 242 sessions and no engaged sessions.
- **Best use of time:** `/muhurat/griha-pravesh` (74% engaged, 40 of 54), `/` (53%, 365 s), `career-during-sade-sati` (409 s).
- **High impressions, low engagement:** `gochar-2026` (17% of 41 sessions) and `planets-in-7th-house-marriage` (18% of 49) — pages that win the click and lose the reader; CTR is also below the band median for the second.
- **Tool funnels visible** (`ga4-events.json`, W): `tool_submitted` 239, `ask_answered` 103, `kundli_generated` 65, `muhurat_searched` 48, `share` 28, `numerology_completed` 7, `dasha_deep_dive_viewed` 6, `dosha_check_completed` 5, `matching_completed` 4, `subscribe_completed` 1, `cta_click` 34 (from 2026-11-03, partial history only for windows before 2026-12-01; W starts after it). `cta_click` top pairs: `chronic-health-issues-kundli` → `/` 5, `name-numerology-explained` → `/numerology` 4, `rahu-mahadasha-ketu-antardasha` → `/dasha` 3.
- **Learn → tool step-through** (#2069 open): 34 CTA clicks over 967 sessions landing on `/learn/`; tool_submitted lands mostly on `/` (37 sessions) and `/muhurat/griha-pravesh` (25 sessions).

### 4.3 Errors

| source | read |
|---|---|
| `llm-usage.json` (7 days to 2026-12-24) | 139 calls, 110 cache hits (**79%**), 29 misses, 197,067 input + 27,929 output tokens, **0 fallbacks**, **0 HTTP 5xx** (6 of 7 days recorded) |
| by route | `natal` 94 calls, 91% hit, 6,745 tokens/measured call; `rashifal` 26 calls, 92% hit, 4,381 tokens/call; `ask` 15 calls, **0% hit**, 2,014 tokens/call; `today` 4 calls, 0% hit, 1,931 tokens/call |
| peak day | 2026-12-18, 140,856 measured tokens against the ~200,000 TPD ceiling (70%); peak model-day 79,826 on `openai/gpt-oss-20b` |
| `verify-production.yml` | last 60 runs (2026-12-19 → 12-23): 57 success, 2 failure, 1 cancelled; failures are "build_sha not reported within ~12 min" (deploy lag), latest runs green |
| GA4 `tool_error` | 1 in W; tool not attributable (custom dimension unregistered) |
| Tracking issues | no route has errors or fallbacks, so none needs an issue; the `ask` 0% hit rate is by design (personal question) |

### 4.4 Search demand (`gsc-query-page.json`, 21% of impressions; `gsc-all.json` page-level 100%)

| theme | impressions, W | position | serving page | read |
|---|---:|---:|---|---|
| Hindi/English "rashifal", "aaj ka rashifal", "today rashifal", "rashifal today", "आज का राशिफल", "राशिफल", "rashi bhavishya", "horoscope in hindi" | ~2,900 visible of the page's 3,753 | 26–36 | `/hi/rashifal` (42 clicks) | the largest unmet demand on the site; the page is far off page one; the existing page ranks, so no new page |
| "jupiter in 10th house", "guru in 10th house", "jupiter 10th house" | 496 | 8.1–9.0 | `jupiter-in-10th-house-career` | 1 click on 314 impressions for the head query |
| "7th lord", "7th house lord saturn in 12th house spouse", "7th lord in 7th house spouse meeting" | 298 | 8.1–9.1 | `7th-lord-placement-marriage-guide` | 0–1 clicks per query |
| "rahu mahadasha ketu antardasha" (+ "…effects") | 215 | 7.7 | `rahu-mahadasha-ketu-antardasha` | 8 clicks |
| "sun debilitated in which sign" | 51 | n/a | `debilitated-sun-career` | 0 clicks (#835 MISS) |
| "aries sade sati start and end date" | 53 | n/a | `sade-sati` | 0 clicks while the page lost position |
| brand: "shubh bhagya", "bhagya chart" | 141 | n/a | `/` | 5 clicks |

Queries with **no page**: none found in the visible 21%. Every visible query maps to an existing page; the demand gap is rank, not coverage. Cannibalisation risk: `/hi/rashifal` and `/rashifal/*` both match "rashifal"; do not add a third page.

### 4.5 Content opportunities (festival dates from `festival_registry.py`, next 8 weeks to 2027-02-18)

| date | festival | page | state in `index-status.json` |
|---|---|---|---|
| 2027-01-15 | Makar Sankranti | `/learn/makar-sankranti-2027/` | indexed, crawled 2026-12-22, 0 impressions |
| 2027-01-15 | Pongal | `/learn/pongal-2027/` | indexed, crawled 2026-12-22, 0 impressions |
| 2027-02-11 | Vasant Panchami | `/learn/vasant-panchami-2027/` | indexed, crawled 2026-12-12, 24 impressions |

All three dated festivals in the window have a page. Dates read from `festival_registry.py` (Drik Panchang attribution per that file); other lunar observances (ekadashis) are not in the registry and I did not verify them. **Annual pages whose year is ending:** `gochar-2026` (5,228 impressions, 36 days of 2026 left; `gochar-2027` is indexed, 129 impressions), `diwali-muhurat-2026` (2 impr, done). Not indexed with a 2027 name: **19 URLs** (`bhai-dooj-2027`, `dhanteras-2027`, `govardhan-puja-2027` unknown to Google; `ganesh-chaturthi-2027` discovered, not indexed; `griha-pravesh-muhurat-2026-2027` crawled, not indexed) — these are ahead of their demand and covered by #1636/#2070.

### 4.6 Index status (`index-status.json`, generated 2026-12-24T01:33Z; 250 inspected, 0 errors)

| read | count |
|---|---:|
| Submitted and indexed | 204 |
| Crawled – currently not indexed | 23 |
| Discovered – currently not indexed | 10 |
| URL unknown to Google | 13 |
| Not indexed, total | **46** (8 with impressions in W; 19 carry "2027") |
| Changed after Google's last crawl (`stale`) | 181 |

Ranked by value (impressions in W): `venus-remedies` 49 (P 35), `budha-mercury-in-vedic-astrology` 38 (31), `second-marriage-yoga-kundli` 23 (18), `chandra-moon-remedies` 17 (14), `11th-lord-placement-gains-guide` 16 (11), `love-vs-arranged-marriage-kundli` 15 (13), `ashlesha-nakshatra` 12 (8). Lost impressions after crawled-not-indexed: `ashwini-nakshatra` 70 → 0, `dhana-yoga-wealth-combinations` 22 → 0, `ketu-remedies` 14 → 0. Tracked by #2070 (open) and #1636.

**Stale on the highest-value pages:** `jupiter-in-10th-house-career` last crawled 2026-12-11, changed 12-15; `/hi/rashifal` crawled 12-10, changed 12-19 (so the 3,753 impressions are served from the 12-10 copy); `sade-sati` crawled 12-10, changed 12-15. `request_indexing` leads with the 2027 pages and the not-indexed list, not these three; I do not file an issue for a ranking in `request_indexing` (#1692 closed MET).

### 4.7 The exports wired 2026-12-08

| export | read |
|---|---|
| `gsc-query-page.json` (#1432) | serving page beside each top query in §4.4; 21% of impressions |
| `gsc-page-daily.json` (#953) | dates the `/hi/rashifal` onset to **2026-12-11** (19 → 347 impr in one day) and the `sade-sati` collapse to **2026-12-14..17** (88 → 37 → 23 → 13 → 6 impressions; position 7.1 → 8.8 → 4.3 → 14.5 → 23.9) |
| `ga4-page-locations.json` (#1237) | **452 of 5,810 events (7.8%)** carry a query string in `page_location`; watched params: `q=` **137** (all on `/ask`), `city=` **31** (29 on `/panchang`), `email=` **1** (on `/`), `token=` 0. Whether this is a leak after the privacy fixes cannot be said: the export has no date column, and W contains the 12-09 deploy for #1771. A clean read needs a window starting 2026-12-10 |
| `ga4-journeys.json` (#1534) | used in §4.2; splits `tool`, `event_type`, `mode` all "unregistered" (HTTP 400) |
| `ga4-cohorts.json` (#1364) | Direct 526: 256 in 3 zero-engagement cohorts of ≥ 20 sessions (Chrome/desktop/Singapore 205, Android Webview/China 31, Chrome/desktop/China 20); Organic Search 0 of 777. A Direct-only previous-window read is blocked by **#2099** (open) |

`kundli-submissions.json`: 65 fresh generations over 2026-11-27 → 12-22, all 26 listed days in `non_probe_dates` (probe null; 2 days unknown: 12-23, 12-24). GA4 `kundli_generated` is **65** over 2026-11-24 → 12-21; **the windows differ**: GA4 starts 2026-11-24, the collector's `window.from` is 2026-11-27, so the first three GA4 days (11-24..11-26) are not in `non_probe_dates`: **ratio not computable** (#1068). I do not divide one by the other and I do not promise a date.

---

## 5. Decay and CTR outliers

**Decay (`gsc-page-daily.json`, weekly impressions / clicks, W = four 7-day blocks from 11-24):**

| page | 11-24..11-30 | 12-01..12-07 | 12-08..12-14 | 12-15..12-21 | read |
|---|---:|---:|---:|---:|---|
| site excl. `/hi/rashifal` (daily mean over 10 / 10 / 8 days) | 1,608 | 1,826 | — | 1,395 | tracked by **#2074** (open, no comment yet) |
| `gochar-2026` | 1,334 / 10 | 1,828 / 4 | 1,375 / 3 | 691 / 2 | position held 3.0–4.3 earlier; year-end demand |
| `jupiter-in-10th-house-career` | 1,153 / 12 | 1,162 / 15 | 1,032 / 13 | 498 / 5 | falls from 12-14 (149 → 89 → 65 a day); position 6.7–9.1 |
| `7th-lord-placement-marriage-guide` | 1,250 / 16 | 1,575 / 22 | 1,543 / 21 | 1,515 / 30 | **stable**, the one rising page |
| `rahu-mahadasha-ketu-antardasha` | 434 / 6 | 355 / 7 | 483 / 14 | 434 / 8 | week-to-week flat within W; the loss vs P (3,222 → 1,706) predates W (#1791) |
| `debilitated-sun-career` | 390 / 1 | 453 / 7 | 402 / 4 | 413 / 1 | flat in W; loss vs P (2,791 → 1,658) predates W |
| `/hi/rashifal` | 44 / 0 | 91 / 1 | 1,408 / 13 | 2,210 / 28 | rising, position ~29 |
| `sade-sati` (daily) | 73–88 / day to 12-13 | | 37 → 23 → 13 | **6–16 / day** | position 7.1 (12-14) → 14.5–26 (12-17..20) |
| `muhurat/griha-pravesh` (daily) | 62–127 / day to 12-13 | | 52 → 28 | **14–32 / day** | position 5.8–7.4 until 12-16, then 8.6–14.2 |

**`sade-sati` is the sharpest single decay in W** (1,924 impressions in W, 5 days of collapse at its end). `index-status.json`: last crawl 2026-12-10, changed 12-15, so Google's recorded crawl predates the edit by five days; the collapse began on 12-14, the day before the edit. **A page change on 12-15 does not explain a fall that began 12-14.** Candidate causes I can name and not separate: a Google-side reshuffle, December seasonality, the 12-11 edits, or a re-crawl not yet reflected in `lastCrawlTime`. **The single measurement that would settle it:** the 2026-12-22 → 12-28 daily series for `sade-sati` and `griha-pravesh` on the next run (the last GSC days are least final), plus the live SERP position for "sade sati" (no SERP access from here).

**CTR outliers (band median 1.19% at ≥ 200 impressions; weighted band CTR 1.29%):** `planets-in-7th-house-marriage` 0.62% at 6.5 (2,580 impr); `panch-mahapurush-yoga` 0.49% at 7.9 (1,233); `debilitated-sun-career` 0.78% at 6.6 (1,658); `sade-sati` 0.52% at 13.0 (1,924); `the-9-grahas-overview` 0.57% at 6.9 (530); `pushya-nakshatra` 0.51% at 6.4 (392); `guru-jupiter-in-vedic-astrology` 0.36% at 6.9 (280); `kaal-sarp-dosh` 0% at 10.0 (219). At position ≤ 5: `gochar-2026` 0.36% at 3.9 (#1922). These are title and meta work, not content.

---

## 6. What I could not determine, and the single measurement that would settle it

| gap | why | measurement |
|---|---|---|
| Whether the 12-14 impressions fall (#2074) is Google-side, seasonal or page decay | 21% query view; last GSC days non-final; 235 non-report commits in W | the 2026-12-22 → 12-28 daily series on the next run |
| Whether the Direct increase includes any people | no previous-window cohort file | **#2099** (open) |
| Direct automated share beyond the 256 | 187 more Direct sessions in cohorts under 20 | previous-window cohort file; relax `MIN_COHORT_SESSIONS` and report both |
| Why `/hi/rashifal` got 3,753 impressions from 12-11 | no query history before it; its last crawl in the capture is 12-10 | P-window query rows for that page (none visible in the 21% view) |
| Whether `q=` / `city=` still leak after their fixes | no date column in `ga4-page-locations.json`; W contains the deploy | `fetch_ga4.py --page-locations --days 7` for a window starting 2026-12-10 |
| Per-tool completion rate and which tool emitted the 1 `tool_error` | custom dimensions `tool`, `event_type`, `mode` unregistered | register them (#1834, owner step) |
| `login` rate | 0 `login` events in GA4; server-side sign-in export unwired | #1895 (workflow edit, owner act) |
| Whether `gochar-2026`'s 0.36% CTR is a title problem or a junk-query artefact | 21% query coverage; top visible rows are `yes` | #1600's score on 2026-12-30 |
| Which ship moved `7th-lord`'s impressions ×3.5 | 489 commits in W; no per-page deploy date in the export | its own history from `gsc-page-daily.json` against `git log -- <template>` (not run: read-only analyst, one more fetch of P-window daily) |

---

## 7. Filed / posted this run

| action | where |
|---|---|
| Score posted (PARTIAL: event countable, tool split unreadable) | #1411 (comment 8016273249), #1416 (comment 8016273660) |
| Issue filed | **none** — every finding that needs action is already tracked: #2074 (impressions fall), #2099 (cohort export), #1834 (custom dimensions), #1895 (sign-ins), #1922 (gochar-2026 CTR), #1791 (rahu-mahadasha), #2069 (funnel), #2070 and #1636 (indexing) |
| Measurement gaps repeated in all of the last three reports (`2026-12-21.md`, `2026-12-22.md`, `2026-12-23.md`) | query coverage ~20% (not fileable, Google withholds); per-tool funnel (#1834 open); #1068 kundli ratio (collector exists; windows differ by design); previous-window cohort file (#2099 open); `login` (#1895 open). All covered, none filed |
| Timers written | `/tmp/analyst-timers.txt`, **18 lines**: #1070, #1017, #1430 (12-25/26), #1600, #1606 (12-30), #1634, #1637 (2027-01-01), #1771 (01-09), #1748, #1905 (01-11), #1861, #1898 (01-15), #1912 (01-18), #1969 (01-19), #1639, #1690, #1926 (01-31), #1571 (02-28). Due dates are those on each issue's own pending note. #1411 and #1416 are scored, so no timer. |
