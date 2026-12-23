# Analyst report — 2026-12-23

**Windows.** W = **2026-11-23 → 2026-12-20** (28 days, ends 3 days back; GSC lags 2–3 days, GA4 24–48h). P = **2026-10-26 → 2026-11-22** (previous 28 days; `ga4-trend.json` and `gsc-trend-page.json` state it). Every number below was read from the files in `/tmp` this run, except rows marked "as posted on the issue".

**Coverage, read first.**

| export | dimension | coverage | truncated |
|---|---|---|---|
| `gsc-band.json`, `gsc-all.json`, `gsc-trend-page.json`, `gsc-page-daily.json`, `gsc-daily.json` | page / date | 100% of 48,406 impressions (rows sum to 48,557 because a query can sit on two pages; band prints 118 rows = 69%, 33,438 impr) | no |
| `gsc-trend-query.json`, `gsc-query-page.json` | query | **20%** (Google withholds the rest; query-page rows hold 9,789 impr) | no |
| `ga4.json` | landing × channel | 100% of 1,312 sessions (rows sum to 1,315; 229 rows, 159 landings, 139 distinct paths after folding query string and trailing slash) | no |
| `ga4-daily.json` | date | 28 of 28 days with traffic; daily rows sum to 1,317 vs 1,312 in `ga4-trend.json` (GA4 per-day vs per-window dedupe, 5 sessions) | no |
| `ga4-trend.json`, `ga4-cohorts.json`, `ga4-page-locations.json`, `ga4-events.json`, `ga4-journeys.json`, `ga4-anomalies.json`, `gsc-discover.json` | | 100% (cohorts 101%) | no |
| `index-status.json` | sitemap URL | 245 of 245 inspected, 0 errors; 245 of 2,000 daily calls | no |
| `kundli-submissions.json`, `llm-usage.json`, `verify-first.json` | | server-side / app | n/a |

All optional exports were present this run.

---

## 0. The answer

| | W (2026-11-23 → 12-20) | P (2026-10-26 → 11-22) | change |
|---|---:|---:|---:|
| GA4 sessions | 1,312 | 800 | **+512 (+64.0%)** |
| GA4 active users | 1,116 | 666 | +450 (+67.6%) |
| GA4 engaged sessions | 459 | 347 | +112 (+32.3%) |
| Engaged rate (engaged ÷ sessions) | 35.0% | 43.4% | **−8.4 pp** |
| GSC impressions (page-row sum) | 48,557 | 31,106 | **+56.1%** |
| GSC clicks (page-row sum) | 620 | 416 | +49.0% |
| Returning share of user-days | 9.0% (110 of 1,220) | 11.8% (88 of 746) | **−2.8 pp** |

