# Analyst report — 2026-12-14

**Window W = 2026-11-14 → 2026-12-11** (28 days, last 3 days excluded; GSC lags 2–3 days, GA4 24–48 h). **Previous window P = 2026-10-17 → 2026-11-13.** Every number below was read this run from the `/tmp` exports, from `git log origin/main`, from `gh`, or from issue comments I read this run (marked "comment"). Nothing is carried from `BACKLOG.md` or memory.

**Coverage (read before any figure):**

| Export | Coverage | Note |
|---|---|---|
| GSC `--by page` (`gsc-all.json`, `gsc-band.json`, `gsc-trend-page.json`) | 100% of 41,599 W impressions, not truncated | `--band` printed 88 of 124 pages = 28,489 impressions (68%) |
| GSC `--by query` (`gsc-trend-query.json`, `gsc-query-page.json`) | **15%** of W impressions | Google withholds the rest. No conclusion about the whole band from it |
| GA4 landing × channel (`ga4.json`) | 1,116 of 1,117 sessions (100%), 133 landings (199 rows) | rows are landing × channel, so aggregate before ranking |
| GA4 cohorts (`ga4-cohorts.json`) | 101% of 1,117 sessions; lists the top 50 of 159 cohorts | zero-engagement is a flag, not a verdict |
| `ga4-trend.json` | W and P present, 4 channels each | users per channel must not be summed |

