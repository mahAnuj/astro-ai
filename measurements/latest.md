# Analyst report — 2026-12-21

**Windows.** W = **2026-11-21 → 2026-12-18** (28 days, ends 3 days back; GSC lags 2–3 days, GA4 24–48h). P = **2026-10-24 → 2026-11-20** (previous 28 days, from `gsc-trend-page.json` and `ga4-trend.json`). Every number below was read from the files in `/tmp` this run, except where a row says "as posted on the issue".

**Coverage, read first.**

| export | dimension | coverage | truncated |
|---|---|---|---|
| `gsc-band.json`, `gsc-all.json`, `gsc-trend-page.json`, `gsc-page-daily.json` | page | 100% of 47,152 impressions (band prints 110 rows = 69%, 32,492 impr) | no |
| `gsc-trend-query.json`, `gsc-query-page.json` | query | **19%** (Google withholds the rest) | no |
| `ga4.json` | landing × channel | 100% of 1,271 sessions (226 rows, 157 landings; 136 distinct paths after folding query string and trailing slash) | no |
| `ga4-trend.json`, `ga4-cohorts.json`, `ga4-page-locations.json`, `ga4-events.json`, `ga4-journeys.json` | | 100% | no |
| `index-status.json` | sitemap URL | 238 of 238 inspected, 0 errors, 238 of 2,000 daily calls | no |

All optional exports were present this run.

---

## 0. The answer

| | W (2026-11-21 → 12-18) | P (2026-10-24 → 11-20) | change |
|---|---:|---:|---:|
| GA4 sessions | 1,271 | 790 | **+481 (+60.9%)** |
| GSC impressions (page-row sum) | 47,297 | 30,374 | **+55.7%** |
| GSC clicks | 610 | 403 | +51.4% |
| Engaged sessions | 457 | 345 | +32.5% |
| Engaged rate | 36.0% | 43.7% | **−7.7 pp** |

- Organic Search carries **+273 of the +481** sessions and **+115 of the +112** engaged-session gain. Direct adds **+200** sessions and its engaged sessions **fell** (56 → 50).
- **218 of 484 Direct sessions (45.0%)** sit in two cohorts of ≥ 20 sessions at 0% engagement. That part is not growth.
- The new search surface is `/hi/rashifal`: **2,821 impressions, 24 clicks, position 30.9, up from 14 impressions in P.** It starts on 2026-12-11.
- Against the quarter's lever (OBJECTIVE.md: *the ten highest-impression queries into the top 5*): **0 of the top 10 band pages averages ≤ 5.0** (§1).
- One closed issue became scoreable and had never been scored: **#1069, MET** on its removal half (§2).

---

## 1. The 6–20 band against OBJECTIVE.md

Page mode: `position` is the page's **average across its queries**. W, 100% coverage. The band holds **110 pages, 32,492 impressions, 434 clicks (CTR 1.34%)**; 63 of the 110 have < 20 impressions, so only the top rows carry a conclusion. Among the **22 pages with ≥ 300 impressions** the CTR median is **1.22%** (weighted 1.40%).