- **Organic Search is the real growth:** 785 sessions vs 515 (+270, +52.4%), engaged 403 vs 294 (+109), engaged rate 51.3%. Direct adds +238 sessions (281 → 519) and its engaged sessions are flat at 52 → 52.
- **Not growth:** 253 of 519 Direct sessions (48.8%) sit in 3 cohorts of ≥ 20 sessions at 0% engagement, the largest Chrome / desktop / Singapore at 202. Organic Search has 0 of 785 in such cohorts. 253 is a lower bound (182 more Direct sessions sit in cohorts under 20 and are not judged).
- **New search surface:** `/hi/rashifal` went from about 10 impressions a day to **347 on 2026-12-11** and held 265–417 a day after. W total **3,444 impressions, 34 clicks, position 30.7**, from 12 impressions in P. That step is also why site-level average position fell from 6.8 (12-10) to 11.2 (12-11): a new low-position surface, not a ranking loss on existing pages.
- **Open decay (tracked, #2074):** excluding `/hi/rashifal`, daily impressions fell from about 1,818 (12-04..12-13) to about 1,353 (12-14..12-20), −26%, and clicks from 24.7 to 18.7 a day (−24%), at flat position. Read in §5.
- **Against OBJECTIVE.md (ten highest-impression pages into the top 5):** 1 of the 10 busiest pages is at position ≤ 5.0 (`gochar-2026` at 3.9); 0 of the 10 highest-opportunity band pages is (§1).
- **Scoring this run:** #1067 MET (GA4 half), #1175 no measurable effect (§2). All other issues with a `thesis:` are either already scored, or pending with a timer.

---

## 1. The 6–20 band against OBJECTIVE.md

Page mode, W = 2026-11-23 → 12-20. `gsc-band.json`: **118 pages at position 6–20, 33,438 impressions (69% of 48,406), 438 clicks, weighted CTR 1.31%**; median CTR of the 29 band pages with ≥ 200 impressions is 1.16%. Position is the page's average across its queries, not any one query's.

| # | page | impr (W) | clicks | CTR | pos W | pos P | impr P | read |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 1 | `/learn/7th-lord-placement-marriage-guide/` | 5,756 | 87 | 1.51% | 7.1 | 7.1 | 1,634 | impressions ×3.5 at flat position; 12-18..12-20 slip to 7.6–8.4 |
| 2 | `/learn/jupiter-in-10th-house-career/` | 3,887 | 48 | 1.23% | 6.8 | 7.0 | 2,273 | impressions halve from 12-14 (161 → 75 a day) |
| 3 | `/learn/planets-in-7th-house-marriage/` | 2,543 | 17 | **0.67%** | 6.5 | 6.8 | 1,503 | CTR outlier (below median 1.16%) |
| 4 | `/learn/sade-sati/` | 2,000 | 11 | 0.55% | **12.7** | 6.7 | 1,971 | position fell 6 places; daily impressions 88 (12-13) → 6–11 (12-17..20) |
| 5 | `/learn/debilitated-sun-career/` | 1,674 | 14 | 0.84% | 6.6 | 6.5 | 2,840 | impressions −41% |
| 6 | `/learn/rahu-mahadasha-ketu-antardasha/` | 1,683 | 34 | 2.02% | 7.2 | 6.5 | 3,307 | clicks 59 → 34; open #1791 |
| 7 | `/learn/panch-mahapurush-yoga/` | 1,224 | 7 | **0.57%** | 7.8 | 7.2 | 1,089 | CTR outlier |
| 8 | `/learn/saturn-in-10th-house-career/` | 1,274 | 27 | 2.12% | 6.3 | 7.5 | 520 | improved 1.2 places, impressions ×2.4 |
| 9 | `/muhurat/griha-pravesh` | 1,411 | 38 | 2.69% | 6.8 | 6.5 | 480 | impressions ×2.9; 12-14..20 falls to 26 a day |
| 10 | `/learn/rahu-in-vedic-astrology/` | 755 | 10 | 1.32% | 9.1 | 7.5 | 232 | slipped 1.6 places |

**Outside the band:** `/learn/gochar-2026-planetary-transits/` 5,190 impressions, 21 clicks, **CTR 0.40% at position 3.9** (P: 3,402 impr, 27 clicks, position 5.0). The largest CTR gap at a top-5 position on the site. Most of its visible query rows are junk (`yes` 53 impr, `ha` 7, `moon gochar 2026` 50 at 9.6), query coverage is partial. Tracked by **#1922** (open); #1600 scores the title change on 2026-12-30.

**Top 5 or better:** 14 pages, 6,365 impressions, 48 clicks.

**Not claimed:** the quarter's lever names queries; with `--by query` at 20% coverage I cannot rank the ten highest-impression *queries*, so this table is pages. The top visible queries (`gsc-query-page.json`, 20% of impressions): `rashifal` 1,310 impr at 26.0 → `/hi/rashifal`; `aaj ka rashifal` 545 at 35.5; `jupiter in 10th house` 320 at 8.1 → `jupiter-in-10th-house-career` (1 click); `rahu mahadasha ketu antardasha` 152 at 7.9; `7th house lord saturn in 12th house spouse` 130 at 8.5 (0 clicks).

---

## 2. Post-ship scoring

Issues closed in the last 45 days (since 2026-11-08) that carry a traffic or measurement `thesis:` + `metric:`. A window is clean when its start (today − 31 = 2026-11-22) is on or after the deploy.

**Scored this run (posted once on the issue):**

| issue | predicted | actual (W) | verdict |
|---|---|---|---|
| **#1067** `dasha_deep_dive_viewed` etc. fire on full loads (PR #1150, deployed 2026-11-17) | `dasha_deep_dive_viewed` > 0 in a clean 28 days | **6** (reference 2 in 2026-10-19 → 11-15). Headless "Analytics is not defined" check: no export | **MET** on the GA4 half; the other half is not measurable. 6 vs 2 is four events, not a rate change |
| **#1175** tool pages link articles (PR #1179, 2026-11-17) | structural: tool pages with ≥ 2 article links 3 → 10 of 10 (closed on production evidence); thesis: readers pass between articles and tools | Organic `/learn` pages/session **1.62 (513 sessions)** vs 1.56 (304) reference; 29 of 969 `/learn` landing sessions (3.0%) have `tool_submitted`; 22 of 36 `cta_click` point at a tool | **No measurable effect** (+0.06, inside window noise); not a verifiable miss on crawl equity |

**Already scored by earlier runs (not re-posted; verdicts as posted on the issue):**

| issue | verdict (as posted) |
|---|---|
| #1075 rahu-ketu headings | **MISS** (scored 2026-12-19) |
| #1074 dated panchang titles | **MISS** (CTR 0.37% vs ≥ 4.0%) |
| #1072 mahadasha-best-for-career | **MISS** (position 8.8, 0 clicks) |
| #1073 jupiter-in-10th headings | **MISS** on the stated metric (position 7.77 > 7.5) |
| #1322, #1325, #1336 muhurat landing | **MISS**, **MISS on all three bars**, **MISS** (scored 2026-12-22) |
| #1066 `city=` strip, #1093 `email=` strip | **MISS** on the stated metric / by one event, not on `/unsubscribe` |
| #1229 login / language / share | **PARTIAL**: `login` still absent from GA4 (see below) |
| #1069 drop `user_identified` | **MET** on the first half |
| #1068 kundli GA4 vs server | ratio not computable |
| #1065 index-status | **MISS** on the primary metric (4 of 5) |
| #1277, #1178 | MET / not scoreable from GA4 |
| #1071 | guard half **MET**; primary pending |

**Tallies of what is posted:** of the traffic-moving ships scored (#1072, #1073, #1074, #1075, #1322, #1325, #1336) every one is a **MISS**; the only HITs are measurement-tooling issues. A ship that moved nothing is the finding: headings and titles on pages already at position 6–8 have not moved position or CTR in 28 days.

**Pending, with a timer written to `/tmp/analyst-timers.txt` (11 lines):**

| issue | scoreable from | what the window needs |
|---|---|---|
| #1430 empty-7th section | 2026-12-25 | deploy 2026-11-24 10:12Z; first clean window 11-25 → |
| #1070 funnel instrumentation | 2026-12-25 | last slice PR #1446 on 2026-11-24 |
| #1600 gochar-2026 title | 2026-12-30 | deploy 2026-11-29 05:11Z; #1922 open on the same page |
| #1606 gochar-2027 links | 2026-12-30 | crawl of `gochar-2027` (crawled 2026-12-13, 119 impr in W) |
| #1748 sade-sati H2 | 2027-01-11 | deploy 2026-12-11; the page's impressions collapse from 12-14 (§5) |
| #1905 homepage "Coming up" strip | 2027-01-11 | **structural read already satisfied on this capture**: `makar-sankranti-2027` lastCrawl 2026-12-22T10:26Z, "Submitted and indexed" (baseline 12-16: Discovered, null). #1636's request and #1690's links push the same URL, so attribution is not separable; scored on the date as the note says |
| #1690, #1639, #1926 | 2027-01-31 | GSC window 2027-01-01..01-28 |
| #1571, #1071 (primary) | 2027-02-28 | `gochar-2027` window ending 2027-02-25: ≥ 300 impr at position ≤ 10. W reading: **119 impressions** |

**Unscoreable / never scoreable on these exports:** #1067's headless half; #1069's `content_group` coverage; #1070's per-tool completion (custom dimensions unregistered, #1834); `login` — **0 `login` events in W** (20 event names, none is `login`); a server-side sign-in count exists since #1861 but the export is not yet wired (#1895, owner act).

---

## 3. Confounds, before any delta

| confound | measured |
|---|---|
| Concurrent ships | `git log origin/main` 2026-11-23 → 2026-12-20: **454 commits**, 222 after removing automated measurement / report commits, 40 mention `/learn page` or 2027 (festival pages, #1749 slices 4–26, Rashifal 2027 hub, festival-copy slices). No holdout, so a site-level delta cannot be attributed to any one of them |
| Window-edge ships | 12-11: `/learn/sade-sati/` H2 (#1809), `/kundli` mobile hero (#1821), festival-copy slices; 12-15: sitemap lastmod (#1898), homepage strip (#1905); 12-21: security headers + self-hosted htmx (#2056). None precedes the 12-14 step in §5 except the 12-11 group, so the 12-14 onset is not explained by a ship |
| Seasonality | December; `gochar-2026` is a year-keyed page and its daily impressions fell 238 → 87 (12-04..12-13 vs 12-14..12-20) at position 3.2–4.3, which looks like end-of-year demand; I cannot confirm it from a single year |
| Page reachable? | `verify-production.yml` last 60 runs: 56 success, 2 failure, 2 cancelled (2026-12-18 → 12-22). `llm-usage.json` 7 days to 2026-12-23: **0 fallbacks, 0 HTTP 5xx**. Traffic on these pages was not to broken pages |
| Automated traffic | 253 of 519 Direct sessions zero-engagement cohorts; 0 spikes, 1 watch day (12-15) |
| Sample size | `/hi/rashifal` has 29 sessions in W against 3,444 impressions; most page-level CTR and engagement comparisons below 30 sessions are noise |

---

## 4. The owner's levers

### 4.1 Growth

| source | W | P | change |
|---|---:|---:|---:|
| GA4 sessions (`ga4-trend.json`) | 1,312 | 800 | +64.0% |
| Organic Search sessions | 785 | 515 | +52.4% |
| Direct sessions | 519 | 281 | +84.7% (253 in zero-engagement cohorts) |
| AI Assistant | 6 | 5 | +1 |
| Organic Social / Referral | 1 / 1 | 0 / 0 | new, 1 session each |
| New users | 1,115 | 659 | +69.2% |
| GSC impressions | 48,557 | 31,106 | +56.1% |
| GSC clicks | 620 | 416 | +49.0% |
| Discover (`gsc-discover.json`) | 0 clicks, 0 impressions | | none |
| Returning (user-days) | 110 of 1,220 (9.0%) | 88 of 746 (11.8%) | −2.8 pp; both windows `ok` and ≥ 50 user-days, so this is **down** |
| `admin_sessions` per day | 0 on all 28 days | | no internal-traffic leak |

**Which pages drive the change (GSC impressions P → W):** `7th-lord-placement-marriage-guide` 1,634 → 5,756 (**+4,122**, clicks 16 → 87); `/hi/rashifal` 12 → 3,444 (+3,432); `gochar-2026` 3,402 → 5,190 (+1,788); `jupiter-in-10th-house-career` 2,273 → 3,887 (+1,614); `planets-in-7th-house-marriage` +1,040; `griha-pravesh` 480 → 1,411. Those six pages are about 74% of the +17,451 impression gain (12,927). **Structural vs seasonal:** the 7th-lord and Hindi gains are structural (a new query surface at a held position), the `gochar-2026` page is seasonal and falling.

**Anomaly days.** `spikes`: none. `watch`: **2026-12-15** — 67 active users vs median 41 (threshold 51); top source Direct → `/learn/7th-lord-placement-marriage-guide/` (11 sessions) and `/learn/planets-in-7th-house-marriage/` (10); **18 of 56 sessions with zero engagement** (Chrome/desktop/Singapore 14, India 2, Safari/mobile/Germany 2); the rest look like readers (for example 3 Google-organic sessions on `/learn/rahu-in-vedic-astrology/` averaging 423 s). GSC clicks that day 24 (window mean 22). **Mixed: part automated, part ordinary search; not growth.** Discover is 0 on that date.

### 4.2 Where time is spent (`verify-first.json`, `ga4.json`)

| page (W) | sessions | engaged | engaged rate | avg engagement s | impr | pos |
|---|---:|---:|---:|---:|---:|---:|
| `/learn/7th-lord-placement-marriage-guide` | 121 | 45 | 37% | 76 | 5,756 | 7.1 |
| `/` | 79 | 45 | 57% | **219** | 306 | 5.9 |
| `/learn/jupiter-in-10th-house-career` | 58 | 29 | 50% | 99 | 3,887 | 6.8 |
| `/muhurat/griha-pravesh` | 57 | 41 | **72%** | 61 | 1,411 | 6.8 |
| `/learn/planets-in-7th-house-marriage` | 50 | 10 | 20% | 16 | 2,543 | 6.5 |
| `/learn/rahu-mahadasha-ketu-antardasha` | 43 | 18 | 42% | 133 | 1,683 | 7.2 |
| `/learn/career-during-sade-sati` | 42 | 21 | 50% | **200** | 1,663 | 5.3 |
| `/learn/gochar-2026-planetary-transits` | 42 | 8 | 19% | 22 | 5,190 | 3.9 |
| `/hi/rashifal` | 29 | 15 | 52% | 25 | 3,444 | 30.7 |
| `/learn/chronic-health-issues-kundli` | 29 | 14 | 48% | **231** | 785 | 4.8 |

The tool funnels you can see (`ga4-events.json`, W): `tool_submitted` 257, `ask_answered` 112, `kundli_generated` 66, `muhurat_searched` 53, `cta_click` 36, `share` 28, `numerology_completed` 7, `matching_completed` 6, `dosha_check_completed` 5, `subscribe_completed` 1. `/` carries `tool_submitted` in 37 of 79 sessions and `kundli_generated` in 26; `/muhurat/griha-pravesh` 26 of 57 sessions searched. Only **29 of 969 (3.0%)** `/learn` landing sessions have `tool_submitted` (#2069 is open).

**Short-stay landings, classed from `ga4-journeys.json` (events per landing, #1534):**

| landing | engaged rate / avg s | tool events | class |
|---|---|---|---|
| `gochar-2026` | 19% / 22 | `scroll` 1, nothing else | bad-intent (junk-query traffic, no tool exposure); the page answers a year, the visitor leaves |
| `planets-in-7th-house-marriage` | 20% / 16 | `scroll` 2 | bad-intent or automated: 10 Direct sessions at 0 engagement on 12-15 sit here |
| `7th-lord-placement-marriage-guide` | 37% / 76 | 1 `tool_submitted`, 1 `kundli_generated` of 121 | the widest page, nearly no tool hand-off; not broken (45 engaged) |
| `/hi/rashifal` | 52% / 25 | `scroll` 3 | not enough sessions (29) |

### 4.3 Errors

| source | read |
|---|---|
| `llm-usage.json` (7 days, to 2026-12-23) | 135 calls, 105 cache hits (**77%**), 30 misses, 256,256 input + 30,244 output tokens, **0 fallbacks**, **0 HTTP 5xx** (6 of 7 days recorded) |
| by route | `natal` 92 calls, 89% hit, 6,749 tokens/call; `rashifal` 25 calls, 92% hit, 4,361 tokens/call; `ask` 15 calls, **0% hit**, 2,014 tokens/call; `today` 3 calls, 0% hit |
| peak day | 2026-12-18, 140,856 measured tokens against the ~200,000 TPD ceiling (70%); peak model-day 79,826 on `openai/gpt-oss-20b` |
| `verify-production.yml` | last 60 runs (2026-12-18 22:14Z → 12-22 23:09Z): 56 success, 2 failure, 2 cancelled; the 12 most recent are all success |
| GA4 `tool_error` | 1 in W |
| Tracking issues | no route has errors in `llm-usage.json`, so none needs an issue; the 2 failed `verify-production` runs are not named here because the run list does not carry a cause |

### 4.4 Search demand

Query export covers **20%** of impressions (9,789 of 48,406 in `gsc-query-page.json`); themes below are visible-share only.

| theme | impressions / position (visible rows) | serving page | read |
|---|---|---|---|
| Hindi/English "rashifal", "aaj ka rashifal", "today rashifal" | `rashifal` 1,310 at 26.0; `aaj ka rashifal` 545 at 35.5; `today rashifal` 234 at 32.2; `आज का राशिफल` 162 at 35.9 | `/hi/rashifal` (all four); `/rashifal` has 171 impr at 8.0 | demand exists at position 26–36; all four map to one page, so there is no query without a page. A daily-intent query served by a page ranking at 30 |
| "jupiter in 10th house", "guru in 10th house" | 320 at 8.1, 111 at 8.0, 76 at 8.8 | `jupiter-in-10th-house-career` | 1 click on 320 impressions: band query, existing page |
| "7th lord" and spouse-meeting variants | 130, 100, 60, 41, 39, 38 impr at 5.1–9.5 | `7th-lord-placement-marriage-guide` | the top page by impressions; 0 clicks on the two largest rows |
| "sade sati" definitional ("after how many years", "periods", "next sade sati") | 28, 28, 26, 25 impr at 21–66 | `/learn/sade-sati/` | position 12.7; H2 added in #1809, scored 2027-01-11 |
| "gochar 2026", "moon gochar 2026" | 15 at 6.9, 50 at 9.6, junk `yes` 53 at 3.4 | `gochar-2026` | page ranks 3.9 with 0.40% CTR (#1922) |
| "bhagya chart" | 53 at 4.9 | `/` | brand-adjacent |

I do not propose pages. No visible query in the top rows lacks a serving page.

### 4.5 Content opportunities (festival dates from `festivals.py`; time-bound, next 8 weeks to 2027-02-20)

| date | festival | page | index status (`index-status.json`, 2026-12-23) |
|---|---|---|---|
| 2026-12-23 (today) | Dattatreya Jayanti | `/learn/dattatreya-jayanti-2026/` | **URL is unknown to Google**, 0 impressions: the festival is today, so it cannot rank for it |
| 2027-01-15 | Makar Sankranti | `/learn/makar-sankranti-2027/` | **Submitted and indexed**, crawled 2026-12-22T10:26Z, 0 impressions yet |
| 2027-01-15 | Pongal (Thai Pongal) | `/learn/pongal-2027/` | **Submitted and indexed**, crawled 2026-12-22T06:49Z, 0 impressions yet |
| 2027-02-11 | Vasant Panchami | `/learn/vasant-panchami-2027/` | Submitted and indexed, crawled 2026-12-12, 23 impressions |

**Annual pages whose year is ending:** `gochar-2026` (5,190 impressions, top page, falling since 12-14) hands over to `gochar-2027-planetary-transits` (indexed, crawled 2026-12-13, **119 impressions**); `/learn/rashifal-2027/` is indexed, 5 impressions; `/hi/learn/rashifal-2027/` is now **Submitted and indexed** (crawled 2026-12-22T09:11Z, 0 impressions). `festivals.py` carries four dated entries (three dates) in the next eight weeks; every one has a `/learn` page.

### 4.6 Index status (`index-status.json`, generated 2026-12-23T01:25Z)

| count | value |
|---|---:|
| inspected | 245 of 245 (0 errors) |
| indexed | 205 |
| not indexed | **40** (23 Crawled – not indexed, 9 URL unknown to Google, 8 Discovered – not indexed) |
| `stale_in_index` | 183 — but 92 are flagged by one commit (`bad27bbb`, the 12-21 security PR) and 59 by another (`dbba79b7`, sitemap lastmod); this count measures template edits, not content loss |

Not-indexed by section: `/learn` 32, `/panchang` 5, `/muhurat` 1, `/dasha` 1, `/rashifal` 1. Ranked by value, the request-indexing list (10 rows): `ganesh-chaturthi-2027`, `krishna-janmashtami-2027` (Discovered), `mahalaya-amavasya-2027` and `nag-panchami-2027` (unknown to Google), `griha-pravesh-muhurat-2026-2027` (Crawled, last crawl 2026-08-11), then three that **lost their impressions** (`ashwini-nakshatra` 73 → 0, `dhana-yoga-wealth-combinations` 22 → 0, `ketu-remedies` 14 → 0, all Crawled – not indexed), then the two highest-impression changed pages `jupiter-in-10th-house-career` (3,887) and `/hi/rashifal` (3,444). Open: #1636, #2070, #1714.

### 4.7 The exports wired 2026-12-08

| export | read |
|---|---|
| `gsc-query-page.json` (#1432) | serving page beside each top query in §4.4; 20% of impressions |
| `gsc-page-daily.json` (#953) | dates the `/hi/rashifal` onset to **2026-12-11** (19 → 347 impr in one day) and the sade-sati collapse (§5) |
| `ga4-page-locations.json` (#1237) | **489 of 5,887 events (8.3%)** carry a query string in `page_location`; watched params: `q=` **147** (all on `/ask`), `city=` **31** (29 on `/panchang`), `email=` **1** (on `/`), `token=` 0. Whether this is a leak after the privacy fixes cannot be said: the export has no date column and W starts 8 days after #1066/#1093 but contains the 12-09 #1773 deploy. `q=` on `/ask` is the one #1773 targets: a clean read starts 2026-12-10 |
| `ga4-journeys.json` (#1534) | used in §4.2 |
| `ga4-cohorts.json` (#1364) | Direct 519: 253 in 3 zero-engagement cohorts of ≥ 20 sessions; Organic Search 0 of 785. Singapore cohort 202 (131 → 167 → 178 → 193 → 197 → 202 across six reports; windows overlap, so a slide, not six counts) |

`kundli-submissions.json`: 66 fresh generations over 2026-11-26 → 12-22 (all 27 listed days in `non_probe_dates`, `probe` null). GA4 `kundli_generated` is 66 over 2026-11-23 → 12-20; **the windows differ**: GA4 starts 2026-11-23, the collector's `window.from` is 2026-11-26, so **the ratio is not computable** (#1068). I do not divide one by the other.

### 4.8 Measurement gaps (last three reports: `2026-12-20.md`, `2026-12-21.md`, `2026-12-22.md`)

| gap | in all three? | open issue | action |
|---|---|---|---|
| Query export covers ~20% of impressions | yes | none possible (Google withholds) | page-level proxies |
| Per-tool GA4 funnel (custom dimensions unregistered) | yes | #1834 | none |
| #1068 kundli ratio | yes | collector exists | not computable while the GA4 window starts before `window.from` |
| **No previous-window cohort file** | yes | **#1364 is closed** (the report text said "open") | **filed #2099** |
| `city=` / `q=` events cannot be split by date | no | #1237 | not filed |
| `login` events: 0 in GA4 | recurring | #1895 (server-side count wiring, owner act) | none |

---

## 5. Decay and CTR outliers

**Decay (GSC page daily, `gsc-page-daily.json`, daily mean impressions 12-04..12-13 → 12-14..12-20):**

| page | impressions/day | clicks in period | read |
|---|---|---|---|
| site excluding `/hi/rashifal` | 1,818 → 1,353 (**−26%**) | 247 → 131 (24.7 → 18.7 a day) | tracked by **#2074** (open) |
| `gochar-2026` | 238 → 87 | 5 → 2 | position held 3.0–4.3; year-end demand |
| `jupiter-in-10th-house-career` | 161 → 75 | 21 → 5 | position 6.7–7.7, last day 9.1 |
| `sade-sati` | 87 → 15 | 4 → 1 | **position 6.2–8.8 until 12-13, then 4.3–26**; daily impressions 88 on 12-13, 37 on 12-14, 6–11 from 12-17 |
| `muhurat/griha-pravesh` | 64 → 26 | 15 → 2 | position 5.4–7.4, then 12.8 on 12-18, 14.2 on 12-20 |
| `career-during-sade-sati` | 67 → 50 | 15 → 3 | position steady at 5.3 |
| `saturn-in-10th-house-career` | 54 → 39 | 15 → 3 | |
| `rahu-mahadasha-ketu-antardasha` (P → W) | 3,307 → 1,683 | 59 → 34 | open #1791 |

Candidate causes I can name and not separate: a Google-side change, December seasonality, the 2027 festival-page flood (40 of the 454 commits mention `/learn page` or 2027), or the 12-11 edits. The onset on **12-14** is three days after the 12-11 edits and one day before the 12-15 ones, so no single ship fits. **The single measurement that would settle it:** the 2026-12-23 → 12-29 daily series from `gsc-page-daily.json` on the next run (the last days of this window are least final).

**CTR outliers (band median 1.16% at ≥ 200 impressions):** `planets-in-7th-house-marriage` 0.67% at 6.5 (2,543 impr); `panch-mahapurush-yoga` 0.57% at 7.8 (1,224); `debilitated-sun-career` 0.84% at 6.6 (1,674); `kundali-matching-ashtakoot-guna-milan` 0.93% (646); `shukra-venus` 0.91% (550); `the-9-grahas-overview` 0.58% (514). At position ≤ 5: `gochar-2026` 0.40% at 3.9 (#1922). Title and meta work, not content.

---

## 6. What I could not determine, and the single measurement that would settle it

| gap | why | measurement |
|---|---|---|
| Whether the 12-14 impressions step (#2074) is Google-side, seasonal or page decay | 20% query view; last GSC days are non-final; 454 commits in W | the 12-23 → 12-29 daily series |
| Whether the Direct increase is people | no previous-window cohort file | **#2099**, previous-window `--cohorts` |
| Why `/hi/rashifal` got ~3,400 impressions from 12-11 | no query history before it; its last crawl in the older capture was 12-10 | P-window query rows for that page (none visible in the 20% view) |
| Direct automated share beyond the 253 | 182 more Direct sessions sit in cohorts under 20 | previous-window cohort file; relax `MIN_COHORT_SESSIONS` and report both |
| Whether `city=` / `q=` still leak after their fixes | no date column | `fetch_ga4.py --page-locations --days 7` from 2026-12-10 |
| Per-tool completion rate | custom dimensions `tool`, `event_type`, `mode` are "unregistered" in `ga4-journeys.json` splits | register them (#1834, owner step) |
| `login` rate | 0 `login` events in GA4; server-side sign-in export unwired | #1895 |
| Whether `gochar-2026`'s 0.40% CTR is a title problem or a junk-query artefact | 20% query coverage; top visible rows are `yes`, `ha` | #1600's score on 2026-12-30 |
| Whether the 2 failed `verify-production` runs matter | run list shows conclusion only | `gh run view` per failure |

---

## 7. Filed / posted this run

| action | where |
|---|---|
| Score posted (MET, GA4 half) | #1067 |
| Score posted (no measurable effect) | #1175 |
| Issue filed: previous-window cohort export (follow-up to closed #1364) | **#2099** |
| Timers written | `/tmp/analyst-timers.txt`, 11 lines (#1430, #1070, #1600, #1606, #1748, #1905, #1690, #1639, #1926, #1571, #1071) |
| Not filed | the 12-14 decay (#2074 exists); funnel (#2069 exists); indexing (#1636, #2070 exist); `/hi/rashifal` position 30.7 (a demand surface named under §4.4, not an action) |
