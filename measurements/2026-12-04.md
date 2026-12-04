# Analyst report — 2026-12-04

**Windows used on every number.** W = 2026-11-04 → 2026-12-01 (28 days, last 3 excluded for the GSC and GA4 lag). P = 2026-10-07 → 2026-11-03 (the 28 days before). Anything else is labelled where it appears.
**Read this run, not recalled:** `/tmp/gsc-band.json`, `gsc-all.json`, `gsc-daily.json`, `gsc-trend-page.json`, `gsc-trend-query.json`, `gsc-discover.json`, `ga4.json`, `ga4-daily.json`, `ga4-trend.json`, `ga4-events.json`, `ga4-anomalies.json`, `verify-first.json`, `/tmp/measure/{kundli-submissions,index-status,llm-usage}.json`. All 15 were present. `data/` is not needed by an analyst and was not consulted.

**Coverage.** GSC page mode: 100% of 35,838 impressions (page rows sum to 35,945; the property total is the headline), not truncated. GSC query mode: **15%** of W impressions, a partial view (Google withholds the rest). GA4: 100% of 949 sessions, 119 landings (109 distinct paths once query strings and trailing slashes are folded), not truncated.

---

## 0. Headline

| | W | P | change |
|---|---:|---:|---:|
| GSC impressions (page rows) | 35,945 | 18,821 | **+91%** |
| GSC clicks | 499 | 205 | **+143%** |
| GA4 sessions | 949 | 510 | **+86%** |
| GA4 active users | 795 | 402 | +98% |
| GA4 engaged sessions | 386 (40.7%) | 229 (44.9%) | +69% (rate **−4.2 pts**) |

- Growth is **organic search**: 350 of the 439 added sessions (80%). Direct added 103 sessions and lost 22 engaged ones.
- **The three scores posted today are not wins.** #685 and #508 are inconclusive by their own rules and both pages sit far outside their position bands; #570 is a presence HIT on a thin number. See section 2.
- **One new issue filed: #1690** (four pages out of Google's index).
- The 6–20 band is large (98 pages, 71% of impressions) but the objective's own test, "ten highest-impression queries in the top 5", **cannot be answered**: query coverage is 15%. On pages, **1 of the 10 highest-impression pages averages position ≤ 5.0** (`gochar-2026`, 4.5).

---

## 1. The 6–20 band (GSC page mode, W, coverage 100%; band printed 98 rows = 71% / 25,497 impressions)

Ranked by the band file's `band_opportunity`. Page `position` is the page's average across its queries, not any one query's.

| # | page | impressions | clicks | CTR | position |
|---|---|---:|---:|---:|---:|
| 1 | `/learn/jupiter-in-10th-house-career/` | 2,787 | 37 | 1.33% | 6.7 |
| 2 | `/learn/debilitated-sun-career/` | 2,358 | 13 | **0.55%** | 6.3 |
| 3 | `/learn/7th-lord-placement-marriage-guide/` | 2,596 | 33 | 1.27% | 6.9 |
| 4 | `/learn/planets-in-7th-house-marriage/` | 2,140 | 19 | **0.89%** | 6.4 |
| 5 | `/learn/sade-sati/` | 2,004 | 16 | **0.80%** | **11.7** |
| 6 | `/learn/rahu-mahadasha-ketu-antardasha/` | 2,437 | 45 | 1.85% | 6.7 |
| 7 | `/learn/panch-mahapurush-yoga/` | 1,237 | 17 | 1.37% | 7.4 |
| 8 | `/learn/mangal-mars-in-vedic-astrology/` | 687 | 3 | **0.44%** | 7.9 |
| 9 | `/learn/saturn-in-10th-house-career/` | 857 | 14 | 1.63% | 7.1 |
| 10 | `/learn/sun-in-10th-house-career/` | 689 | 9 | 1.31% | 6.0 |

The ten highest-impression pages (any position), against "top 5":