**This run:** 0 comments posted on issues (nothing came due; #835 was already scored once today and is not repeated), 0 issues filed, `/tmp/analyst-timers.txt` holds **24 lines**, one per issue still pending.

---

## 1. The 6–20 band against OBJECTIVE.md

OBJECTIVE: *move the 6–20 band into the top 5 on the ten highest-impression queries.* **The ten queries cannot be named**: the query export is 15% of impressions. Proxy used: the ten highest-impression pages in W (`gsc-all.json`, page mode, position = the page's average across its queries, not any one query's).

| # | Page (W) | Impr | Clicks | CTR | Pos W | Pos P | Top 5 (≤ 5.0)? |
|---|---|---|---|---|---|---|---|
| 1 | `/learn/gochar-2026-planetary-transits/` | 5,851 | 26 | 0.44% | 4.0 | 5.5 | **yes** (moved in) |
| 2 | `/learn/7th-lord-placement-marriage-guide/` | 4,103 | 60 | 1.46% | 6.9 | 7.3 | no |
| 3 | `/learn/jupiter-in-10th-house-career/` | 3,648 | 47 | 1.29% | 6.7 | 7.0 | no |
| 4 | `/learn/planets-in-7th-house-marriage/` | 2,332 | 17 | 0.73% | 6.7 | 6.5 | no |
| 5 | `/learn/sade-sati/` | 2,200 | 16 | 0.73% | **11.9** | 6.6 | no (moved away) |
| 6 | `/learn/debilitated-sun-career/` | 2,021 | 17 | 0.84% | 6.3 | 6.6 | no |
| 7 | `/learn/career-during-sade-sati/` | 1,616 | 37 | 2.29% | 5.3 | 5.5 | no (0.3 off) |
| 8 | `/learn/rahu-mahadasha-ketu-antardasha/` | 1,548 | 32 | 2.07% | 7.3 | 6.4 | no |
| 9 | `/learn/rahu-mahadasha-career-problems/` | 1,244 | 16 | 1.29% | 5.9 | 5.8 | no |
| 10 | `/learn/panch-mahapurush-yoga/` | 1,189 | 10 | 0.84% | 8.1 | 6.7 | no (moved away) |

**Result: 1 of 10 in the top 5**, and it is the year-bound, calendar-driven page (gochar-2026). Of the other nine, two moved away (sade-sati 6.6 → 11.9, panch-mahapurush 6.7 → 8.1), rahu-ketu slipped 0.9, and none crossed into the top 5.

| Band facts, W (`gsc-band.json`, page mode) | Value |
|---|---|
| Pages at position 6–20 | 88 emitted: 76 at 6–10, 12 at 11–20 |
| Band impressions / clicks | 28,489 (68% of W) / 387; weighted CTR **1.36%** |
| Site-wide W | 41,599 impressions, 552 clicks, 1.33% |
| Top by `band_opportunity` | 7th-lord 186.2, jupiter-10th 171.9, planets-in-7th 122.9, sade-sati 116.0, debilitated-sun 104.3, panch-mahapurush 61.3, rahu-ketu 60.9 |

**CTR outliers** (≥ 1,000 impressions, CTR under the band's weighted 1.36%; position is already good, so this is a title/description question, not content):

| Page (W) | Impr | CTR | Pos | Read |
|---|---|---|---|---|
| `/learn/gochar-2026-planetary-transits/` | 5,851 | **0.44%** | 4.0 | worst CTR at the best position; #1600 is the open bet on it |
| `/learn/planets-in-7th-house-marriage/` | 2,332 | 0.73% | 6.7 | #1643 landed 2026-12-01, inside W |
| `/learn/sade-sati/` | 2,200 | 0.73% | 11.9 | position fell too |
| `/learn/debilitated-sun-career/` | 2,021 | 0.84% | 6.3 | 480 impressions on "which sign" at 0 clicks was #835's premise (scored MISS today) |
| `/learn/panch-mahapurush-yoga/` | 1,189 | 0.84% | 8.1 | |

---

## 2. Scores — issues closed in the last 45 days with a `thesis:` and `metric:`

**Rule applied:** a window is clean only when it starts on or after the deploy. W starts 2026-11-14, so anything deployed on 2026-11-15 or later is **pending**, and a pending issue gets one note and a timer. Of 400 closed issues since 2026-10-30 (read this run), 57 carry a metric that mentions a traffic or engagement quantity. The rest are deterministic fixes ("no GSC claim made") and are not scored from GA4/GSC.

### 2a. Already scored (comments read this run; nothing re-posted)

| Issue | Verdict (first line of the analyst comment) | Scored |
|---|---|---|
| #835 debilitated-sun FAQ | **MISS on the clicks bar; position held** | 2026-12-14 |
| #518 learn → tool links | **MISS on the secondary target**, primary click metric unmeasured | 2026-12-07 |
| #426 sade-sati Saturn dates | **MISS on guard (b)** | 2026-12-03 |
| #528 `/ask` question in URL | MET on the stated metric; **thesis NOT met** (130 events still carried the question) | 2026-12-10 |
| #508 `/matching` title | INCONCLUSIVE: the ranking gain it started from is gone | 2026-12-04 |
| #685 sade-sati title | INCONCLUSIVE and not a pass | 2026-12-04 |
| #553 panch-mahapurush | HIT on the number, weakly attributable | 2026-12-01 |
| #570 `cta_click` | HIT on presence; the "received a click" denominator is unmeasured | 2026-12-04 |
| #735 admin analytics | MET | 2026-12-12 |
| #1115, #1217, #1277, #1408, #1641 | MET (instrumentation present) | 2026-11-26 … 2026-12-12 |
| #843, #1178 | not scoreable from GA4/GSC | 2026-11-17, 2026-11-19 |
| #1400 | delivered; 6 of 10 re-crawled | 2026-11-26 |

**The misses are the finding.** #835, #518, #426, #685, #508 and #528 are six content or SEO ships whose stated thesis did not hold or could not be shown. Only #553 is a traffic hit, and it is weakly attributable.

### 2b. Pending — one note already posted, timer set (24 lines in `/tmp/analyst-timers.txt`)

| Issue | Scoreable from | What W already says (not a score) |
|---|---|---|
| #1066 `city=` in page_location | 2026-12-16 | `ga4-page-locations.json`, W: `city` = **31 events** (30 on `/panchang`, 1 on `/muhurat`). W starts 2026-11-14, the day before the 2026-11-15 deploy, so it cannot tell residue from an incomplete fix |
| #1093 `email=` in page_location | 2026-12-16 | W: `email` = 0, `token` = 0. Consistent with the fix; formal score waits for the 12-16 window |
| #1073 jupiter-in-10th | 2026-12-17 | W: 3,648 impr, 47 clicks, pos 6.7 (P: 1,791 / 16 / 7.0). The bar is the 46 jupiter+10th query rows, which the 15% query export cannot show whole |
| #1074 `/panchang/{date}` titles | 2026-12-17 | floor at risk (comment): dated panchang rows are 1–3 impressions each in W |
| #1075 rahu-ketu effects/remedies | 2026-12-17 | **Page lost ground**: 1,548 impr, 32 clicks, pos 7.3 vs P 3,910 / 62 / 6.4. Open decay issue #1791 |
| #1068, #1071, #1072 | 2026-12-18 | #1071: `gochar-2027` is "Submitted and indexed", last crawl 2026-12-13, **0 impressions in W** (index-status). #1072: query "which mahadasha is best for career" 74 impr, pos 8.4, 0 clicks, served by `rahu-mahadasha-career-problems` (the issue targets `vimshottari-dasha-explained`) |
| #1226, #1229 | 2026-12-19 | See 2c |
| #1065 index status | 2026-12-20 | 228 URLs inspected, 41 not indexed (index-status.json 2026-12-14) |
| #1322, #1325, #1336, #1017 (muhurat) | 2026-12-22 / 2026-12-26 | `/muhurat/griha-pravesh` W: 1,138 impr, 34 clicks, **2.99%**, pos **6.6**; bar is pos ≤ 5.0 and CTR ≥ 5.9%. Organic bounce 25% vs bar ≤ 20% (44 sessions). Not at the bar. Not clean (deploy 2026-11-21) |
| #1411, #1416 | 2026-12-24 | `tool_error` count in W = 1 (`ga4-events.json`); per-tool split unregistered |
| #1070 | 2026-12-25 | `ga4-journeys.json` exists; tool split unavailable (HTTP 400, dimension unregistered) |
| **#1600 gochar-2026 CTR** | **2026-12-30** | **Pre-read, not a score:** from `gsc-page-daily.json`, the 15 days before the 2026-11-29 deploy: 2,774 impr, 17 clicks, **0.61%**; the 13 days from it: 3,077 impr, 9 clicks, **0.29%**. Bar is ≥ 1.5% at position within ±1.5 of 4.7. Position 4.0 held, CTR fell. **Tracking toward a MISS**; the seasonal confound (a transit page's query mix shifts) is unmeasured |
| #1606, #1639, #1690, #1571, #1771 | 2026-12-30 … 2027-02-28 | not yet readable |

### 2c. Presence tests that W already answers (the #1217 precedent: a presence test needs no clean window; scored on the due date, not re-posted now)

| Issue | Metric | W reading (`ga4-events.json`, 2026-11-14 → 2026-12-11; deploy 2026-11-18) |
|---|---|---|
| #1229 | `login`, `language_switched`, `share` each non-zero | `share` **16**, `language_switched` **3**, **`login` absent from all 22 event names** (not truncated); `subscribe_completed` = 0. Two of three present; `login` is tracked by #1861 |
| #1226 | `tool_submitted` for ≥ 6 of 9 tools | total **205**, but the `tool` split is **unregistered** (HTTP 400), so "6 of 9" cannot be read. Tracked by #1834 |

---

## 3. Confounds — named before any delta

| Confound | Evidence this run |
|---|---|
| **Concurrent ships** | 539 commits on `origin/main` since 2026-11-14. Ranking-page content commits in W: #1440 (7th-house pair, 11-24), #1602 (gochar-2026 title, 11-29), #1643 (7th-lord and planets-in-7th leads, 12-01), #1647 (Mangal/Shukra/Rahu titles, 12-01), #1693 (links to four stalled pages, 12-04), #1809 (sade-sati H2, 12-11). Three or more landed in one fortnight, so no site-level movement is attributed to one of them |
| **Site-wide lift, not one ship** | `gsc-page-daily.json`: impressions per day before vs from 2026-11-24 — 7th-lord 43 → 207 (clicks/day 0.67 → 3.0); jupiter-in-10th **69 → 164**, a page #1440 did **not** touch. A 2.4× step on an untouched page says the lift is mostly Google-side, so #1440 is not credited |
| **Seasonality** | No year-earlier window exists for this property. The gochar page is year-bound; the festival pages are calendar-driven |
| **Was the page working** | Short-stay landings are not engagement. `/learn/shukra-venus-in-vedic-astrology/`: 17 sessions, **0 engaged** (13 Direct, 4 Organic). `planets-in-7th-house-marriage`: Direct 17 sessions, 1 engaged. See §4.7 |
| **Automated traffic** | `ga4-cohorts.json`: Direct = 397 sessions at 12.1% engaged; **141 of them (35.5%)** sit in two cohorts of ≥ 20 sessions with 0% engagement (Chrome desktop Singapore 115). That is a lower bound |
| **Deploy lag** | `verify-production`: the latest 100 runs hold 4 failures (§4.3) |
| **Sample size** | 552 clicks in W; most single-page deltas are tens of clicks, which is noise. #1074's floor is at risk |

---

## 4. The owner's levers

### 4.1 Lever 1 — Growth (W vs P)

| Metric | W | P | Change | Source |
|---|---|---|---|---|
| GA4 sessions | 1,117 | 711 | **+57.1%** | `ga4-trend.json` |
| GA4 active users | 922 | 591 | +56.0% | same |
| GA4 new users | 926 | 582 | +59.1% | same |
| Engaged sessions | 439 | 311 | +41.2% | same |
| GSC impressions (page rows) | 41,723 | 26,884 | +55.2% | `gsc-trend-page.json` (rows sum, 100% coverage) |
| GSC clicks | 552 | 357 | +54.6% | same |
| Returning share (user-days) | 9.7% (99 / 1,020) | 13.0% (87 / 670) | **−3.3 pp** | `ga4-trend.json`, both status ok, ≥ 50 user-days each → **down** |
| Organic Search sessions | 712 | 426 | **+67.1%** | by channel |
| Direct sessions | 397 | 271 | +46.5% | engaged sessions **48 vs 66 (−27.3%)** |
| AI Assistant sessions | 6 | 10 | −40.0% | |

**Which pages drive it** (impressions P → W, `gsc-trend-page.json`): gochar-2026 1,863 → 5,851; 7th-lord 1,457 → 4,103 (clicks 15 → 60); jupiter-in-10th 1,791 → 3,648 (clicks 16 → 47); planets-in-7th 1,090 → 2,332; griha-pravesh 351 → 1,138; saturn-in-10th 340 → 1,117 (clicks 4 → 25).

**Weekly shape (W, `gsc-daily.json` + `ga4-daily.json`):**

| Week from | GSC impr | GSC clicks | GA4 sessions |
|---|---|---|---|
| 2026-11-14 | 6,780 | 85 | 207 |
| 2026-11-21 | 10,154 | 151 | 243 |
| 2026-11-28 | 11,490 | 139 | 269 |
| 2026-12-05 | 13,175 | 177 | 400 |

Rising every week, with no single spike; this reads as structural, but I cannot rule out a seasonal share without a year-earlier window.

**Days named from `ga4-anomalies.json`:** `spikes` is empty. Six `watch` days (median 37 active users, watch bar 47):

| Date | Active users | Source and landing | Read |
|---|---|---|---|
| 2026-12-05 | 62 | google/organic, jupiter-in-10th | MIXED: 15 of 45 sessions zero-engagement (Chrome desktop Singapore 8, Indonesia 3, Vietnam 2) |
| 2026-12-08 | 60 | (direct), planets-in-7th | MIXED: 20 of 55 zero-engagement (Singapore 8, US 7, China 3) |
| 2026-12-06 | 52 | google/organic, saturn-in-10th | real readers (37% engaged, 93.6 s) |
| 2026-12-11 | 52 | google/organic, 7th-lord | MIXED: **30 of 48** zero-engagement, Singapore 16 |
| 2026-11-15 | 51 | google/organic, rahu-ketu | real readers (30% engaged, 52.9 s) |
| 2026-11-28 | 48 | (direct), `/matching` | MIXED: 20 of 41 zero-engagement, Singapore 17 |

Discover: `gsc-discover.json` W = 0 clicks, 0 impressions on every day, so none of these is Discover. **The Singapore Chrome-desktop zero-engagement cohort is automated traffic, reported as such and not as growth.** Four of six watch days carry it.

**Internal-traffic leak check:** `admin_sessions` = 0 on all 28 days (must be 0 from 2026-11-12). No leak.

**Seasonal vs structural:** structural direction is plausible (growth in each of four consecutive weeks, mostly Organic Search, up 67.1%), but *not determined*; one more window is not a year-earlier window.

### 4.2 Lever 2 — Where time is spent (`verify-first.json`, `ga4.json`, W)

| Page (landing, folded) | Sessions | Engaged | Engaged rate | Avg engaged seconds / engaged session |
|---|---|---|---|---|
| `/` | 67 | 40 | 60% | 225 s (verify-first) |
| `/muhurat/griha-pravesh` | 50 | 36 | 72% | 68 s |
| `/learn/7th-lord-placement-marriage-guide` | 75 | 29 | 39% | 80 s |
| `/learn/jupiter-in-10th-house-career` | 54 | 25 | 46% | 64 s |
| `/learn/career-during-sade-sati` | 41 | 23 | 56% | 216 s |
| `/learn/rahu-mahadasha-ketu-antardasha` | 50 | 23 | 46% | 126 s |
| `/learn/gochar-2026-planetary-transits` | 46 | 12 | **26%** | **25 s** |

| Landing group (W, `ga4.json`) | Sessions | Engaged | Rate |
|---|---|---|---|
| `/learn/*` | 830 | 292 | 35% |
| `/muhurat*` | 70 | 48 | 69% |
| `/` | 67 | 40 | 60% |
| tools and other | 149 | 59 | 40% |

Sessions landing on `/learn/*` are **74%** of W (830 of 1,117). The page with the most impressions (gochar-2026, 5,851) holds the worst attention: 26% engaged, 25 s.

**Tool funnel visible (W, `ga4-events.json`):** 55 `kundli_generated`, 109 `ask_answered`, 45 `muhurat_searched`, 8 `matching_completed`, 6 `numerology_completed`, 5 `dosha_check_completed`, 30 `cta_click`, `subscribe_completed` **0**, 1 `tool_error`. Server-side fresh kundlis, `measure/kundli-submissions.json`, 2026-11-24 → 2026-12-13 (20 days, all non-probe): 49 non-probe generations. **The ratio against GA4 `kundli_generated` is not computable:** the GA4 events window starts 2026-11-14, before the collector's `window.from` of 2026-11-17 and before the first `non_probe_dates` entry (2026-11-24).

`cta_click` top paths (30 total): `/learn/name-numerology-explained/` → `/numerology` 4; `/learn/chronic-health-issues-kundli/` → `/` 3; `/learn/sade-sati/` → `/kundli` 3 (+2 to `/sade-sati-check`).

### 4.3 Lever 3 — Errors

| Route / check | W or window | Count | Tracked by |
|---|---|---|---|
| LLM fallbacks (`llm-usage.json`, 2026-12-08 → 12-14, 7 d) | 7 d | **0** | n/a |
| HTTP 5xx by route (same window; 7 of 7 days recorded) | 7 d | **0** | n/a |
| `verify-production` failures, latest 100 runs | up to 2026-12-14 | **4** (latest failure dates 2026-12-11, 12-10, 12-08, 11-30) | none |
| `tool_error` GA4 events, W | W | 1 | #1411/#1416 timers |

LLM use, 7 days 2026-12-08 → 2026-12-14: 123 calls, 79 cache hits (**64%**), 44 misses; 276,243 input + 26,834 output tokens.

| Route | Calls | Hit rate | Tokens per call |
|---|---|---|---|
| natal | 62 | 77% | 6,638 |
| rashifal | 29 | 100% | 4,249 |
| ask | 27 | **0%** | 2,008 |
| today | 4 | 50% | 1,917 |
| matching | 1 | 0% | 2,010 |

**Not determined:** the two peaks in `llm-usage.json` disagree: `peak_day_tokens` = 9,881 vs `peak_day_measured_tokens` = 78,798 (both 2026-12-13). Against the ~200,000 TPD ceiling, one is 5% and the other 39%. I did not read the script that writes them. Second report this has appeared in; it reaches three on the next, and then it files.

**`verify-production` failure cause: not determined.** I read the log of run 48868311028 (2026-12-11 20:23Z); the matched lines are the workflow's own script source, not a recorded error, so I will not name a cause. The workflow header names the deploy-lag path (`/health` not reporting `build_sha` within ~12 min) as a candidate; that is a candidate, not a finding.

### 4.4 Lever 4 — Search demand (partial: `--by query` covers 15% of W impressions)

| Theme / query (W) | Impr (P → W) | Pos | Clicks | Existing page |
|---|---|---|---|---|
| "rashifal" | 0 → 180 | 31.1 | 3 | **`/hi/rashifal`** serves it (168 impr, pos 32.6); `/rashifal` shows 12 impr at 9.9. Existing page ranks, on the wrong language variant |
| "aaj ka rashifal" | 0 → 124 | 37.2 | 0 | `/hi/rashifal` |
| `/hi/rashifal` page (W) | 14 → 527 | 36.1 | 5 | **347 of the 527 impressions are one day, 2026-12-11** (the 19 days before it were 8–19 a day). A one-day step; persistence unknown |
| "jupiter in 10th house" | 98 → 310 | 8.1 | 1 | `jupiter-in-10th-house-career` (top query) |
| "guru in 10th house" | 71 → 118 | 8.2 | 0 | same family |
| "which mahadasha is best for career" | 27 → 74 | 8.4 | 0 | `rahu-mahadasha-career-problems` |
| "aries sade sati start and end date" | 0 → 52 | 10.2 | 0 | `sade-sati` |
| "7th lord", "7th house lord saturn in 12th house spouse" | 0 → 52, 0 → 64 | 7.2, 8.4 | 0 | 7th-lord and planets-in-7th pages |
| "sun mahadasha" | 12 → 44 | 11.1 (was 7.6) | 0 | `sun-mahadasha` |
| "sade sati" (the head term) | n/a | **26.5** | 1 | `sade-sati`; only 15 impressions visible |
| "rahu mahadasha ketu antardasha" | 418 → 116 | 7.7 | 3 | the falling page; #1791 |
| "yes" | 76 → 130 | 3.5 | 0 | 82 of the 130 on gochar-2026 at pos 3.4. A non-topical query inflating that page's impressions, so its 0.44% CTR is partly an artefact of junk impressions; **its true CTR is not determined** |

**Pages that lost ground** (P → W, `gsc-trend-page.json`, prior impressions ≥ 200 and position worse by ≥ 2): `/learn/sade-sati/` 6.6 → 11.9 (2,078 → 2,200 impressions, so visibility held and rank fell); `/learn/vimshottari-dasha-explained/` 7.1 → 11.1 (343 → 433). Largest impression losses: rahu-ketu −60.4% (3,910 → 1,548, clicks 62 → 32); debilitated-sun −24.7% (2,684 → 2,021, clicks flat at 17); `/festivals` −24.6% (293 → 221, position 30.3). `sade-sati` daily position (page-daily): 24.5–31.4 on 2026-11-28 → 11-30, then 7.5–10.7 from 12-01 → 12-11; the W average of 11.9 is mostly that three-day collapse.

### 4.5 Lever 5 — Content opportunities (dates from `festival_registry.py`, run 2026-12-14)

| Date | Festival (registry) | Existing page | Index status (`index-status.json`, 2026-12-14) |
|---|---|---|---|
| 2026-12-20 | Gita Jayanti (Mokshada Ekadashi) | **none found** under `templates/learn/` | n/a |
| 2026-12-23 | Dattatreya Jayanti (Margashirsha Purnima) | **none found** | n/a |
| 2027-01-15 | Makar Sankranti and Pongal (registry shows both on 2027-01-15; #1648 states the date moves within a day) | `makar-sankranti-2027` | **"Discovered - currently not indexed"**, never crawled, 31 days before the festival |
| 2027-02-11 | Vasant Panchami (outside the 8-week window; page exists) | `vasant-panchami-2027` | Submitted and indexed, crawled 2026-12-12 |

No query row in the 15% export mentions Gita Jayanti or Dattatreya Jayanti, so the *demand* for them is **not measured**, only the dates. `griha-pravesh` demand is visible in 2027 queries (e.g. "griha pravesh dates in january 2027 hindu panchang", 3 impr at pos 3, 0 clicks), served by `griha-pravesh-muhurat-2026-2027` (crawled-not-indexed per #1636).

**Annual pages whose year is ending:** `gochar-2026-planetary-transits` (5,851 impr, pos 4.0, 26 clicks) and `karva-chauth-2026`, `diwali-muhurat-2026`. The successor `gochar-2027` is indexed (crawled 2026-12-13) with **0** impressions in W. The year-ending page is the site's top page; the successor has no traffic yet.

### 4.6 Lever 6 — Index status (`measure/index-status.json`, captured 2026-12-14T09:43Z)

| Count | Value |
|---|---|
| URLs inspected | 228 of 228, 0 errors, quota 228 of 2,000 |
| Indexed | 187 |
| Not indexed | **41** (21 crawled-not-indexed, 11 unknown to Google, 9 discovered-not-indexed) |
| Changed after Google's last crawl (`stale`) | **111** |
| Canonical mismatch / blocked | 0 / 0 |

| Not-indexed pages of value | State | W impressions |
|---|---|---|
| `/learn/marriage-delayed/` | crawled, not indexed (crawl 2026-11-13) | 2 (P: 22) |
| `/muhurat/business` | crawled, not indexed (crawl 2026-07-31) | 1 (P: 17) |
| `/learn/vivah-muhurat-2027/` | crawled, not indexed (crawl 2026-10-01), changed 2026-12-13 | 0 (P: 44), **lost its impressions** |
| `/muhurat`, `/panchang` | discovered, not indexed | 0 |
| `/dasha` | URL unknown to Google | 0 (tracked by #1714) |
| `/learn/diwali-2027/`, `/learn/devshayani-ekadashi-2027/` | unknown to Google | 0 (new pages) |

**Stale pages with the most W impressions** (page changed after Google's last crawl): `planets-in-7th-house-marriage` 2,332 (crawled 2026-11-25, changed 2026-12-01); `sade-sati` 2,200 (crawled 12-10, changed 12-11); `saturn-in-10th-house-career` 1,117 (crawled 11-04, changed 11-27); `rahu-in-vedic-astrology` 771 (crawled 11-11, changed 11-14); `vimshottari-dasha-explained` 433 (crawled 10-24, changed 11-17). All five were changed after Google's last crawl (`stale_in_index`), so their W position reflects the page Google last saw, not the current copy.

### 4.7 Lever 6b — The five exports wired 2026-12-08

| Export | W reading |
|---|---|
| `gsc-query-page.json` (15% coverage) | serving page beside each top query: used in §4.4 |
| `gsc-page-daily.json` (100% coverage, 124 pages) | used to split #1600 at its 2026-11-29 deploy (§2b); #1440 step on an untouched page (§3); `/hi/rashifal` one-day jump |
| `ga4-page-locations.json` | 455 of 5,543 events (8.2%) carry a query string; `q` **139** (all on `/ask`), `city` **31**, `email` 0, `token` 0. W starts before the #1773 deploy (2026-12-09), so the `q` count is not a miss for #1771 |
| `ga4-journeys.json` | `tool`, `event_type`, `mode` splits all HTTP 400, unregistered. Landing × event rows are valid (131 rows, 51 landings) |
| `ga4-cohorts.json` | automated share of Direct: ≥ 141 of 397 (35.5%), a lower bound; no P-window cohort file, so Direct growth net of automation is **not computable** (#1364) |

**Short-stay landings, classed** (W, `ga4.json`, the engaged count is the evidence):

| Landing | Sessions | Engaged | Class |
|---|---|---|---|
| `/learn/shukra-venus-in-vedic-astrology/` | 17 (13 Direct, 4 Organic) | **0** | Direct share is automated-looking; the 4 Organic sessions at 0 engagement and 0 s are **not** explained by bot cohorts. **Cannot class as broken vs bad-intent without a first-screen measure** (#1638) |
| `/learn/planets-in-7th-house-marriage/` | 33 | 8 | Direct 17 → 1 engaged (automated-looking); Organic 16 → 7 engaged (44%) is a real reader signal |
| `/learn/gochar-2026-planetary-transits/` | 46 | 12 | 26% engaged, 25 s: a page that ranks at 4.0 for a seasonal query and is read for seconds |

---

## 5. Decay and CTR outliers

| Finding | Comparison that makes it one | Tracked |
|---|---|---|
| rahu-mahadasha-ketu-antardasha lost ground | 3,910 → 1,548 impr (−60.4%), clicks 62 → 32, pos 6.4 → 7.3 (P → W) | #1791 open |
| sade-sati fell out of the band's top | pos 6.6 → 11.9; daily position 24–31 on 2026-11-28 → 11-30 | #1748 per the prior report; **not re-read this run** |
| vimshottari-dasha-explained | pos 7.1 → 11.1 | no issue found |
| gochar-2026 low CTR at pos 4.0 | 0.44% vs band 1.36% | #1600 (pending, tracking to MISS) |
| Direct engaged sessions down | 66 → 48 (−27.3%) while Direct sessions +46.5% | #1364 open |
| Returning share down | 13.0% → 9.7% (−3.3 pp) | none; first read as a decline |

---

## 6. Measurement gaps (this report vs `measurements/2026-12-12.md`, `2026-12-13.md`, `2026-12-14.md`)

| Gap | In all three prior reports? | Open issue | Action |
|---|---|---|---|
| Per-tool funnel (`tool`, `event_type`, `mode` unregistered; owner step) | yes | **#1834** | covered |
| Direct net of automation vs P | yes | **#1364** | covered |
| Broken page vs bad-intent query (first-screen visibility) | yes | **#1638** | covered |
| `login` event | partly | **#1861** | covered |
| `kundli_generated` vs server fresh generations | yes | #1272, #1068 note | covered; not computable this run (§4.2) |
| Seasonal vs structural growth | yes | none | **not filed:** no work item can produce a year-earlier window |
| `peak_day_tokens` vs `peak_day_measured_tokens` | 12-14 only | none | below the three-report bar; one more appearance and it files |
| `verify-production` failure cause | 12-12, 12-13, 12-14 | none | not filed this run: the failures are 4 in 100 runs and the log read this run did not show a recorded error. Re-read on the next failure |
| Returning-share decline (−3.3 pp) | new | none | one window; read next run |

**Issues filed this run: 0.** No gap meets "in all three reports and no open issue".

---

## 7. What I could not determine

| Item | The one measurement that settles it |
|---|---|
| Which single band query reached the top 5 | not available: 85% of W impressions are hidden by Google |
| Gochar-2026 CTR net of the non-topical "yes" impressions | a query-level export that is not anonymised; or `gsc-query-page.json` filtered to the page, which shows only 15% |
| Whether the Direct growth is positive net of automation | a P-window `ga4-cohorts.json` (#1364) |
| Broken page vs bad-intent for Shukra (4 Organic sessions, 0 engaged) | first-screen visibility per page (#1638) |
| Per-tool funnel and #1226's "6 of 9" | register `tool`, `event_type`, `mode` in GA4 Admin (#1834, owner step) |
| `kundli_generated` ÷ server generations | a GA4 events window starting on or after 2026-11-24 |
| Whether the `city=` events in W are residue or an incomplete #1066 fix | the first window starting on or after 2026-11-15 (scored 2026-12-16) |
| Whether the 2026-12-11 `/hi/rashifal` step persists | two more days of `gsc-page-daily.json` |
| Which `llm-usage.json` peak is real | the script that writes it (not read here) |
| Cause of the `verify-production` failures | the failing step's log lines, not the script source |
| Seasonal share of the +55% impression growth | a year-earlier window; none exists |
| Demand for Gita Jayanti and Dattatreya Jayanti | a query export with those terms; the 15% view shows none |
| Whether #1809 moved sade-sati | #1748's own window, readable 2027-01-11 |
