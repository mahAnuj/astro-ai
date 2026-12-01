# Analyst report — 2026-12-01

**W (current window) = 2026-11-01 → 2026-11-28** (28 days, last 3 days excluded; GSC lags 2–3 days, GA4 24–48 h).
**P (previous window) = 2026-10-04 → 2026-10-31** (28 days).
Every number below was read from the `/tmp` exports this run. "Not determined" means the files do not say, not that it is zero.

Coverage, stated once and applying to every figure it sits beside:

| export | window | dimension | coverage |
|---|---|---|---|
| `gsc-band.json` / `gsc-all.json` | W | page | 100% of 34,116 impressions; band list prints 101 rows = **71%** (24,311 impr) |
| `gsc-trend-page.json` | W vs P | page | 100% of W; page-row sums are 34,216 (W) and 16,636 (P): rows sum above the 34,116 property total, so treat as ±0.3% |
| `gsc-trend-query.json` | W vs P | query | **14%** of W impressions (Google withholds the rest); conclusions about the whole band cannot rest on it |
| `ga4.json` | W | landing × channel | rows = 870 of 909 sessions = **96%**; 114 landings incl. query-string and trailing-slash variants (105 after folding) |
| `ga4-daily.json` / `ga4-trend.json` | W (and P for trend) | date / channel | 28 of 28 days with traffic; daily sums to 911 sessions vs 909 in `ga4-trend.json` and `ga4.json` (2-session gap, not reconciled) |
| `index-status.json` | captured 2026-12-01T04:37Z | sitemap URL | 214 of 214 inspected, 0 errors, `partial: false` |
| `llm-usage.json` | trailing 7 days to 2026-12-01 | route | `http_5xx_days_recorded` **4 of 7** |

---

## 1. The 6–20 band against OBJECTIVE.md

OBJECTIVE.md: *move the 6–20 position band into the top 5 on the ten highest-impression queries.*

| item | value (W unless stated) |
|---|---|
| Ten highest-impression **queries** into the top 5 | **Not determinable.** The query export sees 14% of impressions, so the ten cannot be named. Open: #1432 (query→page map) |
| Page proxy: of the ten highest-impression **pages**, how many have average position ≤ 5 | **1 of 10** (gochar-2026, 4.6, P: 5.9). The other nine sit at 5.4–8.3 |
| Band list (pages with average position 6–20) | 101 pages, 24,311 impressions (71% of W), **337 clicks, CTR 1.39%** |
| Of those, at position ≤ 10 | 88 pages, 23,955 impressions |
| Median CTR of band pages with ≥ 100 impressions | **1.34%** (n = 27) |
| Site total | 34,116 impressions, 480 clicks, CTR 1.41% (GSC date export, W) |

Position in page mode is the page's **average across its queries**, not any one query's.

### Band list, ranked by the file's `band_opportunity` (top 15; W; GSC `dimension: page`, 100% coverage)