| page | impressions | position | in top 5? |
|---|---:|---:|---|
| `gochar-2026-planetary-transits` | 4,600 | 4.5 | **yes** (CTR 0.65%) |
| `jupiter-in-10th-house-career` | 2,787 | 6.7 | no |
| `7th-lord-placement-marriage-guide` | 2,596 | 6.9 | no |
| `rahu-mahadasha-ketu-antardasha` | 2,437 | 6.7 | no |
| `debilitated-sun-career` | 2,358 | 6.3 | no |
| `planets-in-7th-house-marriage` | 2,140 | 6.4 | no |
| `sade-sati` | 2,004 | 11.7 | no |
| `career-during-sade-sati` | 1,454 | 5.4 | no (0.4 off) |
| `panch-mahapurush-yoga` | 1,237 | 7.4 | no |
| `rahu-mahadasha-career-problems` | 1,172 | 5.8 | no |

**Not determinable:** the objective names *queries*. Query coverage is 15% (1,298 queries visible, 5,304 impressions, 46 clicks). Settled by `--by query-page` over W (#1432, #1437, both open).

### CTR outliers (band pages with at least 250 impressions, n = 20; W)

Band median CTR 1.21%, impression-weighted 1.35%. Pages under 0.9% at a good position are snippet problems, not content problems:

| page | impressions | clicks | CTR | position | what is already in flight |
|---|---:|---:|---:|---:|---|
| `debilitated-sun-career` | 2,358 | 13 | 0.55% | 6.3 | #835 (FAQ and lede, merged 2026-11-13), scoreable 2026-12-14 |
| `planets-in-7th-house-marriage` | 2,140 | 19 | 0.89% | 6.4 | #1634 (PR #1643, 2026-12-01) |
| `sade-sati` | 2,004 | 16 | 0.80% | 11.7 | #685 scored today |
| `mangal-mars-in-vedic-astrology` | 687 | 3 | 0.44% | 7.9 | #1637 (2026-12-01) |
| `rahu-in-vedic-astrology` | 473 | 1 | 0.21% | 8.1 | #1637 |
| `shukra-venus-in-vedic-astrology` | 480 | 4 | 0.83% | 6.1 | #1637 |
| `vimshottari-dasha-explained` | 440 | 3 | 0.68% | 9.5 | #1072 (2026-11-17), scoreable 2026-12-18 |
| `guru-jupiter-in-vedic-astrology` | 282 | 0 | 0.00% | 7.3 | nothing open found |
| `gochar-2026-planetary-transits` (outside the band at 4.5) | 4,600 | 30 | 0.65% | 4.5 | #1600 open, not yet shipped |

### Decay (page trend, W vs P)

| page | impressions W vs P | clicks W vs P | position W vs P | read |
|---|---|---|---|---|
| `/learn/sade-sati/` | 2,004 vs 1,873 | 16 vs 12 | **11.7 vs 6.5** | position fell 5.2 while impressions rose; see #426 (MISS) and #685 |
| `/matching` | 111 vs 347 | 3 vs 2 | **11.2 vs 4.3** | lost 68% of impressions and 6.9 positions; onset undatable (#953, #1076) |
| `/learn/vimshottari-dasha-explained/` | 440 vs 187 | 3 vs 1 | **9.5 vs 7.1** | impressions up, position down 2.4 |
| `/learn/rahu-mahadasha-ketu-antardasha/` | 2,437 vs 3,178 | 45 vs 39 | 6.7 vs 6.8 | **−741 impressions (−23%) at a flat position**; the top page by clicks; cause not determined |
| four `/learn` pages gone to 0 | 0 vs 323 | 0 vs 2 | n/a | **filed as #1690**; all four are "Crawled - currently not indexed" |

**Site-level position dip:** `gsc-daily.json` shows position 8.8, 8.3, 9.4 on 2026-11-28, 11-29, 11-30 against 6.0–7.4 on every other day of W (7.3 on 12-01). Impressions did not fall (1,475, 1,594, 1,745). Cause not determined; a per-day page export (#953) settles it.

---

## 2. Post-ship scores (issues closed in the last 45 days with a thesis and a metric)

A window is clean when it starts on or after the deploy. Today is 2026-12-04, so a window starting 2026-11-03 or earlier scores now.

### Scored today

| issue | what shipped | predicted | actual, W | verdict |
|---|---|---|---|---|
| **#685** `/learn/sade-sati/` title | PR #690, 2026-11-03 | CTR ≥ 1.2% on ≥ 1,200 impressions, position within ±1 of 6.4 | **0.80%** on 2,004 impressions, position **11.7** | **INCONCLUSIVE by its own rule, and not a pass.** CTR is +0.16 pts on the baseline. The position left the band by 4.3. Posted. |
| **#508** `/matching` title/meta | PR #696, 2026-11-03 | CTR ≥ 1.0% on ≥ 300 impressions, position within ±1.5 of 4.3 | 2.70% (3 clicks) on **111** impressions, position **11.2** | **INCONCLUSIVE by its own rule.** The ranking gain the issue started from did not hold: impressions −68%, position 4.3 → 11.2. Posted. |
| **#570** `cta_click` on in-article tool links | PR #688, 2026-11-03 | event rows by `from_path` / `to_path` for `/learn/*`; was 0 | **24 events across 11 distinct articles** (32 in total) | **HIT on presence.** The denominator "articles that received a click" cannot be measured. **8 of 32 events (25%) carry `(not set)` for both paths.** Posted. |
| **#782** events export | closed 2026-11-09 | file with `eventName`, row count, coverage | `ga4-events.json` exists, 21 event names, not truncated | **MET.** Posted. |
| **#1208** fallbacks in `llm-usage.json` | merged 2026-11-23 | fallback count and reason split in the report | `fallbacks` 0, `fallback_reasons` {} over 116 calls (7 days) | **MET.** Posted. |

**Misses stated plainly.** Two title and meta edits on band pages (#685, #508) have not produced a measurable CTR gain, and each page is at a worse position than at deploy. Together with #426 (MISS on its guard, posted 2026-12-03, same page as #685) the family "rewrite the title on a band page" has **no hit in this window**. I cannot attribute the position falls to the edits (stacked ships, crawl lag, query mix, see section 3); I also cannot show they were harmless.

### Pending, with a note already on the issue (one each, none repeated)

| issue | scoreable from | note |
|---|---|---|
| #518 learn → tool routes | 2026-12-07 | `cta_click` split now exists to read it |
| #528 `/ask` question out of the URL | 2026-12-10 | GA4 landings in W carry no `q=` value (the only `/ask?c=` forms are `c=general`, `c=career`) |
| #735 `/admin/*` out of GA4 | 2026-12-12 | see lever 1: `admin_sessions` is 0 on every day from 2026-11-12 |
| #835 debilitated-sun FAQ | 2026-12-14 | |
| #1066, #1093 `page_location` privacy | 2026-12-16 | **cannot be scored: no `page_location` export** (#1237, #1448 open) |
| #1073, #1074, #1075 | 2026-12-17 | |
| #1068, #1071, #1072 | 2026-12-18 | #1068 ratio not computable, see section 6 |
| #1226, #1229 | 2026-12-19 | #1226: `tool_submitted` has 96 events but **no per-tool split**, so "6 of 9 tools" cannot be read. #1229: `language_switched` 2, `share` 5, **`login` absent from the 21 event names**, `subscribe_completed` 0. Not MET on this read; not posted, the window is not clean |
| #1322, #1325, #1336 | 2026-12-22 | |
| #1411, #1416 | 2026-12-24 | no `tool_error` event among the 21 names in W; same pending read |
| #1070 | 2026-12-25 | |
| #1606 | 2026-12-30 | |
| #1634, #1637 | 2027-01-01 | **new notes today**, with pooled baselines (7th-lord 2,596 / 33 / 1.27%; Mangal, Shukra, Rahu pooled 1,640 / 8 / 0.49%) |
| #1639 | 2027-01-31 | |
| #1071 (main metric), #1571 | 2027-02-28 | |

`/tmp/analyst-timers.txt` carries **25 lines**, one per pending issue (keys `score-<n>`; idempotent).

### Already scored earlier, not repeated

#426 MISS on guard (2026-12-03), #553 HIT weakly attributable (2026-12-01), #1217, #1277, #1236, #1115, #1506, #1641 MET.

---

## 3. Confounds

| confound | finding |
|---|---|
| Concurrent ships | `git log origin/main --since=2026-11-04`: **608 commits, 377** after removing measurement and report commits; 86 touch `/learn` templates or `learn_registry.py`; 35 touch muhurat code. `/learn/sade-sati/` template edits since 2026-11-02: #673, #680, #690, #1102, #1382, #1511. `gochar-2026` template: #1099, #1125, #1148, #1607, #1612. **No single page's movement can be pinned on one ship.** |
| Seasonality | The registry places Kartika Purnima 2026-11-24, Kalabhairav Jayanti 12-01 in W. `gochar-2026` is year-bound and alone is **4,600 of 35,945 impressions (12.8%)** and +3,908 of the +17,124 gain (23%). No year-earlier window exists, so seasonal vs structural share is **not determined**. |
| Index lag | `index-status.json`: 157 of 215 URLs are flagged changed after Google's last crawl (the file's note says commit staleness overstates `/rashifal*` and `/panchang*`). `sade-sati` last crawled 2026-11-20, changed 2026-11-26. A title Google has not re-fetched cannot have moved CTR. |
| Was the page reachable? | `verify-production.yml`, last 30 runs (2026-11-29 → 2026-12-03): **29 success, 1 failure** (2026-11-30 05:01Z, commit `eef63b5`, the `/health` build-SHA wait; the log I read shows the script text, not the cause, so I cannot say why). 20 successes since. HTTP 5xx 0, LLM fallbacks 0. |
| Automated traffic | 3 of the 4 GA4 "watch" days contain automated sessions (lever 1). GA4 totals include them; the Direct channel's automated share is **not sized** (#1364). |
| Sample size | most single-page deltas are under 30 clicks. Rates on under 500 impressions are indicative only. |

---

## 4. The owner's levers

### Lever 1 — Growth (W vs P)

| | W | P | change |
|---|---:|---:|---:|
| GA4 sessions | 949 | 510 | +86.1% |
| GA4 active users | 795 | 402 | +97.8% |
| GA4 new users | 785 | 395 | +98.7% |
| Engagement seconds per session | 105.5 | 103.1 | +2% |
| GSC impressions / clicks | 35,945 / 499 | 18,821 / 205 | +91% / +143% |
| GSC CTR | 1.39% | 1.09% | +0.30 pts |
| **Returning user-days / share** | 89 of 875 = **10.2%** | 75 of 470 = **16.0%** | **−5.8 pts, down.** Both windows status ok and ≥ 50 user-days, so the call is allowed. `ga4-daily.json` reports 10.6% for W; the trend file's figure is the one compared. User-days, not people. |

| GA4 channel | sessions W vs P | engaged W vs P | engaged rate W vs P |
|---|---|---|---|
| Organic Search | 618 vs 268 (**+131%**) | 336 vs 148 | 54.4% vs 55.2% |
| Direct | 326 vs 223 (+46%) | **48 vs 70 (−31%)** | **14.7% vs 31.4%** |
| AI Assistant | **6 vs 15 (−60%)** | 1 vs 11 | 17% vs 73% |
| Unassigned | 0 vs 5 | – | – |

| GSC page group | impressions W vs P | clicks W vs P |
|---|---|---|
| `/learn` | 33,200 vs 17,460 (+90%) | 423 vs 176 |
| `/muhurat` | 1,126 vs 192 (+486%) | 44 vs 9 |
| `/panchang` | 328 vs 79 | 4 vs 1 |
| home | 232 vs 154 | 11 vs 7 |
| rashifal (incl. `/hi`) | 266 vs 214 | 1 vs 0 |
| other tools and pages | 793 vs 722 | 16 vs 12 |

- **Structural or seasonal?** `/learn` is 92% of impressions; `gochar-2026` accounts for about a quarter of the gain. The rest is spread over many pages that arrived in the band after language and lead edits. Not determined: no year-earlier window.
- **Within W, the second half is not higher than the first:** GA4 sessions 488 (11-04 → 11-17) vs 465 (11-18 → 12-01) from `ga4-daily.json` (daily rows sum to 953 vs 949 in `ga4.json`, a known 0.4% gap); GSC impressions 16,388 vs 19,450, clicks 243 vs 256. Impressions are rising, sessions are flat.
- **Spikes (rule: active users ≥ max(2 × median, median + 10, 15)): none.** **Watch days (≥ median + 10), all 4 named from `ga4-anomalies.json`:**

| day | active users (median 30) | top source / landing | engagement | read | Discover / search that day |
|---|---:|---|---|---|---|
| 2026-11-06 | 57 | direct, `/rashifal/aries` (6 sessions) | 19 of 50 sessions zero-engagement; (not set) desktop US 10, Chrome desktop US 6 | **mixed, part automated** | Discover 0; GSC 17 clicks (flat) |
| 2026-11-10 | 40 | direct, `/matching` (5), `/numerology` (4, direct) and bing `/numerology` (4, 0 engaged) | 21 of 35 zero-engagement; (not set) desktop US 9, Chrome desktop US 8 | **mixed, part automated** | Discover 0; GSC 14 clicks (flat) |
| 2026-11-15 | 51 | google / organic, `/learn/rahu-mahadasha-ketu-antardasha/` (6 sessions, 83% engaged, 242 s) | mostly Chrome mobile India; direct also sent 5 zero-engagement sessions to `/panchang/2026-12-02` and 3 to `/kundli` | **mostly readers, plus a direct zero-engagement cluster** | Discover **0** (so not Discover); GSC 14 clicks (flat). Cause of the organic share not determined |
| 2026-11-28 | 48 | direct `/matching` (2); organic spread over `/learn` | 20 of 41 zero-engagement; **Chrome desktop Singapore 17** | **mixed, part automated** | Discover 0; GSC 16 clicks. The same day the site-level GSC position fell to 8.8 |

  Three of the four elevated days are partly automated and are **not growth**. GSC also shows 36 clicks on 2026-11-23 (every other day of W had 8–27, CTR 2.86%); GA4 had 38 active users that day, under the watch bar, so it has no breakdown. Cause not determined.
- **Discover:** 0 clicks and 0 impressions on all 28 days of W (`gsc-discover.json`).
- **Internal-traffic leak (#735):** `admin_sessions` is 0 on **every day from 2026-11-12**; the 7 `/admin/ops` sessions in W were on 11-04, 11-05 and 11-09 (2 + 3 + 2). **No leak.**

### Lever 2 — Where time is spent (W, `verify-first.json`, `ga4.json`)

Top by engaged sessions:

| page | sessions | engaged (rate) | avg engagement | impressions · position |
|---|---:|---|---:|---|
| `/muhurat/griha-pravesh` | 47 | 41 (**87%**) | 86 s | 957 · 6.4 |
| `/learn/rahu-mahadasha-ketu-antardasha` | 60 | 32 (53%) | 122 s | 2,438 · 6.7 |
| `/` | 54 | 32 (59%) | **246 s** | 232 · 5.4 |
| `/learn/10th-lord-in-6th-house-career` | 31 | 21 (68%) | 173 s | 731 · 7.1 |
| `/learn/career-during-sade-sati` | 36 | 19 (53%) | 244 s | 1,454 · 5.4 |

Highest-impression pages that do **not** hold readers:

| page | sessions | engaged rate | avg engagement | pages/session |
|---|---:|---:|---:|---:|
| `gochar-2026-planetary-transits` | 44 | **32%** | **36 s** | 1.11 |
| `7th-lord-placement-marriage-guide` | 51 | **33%** | 52 s | 1.21 |
| `jupiter-in-10th-house-career` | 45 | 40% | 60 s | 1.22 |
| `chronic-health-issues-kundli` (26 sessions, 20 organic) | 26 | **23%** | 21 s | 1.00 |

By landing group (sessions, share of 949): `/learn` 669 (70.5%, engaged 40%), `/muhurat` 61 (77% engaged), home 54, `/rashifal` 24 (25%), `/kundli` 21 (38%), `/numerology` 19 (42%), `/panchang` 18 (17%), `(not set)` 15 (0 engaged, 14 of them organic), `/matching` 15 (13%), `/ask` 9. **`/muhurat/griha-pravesh` is the best page on the site on every measure** (87% engaged, 3.97% CTR at 6.4, 2.21 pages/session).

Funnel events, GA4 W (`ga4-events.json`; events, not sessions):

| event | count | note |
|---|---:|---|
| `session_start` | 952 | |
| `feature_view` | 496 | |
| `ask_answered` | 100 | |
| `tool_submitted` | 96 | no per-tool split |
| `form_start` | 62 | |
| `kundli_generated` | 43 | server side is a different count, see section 6 |
| `cta_click` | 32 | 24 from `/learn`, 8 `(not set)` |
| `muhurat_searched` | 22 | history from 2026-11-18 only |
| `matching_completed` | 7 | history from 2026-11-18 only |
| `share` | 5 | |
| `dosha_check_completed`, `numerology_completed` | 4 each | history from 2026-11-18 only |
| `subscribe_completed` | **0** | a measurement over 28 days |

`cta_click` top paths: `/learn/name-numerology-explained/` → `/numerology` 5; `/learn/career-during-sade-sati/` → `/` 3; `/learn/sade-sati/` → `/kundli` 2 and → `/sade-sati-check` 2. **32 clicks against 669 `/learn` landing sessions is the size of the learn → tool route** (not a rate: the event is not session-scoped).

### Lever 3 — Errors (`llm-usage.json`, 7 days 2026-11-28 → 2026-12-04, generated 2026-12-04T04:29Z)

| route | calls | cache hits | input tokens | tokens per call (measured) | errors or fallbacks |
|---|---:|---:|---:|---:|---|
| natal | 59 | 49 (83%) | 67,324 | 6,732 | 0 |
| rashifal | 28 | 26 (92%) | 118,258 | 4,379 | 0 |
| ask | 18 | 0 (0%) | 35,978 | 1,998 | 0 |
| today | 5 | 2 | 5,796 | 1,932 | 0 |
| monthly | 4 | 1 | 6,303 | 2,101 | 0 |
| matching | 2 | 0 | 3,676 | 1,838 | 0 |
| **all** | **116** | **78 (67%)** | **237,335** (+34,591 output) | | **fallbacks 0; HTTP 5xx 0** (6 of 7 days recorded) |

- **Token ceiling:** `peak_day_measured_tokens` **136,460 on 2026-12-02**, which is 68% of the ~200,000 TPD ceiling. It is under the amber line (83%) that opened #925 (open; 166,053 on 2026-11-09) and above the 34,941 peak in the 11-30 and 12-01 reports. The file does not attribute the day to a route, and **I cannot say which route drove it**. `peak_day_tokens` (13,640) is the cache layer's figure and its input side is 0 (per `detect_ops_regressions.py`), so the measured one is the one to read.
- **natal** at 6,732 tokens per miss is 84% of one model's 8,000 TPM bucket; two misses inside a minute overflow the first model. Zero fallbacks, so the chain held.
- **`verify-production`:** 29 of the last 30 runs succeeded (section 3); the one failure is 2026-11-30.
- Open issues tracking errors: none needed; there are none to track in W.

### Lever 4 — Search demand (query export, coverage **15%** of W impressions: a partial view)

No query → page map exists in this run (#1432, #1437 open), so pages are named by topic and **"queries with no page" is not determinable**. I propose no page.

| theme / visible query (W impressions, P) | position (P) | clicks | existing page | read |
|---|---|---:|---|---|
| "rahu mahadasha ketu antardasha" (242, 351) | 5.9 (8.6) | 8 | `/learn/rahu-mahadasha-ketu-antardasha/` | the page's head query moved up 2.7 positions; its page impressions fell 23% |
| "jupiter in 10th house" (230, 63), "guru in 10th house" (90, 45), "jupiter 10th house" (41, 3) | 8.5, 8.3, 9.6 | 1, 0, 0 | `/learn/jupiter-in-10th-house-career/` | demand tripled, still page 1 bottom; #1073 pending |
| "sun debilitated in which sign" (224, 168), "sun is debilitated in which sign" (101, 82) | 6.5, 5.2 | 1, 0 | `/learn/debilitated-sun-career/` | 325 impressions, 1 click: the page that has the 0.55% CTR; #835 pending 12-14 |
| "sun debilitation degree" (65, 0) | 6.5 | 0 | same page | new this window |
| "which mahadasha is best for career" (80, 12) | 8.5 (8.9) | 0 | `/learn/vimshottari-dasha-explained/` | #1072 pending 12-18 |
| "10th lord in 6th house" (61, 47) | 9.0 | 1 | `/learn/10th-lord-in-6th-house-career/` | |
| "bhagya chart" (41, 17) | 5.7 | 3 | home / brand | brand-adjacent |
| "upcoming hindu festivals" and 67 `festival` queries (86 impressions in total) | n/a | 0 | `/festivals` (268 impressions, **position 36.7, 0 clicks**) | festival demand exists and the hub does not rank |
| 121 sade-sati queries (365 impressions, 54 in P) | mostly 20–67 | 0 | `/learn/sade-sati/` | pulls the page's average position down; not tied to the page (no map) |

Possible cannibalisation: `7th-lord-placement-marriage-guide` (2,596 at 6.9) and `planets-in-7th-house-marriage` (2,140 at 6.4) share a topic. **Not measured** (no query → page map).

### Lever 5 — Content opportunities (dates from `festival_registry.py`, read this run)

Registry rows dated 2026-12-04 → 2027-01-29:

| date | festival | existing page | demand seen (W, 15% query view) |
|---|---|---|---|
| 2026-12-14 | Vivah Panchami | `/festivals` hub; `vivah-muhurat-2027` (**Crawled - currently not indexed**, 5 impressions) | 0 visible queries |
| 2026-12-20 | Gita Jayanti | `/festivals` | 0 visible queries |
| 2026-12-23 | Dattatreya Jayanti | `/festivals` | 0 visible queries |
| 2027-01-15 | Makar Sankranti, Pongal | `/learn/makar-sankranti-2027/` (**Discovered - currently not indexed**, 0 impressions; #1639 pending) | 0 visible queries |

- **No registry festival is dated 2027-01-01 → 01-14** (the January leg of #1326, already reported 2026-11-28). The Makar Sankranti page is not indexed 3 days after shipping; the index file's `request_indexing` list names it, with `vivah-muhurat-2027`, `gochar-2027`, and `griha-pravesh-muhurat-2026-2027`.
- **Annual pages whose year is ending:** `gochar-2026` (top page, 4,600 impressions, position 4.5, 36 s average engagement) is year-bound; its successor `gochar-2027` is "Discovered - currently not indexed" and has 0 impressions (#1071, #1571, #1606, #1636 cover it). `diwali-muhurat-2026`: 69 impressions at 11.3. `griha-pravesh-muhurat-2026-2027`: 0 impressions, "Crawled - currently not indexed", while the tool page `/muhurat/griha-pravesh` has 957 at 6.4.
- **`/panchang/2026-12-02` had 142 impressions at position 9.8 in W** (it is not a registry date). Reason for the demand not determined.
- January 2027 `/panchang/` dated pages already draw impressions (2027-01-11: 4, 01-15: 4, 01-19: 4).

### Lever 6 — Index status (`index-status.json`, generated 2026-12-04T04:52Z, 215 of 215 inspected, 0 errors)

| | count |
|---|---:|
| Indexed | 163 |
| **Not indexed** | **52** (Crawled - currently not indexed 27; Discovered - currently not indexed 20; unknown to Google 5) |
| Not indexed by section | `/learn` 28, `/panchang` 20, `/muhurat` 2, `/dasha` 1, `/hi` 1 |
| Changed after Google's last crawl | 157 (overstated for `/rashifal*` and `/panchang*`) |

Ranked by value among indexed pages that changed after the last crawl, W impressions:

| page | impressions | last crawl | changed |
|---|---:|---|---|
| `7th-lord-placement-marriage-guide` | 2,596 | 2026-11-23 | 2026-12-01 |
| `planets-in-7th-house-marriage` | 2,140 | 2026-11-25 | 2026-12-01 |
| `sade-sati` | 2,004 | 2026-11-20 | 2026-11-26 |
| `career-during-sade-sati` | 1,454 | 2026-11-23 | 2026-11-27 |
| `/muhurat/griha-pravesh` | 957 | (in `request_indexing`) | |

- **Not indexed and had impressions:** `ashwini-nakshatra` (42), `swati-nakshatra` (17), `marriage-delayed` (12), `rohini-nakshatra` (10), `ketu-remedies` (9), `dhana-yoga-wealth-combinations` (9). Four pages have gone to 0: **#1690 filed.**
- The 7th-house pages were changed on the deploy day of #1634 and will show the old snippet until Google re-fetches.

### Lever 7 — Measurement gaps (this run against `measurements/2026-11-30.md`, `2026-12-01.md`, `2026-12-03.md`)

| gap | in all three? | open issue | action |
|---|---|---|---|
| ten highest-impression **queries** | yes | #1432, #1437 open | covered |
| per-day page export, so deploys and the 11-28 position dip cannot be dated | yes | #953, #1076 open | covered |
| query → page map | yes | #1432, #1437 | covered |
| automated share of Direct | yes | #1364 open | covered |
| GA4 `page_location`, so #1066 and #1093 cannot be scored | in 12-03 and in the earlier note of 12-01 (not in 11-30's list) | #1237, #1448 open | covered |
| `tool_submitted` per tool (#1226) | 12-01 and 12-03, not 11-30 | #1226 pending; `--journeys` never run by `agent-measure`: #1534 open | covered |
| GA4 `kundli_generated` vs server ratio | yes | #1272 open | covered |
| seasonal vs structural | yes | none | structural impossibility (no year-earlier window); no issue |
| `login`, `tool_error` events absent from `ga4-events.json` | first time noticed here | #1229, #1411, #1416 pending | not filed; the pending windows are not clean |
| What drove the 136,460-token day on 2026-12-02 | no (12-01 and 12-03 asked why `peak_day` fields differ, which the code answers) | #925 covers the class | **not filed**; first report to note the route is unattributed |

**No issue filed for a repeated gap: every one that is in all three reports already has an open issue.**

---

## 5. Issues and writes this run

| write | where |
|---|---|
| Score comment | #685, #508, #570, #782, #1208 |
| Pending note with baselines | #1634, #1637 (one each) |
| Issue filed | **#1690** (four `/learn` pages out of the index; label `growth`; full Evidence Block) |
| Timer lines | `/tmp/analyst-timers.txt`, 25 lines |
| Report | `/tmp/report.md` |

Not re-posted anywhere: #426, #553, #1217, #1277, #1236, #1115, #1506, #1641, #1326, and every pending issue whose note was already there.

## 6. What I could not determine, and the single measurement that settles each

| unknown | settled by |
|---|---|
| Whether any of the ten highest-impression **queries** is in the top 5 | `fetch_gsc.py --by query-page` over W (#1432, #1437) |
| Whether #685, #508, #835, #1634 or #1637 moved CTR at a fixed position | a per-day page export, so a page splits at its deploy date and its re-crawl date (#953, #1076) |
| Whether the sade-sati position fall is a query-mix effect | the query × page export |
| What drove site-level position to 8.8–9.4 on 2026-11-28 → 11-30 | a per-day page export |
| Whether the +91% impressions is seasonal or structural | a year-earlier window; none exists |
| Whether the Direct sessions are people | a Direct cohort file (#1364) |
| **GA4 vs server kundli ratio** | **not computable.** GA4 `kundli_generated` is 43 over W (2026-11-04 → 12-01). `kundli-submissions.json` has `window.from` 2026-11-07, three days after the GA4 window starts, and `non_probe_dates` covers 12 of its days (2026-11-08, 11-24 → 12-04), so W is not inside it: only 9 of W's 28 days (11-08 and 11-24 → 12-01) are marked. For reference only, not a ratio: `totals.fresh_generations` is 44 over every known day and `totals.non_probe` is 17 over the 12 marked days. (Same finding as the note already on #1068; not re-posted.) |
| Whether #1066 and #1093 passed | a GA4 `page_location` report filtered on `city=` / `email=` |
| Per-tool `tool_submitted` for #1226 | a GA4 events export split by the tool parameter |
| Which route drove 136,460 tokens on 2026-12-02 | a per-route, per-day token series in `llm-usage.json` |
| Why `verify-production` failed on 2026-11-30 05:01Z | the failed run's step output (the log I read showed the script, not the error line) |
| Why `rahu-mahadasha-ketu-antardasha` lost 23% of its impressions at a flat position | the query × page export, W vs P |
