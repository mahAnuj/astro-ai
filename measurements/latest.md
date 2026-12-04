# Analyst report — 2026-12-04

Every number below was read this run from the `/tmp` exports (plus `gh` and `git` for issues, runs and commits). "Not determined" means the files do not say; it does not mean zero.

**Windows.** **W** = 2026-11-04 → 2026-12-01 (28 days, last 3 excluded). **P** = 2026-10-07 → 2026-11-03 (the 28 days before). Anything on another window says so.

## 0. What each export covered

| file | dimension | window | coverage | note |
|---|---|---|---|---|
| `gsc-band.json` | page, position 6–20 | W | 100% of 35,838 impressions fetched; **98 rows emitted = 25,497 impressions = 71%** | not truncated |
| `gsc-all.json` | page | W | 100% (131 rows, 35,945 page-row impressions vs 35,838 property total) | **page rows, not queries**: it cannot name queries |
| `gsc-trend-page.json` | page | W vs P | 100% of W | page-row sums: W 35,945 / P 18,821 impressions, W 499 / P 205 clicks |
| `gsc-trend-query.json` | query | W vs P | **15%**: 1,298 queries, 5,304 impressions, 46 clicks | Google withholds the rest |
| `gsc-daily.json` | date | W | 100% | 28 of 28 days |
| `ga4.json` | landing × channel | W | 100% of 949 sessions; 178 rows, 119 landings (109 paths after folding query strings) | not truncated |
| `ga4-daily.json` | date | W | 28 of 28 days with traffic | daily rows sum to 953 sessions vs 949 in `ga4.json` (0.4%, known; probably sessions spanning midnight, unconfirmed) |
| `ga4-trend.json` | totals, channel | W vs P | totals only; channels: 3 now, 4 before | returning block `status: ok` for both windows |
| `ga4-events.json` | eventName | W | 21 event names, not truncated | `cta_click` exists only from 2026-11-03, so the whole of W is post-event |
| `ga4-anomalies.json` | spike days | W | 28 days checked | **0 spikes, 4 watch days** |
| `gsc-discover.json` | Discover | W | 0 clicks, 0 impressions on all 28 days | |
| `verify-first.json` | busiest pages | W | 10 pages | |
| `measure/llm-usage.json` | LLM calls | **7 days to 2026-12-04** (generated 10:30Z) | 7 of 7 days of 5xx recorded | a different window from W |
| `measure/kundli-submissions.json` | server-side fresh kundlis | 2026-11-07 → 2026-12-04, UTC, today partial | 12 non-probe days | |
| `measure/index-status.json` | URL Inspection | capture 2026-12-04T10:54Z | 215 of 215 sitemap URLs, 0 errors | |

## 1. The band, against the objective

Objective (`OBJECTIVE.md`): *move the 6–20 position band into the top 5 on the ten highest-impression queries.*

| measure (GSC `page`, W) | value |
|---|---|
| pages at position 6–20 | 98, **25,497 impressions** (71% of the fetch), 356 clicks, **1.40% CTR** (weighted) |
| the ten highest-impression **pages** at average position ≤ 5.0 | **1 of 10** (`gochar-2026-planetary-transits`, 4.5) |
| the objective as worded (ten highest-impression **queries**) | **not determinable**: the query export sees 15% of impressions, so the ten cannot be named. The largest visible query at position ≤ 5 is "yes" (144 impressions, 3.8), which is not an astrology query |

Band list, ranked by the file's `band_opportunity` (page mode: position is the page's average across its queries). Top 12 of 98:

