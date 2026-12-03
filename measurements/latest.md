# Analyst report — 2026-12-03

Every number below was read from the `/tmp` exports this run (plus `gh` and `git`). "Not determined" means the files do not say; it does not mean zero.

**Windows.** W = **2026-11-03 → 2026-11-30** (28 days, last 3 excluded). P = **2026-10-06 → 2026-11-02**. Both are trailing 28-day windows for GSC and GA4 alike.

## 0. Coverage — read before any number

| Export | Dimension | Window | Coverage | Caveat |
|---|---|---|---|---|
| `gsc-all.json`, `gsc-band.json`, `gsc-daily.json`, `gsc-trend-page.json` | page / date | W (trend also P) | **100%** of 35,122 impressions | `gsc-band` printed 99 rows at position 6–20 = 25,151 impressions (**72%**, `emitted_coverage_pct`) |
| `gsc-trend-query.json` | query | W vs P | **15%** | Google withholds the rest; the ten highest-impression queries cannot be named |
| `ga4.json` | landing × channel | W | **100%** of 939 sessions | 180 rows, 119 landings (109 distinct paths after dropping query strings and trailing slashes) |
| `ga4-daily.json` | date | W | 28 of 28 days with traffic | daily rows sum to 943 sessions vs 939 in `ga4.json` (4-session gap, not reconciled; the same gap shows in the last three reports) |
| `ga4-trend.json`, `ga4-events.json`, `ga4-anomalies.json` | totals / event / day | W (trend also P) | present | `cta_click` exists only from 2026-11-03 04:42Z |
| `gsc-discover.json` | date | W | present | 0 impressions, 0 clicks on all 28 days |
| `verify-first.json`, `llm-usage.json` | page / route | W; llm-usage 7 days to 2026-12-03 | present | |
| `kundli-submissions.json` | date | 2026-11-06 → 2026-12-03 | present | `non_probe` is known only for 11 days |
| `index-status.json` | URL | generated 2026-12-03T21:14Z | 215 of 215 inspected, 0 errors | |

## 1. The band against OBJECTIVE.md

Objective: *move the 6–20 position band into the top 5 on the ten highest-impression queries.*

| Item | Value (W) |
|---|---|
| The objective as worded (ten highest-impression **queries**) | **not determinable**: the query export sees 15% of impressions, so the ten cannot be named. The largest visible query at ≤5 is "yes" (137 impressions, pos 3.8 in the previous report; not an astrology query) |
| Page-level proxy: ten highest-impression pages | 22,476 impressions (64% of 35,122). **1 of 10 is at position ≤5** (`gochar-2026`, 4.5). The other nine sit at 5.4–11.5 |
| Pages at position ≤ 5, all of them | 17 pages, 5,988 impressions (17% of site impressions) |
| Band size | 99 pages at average position 6–20, 25,151 impressions (72%), 356 clicks, impression-weighted CTR **1.42%** (site: 494 / 35,122 = **1.41%**) |

