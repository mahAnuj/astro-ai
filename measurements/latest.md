# Analyst report — 2026-12-08

Every number below was read this run from the `/tmp` exports (plus `gh`, `git`, `festival_registry.py` and the repo's `measurements/*.md`). "Not determined" means the files do not say; it does not mean zero.

**Windows used throughout**

| Label | Dates | Used for |
|---|---|---|
| **W** | 2026-11-08 → 2026-12-05 (28 days, last 3 excluded) | GSC, GA4, events, anomalies, Discover |
| **P** | 2026-10-11 → 2026-11-07 (28 days) | previous window, GSC page trend and GA4 trend |
| **L7** | 2026-12-02 → 2026-12-08 (7 days) | `llm-usage.json` |
| **K** | 2026-11-11 → 2026-12-08 (today partial) | `kundli-submissions.json` |

## 0. Coverage — read before any figure

| Export | Dimension | Window | Coverage | Truncated | Note |
|---|---|---|---|---|---|
| `gsc-all.json` / `gsc-band.json` / `gsc-trend-page.json` | page | W (P for trend) | **100%** of 38,120 impressions (rows sum to 38,245) | no | `--band` printed 90 rows = **69%** of impressions (26,362), `emitted_coverage_pct` |
| `gsc-trend-query.json` | query | W vs P | **15%** of 38,120 impressions | n/a | PARTIAL view. Google withholds anonymised queries, so nothing about the whole band can be concluded from it |
| `gsc-daily.json` | date | W | 100% | no | |
| `ga4.json` | landing × channel | W | **100%** of 995 sessions | no | 178 rows, 121 distinct landings (query strings not folded in the file); I folded `?…` and trailing slashes before ranking |
| `ga4-daily.json` | date | W | 28 of 28 days with traffic | – | daily sessions sum to 998 vs 995 in `ga4.json` (3-session gap; 0.3%, not filed) |
| `ga4-trend.json` | totals and channel | W vs P | totals 995 vs 603 sessions | – | `activeUsers` per channel cannot be summed |
| `ga4-events.json` | eventName | W | 22 event names, 5,483 events | no | `cta_click` exists only from 2026-11-03 |
| `ga4-anomalies.json` | spike days | W | 28 days checked, 1 spike + 4 watch | – | |
| `gsc-discover.json` | Discover | W | – | – | **0 clicks, 0 impressions on all 28 days** |
| `index-status.json` | URL Inspection | capture 2026-12-08T07:22Z | 215 of 215 URLs inspected, 0 errors | – | 119 of 124 impression-bearing pages matched |
| `verify-first.json` | busiest pages | W | top 10 by engaged sessions | – | |
| `llm-usage.json` | route | L7 | 144 calls | – | 5xx days recorded: **5 of 7** (see §6, Lever 3) |
| `kundli-submissions.json` | day | K | 14 marked days (11-24 → 12-07), 2 unknown | – | |

## 1. The 6–20 position band against OBJECTIVE.md

OBJECTIVE.md's lever: *"Move the 6–20 position band into the top 5 on the ten highest-impression queries."*

**The objective as worded is not determinable.** The query export sees 15% of impressions (W), so the ten highest-impression queries cannot be named. The largest visible query at position ≤ 5 is "yes" (146 impressions, position 3.7, W), which is not an astrology query. The page view below is complete (100%) and is the proxy I can measure.

### 1a. The band, pages at average position 6–20 (GSC `page`, W, coverage 100%)

| | Pages | Impressions | Clicks | CTR | Share of W impressions |
|---|---|---|---|---|---|
| In the band (6–20) | 90 | 26,362 | 372 | 1.41% | 69% |
| of which 6–10 | 78 | 23,498 | 345 | 1.47% | 62% |
| of which 11–20 | 12 | 2,864 | 27 | 0.94% | 8% |
| Pages at position ≤ 5 (all 15 rows) | 15 | 6,304 | 61 | 0.97% | 17% |

One page carries the ≤ 5 figure: `gochar-2026-planetary-transits` holds **5,423 of the 6,304** impressions. The remaining 14 pages total 881 impressions.

### 1b. The ten highest-impression pages, W vs P (GSC `page`, 100%)

| Page | Impr W | Impr P | Clicks W | Pos W | Pos P | In top 5? |
|---|---|---|---|---|---|---|
| `/learn/gochar-2026-planetary-transits/` | 5,423 | 886 | 31 | **4.3** | 6.1 | **yes** (new vs P) |
| `/learn/jupiter-in-10th-house-career/` | 3,114 | 1,429 | 43 | 6.7 | 6.9 | no |
| `/learn/7th-lord-placement-marriage-guide/` | 3,037 | 1,138 | 41 | 6.9 | 7.3 | no |
| `/learn/debilitated-sun-career/` | 2,220 | 2,359 | 15 | 6.3 | 6.7 | no |
| `/learn/planets-in-7th-house-marriage/` | 2,210 | 703 | 19 | 6.5 | 5.8 | no |
| `/learn/sade-sati/` | 2,100 | 1,907 | 18 | **11.7** | 6.5 | no, **left the band downward** |
| `/learn/rahu-mahadasha-ketu-antardasha/` | 2,041 | 3,475 | 42 | 6.9 | 6.6 | no |
| `/learn/career-during-sade-sati/` | 1,474 | 943 | 33 | 5.5 | 5.5 | no (0.5 off) |
| `/learn/panch-mahapurush-yoga/` | 1,243 | 684 | 15 | 7.8 | 6.7 | no |
| `/learn/rahu-mahadasha-career-problems/` | 1,153 | 958 | 16 | 5.9 | 6.1 | no (0.9 off) |

- **1 of the 10 highest-impression pages is at position ≤ 5 (W).** It is a year-bound page and its gain is partly the calendar (§5).
- The objective has moved on impressions more than on position: 7 of the 10 improved or held within 0.5 position; 3 got worse (`sade-sati` 6.5 → 11.7, `panch-mahapurush-yoga` 6.7 → 7.8, `planets-in-7th-house-marriage` 5.8 → 6.5).
- **Closest to the top 5:** `career-during-sade-sati` (5.5) and `rahu-mahadasha-career-problems` (5.9). These are the two cheapest to move.

### 1c. Band ranked by `band_opportunity` (top 15 of 90; `gsc-band.json`, W)

| # | Page | Impr | Clicks | CTR | Pos | Opportunity | Tracked by |
|---|---|---|---|---|---|---|---|
| 1 | `/learn/jupiter-in-10th-house-career/` | 3,114 | 43 | 1.38% | 6.7 | 143.8 | #1073 pending |
| 2 | `/learn/7th-lord-placement-marriage-guide/` | 3,037 | 41 | 1.35% | 6.9 | 141.2 | #1635 open (planets-in-7th); #1634 / #1643 shipped (7th-lord and planets-in-7th leads) |
| 3 | `/learn/debilitated-sun-career/` | 2,220 | 15 | 0.68% | 6.3 | 118.2 | #835 pending |
| 4 | `/learn/planets-in-7th-house-marriage/` | 2,210 | 19 | 0.86% | 6.5 | 113.6 | #1635 open |
| 5 | `/learn/sade-sati/` | 2,100 | 18 | 0.86% | 11.7 | 108.0 | #1748 open (filed 2026-12-08) |
| 6 | `/learn/rahu-mahadasha-ketu-antardasha/` | 2,041 | 42 | 2.06% | 6.9 | 80.5 | #1075 pending |
| 7 | `/learn/panch-mahapurush-yoga/` | 1,243 | 15 | 1.21% | 7.8 | 59.6 | #553 scored |
| 8 | `/learn/saturn-in-10th-house-career/` | 965 | 17 | 1.76% | 6.8 | 40.9 | none found |
| 9 | `/learn/mangal-mars-in-vedic-astrology/` | 716 | 5 | 0.70% | 7.8 | 38.0 | none found |
| 10 | `/learn/rahu-in-vedic-astrology/` | 636 | 1 | 0.16% | 8.2 | 37.2 | none found |
| 11 | `/learn/manglik-dosh/` | 580 | 6 | 1.03% | 8.0 | 28.8 | none found |
| 12 | `/learn/mercury-remedies/` | 636 | 10 | 1.57% | 6.0 | 28.2 | none found |
| 13 | `/learn/sun-mahadasha/` | 696 | 14 | 2.01% | 6.5 | 27.8 | none found |
| 14 | `/learn/shukra-venus-in-vedic-astrology/` | 465 | 2 | 0.43% | 6.2 | 25.9 | none found |
| 15 | `/muhurat/griha-pravesh` | 1,044 | 37 | 3.54% | 6.8 | 25.6 | #1325/#1322/#1336 pending |

"None found" means I searched for the slug among open issues, not that no issue exists. PR #1647 (issue #1637) rewrote the Mangal, Shukra and Rahu titles and descriptions, and none of the three has CTR above the band's 1.41%: Mangal 0.70%, Shukra 0.43%, Rahu 0.16% in W.

## 2. CTR outliers (W, GSC `page`, 100%)

Benchmark is the band's own weighted CTR, **1.41%** (372 / 26,362), not a table from a blog. Rule: position ≤ 8.1 and ≥ 300 impressions. "Click gap" = impressions × 1.41% − actual clicks.

| Page | Impr | Clicks | CTR | Pos | Click gap |
|---|---|---|---|---|---|
| `/learn/gochar-2026-planetary-transits/` | 5,423 | 31 | **0.57%** | 4.3 | **45.5** |
| `/learn/debilitated-sun-career/` | 2,220 | 15 | 0.68% | 6.3 | 16.3 |
| `/learn/planets-in-7th-house-marriage/` | 2,210 | 19 | 0.86% | 6.5 | 12.2 |
| `/learn/mangal-mars-in-vedic-astrology/` | 716 | 5 | 0.70% | 7.8 | 5.1 |
| `/learn/shukra-venus-in-vedic-astrology/` | 465 | 2 | 0.43% | 6.2 | 4.6 |
| `/learn/guru-jupiter-in-vedic-astrology/` | 302 | 0 | 0.00% | 7.3 | 4.3 |
| `/learn/panch-mahapurush-yoga/` | 1,243 | 15 | 1.21% | 7.8 | 2.5 |

- `gochar-2026` is the largest absolute gap (45.5 clicks) and sits in the top 5. Title/meta problem if the position holds: **#1600 open**.
- `guru-jupiter-in-vedic-astrology` is the only band page with ≥ 200 impressions and zero clicks.
- I do not propose the edits. CTR is a title/meta question, not a content one.

## 3. Decay (GSC `page`, W vs P, 100%)

| Page | Impr P → W | Clicks P → W | Pos P → W | Reading | Tracker |
|---|---|---|---|---|---|
| `/learn/sade-sati/` | 1,907 → 2,100 | 12 → 18 | 6.5 → **11.7** | impressions up, position down 5.2 | **#1748** (filed today), #426 MISS on its guard |
| `/learn/rahu-mahadasha-ketu-antardasha/` | 3,475 → **2,041** | 47 → 42 | 6.6 → 6.9 | **−41% impressions at flat position**; clicks −11%. The top page by clicks. Head query "rahu mahadasha ketu antardasha" 361 → 200 impressions, position 8.0 → 6.1 (partial query view). **Cause not determined** | none for the decay; #1075's guard watches it |
| `/learn/vimshottari-dasha-explained/` | 249 → 456 | 1 → 4 | 7.0 → 11.1 | position down 4.1 | none found |
| `/numerology` | 82 → 278 | 3 → 10 | 5.4 → 7.9 | impressions up 3.3×, position down | none found |
| `/matching` | 253 → 112 | 2 → 3 | **5.0 → 11.6** | impressions −56%, position down 6.6 | **#1076** open; #508 INCONCLUSIVE |
| `/hi/rashifal` | 10 → 120 | 0 → 1 | 11.9 → 45.2 | tiny volume | none |

**Pages that fell out entirely** (impressions P → W): `/learn/pushya-nakshatra/` 173 → 0, `/learn/jupiter-remedies/` 56 → 0, `/learn/santan-prapti-children-in-kundli/` 31 → 0. All three read `Crawled - currently not indexed` in the 2026-12-08 capture. Tracked by **#1690** (scored once, pending).

**Site-level:** `gsc-daily.json` shows average position **8.8, 8.3, 9.4 on 2026-11-28, 11-29, 11-30** against 6.0–7.6 on the other 25 days. Those are the three highest-impression days of the first 25 (1,475–1,745). It fits low-ranked pages entering, but the cause is **not determined**. 36 clicks on **2026-11-23** (every other day of W: 8–29, CTR 2.86% that day) has no breakdown: GA4 active users that day were 38, under the watch bar (median 30 + 10 = 40). A per-day page export (**#953**) settles both.

## 4. Scores — issues closed in the last 45 days with a `thesis:` and a `metric:`

**Rule applied.** A window is clean when its start (today − 31 = 2026-11-07) is on or after the deploy date. Only ships merged on or before 2026-11-07 can be scored from W. Everything after that is pending.

**Comments posted this run: none.** Every clean-window issue was already scored once and its verdict has not moved; every pending issue already carries one pending note. I read each issue's earlier analyst comments before deciding.

### 4a. Clean-window issues — all already scored; re-check against this run's W

| Issue | Deploy (PR merge) | Predicted | Actual in this run's W | Verdict | Posted? |
|---|---|---|---|---|---|
| **#426** Saturn/Jupiter dates, `/learn/sade-sati/` guard | #673, 2026-11-02 | position within ±1 of 6.2; impressions not down > 20% | position **11.7**, impressions 2,100 vs 1,907 in P | **MISS on the position guard** (scored 2026-12-03: 11.5). Not attributable to #673: #685 and #680 landed the next day, plus 4 more edits to the page | no, still outside 5.2–7.2 |
| **#685** `/learn/sade-sati/` title names Moon signs | #690, 2026-11-03 | CTR ≥ 1.2% on ≥ 1,200 impr, position within ±1 of 6.4 | CTR **0.86%** (18 / 2,100), position **11.7** | **INCONCLUSIVE by its own rule, and not a pass** (scored 2026-12-04: 0.80%). CTR is up 0.2 points on the 0.63% baseline, below the bar | no |
| **#508** `/matching` title/meta | #696, 2026-11-03 | CTR ≥ 1.0% on ≥ 300 impr, position within ±1.5 of 4.3 | 112 impressions, 3 clicks (2.68%), position **11.6** | **INCONCLUSIVE** (scored 2026-12-04). Impressions below the floor, position outside the band. 3 clicks is not evidence | no |
| **#570** `cta_click` events | #688, 2026-11-03 | ≥ 1 event row per tool-linked article, was 0 | 32 `cta_click` events in W, in 19 `from_path` / `to_path` rows across 13 distinct `/learn/` pages; no `(not set)` row in this run's export | **HIT on presence** (scored 2026-12-04). Click denominator unmeasurable | no |
| **#553** `/learn/panch-mahapurush-yoga/` links `/kundli` | #615, 2026-10-31 | pages/session ≥ 1.30 on ≥ 10 organic sessions, was 1.00 on 4 | **1.94 on 16** organic sessions (7 engaged); Direct on the same landing 12 sessions, 1 engaged | **HIT on the number, weakly attributable** (scored 2026-12-01: 1.79 on 19). 1 tracked `cta_click` to `/kundli` in the earlier read. The baseline was 4 sessions | no |
| **#518** learn → tool routes | last slice #754, 2026-11-06 | `/learn/*` pages/session ≥ 2.0 | **1.60 all channels (712 sessions), 1.86 organic (484)** | **MISS on pages/session** (scored 2026-12-07: 1.63 / 1.89). Primary click metric not determinable (no landing × event export, #1534) | no |

**Misses, plainly:** #426 (position guard breached), #518 (pages/session below target), and #685/#508 (no pass; both pages lost ground after the edit, and the edits cannot be credited or blamed). Four ships of six did not hit their traffic bar. #570 and #553 hit theirs, and #553's hit rests on a small sample and a four-session baseline.

**What these misses share:** two of the four (`sade-sati`, `matching`) are pages that dropped 5–7 positions inside the window after the edit. Both drops are dated only to a window, not a day, because the per-day page export (#953) is not wired. Until it is, no title or lead edit on a band page can be scored against position.

### 4b. Pending — not yet scoreable (first clean window starts after deploy)

One pending note already exists on each issue below. I wrote nothing new on them. Their timer lines are in `/tmp/analyst-timers.txt` (23 lines, key `score-<n>`, idempotent).

| Issue | Deploy | Scoreable from | What it needs | Note on this run's W |
|---|---|---|---|---|
| #528 `/ask` question out of the URL | 2026-11-09 | **2026-12-10** | landings with `q=` → 0 | 0 landings carry `q=` in W; `/ask` landed 10 sessions. Reference only |
| #735 `/admin/*` out of GA4 | 2026-11-11 | **2026-12-12** | sessions landing on `/admin` 14 → 0 | W has 2 sessions on `/admin/ops` (Direct), both on 2026-11-09, before the 11-12 stop. **Reference only**, see §6 Lever 1 |
| #835 debilitated-sun "which sign" queries | 2026-11-13 | **2026-12-14** | ≥ 6 clicks on ≥ 300 impressions, position within ±1.5 of 7 | partial query view: "sun debilitated in which sign" 193 impr at 6.5, "sun is debilitated in which sign" 83 at 4.7; **1 + 0 clicks** in W. Reference only |
| #1066, #1093 `city=` / `email=` out of GA4 | 2026-11-15 | **2026-12-16** | page-location export | `fetch_ga4.py --page-locations` not wired (#1448); no `city=` or `email=` landing in `ga4.json` (landings only, so it cannot show page locations beyond the landing) |
| #1075, #1073, #1074 | 2026-11-16 | **2026-12-17** | per-metric | see below |
| #1072, #1071 (guard), #1068 | 2026-11-17 | **2026-12-18** | per-metric | see below |
| #1229, #1226 | 2026-11-18 | **2026-12-19** | events listed in `ga4-events.json` | W has `tool_submitted` 149, `share` 7, `language_switched` 2; **no `login` row**, `subscribe_completed` 0 (journey list). Per-tool split not in the file |
| #1322, #1325, #1336 | 2026-11-21 | **2026-12-22** | bounce, position, CTR on `/muhurat/griha-pravesh` | reference: 45 organic sessions, bounce **11.1%**, 2.22 pages/session; GSC 1,044 impr, CTR 3.54%, position 6.8. Target in #1325 is position ≤ 5.0 and CTR ≥ 5.9%, so **not met so far** (reference only, window not clean) |
| #1411, #1416 `tool_error` | 2026-11-23 | **2026-12-24** | `tool_error` countable | **1** `tool_error` event in W, no tool attribution in the file (`dimensions: eventName`) |
| #1070 funnels | last slice 2026-11-24 | **2026-12-25** | `ga4-journeys.json` | the file is not in `/tmp` this run; `journey_events` in `ga4-events.json` is the only part I can read |
| #1606 gochar-2027 crawled | 2026-11-29 | **2026-12-30** | `lastCrawlTime` non-null and indexed | 2026-12-08 capture: `Discovered - currently not indexed`, `lastCrawlTime` null |
| #1639 Makar Sankranti 2027 | 2026-12-01 | **2027-01-31** | ≥ 150 impr, ≥ 5 clicks in 2027-01-01 → 01-28 | capture: `Discovered - currently not indexed`, 0 impressions |
| #1690 four stalled `/learn` pages | 2026-12-04 | **2027-01-31** (index half on 2026-12-18) | indexed + ≥ 150 impr | all four still `Crawled - currently not indexed` |
| #1571 request-indexing order | 2026-11-28 | **2027-02-28** | gochar-2027 ≥ 300 impr at ≤ 10 | 0 impressions |

For #1071 only the guard timer (2026-12-18) is written, because the key format allows one date per issue. Its main metric (gochar-2027, 2027-02-28) shares #1571's window and is not separately timed.

**Not scored on traffic, by design:** #1217, #1115, #1277, #1641, #782, #1205 (all MET or delivered, posted earlier); #1178, #843 (not scoreable from GA4/GSC); #1400 (delivered). I did not re-post any.

**Not mine to score** (deterministic or structural metrics, no traffic claim): #1559, #1554, #1553, #1542, #1492, #1324, #978, #959, #924, #921, #896, #885, #856, #838. For **#1408**, whose metric is *"totals.non_probe covers the same days as the GA4 comparison window … or analyst note"*: `kundli-submissions.json` now carries `totals.non_probe_dates` and `semantics`, so the structural half looks present. I did not post it, because #1408 is closed and QA owns that check.

### 4c. Unscoreable at this traffic

None this run. The nearest to a floor are #1074 (dated `/panchang/YYYY-MM-DD` needs ≥ 150 impressions; its earlier note already says "floor at risk") and #1072 (partial query view). Both are timed for 2026-12-17/18.

## 5. Confounds, named before any delta

| Confound | Reading | Effect on the numbers above |
|---|---|---|
| **Concurrent ships** | `git log origin/main --since=2026-11-08 --until=2026-12-06`: **580 commits** in W. A sample of `/learn` edits in W: `#1637`/`#1647` Mangal/Shukra/Rahu titles, `#1634`/`#1643` 7th-lord and planets-in-7th leads, `#1600`/`#1602` gochar-2026 title, `#1693` four-page inbound links, `#1716` in-body `/muhurat` and `/dasha` links, `#1511`/`#1523`/`#1526` copy removals, `#1645` Makar Sankranti page. Many touch the same pages | **No page's movement can be attributed to one edit.** I attribute none of §1–§3 to a specific ship |
| **Seasonality** | `festival_registry.py` places no festival inside W that the band pages are about. `gochar-2026` is year-bound: **+4,537 of the +16,647 page-row impression gain (27%)**. No year-earlier window exists, so the seasonal share of the remaining 73% is **not determined** | The headline rise is partly the calendar for one page. I do not call the rest structural |
| **Index lag** | 148 of 215 URLs changed after Google's last crawl. `/muhurat/griha-pravesh` last crawled **2026-11-08**, changed 2026-12-05. `sade-sati` last crawled 2026-11-20, changed 2026-11-26. `7th-lord-placement-marriage-guide` crawled 2026-11-23, changed 2026-12-01 | A title or lead edit that Google has not re-fetched cannot have moved CTR yet. Several scored windows hold fewer post-crawl days than they look |
| **Was the page reachable?** | `verify-production.yml`: the last 14 runs (2026-12-04 19:37 → 2026-12-07 19:39) all `success`. `llm-usage.json` L7: 0 5xx on the 5 days recorded, 0 LLM fallbacks. I did not probe individual pages | No outage is visible in the data I read. A 2-day gap in 5xx recording is open (§6, Lever 3) |
| **Sample size** | Most per-page figures are 1–40 clicks. `/matching` is 3 clicks. `panch-mahapurush-yoga` is 16 organic sessions | One click moves a CTR by 0.9 points on `/matching`. I did not call any CTR change on < 100 impressions |
| **Automated traffic** | see §6, Lever 1: 3 of 5 anomaly days carry zero-engagement desktop sessions from Singapore, China or the US. Direct is 335 sessions at 11.3% engaged | GA4 sessions (+65%) overstate human growth. Organic engaged sessions are the cleaner figure |

## 6. The owner's levers

### Lever 1 — Growth

**Site level, W vs P** (`ga4-trend.json`, `gsc-trend-page.json`, `gsc-daily.json`)

| Measure | W | P | Change |
|---|---|---|---|
| GA4 sessions | **995** | 603 | **+65.0%** |
| GA4 active users | 826 | 487 | +69.6% |
| GA4 new users | 822 | 478 | +72.0% |
| GA4 engaged sessions | 404 | 264 | +53.0% |
| GA4 engaged rate (engaged / sessions) | 40.6% | 43.8% | −3.2 points |
| GA4 engagement seconds per session | 104 | 99 | +5% |
| GSC impressions (sum of page rows) | **38,245** | 21,598 | **+77%** |
| GSC clicks (sum of page rows) | **531** | 254 | **+109%** |
| Returning users, user-days share | **10.1%** (92 of 912 user-days) | 14.5% (81 of 560) | **−4.4 points** (both windows `status: ok`, ≥ 50 user-days) |
| `ga4-daily.json` returning share, W | 10.5% (92 user-days) | – | different denominator from the trend file; I quote both as read |
| Discover (GSC) | 0 clicks / 0 impressions | – | no Discover traffic on any day |
| `admin_sessions` per day | **0 on every day from 2026-11-12**; 2 on 2026-11-09 only | – | **no internal-traffic leak after the #735 stop; nothing to file** |

Weekly shape in W: GA4 sessions 255 / 185 / 268 / 290; GSC clicks 150 / 75 / 154 / 152; GSC impressions 9,115 / 6,620 / 10,452 / 11,933. The week of 2026-11-15 → 11-21 was the trough on both, then recovery.

**By channel** (`ga4-trend.json`, W vs P)

| Channel | Sessions W | Sessions P | Change | Engaged W | Engaged P | Engaged rate W |
|---|---|---|---|---|---|---|
| Organic Search | **655** | 325 | **+101.5%** | 365 | 179 | **55.7%** |
| Direct | 335 | 261 | +28.4% | **38** | 76 | **11.3%** (was 29.1%) |
| AI Assistant | 5 | 12 | −58.3% | 1 | 8 | 20% |
| Unassigned | 0 | 5 | gone | – | – | – |

- **Organic Search doubled and held its engaged rate** (55.7% vs 55.1% in P). That is the growth.
- **Direct added 74 sessions and lost 38 engaged ones.** It is not growth. 223 of its 335 sessions land on `/learn/*` (`ga4.json`, W). Whether they are real is **not determined**; **#1364** open.
- AI Assistant is 5 sessions: too small to read.

**Which pages drive the change** (GSC `page` impressions, W vs P)

| Page group | Impr W | Impr P | Clicks W | Clicks P |
|---|---|---|---|---|
| `/learn/*` | **35,218** | 20,127 | 447 | 219 |
| `/muhurat/*` | 1,251 | 288 | **48** | 13 |
| `/panchang/*` | 387 | 85 | 4 | 1 |
| `/numerology` | 278 | 83 | 10 | 4 |
| `/` | 249 | 163 | 14 | 9 |
| `/rashifal*` | 165 | 185 | 1 | 0 |
| `/matching` | 112 | 253 | 3 | 2 |

Top gainers by impression delta: `gochar-2026` +4,537, `7th-lord-placement` +1,899, `jupiter-in-10th` +1,685, `planets-in-7th` +1,507, `/muhurat/griha-pravesh` +897 (clicks 10 → 37), `saturn-in-10th` +784. Top loser: `rahu-mahadasha-ketu-antardasha` −1,434.

**Seasonal vs structural: not determined** (no year-earlier window; 580 commits). What the data does show: growth is Organic Search; it sits on article pages already at positions 5–8; it is concentrated in about six pages.

**Every anomaly day, with its source** (`ga4-anomalies.json`; GSC clicks from `gsc-daily.json`; Discover from `gsc-discover.json`, 0 on every date)

| Date | Active users | Tier | Source, landing, browser, engagement (as the file reads) | GSC clicks / impr | Reading |
|---|---|---|---|---|---|
| 2026-11-10 | 40 | watch | `(direct)` → `/matching` (5), `/numerology` (4), bing organic → `/numerology` (4, 0% engaged). **21 of 35 sessions zero-engagement**, mostly desktop, United States | 14 / 1,256 | **automated-looking**; not growth |
| 2026-11-15 | 51 | watch | google organic → `rahu-mahadasha-ketu-antardasha` (6 sessions, **83% engaged, 242 s**), plus `(direct)` → `/panchang/2026-12-02` (5), `/kundli` (3), `/festivals` (2), all 0% engaged | 14 / 1,110 | **real organic readers plus automated direct**. Discover 0, so the Discover reading does not apply. Cause of the organic share not determined |
| 2026-11-28 | 48 | watch | `(direct)` → `/matching` (2); **20 of 41 sessions zero-engagement**, Chrome desktop Singapore 17 | 16 / 1,475 | **mixed, ~49% automated-looking**. Same day the site-level GSC position fell to 8.8 |
| 2026-12-02 | 43 | watch | google organic → `7th-lord-placement` (4 sessions, 6 s), `jupiter-in-10th` (4); **16 of 41 zero-engagement** (Singapore desktop 6, China 3, India Safari 4) | 29 / 1,717 | **mixed, ~39% automated-looking** |
| **2026-12-05** | **62** | **spike** (threshold 60) | google organic → `jupiter-in-10th` (5, 60% engaged, 128 s), `/panchang` (5, 20% engaged), `rahu-mahadasha-ketu-antardasha` (4); **15 of 45 zero-engagement** (Singapore desktop 8, Indonesia 3, Vietnam 2); the rest mostly India Chrome mobile | **29 / 1,918** (the highest-impression day of W) | **mixed: ~33% automated-looking, the rest real readers.** Search impressions and clicks rose the same day (flat clicks would have meant Discover; here they did not), so the organic part is real |

**Automated traffic is not growth.** I do not count the zero-engagement share of these days in any growth statement.

### Lever 2 — Where time is spent (`verify-first.json`, `ga4.json`, W)

| Page (GA4 landing, folded) | Sessions | Engaged | Engaged rate | Avg engagement (s per session) | GSC impr, pos |
|---|---|---|---|---|---|
| `/muhurat/griha-pravesh` | 46 | **40** | **87%** | 95 | 1,044, 6.8 |
| `/` | 60 | 32 | 53% | **230** | 249, 5.8 |
| `/learn/rahu-mahadasha-ketu-antardasha` | 54 | 29 | 54% | 128 | 2,042, 6.9 |
| `/learn/jupiter-in-10th-house-career` | 54 | 24 | 44% | 61 | 3,114, 6.7 |
| `/learn/7th-lord-placement-marriage-guide` | 56 | 21 | 38% | 52 | 3,037, 6.9 |
| `/learn/10th-lord-in-6th-house-career` | 35 | 20 | 57% | 141 | 754, 7.1 |
| `/learn/career-during-sade-sati` | 35 | 17 | 49% | **225** | 1,474, 5.5 |
| `/learn/gochar-2026-planetary-transits` | 45 | 15 | **33%** | **33** | **5,423, 4.3** |
| `/learn/debilitated-sun-career` | 22 | 13 | 59% | 103 | 2,220, 6.3 |
| `/learn/sade-sati` | 26 | 13 | 50% | 196 | 2,100, 11.7 |

- **The #1 page by impressions (`gochar-2026`, 5,423) holds readers worst:** 33% engaged, 33 s. It ranks 4.3 and converts neither to clicks (0.57%) nor to time. Tracked: #1600.
- `/muhurat/griha-pravesh` is the best page on the site on engagement (87%) and CTR (3.54%) and has the smallest pool (46 sessions).
- `/` carries the longest average engagement (230 s) and **4.85 pages/session** (60 sessions, sessions-weighted across its channel rows, `ga4.json`, W; the organic rows are 16 sessions at 8.88).
- **Tool funnels visible in events** (`ga4-events.json`, W; event counts, not sessions):

| Event | Count | Note |
|---|---|---|
| `session_start` | 1,000 | |
| `page_view` | 1,831 | |
| `form_start` | 45 | |
| `tool_submitted` | 149 | per-tool split not in the file |
| `kundli_generated` | **50** | 5.0% of sessions as an event count; **not a session rate** |
| `ask_answered` | 113 | |
| `muhurat_searched` | 26 | since 2026-11-18 (partial history) |
| `matching_completed` | 7 | since 2026-11-18 (partial) |
| `numerology_completed` | 5 | since 2026-11-18 (partial) |
| `dosha_check_completed` | 4 | since 2026-11-18 (partial) |
| `dasha_deep_dive_viewed` | 3 | |
| `cta_click` | 32 | 19 from/to rows, 13 distinct `/learn/` `from_path`s; **0 rows `(not set)` in this run** (the 8 of 32 reported on 2026-12-04 is not in this export) |
| `share` | 7 | |
| `subscribe_completed` | **0** | |
| `tool_error` | 1 | no tool attribution in this export |

**Server-side fresh kundlis** (`kundli-submissions.json`, K, UTC days, marked days 11-24 → 12-07 only): `non_probe` 35 across the 14 marked days; `probe` 0. By day: 1, 2, 1, 3, 3, 0, 2, 2, 1, 1, **11**, 1, 4, 3. **2026-12-04 has 11**, against 0–4 on every other marked day. That is also `llm-usage.json`'s `peak_day_measured` (2026-12-04). I name the coincidence and do not claim a cause.

### Lever 3 — Errors (`llm-usage.json` L7, `gh run list`, open issues)

| Route (L7: 2026-12-02 → 12-08) | Calls | Cache hits | Hit rate | Input tokens | Output tokens | Tokens per measured call |
|---|---|---|---|---|---|---|
| `natal` | 71 | 50 | 70% | 140,271 | 25,455 | 6,679 (21 measured calls) |
| `ask` | 35 | 0 | 0% | 70,190 | 8,767 | 2,005 |
| `rashifal` | 28 | 26 | 92% | 122,510 | 11,394 | 4,375 |
| `yearly` | 4 | 2 | 50% | 5,944 | 1,874 | 2,972 |
| `dasha_deep_dive` | 2 | 0 | 0% | 3,017 | 3,128 | 1,508 |
| `monthly` | 2 | 0 | 0% | 4,186 | 1,398 | 2,093 |
| `today` | 2 | 0 | 0% | 3,859 | 760 | 1,929 |
| **Total** | **144** | 78 | **54%** | 349,977 | 57,890 | – |

- **Errors and fallbacks: 0 LLM fallbacks (L7), 0 HTTP 5xx on the 5 days recorded.** No route has an error to track.
- **Gap:** `http_5xx_days_recorded` is **5 of 7** in L7 (the file does not say which two days). The 2026-12-06 report had 7 of 7. "0 5xx" therefore covers 5 days, not 7. No issue filed: it was not missing in the last three reports.
- `verify-production.yml`: the 14 latest runs (2026-12-04 → 12-07), all `success`; the last is the scheduled run on 2026-12-07 19:39.
- **Token budget.** Peak day: `peak_day_measured_tokens` **137,884** on 2026-12-04, against the roughly 200,000 TPD ceiling for the daily path in CLAUDE.md, i.e. 69%. The same file gives `peak_day_tokens` **23,872** on the same date. I cannot reconcile the two from this file. The file does not split tokens by model, so I **cannot say how close any one model's 8,000 TPM or TPD bucket got**. Measured calls are 21 of 71 on `natal`, so its 6,679 tokens/call is a partial figure.
- `ask` has a 0% cache hit rate (35 of 35 calls spent tokens), as designed for a personal path. It is 24% of calls and 20% of input tokens.
- `tool_error`: 1 event in W (`ga4-events.json`), unattributed (#1416/#1411 pending).

### Lever 4 — Search demand (`gsc-all.json` page view 100%; `gsc-trend-query.json` query view **15% coverage**, W vs P)

**Queries with no page: not determinable.** No query → page map exists (#1432 / #1437 open). I name an existing page where the topic is plain and propose no new page.

| Theme (W, partial query view) | Visible impressions | Clicks | Position | Existing page that ranks for it |
|---|---|---|---|---|
| "jupiter in 10th house" and variants ("guru in 10th house" 106, "jupiter 10th house" 55, "jupiter in the 10th house" 27 at 8.6) | 247 (+169 on P's 78), + 106 + 55 + … | 1 on the head | 8.5 / 8.3 / 9.5 | `/learn/jupiter-in-10th-house-career/` (3,114 impr, 6.7). #1073 pending |
| "rahu mahadasha ketu antardasha" (+ "effects", "and") | 200 (was 361), 51, 33 | 7 on the head | 6.1 / 7.8 | `/learn/rahu-mahadasha-ketu-antardasha/` (CTR 2.06%) |
| "sun debilitated in which sign" and variants | 193, 83, 61 ("degree"), 34, 30, 28 | 1 on the head | 6.5 / 4.7 / 6.4 / 9.1 | `/learn/debilitated-sun-career/` (CTR 0.68%). #835 pending |
| "which mahadasha is best for career" | 71 (was 26) | 0 | 8.3 | `/learn/vimshottari-dasha-explained/` (position 11.1). #1072 pending |
| "7th lord in 12th house …" (love or arranged 38, spouse meeting 30, profession 27, saturn 35) | 130 combined, up from ~8 in P | 1 | 5.5–9.4 | `/learn/7th-lord-placement-marriage-guide/` |
| "sun mahadasha" | 47 (was 3) | 0 | 10.3 | `/learn/sun-mahadasha/` (6.5; position 10.3 here is the query's, not the page's) |
| **"sade sati comes after how many years", "after how many years sade sati comes", "next sade sati", "astrology sade sati"** | 29, 28, 26, 28 | **0** | **21.0, 26.4, 59.4, 66.0** | `/learn/sade-sati/` and `/learn/career-during-sade-sati/` exist; the page is at 11.7. #1748 |
| "rashifal" | 35 (was 0) | 0 | 43.4 | `/rashifal` exists (117 impr, position 7.1); `/hi/rashifal` is at 45.2. I cannot tell which page served the query |
| "bhagya chart" | 42 (was 20) | 3 | 5.3 | brand-like; `/` 14 clicks at 5.8 |
| "yes" | 146 (was 43) | 0 | 3.7 | **not an astrology query; I cannot name a page that serves it** |

Pages at positions 5–20 with low CTR are in §2.

### Lever 5 — Content opportunities

Dates read from `festival_registry.py` (`upcoming(date(2026,12,8))`). The registry names its source in `SOURCE_NAME`/`SOURCE_URL_BY_YEAR`; **I did not re-verify these dates against an almanac this run**, and none of them is asserted by me as correct. Regional reckoning applies to each.

| Date | Festival | Days from 2026-12-08 | Existing page | Demand visible |
|---|---|---|---|---|
| 2026-12-14 | Vivah Panchami | 6 | no `templates/learn/` file by that slug; `/festivals` hub only (234 impr, position 33.2) | **no matching query in the 15% export: a gap, not evidence of no demand** |
| 2026-12-20 | Gita Jayanti / Mokshada Ekadashi | 12 | none by slug | same |
| 2026-12-23 | Dattatreya Jayanti | 15 | none by slug | same |
| 2027-01-15 | Makar Sankranti and Pongal (one date in the registry) | 38 | `/learn/makar-sankranti-2027/` (created 2026-12-01, #1645) | none yet; **`Discovered - currently not indexed`** |
| 2027-02-11 | Vasant Panchami | 65 (outside 8 weeks) | none by slug | – |

**Annual pages whose year is ending or starting**

| Page | W | Index status (2026-12-08) |
|---|---|---|
| `/learn/gochar-2026-planetary-transits/` | **5,423 impr, position 4.3, 31 clicks**; the #1 page by impressions; year-bound and loses relevance after 2026-12-31 | indexed |
| `/learn/gochar-2027-planetary-transits/` | 0 impressions | **`Discovered - currently not indexed`**, never crawled (#1606, #1071, #1571 pending) |
| `/learn/vivah-muhurat-2027/` | 3 impr (47 in P), position 5 | `Crawled - currently not indexed`; changed 2026-12-05, last crawl **2026-10-01** |
| `/learn/griha-pravesh-muhurat-2026-2027/` | 0 impr | `Crawled - currently not indexed`; changed 2026-12-05, last crawl 2026-08-09 |

The 2026 gochar page is the largest page on the site by impressions and its 2027 successor has not been crawled once. That is a time-bound demand gap with 23 days left in the year.

### Lever 6 — Index status (`index-status.json`, capture 2026-12-08T07:22Z)

| | Count |
|---|---|
| URLs inspected | 215 of 215 (0 errors, 0 canonical mismatches, 0 blocked) |
| Indexed | 167 |
| **Not indexed** | **48**: Crawled - currently not indexed **26**, Discovered - currently not indexed **17**, URL is unknown to Google **5** |
| Not indexed by group | `/learn` 27, `/panchang` 17, `/muhurat` 2, `/dasha` 1, `/hi` 1 |
| Changed after Google's last crawl (`stale_in_index`) | **148** |

**Highest-value stale pages** (impressions in W; last crawl → last change). The file notes that commit staleness understates `/rashifal*` and `/panchang*`.

| Page | Impr | Last crawl | Changed |
|---|---|---|---|
| `7th-lord-placement-marriage-guide` | 3,037 | 2026-11-23 | 2026-12-01 |
| `planets-in-7th-house-marriage` | 2,210 | 2026-11-25 | 2026-12-01 |
| `sade-sati` | 2,100 | 2026-11-20 | 2026-11-26 |
| `career-during-sade-sati` | 1,474 | 2026-11-23 | 2026-11-27 |
| **`/muhurat/griha-pravesh`** | 1,044 | **2026-11-08** | 2026-12-05 |
| `saturn-in-10th-house-career` | 965 | 2026-11-04 | 2026-11-27 |
| `mangal-mars-in-vedic-astrology` | 716 | 2026-11-10 | 2026-11-25 |
| `sun-mahadasha` | 696 | 2026-11-22 | 2026-12-05 |
| `chronic-health-issues-kundli` | 669 | 2026-11-20 | 2026-11-27 |

- `/muhurat/griha-pravesh` is the best-engaged page on the site (87%, 3.54% CTR) and Google last saw it a month ago; a re-crawl is the cheapest lever on a page that converts. It is **not** among the ten `request_indexing` entries (the file's top 10 are dominated by pages with 0–3 impressions, plus the two highest-value stale pages `7th-lord` and `planets-in-7th`).
- `/muhurat` reads `URL is unknown to Google` and `/dasha` reads `Discovered - currently not indexed`. Both are tool landing pages. **#1714** open.
- `/matching` is `Submitted and indexed` (last crawl 2026-11-22), so its position fall is **not** an index loss.
- `request_indexing` (10 URLs): `vivah-muhurat-2027`, `gochar-2027`, `griha-pravesh-muhurat-2026-2027`, `makar-sankranti-2027`, `pushya-nakshatra`, `jupiter-remedies`, `santan-prapti`, `chandra-moon`, `7th-lord-placement-marriage-guide`, `planets-in-7th-house-marriage`.

### Lever 7 — Measurement gaps

Compared with my own last three reports: `measurements/2026-12-04.md`, `2026-12-06.md`, `2026-12-07.md`.

| Gap | In all three? | Open issue | Action |
|---|---|---|---|
| The ten highest-impression **queries** cannot be named (15% coverage); no query → page map | yes | **#1432**, **#1437** open | covered |
| No per-day page export: the 11-23 click spike, the 11-28 → 11-30 position drop, and the onset of the `sade-sati` and `matching` falls have no cause | yes | **#953** open | covered |
| No landing × event export, so #518's click metric cannot be measured | yes | **#1534** open | covered |
| Direct channel cannot be split into real and automated | yes | **#1364** open | covered |
| GA4 vs server-side kundli ratio: GA4's W never fits `non_probe_dates` | yes | #1068 note; the server-side count itself is **#1272, still open** though `kundli-submissions.json` now exists | no promise of a date |
| GA4 daily vs `ga4.json` session count (998 vs 995) | yes (0.3–0.5% every run) | none | **not filed**: probably sessions spanning midnight (unconfirmed); changes no conclusion |
| 5xx per route | **no longer in all three**: 7 of 7 days on 12-06, **5 of 7 now** | – | not filed: it is intermittent and not repeated in three |
| `login` and `subscribe_completed` absent in W | 12-07 and now | #1229 pending (window closes 2026-12-19) | noted; no issue |
| `/tmp/measure/ga4-journeys.json` absent this run | not in the earlier reports | #1534 | noted |

**No new issue filed.** Every gap that repeats already has an open issue. The `rahu-mahadasha-ketu-antardasha` decay (−41% impressions at flat position) is the only unexplained finding without its own tracker. I did not file it: its cause is not determinable from these files, #1075's guard (position ≤ 7.6, CTR ≥ 1.4%) is the live check on it and currently holds in W (head query 6.1, page CTR 2.06%), and #1432 / #1437 / #953 are what would settle it. If it is still falling at the next scoring of #1075 (2026-12-17), a decay issue becomes justified.

## 7. Funnel — landing → form → result → second page

| Step | Figure (W) | Read |
|---|---|---|
| Sessions | 995 | |
| `/learn/*` landings | 712 sessions (72%), 1.60 pages/session, 1.86 organic-only | the front door; below #518's 2.0 target |
| `cta_click` from `/learn/*` | 32 events | 9 went to `/kundli` (6) or `/dasha` (3), 0 to `/matching` (`ga4-events.json`, W) |
| `form_start` | 45 | |
| `kundli_generated` | 50 events (GA4); 35 non-probe server-side fresh kundlis over the 14 marked days 11-24 → 12-07 | **ratio not computable**: W starts 11-08, before the first marked day 11-24; the earlier K start (11-11) also precedes it |
| Second page | learn organic 1.86 pages/session; `/` 4.85; `/muhurat/griha-pravesh` 2.22 | |

The largest step loss visible is **learn landing → any tool**: 712 sessions, 32 `cta_click` events in total. That outranks any keyword opportunity in this report, and the step that would measure it is #1534.

## 8. What I could not determine, and the one measurement that settles each

| Not determined | The measurement |
|---|---|
| Whether the band's ten highest-impression queries moved to the top 5 | a query × page export with coverage (#1432 / #1437) |
| Why `/learn/sade-sati/` fell to 11.7 and `/matching` to 11.6, and whether the title edits caused or masked it | a per-day page export (#953), splitting each page at its deploy date and its re-crawl date |
| Why `rahu-mahadasha-ketu-antardasha` lost 41% of impressions at flat position | #953 plus a query-level series for that page |
| #518's primary metric (sessions reaching a tool from a learn landing) | a landing × event export (#1534) |
| What share of Direct (335 sessions, 11.3% engaged) is real | a source or bot-split export (#1364) |
| Whether growth is structural or seasonal | a year-earlier window; none exists |
| Cause of 36 clicks on 2026-11-23 | #953 |
| Why 2026-12-04 has 11 fresh kundlis and the peak token day | the server event log by hour for that date; no export reads it |
| Which two days of L7 have no 5xx record | `llm-usage.json` listing the recorded days |
| Which model's bucket (8,000 TPM / TPD) the 137,884-token peak landed on | `llm-usage.json` split by model |
| Whether any festival date in §5 is correct for its tradition | not mine to assert; `festival_registry.py` names its source |
| Whether an unindexed 2027 page is blocked or just not crawled | a re-capture after the `request_indexing` action on the two Discovered pages |

## 9. What I wrote this run

| Output | Count / location |
|---|---|
| Issue comments posted | **0** (six clean-window issues re-checked, verdicts unchanged; every pending issue already has its note) |
| Issues filed | **0** |
| Timer lines | 23, in `/tmp/analyst-timers.txt` (`target=issue:<n> key=score-<n> due=<date> action=measure:<n>`) |
| This report | `/tmp/report.md` |
