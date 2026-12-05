# Analyst report — 2026-12-05

Every number below was read this run from the `/tmp` exports (plus `gh`, `git`, and three read-only GETs against production). "Not determined" means the files do not say; it does not mean zero.

**Windows.** **W** = 2026-11-05 → 2026-12-02 (28 days, last 3 excluded). **P** = 2026-10-08 → 2026-11-04 (the 28 days before). Anything on another window says so.

## 0. What each export covered

| file | dimension | window | coverage | note |
|---|---|---|---|---|
| `gsc-band.json` | page, position 6–20 | W | 100% of 36,315 impressions fetched; **95 rows emitted = 24,655 impressions = 68%** | not truncated |
| `gsc-all.json` | page | W | 100% (131 rows, 36,427 page-row impressions vs 36,315 property total) | page rows, not queries: it cannot name queries |
| `gsc-trend-page.json` | page | W vs P | 100% of W | page-row sums: W 36,427 imp / 514 clicks; P 19,641 imp / 217 clicks |
| `gsc-trend-query.json` | query | W vs P | **15%**: 1,338 queries, 5,367 visible impressions, 49 clicks | Google withholds the rest |
| `gsc-daily.json` | date | W | 100%, 28 of 28 days | |
| `ga4.json` | landing × channel | W | 100% of 964 sessions; 179 rows, 121 landings (110 paths after folding query strings and slashes) | not truncated |
| `ga4-daily.json` | date | W | 28 of 28 days with traffic | daily rows sum to 968 sessions vs 964 in `ga4.json` (0.4%, same gap as the last three reports) |
| `ga4-trend.json` | totals, channel | W vs P | totals; 3 channels now, 4 before | returning block `status: ok` for both windows |
| `ga4-events.json` | eventName | W | 21 event names, not truncated | `cta_click` exists only from 2026-11-03, so all of W is post-event |
| `ga4-anomalies.json` | spike days | W | 28 days checked | **0 spikes, 5 watch days** |
| `gsc-discover.json` | Discover | W | 0 clicks, 0 impressions on all 28 days | |
| `verify-first.json` | busiest pages | W | 10 pages | |
| `measure/llm-usage.json` | LLM calls, 5xx | 7 days, 2026-11-29 → 12-05 (generated 12-05 02:45Z) | 7 of 7 days of 5xx recorded | a different window from W |
| `measure/kundli-submissions.json` | server-side fresh kundlis | 2026-11-08 → 12-05 (UTC, today partial) | 12 non-probe days listed | |
| `measure/index-status.json` | URL Inspection | capture 2026-12-05T03:07Z | 215 of 215 sitemap URLs, 0 errors | |

## 1. The band, against the objective

Objective (`OBJECTIVE.md`): *move the 6–20 position band into the top 5 on the ten highest-impression queries.*

| measure (GSC `page`, W) | value |
|---|---|
| pages at position 6–20 | 95 rows, **24,655 impressions** (68% of the property's 36,315), 350 clicks, **1.42% CTR** (weighted) |
| the ten highest-impression **pages** at average position ≤ 5.0 | **1 of 10** (`gochar-2026-planetary-transits`, 4.5). `career-during-sade-sati` is 5.5 |
| the objective as worded (ten highest-impression **queries**) | **not determinable**: the query export sees 15% of impressions, so the ten cannot be named. The largest visible query at position ≤ 5 is "yes" (143 impressions, 3.8), which is not an astrology query |

Band list, ranked by the file's `band_opportunity` (page mode: position is the page's average across its queries). Top 12 of 95:

| page | impressions | clicks | CTR | avg position |
|---|---:|---:|---:|---:|
| `/learn/jupiter-in-10th-house-career/` | 2,843 | 38 | 1.34% | 6.7 |
| `/learn/debilitated-sun-career/` | 2,310 | 14 | 0.61% | 6.3 |
| `/learn/7th-lord-placement-marriage-guide/` | 2,674 | 36 | 1.35% | 6.9 |
| `/learn/planets-in-7th-house-marriage/` | 2,136 | 19 | 0.89% | 6.5 |
| `/learn/sade-sati/` | 2,011 | 18 | 0.90% | **11.8** |
| `/learn/rahu-mahadasha-ketu-antardasha/` | 2,340 | 46 | 1.97% | 6.7 |
| `/learn/panch-mahapurush-yoga/` | 1,222 | 16 | 1.31% | 7.5 |
| `/learn/saturn-in-10th-house-career/` | 890 | 15 | 1.69% | 7.2 |
| `/learn/mangal-mars-in-vedic-astrology/` | 695 | 4 | 0.58% | 7.9 |
| `/learn/rahu-in-vedic-astrology/` | 510 | 1 | 0.20% | 8.0 |
| `/learn/sun-mahadasha/` | 685 | 15 | 2.19% | 6.7 |
| `/learn/manglik-dosh/` | 515 | 5 | 0.97% | 7.5 |