| # | page | impr W | clicks | CTR | pos W | impr P | pos P | band_opp | read |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `/learn/7th-lord-placement-marriage-guide/` | 5,521 | 84 | 1.52% | 6.9 | 1,500 | 7.3 | 247.3 | +268% impr; CTR above median. Also the page most touched by automated sessions (§4.1) |
| 2 | `/learn/jupiter-in-10th-house-career/` | 3,934 | 46 | 1.17% | 6.7 | 2,111 | 7.0 | 190.0 | at the median; daily impressions fall late in W (§5) |
| 3 | `/learn/planets-in-7th-house-marriage/` | 2,488 | 18 | **0.72%** | 6.6 | 1,395 | 6.8 | 131.3 | **CTR below the 1.22% median** at position 6.6 |
| 4 | `/learn/sade-sati/` | 2,111 | 12 | **0.57%** | 12.4 | 2,072 | **6.6** | 114.7 | **position 6.6 → 12.4** at flat impressions; see §5 |
| 5 | `/learn/debilitated-sun-career/` | 1,686 | 15 | 0.89% | 6.5 | 2,999 | 6.5 | 86.2 | impr −44%, position and clicks flat (15 → 15) |
| 6 | `/learn/panch-mahapurush-yoga/` | 1,199 | 9 | **0.75%** | 7.7 | 1,056 | 7.2 | 62.9 | CTR below median |
| 7 | `/learn/rahu-mahadasha-ketu-antardasha/` | 1,662 | 38 | 2.29% | 7.3 | 3,526 | 6.4 | 61.7 | impr −53%, position 6.4 → 7.3 (#1791 open) |
| 8 | `/muhurat/griha-pravesh` | 1,464 | 37 | 2.53% | 6.7 | 401 | 6.6 | 50.8 | +265% impr; best converter in the band |
| 9 | `/learn/saturn-in-10th-house-career/` | 1,215 | 27 | 2.22% | 6.4 | 473 | 7.6 | 45.9 | healthy |
| 10 | `/learn/rahu-in-vedic-astrology/` | 778 | 9 | 1.16% | 8.7 | 197 | 7.7 | 37.7 | +295% impr, position slipped |

**Top-5 test, query view (19% of impressions, partial).** Of the ten highest-impression visible queries: **1** is at ≤ 5 (`yes`, 102 impr, position 3.5 on `gochar-2026`; one word, I do not interpret it), **4** are in the band (`jupiter in 10th house` 8.0, `rahu mahadasha ketu antardasha` 8.4, `guru in 10th house` 7.9, `7th house lord saturn in 12th house spouse` 8.4), **5** are the rashifal cluster at 25.9–37.4. Movement P → W on the band queries: `jupiter in 10th house` 10.9 → 8.0 (better), `guru in 10th house` 8.8 → 7.9 (better), `rahu mahadasha ketu antardasha` 6.3 → 8.4 (worse). Nothing reached the top 5.

**Outside the band (position ≤ 5, ≥ 500 impr).**

| page | impr W | clicks | CTR | pos W | P: impr / clicks / pos |
|---|---:|---:|---:|---:|---|
| `/learn/gochar-2026-planetary-transits/` | 5,273 | 20 | **0.38%** | 4.0 | 3,191 / 27 / 5.0 |
| `/learn/career-during-sade-sati/` | 1,667 | 36 | 2.16% | 5.3 | 1,367 / 25 / 5.4 |
| `/learn/chronic-health-issues-kundli/` | 730 | 22 | 3.01% | 4.8 | 505 / 11 / 4.8 |

`gochar-2026` is the largest CTR gap at a top-5 position (0.38% against 2.16% and 3.01% on peers). Title/meta problem, tracked by **#1922** (open).

---

## 2. Post-ship scoring

**Rule applied.** A window is clean only if it starts on or after the deploy. W starts 2026-11-21, so a ship deployed on or before 2026-11-20 is scoreable. I read every pending thread (20 plus four more, below) before writing. **Earliest pending date on any thread is 2026-12-22**, so nothing else became clean today.

### 2a. Scored this run (1 comment)

| issue | thesis | predicted | actual (W) | verdict |
|---|---|---|---|---|
| **#1069** drop `feature_view` / `user_identified` events (PR #1234, merged 2026-11-19) | removing `user_identified` removes 44% of code-sent events; feature attribution moves onto page_view | 0 `user_identified` events in the first clean 28 days; `content_group`/`pagePath` on 100% of page_view | `user_identified` **0** and `feature_view` **0** (neither among the 20 event names; `truncated: false`); page_view 2,123. The 100% coverage half is **not measured** by any export | **MET** on the removal. In-session tool visibility is not scored (needs #1834) |

Why it was missed: its 2026-11-20 note said "scoreable from 2026-12-20"; the 2026-12-20 report neither scored it nor listed it. It is now posted (issue comment 7897799327).

### 2b. Pending — one note on each, timers written to `/tmp/analyst-timers.txt` (24 lines)

Four of these were **not** in yesterday's pending table and had no timer line: **#1634, #1637, #1748, #1898**. They are now in the file.

| issue | scoreable from | | issue | scoreable from |
|---|---|---|---|---|
| #1322, #1325, #1336 | 2026-12-22 | | #1771 | 2027-01-09 |
| #1411, #1416 | 2026-12-24 | | **#1748**, #1905 | 2027-01-11 |
| #1430, #1070 | 2026-12-25 | | #1861, **#1898** | 2027-01-15 |
| #1017 | 2026-12-26 | | #1912 | 2027-01-18 |
| #1600, #1606 | 2026-12-30 | | #1969 | 2027-01-19 (likely unscoreable) |
| **#1634**, **#1637** | 2027-01-01 | | #1639, #1690, #1926 | 2027-01-31 |
| | | | #1571, #1071 primary | 2027-02-28 |

**#1905 date.** Its posted note says 2027-01-11, not deploy + 31 (PR #1906 merged 2026-12-15 → 2027-01-15), because its metric is an `index-status.json` capture dated on or before 2027-01-10, not a trailing window. I wrote the timer for 2027-01-11 to match the note.

### 2c. Already scored — verdicts as posted on the issue, **not re-measured here** unless the next table says so

Misses first.

| issue | verdict (first line of the analyst comment) |
|---|---|
| #1075 | **MISS** on the stated metric; head-query guard tripped |
| #1074 | **MISS** (CTR 0.37% vs ≥ 4.0%) |
| #1073 | **MISS** on the stated metric (position 7.77 > 7.5) |
| #1065 | **MISS** on the primary metric |
| #835 | **MISS** on the clicks bar; position held |
| #518 | **MISS** on the secondary target; primary unmeasured |
| #1066 | **MISS**; cause not separable |
| #1093 | **MISS by 1 event** |
| #508 | INCONCLUSIVE by the issue's own rule |
| #1229 | PARTIAL (`login` is a miss in GA4) |
| #1226 | cannot be scored as written |
| #528 | MET on the stated metric; the **thesis is NOT met** |
| #553 | HIT on the number, weakly attributable |
| #1217, #735 | MET |

**Re-read this run (nothing changed enough to re-post):**

| item | reading in W | against |
|---|---|---|
| #735 internal traffic | `admin_sessions` = **0 on all 28 days** | must be 0 from 2026-11-12: holds |
| #1071 guard | `gochar-2026` position **4.0** | ≤ 7.2: holds (CTR is #1922's, not this guard) |
| #1066 `city=` | **31 events** (29 `/panchang`, 1 `/`, 1 `/muhurat`) | target 0; W starts after the 2026-11-15 deploy, but #1771 (2026-12-09) also strips `city`, so W straddles a second fix. Last run read 28 on a window shifted three days. **Cannot separate** which days |
| #1093 / #1912 `email=` | **1 event**, on `/`, URL also carries `city`, `lang`, `rashi` | #1912 deployed 2026-12-18 13:46Z, W ends 12-18: **baseline, not a result** |
| #528 / #1771 `q=` | **140 events**, all `/ask` | W straddles the 2026-12-09 deploy; clean read from the 2027-01-09 window |

**Pattern across the position/CTR theses (#1073, #1074, #1075 and the earlier #835):** every heading or title edit on a page already at 6–9 has scored MISS. Site impressions rose +55.7% meanwhile, so none was held back by its edit, and none was moved by it either. The 28-day windows rest on a 19% query view.

**#1068 GA4 vs server kundli ratio — not computable.** GA4 `kundli_generated` = **65** in W (2026-11-21 → 12-18). `kundli-submissions.json` marks `non_probe_dates` from 2026-11-24, so **3 of W's 28 days (11-21, 11-22, 11-23) are not marked** and `ga4-events.json` has no per-day split. I did not divide `fresh_generations` (67) by GA4.

---

## 3. Confounds, before any delta

| confound | reading |
|---|---|
| Other ships | `git log origin/main --since=2026-11-21`: **486 commits**. Last ten days include the Rashifal 2027 hub and Hindi hub (#1925, #1935), a dozen 2027 festival pages, `/learn` title shortening (#1985, #1982), sitewide `lastmod` (#1902), homepage "Coming up" and Yearly card (#1906, #1999, #2003), `img` width/height (#1998), the sade-sati H2 (#1809, 2026-12-11). **No site-level delta can be attributed to one of them** |
| Seasonality | Year-end. "rashifal", "gochar 2026" and Hindi daily-horoscope demand follows the calendar. Part of the +55.7% impressions is demand |
| Mix effect on position | Site daily position jumps **6.8 (12-10) → 11.2 (12-11)** and stays 10.2–11.9. **Not a rank loss**: `/hi/rashifal` went from **179 impressions at 42.7 (11-21 → 12-10)** to **2,642 at 30.1 (12-11 → 12-18)**. Weighted site position **excluding `/hi/rashifal`**: **6.89 before, 6.76 after** |
| Was the page reachable? | `verify-production.yml`, last 30 runs: **28 success, 1 failure, 1 cancelled**. The failure (2026-12-20 13:22Z, `workflow_dispatch`) failed at **"Wait for the deploy" with `DEPLOY_GATE: timeout`** — no new revision appeared, so the run is inconclusive, not a production failure; the next four runs listed are green. The cancelled run is 2026-12-20 05:14Z. `llm-usage.json` (2026-12-15 → 12-21): 0 fallbacks, 0 HTTP 5xx |
| Automated traffic | 218 Direct sessions sit in zero-engagement cohorts (§4.1). Any Direct-based delta is suspect; Organic Search has 0 such sessions |
| GSC freshness | The last 3 days of W are the least final. §5 flags findings that rest on them |
| Sample size | Per-event counts are small: kundli 65, matching 8, numerology 7, dosha 6, subscribe 1 |

---

## 4. The owner's levers

### 4.1 Growth

| metric | W | P | change |
|---|---:|---:|---:|
| GA4 sessions | 1,271 | 790 | +481 (+60.9%) |
| GA4 active users | 1,072 | 657 | +415 (+63.2%) |
| GA4 new users | 1,073 | 650 | +423 (+65.1%) |
| Engaged sessions | 457 | 345 | +112 (+32.5%) |
| Engaged rate | 36.0% | 43.7% | −7.7 pp |
| Engagement seconds per engaged session | 233 | 263 | −11% |
| GSC impressions / clicks | 47,152 / 610 (property total) | 30,374 / 403 (page-row sum) | row sums: +55.7% / +51.4% |
| GSC CTR | 1.29% | 1.33% | flat |
| Discover clicks / impressions | **0 / 0 on all 28 days** | | none; a `google / organic` spike is search |

**By channel (`ga4-trend.json`; users not summed):**

| channel | sessions W / P | engaged W / P | engaged rate W / P |
|---|---:|---:|---:|
| Organic Search | 777 / 504 (+54.2%) | 403 / 288 | 51.9% / 57.1% |
| Direct | 484 / 284 (+70.4%) | **50 / 56** | **10.3% / 19.7%** |
| AI Assistant | 7 / 4 | 3 / 1 | too small |
| Unassigned, Organic Social, Referral | 3 / 1 / 1 | 0 / 1 / 0 | too small |

**Page groups driving it (`gsc-trend-page.json`, impressions P → W):** `7th-lord-placement-marriage-guide` 1,500 → 5,521; **`/hi/rashifal` 14 → 2,821 (0 → 24 clicks)**; `gochar-2026` 3,191 → 5,273 (clicks 27 → 20); `jupiter-in-10th` 2,111 → 3,934; `planets-in-7th-house` 1,395 → 2,488; `muhurat/griha-pravesh` 401 → 1,464; `saturn-in-10th` 473 → 1,215. **Fallers:** `rahu-mahadasha-ketu-antardasha` 3,526 → 1,662; `debilitated-sun-career` 2,999 → 1,686; `ashwini-nakshatra` 83 → 0; `diwali-muhurat-2026` 76 → 2 (seasonal); `festivals` 275 → 212; `dhana-yoga-wealth-combinations` 26 → 0.
**Seasonal vs structural:** impressions on evergreen pages (7th-lord, jupiter-in-10th, saturn-in-10th) rose, so part is structural; `/hi/rashifal` and `gochar-2026` follow the calendar.

**Returning users (user-days, not people).** `ga4-trend.json`: W **108 user-days, 9.2%** vs P **89, 12.0%**, `share_delta_pp` **−2.8**. Both blocks `status: ok`, both ≥ 50 user-days, so the share is **down**. `ga4-daily.json` states 9.6% for the same days over a different denominator; I use the trend figure for the comparison. Base is small: a direction, not a size.

**`admin_sessions`:** **0 on all 28 days**, `admin_status: ok`. No internal-traffic leak.

**Spike and watch days.** `spikes` is **empty** (rule: ≥ max(2 × median, median + 10, 15); median 41 active users). `watch` has **6 days**:

| date | active users | top source → landing | automated share (zero-engagement sessions) | GSC clicks that day | read |
|---|---:|---|---|---:|---|
| 2026-12-05 | 62 | google/organic → `jupiter-in-10th-house-career` (5) | 15 of 45; Singapore 8, Indonesia 3, Vietnam 2 | 29 | mixed |
| 2026-12-06 | 52 | google/organic → `saturn-in-10th-house-career` (5) | engaged 37%, 93.6 s | 27 | **real readers** |
| 2026-12-08 | 60 | Direct → `planets-in-7th-house-marriage` (5) | 20 of 55; Singapore 8, US 7, China 3 | 31 | mixed |
| 2026-12-11 | 52 | google/organic → `7th-lord…` (7) | **30 of 48; Singapore 16** | 23 | **mostly automated** |
| 2026-12-15 | 67 | Direct → `7th-lord…` (11, 0 engaged) | 18 of 56; Singapore 14 | 24 | mixed |
| 2026-12-16 | 51 | google/organic → `7th-lord…` (8) | **26 of 39; Singapore 12** | 21 | **mostly automated** |

GSC clicks on all six days sit inside the 12–36 daily range of the rest of W, and Discover is 0, so none is a search spike. **None is growth.**

**Automated share of Direct (`ga4-cohorts.json`, W only; no P cohort file, so no netting).** Headline: *218 of 484 Direct sessions fall in cohorts with ≥ 20 sessions and 0% engagement.*

| Direct cohort | sessions | engaged |
|---|---:|---:|
| Chrome / desktop / **Singapore** | 193 | 0 |
| Android WebView / mobile / **China** | 25 | 0 |
| Chrome / desktop / China | 19 | 0 (below the 20 floor, not counted) |
| (not set) / desktop / (not set) | 17 | 0 (below floor) |
| Chrome / mobile / China | 14 | 0 (below floor) |
| Chrome / desktop / United States | 50 | 2 (4%; not zero, not counted) |
| **Direct excluding the 218** | **266** | **50 (18.8%)** |

218 is a **lower bound**: 50 more zero-engagement Direct sessions sit in cohorts under 20. Organic Search has **0 of 777** sessions in such cohorts, so organic growth is not a bot effect. The Singapore cohort read 131 → 167 → 178 → **193** across the last four runs (windows overlap: a slide, not four counts). Tracked by **#1364** (open).

### 4.2 Where time is spent (`ga4.json` folded by landing; `verify-first.json`; W)

| landing | sessions | engaged | rate | Organic sessions / engaged | Direct sessions / engaged |
|---|---:|---:|---:|---|---|
| `/learn/7th-lord-placement-marriage-guide` | 119 | 44 | 37% | 97 / 44 (45%) | 22 / **0** |
| `/` | 73 | 44 | 60% | 21 / 17 (81%) | 50 / 26 |
| `/learn/jupiter-in-10th-house-career` | 56 | 28 | 50% | 50 / 27 | 6 / 1 |
| `/muhurat/griha-pravesh` | 55 | 39 | **71%** | 48 / 35 | 7 / 4 |
| `/learn/planets-in-7th-house-marriage` | 48 | 10 | **21%** | 15 / 8 | 33 / **2** |
| `/learn/rahu-mahadasha-ketu-antardasha` | 45 | 20 | 44% | 41 / 20 | 4 / 0 |
| `/learn/career-during-sade-sati` | 43 | 21 | 49% | 35 / 20 | 8 / 1 |
| `/learn/gochar-2026-planetary-transits` | 42 | 7 | **17%** | 19 / 7 | 23 / **0** |
| `/learn/rahu-mahadasha-career-problems` | 32 | 7 | 22% | 20 / 7 (35%) | 11 / 0 |
| `/learn/chronic-health-issues-kundli` | 31 | 14 | 45% | 27 / 14 | 4 / 0 |
| `/hi/rashifal` | 22 | 12 | 55% | 21 / 12 | 1 / 0 |

`verify-first.json` average engagement per session: `/` **232 s**, `career-during-sade-sati` 195 s, `chronic-health-issues-kundli` 216 s, `/muhurat/griha-pravesh` 63 s, `/hi/rashifal` 31 s.

**Short-stay landings, classed.** `7th-lord`, `planets-in-7th-house` and `gochar-2026`: the low rate sits in **Direct** (0 or 2 engaged of 22, 33 and 23) while Organic readers engage at 37–45% → **automated, not bad-intent**. `rahu-mahadasha-career-problems` (Organic 20 sessions, 35%, Direct 0 of 11) is the only one that may be a weak match, on a 20-session base.

**Tool funnels (W; per-tool split unavailable, #1834).** Sessions by landing type (`ga4-journeys.json`, sessions per landing × event):

| landing group | sessions | with `tool_submitted` | with `kundli_generated` | with `cta_click` |
|---|---:|---:|---:|---:|
| `/learn/*` landings | 956 (75% of 1,273 row-sessions) | **29 (3.0%)** | 23 (2.4%) | 25 (2.6%) |
| `/` | 73 | **36 (49%)** | 26 (36%) | — |
| `/muhurat/griha-pravesh` | 55 | 26 (47%) | — | — (`muhurat_searched` 26) |

Learn articles carry three quarters of landings and send about 3% of them to a tool. The home page and the griha-pravesh page send about half.

| event (W, `ga4-events.json`) | count | note |
|---|---:|---|
| `tool_submitted` | 254 | all tools; not splittable |
| `ask_answered` | 108 | |
| `kundli_generated` | 65 | 5.1 per 100 sessions, as events not sessions |
| `muhurat_searched` | 53 | |
| `cta_click` | 35 | 23 from→to rows; top: `chronic-health…` → `/` 5, `name-numerology-explained` → `/numerology` 4, `rahu-mahadasha-ketu-antardasha` → `/dasha` 3. **No `cta_click` row from `7th-lord…`**, the top band page |
| `share` | 26 | |
| `matching_completed` / `numerology_completed` / `dosha_check_completed` | 8 / 7 / 6 | |
| `subscribe_completed` | **1** | |
| `tool_error` | 1 | |

Server-side fresh kundlis (`kundli-submissions.json`, 2026-11-24 → 12-21, last day partial): **67 non-probe**, all 27 marked days non-probe, 1 day unknown. Not compared with GA4 (see #1068 above).

### 4.3 Errors

| source | reading (`llm-usage.json`, 7 days 2026-12-15 → 12-21; 5xx recorded on 6 of 7 days) | tracked? |
|---|---|---|
| LLM fallbacks | **0** | n/a |
| HTTP 5xx | **0** | n/a |
| `verify-production.yml`, last 30 | 28 success, 1 failure (deploy-gate timeout, inconclusive), 1 cancelled | no issue needed |
| LLM calls | **150**, **102 cache hits (68%)**; 411,414 in / 51,170 out tokens | |
| By route: calls, hit rate, tokens per call | `natal` 96, 84%, 6,689; `rashifal` 24, 83%, 4,374; `ask` 24, **0%**, 1,985; `today` 5, 20%, 1,962; `matching` 1, 0%, 1,884 | |
| Token ceiling | `peak_day_measured_tokens` **172,741** on 2026-12-15; `peak_day_model_tokens` **87,939** on `openai/gpt-oss-20b` the same day = **44%** of the ~200,000 TPD ceiling for that model | no fallback occurred |

`peak_day_tokens` (21,083) and `peak_day_measured_tokens` (172,741) differ 8× and the file does not define the first; I do not call 172,741 a breach because the ceiling is per model. `rashifal`'s `measured_calls` (58) exceeds its `calls` (24) in the file; I did not resolve that. `ask` and `matching` at 0% hits are expected (per-visitor prompts).

### 4.4 Search demand (visible query share only, **19%** of impressions; partial; W)

| theme | impressions W (P) | position | existing page | note |
|---|---|---:|---|---|
| rashifal cluster: `rashifal` 1,042, `aaj ka rashifal` 545, `today rashifal` 190, `rashifal today` 139, `आज का राशिफल` 125, `राशिफल` 81, `rashi bhavishya` 69 | **2,626 across 113 queries (0)** | 25.9–46.7 | **`/hi/rashifal`** serves them (e.g. 1,030 of `rashifal`'s 1,042); `/rashifal` has 159 impr at 7.5 | the largest visible cluster, all new in W. The Hindi page runs 179 impr (11-21 → 12-10) then 266–417 a day from 12-11. Hindi URLs are #124 (open); the Rashifal 2027 hub is #1920/#1978 (open). Do not add a second page |
| `jupiter in 10th house`, `guru in 10th house`, `jupiter 10th house` | 322 (118), 123 (81), 76 (11) | 8.0, 7.9, 8.8 | `jupiter-in-10th-house-career` | head terms sit at 8 on a 6.7 page average |
| `7th house lord saturn in 12th house spouse` 108, `7th lord` 87, `7th lord in 7th house spouse meeting` 56 | 251 (19+) | 7.8–8.9 | `7th-lord-placement-marriage-guide` | |
| `rahu mahadasha ketu antardasha` + `…and ketu antardasha effects` | 131 (379) + 55 (29) | 8.4, 7.9 | `rahu-mahadasha-ketu-antardasha` | head query impr −65% at +2.1 positions (#1791) |
| `sun debilitated in which sign` | 65 (352) | 8.0 | `debilitated-sun-career` | −82% on that query; page clicks flat |
| `which mahadasha is best for career` | 53 (53) | 8.8 | served by `rahu-mahadasha-career-problems` | |
| `aries sade sati start and end date` | 53 (0) | 10.2 | `sade-sati` | |
| `yes` → `gochar-2026` | 102 (112) | 3.5 | | one-word query, not interpreted |

Queries with **no page**: none found in the visible 19%. Every top query maps to an existing page.

### 4.5 Content opportunities (festival dates from `festivals.py` only)

`FESTIVALS_BY_DATE` holds **three** dates between 2026-12-21 and 2027-02-20 (Gita Jayanti on 12-20 has just passed).

| date | festival (registry) | days out | existing page | index state (`index-status.json`, generated 2026-12-21T00:33Z) | W impr |
|---|---|---:|---|---|---:|
| 2026-12-23 | Dattatreya Jayanti | 2 | `/learn/dattatreya-jayanti-2026/` | **Discovered – not indexed** | 0 |
| **2027-01-15** | Makar Sankranti; Pongal | 25 | `/learn/makar-sankranti-2027/`; `/learn/pongal-2027/` | **Discovered – not indexed**; **URL unknown to Google** | 0 / 0 |
| 2027-02-11 | Vasant Panchami | 52 | `/learn/vasant-panchami-2027/` | Submitted and indexed, crawled 2026-12-12 | 20 (position 10.0) |
| (passed 2026-12-20) | Gita Jayanti | | `/learn/gita-jayanti-2026/` | **URL unknown to Google**: never crawled by its own date | 0 |

The pages exist for every date. The gap is **indexing**, not content: the nearest two cannot rank before their festival. **#1749** and **#1636** are open.
**Annual pages whose year is ending:** `gochar-2026` (5,273 impr, position 4.0) is the site's top page; `gochar-2027-planetary-transits` is indexed with **84 impr at position 5.0, 0 clicks**. `/festivals` (the hub that should link them): 212 impr at position 22.0 (P: 275 at 38.1), 0 clicks. `/learn/rashifal-2027/`: indexed, 4 impr; its Hindi twin `/hi/learn/rashifal-2027/` is **unknown to Google**.

### 4.6 Index status (`index-status.json`, 238 of 238 inspected)

| coverageState | URLs |
|---|---:|
| Submitted and indexed | **196** |
| Crawled – currently not indexed | 20 |
| Discovered – currently not indexed | 8 |
| URL is unknown to Google | 14 |
| **not indexed, total** | **42** |
| canonical mismatch / blocked | 0 / 0 |

`stale_in_index` is **181 of 238**, but it is dominated by shared commit timestamps (**95 pages share `changed_at` 2026-12-19T05Z, 89 share 2026-12-15T18Z**): sitewide edits, not 181 content changes. `request_indexing` lists 10 URLs.
Not-indexed pages by value: `/learn/venus-remedies/` (**56 impr**, P 28, Crawled – not indexed, last crawl 2026-10-25), `second-marriage-yoga-kundli` (18), `love-vs-arranged-marriage-kundli` (12), then pages that **lost** impressions after being crawled-not-indexed: `ashwini-nakshatra` (83 → 0), `dhana-yoga-wealth-combinations` (26 → 0), `marriage-delayed` (22 → 0). `/muhurat` and `/panchang` (Discovered), `/dasha` (unknown; **#1714**). 2027-named pages not yet known to Google: `dussehra`, `ganesh-chaturthi`, `hanuman-jayanti`, `navratri`, `pongal`; Discovered only: `makar-sankranti`, `nag-panchami`, `krishna-janmashtami`.

### 4.7 Privacy-fix state (`ga4-page-locations.json`, W; 475 of 5,763 events carry a query string)

| param | events | fix | read |
|---|---:|---|---|
| `q` | **140**, all `/ask` | #528, #1771 (2026-12-09) | W straddles the deploy; clean from the 2027-01-09 window |
| `city` | **31** (`/panchang` 29) | #1066 (2026-11-15), #1771 | **still present**; cannot say whether after 2026-12-09 (no per-date split) |
| `email` | 1 (`/`) | #1912 (2026-12-18) | baseline |
| `token` | 0 | | |
| `c` | 338 (`/ask`) | n/a | the question *category* (`routes/ask.py:685`), not the question |

### 4.8 The exports wired 2026-12-08

All five present. `gsc-query-page.json` served §4.4 (19%); `gsc-page-daily.json` explained the position jump in §3; `ga4-page-locations.json` §4.7; `ga4-journeys.json` §4.2 (the `tool`, `event_type`, `mode` splits are unavailable, #1834); `ga4-cohorts.json` §4.1.

### 4.9 Measurement gaps (last three reports: `2026-12-16.md`, `2026-12-19.md`, `2026-12-20.md`)

| gap | in all three? | open issue | action |
|---|---|---|---|
| Query export is ~19% of impressions | yes | none possible (Google withholds) | page-level proxies |
| Per-tool GA4 funnel (custom dimensions unregistered) | yes | **#1834** | none |
| #1068 ratio not computable | yes | collector exists | computable only when the GA4 window starts on or after the first marked non-probe day (2026-11-24); I promise no date |
| No P-window cohort file | yes | **#1364** | none |
| `city=`/`q=` events cannot be split by date | no (this run's observation) | #1237 (export exists, no date column) | not filed; the 2027-01-09 clean window resolves it for `q` and `city` |
| Pending-timer list omitted 4 issues and left #1069 unscored | no (process error, found this run) | | fixed: 24 timer lines, #1069 posted |

**No new gap issue filed.** Every repeated gap has an open issue or cannot be recovered.

---

## 5. Decay and CTR outliers

| finding | comparison that makes it one | issue |
|---|---|---|
| `rahu-mahadasha-ketu-antardasha` | impr 3,526 → 1,662 (−53%), clicks 61 → 38, position 6.4 → 7.3 | **#1791** open |
| `debilitated-sun-career` | impr 2,999 → 1,686 (−44%), position 6.5 flat, **clicks 15 → 15** | none; flat position and flat clicks mean a lost low-click query or demand, not a rank loss. A 19% query view cannot say which |
| **`sade-sati` position 6.6 → 12.4** | P 2,072 impr / 17 clicks / 6.6; W 2,111 / 12 / 12.4. Daily: a one-off at **15–31 on 11-27 → 11-30** (92–186 impr), then ~7–10 until 12-13; **impressions 37, 23, 13, 6, 7 on 12-14 → 12-18** (the 14 days 11-27 → 12-10 averaged 92 a day). The H2 shipped 2026-12-11 (#1809, tracked on **#1748**, pending to 2027-01-11) | covered by #1748's score. **Not filed**: the fall rests on the last five days of a GSC window, the least final, and `gochar-2026` and `jupiter-in-10th` fall too (5-day rate vs 14-day rate 0.36 and 0.47) while the site total falls ~10%. **Next run's window re-reads those days**; a sustained drop is then a decay finding |
| `gochar-2026` CTR 0.38% at position 4.0 | 2.16% at 5.3 and 3.01% at 4.8 on peers | **#1922** open |
| `planets-in-7th-house-marriage` CTR 0.72% at 6.6 (2,488 impr) | band median 1.22% | none; I do not propose the change |
| `panch-mahapurush-yoga` CTR 0.75% at 7.7 (1,199 impr) | band median 1.22% | none |

---

## 6. What I could not determine, and the single measurement that would settle it

| gap | why | measurement |
|---|---|---|
| Whether +55.7% impressions is demand or work | 486 commits, seasonal calendar, no holdout | none; a page ship scored from its own deploy date (`gsc-page-daily.json`) is the only attributable read |
| Why `/hi/rashifal` gained 2,600 impressions from 12-11 | no query history before it; I do not attribute | the P-window query rows for that page (the 19% view shows 0 in P) |
| Whether `debilitated-sun-career` lost a query or lost demand | the query export is 19% | none available |
| Direct automated share beyond the 218 | 50 more zero-engagement Direct sessions sit in cohorts under 20 | a P-window cohort file (#1364) |
| Whether `sade-sati`'s five-day impression collapse is real | the last days of GSC are least final | the next run's window |
| Whether `city=` is leaking after 2026-12-09 | the export has no date column | `fetch_ga4.py --page-locations --days 7` from 2026-12-10 (the 7-day read #1771's note named), or the 2027-01-09 window |
| In-session tool visibility (#1069 thesis) | per-tool dimensions unregistered | #1834 |
| `/rashifal-2027` mobile engagement (#1969) | 9 sessions in 28 days at last read | enough traffic; may never reach 10 |

---

## 7. Filed / posted this run

| action | where |
|---|---|
| **score posted, MET** | **#1069** (issue comment 7897799327) |
| pending notes | none new: every issue pending a clean window already has its one note |
| timers written | `/tmp/analyst-timers.txt`, **24 lines** (new vs the 2026-12-20 list: #1634, #1637, #1748, #1898, #1905) |
| issues filed | **none**: every finding is covered by an open issue (#1364, #1834, #1791, #1922, #1636, #1749, #1714, #124, #1920, #1237) or is a watch item with a stated re-read |