| page | impressions | clicks | CTR | avg position |
|---|---:|---:|---:|---:|
| `/learn/jupiter-in-10th-house-career/` | 2,787 | 37 | 1.33% | 6.7 |
| `/learn/debilitated-sun-career/` | 2,358 | 13 | 0.55% | 6.3 |
| `/learn/7th-lord-placement-marriage-guide/` | 2,596 | 33 | 1.27% | 6.9 |
| `/learn/planets-in-7th-house-marriage/` | 2,140 | 19 | 0.89% | 6.4 |
| `/learn/sade-sati/` | 2,004 | 16 | 0.80% | **11.7** |
| `/learn/rahu-mahadasha-ketu-antardasha/` | 2,437 | 45 | 1.85% | 6.7 |
| `/learn/panch-mahapurush-yoga/` | 1,237 | 17 | 1.37% | 7.4 |
| `/learn/mangal-mars-in-vedic-astrology/` | 687 | 3 | 0.44% | 7.9 |
| `/learn/saturn-in-10th-house-career/` | 857 | 14 | 1.63% | 7.1 |
| `/learn/sun-in-10th-house-career/` | 689 | 9 | 1.31% | 6.0 |
| `/learn/rahu-in-vedic-astrology/` | 473 | 1 | 0.21% | 8.1 |
| `/muhurat/griha-pravesh` | 957 | 38 | 3.97% | 6.4 |