**CTR outliers** (position ≤ 8.2, ≥ 300 impressions, CTR under the band's weighted 1.42%): `debilitated-sun-career` 0.61% on 2,310 (14 clicks, the largest gap in clicks among non-top-5 pages), `planets-in-7th-house-marriage` 0.89% on 2,136 (#1635 open), `mangal-mars` 0.58% on 695, `rahu-in-vedic-astrology` 0.20% on 510, `shukra-venus` 0.84% on 475, `manglik-dosh` 0.97% on 515, `kundali-matching-ashtakoot-guna-milan` 1.09% on 366. `gochar-2026` sits at position 4.5 with **0.62% on 4,840** (30 clicks), the largest absolute click gap on the site (#1600 open). Title/meta problems, not content problems, if the position holds; I do not propose the edit.

**Decay and position movers** (page rows, W vs P):

| page | impressions P → W | clicks P → W | position P → W | note |
|---|---|---|---|---|
| `/learn/sade-sati/` | 1,897 → 2,011 | 11 → 18 | **6.5 → 11.8** | impressions up while position fell 5.3 |
| `/matching` | 351 → 111 | 2 → 3 | **4.4 → 11.1** | fell out of the top 5 (#508, #1076) |
| `/learn/rahu-mahadasha-ketu-antardasha/` | 3,263 → 2,340 | 41 → 46 | 6.7 → 6.7 | **−923 impressions (−28.3%) at a flat position**; the top page by clicks; cause not determined |
| `/learn/vimshottari-dasha-explained/` | 200 → 439 | 1 → 3 | 7.1 → 9.5 | more impressions at a worse average |
| `/learn/sun-mahadasha/` | 104 → 685 | 3 → 15 | 5.0 → 6.7 | new demand, position slipped |
| `/learn/pushya-nakshatra/` | 181 → 0 | 2 → 0 | 7.3 → none | `Crawled - currently not indexed` (#1690) |
| `/learn/jupiter-remedies/` | 61 → 0 | 0 → 0 | 7.0 → none | same |
| `/learn/santan-prapti-children-in-kundli/` | 36 → 0 | 0 → 0 | 6.7 → none | same |
| `/learn/chandra-moon-in-vedic-astrology/` | 33 → 0 | 0 → 0 | 7.0 → none | same |

Site-level: `gsc-daily.json` average position was **8.8, 8.3, 9.4 on 2026-11-28, 11-29, 11-30** against 6.0–7.4 on each of the 25 days before, and **7.3 on 12-01, 6.8 on 12-02**. The dip lasted three days and is gone. Cause not determined (a per-day page export, #953, would date it).

## 2. Scores — issues closed in the last 45 days with a `thesis:` and a `metric:`

Scope: issues closed since 2026-10-21 whose body has both lines. Most "QA follow-up" items carry the lines for test or tooling metrics, not for search or analytics, and are not scored here. I read each scoreable issue's comment trail before writing. A window is clean only when its start (today − 31 = 2026-11-04) is on or after the deploy.

### Posted this run

| issue | deploy | predicted | actual | verdict |
|---|---|---|---|---|
| **#1692** request-indexing list ranks by demand across two windows | PR #1694, 2026-12-04 10:31Z | `request_indexing` in the next capture holds ≥ 3 of the 4 stalled paths; tests pin the ordering | capture 2026-12-05T03:07Z, built from `559288be` (contains #1694): **4 of 4** at ranks 5–8 of 10, each "lost its impressions"; `tests/test_fetch_index_status.py` has two tests for the new ranking (read, not run) | **MET** (structural read). It does not show the four pages are back in the index: all four are still `Crawled - currently not indexed`, last crawls 2026-09-18 → 10-29, none after the #1693 deploy. That is #1690's metric, not this one. Posted once: https://github.com/mahAnuj/astro-ai/issues/1692#issuecomment-7430862264 |

### Scored earlier, verdict stands (re-read against this run's files, not re-posted)

| issue | deploy | predicted | actual (W) | verdict |
|---|---|---|---|---|
| **#426** sade-sati date fix, guard (b) | PR #673, 2026-11-02 | position within ±1 of 6.2; impressions not down > 20% | position **11.8**, impressions 2,011 (held) | **MISS on the guard** |
| **#685** sade-sati title names three Moon signs | PR #690, 2026-11-03 | CTR ≥ 1.2% on ≥ 1,200 impressions, position within ±1 of 6.4 | **0.90%** (18 / 2,011), position **11.8** (was 0.80% / 16 last read; +0.10 pt is not material) | **INCONCLUSIVE** by its own rule; not a pass |
| **#508** `/matching` title/meta | PR #696, 2026-11-03 | CTR ≥ 1.0% on ≥ 300 impressions, position within ±1.5 of 4.3 | 2.70% on **111** impressions (3 clicks), position **11.1** | **INCONCLUSIVE**; the ranking it started from is gone |
| **#553** panch-mahapurush `/kundli` link | PR #615, 2026-10-31 | `pages_per_session` ≥ 1.30 on ≥ 10 organic sessions | **1.83 on 18** organic sessions (8 engaged) | **HIT on the number, weakly attributable**: 1 tracked `cta_click` from that page, 4-session baseline |
| **#570** `cta_click` on in-article links | PR #688, 2026-11-03 | event rows by `from_path`/`to_path` for `/learn/*`; was 0 | **34 events; 26 from 12 distinct `/learn/*` articles; 8 of 34 (24%) have both paths `(not set)`** | **HIT on presence**; the "received a click" denominator is unmeasurable |
| #782, #1208, #1217, #1277, #1115, #1236, #1641, #1506, #1178, #843 | various | export / measurement metrics | scored in earlier runs | no change this run |

**The misses, as plainly as the hits.** Three title/meta or date edits on band pages (#685, #508, #426) have **no hit** in a clean window: `sade-sati` is at 11.8 from 6.5 and `/matching` at 11.1 from 4.4, and the one CTR that rose (matching 2.70%) rests on 3 clicks. The family "retitle a band page" has no measured gain in this repo so far (#311's earlier read was 0.79% against a 1.5% bar). I cannot attribute the position falls to the edits: stacked ships, crawl lag and a query-mix change (section 3) each fit. I also cannot show the edits were harmless. The one new MET this run (#1692) is a ranking function working on a list, not a traffic result.

### Pending — timers written to `/tmp/analyst-timers.txt` (25 lines)

The "scoreable from" date of each is the one on the issue's own earlier pending note (read this run). #1692 is dropped (scored above); #1637 is added (its note was missing from the timer set).

| issue | scoreable from | what it waits for |
|---|---|---|
| #518 | 2026-12-07 | lead-to-tool routes on `/learn`; `pages_per_session` ≥ 2.0 |
| #528 | 2026-12-10 | `/ask` `q=` landing rows |
| #735 | 2026-12-12 | admin landings (see section 4: `admin_sessions` 0 on every day 11-12 → 12-02) |
| #835 | 2026-12-14 | debilitated-sun query clicks ≥ 6 (page CTR now 0.61% on 2,310; window still holds the deploy) |
| #1066, #1093 | 2026-12-16 | **cannot be scored: no GA4 `page_location` export** (#1237, #1448 open) |
| #1073, #1074, #1075 | 2026-12-17 | jupiter-10th, panchang dated titles (150-impression floor at risk), rahu-ketu intents |
| #1068, #1071 (guard), #1072 | 2026-12-18 | #1068 ratio: see section 4. #1071 main metric already has its own timer (`score-1071-main`, 2027-02-28) |
| #1226, #1229 | 2026-12-19 | `tool_submitted` has no per-tool split in this export; `language_switched` 2, `share` 5, `subscribe_completed` 0, `login` absent |
| #1322, #1325, #1336 | 2026-12-22 | muhurat finder ships |
| #1411, #1416 | 2026-12-24 | `tool_error` markers |
| #1070 | 2026-12-25 | funnel instrumentation |
| #1606 | 2026-12-30 | gochar-2027 indexed (timer already set 12-01) |
| #1637 | 2027-01-01 | pooled CTR on mangal-mars, shukra-venus, rahu-in-vedic. Pooled baseline now **9 clicks / 1,680 impressions = 0.54%** (W holds 2 days after the 12-01 deploy, so still baseline) |
| #1639, #1690 | 2027-01-31 | Makar Sankranti 2027 impressions; the four stalled pages indexed |
| #1571 | 2027-02-28 | gochar-2027 impressions |

Not scoreable at this traffic (earlier note stands): #843.

## 3. Confounds, before any delta above

| confound | what the files say |
|---|---|
| Concurrent ships | **615 commits** on `origin/main` since 2026-11-05, **87** touching `templates/learn` or `learn_registry.py`. Template edits in that period: `jupiter-in-10th-house-career` 9, `planets-in-7th-house-marriage` 9, `debilitated-sun-career` 6, `7th-lord-placement-marriage-guide` 5, `gochar-2026` 5, `sade-sati` 4, `rahu-mahadasha-ketu-antardasha` 4. **I cannot attribute any page-level movement to one ship.** |
| Index lag | `index-status.json`: 165 of 215 "Submitted and indexed", 50 not (27 crawled-not-indexed, 16 discovered-not-indexed, 7 unknown), **153 flagged changed after Google's last crawl** (the file notes commit staleness overstates `/rashifal*` and `/panchang*`). Examples among the top pages: `sade-sati` crawled 11-20, changed 11-26; `7th-lord-placement-marriage-guide` crawled 11-23, changed 12-01; `planets-in-7th-house-marriage` 11-25 / 12-01; `griha-pravesh` 11-08 / 11-28. A title Google has not re-fetched cannot have moved CTR. |
| Seasonality | `festival_registry.upcoming()` returns no festival inside W for these pages' topics. `gochar-2026` is year-bound and alone is **+4,093 of the +16,786 page-row impression gain (24.4%)**. No year-earlier window exists, so the seasonal share is **not determined**. |
| Was the page reachable? | `verify-production.yml`, last 30 runs (2026-11-29 18:26Z → 2026-12-05 01:52Z): **29 success, 1 failure** (2026-11-30 05:01Z, `eef63b5`). LLM fallbacks 0 and HTTP 5xx 0 over 2026-11-29 → 12-05. I did not probe individual article pages (I did GET `/muhurat`, `/dasha`, `/sitemap.xml`: 200). |
| Sample size | Every band row is under 50 clicks; page CTR deltas move with 1–2 clicks. `/matching` is 3 clicks. |
| Query mix | `gsc-trend-query.json` (15% coverage) shows 126 visible sade-sati queries with 375 impressions, mostly at positions 21–66 and 0 clicks ("astrology sade sati" 28 at 66.0, "next sade sati" 26 at 59.4). They would pull a page-average position down while impressions rise. No query × page export exists (#1432, #1437 open), so I cannot tie them to the page. |

## 4. The owner's levers

### Lever 1 — Growth (W vs P)

| measure | W | P | change | source |
|---|---:|---:|---:|---|
| GA4 sessions | **964** | 529 | **+82.2%** | `ga4-trend.json` total, 100% |
| GA4 active users | 810 | 417 | +94.2% | same |
| GA4 new users | 802 | 410 | +95.6% | same |
| GA4 engaged sessions | 384 (39.8%) | 240 (45.4%) | +60.0% | same |
| GA4 engagement seconds per session | 105 | 100 | ≈ flat | 101,372 / 964 vs 52,897 / 529 |
| GSC impressions (page-row sums) | **36,427** | 19,641 | **+85.5%** | `gsc-trend-page.json` |
| GSC clicks | **514** | 217 | **+136.9%** | same |
| GSC CTR | 1.41% | 1.10% | +0.31 pt | clicks / impressions |

| channel (GA4 `by_channel`; users not additive) | sessions W | sessions P | engaged W | engaged P |
|---|---:|---:|---:|---:|
| Organic Search | **627** (+123.1%) | 281 | 338 (53.9%) | 157 (55.9%) |
| Direct | **331** (+44.5%) | 229 | **44 (13.3%)** | 73 (31.9%) |
| AI Assistant | 6 (−60.0%) | 15 | 1 | 10 |
| Unassigned | 0 | 5 | 0 | 1 |

- **Growth is organic search.** Organic is 346 of the 435 added sessions (80%). Direct grew too, but its engaged share fell from 31.9% to 13.3%: the weakest cohort, and the one that contains the automated-looking traffic below (#1364 open).
- **Which pages** (page-row impressions P → W): `gochar-2026` +4,093 (747 → 4,840), `7th-lord-placement-marriage-guide` +1,732, `planets-in-7th-house-marriage` +1,620, `jupiter-in-10th-house-career` +1,611, `muhurat/griha-pravesh` +926 (77 → 1,003), `saturn-in-10th-house-career` +781, `sun-in-10th-house-career` +691 (27 → 718), `panch-mahapurush-yoga` +609, `career-during-sade-sati` +598, `sun-mahadasha` +581. `/learn/*` carries the large majority of impressions.
- **Structural or seasonal: not determined.** No year-earlier window, 615 commits in W. The data shows growth on article pages already at position 5–8, concentrated in a handful of pages.
- **Inside W:** GA4 sessions 477 (11-05 → 11-18) vs 491 (11-19 → 12-02): flat. GSC impressions 15,946 vs 20,369 and clicks 239 vs 275. Impressions are rising; sessions are not.
- **Returning users (user-days, not people).** `ga4-daily.json`: 88 returning user-days, 10.3%, status ok. `ga4-trend.json`: **W 88 of 891 = 9.9%, P 77 of 487 = 15.8%, change −5.9 points**, both windows status ok with ≥ 50 user-days, so I call the returning share **down**: 802 of 810 active users are new.
- **Discover: 0 clicks and 0 impressions on all 28 days.**
- **`admin_sessions`:** 3 on 11-05 and 2 on 11-09 (both before the 2026-11-12 cutoff); **0 on every day from 11-12 through 12-02**. No internal-traffic leak after #735; nothing to file.

**Every day in `watch` (0 spikes; 5 watch days, bar = median 30 + 10 = 40 active users):**

| date | active users | source / landing | engagement | verdict | search / Discover that date |
|---|---:|---|---|---|---|
| 2026-11-06 | 57 | direct → `/rashifal/aries` (6 sessions, 17% engaged, 3.5 s); 10 desktop sessions with browser `(not set)` from the United States | 19 of 50 sessions zero-engagement | **mixed: part automated** | GSC 17 clicks (flat); Discover 0 |
| 2026-11-10 | 40 | direct → `/matching` (5 sessions, 0% engaged), `/numerology` (4); bing → `/numerology` 4 at 0% | 21 of 35 zero-engagement, US desktop | **mixed: part automated** | GSC 14 clicks; Discover 0 |
| 2026-11-15 | 51 | google / organic → `/learn/rahu-mahadasha-ketu-antardasha/` (6 sessions, 83% engaged, 242 s), mobile India; plus direct 5 sessions to `/panchang/2026-12-02` at 0% (1.6 s) | | **real readers plus automated-looking direct traffic** | GSC 14 clicks; Discover 0, so the "flat clicks means Discover" reading does not apply; cause of the organic share not determined |
| 2026-11-28 | 48 | direct → `/matching` (2); **Chrome desktop Singapore 17 sessions at 0% engaged** | 20 of 41 zero-engagement | **mixed: ~49% looks automated** | GSC 16 clicks; Discover 0; the day the GSC site-level position fell to 8.8 |
| 2026-12-02 | 43 | google / organic → `/learn/7th-lord-placement-marriage-guide/` (4 sessions, 25% engaged, 6 s) and `jupiter-in-10th-house-career` (4); **Chrome desktop Singapore 6, Chrome desktop China 3** at zero engagement | 16 of 41 zero-engagement | **mixed: ~39% looks automated; the rest real readers** | GSC **29 clicks** on 1,717 impressions (second-highest of W after 11-23); Discover 0. The anomaly note's "flat clicks means Discover" does not apply |

Automated-looking traffic is **not growth**. Four of five watch days carry zero-engagement sessions from US/Singapore/China desktop browsers. Separately, `gsc-daily.json` has **36 clicks on 2026-11-23** (every other day of W is 8–29; CTR 2.86%); GA4 had 38 active users that day, under the watch bar, so there is no breakdown. Cause not determined.

### Lever 2 — Where time is spent (W, `verify-first.json` and `ga4.json`)

| page (landing) | sessions | engaged rate | avg engagement | GSC impressions | GSC position |
|---|---:|---:|---:|---:|---:|
| `/muhurat/griha-pravesh` | 48 | **88%** | 92 s | 1,003 | 6.6 |
| `/` | 57 | 54% | **230 s** | 235 | 5.5 |
| `/learn/rahu-mahadasha-ketu-antardasha` | 56 | 54% | 127 s | 2,341 | 6.7 |
| `/learn/jupiter-in-10th-house-career` | 49 | **39%** | **59 s** | 2,843 | 6.7 |
| `/learn/career-during-sade-sati` | 36 | 53% | 245 s | 1,432 | 5.5 |
| `/learn/10th-lord-in-6th-house-career` | 28 | 68% | 179 s | 726 | 7.1 |
| `/learn/7th-lord-placement-marriage-guide` | 53 | **32%** | **49 s** | 2,674 | 6.9 |
| `/learn/gochar-2026-planetary-transits` | 44 | **32%** | **34 s** | 4,840 | 4.5 |
| `/learn/sade-sati` | 25 | 52% | 205 s | 2,011 | 11.8 |
| `/learn/rahu-mahadasha-career-problems` | 22 | 45% | 185 s | 1,161 | 5.8 |

- The three pages that gained the most impressions (`gochar-2026`, `jupiter-in-10th`, `7th-lord`) hold readers worst: 32–39% engaged, 34–59 s. They are where search sends people and where people leave (#1638 open).
- By landing group (sessions-weighted, `ga4.json`): `/learn/*` **672 sessions, 39% engaged, 1.61 pages per session, 107 s per session**; `/muhurat*` 65, **75% engaged**, 2.20; `/` 57, 4.28 pages per session; `/rashifal*` 26, 27% engaged; `/kundli` 21, 2.71; `/numerology` 19, 1.26; `/panchang*` 18, 17% engaged; `/matching` 15, **1.00 pages per session, 2 of 15 engaged**; `(not set)` landing 14 sessions at 0% engaged.
- Tool funnels in the events (W, `ga4-events.json`): `tool_submitted` 105, `ask_answered` 102, `form_start` 61, `kundli_generated` 44, `muhurat_searched` 24, `matching_completed` 7, `numerology_completed` 4, `dosha_check_completed` 4, `cta_click` 34, `share` 5, `language_switched` 2, `subscribe_completed` **0**; `login` is not among the 21 event names. `tool_submitted` has no per-tool split in this export. `matching_completed`, `numerology_completed`, `muhurat_searched` and `dosha_check_completed` began 2026-11-18 (partial history).
- **In-article tool clicks (`cta_click`, W):** 34 total, 26 from `/learn/*` across 12 articles, 8 with both paths unset. By destination: `/` 10, `/numerology` 5, `/kundli` 5, `/sade-sati-check` 3, `/dasha` 2, `/kaal-sarp-check` 1, unset 8. Against 672 `/learn/*` landing sessions this is not a rate (the event is not session-scoped).
- **Server-side fresh kundlis** (`kundli-submissions.json`, 2026-11-08 → 12-04, known days): 50 fresh generations; 27 non-probe over the 12 days in `non_probe_dates`. **Ratio to GA4 `kundli_generated` (44) is not computable**: the GA4 window starts 11-05 and the collector's `window.from` is 11-08, and only 10 of W's 28 days (11-08, 11-24 → 12-02) are non-probe-marked. I do not divide `fresh_generations` by GA4.
- **New: 11 fresh non-probe kundlis on 2026-12-04**, against 0–3 on every other known day from 11-08 to 12-03. GA4 has no row for 12-04 (W ends 12-02), so I cannot say whether the 11 are people or automated. See Lever 3.

### Lever 3 — Errors

| source | window | finding |
|---|---|---|
| LLM fallbacks (`llm-usage.json`) | 7 days, 2026-11-29 → 12-05 | **0** (no reasons) |
| HTTP 5xx per route | same, 7 of 7 days recorded | **0** on every route |
| LLM calls | same | 144 calls, 85 cache hits (**59%**), 59 misses; 313,429 input and 50,197 output tokens |
| by route | same | `natal` 71 calls / 76% hits / 6,674 tokens per measured call (17 measured); `ask` 29 / **0%** / 2,005; `rashifal` 28 / 92% / 4,379; `today` 5 / 40%; `monthly` 5 / 20%; `yearly` 4 / 50%; `dasha_deep_dive` 1; `matching` 1 |
| Token ceiling | peak day **2026-12-04** | `peak_day_measured_tokens` **137,884 = 68.9% of the ~200,000 TPD ceiling**. The file does not attribute it to a route. It coincides with the 11 fresh kundlis that day; if each cost the natal average (6,674), that is about 73,000 of the 137,884: an estimate, not a measurement. `peak_day_tokens` (23,872) is the cache layer's figure; the measured one is the one to read. #925 is open |
| `verify-production.yml` | last 30 runs, 11-29 → 12-05 | 29 success, 1 failure (2026-11-30 05:01Z, `eef63b5`) |

No route has errors or fallbacks in these windows. `ask` has a 0% hit rate by design (personal questions) and is 29 of 144 calls. Headroom on the peak day is 31%; a burst of automated kundli submissions is the way it would be spent, and I cannot rule that in or out.

### Lever 4 — Search demand (partial: query coverage 15%)

No query → page map exists in this run (#1432, #1437 open), so "queries with no page" is **not determinable** and I propose no page. Existing pages are named where the topic is clear. Queries below are visible queries at positions 5–20 in W (`gsc-trend-query.json`).

| theme | visible demand (W; P in brackets) | existing page |
|---|---|---|
| Jupiter in the 10th | "jupiter in 10th house" 243 at 8.4 (65 at 10.4), "guru in 10th house" 89 at 8.1, "jupiter 10th house" 46 at 9.5, "jupiter in pisces 10th house" 35 at 7.0 | `jupiter-in-10th-house-career` (ranks; 39% engaged, 59 s) |
| Rahu mahadasha / Ketu antardasha | "rahu mahadasha ketu antardasha" 238 at 5.9 (341 at 8.5), "…and ketu antardasha effects" 48 at 7.6 | `rahu-mahadasha-ketu-antardasha` (ranks; −28% impressions) |
| Sun debilitated | "sun debilitated in which sign" 204 at 6.6 (188 at 8.1), "sun is debilitated in which sign" 99 at 5.2, "sun debilitation degree" 65 at 6.5 (new) | `debilitated-sun-career` (0.61% CTR; #835 pending) |
| Mahadasha for career | "which mahadasha is best for career" 79 at 8.5 (15) | `vimshottari-dasha-explained` (#1072 pending) |
| 10th lord in 6th | "10th lord in 6th house" 56 at 9.0 | `10th-lord-in-6th-house-career` |
| 7th lord placements | "7th lord in 12th house love or arranged marriage" 38 at 5.7 (2 at 8.5), "…spouse meeting" 28 at 8.1 | `7th-lord-placement-marriage-guide`; overlap with `planets-in-7th-house-marriage` not measurable without a query → page map |
| Sun mahadasha | "sun mahadasha" 46 at 10.3 (3 at 8.0) | `sun-mahadasha` (685 impressions, 15 clicks) |
| Sade Sati | 126 visible queries, 375 impressions, most at positions 21–66, 0 clicks | `sade-sati` (average 11.8) |
| Panchang by date | "2 dec 2026 panchang" 10 at 8.4, "2 december 2026 panchang" 9 at 8.6 | `/panchang/{date}` (dated titles, #1074) |
| Manglik | "does manglik dosha gets cancelled after 30 years" 17 at 8.1 | `manglik-dosh` (0.97% CTR on 515) |

### Lever 5 — Content opportunities

Festival dates are from `festival_registry.upcoming(2026-12-05)`; the registry is the source and I computed no date myself.

| date | festival | existing page | visible query demand (W, 15% coverage) |
|---|---|---|---|
| 2026-12-14 | Vivah Panchami | none in `/learn`; `/festivals` calendar only | none among the 1,338 visible queries |
| 2026-12-20 | Gita Jayanti | none; `/festivals` | none visible |
| 2026-12-23 | Dattatreya Jayanti | none; `/festivals` | none visible |
| 2027-01-15 | Makar Sankranti and Pongal | `/learn/makar-sankranti-2027` (not indexed: "Discovered - currently not indexed", #1639 pending); no Pongal-specific page | none visible |
| 2027-02-11 | Vasant Panchami (just past the 8-week horizon) | none; `/festivals` | none visible |

- `/festivals` (the calendar all of these live on today): 262 impressions at position 36.1 (31.0 in P), 0 clicks. Its position fell 5.1.
- **Absence of a visible query is not absence of demand**: the query export sees 15%. I do not propose a page; product-manager decides, and `/learn` already has the festival pattern.
- **Annual pages whose year is ending (26 days left):** `gochar-2026` is the top page by impressions (4,840 at 4.5, 32% engaged, 34 s). Its successor `gochar-2027-planetary-transits` is "Discovered - currently not indexed" with no `lastCrawlTime` and 0 impressions (rank 3 in `request_indexing`). `vivah-muhurat-2027` is "Crawled - currently not indexed" (52 → 3 impressions, last crawled 2026-10-01, changed 12-01). `griha-pravesh-muhurat-2026-2027` is "Crawled - currently not indexed", last crawled 2026-08-09.

### Lever 6 — Index status (`index-status.json`, capture 2026-12-05T03:07Z, 215 of 215 inspected)

| measure | value |
|---|---|
| Submitted and indexed | **165** of 215 |
| Not indexed | **50**: 27 crawled-not-indexed, 16 discovered-not-indexed, 7 unknown to Google |
| Changed after Google's last crawl | **153** (overstates `/rashifal*` and `/panchang*`, per the file) |
| `canonical_mismatch`, `blocked`, errors | 0, 0, 0 |

Not-indexed pages ranked by `max(impressions, previous window)`:

| page | impressions W / P | state | last crawl | changed |
|---|---|---|---|---|
| `/learn/pushya-nakshatra/` | 0 / 181 | crawled, not indexed | 2026-10-29 | 11-14 |
| `/learn/ashwini-nakshatra/` | 37 / 69 | crawled, not indexed | 2026-09-18 | 11-01 |
| `/learn/jupiter-remedies/` | 0 / 61 | crawled, not indexed | 2026-09-18 | 11-27 |
| `/learn/rohini-nakshatra/` | 8 / 54 | crawled, not indexed | 2026-10-06 | 11-06 |
| `/learn/vivah-muhurat-2027/` | 3 / 52 | crawled, not indexed | 2026-10-01 | 12-01 |
| `/learn/santan-prapti-children-in-kundli/` | 0 / 36 | crawled, not indexed | 2026-09-18 | 11-27 |

- **New this run: `/muhurat` and `/dasha` are among the 7 "URL is unknown to Google"** (the other five are future-dated `/panchang/2027-01-*` and `2027-02-*` pages, expected). Both are in `sitemap.xml` at priority 0.7, return 200, carry `index, follow` and a self canonical (GET on 2026-12-05). Neither has a GSC impression in W. Filed as **#1714**.
- The four pages of #1690 have **no `lastCrawlTime` after the #1693 deploy** (2026-12-04 09:33Z): last crawls 09-18, 09-18, 10-10, 10-29.
- Counts against the 2026-12-04 report: indexed 163 → 165, not indexed 52 → 50, stale 157 → 153. I did not diff row by row, so which URLs moved is not determined.

### Lever 7 — Measurement gaps (this run against `2026-12-01.md`, `2026-12-03.md`, `2026-12-04.md`)

| gap | in all three? | open issue | action |
|---|---|---|---|
| ten highest-impression **queries** cannot be named (15% coverage) | yes | #1432 (open); workflow half #1437 (open) | covered |
| per-day page export, so deploys and the 11-28 position dip cannot be dated | yes | #953, #1076 (open) | covered |
| GA4 `page_location`, so #1066 and #1093 cannot be scored | yes | #1237, #1448 (open) | covered |
| Direct channel's automated share cannot be sized | yes | #1364 (open) | covered |
| daily GA4 rows sum to 968 vs 964 sessions | yes (0.4% each time) | none | not filed: does not change a conclusion |
| which route drove the peak token day | recent reports | #925 (open) | covered; this run adds the 11-kundli coincidence on 12-04 |
| GA4 has no data for the most recent 3 days, so a burst on 12-04 (11 kundlis) cannot be classified | new this run | none | **not filed**: not in three reports. If it recurs, the existing GA4 lag is the cause, not a missing export |
| which URLs are "unknown to Google" were unnamed in reports | no (named now) | **#1714 filed** | filed |

**One issue filed this run: #1714.** Every repeated measurement gap already has an open issue.

## 5. Posted / written this run

| what | where |
|---|---|
| #1692 verdict, MET | https://github.com/mahAnuj/astro-ai/issues/1692#issuecomment-7430862264 |
| Issue #1714: `/muhurat` and `/dasha` unknown to Google, with Evidence Block | https://github.com/mahAnuj/astro-ai/issues/1714 |
| Timer lines for 25 pending issues | `/tmp/analyst-timers.txt` |
| This report | `/tmp/report.md` |

No other comment was posted: every other scored issue's verdict is unchanged or its window is not clean. The only live requests I made were three GETs (`/muhurat`, `/dasha`, `/sitemap.xml`); nothing was submitted.

## 6. What I could not determine, and the one measurement that settles each

| not determined | settles it |
|---|---|
| Whether the ten highest-impression queries are in the top 5 | a query × page export with full coverage (#1432, #1437); today's query export is 15% |
| When each page-level ship moved its page | per-day page export (#953) |
| Structural vs seasonal growth | a year-earlier window, which does not exist; or 8+ more weeks of the same series |
| Why `rahu-mahadasha-ketu-antardasha` lost 28% of impressions at a flat position | per-day page export, or query × page export |
| Whether the 12-04 burst of 11 fresh kundlis, and the 137,884-token peak, are people or automated | GA4 landing/browser rows for 12-04 once they leave the 3-day lag (next run with a window ending ≥ 12-04); the server event log by client |
| Why Google has not discovered `/muhurat` and `/dasha` | a URL Inspection live test by someone with Search Console access (#1714, AC1) |
| The Direct channel's automated share | #1364 |
| Whether `/learn/*` readers on the three weakest pages leave because of the page or because of the audience | per-session exit and scroll by landing; not exported |