Band list, top 12 by `band_opportunity` (GSC `dimension: page`, W, coverage 100%; position is the page's average across its queries):

| Page | Impressions | Clicks | CTR | Position |
|---|---|---|---|---|
| /learn/debilitated-sun-career/ | 2,418 | 13 | 0.54% | 6.3 |
| /learn/jupiter-in-10th-house-career/ | 2,720 | 34 | 1.25% | 6.8 |
| /learn/7th-lord-placement-marriage-guide/ | 2,440 | 30 | 1.23% | 6.9 |
| /learn/planets-in-7th-house-marriage/ | 2,161 | 19 | 0.88% | 6.4 |
| /learn/sade-sati/ | 2,026 | 16 | 0.79% | **11.5** |
| /learn/rahu-mahadasha-ketu-antardasha/ | 2,547 | 49 | 1.92% | 6.6 |
| /learn/panch-mahapurush-yoga/ | 1,255 | 17 | 1.35% | 7.4 |
| /learn/mangal-mars-in-vedic-astrology/ | 683 | 3 | 0.44% | 7.8 |
| /learn/saturn-in-10th-house-career/ | 804 | 14 | 1.74% | 7.1 |
| /learn/sun-in-10th-house-career/ | 659 | 8 | 1.21% | 6.1 |
| /learn/manglik-dosh/ | 504 | 5 | 0.99% | 7.4 |
| /learn/shukra-venus-in-vedic-astrology/ | 470 | 3 | 0.64% | 6.1 |

CTR outliers (position ≤ 8.1 and CTR under the band's 1.42%): `debilitated-sun-career` (0.54%, the largest gap), `planets-in-7th-house-marriage` (0.88%, #1635 open), `mangal-mars` (0.44%), `shukra-venus` (0.64%), `rahu-in-vedic-astrology` (0.23% on 435). `gochar-2026` at position 4.5 has CTR 0.70% on 4,304, which is the single biggest CTR gap in absolute clicks (#1600 open).

## 2. Scores — issues closed in the last 45 days with a `thesis:` and a `metric:`

Window cleanliness: the clean test is deploy ≤ the start of W (2026-11-03). 204 issues closed since 2026-10-18 carry both fields; 45 have a GSC/GA4 traffic metric (non-"QA follow-up"). Only **one** reached a clean window today.

### Scored this run

| Issue | Metric (predicted) | Actual, W | Verdict |
|---|---|---|---|
| **#426** (sade-sati dates; deploy 2026-11-02 12:18Z) | guard: `/learn/sade-sati/` position within ±1 of 6.2; impressions not down > 20% | position **11.5** (P: 6.5); impressions 2,026 (P: 1,852, +9.4%); clicks 16 (P: 12) | **MISS on the position guard** — posted once on the issue. Impressions guard held. **Confounded** by #685 and #680 on the same page one day later, so not attributable to #673. Likely a query-mix effect (deep-position long-tail queries entering), **unproven** without a query × page export (#1432, #1437). |

### Misses and contradicted theses — carried, with their current standing

| Issue | Standing |
|---|---|
| #508 (`/matching` title) | thesis (held near 4.3) is **contradicted on the numbers**: 346 → 111 impressions, position **4.3 → 11.2** (P → W). Scores 2026-12-04. Onset undatable without the per-day page export (#953, #1076 open) |
| #685 (sade-sati title) | same page as #426; position guard already outside the band. Scores 2026-12-04 |
| #311 | missed its bar (previous reports) |
| #329 | never reached a sample |
| #276 | bar met, **not attributable** to its CTA |
| #835 (debilitated-sun) | still the largest CTR gap on the site (0.54% on 2,418 impressions) 20 days after its 2026-11-13 deploy. The window contains the deploy, so it is **not scored**; scoreable 2026-12-14 |

### Pending — one note already on each, no new post (timers written)

| Issue | Scoreable from | | Issue | Scoreable from |
|---|---|---|---|---|
| #508 | 2026-12-04 | | #1074 | 2026-12-17 |
| #570 | 2026-12-04 | | #1075 | 2026-12-17 |
| #685 | 2026-12-04 | | #1072, #1071 | 2026-12-18 |
| #518 | 2026-12-07 | | #1226, #1229 | 2026-12-19 |
| #528 | 2026-12-10 | | #1322, #1325, #1336 | 2026-12-22 |
| #735 | 2026-12-12 | | #1411, #1416 | 2026-12-24 |
| #835 | 2026-12-14 | | #1070 | 2026-12-25 |
| #1066, #1093 | 2026-12-16 | | #1606 | 2026-12-30 |
| #1073 | 2026-12-17 | | #1639 / #1571 | 2027-01-31 / 2027-02-28 |

All 25 pending issues are written to `/tmp/analyst-timers.txt` (one line each, key `score-<n>`). #570's `cta_click` now has data (32 events in W, split available), but its first clean window starts 2026-12-04, so I did not score it. #843 and #1178 were already posted as "not scoreable from GA4/GSC", and #553, #1115, #1205, #1217, #1277, #1641 are already scored. Nothing was re-posted.

## 3. Confounds

| Confound | Reading |
|---|---|
| Concurrent ships | 608 commits on `origin/main` since 2026-11-03; 390 of them are not `measurement` commits (counted for 2026-11-03 → 2026-11-30). Content ships that bear on band pages inside W: #508 (11-03), #685 (11-03), #835 (11-13), #1073/#1075 (11-16), #1071/#1072 (11-17), muhurat finder #1322/#1325/#1336 (11-21), gochar-2026 title #1602 (11-29), footer/body CTA links #1547 (11-27). **With this many ships in one window no movement can be pinned on one of them.** |
| Index lag | **158 of 215** sitemap URLs are flagged changed after Google's last crawl (`stale`; the file notes commit staleness overstates `/rashifal*` and `/panchang*`). The largest by impressions: 7th-lord (2,440; crawled 11-23, changed 12-01), planets-in-7th (2,161; crawled 11-25, changed 12-01), sade-sati (2,026; crawled 11-20, changed 11-26), career-during-sade-sati (1,437), griha-pravesh (917; crawled 11-08, changed 11-28). A title Google has not re-fetched cannot have moved CTR |
| Seasonality | `festival_registry.py` carries Devuthani Ekadashi in W (row not independently verified); a plausible, **unproven**, share of `/muhurat/griha-pravesh` going 51 → 917 impressions. `gochar-2026` is year-bound and supplies +3,662 of the page-row impression gain (21%). No year-earlier window exists, so seasonal share cannot be stated |
| Page reachable | `verify-production.yml`: 29 of the last 30 runs `success`, 1 `failure` (2026-11-30T05:01Z), none non-success since. `llm-usage.json`: 0 fallbacks and 0 HTTP 5xx over 2026-11-27 → 12-03 |
| Sample size | 939 sessions in 28 days; per-page 28-day GA4 counts are mostly under 60. Per-page engagement figures are indicative only |

## 4. The owner's levers

### 4.1 Growth

| Metric | W | P | Change |
|---|---|---|---|
| GSC impressions (page rows, 100%) | 35,223 (rows) / 35,122 (property) | 18,118 | **+94%** on page rows |
| GSC clicks | 494 | 197 | **+151%** |
| GA4 sessions | 939 | 508 | **+84.8%** |
| GA4 active users | 789 | 398 | **+98.2%** |
| GA4 new users | 780 | 388 | +101.0% |
| GA4 engaged sessions | 387 | 225 | +72.0% (engaged rate 41.2% vs 44.3%) |
| GA4 engagement seconds | 101,182 | 51,028 | +98.3% |
| Organic Search sessions | 612 | 262 | **+133.6%** (engaged 336 vs 142) |
| Direct sessions | 322 | 222 | +45.0%, but **engaged 49 vs 71 (−31%)**: the weakest cohort, its automated share cannot be sized (#1364 open) |
| AI Assistant sessions | 6 | 19 | −68.4% (small numbers, cause not determined) |
| Returning user-days share (`ga4-trend`) | 87 / 868 = **10.0%** | 77 / 467 = 16.5% | **−6.5 pp**; both windows status ok with ≥ 50 user-days, so the share is down. `ga4-daily` says 10.4% (87 of the daily rows' 835 user-days); the two sources use different denominators |
| Discover | 0 clicks, 0 impressions | – | no Discover traffic in W |
| `admin_sessions` per day from 2026-11-12 (#735) | **0 on every day** | – | no internal-traffic leak. The 7 admin sessions in W fall on 11-04 (2), 11-05 (3), 11-09 (2), all before the cut-off |

Shape inside W (GSC date rows, 100%): impressions 16,729 in the first 14 days vs 18,393 in the last 14; clicks 246 vs 248; GA4 sessions 489 vs 454. Daily impressions fell to 798–908 on 11-16 → 11-19 and rose to 1,574–1,745 on 11-24 → 11-30.

**Structural vs seasonal: not determined.** What the data does show: growth is organic search, it sits on article pages already at position 5–8, and it is concentrated in a handful of pages. Page groups behind the impression change, W vs P (`gsc-trend-page.json`): gochar-2026 +3,662 (642 → 4,304), planets-in-7th +1,785, 7th-lord +1,675, jupiter-in-10th +1,671, griha-pravesh +866, panch-mahapurush +695, saturn-in-10th +693, career-during-sade-sati +675.

**Site-level GSC average position was 8.8, 8.3 and 9.4 on 11-28, 11-29 and 11-30, against 6.0–7.4 on each of the 25 days before.** Three consecutive days at the highest impression counts of W (1,475–1,745), so it is not only "the last day is not final". It fits low-ranked pages entering (dated `/panchang/*` at 8–10). **Cause not determined**; the per-day page export (#953, open) settles it.

**Every day in `spikes` (none) and `watch` (4):**

| Date | Active users (median 30) | Source (`ga4-anomalies.json`) | Reading |
|---|---|---|---|
| 2026-11-06 | 57 | direct → `/rashifal/aries` (6 sessions, 17% engaged); 19 of 50 sessions zero-engagement, mostly (not set) desktop US | **mixed, about 38% automated-looking**; GSC clicks that day 17, Discover 0 |
| 2026-11-10 | 40 | direct → `/matching` (5, 0% engaged), `/numerology`, bing/organic → `/numerology` (4, 0% engaged); 21 of 35 sessions zero-engagement, desktop US | **mixed, about 60% automated-looking**; GSC clicks 14 |
| 2026-11-15 | 51 | google/organic → `/learn/rahu-mahadasha-ketu-antardasha/` (6, 83% engaged, 242 s), mobile India; plus 5 direct sessions on `/panchang/2026-12-02` at 0% engaged and 1.6 s | **real readers plus automated direct traffic**. Discover = 0 and GSC clicks = 14, so the usual "flat search clicks means Discover" reading does **not** apply; cause not determined |
| 2026-11-28 | 48 | direct → `/matching` (2); 20 of 41 sessions zero-engagement, 17 Chrome desktop **Singapore** | **mixed, about 49% automated-looking**; GSC clicks 16, Discover 0 |

Three of the four watch days carry automated-looking direct traffic aimed at `/matching` or a tool page. They are **not growth**. `/matching` is also the page that lost 7 positions; whether the two are related is not determined.

### 4.2 Where time is spent

`verify-first.json` and `ga4.json`, W, sessions summed across channels per landing:

| Page | Sessions | Engaged | Engaged rate | Avg engagement s | Pages/session |
|---|---|---|---|---|---|
| /muhurat/griha-pravesh | 46 | 41 | **89%** | 88 | 2.24 |
| /learn/rahu-mahadasha-ketu-antardasha | 61 | 33 | 54% | 114 | 1.43 |
| / | 56 | 32 | 57% | **242** | **4.41** |
| /learn/10th-lord-in-6th-house-career | 32 | 22 | 69% | 168 | 2.25 |
| /learn/career-during-sade-sati | 35 | 18 | 51% | 250 | 2.06 |
| /learn/jupiter-in-10th-house-career | 42 | 17 | 40% | 62 | 1.24 |
| /learn/7th-lord-placement-marriage-guide | 49 | 17 | **35%** | 54 | 1.23 |
| /learn/gochar-2026-planetary-transits | 45 | 14 | **31%** | **36** | 1.11 |
| /learn/sade-sati | 26 | 14 | 54% | 203 | 2.31 |
| /learn/mercury-remedies | 17 | 12 | 71% | 259 | 1.82 |

- The three largest impression gainers have the shortest stays: gochar-2026 (36 s, 31% engaged), 7th-lord (54 s, 35%), jupiter-in-10th (62 s, 40%). Traffic is arriving and leaving after about a minute.
- Tool funnels visible (GA4 events, W): `tool_submitted` 92, `ask_answered` 108, `form_start` 69, `kundli_generated` **42**, `muhurat_searched` 21, `matching_completed` 7, `dosha_check_completed` 4, `numerology_completed` 3, `subscribe_completed` **0**, `cta_click` 32. Events that began 2026-11-18 (`matching_completed`, `numerology_completed`, `muhurat_searched`, `dosha_check_completed`) hold partial history.
- 939 sessions → 42 `kundli_generated` events: **4.5 events per 100 sessions** (an events-to-sessions ratio, not a conversion rate).
- Server-side fresh kundlis (`kundli-submissions.json`, 2026-11-06 → 12-03): 44 fresh generations; **the GA4 ratio is not computable** — the GA4 window W is not inside `non_probe_dates` (only 11-08 and 11-24 → 12-03 are known non-probe), so no sum over W exists.
- `cta_click` from `/learn/*` (W, 32 events, 8 with unset paths): the leading flows are name-numerology → `/numerology` (5), career-during-sade-sati → `/` (3), sade-sati → `/kundli` (2) and → `/sade-sati-check` (2).

### 4.3 Errors

| Source | Reading |
|---|---|
| `llm-usage.json`, 7 days 2026-11-27 → 12-03 | 138 calls, 96 cache hits (69%), 42 misses, **0 fallbacks, 0 HTTP 5xx** on all 7 recorded days |
| Routes | natal 79 calls (84% hit, 6,731 tokens/call measured), rashifal 28 (92%, 4,379), ask 20 (0%, 2,009), today 5 (40%), monthly 4 (25%), matching 2 (0%) |
| Token budget | `peak_day_measured_tokens` **136,460 on 2026-12-02 = 68% of the 200,000 TPD ceiling**, against `peak_day_tokens` 13,640 for the same day. The file does not say why the two differ by 10×. #925 ("Peak day used 83% of the Groq daily budget", open) covers this class |
| `verify-production.yml`, last 30 runs | 29 success, 1 failure (2026-11-30T05:01Z) |

No route has errors or fallbacks in the measured window. The failure on 11-30 is not tracked by an open issue that I found, and later runs recovered; I did not file it.

### 4.4 Search demand (query view: **15% coverage**, partial)

| Theme | Evidence (W) | Existing page |
|---|---|---|
| Sade Sati long-tail ("astrology sade sati", "next sade sati", "sade sati periods", "sade sati comes after how many years") | each 14–29 impressions at positions 21–67, 0 clicks; new in W | `/learn/sade-sati/` and `/learn/career-during-sade-sati/` exist; I cannot tie the queries to a page (#1432) |
| Jupiter in 10th house | "jupiter in 10th house" 57 → 220 impressions, position 10.1 → 8.9, 1 click | `/learn/jupiter-in-10th-house-career/` (2,720 impressions, 6.8) |
| Griha pravesh 2027 dates | 6 queries, 1–3 impressions each at positions 3–4 | `/learn/griha-pravesh-muhurat-2026-2027/` exists, **crawled but not indexed**; `/muhurat/griha-pravesh` (917 impressions, 6.2) |
| Rashifal and Hindi rashifal | `/rashifal` 90 impressions at 6.4; `/hi/rashifal` 54 at 42; `/hi/rashifal/leo` 30 at 52.8 | pages exist; the Hindi ones rank far below the band |
| `/festivals` | 266 impressions at position **37.6**, 0 clicks | page exists |
| Year-bound transit page | `gochar-2026` 4,304 impressions at 4.5; query "guru transit in 2026 and 2027" 2 impressions at 15.5 | `/learn/gochar-2027-planetary-transits/` exists but **has never been crawled** (see 4.6) |

I name demand and existing pages only. Whether to build or edit is product-manager's.

### 4.5 Content opportunities (dates read from `festival_registry.py`, `upcoming(2026-12-03)`)

| Festival | 2026–27 date | Days away | /learn page | Search evidence in this run |
|---|---|---|---|---|
| Vivah Panchami | 2026-12-14 | 11 | **none** (`learn_article_for` returns None) | none in the 15% query view (not proof of none) |
| Gita Jayanti / Mokshada Ekadashi | 2026-12-20 | 17 | **none** | none in the query view |
| Dattatreya Jayanti (Margashirsha Purnima) | 2026-12-23 | 20 | **none** | none in the query view |
| Makar Sankranti / Pongal | 2027-01-15 | 43 | `makar-sankranti-2027` (shipped 2026-12-01) | page is **not indexed** (Discovered, never crawled) |
| Vasant Panchami | 2027-02-11 | 70 | none | outside the 6–8 week horizon; listed for the lead time |

- The three December rows exist in the registry with dates and `significance` text and are served by the `/festivals` calendar (266 impressions, position 37.6), which is the only page type they have now. They have no `/learn` page; I did not measure demand for them.
- Year-ending annual pages: `gochar-2026` (the top page, 4,304 impressions) is year-bound; its successor `gochar-2027` has 0 impressions and is not in Google's index. `vivah-muhurat-2027` (8 impressions, position 10, crawled 2026-10-01, changed 2026-12-01) is "Crawled - currently not indexed" (#1636 open).
- Dates above come from `festival_registry.py` as written; I did not verify them against an almanac this run.

### 4.6 Index status (`index-status.json`, generated 2026-12-03T21:14Z; 215 URLs, 0 errors)

| State | URLs |
|---|---|
| Submitted and indexed | 164 |
| Crawled – currently not indexed | **27** |
| Discovered – currently not indexed | **17** |
| URL is unknown to Google | **7** |
| **Not indexed in total** | **51** (24%) |
| Changed after Google's last crawl | **158** |
| Canonical mismatches / blocked | 0 / 0 |

Highest-value pages needing a re-crawl or an indexing request (`request_indexing`, ranked by the file):

| URL | Impressions (W) | Reason |
|---|---|---|
| /learn/7th-lord-placement-marriage-guide/ | 2,440 | changed 12-01, last crawl 11-23 |
| /learn/planets-in-7th-house-marriage/ | 2,161 | changed 12-01, last crawl 11-25 |
| /learn/sade-sati/ | 2,026 | changed 11-26, last crawl 11-20 |
| /learn/career-during-sade-sati/ | 1,437 | changed 11-27, last crawl 11-23 |
| /muhurat/griha-pravesh | 917 | changed 11-28, last crawl 11-08 |
| /learn/vivah-muhurat-2027/ | 8 | crawled, not indexed; changed 12-01, last crawl 2026-10-01 |
| /learn/griha-pravesh-muhurat-2026-2027/ | 0 | crawled, not indexed; last crawl 2026-08-09 |
| /learn/gochar-2027-planetary-transits/ | 0 | **never crawled** |
| /learn/makar-sankranti-2027/ | 0 | **never crawled** (shipped 2026-12-01) |

Not-indexed pages that already show impressions are mostly nakshatra articles (`swati-nakshatra` 17, `marriage-delayed` 13, `rohini-nakshatra` 10).

### 4.7 Measurement gaps

Compared against `measurements/2026-11-30.md`, `2026-12-01.md` and `2026-12-03.md`.

| Gap in this run | In all three previous reports? | Open issue |
|---|---|---|
| Ten highest-impression **queries** cannot be named (15% query coverage) | yes | **cannot be fixed**: Google withholds the rest. `--by query-page` (#1436 closed) and #1437 (workflow half, open) map queries to pages |
| Per-day page export (settles the 11-28 position drop, `/matching` onset, deploy-date splits) | yes | #953 open, #1076 open |
| Query → page mapping | yes | #1432 and #1437 open |
| Automated share of the Direct channel (322 sessions, 15% engaged) | yes | #1364 open |
| GA4 `page_location` (#1066 and #1093 cannot be scored) | yes | #1237 and #1448 open |
| GA4 `--journeys` never run by `agent-measure` | yes | #1534 open |
| GA4 daily rows sum to 943 sessions vs 939 in `ga4.json` | yes (879/882, 909/911, 939/943) | none open. **Probably** sessions that span midnight appearing on two days (unconfirmed). A 0.4% gap that does not change any conclusion, so I did not file it |
| GA4 `kundli_generated` ratio to the server count | yes | #1272 open |
| Why `peak_day_measured_tokens` is 10× `peak_day_tokens` | only in the 12-03 report | #925 covers the class; not in three reports, so not filed |

**Every gap that repeats in all three reports already has an open issue, except the 4-session daily-vs-total difference, which I judge explained. No new issue filed for a gap.**

## 5. Decay and findings that need action

| Finding | Comparison | Action |
|---|---|---|
| `/learn/sade-sati/` position 6.5 → 11.5 on 1,852 → 2,026 impressions (P → W) | the only page with ≥ 300 impressions that lost ≥ 2 positions besides `/matching` | scored on #426 (posted). #685 scores 2026-12-04 on the same page. No new issue: the settling measurement is a query × page export (#1432/#1437, open) |
| `/matching` 346 → 111 impressions, position 4.3 → 11.2 | tool page out of the top 5; confounded by #508 title (11-03) | #1076 open (date the onset with `--page-daily`) |
| Site-level position 8.8 / 8.3 / 9.4 on 11-28 → 11-30 | vs 6.0–7.4 on 25 prior days | needs the per-day page export (#953) |
| Pages that vanished: `pushya-nakshatra` (184 → 0, 2 clicks → 0), `jupiter-remedies` (72 → 0), `surya-sun` and `ketu` (22–23 → 0) | P → W | cause not determined; these sit in the long tail |
| Direct traffic engaged 71 → 49 while sessions rose 222 → 322 | P → W | #1364 |

**New issues filed this run: none.** Each finding above already has an open issue or a pending score on one, and a duplicate would add noise.

## 6. What I could not determine, and the one measurement that would settle it

| Not determined | The measurement |
|---|---|
| Whether #508, #685, #835 or any 2026-11 title edit moved CTR | per-day page export (#953), so a page can be split at its deploy date |
| Whether the sade-sati position fall is a query-mix effect | query × page export (#1432/#1437) |
| What drove site-level position to 8.8–9.4 on 11-28 → 11-30 | per-day page export |
| Structural vs seasonal share of the +94% impressions | a year-earlier window does not exist; wait for next November, or compare against a non-seasonal control page group |
| Whether the Direct sessions are people | an automated-traffic cohort file (#1364) |
| Demand for Vivah Panchami, Gita Jayanti and Dattatreya Jayanti | the query view sees 15%; a zero there is not a zero. A GSC page export on `/festivals` split by query would settle it |
| #618's "zero owner alerts" | alerts are in no export |

## 7. Writes made this run

| Write | Where |
|---|---|
| Score comment, MISS on guard (b) | issue #426 (https://github.com/mahAnuj/astro-ai/issues/426#issuecomment-7392587484) |
| Timer lines for 25 pending issues | `/tmp/analyst-timers.txt` |
| This report | `/tmp/report.md` |