**CTR outliers** (position ≤ 8.1, ≥ 300 impressions, CTR under the band's weighted 1.40%): `debilitated-sun-career` 0.55% on 2,358 (largest gap in clicks among non-top-5 pages), `planets-in-7th-house-marriage` 0.89% on 2,140 (#1635 open), `mangal-mars` 0.44% on 687, `rahu-in-vedic-astrology` 0.21% on 473, `shukra-venus` 0.83% on 480, `manglik-dosh` 0.97% on 515. `gochar-2026` sits at position 4.5 with **0.65% on 4,600** (30 clicks), the largest absolute click gap (#1600 open). These are title/meta problems, not content problems, if the position holds; I do not propose the edit.

**Decay and position movers** (page rows, W vs P, pages with ≥ 100 impressions in P):

| page | impressions P → W | clicks P → W | position P → W | note |
|---|---|---|---|---|
| `/learn/sade-sati/` | 1,873 → 2,004 | 12 → 16 | **6.5 → 11.7** | impressions up, position down 5.2: see #426, #685 |
| `/matching` | 347 → 111 | 2 → 3 | **4.3 → 11.2** | fell out of the top 5; #508 and #1076 |
| `/learn/rahu-mahadasha-ketu-antardasha/` | 3,178 → 2,437 | 39 → 45 | 6.8 → 6.7 | **−741 impressions (−23%) at a flat position**; the top page by clicks; cause not determined |
| `/learn/pushya-nakshatra/` | 183 → 0 | 2 → 0 | 7.3 → none | `Crawled - currently not indexed` (#1690) |
| `/learn/jupiter-remedies/` | 66 → 0 | 0 → 0 | 6.9 → none | `Crawled - currently not indexed` (#1690) |
| `/learn/vimshottari-dasha-explained/` | 187 → 440 | 1 → 3 | 7.1 → 9.5 | more impressions at a worse average; not determined |

Site-level: `gsc-daily.json` shows average position **8.8, 8.3, 9.4 on 2026-11-28, 11-29, 11-30** against 6.0–7.4 on each of the other 25 days (7.3 on 12-01), on the three highest-impression days of W (1,475–1,745). Cause not determined. A per-day page export (#953) settles it.

## 2. Scores — issues closed in the last 45 days with a `thesis:` and a `metric:`

Scope: 413 issues closed since 2026-10-20; excluding "QA follow-up" items, 57 carry a metric that mentions search or analytics words; I read each one's comment trail before writing anything. A clean window starts after the deploy (PR merge) date. Everything below that already has a verdict **was not re-posted**: nothing moved the verdict.

### Scored, verdict stands (posted earlier; re-read against this run's files)

| issue | deploy | predicted | actual (W) | verdict | posted |
|---|---|---|---|---|---|
| **#426** sade-sati date fix, guard (b) | PR #673, 2026-11-02 | position within ±1 of 6.2; impressions not down > 20% | position **11.7** (outside), impressions 2,004 (held) | **MISS on the guard** | 2026-12-03 |
| **#685** sade-sati title names three Moon signs | PR #690, 2026-11-03 | CTR ≥ 1.2% on ≥ 1,200 impressions, position within ±1 of 6.4 | **0.80%** (16 / 2,004), position **11.7** | **INCONCLUSIVE** by its own rule; not a pass (CTR +0.16 pt on both baselines) | 2026-12-04 |
| **#508** `/matching` title/meta | PR #696, 2026-11-03 | CTR ≥ 1.0% on ≥ 300 impressions, position within ±1.5 of 4.3 | 2.70% on **111** impressions (3 clicks), position **11.2** | **INCONCLUSIVE**; the ranking it started from is gone | 2026-12-04 |
| **#553** panch-mahapurush `/kundli` link | PR #615, 2026-10-31 | `pages_per_session` ≥ 1.30 on ≥ 10 organic sessions | this run's W: **1.79 on 19** organic sessions (9 engaged) | **HIT on the number, weakly attributable** (1 tracked `cta_click`, 4-session baseline) | 2026-12-01 |
| **#570** `cta_click` on in-article links | PR #688, 2026-11-03 | event rows by `from_path`/`to_path` for `/learn/*`; was 0 | **24 events from 11 distinct `/learn/` articles** (32 total); **8 of 32 (25%) have both paths `(not set)`** | **HIT on presence**; the "received a click" denominator is unmeasurable | 2026-12-04 |
| #782, #1208, #1217, #1277, #1115, #1236, #1641, #1506, #1178, #843 | various | export / measurement metrics | earlier runs scored them MET / HIT / not scoreable from GA4/GSC | no change this run | earlier |

**The misses, as plainly as the hits.** Three title/meta or date edits on band pages (#685, #508, #426) have **no hit in this window**: each of the two pages is at a worse position than at deploy (sade-sati 6.5 → 11.7, matching 4.3 → 11.2), and the one CTR figure that rose (matching 2.70%) rests on 3 clicks. I cannot attribute the position falls to the edits: stacked ships, crawl lag and a query-mix change (section 3) each fit. I also cannot show the edits were harmless. The family "retitle a band page" has no measured gain in this repo so far; #311's earlier read was 0.79% against a 1.5% bar.

### Pending — set as timers (the line is in `/tmp/analyst-timers.txt`)

Every one of these has a "pending — scoreable from …" note already on the issue, except the two new rows, where I posted it this run.

| issue | scoreable from | what it waits for |
|---|---|---|
| #518 | 2026-12-07 | lead-to-tool routes on `/learn`; `pages_per_session` ≥ 2.0 |
| #528 | 2026-12-10 | `/ask` `q=` landing rows 1 → 0 |
| #735 | 2026-12-12 | admin landings 14 → 0 (see section 4, `admin_sessions` already 0 from 11-12 through 12-01 in W) |
| #835 | 2026-12-14 | debilitated-sun query clicks ≥ 6 (baseline 0 on 480) |
| #1066, #1093 | 2026-12-16 | **cannot be scored: no GA4 `page_location` export** (#1237, #1448 open) |
| #1073, #1074, #1075 | 2026-12-17 | jupiter-10th, panchang dated titles (floor at risk), rahu-ketu intents |
| #1068, #1071 (guard), #1072 | 2026-12-18 | #1068: server-side count vs `kundli_generated` — see section 4, ratio not computable; #1071 main metric 2027-02-28 (timer `score-1071-main`) |
| #1226, #1229 | 2026-12-19 | #1226: `tool_submitted` has 96 events and no per-tool split in this export, so "6 of 9 tools" cannot be read; #1229: `language_switched` 2, `share` 5, `login` absent from the 21 event names, `subscribe_completed` 0 — not MET on this read, window not clean |
| #1322, #1325, #1336 | 2026-12-22 | muhurat finder ships |
| #1411, #1416 | 2026-12-24 | `tool_error` markers |
| #1070 | 2026-12-25 | funnel instrumentation |
| #1606 | 2026-12-30 | gochar-2027 indexed |
| #1639 | 2027-01-31 | Makar Sankranti 2027 impressions |
| **#1690** (new note, posted this run) | 2027-01-31 | the four stalled pages "Submitted and indexed" and ≥ 150 impressions in 2027-01-01..01-28. State today: **all four still `Crawled - currently not indexed`, no `lastCrawlTime` later than the #1693 deploy (merged 2026-12-04 09:33Z)** |
| **#1692** (new note, posted this run) | 2026-12-05 | next capture holds ≥ 3 of the 4 paths in `request_indexing`. This run's capture was made from checkout `17ba55b3`, which does not contain #1694 (merged 10:31Z); it holds **0 of 4**: baseline, not a miss |
| #1571 | 2027-02-28 | gochar-2027 impressions |

Not scoreable at this traffic (earlier note stands): #843 (14 sessions in 28 days).

## 3. Confounds, before any delta above

| confound | what the files say |
|---|---|
| Concurrent ships | **609 commits** on `origin/main` since 2026-11-04, 87 of them touching `templates/learn` or `learn_registry.py`. In W the five biggest band pages each took 4–9 template edits (`jupiter-in-10th-house-career` 9, `planets-in-7th-house-marriage` 9, `debilitated-sun-career` 6, `7th-lord-placement-marriage-guide` 5, `rahu-mahadasha-ketu-antardasha` 4). **I cannot attribute any page-level movement to one ship.** |
| Index lag | `index-status.json`: 163 of 215 URLs "Submitted and indexed", 52 not (27 crawled-not-indexed, 18 discovered-not-indexed, 7 unknown); **157 flagged "changed after Google's last crawl"** (the file notes commit staleness overstates `/rashifal*` and `/panchang*`). `sade-sati` last crawled 2026-11-20 and changed 2026-11-26; `7th-lord-placement-marriage-guide` crawled 11-23, changed 12-01. A title Google has not re-fetched cannot have moved CTR. |
| Seasonality | `festival_registry.py` places no festival inside W that the pages above are about. `gochar-2026` is year-bound and alone is **+3,908 of the +17,124 page-row impression gain (22.8%)**. No year-earlier window exists, so the seasonal share is **not determined**. |
| Was the page reachable? | `verify-production.yml`, last 30 runs (2026-11-29 02:23Z → 2026-12-04 10:31Z): **29 success, 1 failure** (2026-11-30 05:01Z, `eef63b5`). The last run, 2026-12-04, succeeded. LLM fallbacks 0 and HTTP 5xx 0 over 2026-11-28 → 12-04. I did not probe individual pages. |
| Sample size | Page-level CTR deltas on ≤ 20 clicks (every band row below 45 clicks) move with 1–2 clicks. `/matching` is 3 clicks. |
| Query mix | `gsc-trend-query.json` (coverage 15%) shows 121 sade-sati queries now, mostly at positions 20–67 ("astrology sade sati" 28 at 66.0, "next sade sati" 26 at 59.4), 0 clicks. They would pull a page-average position down while impressions rise. I cannot tie them to a page: no query × page export exists in this run (#1432, #1437 open). |

## 4. The owner's levers

### Lever 1 — Growth (W vs P)

| measure | W | P | change | source |
|---|---:|---:|---:|---|
| GA4 sessions | **949** | 510 | **+86.1%** | `ga4-trend.json`, total, 100% |
| GA4 active users | 795 | 402 | +97.8% | same |
| GA4 new users | 785 | 395 | +98.7% | same |
| GA4 engaged sessions | 386 (40.7%) | 229 (44.9%) | +68.6% | same |
| GA4 engagement seconds per session | 105 | 103 | ≈ flat | 100,085 / 949 vs 52,583 / 510 |
| GSC impressions (page-row sums) | **35,945** | 18,821 | **+91.0%** | `gsc-trend-page.json` |
| GSC clicks (page-row sums) | **499** | 205 | **+143.4%** | same |
| GSC CTR | 1.39% | 1.09% | +0.30 pt | clicks / impressions |

| channel (GA4, `by_channel`; users not additive) | sessions W | sessions P | engaged W | engaged P |
|---|---:|---:|---:|---:|
| Organic Search | **618** (+130.6%) | 268 | 336 (54.4%) | 148 (55.2%) |
| Direct | **326** (+46.2%) | 223 | **48 (14.7%)** | 70 (31.4%) |
| AI Assistant | 6 (−60.0%) | 15 | 1 | 11 |
| Unassigned | 0 | 5 | 0 | 1 |

- **Growth is organic search.** Organic is 350 of the 439 added sessions (80%). Direct grew too, but its engaged share halved (14.7% vs 31.4%): the weakest cohort and the part that contains the automated traffic below (#1364 open).
- **Which pages** (page-row impression change P → W): `gochar-2026` +3,908 (692 → 4,600), `7th-lord-placement-marriage-guide` +1,753, `planets-in-7th-house-marriage` +1,686, `jupiter-in-10th-house-career` +1,649, `muhurat/griha-pravesh` +901 (56 → 957), `saturn-in-10th-house-career` +751, `career-during-sade-sati` +678, `panch-mahapurush-yoga` +655. `/learn/*` is 33,200 of 35,945 page-row impressions (92%).
- **Structural or seasonal: not determined.** No year-earlier window, 609 commits in W. What the data does show: the growth sits on article pages already at position 5–8 and is concentrated in a handful of pages.
- **Inside W the second half is not higher in sessions:** GA4 daily sessions 488 (11-04 → 11-17) vs 465 (11-18 → 12-01); GSC impressions 16,388 vs 19,450, clicks 243 vs 256. Impressions are rising; sessions are flat.
- **Returning users (user-days, not people).** `ga4-daily.json`: 89 returning user-days, 10.6%, status ok. `ga4-trend.json`: **W 89 of 875 = 10.2%, P 75 of 470 = 16.0%, change −5.8 points**, both windows status ok with ≥ 50 user-days, so I call the returning share **down**: the new audience is overwhelmingly first-visit (785 new users of 795).
- **Discover: 0 clicks and 0 impressions on all 28 days.** No Discover traffic exists to explain any day.
- **`admin_sessions`:** 2 on 11-04, 3 on 11-05, 2 on 11-09 (all before 2026-11-12, expected); **0 on every day from 11-12 through 12-01**. No internal-traffic leak after the #735 cutoff; nothing to file.

**Every day in `watch` (0 spikes; 4 watch days, threshold median 30 + 10 = 40 active users):**

| date | active users | source / landing | engagement | verdict | search / Discover that date |
|---|---:|---|---|---|---|
| 2026-11-06 | 57 | direct → `/rashifal/aries` (6 sessions, 17% engaged, 3.5 s); 10 desktop sessions with browser `(not set)` from the United States at 0% engaged | 19 of 50 sessions zero-engagement | **mixed: part automated** | GSC 17 clicks (flat); Discover 0 |
| 2026-11-10 | 40 | direct → `/matching` (5 sessions, 0% engaged), `/numerology` (4); 21 of 35 zero-engagement, US desktop; bing → `/numerology` 4 sessions at 0% | | **mixed: part automated** | GSC 14 clicks; Discover 0 |
| 2026-11-15 | 51 | google / organic → `/learn/rahu-mahadasha-ketu-antardasha/` (6 sessions, 83% engaged, 242 s), Chrome mobile India; plus direct 5 sessions to `/panchang/2026-12-02` at 0% engaged (1.6 s) and **Chrome mobile China 9 sessions at 0%** | | **real readers plus automated direct traffic** | GSC 14 clicks, Discover 0, so the "flat clicks means Discover" reading does not apply; cause of the organic share not determined |
| 2026-11-28 | 48 | direct → `/matching` (2); **Chrome desktop Singapore 17 sessions at 0% engaged**; 20 of 41 zero-engagement | | **mixed: ~49% looks automated** | GSC 16 clicks; Discover 0; the same day the site-level GSC position fell to 8.8 |

Automated traffic is **not growth**. Three of four watch days carry zero-engagement direct sessions aimed at tool pages (`/matching`, `/numerology`, `/kundli`). Separately, `gsc-daily.json` has **36 clicks on 2026-11-23** (every other day of W is 8–27; CTR 2.86%); GA4 had 38 active users that day, under the watch bar, so there is no breakdown. Cause not determined.

### Lever 2 — Where time is spent (W, `verify-first.json` and `ga4.json`)

| page (landing) | sessions | engaged rate | avg engagement | GSC impressions | GSC position |
|---|---:|---:|---:|---:|---:|
| `/muhurat/griha-pravesh` | 47 | **87%** | 86 s | 957 | 6.4 |
| `/learn/rahu-mahadasha-ketu-antardasha` | 60 | 53% | 122 s | 2,438 | 6.7 |
| `/` | 54 | 59% | **246 s** | 232 | 5.4 |
| `/learn/10th-lord-in-6th-house-career` | 31 | 68% | 173 s | 731 | 7.1 |
| `/learn/career-during-sade-sati` | 36 | 53% | 244 s | 1,454 | 5.4 |
| `/learn/jupiter-in-10th-house-career` | 45 | **40%** | **60 s** | 2,787 | 6.7 |
| `/learn/7th-lord-placement-marriage-guide` | 51 | **33%** | **52 s** | 2,596 | 6.9 |
| `/learn/gochar-2026-planetary-transits` | 44 | **32%** | **36 s** | 4,600 | 4.5 |
| `/learn/sade-sati` | 25 | 52% | 205 s | 2,004 | 11.7 |
| `/learn/panch-mahapurush-yoga` | 31 | 35% | 181 s | 1,237 | 7.4 |

- The three pages that gained the most impressions and clicks (`gochar-2026`, `jupiter-in-10th`, `7th-lord`) hold readers worst: 32–40% engaged, 36–60 s. They are where search sends people and where people leave.
- Pages per session by group (landing groups, sessions-weighted, `ga4.json`): `/` 4.5; `/learn/*` 669 sessions at 1.1–2.4 per article; `/kundli` 2.71, `/numerology` 1.26, `/matching` **1.00 and 2 of 15 sessions engaged**.
- Tool funnels visible in the events (W, `ga4-events.json`): `tool_submitted` 96, `ask_answered` 100, `form_start` 62, `kundli_generated` 43, `muhurat_searched` 22, `matching_completed` 7, `numerology_completed` 4, `dosha_check_completed` 4, `cta_click` 32, `share` 5, `subscribe_completed` **0**, `login` not among the 21 event names. `tool_submitted` has no per-tool split in this export. `matching_completed`, `numerology_completed`, `muhurat_searched` and `dosha_check_completed` began 2026-11-18, so they are partial history.
- **In-article tool clicks (`cta_click`, W):** 32 total, 24 from `/learn/*` across 11 articles, 8 with both paths unset. By destination from the split: `/numerology` 5, `/` 8 (3 + 2 + 2 + 1), `/kundli` 5, `/sade-sati-check` 3, `/dasha` 2, `/kaal-sarp-check` 1. Against 669 `/learn/*` landing sessions this is not a rate (the event is not session-scoped).
- **Server-side fresh kundlis** (`kundli-submissions.json`): 19 non-probe generations over the 12 days listed in `non_probe_dates` (11-08, 11-24 → 12-04). **Ratio to GA4 `kundli_generated` is not computable**: the GA4 window starts 11-04 and the collector's `window.from` is 11-07, and only 12 of W's 28 days are non-probe-marked. I do not divide `fresh_generations` (46) by GA4's 43.

### Lever 3 — Errors

| source | window | finding |
|---|---|---|
| LLM fallbacks (`llm-usage.json`) | 7 days to 2026-12-04 | **0** (no reasons) |
| HTTP 5xx per route | 2026-11-28 → 2026-12-04, 7 of 7 days recorded | **0** on every route |
| LLM calls | same 7 days | 122 calls, 79 cache hits (**64%**), 43 misses; 256,555 input and 37,938 output tokens |
| by route | same | `natal` 62 calls / 80% hits / 6,717 tokens per measured call; `rashifal` 28 / 92% / 4,379; `ask` 21 / **0%** / 1,995; `today` 5 / 40%; `monthly` 4 / 25%; `matching` 2 / 0% |
| Token ceiling | peak day 2026-12-02 | `peak_day_measured_tokens` **136,460 = 68% of the ~200,000 TPD ceiling**. The file does not attribute it to a route; I cannot say which route drove it. #925 ("peak day used 83%") is open. `peak_day_tokens` (13,640) is the cache layer's figure and the measured one is the one to read |
| `verify-production.yml` | last 30 runs, 11-29 → 12-04 | 29 success, 1 failure (2026-11-30 05:01Z, `eef63b5`); last run 12-04 10:31Z success |

No route has errors or fallbacks in these windows. `ask` has a 0% cache hit rate by design (personal questions); it is 21 of 122 calls and 41,912 input tokens.

### Lever 4 — Search demand (partial: query coverage 15%)

No query → page map exists in this run (#1432, #1437 open), so "queries with no page" is **not determinable** and I propose no page. Existing pages are named where the topic is clear.

| theme | visible demand (`gsc-trend-query.json`, W, queries 5–20) | existing page |
|---|---|---|
| Rahu mahadasha / Ketu antardasha | "rahu mahadasha ketu antardasha" 242 at 5.9 (8 clicks; P: 351 at 8.6), four more variants 31–45 each at 6.3–10.5 | `rahu-mahadasha-ketu-antardasha` (ranks; −23% impressions) |
| Jupiter in the 10th | "jupiter in 10th house" 230 at 8.5, "guru in 10th house" 90 at 8.3, "jupiter 10th house" 41 at 9.6, "jupiter in pisces 10th house" 36 at 7.1 | `jupiter-in-10th-house-career` (40% engaged, 60 s) |
| Debilitated Sun | "sun debilitated in which sign" 224 at 6.5 (1 click), "sun is debilitated in which sign" 101 at 5.2 (0 clicks), "sun debilitation degree" 65 at 6.5 (new) | `debilitated-sun-career` (0.55% CTR; #835 pending 12-14) |
| Mahadasha for career | "which mahadasha is best for career" 80 at 8.5 (P: 12) | `vimshottari-dasha-explained` (#1072 pending 12-18) |
| 10th lord in 6th | 61 at 9.0 | `10th-lord-in-6th-house-career` |
| 7th lord placements | "7th lord in 12th house love or arranged marriage" 37 at 5.7, "7th lord in 12th house spouse profession" 27 at 9.7 | `7th-lord-placement-marriage-guide`; possible overlap with `planets-in-7th-house-marriage` (not measurable without a query → page map) |
| Sade Sati long tail | "sade sati comes after how many years" 29 at 21.0, "astrology sade sati" 28 at 66.0, "next sade sati" 26 at 59.4, "sade sati periods" 25 at 47.3 | `sade-sati`, `career-during-sade-sati` exist; I cannot tie the queries to one |
| Brand | "bhagya chart" 41 at 5.7 (3 clicks), "bhagya kundali astrology" 12 at 6.1 | home / tools |
| Panchang by date | "2 dec 2026 panchang" 10 at 8.4, "2 december 2026 panchang" 9 at 8.6 | `/panchang/2026-12-02` had **142 impressions at position 9.8** in W; it is not a registry date, reason for the demand not determined |
| Griha pravesh | "griha pravesh date" 9 at 16.1; several "griha pravesh … 2027" at 3.0 with 1–3 impressions each | `/muhurat/griha-pravesh` (957 at 6.4, 38 clicks); `griha-pravesh-muhurat-2026-2027` is **not indexed** |

Pages that vanished from GSC between windows (P ≥ 50 impressions → 0): `pushya-nakshatra` (183), `jupiter-remedies` (66); both read "Crawled - currently not indexed" (#1690).

### Lever 5 — Content opportunities (next 6–8 weeks: 2026-12-04 → 2027-01-29, dates read from `festival_registry.py`; I did not re-verify the sources)

| date | festival (registry) | page that exists |
|---|---|---|
| 2026-12-14 | Vivah Panchami | **none** (`learn_article_for` returns none) |
| 2026-12-20 | Gita Jayanti (Mokshada Ekadashi) | **none** |
| 2026-12-23 | Dattatreya Jayanti (Margashirsha Purnima) | **none** |
| 2027-01-15 | Makar Sankranti and Pongal | `makar-sankranti-2027` exists; **"Discovered - currently not indexed"**, 0 impressions (#1639 pending) |

- **No query for Vivah Panchami, Gita Jayanti or Dattatreya Jayanti is visible in the partial query export**; I cannot say whether demand exists. This is a gap in the measurement, not evidence of no demand. I name no new page.
- **Annual pages whose year is ending or not yet found:** `gochar-2026` is the top page by impressions (4,600 at 4.5, 32% engaged) and its successor `gochar-2027-planetary-transits` is **unknown to Google** (no `lastCrawlTime`); `vivah-muhurat-2027` is "Crawled - currently not indexed" (5 impressions); `griha-pravesh-muhurat-2026-2027` is "Crawled - currently not indexed", crawled 2026-08-09, changed 11-28; `diwali-muhurat-2026` carries 69 impressions at 11.3 after the festival has passed.
- The index file's own `request_indexing` ranking lists those four year pages first (then the six largest stale pages).

### Lever 6 — Index status (capture 2026-12-04T10:54Z)

| measure | value |
|---|---|
| inspected / errors | 215 / 0 (quota 215 of 2,000 calls) |
| Submitted and indexed | 163 |
| not indexed | 52: 27 "Crawled - currently not indexed", 18 "Discovered - currently not indexed", 7 "URL is unknown to Google" |
| not indexed by area | `/learn` 28, `/panchang` 20, `/muhurat` 2, `/dasha` 1, `/hi` 1 |
| flagged changed after Google's last crawl | 157 |
| canonical mismatches / blocked | 0 / 0 |

Not indexed, ranked by impressions: `ashwini-nakshatra` 42, `swati-nakshatra` 17, `marriage-delayed` 12, `rohini-nakshatra` 10, `ketu-remedies` 9, `dhana-yoga-wealth-combinations` 9. Stale pages by value (impressions, last crawl → last change): `7th-lord-placement-marriage-guide` 2,596 (11-23 → 12-01), `planets-in-7th-house-marriage` 2,140 (11-25 → 12-01), `sade-sati` 2,004 (11-20 → 11-26), `career-during-sade-sati` 1,454 (11-23 → 11-27), `muhurat/griha-pravesh` 957 (**11-08** → 11-28), `saturn-in-10th-house-career` 857 (11-04 → 11-27). The impressions-largest pages carry unseen edits, and the three most stale by gap are the ones with unscored title or copy ships.

### Lever 7 — Measurement gaps (this run against `2026-12-01.md`, `2026-12-03.md`, `2026-12-04.md`)

| gap | in all three? | open issue | action |
|---|---|---|---|
| ten highest-impression **queries** cannot be named (15% coverage) | yes | #1432 (open); workflow half #1437 (open) | covered |
| per-day page export, so deploys and the 11-28 position dip cannot be dated | yes | #953, #1076 (open) | covered |
| GA4 `page_location`, so #1066 and #1093 cannot be scored | yes | #1237, #1448 (open) | covered |
| Direct channel's automated share cannot be sized | yes | #1364 (open) | covered |
| daily GA4 rows sum to 953 vs 949 sessions | yes | none | not filed: 0.4%, does not change a conclusion |
| which route drove the 136,460-token peak day | this run and 12-04 only | #925 (open) | covered |

**No issue filed for a gap this run: every repeated gap has an open issue.** No other issue filed.

## 5. Posted / written this run

| item | where |
|---|---|
| pending note, scoreable from 2027-01-31 | #1690 (comment 7409440702) |
| pending note, first capture that runs #1694 | #1692 (comment 7409441135) |
| 26 timer lines (every issue still pending, plus `score-1071-main`) | `/tmp/analyst-timers.txt` |
| no score re-posted | #426, #685, #508, #553, #570 and the measurement ones already carry their verdict |

## 6. What I could not determine, and the one measurement that settles each

| not determined | the measurement |
|---|---|
| the objective's ten highest-impression **queries** and their positions | a query × page export over W (#1432, #1437) |
| whether the title edits (#685, #508) moved CTR at a fixed position | a per-day page export (#953) so each page splits at its deploy and at Google's re-crawl |
| why `/matching` and `sade-sati` fell in position, and why site position dipped 11-28 → 11-30 | the same per-day export; `index-status.json` shows `sade-sati` last crawled 11-20, so the cause may be index-side |
| structural vs seasonal share of the +91% impressions | a window from a year earlier (does not exist for this site) |
| size of the automated share of Direct (326 sessions, 14.7% engaged) | an automation flag on sessions (#1364) |
| which route drove the 136,460-token peak (12-02) | a per-route daily token split in `llm-usage.json` |
| whether #1690's four pages return | a capture on or after 2026-12-18, then GSC window 2027-01-01..01-28 |
| demand for Vivah Panchami, Gita Jayanti, Dattatreya Jayanti | a query export with higher coverage, or a query × page export |
| `kundli_generated` vs server-side ratio | a GA4 window that falls inside `non_probe_dates` (the collector's maximum of 30 days back starts after the GA4 window does) |
