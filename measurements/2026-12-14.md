# Analyst report — 2026-12-14

**Window W = 2026-11-14 → 2026-12-11** (28 days, last 3 days excluded; GSC dates Pacific, GA4 property time zone). **Previous window P = 2026-10-17 → 2026-11-13.** Every number below was read this run from the `/tmp` exports, `gh` and `git`. "Not determined" means the files do not say; it is never zero.

**Coverage:** GSC `--by page` 100% of 41,599 impressions (not truncated); GSC `--by query` / `query-page` **15%** (Google withholds the rest, so no conclusion about the whole band comes from it); GA4 landing × channel 100% of 1,117 sessions; `ga4-cohorts.json` 101%.

**This run:** 1 comment posted (#835 scored: **MISS**), 0 issues filed, `/tmp/analyst-timers.txt` holds 24 lines (one per issue still pending).

---

## 1. The 6–20 band against OBJECTIVE.md

OBJECTIVE: *move the 6–20 band into the top 5 on the ten highest-impression queries.* The ten queries **cannot be named** (query export is 15% of impressions). Proxy: the ten highest-impression **pages** in W, whose position is a page average, not any one query's.

| # | Page (W) | Impr | Clicks | CTR | Pos W | Pos P | In top 5 (≤5.0)? |
|---|---|---|---|---|---|---|---|
| 1 | `/learn/gochar-2026-planetary-transits/` | 5,851 | 26 | 0.44% | 4.0 | 5.5 | **yes** (moved in) |
| 2 | `/learn/7th-lord-placement-marriage-guide/` | 4,103 | 60 | 1.46% | 6.9 | 7.3 | no |
| 3 | `/learn/jupiter-in-10th-house-career/` | 3,648 | 47 | 1.29% | 6.7 | 7.0 | no |
| 4 | `/learn/planets-in-7th-house-marriage/` | 2,332 | 17 | 0.73% | 6.7 | 6.5 | no |
| 5 | `/learn/sade-sati/` | 2,200 | 16 | 0.73% | **11.9** | 6.6 | no (fell out of the band's top) |
| 6 | `/learn/debilitated-sun-career/` | 2,021 | 17 | 0.84% | 6.3 | 6.6 | no |
| 7 | `/learn/career-during-sade-sati/` | 1,616 | 37 | 2.29% | 5.3 | 5.5 | no (0.3 off) |
| 8 | `/learn/rahu-mahadasha-ketu-antardasha/` | 1,548 | 32 | 2.07% | 7.3 | 6.4 | no |
| 9 | `/learn/rahu-mahadasha-career-problems/` | 1,244 | 16 | 1.29% | 5.9 | 5.8 | no |
| 10 | `/learn/panch-mahapurush-yoga/` | 1,189 | 10 | 0.84% | 8.1 | 6.7 | no |

**Result: 1 of 10 in the top 5** (gochar-2026, which is year-bound and calendar-driven, see §3). Two moved toward it and one moved away (sade-sati); the rest are within ±0.5 except rahu-ketu (−0.9) and panch-mahapurush (−1.4).

| Band facts (W, `gsc-band.json`, page mode) | Value |
|---|---|
| Pages at position 6–20 | 88 emitted, 28,489 impressions, 387 clicks (68% of W impressions) |
| Weighted CTR of the band | 1.36% (387 / 28,489). Site-wide 1.33% (552 / 41,599) |
| Median page CTR, band pages ≥300 impressions | 0.99% (22 pages) |
| All-pages position buckets (`gsc-all.json`) | ≤5: 13 pages / 6,730 impr / 53 clicks. 6–20: 101 pages / 34,180 / 494. >20: 10 pages / 813 / 5 |

**Ranked by `band_opportunity`** (impressions × achievable CTR gain; top 8): 7th-lord 186.2, jupiter-10th 171.9, planets-in-7th 122.9, sade-sati 116.0, debilitated-sun 104.3, panch-mahapurush 61.3, rahu-ketu 60.9, rahu-in-vedic-astrology 43.3 (771 impr, 0.39% CTR, pos 8.4).

**CTR outliers** (rule: position ≤ 8.1, ≥300 impressions, CTR under the band's own 0.99% median):

| Page (W) | Impr | Clicks | CTR | Pos |
|---|---|---|---|---|
| `/learn/rahu-in-vedic-astrology/` | 771 | 3 | 0.39% | 8.4 |
| `/learn/guru-jupiter-in-vedic-astrology/` | 311 | 1 | 0.32% | 7.2 |
| `/learn/mangal-mars-in-vedic-astrology/` | 703 | 5 | 0.71% | 7.7 |
| `/learn/planets-in-7th-house-marriage/` | 2,332 | 17 | 0.73% | 6.7 |
| `/learn/sade-sati/` | 2,200 | 16 | 0.73% | 11.9 |
| `/learn/gochar-2026-planetary-transits/` (outside band, pos 4.0) | 5,851 | 26 | 0.44% | 4.0 |

`gochar-2026` is the biggest gap on the site: at the band's 1.36% it would hold ~80 clicks against 26. Its title and description ship (#1600) is pending (§2).

---

## 2. Scores — issues closed in the last 45 days with a `thesis:` and a `metric:`

Today minus 31 days = 2026-11-13, so a window is clean only for a deploy on or before 2026-11-14. Only #835 became scoreable today.

### Scored this run

| Issue | Predicted | Actual (W 2026-11-14 → 2026-12-11) | Verdict |
|---|---|---|---|
| **#835** answer-first lede + FAQ on `debilitated-sun-career` (PR #940, 2026-11-13) | ≥ 6 clicks on ≥ 300 impressions, position within ±1.5 of 7.5, on queries matching `sun.*debilitat` + `which sign\|sign\|where\|when is\|in libra` | **2 clicks** on 374 impressions (14 query rows), position 6.58, CTR 0.53% | **MISS** on clicks. Floors met (≥300 impressions, export ≥10% coverage, 15%), so it is not INCONCLUSIVE. Posted: <https://github.com/mahAnuj/astro-ai/issues/835#issuecomment-7687614986> |

**#835 is a miss, reported as plainly as a hit.** The answer-first rewrite held position (page 6.6 → 6.3) and moved no clicks: page clicks 17 → 17, page impressions 2,684 → 2,021 (−25%), family impressions 480 (issue baseline, different partial read) → 374. This is the outcome the issue's own caveat named (a zero-click SERP where Google shows the answer itself). Confounds checked: no commit touched `debilitated-sun-career.html` after #940 (git log origin/main since 2026-11-13), so nothing else landed on this page; the query export is a 15% view, so 2 vs 6 clicks is a small count (one more click would not change the verdict, four would). The comment says "the second question-query rewrite that held position and moved no clicks (see #311)". #311 was a title rewrite, not a question-query rewrite; read it as "another content/title change that held position and moved no clicks". I did not edit the comment.

### Already scored, unchanged (not re-posted)

| Issue | Verdict on the issue | Date posted |
|---|---|---|
| #426 | MISS on guard (sade-sati position) | 2026-12-03 |
| #508 | INCONCLUSIVE (ranking gain gone) | 2026-12-04 |
| #685 | INCONCLUSIVE by its own rule, not a pass | 2026-12-04 |
| #570 | HIT on presence; "received a click" denominator unmeasured | 2026-12-04 |
| #553 | HIT on the number, weakly attributable | 2026-12-01 |
| #528 | MET on the stated metric, thesis NOT met (130 events still carried the question) | 2026-12-10 |
| #735 | MET (admin tag no longer boots) | 2026-12-12 |
| #782, #1115, #1205, #1217, #1277, #1408, #1641 | MET (measurement-presence tests) | 2026-11-21 → 2026-12-12 |
| #843, #1178 | not scoreable from GA4/GSC | 2026-11-17, 11-19 |

Re-read this run against the files, no change: `admin_sessions` is **0 on all 28 days** of W (the #735 and #1277 check holds); `ga4-trend.json` carries returning share for both windows with status ok (≥ 50 user-days each).

### Pending (one note already on each; timers written to `/tmp/analyst-timers.txt`)

| Issue | Scoreable from | Note |
|---|---|---|
| #1066 city= strip, #1093 email/token strip | 2026-12-16 | See §6: W still holds 31 `city=` events, 30 on `/panchang`; W starts 1 day before the 2026-11-15 deploy |
| #1075, #1074, #1073 | 2026-12-17 | #1074 floor at risk (dated `/panchang/*` impressions tiny: 101 in P) |
| #1072, #1071 (guard), #1068 | 2026-12-18 | #1071's main metric reads 2027-02-28 |
| #1226, #1229 | 2026-12-19 | Presence tests; blockers in §6 and §11 (per-tool split unregistered; `login` absent, #1861) |
| #1065 | 2026-12-20 | |
| #1325, #1322, #1336 | 2026-12-22 | |
| #1411, #1416 | 2026-12-24 | 1 `tool_error` event in W |
| #1070 | 2026-12-25 | `ga4-journeys.json` now exists; tool split unregistered |
| #1017 | 2026-12-26 | |
| #1600, #1606 | 2026-12-30 | |
| #1771 | 2027-01-09 | `watch.q.events` = 139 in W (W starts before the 2026-12-09 deploy, so this is not a score) |
| #1690, #1639 | 2027-01-31 | |
| #1571 | 2027-02-28 | |

#1068 (kundli ratio): **ratio not computable this run.** The GA4 events window starts 2026-11-14; `kundli-submissions.json` `non_probe_dates` start 2026-11-24, so not every GA4 date is a marked non-probe date. GA4 `kundli_generated` = 55 (W). Server `totals.non_probe` = 49 over 20 marked days (2026-11-24 → 2026-12-13). The two are over different windows and are never divided.

---

## 3. Confounds

| Confound | What the files show |
|---|---|
| **Concurrent ships** (`git log origin/main --since=2026-11-13`) | About 15–41 commits a day through W. Traffic-relevant: #1074 dated panchang titles (11-16), #1073 jupiter-in-10th sections (11-16), #1122 rahu-ketu headings (11-16), #1145 vimshottari (11-17), #1440 empty-7th section (11-24), #1600 gochar-2026 title (11-29), #1634 7th-lord/planets-in-7th query-worded leads (12-01), #1637 plain-word titles for Mangal/Shukra/Rahu (12-01), #1693 internal links (12-04), #1716 in-body /muhurat /dasha links (12-05), #1809 sade-sati H2 (12-11), and the 2027 festival pages (#1749, 12-08 → 12-13). With that many page-level ships a site-wide delta cannot be attributed to any one |
| **Seasonality** | December. `gochar-2026` is year-bound (5,851 vs 1,863 impressions, +214%) and `/muhurat/griha-pravesh` 351 → 1,138 follows the marriage/house-entry season. No year-earlier window exists, so the seasonal share of the rest is **not determined** |
| **Page working?** | `verify-production`: 29 of 30 recent runs concluded success or cancelled; **1 failure, 2026-12-11T20:23Z, head `51ec5c45`**, the only failed job is `verify` (cause not read this run; previous reports class it deploy lag). `llm-usage.json`: 0 fallbacks, 0 5xx in 7 days (2026-12-08 → 12-14). Not a broken-page period |
| **Automated traffic** | §4. 35.5% of Direct sessions are in zero-engagement cohorts |
| **Sample size** | GA4 ~40 sessions/day. Per-page engagement figures under 20 sessions are noise |
| **Data finality** | GSC last day (12-11) is within the 3-day lag boundary; its 11.2 average position is explained in §4 (new `/hi/rashifal` impressions), not by ranking pages |

---

## 4. Lever 1 — Growth (W vs P)

| Metric | P 10-17 → 11-13 | W 11-14 → 12-11 | Change |
|---|---|---|---|
| GA4 sessions (`ga4-trend.json`) | 711 | 1,117 | **+57.1%** |
| GA4 active users | 591 | 922 | +56.0% |
| GA4 new users | 582 | 926 | +59.1% |
| GA4 engaged sessions | 311 | 439 | +41.2% |
| Engagement seconds | 77,505 | 105,509 | +36.1% |
| **Organic Search sessions** | 426 | **712** | **+67.1%** |
| Organic engaged rate | 55.9% (238/426) | 54.6% (389/712) | −1.3 pp, unchanged in practice |
| Direct sessions | 271 | 397 | +46.5% |
| Direct engaged rate | 24.4% (66/271) | **12.1% (48/397)** | −12.3 pp |
| AI Assistant sessions | 10 | 6 | −40% (tiny) |
| GSC impressions (sum of page rows, `gsc-trend-page.json`) | 26,884 | 41,723 | +55.2% |
| GSC clicks | 357 | 552 | +54.6% |
| Returning user-days share | 13.0% (87 of 670) | 9.7% (99 of 1,020) | **−3.3 pp** (both windows status ok, ≥50 user-days) |

Within W (`gsc-daily.json`, `ga4-daily.json`): first 14 days 450 sessions / 16,934 impressions / 236 clicks; last 14 days 669 / 24,665 / 316. So growth is rising through the window, not a one-week spike.

**Which page groups drive it** (impressions P → W, clicks P → W, `gsc-trend-page.json`): `/learn/*` 25,091 → 37,979 (clicks 301 → 466); `/muhurat/*` 522 → 1,412 (26 → 45); rashifal 279 → 725 (0 → 7); panchang 101 → 492 (3 → 2). The six largest gainers account for 76% of the total impression gain (11,297 of 14,839) and +124 clicks: gochar-2026 (+3,988), 7th-lord (+2,646, clicks 15 → 60), jupiter-10th (+1,857, 16 → 47), planets-in-7th (+1,242), griha-pravesh (+787), saturn-10th (+777, 4 → 25). Seasonal share: **not determined**. A site-wide step on 2026-11-24 (7th-lord/jupiter/planets-in-7th daily impressions) was noted in the 2026-12-11 report; cause not determined.

**Read:** organic growth is real. Direct is inflated by automation; the returning share fell, so new visitors are not coming back.

### Spike and watch days (`ga4-anomalies.json`): 0 spikes, 6 watch days

| Day | Active users (median 37) | Named source (from file) | Verdict |
|---|---|---|---|
| 2026-12-05 | 62 | google / organic → jupiter-in-10th (5 sessions). 15 of 45 sessions zero-engagement: Chrome desktop Singapore 8, Indonesia 3, Vietnam 2 | **Mixed: part automated.** Discover clicks 0 that day; GSC clicks 29 |
| 2026-12-08 | 60 | (direct) → planets-in-7th (5). 20 of 55 zero-engagement: Singapore 8, US 7, China 3 | Mixed: part automated. GSC clicks 31 |
| 2026-12-06 | 52 | google / organic → saturn-in-10th (5); engaged 37%, 93.6 s | Real readers. GSC clicks 27 |
| 2026-12-11 | 52 | google / organic → 7th-lord (7). **30 of 48 zero-engagement**: Singapore 16, Cyprus 4, US 3 | **Mostly automated** (Chrome desktop Singapore). GSC clicks 23 |
| 2026-11-15 | 51 | google / organic → rahu-ketu (6); engaged 30%, 52.9 s | Real readers. GSC clicks 14 |
| 2026-11-28 | 48 | (direct) → /matching (2). 20 of 41 zero-engagement: Singapore 17 | **Mostly automated** |

`gsc-discover.json`: 0 clicks and 0 impressions on all 28 days, so none of these days is Discover; the anomaly file's "flat Search Console clicks usually means Discover" hint does not apply. An automated spike is not growth.

**Automated share of Direct** (`ga4-cohorts.json`, W only): the file's headline is **141 of 397 Direct sessions (35.5%) in 2 cohorts of ≥20 sessions with 0% engagement**; the larger is Chrome/desktop/Singapore, 115 sessions, 0 engaged. Other Direct cohorts with ~0 engagement but under the judged rule: Android WebView/China 26 sessions (0 engaged); Chrome/desktop/US 51 sessions (3 engaged); Chrome/China 16 and 15; (not set) 19. Direct Chrome/mobile/India: 31 sessions, 81% engaged, 205 s average. Organic Search has **0** sessions in zero-engagement cohorts. Direct net of automation compared with P cannot be stated (no P-window cohort file; #1364 open).

**Internal-traffic leak:** `admin_sessions` = 0 on every day of W (28 of 28). No leak to file.

**Returning users:** `ga4-daily.json` returning 99 user-days = 10.2%; `ga4-trend.json` 9.7% (different denominators: daily file excludes `(not set)` rows). Both are user-days, not people.

**Daily-file consistency:** `ga4-daily.json` sessions sum to 1,119 vs 1,117 in `ga4-trend.json` and 1,116 summed over `ga4.json` rows (+2, 0.2%): the same small gap as earlier reports, within noise.

---

## 5. Lever 2 — Where time is spent (`verify-first.json`, `ga4.json`; W)

| Page (landing) | Sessions | Engaged | Engaged rate | Avg engagement s/session | Bounce | Pages/session | GSC pos |
|---|---|---|---|---|---|---|---|
| `/` | 67 | 40 | 60% | 225 | 0.40 | 4.42 | 5.9 |
| `/muhurat/griha-pravesh` | 50 | 36 | 72% | 68 | 0.28 | 1.88 | 6.6 |
| `/learn/7th-lord-placement-marriage-guide` | 75 | 29 | 39% | 80 | 0.61 | 1.26 | 6.9 |
| `/learn/jupiter-in-10th-house-career` | 54 | 25 | 46% | 64 | 0.54 | 1.13 | 6.7 |
| `/learn/career-during-sade-sati` | 41 | 23 | 56% | **216** | 0.44 | 2.17 | 5.3 |
| `/learn/rahu-mahadasha-ketu-antardasha` | 50 | 23 | 46% | 126 | 0.54 | 1.50 | 7.3 |
| `/learn/10th-lord-in-6th-house-career` | 32 | 20 | 62% | 133 | 0.38 | 1.78 | 6.8 |
| `/learn/debilitated-sun-career` | 25 | 17 | 68% | 106 | 0.32 | 1.36 | 6.3 |
| `/learn/chronic-health-issues-kundli` | 37 | 15 | 41% | 116 | 0.59 | 2.05 | 4.5 |
| `/learn/gochar-2026-planetary-transits` | 46 | 12 | **26%** | **25** | 0.74 | 1.11 | 4.0 |

Other landings at ≥15 sessions (sessions aggregated by landing across channels): `/learn/planets-in-7th-house-marriage/` 33 sessions, 8 engaged (24%), **11 s** avg, bounce 0.76; `/learn/sade-sati/` 29 sessions, 223 s avg; `/panchang` 18, 4.11 pages/session; `/kundli` 20, 3.75 pages/session; `/learn/sun-mahadasha/` 18 sessions, 17 s.

**Short-stay landings, classed from `ga4-journeys.json` (only the 90%-depth `scroll` event is on file):** sessions with a scroll event: gochar-2026 **2 of 46**, planets-in-7th **2 of 33**, jupiter-in-10th 4 of 54, 7th-lord 12 of 75, rahu-ketu 15 of 50. `ga4-cohorts.json` puts **0** Organic Search sessions in zero-engagement cohorts of ≥20 sessions (organic engaged rate 54.6% overall), so automation does not explain the two worst pages (gochar-2026, planets-in-7th) by that test; cohorts under 20 sessions are not judged (184 organic sessions). **Broken page vs bad-intent query is not determined**: scroll at 90% depth cannot tell a first-screen failure from a reader who got the answer and left. First-screen visibility per page is what would settle it (#1638 open).

**Tool funnels (`ga4-events.json`, `ga4-journeys.json`; events, not sessions; W):** `tool_submitted` 205, `ask_answered` 109, `kundli_generated` 55, `muhurat_searched` 45 (history from 2026-11-18, so partial), `matching_completed` 8 (from 11-18), `numerology_completed` 6 (from 11-18), `dosha_check_completed` 5 (from 11-18), `share` 16, `language_switched` 3, `tool_error` 1, `cta_click` 30. By landing: `/` has 26 sessions with `tool_submitted` and 16 with `kundli_generated` of 67 landing sessions; `/muhurat/griha-pravesh` has 22 `muhurat_searched` sessions of 50. `/learn` articles carry almost no tool events (rahu-ketu: 1 `kundli_generated`, 1 `tool_submitted`). The article-to-tool step is therefore the weak step: `cta_click` is 30 events against 1,117 sessions (2.7 per 100 sessions). Top paths: `name-numerology-explained` → `/numerology` 4; `chronic-health-issues-kundli` → `/` 3; `sade-sati` → `/kundli` 3.

---

## 6. Lever 3 — Errors

| Source | Finding (window) | Tracked? |
|---|---|---|
| `llm-usage.json` (7 days, 2026-12-08 → 12-14) | 122 calls, 78 cache hits (63%), 0 fallbacks, 0 HTTP 5xx on all 7 recorded days. Tokens in 276,243 / out 26,834; peak day 2026-12-13 measured at 78,798 | n/a, nothing to track |
| per route (same file) | natal 61 calls (77% hit, 6,638 tok/call on 14 measured), rashifal 29 (100% hit), **ask 27 (0% hit, 2,008 tok/call)**, today 4, matching 1 | `ask` is the personal path, no cache by design |
| Budget | peak-day measured 78,798 tokens against the ~200,000 TPD daily-path ceiling named in CLAUDE.md: 39%. The `peak_day_tokens` field (9,881) and `peak_day_measured_tokens` (78,798) disagree; not reconciled | not tracked: see §7 |
| `verify-production.yml` (last 30 runs, 2026-12-10 → 12-14) | 1 failure (2026-12-11T20:23Z, head `51ec5c45`, run 48868311028), 3 cancelled, rest success. Cause not read this run | no open issue; single failure followed by green runs |
| `tool_error` | 1 event in W; tool unreadable (custom dimension unregistered) | #1834 open |
| `page_location` privacy (`ga4-page-locations.json`, W, 455 of 5,543 events carry a query string) | `email=` **0**, `token=` **0**. `q=` **139** (all `/ask`), `city=` **31** (30 on `/panchang`, 1 on `/muhurat`). W starts before both deploys (#1771 on 2026-12-09, #1066 on 2026-11-15), so this is **not a score** | #1771, #1066 pending; W for #1066 starts 1 day before its deploy and still holds 31 `city=` events, which would be pre-deploy residue or an incomplete strip (not determined) |

---

## 7. Lever 4 — Search demand (`gsc-all.json`, `gsc-trend-query.json`, `gsc-query-page.json`; W; **query view = 15% coverage**, so these are the visible themes only)

| Theme | Visible query evidence (W) | Serving page | Note |
|---|---|---|---|
| Hindi rashifal | `rashifal` 168 impr / 3 clicks / pos 32.6; `aaj ka rashifal` 124 / 0 / pos 37.2; `rashi bhavishya` 30 / 1 / 49.8; `today rashifal` 21 / 0 / 30.4. All four were absent or tiny in P (`rashifal` 0 → 180 impressions) | **`/hi/rashifal`** (page 14 → 527 impressions, pos 36.1). English `/rashifal` already exists and holds `rashifal` at pos 9.9 on 12 impressions | **One-day step:** `/hi/rashifal` shows 347 impressions on 2026-12-11 alone against 1–19 on every earlier day. That single day pulled the site's average position to 11.2 and is not a ranking loss on any ranking page. **Not a trend from one day: watch, no issue.** Existing page named, no new page proposed. #124 (Hindi `/hi/` URLs) is open |
| Jupiter in 10th | `jupiter in 10th house` 310 / 1 / 8.1, `guru in 10th house` 118 / 0 / 8.2, `jupiter 10th house` 69 / 0 / 9.5, `10th house jupiter` 37 / 0 / 8.4 | `/learn/jupiter-in-10th-house-career/` (3,648 impressions, 47 clicks) | At position 8–9.5, the largest visible family; head query 1 click on 310 |
| 7th lord | `7th house lord saturn in 12th house spouse` 64 / 0 / 8.4, `7th lord` 52 / 0 / 7.2 (new), `7th lord in 7th house spouse meeting` 37 / 0 / 9.8, `7th lord in 12th` variants 34 each | `/learn/7th-lord-placement-marriage-guide/` | Long-tail placement queries all on one page |
| Sun debilitated | 14 rows, 374 impr / 2 clicks (§2 #835) | `/learn/debilitated-sun-career/` | Impressions falling (480 → 374) |
| Rahu–Ketu dasha | `rahu mahadasha ketu antardasha` 418 → 116 impr, clicks 13 → 3, pos 7.0 → 7.7 | `/learn/rahu-mahadasha-ketu-antardasha/` | Page 3,910 → 1,548 impressions, clicks 62 → 32. **Tracked by #1791 (open).** Not re-filed |
| "which mahadasha is best for career" | 74 / 0 / pos 8.4 | **`/learn/rahu-mahadasha-career-problems/`**, not `vimshottari-dasha-explained` | A mapping fact for #1072's 2026-12-18 score (already noted on #1072 on 2026-12-09) |
| Sade Sati | `aries sade sati start and end date` 52 / 0 / 10.2 (new), `sade sati horoscope` 14 / 0 / 67.4 | `/learn/sade-sati/` | Page position 6.6 → 11.9; daily it ran 6–9 with an excursion to 15–31 on 11-27 → 11-30, then 8–10, 6.2 on 12-11 (after #1809). **#1748 closed** with #1809 shipped 2026-12-11; scored from its own window, readable 2027-01-11 |
| Queries with **no page** | None identified. Every visible query maps to an existing page in `gsc-query-page.json`; the 85% of impressions Google withholds cannot be checked | | |

Position decay worth naming (pages with ≥200 impressions in either window, position worse by ≥1.5): `/learn/sade-sati/` 6.6 → 11.9, `/learn/vimshottari-dasha-explained/` 7.1 → 11.1 (433 impr), `/learn/rahu-in-vedic-astrology/` 6.7 → 8.4 (119 → 771 impr, so growth at a deeper rank), `/numerology` 6.2 → 8.2 (165 → 304). Pages that left Google's results: `/learn/ashwini-nakshatra/` 96 → 0, `/learn/rohini-nakshatra/` 45 → 0, `/learn/vivah-muhurat-2027/` 44 → 0, `/learn/dhana-yoga-wealth-combinations/` 35 → 0 — all four are "Crawled - currently not indexed" (§9).

---

## 8. Lever 5 — Content opportunities (dates from `festival_registry.py`, `upcoming(2026-12-14, 2 months)`; source recorded in the registry as Drik Panchang, New Delhi)

| Date | Festival | `/learn` page? | Tracked? |
|---|---|---|---|
| 2026-12-14 (today) | Vivah Panchami | none (`learn_article_for` = None) | #1749 (open) names it |
| 2026-12-20 | Gita Jayanti (Mokshada Ekadashi) | none | #1749 |
| 2026-12-23 | Dattatreya Jayanti (Margashirsha Purnima) | none | #1749 |
| 2027-01-15 | Makar Sankranti / Pongal | **yes** (`makar-sankranti-2027`, `last_updated` 2026-12) | #1639, pending |
| 2027-02-11 | Vasant Panchami | **yes** (`vasant-panchami-2027`) | #1749 slice |

Of the three December dates, the registry holds them but no `/learn` page exists; two of them fall inside the next 9 days, so any page would land after the date for one of them. Annual pages whose year is ending: `gochar-2026` (5,851 impressions in W, year-bound), `diwali-muhurat-2026` (74 → 4 impressions), `karva-chauth-2026` (1 impression), `griha-pravesh-muhurat-2026-2027` (not indexed, §9). The 2027 pages for Holi, Maha Shivratri, Ugadi, Ram Navami, Hanuman Jayanti, Akshaya Tritiya, Vat Savitri, Ganga Dussehra, Raksha Bandhan, Devshayani Ekadashi and Ganesh Chaturthi exist in the tree; none has impressions yet (`devshayani`, `ganesh-chaturthi`, `ganga-dussehra` are "URL is unknown to Google").

---

## 9. Lever 6 — Index status (`index-status.json`, captured 2026-12-14T04:26Z, 227 sitemap URLs inspected, 0 errors, quota 227 of 2,000)

| Count | Value |
|---|---|
| Indexed | 185 |
| Not indexed | **42** (33 non-panchang, 9 panchang). By state: Crawled - currently not indexed 21, URL is unknown to Google 16, Discovered - currently not indexed 5 |
| Canonical mismatch / blocked | 0 / 0 |
| Changed after Google's last crawl (`stale`) | 111 (`/rashifal*` and `/panchang*` change by data, so this overstates) |

**Ranked by value (impressions lost or at stake):**

| Page | State | Impr P → W | Last crawl | Changed |
|---|---|---|---|---|
| `/learn/ashwini-nakshatra/` | Crawled - not indexed | 96 → 0 | 2026-09-18 | 2026-11-01 |
| `/learn/rohini-nakshatra/` | Crawled - not indexed | 45 → 0 | 2026-10-06 | 2026-11-06 |
| `/learn/vivah-muhurat-2027/` | Crawled - not indexed | 44 → 0 | 2026-10-01 | 2026-12-13 |
| `/learn/dhana-yoga-wealth-combinations/` | Crawled - not indexed | 35 → 0 | 2026-10-11 | 2026-11-06 |
| `/learn/marriage-delayed/` | Crawled - not indexed | 22 → 2 | 2026-11-13 | 2026-11-27 |
| `/learn/planets-in-7th-house-marriage/` | indexed, **stale** | 1,090 → 2,332 | 2026-11-25 | 2026-12-01 |
| `/learn/sade-sati/` | indexed, **stale** | 2,078 → 2,200 | 2026-12-10 | 2026-12-11 |

Open indexing issues cover the pattern: #1636 (vivah-muhurat-2027, griha-pravesh-muhurat, gochar-2027), #1714 (`/muhurat`, `/dasha` unknown to Google), #1690 scored pending. The top ten pages by impressions were all re-crawled in the last 3 weeks except `planets-in-7th` (last crawl 11-25, changed 12-01) and `sade-sati` (changed 12-11, crawled 12-10), which is the one currently being re-served from a stale copy.

---

## 10. Lever 6b — the five wired exports

| Export | Present | What it says (W) |
|---|---|---|
| `gsc-query-page.json` (#1432) | yes, 15% coverage, 1,666 rows | Serving page beside each top query is in §7. Used for #835. Rows are a partial view; page totals come from page mode |
| `gsc-page-daily.json` (#953) | yes, 100% of impressions, window 11-14 → 12-11 | Useful for the 12-11 `/hi/rashifal` step and the sade-sati daily series. **Cannot split #835 at its deploy (2026-11-13) because W starts after it**, so the before/after comparison used `gsc-trend-page.json` P vs W |
| `ga4-page-locations.json` (#1237) | yes | §6. Not a score for #1066 / #1771 (W starts before both deploys) |
| `ga4-journeys.json` (#1534) | yes | §5. `tool`, `event_type` and `mode` splits answered HTTP 400 (unregistered custom dimensions) |
| `ga4-cohorts.json` (#1364) | yes, W only | §4. Automated share of Direct = 35.5% in judged cohorts |

---

## 11. Lever 7 — Measurement gaps (this report vs `measurements/2026-12-11.md`, `2026-12-12.md`, `2026-12-13.md`)

| Gap | In all three prior reports? | Open issue? | Action this run |
|---|---|---|---|
| Per-tool funnel (`tool`, `event_type`, `mode` unregistered; owner step) | yes | **#1834** | none, covered |
| Direct net of automation vs P | yes | **#1364** | none, covered |
| Broken page vs bad-intent query (first-screen visibility) | yes | **#1638** | none, covered |
| Seasonal vs structural growth (no year-earlier window) | yes | none | not filed: cannot be settled by any work item, a year-earlier GSC window does not exist for this property |
| `kundli_generated` vs server fresh generations | yes | covered by #1068 note (2026-11-26) and #1272 | none; not computable this run (§2) |
| `login` event | in 12-10, 12-11, 12-12 | **#1861** (filed 2026-12-13) | none, covered |
| Cause of the `verify-production` failure | 12-12, 12-13, and now 12-14 | none | **not filed**: one failure on 2026-12-11 followed by green runs; read the run log if it recurs |
| Whether the `city=` events in W are pre-deploy residue or an incomplete #1066 fix | 12-13 | #1066 (scored via timer 2026-12-16) | none; the 2026-12-16 window is the one that settles it |
| `peak_day_tokens` (9,881) vs `peak_day_measured_tokens` (78,798) in `llm-usage.json` | **not in the prior three** | none | noted here only; **first appearance**, so below the three-report bar. Which field is the real peak is not determined |
| Whether the 2026-12-11 `/hi/rashifal` jump (347 impressions in one day) persists | new this run | none | not filed: one day; read the next run |

**Issues filed this run: 0.** No gap meets "in all three reports and no open issue".

---

## 12. What I could not determine

| Item | The one measurement that settles it |
|---|---|
| Which single band query reached the top 5 | not available: 85% of impressions are hidden by Google |
| Cause of the 2026-12-11 `/hi/rashifal` step | a second and third day of `gsc-page-daily.json` |
| Whether the `city=` residue in W is old or an incomplete fix | the first window starting on or after 2026-11-15 (the 2026-12-16 run) |
| Seasonal share of the +55% impression growth | a year-earlier window; none exists |
| Which of `peak_day_tokens` and `peak_day_measured_tokens` is the real peak | read `scripts` that write `llm-usage.json`; not read here |
| Cause of the `verify-production` failure of 2026-12-11 | the run log of 48868311028 |
| Why 7th-lord / jupiter-10th / planets-in-7th stepped up on 2026-11-24 | not determined; #1440 touched only two of the three |
| Whether #1809 moved sade-sati | #1748's own window, readable 2027-01-11 |