"Gap" = impressions × 1.34% (the band's own median) − actual clicks. A ceiling, not a forecast.

| # | page | impr | clicks | CTR | pos | opp. | gap | edit pending on it |
|---|---|---|---|---|---|---|---|---|
| 1 | /learn/debilitated-sun-career/ | 2,517 | 14 | **0.56%** | 6.3 | 137.0 | +19.7 | #835 (deployed 2026-11-13, window not clean) |
| 2 | /learn/jupiter-in-10th-house-career/ | 2,587 | 33 | 1.28% | 6.9 | 122.2 | +1.7 | #1073 (deployed 11-16) |
| 3 | /learn/rahu-mahadasha-ketu-antardasha/ | 2,731 | 52 | 1.90% | 6.6 | 111.9 | −15.4 (above median) | #1075 (11-16) |
| 4 | /learn/7th-lord-placement-marriage-guide/ | 2,257 | 24 | 1.06% | 6.9 | 111.4 | +6.2 | none named |
| 5 | /learn/planets-in-7th-house-marriage/ | 2,059 | 20 | **0.97%** | 6.4 | 103.5 | +7.6 | none named |
| 6 | /learn/sade-sati/ | 1,947 | 17 | **0.87%** | 8.3 | 99.8 | +9.1 | #685 (11-03), #426 (11-02) |
| 7 | /learn/panch-mahapurush-yoga/ | 1,221 | 17 | 1.39% | 7.4 | 56.3 | ≈0 | #553 (scored below) |
| 8 | /learn/mangal-mars-in-vedic-astrology/ | 671 | 3 | **0.45%** | 7.7 | 37.3 | +6.0 | none |
| 9 | /learn/saturn-in-10th-house-career/ | 722 | 11 | 1.52% | 7.3 | 32.3 | −1.3 | none |
| 10 | /learn/sun-in-10th-house-career/ | 595 | 8 | 1.34% | 6.2 | 27.7 | 0 | none |
| 11 | /learn/manglik-dosh/ | 499 | 4 | 0.80% | 7.2 | 25.9 | +2.7 | none |
| 12 | /learn/shukra-venus-in-vedic-astrology/ | 448 | 3 | 0.67% | 6.1 | 23.9 | +3.0 | none |
| 13 | /learn/sun-mahadasha/ | 642 | 15 | 2.34% | 6.3 | 23.5 | −6.4 | none |
| 14 | /learn/vimshottari-dasha-explained/ | 440 | 3 | 0.68% | 8.4 | 23.4 | +2.9 | #1072 (11-17) |
| 15 | /learn/rahu-in-vedic-astrology/ | 370 | 1 | **0.27%** | 8.0 | 21.2 | +4.0 | none |

### CTR outliers (compared with the band's own 1.34% median)

| page (W) | impr | CTR | position | reading |
|---|---|---|---|---|
| debilitated-sun-career | 2,517 | 0.56% | 6.3 | largest CTR gap on the site; title/snippet problem, not content. #835 edit is in W (deploy 11-13), so W cannot score it |
| gochar-2026-planetary-transits | 4,129 | 0.73% | **4.6** | top page by impressions, outside the 6–20 band, CTR a little over half the band median at a better position. Title/description edit PR #1602 merged **2026-11-29, after W**, so W is the clean "before" number. Tracked by open #1600 |
| planets-in-7th-house-marriage | 2,059 | 0.97% | 6.4 | below median, no edit pending |
| sade-sati | 1,947 | 0.87% | 8.3 | below median; #685 is in W (deploy 11-03) |
| mangal-mars, rahu-in-vedic, shukra-venus, vimshottari | 370–671 | 0.27–0.68% | 6.1–8.4 | single-digit clicks: indicative, not measured |
| muhurat/griha-pravesh | 845 | **3.91%** | 6.3 | the band's best performer; 33 clicks |

### Decay (W vs P, `gsc-trend-page.json`, page mode)

| page | impr P → W | position P → W | clicks P → W | note |
|---|---|---|---|---|
| /matching | 340 → **114** | 4.3 → **11.2** | 2 → 2 | only page with ≥ 100 impr that lost > 1.5 positions. **Confounded** by #508 (title edit, deploy 2026-11-03, inside W). Onset undatable without a per-day page export (#953, #1076, both open) |
| /rashifal | 150 → 96 | 8.7 → 6.6 | 0 → 1 | position improved; impressions fell |
| /learn/pushya-nakshatra/ | 184 → 5 | 7.4 → 6.6 | 2 → 0 | impressions collapsed; cause not determined |
| /learn/jupiter-remedies/ | 75 → 3 | 7.3 → 3.0 | 0 → 0 | same |
| /learn/vivah-muhurat-2027/ | 54 → 11 | 9.6 → 9.0 | 0 → 0 | index status: *Crawled – currently not indexed* (see §6) |
| /learn/ketu-in-vedic-astrology/, surya-sun-in-vedic-astrology/, financial-struggles | 26 / 24 / 22 → 0 | – | 0 → 0 | dropped out of W entirely; sample too small to carry a conclusion |

Everything else with ≥ 100 impressions held or gained position.

---

## 2. Scores — closed issues with a `thesis:` and a `metric:`, last 45 days

Read from `gh issue list --state closed`, 387 closed since 2026-10-17; filtered for a `thesis:` and `metric:` line. A window is **clean** only if it starts on or after the deploy. Today − 31 days = 2026-10-31.

### Scored this run

| issue | thesis (short) | predicted | actual (W, source) | verdict |
|---|---|---|---|---|
| **#553** panch-mahapurush-yoga: link `/kundli`, remove the false matching claim | the reader gets a route to the tool that answers them | GA4 pages/session, landing `/learn/panch-mahapurush-yoga/`, Organic Search, ≥ 1.30 on ≥ 10 sessions (before 1.00 on 4) | **1.79 on 19 sessions**; Direct 1.88 on 8 (`ga4.json`); `cta_click` to `/kundli` from that page: **1** (`ga4-events.json`, partial from 11-03) | **HIT on the metric, weakly attributable.** Posted on #553. Baseline was n = 4; the page template has no commit since 10-31, but registry/site-wide edits and 614 commits landed on `main` in W, and impressions on the page rose, so visitor mix changed |
| **#1506** HTTP 5xx per route in the export | the analyst can report 5xx | 5xx count per route for a stated window | `http_5xx_total` 0, window 2026-11-25 → 12-01, **4 of 7 days recorded** | **MET with coverage caveat.** Posted on #1506 |

### Misses and not-yet-hits, with the same prominence as hits

| issue | status | detail |
|---|---|---|
| #311 (title/description, band) | **MISS** (scored 2026-11-13, not re-posted) | bar missed by 0.56 pp |
| #329 | **UNSCOREABLE at this traffic: 3 vs 10** (scored 2026-11-14) | scoring stopped |
| #276 | BAR MET, **not attributable to the CTA** (2026-11-14) | |
| #508 `/matching` title | **Thesis already contradicted on position**: 4.3 → 11.2, its own guard (±1.5 of 4.3) is outside. Not scoreable until 2026-12-04 (clean window) | cause of the decay not determined; do not ship another `/matching` title edit until #1076 dates the onset |
| #835 debilitated-sun "which sign" | pending, scoreable 2026-12-14 | **early read, not a score** (W contains the deploy): 16 matching query rows in the query export (14% coverage) need re-reading on a clean window; whole-page CTR is still 0.56% |
| #685 sade-sati title | pending, scoreable 2026-12-04 | page CTR 0.87% on 1,947 impressions in W; the last analyst note records Google's crawl was older than the edit |

### Pending — one note each already on the issue, nothing re-posted

| issue | deploy (merge) | scoreable from | timer line written |
|---|---|---|---|
| #426 sade-sati Saturn-exit dates (guard) | 2026-11-02 | 2026-12-03 | yes |
| #508 | 2026-11-03 | 2026-12-04 | yes |
| #685 | 2026-11-03 | 2026-12-04 | yes |
| #570 cta_click | 2026-11-03 | 2026-12-04 | yes |
| #518 route learn articles to tools (5 slices; last 11-06) | 2026-11-06 | 2026-12-07 | yes |
| #735 `/admin` sessions → 0 | 2026-11-11 | 2026-12-12 | yes |
| #835 | 2026-11-13 | 2026-12-14 | yes |
| #1075, #1073, #1074 | 2026-11-16 | 2026-12-17 | yes ×3 |
| #1072, #1071 (guard), #1068 | 2026-11-17 | 2026-12-18 | yes ×3 |
| #1322, #1325, #1336 (muhurat) | 2026-11-21 | 2026-12-22 | yes ×3 |
| #1070 funnels | 2026-11-24 | 2026-12-25 (blocked on a file nothing writes, per its note) | yes |
| #1606 gochar-2027 links | 2026-11-29 | 2026-12-30 | yes |
| #1571 gochar-2027 | 2026-11-28 | 2027-02-28 | yes |

19 lines in `/tmp/analyst-timers.txt`, format `target=issue:<n> key=score-<n> due=<date> action=measure:<n>`.

Not scored here because the metric is deterministic (a grep or a count, not a GA4/GSC delta): #1546, #1509, #1501, #1504, #1466, #1178 (already noted "not scoreable from GA4/GSC"). #1400, #1277, #1115 were scored earlier (delivered / MET / MET).

---

## 3. Confounds

| confound | what I read | consequence |
|---|---|---|
| Concurrent ships | `git log origin/main --since=2026-11-01` = **614 commits**. Heavy overlap on `/learn` copy: grounding rewrites, claim removals (#1526, #1532), titles (#690, #696, #1202, #1602), answer-first ledes (#835, #1075, #1073, #1072), tool routes (#518 slices), muhurat rules and finder (#1322, #1325, #1336) | a delta on any band page **cannot be attributed to one ship**; only ships that touched a different page and a different surface can be separated |
| Seasonality | `festivals.py` rows inside P or W: Navratri 10-11, Dussehra 10-20, Karva Chauth 10-29, Dhanteras 11-06, **Diwali 11-08**, Govardhan Puja 11-10, Bhai Dooj 11-11, Chhath 11-15, Devuthani Ekadashi 11-20, Tulsi Vivah 11-21, Kartika Purnima 11-24. Wedding and house-warming season also opens in W. gochar-2026 is year-bound and is +3,621 of the page-level impression gain | **No year-earlier window exists**, so the seasonal share is **not determined**. I did not check these dates against an almanac; they are registry rows |
| Page reachable? | `/health` and verify-production: 29 of the last 30 runs `success`; the one failure was 2026-11-30T05:01Z (see §5). LLM `fallbacks` 0, HTTP 5xx 0 on 4 recorded days of 7 | no evidence of a broken page in W; the 5xx record is incomplete |
| Index lag | **164 of 214** sitemap URLs flagged "changed after Google's last crawl". The file's own note says commit staleness overstates `/rashifal*` and `/panchang*` | a title or lede edit Google has not re-fetched cannot have moved CTR yet. This is the main reason the CTR-gap edits are not scoreable |
| Automated traffic | see §4, watch days | GA4 sessions overstate readers by an amount not sized (#1364) |
| Sample size | most single pages have < 30 clicks in W | page-level CTR differences under about 0.5 pp are indicative only |

---

## 4. Lever 1 — Growth (W vs P)

### Site level

| metric | P (10-04 → 10-31) | W (11-01 → 11-28) | Δ |
|---|---|---|---|
| GA4 sessions | 489 | **909** | +420 (+85.9%) |
| GA4 active users | 377 | 761 | +384 (+101.9%) |
| GA4 new users | 368 | 751 | +383 (+104.1%) |
| GA4 engaged sessions | 213 | 385 | +172 (+80.8%) |
| Engagement seconds | 49,202 | 100,521 | +104.3% (110.6 s per session in W vs 100.6 in P) |
| GSC impressions (page-row sum) | 16,636 | 34,216 | +17,580 (+106%) |
| GSC clicks (page-row sum) | 182 | **480** | +298 (+164%) |
| Returning user-days | not measured (daily export has one window) | 88 = **10.9%** of user-days (`status: ok`) | – |

`active_users` per channel does not sum to the site total, so users are quoted only at site level.

### By channel (`ga4-trend.json`, GA4, W vs P)

| channel | sessions P → W | engaged P → W | read |
|---|---|---|---|
| Organic Search | 250 → **593** (+137%) | 129 → 332 | carries **343 of the 420 added sessions (82%)**, 56% engaged vs 52% in P |
| Direct | 214 → 311 (+45%) | 71 → **52** | added 97 sessions and **lost 19 engaged ones**: 16.7% engaged vs 33% in P. The weakest cohort; automated share **not determined** (#1364 open) |
| AI Assistant | 19 → **5** (−74%) | 12 → 0 | small numbers, cause not determined |
| Unassigned | 7 → 0 | 1 → 0 | gone |

### Which page groups drive it (`gsc-trend-page.json`, W vs P, page mode)

| group | impr P → W | clicks P → W |
|---|---|---|
| /learn | 15,340 → **31,834** | 155 → **410** |
| /muhurat | 183 → 984 | 9 → 38 |
| /numerology | 15 → 234 | 2 → 10 |
| /panchang | 71 → 193 | 1 → 3 |
| / | 148 → 212 | 9 → 10 |
| /kundli | 57 → 106 | 4 → 5 |
| /rashifal | 184 → 141 | 0 → 1 |
| /matching | 340 → 114 | 2 → 2 |

`/learn` is 93% of W impressions and 85% of W clicks. Biggest risers by impressions: gochar-2026 508 → 4,129; jupiter-in-10th 847 → 2,587; 7th-lord 586 → 2,257; planets-in-7th 342 → 2,059; griha-pravesh tool page 51 → 845; career-during-sade-sati 710 → 1,397; sun-mahadasha 23 → 642. Positions on most of them are **unchanged or slightly better** (e.g. jupiter-in-10th 7.1 → 6.9, 7th-lord 7.4 → 6.9): the gain is a wider ranking footprint at similar position, plus one time-bound page (gochar-2026, 20% of the impression gain). **Structural vs seasonal: not determined** (no year-earlier window). Within W, GSC impressions are flat-to-rising: 17,044 in 11-01..11-14 vs 17,072 in 11-15..11-28; clicks fell 251 → 229.

### Daily series (W)

| fact | value |
|---|---|
| GA4 median active users per day | 26.5 |
| `spikes` in `ga4-anomalies.json` (rule: users ≥ max(2×median, median+10, 15)) | **none** |
| `watch` days (users ≥ median + 10 = 39, under the spike bar) | 4: 11-06, 11-10, 11-15, 11-28 |
| Discover (`gsc-discover.json`) | **0 clicks, 0 impressions on all 28 days** |
| GSC one-day click peak | 2026-11-23: 36 clicks (CTR 2.86%) vs a W median of 16; GA4 that day 38 users, just under the watch bar. Cause not determined: no per-day page export (#953) |

### Every `watch` day, with its source

| date | users (median 29) | what the files say | verdict |
|---|---|---|---|
| 2026-11-06 | 57 | top source `(direct)` → `/rashifal/aries` (6 sessions, 17% engaged, 3.5 s). 19 of 50 sessions had zero engagement: `(not set)`/desktop/US 10, Chrome/desktop/US 6, Chrome/mobile/US 3. The readers: google/organic → `/learn/rahu-mahadasha-career-problems/` 4 sessions, 224 s, and Chrome mobile India 8 sessions, 62% engaged. GSC clicks 17 that day, Discover 0 | **mixed**: a block of automated-looking US sessions on top of a real base. Not growth |
| 2026-11-10 | 40 | `(direct)` → `/matching` 5 sessions (0% engaged), `(direct)` → `/numerology` 4, **bing/organic → `/numerology` 4 sessions, 0 engaged**. 21 of 35 sessions zero engagement: `(not set)`/desktop/US 9, Chrome/desktop/US 8, Edge/desktop/US 2. Real: Chrome mobile India 8 sessions, 50% engaged, 169 s | **mostly automated**. Not growth |
| 2026-11-15 | 51 | google/organic → `/learn/rahu-mahadasha-ketu-antardasha/` 6 sessions, 83% engaged, 242 s (real). Also `(direct)` → `/panchang/2026-12-02` 5 sessions, 0% engaged, 1.6 s; `(direct)` → `/kundli` 3, 0 engaged; and **Chrome/mobile/China 9 sessions, 0 engaged**. GSC clicks 14 (ordinary); Discover 0, so not Discover | **mixed**. The file's own one-line explanation says "looks like real readers", but the by-tech table shows 9 China sessions with zero engagement; I count those as automated. India mobile (17 sessions, 59% engaged) is real |
| 2026-11-28 | 48 | `(direct)` → `/matching` 2 sessions; **Chrome/desktop/Singapore 17 sessions, 0 engaged**, Android Webview/China 2. 20 of 41 sessions zero engagement. Real: India mobile 9 sessions, 67% engaged, 93 s; google/organic → jupiter-in-10th, planets-in-7th, griha-pravesh. GSC clicks 16, Discover 0 | **mixed**: a Singapore block of 17 on a base of ordinary readers. Not growth |

Net: all four `watch` days are an automated block on top of an ordinary day. Excluded from the claim "growth".

### Internal-traffic leak check (`admin_sessions`, #735)

Nonzero on 2026-11-04 (2), 11-05 (3), 11-09 (2) = 7 sessions: **all before the 2026-11-12 cut-off**. **0 on every day 2026-11-12 → 11-28.** No leak to file. (`ga4.json` shows `/admin/ops` as 7 landing sessions, matching.)

### Returning users

88 user-days = **10.9%** of daily active users (W, `status: ok`). Not comparable to P: the daily export holds one window.

---

## 5. Levers 2–3 — where time is spent, and errors

### Where time is spent (W, GA4 `ga4.json` + `verify-first.json`, busiest pages by engaged sessions)

| page | sessions | engaged | engaged rate | avg engaged s | GSC impr | pos |
|---|---|---|---|---|---|---|
| /learn/rahu-mahadasha-ketu-antardasha | 62 | 35 | 56% | 109 | 2,732 | 6.6 |
| /muhurat/griha-pravesh | 36 | 32 | **89%** | 90 | 845 | 6.3 |
| / | 56 | 32 | 57% | **244** | 212 | 5.3 |
| /learn/10th-lord-in-6th-house-career | 30 | 21 | 70% | 176 | 748 | 7.3 |
| /learn/career-during-sade-sati | 33 | 17 | 52% | 245 | 1,397 | 5.4 |
| /learn/gochar-2026-planetary-transits | 45 | 16 | **36%** | **39** | 4,129 | 4.6 |
| /learn/jupiter-in-10th-house-career | 39 | 16 | 41% | 49 | 2,587 | 6.9 |
| /learn/sade-sati | 25 | 15 | 60% | 217 | 1,947 | 8.3 |
| /learn/7th-lord-placement-marriage-guide | 40 | 14 | **35%** | 48 | 2,257 | 6.9 |
| /learn/panch-mahapurush-yoga | 28 | 12 | 43% | 201 | 1,221 | 7.4 |

Reading: the three pages with the most impressions after rahu-ketu (gochar-2026, jupiter-in-10th, 7th-lord) hold readers for under a minute (39–49 s) and a third to 41% engage. The pages that hold time are the ones that were rewritten to answer one question (rahu-ketu 109 s, career-during-sade-sati 245 s, sade-sati 217 s). Other short-stay landings in `ga4.json`: chronic-health-issues-kundli 25 sessions / 5 engaged / 20 s; sun-mahadasha 13 / 4 / 11 s; `/matching` 14 sessions / **1** engaged / 17 s (11 of them Direct).

Overall W engagement: 385 engaged of 909 sessions (42%); Organic Search 56%, Direct 17%.

### Tool funnel (`ga4-events.json`, GA4 events, W; counts are events, not sessions)

| event | count | note |
|---|---|---|
| page_view / session_start | 1,632 / 910 | 1.8 views per session |
| form_start | 76 | |
| tool_submitted | 83 | |
| **kundli_generated** | **45** | 5.0% of 909 sessions. Mixed: #1068 (stop firing on re-renders) deployed **2026-11-17**, inside W, so part of W is inflated |
| ask_answered | 117 | the most-used tool |
| muhurat_searched | 13 | partial history from 2026-11-18 |
| matching_completed / numerology_completed / dosha_check_completed | 6 / 3 / 4 | partial history from 2026-11-18 |
| subscribe_completed | **0** | a measurement over W |
| cta_click | **32** | partial history from 2026-11-03 |
| share | 4 | |

**GA4 vs server-side kundli ratio: not computable.** `kundli-submissions.json` window is 2026-11-04 → 2026-12-01; the GA4 events window starts 2026-11-01, before `window.from`. Only 8 dates are in `non_probe_dates` (11-08, 11-24 → 11-30). `totals.fresh_generations` is 43 over every known day and must not be divided by GA4. (Already noted once on #1068; not re-posted.) Open: #1272.

**`cta_click` from/to (W, partial from 11-03):** 32 events; 8 have `(not set)` for both ends. Learn → tool routes: name-numerology-explained → /numerology 5; sade-sati → /kundli 2 and → /sade-sati-check 2; career-during-sade-sati → /sade-sati-check 1 and → `/` 3; and one each: kaal-sarp-dosh → /kaal-sarp-check, panch-mahapurush-yoga → /kundli, rahu-mahadasha-career-problems → /dasha, rahu-mahadasha-ketu-antardasha → /dasha, saturn-in-10th → /kundli, sun-in-10th → /kundli. 32 clicks on 909 sessions is 3.5 per 100 sessions.

### Errors (W / trailing 7 days)

| source | finding | tracked by |
|---|---|---|
| `llm-usage.json`, 7 days to 2026-12-01 | **0 fallbacks, 0 HTTP 5xx on the 4 days recorded of 7**; 151 calls, 110 cache hits (72%), 137,516 input / 24,294 output tokens. By route: natal 88 calls (87% hit, 6,706 tokens/call over 11 measured), rashifal 28 (100% hit), **ask 20 calls, 0% hit, 1,999/call**, today 10 (40% hit), monthly 3 (33%), matching 2 (0%) | no error to track; the 3 unrecorded 5xx days are a coverage gap on #1506 (closed) |
| Peak day | `peak_day_tokens` 5,915 on 2026-11-28, and `peak_day_measured_tokens` 34,941 on 2026-11-27 (the file carries both, labelled differently; I cannot tell from the file why they differ) | not an error; against a 200,000 tokens/day ceiling the larger is 17% |
| `gh run list --workflow verify-production.yml --limit 30` | **29 success, 1 failure.** The failure: **2026-11-30T05:01Z, `workflow_dispatch`** — *"could not reach the natal reading (HTTP 400) and it is not the over-quota page"*, in a step named "#216/#218 rule sources cite a book the repo holds". The smoke sweep that run read 0 bad of 190 pages; deploy gate `exact`, revision `bhagya-00931-dts`. The next run, 2026-11-30T19:17Z (`schedule`), **succeeded** | **no open issue.** I did not file: one failure in 30, self-cleared on the next run, and an HTTP 400 from a probe POST may be the probe, not a visitor. **What would make it a finding: a second failure, or a visitor-side 400 on `/reading` — neither is measured today** |

---

## 6. Lever 4 — Search demand

(Query-level: 14% of W impressions, so what follows describes only the visible share. The page-level sections above are the full view.)

| theme (W, `gsc-trend-query.json`) | visible impr (P → W) | pos | clicks | page that serves it | action for product-manager |
|---|---|---|---|---|---|
| "sun debilitated … which sign / degree / meaning" (about 9 queries, e.g. "sun debilitated in which sign" 267, "sun is debilitated in which sign" 131, "sun debilitation degree" 64 [new], "sun debilitated meaning" 25) | ~700 → rising | 5.8–8.9 | 1–2 | **/learn/debilitated-sun-career/** (exists; #835 edit pending) | none: do not propose a new page |
| "rahu mahadasha ketu antardasha" and variants (~10 queries, 280 / 44 / 43 / 35 / 33 / 31 …) | steady | 6.3–10.6 | 10 on the head query | **/learn/rahu-mahadasha-ketu-antardasha/** (exists; #1075) | none |
| "jupiter in 10th house", "guru in 10th house", "jupiter 10th house" (189 [P 41], 103 [28], 31 [3]) | up 4–10× | 8.2–10.7 | 1, 0, 0 | **/learn/jupiter-in-10th-house-career/** (exists; #1073) | the page title says "career"; queries without "career" sit at 9.7–10.7, one position off the first page |
| "which mahadasha is best for career" (75, P 6), "in which mahadasha marriage happens" (16, pos 3.5) | up | 8.5 / 3.5 | 0 | /learn/vimshottari-dasha-explained or the career mahadasha pages (#1072 pending, deployed 11-17) | none until #1072 scores |
| "7th lord in 12th house love or arranged marriage" (31, new), "7th lord in 7th house spouse meeting" (26), "which planet is best in 7th house" (13), "planets in 7th house" (17) | new | 6.1–9.2 | 0–1 | /learn/7th-lord-placement-marriage-guide, /learn/planets-in-7th-house-marriage (exist; CTR 1.06% / 0.97%) | none |
| "10th lord in 6th house" (69, P 37) | up | 8.9 | 1 | /learn/10th-lord-in-6th-house-career (exists, CTR 3.88%) | none |
| "cheiro numerology calculator" (17, new, pos 5.8, 2 clicks) | new | 5.8 | 2 | `/numerology` (exists; 234 impr, pos 6.4, CTR 4.27%) | none |
| "does yelinati sani effect my career" (20, new, pos 7.5) | new | 7.5 | 0 | /learn/career-during-sade-sati (exists) | none |
| **"yes"** (133 impr, pos 3.7) | 28 → 133 | 3.7 | 0 | **no page I can name**; not an astrology query | not demand to build for. Flagged only because it is the fourth-largest visible query |
| **"bhagya chart"** (35, pos 6.2, **3 clicks**) | 15 → 35 | 6.2 | 3 | home / brand | the only branded query visible; 8.6% CTR |
| "vimshottari dasha" (12 impr, pos **36.8**) | new | 36.8 | 0 | /learn/vimshottari-dasha-explained | head term, nowhere near page one |

Page-level, no query data: `/festivals` has **232 impressions at position 41.7 and 0 clicks** (indexed). No event page ranks for any festival term in W. Not determined which festival queries these are.

---

## 7. Lever 5 — Content opportunities (time-bound)

Dates are the `festivals.py` rows as read this run (`festivals_for_date`, 2026-12-01 → 2027-01-25). **They are not checked against an almanac**; a page built on them must record its source next to each date (CLAUDE.md, verify-before-claim).

| date (registry) | festival | existing page | demand seen |
|---|---|---|---|
| 2026-12-01 | Kalabhairav Jayanti | `/festivals` listing only | none visible |
| **2026-12-14** | Vivah Panchami | `/festivals` listing; vivah muhurat page exists (see below) | none visible |
| **2026-12-20** | Gita Jayanti (Mokshada Ekadashi) | `/festivals` only | none visible |
| **2026-12-23** | Dattatreya Jayanti (Margashirsha Purnima) | `/festivals` only | none visible |
| **2027-01-15** | Makar Sankranti; Pongal (Thai Pongal) | `/festivals` only | none visible |

No `/learn` article exists for any of these (`ls templates/learn` names only gochar-2026/2027, vivah-muhurat-2027 and griha-pravesh-muhurat-2026-2027 among the year- or date-bound pages). `/festivals` itself is at position 41.7, so a `/learn` article would not cannibalise anything that ranks. **No W query for any of them is visible**, so this is calendar-driven, not demand-driven; the 14% query coverage cannot rule demand out.

**Annual pages whose year is ending**

| page | state (W / index status) | note |
|---|---|---|
| `/learn/gochar-2026-planetary-transits/` | **4,129 impr (top page), pos 4.6, 0.73% CTR, 36% engaged, 39 s** | year-bound. Its successor `/learn/gochar-2027-planetary-transits/` is **"URL is unknown to Google"** (0 impressions). #1606/#1607 added in-body links on 11-29; timer set for 12-30 |
| `/learn/diwali-muhurat-2026/` | 70 impr, pos 11.3 | year-bound; passed on 2026-11-08 |
| `/learn/vivah-muhurat-2027/` | 11 impr (P 54), pos 9.0; **Crawled – currently not indexed**, last crawl 2026-10-01, changed 2026-11-28 | the page with the wedding-season demand is not in the index |
| `/learn/griha-pravesh-muhurat-2026-2027/` | 0 impr; **Crawled – currently not indexed**, last crawl 2026-08-09, changed 11-28 | while the tool page `/muhurat/griha-pravesh` holds 845 impr at pos 6.3, 3.91% CTR |
| `/panchang/2026-12-02` | 75 impr, pos 9.2 | dated pages; the Direct sessions to it on 11-15 were zero-engagement |

---

## 8. Lever 6 — Index status (`index-status.json`, captured 2026-12-01T04:37Z, 214 URLs)

| status | count |
|---|---|
| Submitted and indexed | **163** |
| Crawled – currently not indexed | 28 |
| Discovered – currently not indexed | 14 |
| URL is unknown to Google | 9 |
| **Not indexed total** | **51** |
| Changed after Google's last crawl | **164** (overstated for /rashifal*, /panchang*) |
| Canonical mismatch / blocked / errors | 0 / 0 / 0 |

Ranked by value (the file's `request_indexing` list, 10 rows, plus impressions):

| URL | W impr | why |
|---|---|---|
| /learn/7th-lord-placement-marriage-guide/ | 2,257 | changed 11-24, crawled 11-23 |
| /learn/planets-in-7th-house-marriage/ | 2,059 | changed 11-26, crawled 11-25 |
| /learn/sade-sati/ | 1,947 | changed 11-26, crawled 11-20 |
| /learn/career-during-sade-sati/ | 1,397 | changed 11-27, crawled 11-23 |
| /learn/rahu-mahadasha-career-problems/ | 1,187 | changed 11-27, **crawled 11-11** (16 days old) |
| /muhurat/griha-pravesh | 845 | changed 11-28, **crawled 11-08** (20 days old) |
| /learn/saturn-in-10th-house-career/ | 722 | changed 11-27, **crawled 11-04** (24 days old) |
| /learn/vivah-muhurat-2027/ | 11 | not indexed, changed 11-28 |
| /learn/gochar-2027-planetary-transits/ | 0 | unknown to Google |
| /learn/griha-pravesh-muhurat-2026-2027/ | 0 | not indexed, changed 11-28 |

The three oldest crawls sit on pages with 722–1,187 impressions: the edits made since cannot have affected the CTR in W. The not-indexed pages with the most impressions each have ≤ 58 (ashwini-nakshatra 58, swati 19, marriage-delayed 16, rohini 14, dhana-yoga 14, ketu-remedies 13).

---

## 9. Lever 7 — Measurement gaps (this run vs the last three reports: 2026-11-28, -29, -30)

| gap | in 11-28 / 11-29 / 11-30 / today | open issue covering it | action |
|---|---|---|---|
| ten highest-impression **queries** not determinable (14% coverage) | yes / yes / yes / yes | **#1432** (open) | none, covered |
| Direct channel's automated share not sized | yes / yes / yes / yes | **#1364** (open) | none, covered |
| per-day page export, so `/matching` and other onsets are undatable | yes / yes / yes / yes | **#953**, **#1076** (open) | none, covered |
| server-side vs GA4 kundli ratio | yes / yes / yes / yes | **#1272** (open) | none, covered |
| seasonal vs structural split (no year-earlier window) | yes / yes / yes / yes | none: **a structural impossibility on a site this young**, not a missing export; goes away at about 2027-10 | **no issue**: nothing to build; it needs time |
| 5xx coverage: 3 of 7 days have no record | new this run | none | **not filed**: appears in this report only; if it is the same in the next two, file it |
| prior-window returning users | yes / yes / yes / yes | none | **not filed**: the P-window returning figure needs a second daily export. If it is still missing in the next report I will file one issue |
| engaged-session count by landing is missing for the 39 unmatched landing sessions (96% coverage) | partial | none | below the bar |

**Issues filed this run: none.** Every repeated gap has an open issue. The only finding without one (verify-production's single HTTP 400 failure) is a single, self-cleared run.

---

## 10. What I could not determine, and the single measurement that settles each

| unknown | measurement that settles it |
|---|---|
| Whether any of the ten highest-impression queries is in the top 5 | `fetch_gsc.py --by query-page` over W (#1432) |
| Whether the Direct channel's loss of engaged sessions is automated | a Direct cohort split by country/device/engagement file (#1364) |
| Whether `/matching`'s fall from 4.3 to 11.2 began at #508's deploy (11-03) or before it | `fetch_gsc.py --page-daily` committed by `agent-measure` (#953, #1076) |
| Whether the GA4/server kundli ratio is within ±10% | a GA4 events window that begins on or after `kundli-submissions.json` `window.from`, covering only `non_probe_dates` (#1272) |
| Whether visitors or only probes see HTTP 400 on `/reading` | a per-route HTTP status count for non-probe requests in the same export that carries `http_5xx` |
| Why `peak_day_tokens` (5,915) and `peak_day_measured_tokens` (34,941) differ | the field definitions in `llm-usage.json`'s writer; I did not read the script |
| Whether #835/#685/#426's CTR edits worked | a clean window after Google re-crawls the pages: 2026-12-03 (#426), 12-04 (#685), 12-14 (#835). The index says Google's last crawl predates their last edit on the pages that matter |
| The seasonal share of the +106% impressions | a year-earlier window — not available |

---

## 11. Handback summary

| | |
|---|---|
| Band list | §1: 101 pages, 24,311 impressions, 337 clicks, CTR 1.39% (W) |
| Scores | **#553 HIT (weakly attributable)**, **#1506 MET (4 of 7 days)**; misses stated in §2: #311 MISS, #329 unscoreable, #276 not attributable, **#508 already contradicted on position** |
| Growth | sessions 489 → **909**, users 377 → **761**, GSC clicks 182 → **480** (W vs P); Organic Search is 82% of the added sessions; **Direct added 97 sessions and lost 19 engaged ones** |
| Not growth | four `watch` days each carry an automated block (US desktop, China mobile, Singapore desktop) on top of an ordinary base |
| Decay / outliers | `/matching` 4.3 → 11.2 (confounded); debilitated-sun 0.56% on 2,517 impr; gochar-2026 0.73% at pos 4.6 on 4,129 impr |
| Timers | 19 lines in `/tmp/analyst-timers.txt` |
| Issues filed | none |
