# Analyst report — 2026-12-10

**Window W** = 2026-11-10 → 2026-12-07 (28 days, last 3 excluded). **Previous window P** = 2026-10-13 → 2026-11-09.
Every number was read this run from the `/tmp` exports, `gh` and `git`. "Not determined" means the files do not say; it does not mean zero.

## 0. Headline

| | finding |
|---|---|
| Growth is real, and it is organic search | GSC clicks **539 vs 285 (+89%)**; GA4 Organic Search sessions **673 vs 361 (+86%)**, engaged **373 vs 199 (+87%)** |
| Not all of "+60% sessions" is people | Direct added 87 sessions and **lost 37 engaged ones**; **115 of 356 Direct sessions** sit in two cohorts of 20 or more sessions at 0% engagement (Chrome desktop Singapore 90, Android WebView China 25) |
| The objective as worded is still not measurable | "the ten highest-impression queries": the query export sees **15%** of impressions. The page view (100%) is the proxy |
| One score due today | **#528: MET on its metric, thesis NOT met.** 130 GA4 events in W still carried the visitor's `/ask` question. Posted on #528 |
| Two earlier "cause not determined" items are now settled | 11-23 click peak: broad, no single page. 11-28 → 11-30 position spike: **`/learn/sade-sati/`**, not `/panchang/*` (posted on #953 and #1748) |

## 1. The 6–20 band against OBJECTIVE.md

OBJECTIVE.md: *"Move the 6–20 position band into the top 5 on the ten highest-impression queries."*

Source `/tmp/gsc-band.json`, GSC `dimension: page`, W, coverage of the whole fetch **100%** of 39,590 impressions, `truncated: false`. The band list printed **84 pages = 27,974 impressions (71%)**. In page mode `position` is the page's average across its queries, not any one query's.

| # | page | impr (W) | clicks | CTR | pos (avg) |
|---|---|---|---|---|---|
| 1 | /learn/7th-lord-placement-marriage-guide/ | 3,441 | 47 | 1.37% | 6.9 |
| 2 | /learn/jupiter-in-10th-house-career/ | 3,295 | 41 | 1.24% | 6.8 |
| 3 | /learn/planets-in-7th-house-marriage/ | 2,266 | 20 | 0.88% | 6.6 |
| 4 | /learn/debilitated-sun-career/ | 2,205 | 17 | 0.77% | 6.3 |
| 5 | /learn/sade-sati/ | 2,189 | 18 | 0.82% | 11.7 |
| 6 | /learn/rahu-mahadasha-ketu-antardasha/ | 1,887 | 37 | 1.96% | 7.0 |
| 7 | /learn/panch-mahapurush-yoga/ | 1,214 | 15 | 1.24% | 8.0 |
| 8 | /learn/saturn-in-10th-house-career/ | 1,030 | 20 | 1.94% | 6.8 |
| 9 | /learn/rahu-in-vedic-astrology/ | 674 | 1 | 0.15% | 8.4 |
| 10 | /learn/mangal-mars-in-vedic-astrology/ | 731 | 5 | 0.68% | 7.9 |

Not in the band but the largest page: **/learn/gochar-2026-planetary-transits/** 5,738 impressions, 28 clicks, 0.49% CTR, position **4.2** (P: 1,036 / 15 / 6.2). It is already inside the top 5, so the objective does not rank it, and its CTR is the lowest of any page above 1,000 impressions.

**Top-5 pages with at least 300 impressions (W):** gochar-2026 (4.2), career-during-sade-sati (5.4, 1,558 impr, 2.37%), marriage-mahadasha-timing (5.3, 858, 0.70%), chronic-health-issues-kundli (4.7, 695, 3.17%). Four pages. The band holds 84.

### The ten highest-impression queries — now partly nameable (#1432 export present)

Source `/tmp/gsc-query-page.json`, W, **15% coverage** (5,851 of 39,590 impressions visible; Google withholds the rest). These are the ten largest *visible* queries, not the ten largest.

| query | impr (W) | clicks | pos | serving page |
|---|---|---|---|---|
| jupiter in 10th house | 265 | 1 | 8.4 | /learn/jupiter-in-10th-house-career/ |
| sun debilitated in which sign | 187 | 1 | 6.5 | /learn/debilitated-sun-career/ |
| rahu mahadasha ketu antardasha | 165 | 5 | 6.3 | /learn/rahu-mahadasha-ketu-antardasha/ |
| yes | 142 | 0 | 3.7 / 2.6 / 3.8 | gochar-2026 (95), kundali-matching (9), marriage-mahadasha-timing (9) — not an astrology query |
| guru in 10th house | 112 | 0 | 8.5 | jupiter-in-10th-house-career |
| sun is debilitated in which sign | 79 | 0 | 4.6 | debilitated-sun-career |
| which mahadasha is best for career | 70 | 0 | 8.3 | rahu-mahadasha-career-problems |
| jupiter 10th house | 61 | 0 | 9.4 | jupiter-in-10th-house-career |
| sun debilitation degree | 52 | 0 | 6.4 | debilitated-sun-career |
| sun mahadasha | 51 | 0 | 10.7 | sun-mahadasha |

- **Cannibalisation:** none among astrology queries. Only "yes", "bhagya chart" (`/` 43, `/kundli` 3) and "rashifal" (`/hi/rashifal` 31 at 49.7, `/rashifal` 9 at 9.2) have more than one page. For "rashifal" the English page is the better ranker, and the Hindi page carries three of the largest Hindi head terms at positions 49.7–66.4.
- Of these ten, **none is at position ≤ 5 except "sun is debilitated in which sign" (4.6)** (and "yes"). Three pages (`jupiter-in-10th-house-career`, `debilitated-sun-career`, `rahu-mahadasha-ketu-antardasha`) serve six of the ten.

## 2. CTR outliers

Benchmark is the band's own **weighted CTR 1.38%** (386 clicks / 27,974 impressions, W), not a published table. Rule: position ≤ 8.1, ≥ 300 impressions. Click gap = impressions × 1.38% − clicks.

| page | impr | clicks | CTR | pos | click gap |
|---|---|---|---|---|---|
| /learn/debilitated-sun-career/ | 2,205 | 17 | 0.77% | 6.3 | **13.4** |
| /learn/planets-in-7th-house-marriage/ | 2,266 | 20 | 0.88% | 6.6 | **11.3** |
| /learn/mangal-mars-in-vedic-astrology/ | 731 | 5 | 0.68% | 7.9 | 5.1 |
| /learn/shukra-venus-in-vedic-astrology/ | 487 | 2 | 0.41% | 6.3 | 4.7 |
| /learn/jupiter-in-10th-house-career/ | 3,295 | 41 | 1.24% | 6.8 | 4.5 |
| /learn/guru-jupiter-in-vedic-astrology/ | 314 | 0 | 0.00% | 7.3 | 4.3 |
| gochar-2026 (position 4.2, outside the band; same benchmark) | 5,738 | 28 | 0.49% | 4.2 | **~51** (a position-4 page should out-pull the band, so the benchmark understates it) |

- Over-performers: `/muhurat/griha-pravesh` 3.37% (36 clicks, 1,069 impr), `/learn/10th-lord-in-6th-house-career/` 3.49%, `/numerology` 3.58%.
- **gochar-2026 is a title/meta question that #1600 already shipped**: the Moon-sign title and description merged 2026-11-29 (PR #1602). W contains that deploy, so W is **not** a score. See §3.
- **`planets-in-7th-house-marriage` and `7th-lord-placement-marriage-guide` got query-worded leads on 2026-12-01 (#1643, #1634).** Both are in the largest "changed after Google's last crawl" group (§9). Their W numbers are mostly pre-recrawl.

## 3. Post-ship scoring

Today is 2026-12-10, so a window is clean only if the deploy was on or before 2026-11-09 (start = today − 31 = 2026-11-09).

| issue | deploy | status | action this run |
|---|---|---|---|
| **#528** /ask question in GA4 | 2026-11-09 (#801) | **scoreable today** | **Posted: MET on the metric, thesis NOT met** (see below) |
| #1771 /ask `q=` in `page_location` | 2026-12-09 (#1773) | pending → **2027-01-09** | Posted once; baseline `watch.q.events` = 130 (W, pre-deploy) |
| #1093 `email=` in `page_location` | 2026-11-15 | pending → 2026-12-16 | note already there. W holds the deploy; `watch.email` 0, `watch.token` 0 in W is **not** a score |
| #1226, #1229 | 2026-11-18 | pending → 2026-12-19 | note already there |
| #1322, #1325, #1336 (muhurat) | 2026-11-21 | pending → 2026-12-22 | note already there |
| #1411, #1416, #1430 | 2026-11-23/24 | pending → 2026-12-24/25 | note already there |
| #1600 gochar-2026 CTR | 2026-11-29 | pending → 2026-12-30 | note already there |
| #1606 gochar-2027 indexed | 2026-11-29 | pending → 2026-12-30 | note already there |
| #1634, #1637 | 2026-12-01 | pending → 2027-01-01 | note already there |
| #1639, #1690 | 2026-12-01 / 12-04 | pending → 2027-01-31 | note already there |
| #1571 | 2026-11-28 | pending → 2027-02-28 | note already there |
| #1758, #1764 (festivals copy) | 2026-12-08 / 12-10 | not a traffic claim ("no GSC claim made") | none; verified by QA's phrase count, not by GA4/GSC |

Timers: **17 lines** written to `/tmp/analyst-timers.txt`, one per pending issue above (idempotent per key).

### #528 — the one verdict this run (full text on the issue)

| | predicted | actual | source, window, coverage |
|---|---|---|---|
| landing rows with a visitor-typed `q=` | 1 → 0 | **0** | `ga4.json`, W, 100% of 1,035 sessions |
| `/ask` sessions still recorded | yes | 10 sessions, 3 rows | same |
| `page_location` events carrying `q=` | (thesis: 0) | **130 of 5,467 events**, ~100 distinct locations | `ga4-page-locations.json`, W, 100% |

**Verdict:** the metric is met, and it is the wrong instrument: it reads landing rows, and the leak ran through the history `pushState` path that #1771 later found. The thesis did not hold on any day of W. Confounds: 10 landing sessions is a thin base; the 130 is events, not pageviews; GA4 thresholding can understate. Microsoft Clarity was not read (#1774).

### Misses and near-misses already on record (not re-scored)

- **#518 learn → tool routes: MISS on pages/session** (scored 2026-12-07 at 1.63 all / 1.89 organic, both under 2.0). Its primary metric (clicks on in-article calls to action) can now be read from `ga4-journeys.json`, §5.

## 4. Confounds

| confound | read this run |
|---|---|
| Concurrent ships | `git log origin/main --since=2026-11-10`: **368 non-measurement commits, 87 touching `templates/learn` or the registry** (copy claims removed, query-worded leads on 7th-house pages 12-01, in-body links 12-05, four 2027 festival pages 12-01 → 12-10, gochar-2026 title 11-29). Page-level attribution of any single movement is **not possible** from a 28-day window |
| Seasonality | `gochar-2026` is year-bound: **+4,702 of the +16,649 page-row impression gain (28.2%)**; the five largest gainers are **65.5%**. No year-earlier window exists (site is under a year of data), so the seasonal share of the rest is **not determined** |
| Was the page reachable | `llm-usage.json` L7 (2026-12-04 → 12-10): 0 5xx, 0 LLM fallbacks, 6 of 7 days recorded (12-10 is partial). `verify-production`: **28 success, 2 failure in 30 runs since 12-03**; both failures (12-08 20:24Z, 12-10 02:54Z) were followed by a success within about a minute. The 12-10 log shows `DEPLOY_GATE: timeout`; I read only that env line, and my inference is the gate waiting on a SHA a later deploy superseded (#341). I did not probe individual pages |
| Automated traffic | §6 Lever 1: 115 of 356 Direct sessions in ≥ 20-session zero-engagement cohorts |
| Sample size | 1,035 sessions in 28 days; most per-page engagement rates sit on 20–60 sessions. Treat them as direction only |

## 5. Funnel and journeys (#1070, #1534 export present this run)

`/tmp/ga4-events.json`, W: `kundli_generated` **55**, `tool_submitted` 172, `ask_answered` 109, `muhurat_searched` 36, `form_start` 33, `cta_click` 31, `matching_completed` 7, `numerology_completed` 5, `dosha_check_completed` 5, `subscribe_completed` **0**, `tool_error` 1. `muhurat_searched`, `matching_completed`, `numerology_completed` and `dosha_check_completed` carry `partial_history` (they began 2026-11-18), so their counts are lower bounds for W.

Kundli ratio (`kundli-submissions.json` vs GA4): **not computable.** The GA4 window starts 2026-11-10, but `non_probe_dates` begins 2026-11-24 and the collector's `window.from` is 2026-11-13. For reference only, server-side `non_probe` over its own 16 listed days (11-24 → 12-09) is 40; that is not comparable with GA4's 55 over a different window. Note the spike on **2026-12-04: 11 fresh generations** (typical 1–4), the same day as the LLM peak (`peak_day_measured_tokens` 137,884).

`/learn` landings (W, `ga4.json` + `ga4-journeys.json`): **752 sessions, 284 engaged (37.8%)**.

| event on `/learn` landings | sessions | events |
|---|---|---|
| `tool_submitted` | 20 | 53 |
| `kundli_generated` | 22 | 28 |
| `cta_click` | 23 | 30 |
| `ask_answered` | 14 | 37 |

That is **23 of 752 `/learn` sessions (3.1%) with a CTA click**, and 22 (2.9%) with a kundli generated. Both counts are a floor: a session can appear in more than one row, so the four sets overlap and must not be added. The 31 `cta_click` events in W are the whole count for the window (`cta_click` exists since 2026-11-03).

Short-stay landings classified (≥ 20 sessions, < 40% engaged; events from `ga4-journeys.json`):

| landing | sessions | engaged | events seen | class |
|---|---|---|---|---|
| /learn/gochar-2026-planetary-transits | 46 | 35% | **none** | **bad-intent / reference reader**: top page by impressions, no tool or CTA event in W (average engagement 33 s per `verify-first.json`) |
| /learn/planets-in-7th-house-marriage | 29 | 24% | **none** | **possible broken or bad-intent**: 2,266 impressions, no event, 49 s per engaged session (`ga4.json`; `verify-first.json` measures per session, so this is not comparable with the 33 s on gochar-2026). `page_location` also shows 10 events from an in-app browser parameter set on this URL |
| /learn/chronic-health-issues-kundli | 33 | 39% | tool_submitted 7, ask_answered 5, cta_click 4, kundli_generated 2 | works as a funnel entry |
| /learn/panch-mahapurush-yoga | 28 | 29% | tool_submitted 6, ask_answered 4, kundli_generated 2 | funnel entry despite low engagement |
| /learn/saturn-in-10th-house-career | 28 | 36% | ask_answered 6, cta_click 1, kundli_generated 1 | funnel entry |
| /learn/rahu-mahadasha-career-problems | 25 | 36% | ask_answered 2, cta_click 2, kundli_generated 2 | funnel entry |

Journeys export: 80 rows, 24 landings with any event, `truncated: false`. "Broken" is not proven for any page: I did not render them; no event does not mean the CTA failed to render.

## 6. The owner's levers

### Lever 1 — Growth against the previous window

Site level, `ga4-trend.json` and `gsc-daily.json`; W vs P.

| metric | W | P | change | note |
|---|---|---|---|---|
| GA4 sessions | 1,035 | 646 | **+60.2%** | |
| GA4 active users | 868 | 522 | +66.3% | |
| GA4 new users | 865 | 512 | +68.9% | |
| GA4 engaged sessions | 412 | 282 | +46.1% | grows slower than sessions |
| Organic Search sessions / engaged | 673 / 373 | 361 / 199 | **+86.4% / +87.4%** | the human growth |
| Direct sessions / engaged | 356 / 38 | 269 / 75 | +32.3% / **−49.3%** | automated-looking, §6 below |
| AI Assistant sessions | 6 | 10 | −40% | small numbers |
| GSC impressions (page-row sum) | 39,691 | 23,042 | **+72.3%** | |
| GSC clicks | 539 | 285 | **+89.1%** | |
| First 14 days vs last 14 days of W: GSC impressions / clicks | 15,897 / 237 → 23,693 / 302 | | +49% / +27% | still rising at the end of W |
| First 14 days vs last 14 days: GA4 sessions | 437 → 601 | | +38% | |

- **Returning users:** W 88 returning user-days of 951 active user-days = **9.3%**; P 88 of 601 = **14.6%**; **−5.3 pp**. Both windows `status: ok`, ≥ 50 user-days, so the fall is reportable. Read it as new visitors arriving faster than people return, not as retention collapsing. User-days, not people. (`ga4-daily.json` gives 9.6% on its own definition.)
- **Seasonal vs structural: not determined** (no year-earlier window). Fact: growth sits on informational article pages already at position 5–8, concentrated in a handful: the five largest gainers are 65.5% of the impression gain.
- **`admin_sessions`: 0 on all 28 days.** No internal-traffic leak from 2026-11-12.
- **Discover:** 0 clicks and 0 impressions on all 28 days. The google/organic rises are search, not Discover.
- **Anomaly days.** `spikes` is empty. `watch` lists six days; each source named:

| date | users (median 32) | source and breakdown | read |
|---|---|---|---|
| 2026-11-15 | 51 | google/organic → rahu-mahadasha-ketu-antardasha (6 sessions, 30% engaged, 53 s); GSC clicks 14, Discover 0 | real readers |
| 2026-11-28 | 48 | direct → /matching; **20 of 41 sessions zero-engagement, 17 Chrome desktop Singapore** | **~49% automated-looking**, not growth. GSC clicks 16. The GSC position spike the same day is §8, unrelated |
| 2026-12-02 | 43 | google/organic → 7th-lord; **16 of 41 zero-engagement** (Singapore desktop 6, China 3) | **~39% automated-looking** |
| 2026-12-05 | **62** (highest of W) | google/organic → jupiter-in-10th, plus a direct cluster at 0% engagement; **15 of 45 zero-engagement** (Chrome desktop Singapore 8, Indonesia 3, Vietnam 2) | mixed: ~33% automated-looking, the rest real readers. GSC clicks 29, Discover 0 |
| 2026-12-06 | 52 | google/organic → saturn-in-10th (37% engaged, 94 s) | real readers |
| 2026-12-07 | 42 | google/organic → 7th-lord (23% engaged, 67 s) | real readers, low engagement |

- **Automated share of Direct (#1364, `ga4-cohorts.json`, W, 101% coverage):** **115 of 356 Direct sessions (32%)** fall in 2 cohorts of ≥ 20 sessions at 0% engagement. The listed rows (the rows the file lists carry 318 of the 356 Direct sessions; the file counts 144 cohorts in all) put **216 sessions in cohorts with 0 engaged sessions at any size**. Direct engaged rate **10.7%** (38 / 356). Organic Search: **0** such cohorts.

### Lever 2 — Where time is spent

`verify-first.json` (basis: GA4 engaged sessions, W) and `ga4.json` landings folded for trailing slash and query string.

| page | sessions | engaged | engaged rate | avg engaged time | GSC impr | pos |
|---|---|---|---|---|---|---|
| /muhurat/griha-pravesh | 46 | 36 | **78%** | 87 s | 1,069 | 6.8 |
| / | 59 | 32 | 54% | 226 s | 258 | 5.9 |
| /learn/rahu-mahadasha-ketu-antardasha | 50 | 26 | 52% | 123 s | 1,888 | 7.0 |
| /learn/7th-lord-placement-marriage-guide | 60 | 24 | 40% | 70 s | 3,441 | 6.9 |
| /learn/jupiter-in-10th-house-career | 48 | 22 | 46% | 59 s | 3,295 | 6.8 |
| /learn/career-during-sade-sati | 38 | 20 | 53% | **244 s** | 1,558 | 5.4 |
| /learn/10th-lord-in-6th-house-career | 33 | 20 | 61% | 119 s | 774 | 7.0 |
| /learn/gochar-2026-planetary-transits | 46 | 16 | **35%** | **33 s** | 5,738 | 4.2 |
| /learn/debilitated-sun-career | 23 | 14 | 61% | 121 s | 2,205 | 6.3 |
| /learn/sade-sati | 28 | 13 | 46% | 179 s | 2,189 | 11.7 |

Sitewide, GA4 W: 412 engaged of 1,035 sessions (39.8%), total engagement 103,749 s. The tool pages: `/kundli` 20 sessions (40% engaged, 432 s per engaged session), `/numerology` 19 (42%), `/matching` 15 (**20%**), `/panchang` 13. `/muhurat/griha-pravesh` is the best-engaged landing, and 17 of its 46 sessions fired `muhurat_searched` (the tool completion event).

### Lever 3 — Errors

| route / check | read | tracked |
|---|---|---|
| 5xx by route (`llm-usage.json`, 2026-12-04 → 12-10, 6 of 7 days recorded) | **0** | – |
| LLM fallbacks | **0** | – |
| LLM cache | 141 calls, 79 hits (56%). `natal` 73 calls, 67% hits, **6,670 tokens per measured call**; `ask` 31 calls, **0% hits**, 2,004 tokens per call; `rashifal` 28/28 hits | #925 (Peak day used 83% of Groq daily budget) is open |
| Groq peak day | **2026-12-04, 137,884 measured tokens ≈ 69% of the 200,000 TPD** the CLAUDE.md figure describes. The same day had 11 fresh kundli generations | #925 |
| `verify-production` since 2026-12-03 | 28 success / 2 failure; failures followed by a success ≤ 1 min | #341 (deploy gate wait) |
| `tool_error` GA4 events | 1 in W (#1411, #1416 pending 12-24) | scored on those issues |

### Lever 4 — Search demand

Pages by default, so "queries at 6–20" means pages; query evidence is the 15% partial view and is labelled.

| theme | evidence (W) | existing page | note |
|---|---|---|---|
| Sade Sati duration/timing | queries "after how many years sade sati comes" pos 26.4, "sade sati comes after how many years" 21.0, "next sade sati" 59.4, "sade sati periods" 47.3, "2nd sade sati in life" 32.3 (visible 15% only) | `/learn/sade-sati/` (page avg pos 11.7, 2,189 impr) | page exists; **#1748 open** |
| 10th-house/Jupiter family | "jupiter in 10th house" 265 impr at 8.4; "guru in 10th house" 112 at 8.5; "jupiter 10th house" 61 at 9.4; "jupiter in pisces 10th house" 33 at 6.9 | `/learn/jupiter-in-10th-house-career/` | one page serves four phrasings; no second page needed |
| Sun debilitation | "sun debilitated in which sign" 187 at 6.5; "sun debilitation degree" 52 at 6.4 | `/learn/debilitated-sun-career/` | highest click gap in §2 |
| 7th-lord combinations | "7th lord" 0 → 43 impr at 6.8; "7th house lord saturn in 12th house spouse" 0 → 43 at 8.3 | `/learn/7th-lord-placement-marriage-guide/` | new in W |
| "Which mahadasha is best for career" | 27 → 70 impr at 8.3 | `/learn/rahu-mahadasha-career-problems/` | page title says Rahu, query is generic |
| Sun Mahadasha | "sun mahadasha" 3 → 51 at 10.7; page 744 impr, 15 clicks | `/learn/sun-mahadasha/` | |
| Hindi rashifal | "rashifal" 31 impr at **49.7**, "राशिफल" 20 at 66.4, "rashi bhavishya" 21 at 53.3 | `/hi/rashifal` | position tail; the English `/rashifal` at 9.2 for the same word |
| Vimshottari Dasha | "vimshottari dasha" 21 impr at 44.8; page avg 7.0 → **11.1** (453 impr) | `/learn/vimshottari-dasha-explained/` | page exists |

Queries with **no page**: none identified in W among visible queries (no visible query had a missing-topic signature). Not determined for the 85% of impressions behind hidden queries.

### Lever 5 — Content opportunities (dates only from `festival_registry.py`)

| festival | 2026/27 date in registry | page in `templates/learn/` | days from today |
|---|---|---|---|
| Vivah Panchami | **2026-12-14** | **none** | 4 |
| Gita Jayanti | **2026-12-20** | **none** | 10 |
| Dattatreya Jayanti | **2026-12-23** | **none** | 13 |
| Makar Sankranti / Pongal | 2027-01-15 (registry) | `makar-sankranti-2027` (deployed 12-01; **Discovered - currently not indexed**) | 36 |
| Vasant Panchami | 2027-02-11 (registry) | `vasant-panchami-2027` (12-08; unknown to Google) | 63 |
| Maha Shivratri, Holi, Ugadi | in the registry, 2027 | pages deployed 12-09 / 12-10, unknown to Google | |

- **Measured lead time:** Makar Sankranti 2027 was still uncrawled 9 days after deploy (posted on #1749). Pages for the three December dates would not be indexed in time unless merged within days. #1749 is open and covers them; four of its slices were spent on February–April 2027 dates.
- **Annual pages whose year is ending:** `gochar-2026-planetary-transits` (top page by impressions, 5,738) loses relevance after 2026-12-31. Its successor `gochar-2027-planetary-transits` is **Discovered - currently not indexed** with 0 impressions; #1606 scores 2026-12-30.
- **Already past:** `diwali-muhurat-2026` 74 → 4 impressions, `karva-chauth-2026` 2 impressions. Expected decay.

### Lever 6 — Index status (`index-status.json`, generated 2026-12-10T04:35Z, 219 of 219 URLs inspected, 0 errors)

| state | URLs |
|---|---|
| Submitted and indexed | 170 |
| Crawled - currently not indexed | 24 |
| Discovered - currently not indexed | 15 |
| URL is unknown to Google | 10 |

Of the 49 not indexed, **7 have impressions in W** (largest: `ashwini-nakshatra` 13, `marriage-delayed` 10). Hubs `/muhurat`, `/dasha`, `/panchang` are Discovered/unknown (#1714 open).

**Changed after Google's last crawl: 143 URLs.** The highest-value ones, by W impressions:

| page | impr (W) | last crawl | changed |
|---|---|---|---|
| /learn/7th-lord-placement-marriage-guide/ | 3,441 | 2026-11-23 | 2026-12-01 |
| /learn/planets-in-7th-house-marriage/ | 2,266 | 2026-11-25 | 2026-12-01 |
| /learn/sade-sati/ | 2,189 | 2026-11-20 | 2026-11-26 |
| /learn/saturn-in-10th-house-career/ | 1,030 | 2026-11-04 | 2026-11-27 |

For the first two, W cannot show the effect of the 12-01 lead edits (§2).

### Lever 6b — The five exports wired 2026-12-08

| export | present | what it showed |
|---|---|---|
| `gsc-query-page.json` (#1432) | yes | §1 table; 15% coverage |
| `gsc-page-daily.json` (#953) | yes | settled two open "cause not determined" items (§8) |
| `ga4-page-locations.json` (#1237) | yes | `q=` 130 events (leak, pre-fix); `email=` 0, `token=` 0, **but W starts before #1093's deploy (2026-11-15), so that zero is not a score**; `city=` 16 events on `/panchang` (15), `/muhurat` (1) are a location parameter, not yet raised |
| `ga4-journeys.json` (#1534) | yes | §5 |
| `ga4-cohorts.json` (#1364) | yes | §6 Lever 1 |

### Lever 7 — Measurement gaps

| gap | in last three reports? | status |
|---|---|---|
| The ten highest-impression queries cannot be named | yes (12-06, 12-07, 12-08) | **structural**: 85% of impressions are hidden queries; the export is as good as it gets. Not a fileable issue |
| Site-level position spike 11-28 → 11-30, and 36 clicks on 11-23 | yes | **closed this run** with `gsc-page-daily.json` |
| `ga4-daily.json` sessions vs `ga4.json` sessions | yes: 4, 5, 3 gap in the last three | this run **1,038 vs 1,035 (+3, 0.3%)**. Cause not determined (a day-boundary effect is plausible). Not filed: a 0.3% reconciliation difference, not an unmeasurable quantity |
| Seasonal share of growth | yes | needs a year-earlier window; none exists. Not fileable |
| Landing × event export, query × page, page × day, page_location, cohorts | **no longer gaps** | all five present |
| 5xx by route, all days | partly | 6 of 7 days recorded; the missing day is today (partial) |
| Cause of the 12-08 and 12-10 `verify-production` failures | – | not read beyond one env line |
| Microsoft Clarity URL capture | – | **#1774 open** |

**No new issue filed.** Every finding that needs action already has an open issue: #1748 (sade-sati), #1749 (festival pages), #1600 (gochar-2026 title), #1606/#1571 (gochar-2027 indexing), #1714 (hubs), #1774 (Clarity URLs), #925 (Groq budget), #341 (deploy gate).

## 7. Decay

W vs P, `gsc-trend-page.json` (100% coverage), pages with ≥ 100 impressions in W and position worse by ≥ 2:

| page | impr P → W | clicks P → W | position P → W | note |
|---|---|---|---|---|
| /learn/sade-sati/ | – → 2,189 | – → 18 | 6.6 → **11.7** | §8; #1748 |
| /learn/vimshottari-dasha-explained/ | – → 453 | – → 3 | 7.0 → **11.1** | no open issue found for this page |
| /learn/rahu-in-vedic-astrology/ | 75 → 674 | 1 → 1 | 6.3 → 8.4 | impressions rose 9×, clicks did not (0.15% CTR) |
| /numerology | – → 307 | – → 11 | 5.4 → 8.1 | |
| /matching | – → 118 | – → 5 | 8.1 → 10.5 | #1076 open |
| /hi/rashifal | – → 138 | – → 0 | 9.4 → **44.6** | |

Impression decay at roughly flat position: **`/learn/rahu-mahadasha-ketu-antardasha/` 3,606 → 1,887 (−48%), clicks 52 → 37 (−29%), position 6.5 → 7.0.** It is still the page with the most clicks per impression in the band's top ten (1.96%). The visible head query "rahu mahadasha ketu antardasha" went 380 → 165 impressions at position 7.6 → 6.3 (partial query view). **Cause not determined**; no page edit in W was identified for it. Pages gone from search in W: `pushya-nakshatra` (165 → 0), `rohini-nakshatra` (55 → 0), `jupiter-remedies` (50 → 0), `santan-prapti-children-in-kundli` (26 → 0); `pushya-nakshatra`, `jupiter-remedies` and `santan-prapti-children-in-kundli` are among the four stalled pages #1690 links to from indexed articles (an index capture on or after 2026-12-18 will say whether that worked).

## 8. Items settled this run (page-daily export)

| earlier open question | answer from `gsc-page-daily.json`, W |
|---|---|
| Site position 8.8 / 8.3 / 9.4 on 11-28 → 11-30 | **`/learn/sade-sati/`: position 15.0 on 11-27, then 24.5, 25.8, 31.4 on 11-28 → 11-30, 10.7 on 12-01.** Dated `/panchang/*` pages were 1.7%, 1.3%, 3.1% of impressions on those days |
| 36 clicks on 2026-11-23 | spread over many pages, none above 4 clicks; **broad, not a burst on one page** |
| Cause of the sade-sati excursion | **not determined.** `sade-sati.html` was edited 2026-11-26 (commit `77d0fe1c`, #1511), the day before the first bad day. The page has not returned to its 11-10 → 11-20 level (6.5 → 8.7 by simple daily mean, 12-02 → 12-07) |

## 9. What I could not determine, and the one measurement that settles it

| not determined | what would settle it |
|---|---|
| Whether the +72% impressions is structural or seasonal | a window one year back (the property has none); until then, only the `gochar-2026` share (28.2%) is attributable to the calendar |
| Cause of the rahu-mahadasha-ketu-antardasha impression drop (−48%) | `gsc-page-daily.json` with the date of the fall, plus a recrawl timestamp for the page (the index capture shows it) |
| Cause of the sade-sati excursion | the Search Console URL Inspection live test on 2026-11-27 versus the served HTML; I cannot replay a past day |
| Whether `/learn/planets-in-7th-house-marriage` and `/learn/gochar-2026-planetary-transits` CTAs render and are seen | a browser-level check of the in-article call to action; GA4 shows 0 CTA events on both landings in W, which cannot separate "broken" from "not clicked" |
| The ten highest-impression queries | not obtainable: 85% of impressions are anonymised |
| Cause of the two `verify-production` failures | the failed step's log (I read one line) |

_Analyst, 2026-12-10. Comments posted this run: #528 (score), #1771 (pending), #1748 and #953 (page-daily evidence), #1749 (indexing lead time). Read-only on code._
