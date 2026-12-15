# Analyst report — 2026-12-15

**Window W = 2026-11-15 → 2026-12-12** (28 days; the last 3 days are excluded because GSC lags 2–3 days and GA4 24–48 h). **Previous window P = 2026-10-18 → 2026-11-14.** Every number below was read this run from the `/tmp` exports, from `git log origin/main`, from `gh`, from `src/astro_ai/festival_registry.py`, from a production `curl`, or from an issue comment read this run. Nothing is carried from `BACKLOG.md` or memory. Exports were fetched 2026-12-15 15:14–15:40Z.

**Coverage (read before any figure):**

| Export | Coverage | Note |
|---|---|---|
| GSC `--by page` (`gsc-all.json`, `gsc-band.json`, `gsc-trend-page.json`, `gsc-page-daily.json`) | 100% of 42,401 W impressions, not truncated | page rows sum to 42,520 (the 119 difference is Google's own, stated in the file); `--band` printed 88 of 126 pages = 28,857 impressions (68%) |
| GSC `--by query` (`gsc-trend-query.json`, `gsc-query-page.json`) | **16%** of W impressions (6,809 of 42,401) | Google withholds the rest. No conclusion about the whole band from it |
| GA4 landing × channel (`ga4.json`) | 1,112 of 1,113 sessions (100%), 133 landings (116 after folding query strings and trailing slashes), 199 rows | aggregate by landing before ranking |
| GA4 cohorts (`ga4-cohorts.json`) | 101% of sessions; lists top 50 of 162 cohorts | zero-engagement is a flag, not a verdict |
| `ga4-trend.json` | W and P present, 4 channels each | users per channel must not be summed |
| `index-status.json` | 231 of 231 URLs inspected, 0 errors, captured 2026-12-15T15:40Z | |

**This run:** 4 comments posted (#1861 pending note; #341 recurrence record; #1898 and #1638 evidence; see §8), 0 issues filed, `/tmp/analyst-timers.txt` holds **25 lines** (one per issue still pending, including #1861 new today). Nothing came due for scoring today: the earliest pending date is 2026-12-16.

---

## 1. The 6–20 band against OBJECTIVE.md

OBJECTIVE: *move the 6–20 band into the top 5 on the ten highest-impression queries.* **The ten queries cannot be named**: the query export is 16% of impressions. Proxy: the ten highest-impression pages in W (page mode; `position` is the page's average across its queries, not any one query's).

| # | Page (W) | Impr | Clicks | CTR | Pos W | Pos P | Impr P | Top 5 (≤ 5.0) in W? |
|---|---|---|---|---|---|---|---|---|
| 1 | `/learn/gochar-2026-planetary-transits/` | 5,819 | 25 | 0.43% | 4.0 | 5.3 | 2,097 | **yes** (was not in P) |
| 2 | `/learn/7th-lord-placement-marriage-guide/` | 4,234 | 60 | 1.42% | 6.9 | 7.2 | 1,512 | no |
| 3 | `/learn/jupiter-in-10th-house-career/` | 3,743 | 47 | 1.26% | 6.7 | 7.0 | 1,840 | no |
| 4 | `/learn/planets-in-7th-house-marriage/` | 2,398 | 16 | 0.67% | 6.7 | 6.6 | 1,149 | no |
| 5 | `/learn/sade-sati/` | 2,211 | 16 | 0.72% | **12.0** | 6.6 | 2,100 | no (moved away; see §5) |
| 6 | `/learn/debilitated-sun-career/` | 1,974 | 17 | 0.86% | 6.3 | 6.6 | 2,740 | no |
| 7 | `/learn/career-during-sade-sati/` | 1,629 | 36 | 2.21% | 5.3 | 5.4 | 1,165 | no (0.3 off) |
| 8 | `/learn/rahu-mahadasha-ketu-antardasha/` | 1,472 | 28 | 1.90% | 7.4 | 6.4 | 3,986 | no (lost ground) |
| 9 | `/learn/rahu-mahadasha-career-problems/` | 1,236 | 17 | 1.38% | 5.9 | 5.9 | 1,031 | no (0.9 off) |
| 10 | `/muhurat/griha-pravesh` | 1,211 | 36 | 2.97% | 6.7 | 6.2 | 388 | no |

**Result: 1 of 10 in the top 5 (P: 0 of the same ten), and it is the year-bound page (gochar-2026).** The other nine did not cross into the top 5. The 11th page, `panch-mahapurush-yoga` (1,195 impr), went 6.7 → 8.1.

| Band facts, W (`gsc-band.json`, page mode) | Value |
|---|---|
| Pages at position 6–20 | 88 emitted: 74 at 6–10, 14 at 11–20 |
| Band impressions / clicks | 28,857 (68% of W) / 388; weighted CTR **1.34%** |
| Site-wide W | 42,401 impressions, 553 clicks, 1.30% |
| Top by `band_opportunity` | 7th-lord 194.0, jupiter-10th 177.6, planets-in-7th 127.9, sade-sati 116.7, debilitated-sun 101.4, panch-mahapurush 61.7, rahu-ketu 60.3 |

**CTR outliers** (≥ 1,000 impressions and CTR under the band's weighted 1.34%; the position is already good, so this is a title/description question, not content):

| Page (W) | Impr | CTR | Pos | Read |
|---|---|---|---|---|
| `/learn/gochar-2026-planetary-transits/` | 5,819 | **0.43%** | 4.0 | worst CTR at the best position; #1600 scores it 2026-12-30 (§2b) |
| `/learn/planets-in-7th-house-marriage/` | 2,398 | 0.67% | 6.7 | #1643 landed 2026-12-01 inside W |
| `/learn/sade-sati/` | 2,211 | 0.72% | 12.0 | position fell too |
| `/learn/debilitated-sun-career/` | 1,974 | 0.86% | 6.3 | #835 scored MISS 2026-12-14 |
| `/learn/panch-mahapurush-yoga/` | 1,195 | 0.84% | 8.1 | |
| `/learn/jupiter-in-10th-house-career/` | 3,743 | 1.26% | 6.7 | just under the band rate |

---

## 2. Scores — issues closed in the last 45 days (since 2026-10-31) with a `thesis:` and `metric:`

**Rule applied:** a window is clean only when it starts on or after the deploy. W starts 2026-11-15, so anything deployed on 2026-11-15 or later is **pending**: one note, a timer, nothing more. Of 437 issues closed since 2026-10-30, 311 carry both a `thesis:` and a `metric:`; 83 of those name a traffic, engagement, index or event quantity. The rest are deterministic fixes ("no GSC claim made") and are not scored from GA4/GSC. I read my own earlier comments on all 44 issues listed below before writing.

### 2a. Already scored (verdict = first line of the analyst comment read this run; nothing re-posted)

| Issue | Verdict | Scored |
|---|---|---|
| #835 debilitated-sun FAQ | **MISS on the clicks bar; position held** | 2026-12-14 |
| #518 learn → tool links | **MISS on the secondary target**, primary click metric unmeasured | 2026-12-07 |
| #426 sade-sati Saturn dates | **MISS on guard (b)** | 2026-12-03 |
| #528 `/ask` question in URL | MET on the stated metric; **thesis NOT met** (130 events still carried the question) | 2026-12-10 |
| #508 `/matching` title | INCONCLUSIVE: the ranking gain it started from is gone | 2026-12-04 |
| #685 sade-sati title | INCONCLUSIVE and not a pass | 2026-12-04 |
| #553 panch-mahapurush | HIT on the number, weakly attributable | 2026-12-01 |
| #570 `cta_click` | HIT on presence; "received a click" denominator unmeasured | 2026-12-04 |
| #735 admin analytics | MET | 2026-12-12 |
| #1115, #1217, #1277, #1408, #1641, #1692 | MET (instrumentation present) | 2026-11-21 … 2026-12-12 |
| #843, #1178 | not scoreable from GA4/GSC | 2026-11-17, 2026-11-19 |
| #1400 | delivered; 6 of 10 re-crawled on the 11-26 capture | 2026-11-26 |

**The misses are the finding.** #835, #518, #426, #685, #508 and #528 are six content or SEO ships whose stated thesis did not hold or could not be shown; only #553 is a traffic hit and it is weakly attributable. #1898 (open) names a shared cause for several: those ships rewrote a title or body and were judged on pages Google had not recrawled. This run adds that, in `index-status.json`, 14 more pages show the same pattern (§4.6).

### 2b. Pending — note already posted, timer set (all 25 in `/tmp/analyst-timers.txt`)

| Issue | Scoreable from | What W already says (a pre-read, **not a score**) |
|---|---|---|
| #1066 `city=` in page_location | 2026-12-16 | `ga4-page-locations.json`, W: `city` **27 events** (26 on `/panchang`, 1 on `/muhurat`). W starts on the 2026-11-15 deploy day, so it cannot separate residue from an incomplete fix |
| #1093 `email=` in page_location | 2026-12-16 | W: `email` 0, `token` 0. Consistent with the fix; formal score waits |
| #1073 jupiter-in-10th | 2026-12-17 | W: 3,743 impr, 47 clicks, pos 6.7 (P: 1,840 / 18 / 7.0). The bar is the 46 jupiter+10th query rows, which the 16% query export cannot show whole. Visible: "jupiter in 10th house" 320 impr at pos 8.0 (P 102 at 10.5), 1 click |
| #1074 `/panchang/{date}` titles | 2026-12-17 | W: **41 dated panchang pages, 502 impressions, 2 clicks (0.40%)**, largest single page 155. Bar is ≥ 4.0% on ≥ 150. Impressions clear the floor; CTR is 10× under the bar. Not clean until the 17th |
| #1075 rahu-ketu effects/remedies | 2026-12-17 | **Page lost ground**: 1,472 impr, 28 clicks, pos 7.4 vs P 3,986 / 67 / 6.4. Open decay issue #1791 |
| #1068, #1071, #1072 | 2026-12-18 | #1071: `/learn/gochar-2027-planetary-transits/` has **no row in `gsc-all.json`** (no impressions in W); #1072: query "which mahadasha is best for career" 75 impr, pos 8.4, 0 clicks, still served by `rahu-mahadasha-career-problems`, not the page the issue targeted. #1068: ratio not computable (§4.2) |
| #1226, #1229 | 2026-12-19 | See 2c |
| #1065 index status | 2026-12-20 | 231 inspected, 42 not indexed (§4.6) |
| #1322, #1325, #1336, #1017 (muhurat) | 2026-12-22 / 2026-12-26 | `/muhurat/griha-pravesh` W: 1,211 impr, 36 clicks, **2.97%**, pos **6.7**; bar is pos ≤ 5.0 and CTR ≥ 5.9%. Organic bounce **25.6%** (43 sessions; engaged 32) vs bar ≤ 20%. Not at the bar |
| #1411, #1416 | 2026-12-24 | `tool_error` count in W = 1 (`ga4-events.json`); per-tool split unregistered |
| #1070 | 2026-12-25 | `ga4-journeys.json` exists, 132 rows over 52 landings; `tool`, `event_type`, `mode` splits HTTP 400 (unregistered, #1834) |
| **#1600 gochar-2026 CTR** | **2026-12-30** | **Pre-read from `gsc-page-daily.json`:** the 14 days before the 2026-11-29 deploy (11-15 → 11-28): 2,540 impr, 16 clicks, **0.63%**; the 14 days from it (11-29 → 12-12): 3,279 impr, 9 clicks, **0.27%**. Bar is ≥ 1.5% with position within ±1.5 of 4.7. Position held (4.0), CTR fell. **Tracking toward a MISS.** Confound: a non-topical query "yes" is 119 impressions in the 16% view at pos 3.4, so the page's true CTR is not determined |
| #1606, #1639, #1690, #1571, #1771 | 2026-12-30 … 2027-02-28 | not yet readable. #1771's `q=` count in W is **137 events** on `/ask`; W starts before the #1773 deploy (2026-12-09), so it is not a miss |
| **#1861 server-side sign-in count** (new today) | 2027-01-15 | merged 2026-12-15T14:10Z. `measurements/signins.json` is **not in this run's exports** (not measured, not zero). GA4 `login` is absent from all 22 event names in W. **Note posted once on the issue; timer line written** |

### 2c. Presence tests that W already answers (the #1217 precedent: scored on the due date, not re-posted now)

| Issue | Metric | W reading (`ga4-events.json`, 2026-11-15 → 2026-12-12; deploy 2026-11-18) |
|---|---|---|
| #1229 | `login`, `language_switched`, `share` each non-zero | `share` **17**, `language_switched` **3**, **`login` absent from all 22 event names** (not truncated); `subscribe_completed` = 0. Two of three present; the missing one is now tracked by #1861 |
| #1226 | `tool_submitted` for ≥ 6 of 9 tools | total **211**, but the `tool` split is **unregistered** (HTTP 400), so "6 of 9" cannot be read. Tracked by #1834 |

---

## 3. Confounds — named before any delta

| Confound | Evidence this run |
|---|---|
| **Concurrent ships** | **520 commits** on `origin/main` since 2026-11-15. Ranking-page content commits in or just before W: #1073 jupiter-in-10th (11-16), the 11-14/15 "label unsourced claims" sweep across jupiter-in-10th, debilitated-sun, rahu-ketu and others, #1440 7th-house pair (11-24), #1602 gochar-2026 title (11-29), #1643 7th-lord and planets-in-7th leads (12-01), #1647 Mangal/Shukra/Rahu titles (12-01), #1693 links (12-04), #1809 sade-sati H2 (12-11). Three or more landed in one fortnight on the same pages, so no movement is attributed to one of them |
| **Site-wide lift, not one ship** | `gsc-trend-page.json`: jupiter-in-10th 1,840 → 3,743 and 7th-lord 1,512 → 4,234 impressions (P → W) while `gochar-2026` rose 2,097 → 5,819 on a page #1440 did not touch. A rise on untouched pages says much of the lift is Google-side |
| **Seasonality** | No year-earlier window exists for this property. The gochar page is year-bound; festival and muhurat pages are calendar-driven (§4.5) |
| **Was the page working** | All `curl` checks 200 on 2026-12-15 (`/health`, gita-jayanti, dattatreya, makar-sankranti). Short-stay landings are not engagement: `/learn/shukra-venus-in-vedic-astrology/` 18 sessions, **0 engaged**; `planets-in-7th-house-marriage` Direct 20 sessions, 2 engaged |
| **Automated traffic** | `ga4-cohorts.json`: **148 of 402 Direct sessions (36.8%)** sit in two cohorts of ≥ 20 sessions at 0% engagement (Chrome desktop Singapore 123; Android Webview China 25). A lower bound; 181 more Direct sessions sit in cohorts under 20 and are not judged. Organic: 0 of 702 |
| **Mix effect on position** | The site-level GSC position jumped from 6.8 (12-10) to **11.1 (12-11)** and 10.2 (12-12). It is not decay: `/hi/rashifal` went from ≤ 19 impressions a day to **347 and 358** at pos 32.7 and 28.5. Excluding that page, site position is **6.7 and 6.5** on 12-11 and 12-12 (§4.4) |
| **Deploy lag** | `verify-production`: 4 failures in the latest 100 runs (§4.3) |
| **Sample size** | 553 clicks in W; most single-page deltas are tens of clicks and are noise. #1074's CTR is 2 clicks |

---

## 4. The owner's levers

### 4.1 Lever 1 — Growth (W vs P)

| Metric | W | P | Change | Source |
|---|---|---|---|---|
| GA4 sessions | 1,113 | 740 | **+50.4%** | `ga4-trend.json` |
| GA4 active users | 929 | 610 | +52.3% | same |
| GA4 new users | 931 | 603 | +54.4% | same |
| Engaged sessions | 429 | 329 | +30.4% | same |
| Engaged-session rate | 38.5% | 44.5% | **−6.0 pp** | same (429/1,113 vs 329/740) |
| Engagement seconds per session | 92.3 | 109.2 | −15.5% | same (102,771/1,113 vs 80,805/740) |
| GSC impressions (page rows) | 42,520 | 27,852 | +52.7% | `gsc-trend-page.json` (100% coverage) |
| GSC clicks | 553 | 375 | +47.5% | same |
| Returning share (user-days) | 9.7% (99 / 1,025) | 12.7% (88 / 691) | **−3.0 pp** | `ga4-trend.json`, both status ok, ≥ 50 user-days each, so reported as **down** |
| Organic Search sessions | 702 | 452 | **+55.3%** | by channel; engaged 381 vs 256 (54.3% vs 56.6%) |
| Direct sessions | 402 | 278 | +44.6% | engaged **46 vs 67 (−31.3%)**; 36.8% of W Direct in zero-engagement cohorts |
| AI Assistant sessions | 6 | 9 | −33.3% | |

**Read:** growth is real in Organic Search (+250 sessions, engaged rate roughly flat). Direct adds 124 sessions and loses 21 engaged ones, so the blended engaged rate falls 6 pp for a reason that is mostly automation, not worse pages.

**Which pages drive it** (impressions P → W, `gsc-trend-page.json`): gochar-2026 2,097 → 5,819; 7th-lord 1,512 → 4,234 (clicks 15 → 60); jupiter-in-10th 1,840 → 3,743 (18 → 47); planets-in-7th 1,149 → 2,398; `/hi/rashifal` 14 → 885 (§4.4); griha-pravesh 388 → 1,211 (21 → 36); saturn-in-10th 375 → 1,137 (5 → 27).

**Weekly shape (W, `gsc-daily.json` + `ga4-daily.json`):**

| Week | GSC impr | GSC clicks | GA4 sessions |
|---|---|---|---|
| 2026-11-15 → 11-21 | 6,620 | 75 | 185 |
| 2026-11-22 → 11-28 | 10,452 | 154 | 268 |
| 2026-11-29 → 12-05 | 11,933 | 152 | 290 |
| 2026-12-06 → 12-12 | 13,396 | 172 | 372 |

Impressions and sessions rise each week with no single spike; this reads as structural, but **seasonal vs structural is not determined** without a year-earlier window.

**Days named from `ga4-anomalies.json`** (`spikes` is empty; six `watch` days, median 38 active users, watch bar 48):

| Date | Active users | GSC clicks that day | Source and landing | Read |
|---|---|---|---|---|
| 2026-12-05 | 62 | 29 | google/organic, jupiter-in-10th | MIXED: 15 of 45 sessions zero-engagement (Chrome desktop Singapore 8, Indonesia 3, Vietnam 2) |
| 2026-12-08 | 60 | 31 | (direct), planets-in-7th | MIXED: 20 of 55 zero-engagement (Singapore 8, US 7, China 3) |
| 2026-12-06 | 52 | 27 | google/organic, saturn-in-10th | real readers (37% engaged, 93.6 s) |
| 2026-12-11 | 52 | 23 | google/organic, 7th-lord | MIXED: **30 of 48** zero-engagement, Singapore 16 |
| 2026-11-15 | 51 | 14 | google/organic, rahu-ketu | real readers (30% engaged, 52.9 s) |
| 2026-11-28 | 48 | 16 | (direct), `/matching` | MIXED: 20 of 41 zero-engagement, Singapore 17 |

Discover: `gsc-discover.json` W = 0 clicks and 0 impressions on all 28 days, so none of these is Discover. **The Singapore Chrome-desktop zero-engagement cohort is automated traffic, reported as such and not as growth.** Four of the six watch days carry it.

**Internal-traffic leak check:** `admin_sessions` = 0 on all 28 days (must be 0 from 2026-11-12, #735). No leak.

### 4.2 Lever 2 — Where time is spent (`verify-first.json`, `ga4.json`, W)

`avg_engagement_seconds` in `verify-first.json` is engagement seconds per session (not per engaged session; an earlier report mislabelled it).

| Page (landing, folded) | Sessions | Engaged | Engaged rate | Avg engagement s / session |
|---|---|---|---|---|
| `/` | 64 | 37 | 58% | 211 |
| `/muhurat/griha-pravesh` | 49 | 35 | 71% | 65 |
| `/learn/7th-lord-placement-marriage-guide` | 76 | 30 | 39% | 82 |
| `/learn/jupiter-in-10th-house-career` | 55 | 26 | 47% | 65 |
| `/learn/career-during-sade-sati` | 40 | 23 | 57% | 221 |
| `/learn/rahu-mahadasha-ketu-antardasha` | 41 | 19 | 46% | 134 |
| `/learn/10th-lord-in-6th-house-career` | 31 | 19 | 61% | 146 |
| `/learn/debilitated-sun-career` | 28 | 18 | 64% | 98 |
| `/learn/sade-sati` | 28 | 12 | 43% | 231 |
| `/learn/gochar-2026-planetary-transits` (not in top 10; `ga4.json`) | 44 | 9 | **20%** | — |

| Landing group (W, `ga4.json`, folded) | Sessions | Engaged | Rate |
|---|---|---|---|
| `/learn/*` | 831 | 287 | 35% |
| `/muhurat*` | 67 | 45 | 67% |
| `/` | 64 | 37 | 58% |
| tools and other | 150 | 60 | 40% |

`/learn/*` is **75%** of W sessions (831 of 1,112). The page with the most impressions (gochar-2026) holds the worst attention among the busy ones: 9 of 44 sessions engaged, and its Direct sessions are 23 of the 44.

**Tool funnel visible (W, `ga4-events.json`):** 56 `kundli_generated`, 107 `ask_answered`, 47 `muhurat_searched`, 8 `matching_completed`, 6 `numerology_completed`, 5 `dosha_check_completed`, 31 `cta_click`, 17 `share`, `subscribe_completed` **0**, `tool_error` 1; 211 `tool_submitted` (per-tool split unregistered).

**Server-side vs GA4 kundli ratio (#1068/#1272): not computable.** The GA4 events window starts 2026-11-15; `kundli-submissions.json` `non_probe_dates` begin 2026-11-24 and the collector's `window.from` is 2026-11-18. For information only: the server's `fresh_generations` is 66 over 2026-11-18 → 2026-12-15 and `non_probe` is 55 over the 22 listed days; neither is a ratio against GA4's 56.

`cta_click` top paths (31 total): `/learn/name-numerology-explained/` → `/numerology` 4; `/learn/chronic-health-issues-kundli/` → `/` 3; `/learn/sade-sati/` → `/kundli` 3 (+2 to `/sade-sati-check`).

### 4.3 Lever 3 — Errors

| Route / check | Window | Count | Tracked by |
|---|---|---|---|
| LLM fallbacks (`llm-usage.json`) | 2026-12-09 → 12-15, 7 d | **0** | n/a |
| HTTP 5xx by route (same window; 7 of 7 days recorded) | same | **0** | n/a |
| `verify-production` failures, latest 100 runs (read 2026-12-15) | 93 success, **4 failure**, 3 cancelled | 4 | #341 (3 of 4); the 4th is not tracked |
| `tool_error` GA4 events | W | 1 | #1411/#1416 timers |

**`verify-production` failure cause: now determined** (read from the logs this run; earlier reports said "not determined"):

| Run | Date | Failed step and message | Class |
|---|---|---|---|
| 48868311028 | 2026-12-11 | Wait for the deploy: `/health never reported build_sha 51ec5c4 within ~12 min (last seen: f5aa26a)` | deploy wait; 3 app-code commits within 2 min |
| 48460296281 | 2026-12-10 | same, last seen `c940d07`, which landed 28 s after the dispatched SHA | superseded by the next merge |
| 48153434043 | 2026-12-08 | same, last seen `c0a04ed`, 57 s after the dispatched SHA | superseded by the next merge |
| 46356903707 | 2026-11-30 | step `#216/#218 rule sources cite a book the repo holds`: `could not reach the natal reading (HTTP 400)` | **different shape**, not a deploy gate, no open issue |

Three of four are #341's second shape. I cannot see Cloud Build from this credential, so for the 12-11 run I do not say whether the build was superseded or took over 12 min. I recorded all of this on #341 (§8). The 11-30 HTTP 400 is one run in 100 and is not filed.

**LLM use, 7 days 2026-12-09 → 2026-12-15 (`llm-usage.json`; the last day is partial, generated 15:14Z):** 142 calls, 86 cache hits (**60%**), 56 misses; 453,877 input + 46,111 output tokens.

| Route | Calls | Hit rate | Tokens per call |
|---|---|---|---|
| natal | 72 | 75% | 6,650 |
| ask | 31 | **0%** | 2,000 |
| rashifal | 29 | 93% | 4,310 |
| dasha_deep_dive | 4 | 75% | 1,504 |
| today | 4 | 50% | 1,917 |
| matching | 2 | 0% | 1,947 |

**The two peaks in `llm-usage.json` are now explained** (I read `src/astro_ai/llm_stats.py` lines 765–787 this run). `peak_day_tokens` (17,339) is the cache-layer count and is **output-only**, because input is not knowable there since #473; the code comment says it "under-reads the 200k TPD ceiling by the whole input side". `peak_day_measured_tokens` is the provider-reported sum and is the one to read against a ceiling.

| Reading | Value | Date | Note |
|---|---|---|---|
| `peak_day_measured_tokens`, this file (generated 2026-12-15T15:14Z) | **150,258** | **2026-12-15, partial day** | 75% of the ~200,000 TPD figure in CLAUDE.md, with 0 fallbacks and 0 5xx |
| same field, `measurements/llm-usage.json` committed 2026-12-14T09:19Z | 78,798 | 2026-12-13 | roughly half |

Caveats: the ceiling is per model, and this sum spans models, so 75% is an upper bound on any one model's share, not a measurement of it. The file has no per-day route split, so I cannot say what produced 150k. `gh run list --workflow rashifal-generate.yml` shows runs on 2026-12-15 01:50Z and 2026-12-13 21:41Z and **none dated 2026-12-14** (UTC); a day that generated two days' rashifal is a hypothesis that fits, not a finding. Related open issue #567 (rashifal-generate margin vs GitHub cron lag). Not filed: one partial day with no fallback. **Next run: if a complete day shows more than 100,000 measured tokens, file it.**

### 4.4 Lever 4 — Search demand (partial: `--by query` covers 16% of W impressions)

| Theme / query (W) | Impr (P → W) | Pos | Clicks | Existing page |
|---|---|---|---|---|
| "rashifal" | 0 → 328 | 27.9 | 3 | **`/hi/rashifal`** serves it; no `/rashifal` row in the query-page export |
| "aaj ka rashifal" | 0 → 222 | 34.3 | 0 | `/hi/rashifal` |
| `/hi/rashifal` page (W, page mode) | 14 → 885 | 33.0 | 6 | **705 of the 885 W impressions are two days, 2026-12-11 (347) and 12-12 (358)**; the 19 days before were 1–19 a day. The step held for a second day; persistence beyond that is unknown |
| "jupiter in 10th house" | 102 → 320 | 8.0 (P 10.5) | 1 | `jupiter-in-10th-house-career` |
| "guru in 10th house" | 71 → 122 | 8.1 | 0 | same page |
| "jupiter 10th house" | 8 → 71 | 9.5 | 0 | same page |
| "which mahadasha is best for career" | 28 → 75 | 8.4 | 0 | `rahu-mahadasha-career-problems` (not `vimshottari-dasha-explained`) |
| "7th house lord saturn in 12th house spouse", "7th lord" | 0 → 73, 0 → 54 | 8.3, 7.1 | 0 | `7th-lord-placement-marriage-guide` |
| "aries sade sati start and end date" | 0 → 53 | 10.2 | 0 | `sade-sati` |
| "rahu mahadasha ketu antardasha" | 433 → 102 | 8.4 (P 6.8) | 2 (P 14) | the falling page (#1791) |
| "sun debilitated in which sign" and variant | 276 → 146, 126 → 67 | 7.0, 5.9 | 1, 0 | `debilitated-sun-career` |
| "yes" | 88 → 119 | 3.4 | 0 | gochar-2026 (74 of the visible impressions in one row). A non-topical query inflating the page |

**The site-level position jump is a mix effect, not decay** (`gsc-page-daily.json`, impression-weighted): 2026-12-11 all pages **11.1**, excluding `/hi/rashifal` **6.7**; 2026-12-12 **10.2** vs **6.5**; 2026-12-10 was 6.8 vs 6.5. Anyone reading `gsc-daily.json` alone would have read the last two days as a collapse.

**Pages that lost ground** (P → W, `gsc-trend-page.json`, prior impressions ≥ 200 and position worse by ≥ 2): `/learn/sade-sati/` 6.6 → 12.0 (impr 2,100 → 2,211; visibility held, rank fell); `/learn/vimshottari-dasha-explained/` 7.1 → 11.3 (365 → 416). **Largest impression losses:** rahu-ketu −63.1% (3,986 → 1,472; clicks 67 → 28); debilitated-sun −28.0% (2,740 → 1,974, clicks flat at 17); `/festivals` −25.8% (298 → 221, pos 28.4); `/learn/pushya-nakshatra/` and others small. `sade-sati` daily position (`gsc-page-daily.json`): **7.4** over 11-15 → 11-26 (748 impr), **25.6** over 11-27 → 11-30 (483 impr), **8.7** over 12-01 → 12-12 (980 impr). The W average of 12.0 is mostly the four-day collapse; the page has not returned to P's 6.6 (#1748 closed, #1809 shipped 12-11).

### 4.5 Lever 5 — Content opportunities (dates from `festival_registry.py`, read 2026-12-15; production `curl` 2026-12-15)

| Date | Festival (registry) | Existing page (production) | Index status (`index-status.json`) |
|---|---|---|---|
| 2026-12-20 | Gita Jayanti | `/learn/gita-jayanti-2026/` 200, in sitemap | **"URL is unknown to Google"** (page changed 2026-12-14), **5 days before the date** |
| 2026-12-23 | Dattatreya Jayanti | `/learn/dattatreya-jayanti-2026/` 200, in sitemap | **"URL is unknown to Google"** (changed 12-14), 8 days before |
| 2027-01-15 | Makar Sankranti and Pongal (both on 2027-01-15 in the registry; Pongal has no separate article) | `/learn/makar-sankranti-2027/` 200 | **"Discovered - currently not indexed"**, 31 days before |
| 2027-02-11 | Vasant Panchami | `vasant-panchami-2027` | Submitted and indexed, last crawl 2026-12-12 |

This corrects the 2026-12-14 report, which said no page existed for Gita Jayanti and Dattatreya Jayanti: both pages were deployed on 2026-12-14. The issue now is indexing, not content, and #1749/#1636 already carry it (the Search Console Request-indexing act is human-only). **Demand is not measured:** no query in the 16% export names Gita Jayanti, Dattatreya, Vivah Panchami, Makar Sankranti or Pongal. Time-bound pages already live and unknown to Google: `gita-jayanti-2026`, `dattatreya-jayanti-2026`, `ganesh-chaturthi-2027`, `diwali-2027`, `guru-purnima-2027`, `raksha-bandhan-2027`, `ganga-dussehra-2027`, `devshayani-ekadashi-2027` (all "URL is unknown to Google"); only the first two have a date inside 8 weeks.

**Annual pages whose year is ending:** `gochar-2026-planetary-transits` (5,819 impr, pos 4.0, 25 clicks) is the site's top page. Its successor `/learn/gochar-2027-planetary-transits/` has **no row in `gsc-all.json`** (0 impressions in W). `karva-chauth-2026` and `diwali-muhurat-2026` are past their dates; `/learn/diwali-muhurat-2026/` fell 74 → 4 impressions (P → W).

### 4.6 Lever 6 — Index status (`measure/index-status.json`, captured 2026-12-15T15:40Z)

| Count | Value |
|---|---|
| URLs inspected | 231 of 231, 0 errors, quota 231 of 2,000 |
| Indexed | 189 |
| Not indexed | **42**: 21 crawled-not-indexed, 15 unknown to Google, 6 discovered-not-indexed |
| Changed after Google's last crawl (`stale`) | **112** |
| Canonical mismatch / blocked | 0 / 0 |

**14 crawled-not-indexed pages lost their impressions: 377 → 3 (P → W), and in every one of the 14 the page was changed after Google's last crawl.** Posted once on #1898; the pages are `ashwini-nakshatra` (96 → 0), `rohini-nakshatra` (44 → 0), `vivah-muhurat-2027` (43 → 0), `dhana-yoga-wealth-combinations` (33 → 0), `marriage-delayed` (21 → 2), `santan-prapti-children-in-kundli` (18 → 0), `rahu-remedies` (18 → 0), `/muhurat/business` (17 → 1), `chandra-moon-in-vedic-astrology` (17 → 0), `marriage-timing-kundli` (16 → 0), `punarvasu-nakshatra` (16 → 0), `ketu-remedies` (16 → 0), `surya-sun-in-vedic-astrology` (12 → 0), `hasta-nakshatra` (10 → 0). It is 1.4% of P impressions, so small in traffic. It does not show that a recrawl restores them: "crawled, not indexed" can be a quality verdict.

**Stale pages with the most W impressions** (indexed, changed after the last crawl): `sade-sati` 2,211 (crawled 12-10, changed 12-11); `saturn-in-10th-house-career` 1,137 (crawled 11-04, changed 11-27); `rahu-in-vedic-astrology` 770 (11-11, changed 11-14); `vimshottari-dasha-explained` 416 (10-24, changed 11-17); `mars-remedies` 232 (11-09, changed 11-27); `krittika-nakshatra` 127. For these, W position reflects the copy Google last saw. `rahu-mahadasha-ketu-antardasha` is **not** stale: crawled 2026-12-11, changed 11-16, so its fall (3,986 → 1,472) is on the current copy; its daily series dropped to 11, 4, 5, 3 impressions on 11-16 → 11-19 and has sat at 53–80 a day since 11-20.

### 4.7 Lever 6b — The five exports wired 2026-12-08

| Export | W reading |
|---|---|
| `gsc-query-page.json` (16% coverage) | serving page beside each top query: used in §4.4 |
| `gsc-page-daily.json` (100% coverage, 126 pages) | #1600 split at its 2026-11-29 deploy (§2b); the `/hi/rashifal` step; the mix-effect check; sade-sati daily position |
| `ga4-page-locations.json` | 449 of 5,383 events (8.3%) carry a query string; `q` **137** (all `/ask`), `city` **27**, `email` 0, `token` 0. W starts before the #1773 deploy (2026-12-09), so `q` is not a miss for #1771 |
| `ga4-journeys.json` | 132 landing × event rows, 52 landings. `tool`, `event_type`, `mode` splits HTTP 400 (unregistered, #1834). `scroll` rows now exist (#1855) |
| `ga4-cohorts.json` | automated share of Direct: ≥ 148 of 402 (36.8%), a lower bound. No P-window cohort file, so Direct growth net of automation is **not computable** (#1364) |

**Short-stay landings, classed** (W; `ga4.json` engaged counts and `ga4-journeys.json` `scroll` sessions):

| Landing | Sessions | Engaged | `scroll` sessions | Class |
|---|---|---|---|---|
| `/learn/gochar-2026-planetary-transits/` | 44 (Direct 23, Organic 21) | 9 | 1 | Direct half is automated-looking; Organic 8 of 21 engaged (38%) is a real-reader signal. Cannot class the Organic remainder as broken vs bad-intent: `scroll` is 90% depth, not first-screen visibility |
| `/learn/planets-in-7th-house-marriage/` | 36 (Direct 20, Organic 16) | 9 | 2 | Direct 2 of 20 engaged (automated-looking); Organic 7 of 16 (44%) real |
| `/learn/shukra-venus-in-vedic-astrology/` | 18 (Direct 14, Organic 4) | **0** | 0 | the 4 Organic sessions at 0 engaged are not explained by bot cohorts; cannot class without a first-screen measure |

For contrast, `career-during-sade-sati` has 16 `scroll` sessions of 40 and `griha-pravesh` 20 of 49. The comparison is posted once on #1638 (§8).

---

## 5. Decay and CTR outliers

| Finding | Comparison that makes it one | Tracked |
|---|---|---|
| rahu-mahadasha-ketu-antardasha lost ground | 3,986 → 1,472 impr (−63.1%), clicks 67 → 28, pos 6.4 → 7.4 (P → W); crawled 12-11 so the copy is current | #1791 open |
| sade-sati fell out of the band's top | pos 6.6 → 12.0; daily 7.4 → 25.6 (11-27 → 11-30) → 8.7 (12-01 → 12-12) | #1748 closed; not back to P's level |
| vimshottari-dasha-explained | pos 7.1 → 11.3; page changed 11-17, not recrawled since 10-24 | #1898 (stale-crawl cause) |
| 14 crawled-not-indexed pages lost all impressions | 377 → 3 (P → W) | #1898 (comment posted today), #1636 for one page |
| gochar-2026 low CTR at pos 4.0 | 0.43% vs band 1.34%; 0.63% → 0.27% across the 11-29 deploy | #1600 (pending, tracking to MISS) |
| Direct engaged sessions down | 67 → 46 (−31.3%) while Direct sessions +44.6% | #1364 open |
| Returning share down | 12.7% → 9.7% (−3.0 pp, user-days) | none; second consecutive read lower (prior report −3.3 pp on a one-day-shifted window). Retention lever: #1861 is the first step to read whether anyone signs in |
| `/hi/rashifal` impressions step | 8–19 a day → 347 and 358 (12-11, 12-12) at pos ~30 | none; a rise, not decay, listed because it moves the site average |

---

## 6. Measurement gaps (this report vs `measurements/2026-12-12.md`, `2026-12-13.md`, `2026-12-14.md`)

| Gap | In all three prior reports? | Open issue | Action |
|---|---|---|---|
| Per-tool funnel (`tool`, `event_type`, `mode` unregistered; owner step) | yes | **#1834** open | covered |
| Direct net of automation vs P | yes | **#1364** open | covered |
| Broken page vs bad-intent query (first-screen visibility) | yes | #1638 is **CLOSED** by the API though its 12-13 comment says it stays open | **not filed**: comment posted on #1638 with the first `scroll` read and the state mismatch; the owner of the loop should reopen it or file the remainder |
| `login` event | partly | **#1861** merged today | covered; pending note posted |
| `kundli_generated` vs server fresh generations | yes | #1272 closed (delivered), #1068 pending 12-18 | covered; not computable this run |
| Seasonal vs structural growth | yes | none | **not filed:** no work item can produce a year-earlier window |
| `peak_day_tokens` vs `peak_day_measured_tokens` | 12-14 only | none | **resolved by reading the code** (§4.3); not a gap any more |
| `verify-production` failure cause | 12-12, 12-13, 12-14 | **#341** open | **resolved** to a class (§4.3) and recorded on #341; the HTTP 400 of 2026-11-30 is a single run and is not filed |
| Whether 150k measured tokens on 2026-12-15 is one rashifal run or two | new | #567 related | one partial day; re-read next run (threshold stated in §4.3) |
| Demand for Gita Jayanti / Dattatreya / Makar Sankranti | yes | #1749 open | covered; the 16% query view shows none |

**Issues filed this run: 0.** The two gaps that met "in all three reports and no open issue" (verify-production cause; first-screen visibility) were resolved or already tracked as above.

---

## 7. What I could not determine

| Item | The one measurement that settles it |
|---|---|
| Which single band query reached the top 5 | not available: 84% of W impressions are hidden by Google |
| Gochar-2026 CTR net of the non-topical "yes" impressions | a non-anonymised query export; the 16% view shows only 435 of the page's 5,819 impressions |
| Whether Direct growth is positive net of automation | a P-window `ga4-cohorts.json` (#1364) |
| Broken page vs bad-intent for Shukra (4 Organic sessions, 0 engaged) | first-screen visibility per page; `scroll` is depth only |
| Per-tool funnel and #1226's "6 of 9" | register `tool`, `event_type`, `mode` in GA4 Admin (#1834, owner step) |
| `kundli_generated` ÷ server generations | a GA4 events window starting on or after 2026-11-24 (non-probe days only) |
| Whether `city=` events in W are residue or an incomplete #1066 fix | the first window starting on or after 2026-11-15 (scored 2026-12-16) |
| Whether the `/hi/rashifal` step persists past two days | two more days of `gsc-page-daily.json` |
| What produced 150,258 measured tokens on 2026-12-15, and whether one model is near its ceiling | a per-day-by-route and per-model split in `llm-usage.json`; a complete 2026-12-15 day |
| Whether the 12-11 `verify-production` deploy was superseded or slow | Cloud Build history (not readable from this credential) |
| Seasonal share of the +52.7% impression growth | a year-earlier window; none exists |
| Whether a recrawl restores the 14 crawled-not-indexed pages | the next capture after Request-indexing on them |
| Whether #1809 moved sade-sati | the clean window for #1809's own deploy (2026-12-11), scoreable from 2027-01-11 |
| Whether `signins.json` exists | the first `agent-measure` run after 2026-12-15T14:10Z |

---

## 8. Actions taken this run

| Where | What | Why |
|---|---|---|
| #1861 | one pending note, "scoreable from 2027-01-15" | closed today with a thesis and metric; presence half reads on the next run |
| #341 | one comment (edited once in place to correct the 12-11 row, which first said the next commit was a deploy; it was `d6f59010`, measurements-only) | three more failures at the deploy wait, causes now read from the logs |
| #1898 | one comment with the 14-page table | same stale-crawl pattern, ranked by P impressions |
| #1638 | one comment (edited once in place: Direct is 23 of gochar's 44, not 20) | first `scroll` read; the issue reads CLOSED while saying it stays open |
| `/tmp/analyst-timers.txt` | 25 lines, `target=issue:<n> key=score-<n> due=<date> action=measure:<n>` | every pending issue, idempotent per key |
| Issues filed | 0 | see §6 |
