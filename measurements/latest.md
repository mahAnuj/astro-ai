# Analyst report — 2026-12-22

**Windows.** W = **2026-11-22 → 2026-12-19** (28 days, ends 3 days back; GSC lags 2–3 days, GA4 24–48h). P = **2026-10-25 → 2026-11-21** (previous 28 days, from `gsc-trend-page.json` and `ga4-trend.json`). Every number below was read from the files in `/tmp` this run, except where a row says "as posted on the issue" or "carried".

**Coverage, read first.**

| export | dimension | coverage | truncated |
|---|---|---|---|
| `gsc-band.json`, `gsc-all.json`, `gsc-trend-page.json`, `gsc-page-daily.json` | page | 100% of 47,818 impressions (band prints 114 rows = 69%, 33,138 impr) | no |
| `gsc-trend-query.json`, `gsc-query-page.json` | query | **20%** (Google withholds the rest) | no |
| `ga4.json` | landing × channel | 100% of 1,289 sessions (225 rows, 158 landings; 138 distinct paths after folding query string and trailing slash) | no |
| `ga4-trend.json`, `ga4-cohorts.json`, `ga4-page-locations.json`, `ga4-events.json`, `ga4-journeys.json`, `ga4-anomalies.json`, `gsc-discover.json` | | 100% | no |
| `index-status.json` | sitemap URL | 243 of 243 inspected, 0 errors, 243 of 2,000 daily calls | no |
| `kundli-submissions.json`, `llm-usage.json`, `verify-first.json` | | server-side / app | n/a |

All optional exports were present this run.

---

## 0. The answer

| | W (2026-11-22 → 12-19) | P (2026-10-25 → 11-21) | change |
|---|---:|---:|---:|
| GA4 sessions | 1,289 | 799 | **+490 (+61.3%)** |
| GA4 active users | 1,097 | 662 | +435 (+65.7%) |
| GSC impressions (page-row sum) | 47,968 | 30,795 | **+55.8%** |
| GSC clicks (page-row sum) | 618 | 409 | +51.1% |
| Engaged sessions | 453 | 348 | +105 (+30.2%) |
| Engaged rate (engaged ÷ sessions) | 35.1% | 43.6% | **−8.5 pp** |

- Organic Search is **+259 of the +490** sessions and **+107 of the +105** engaged-session gain. Direct adds **+224** sessions and its engaged sessions **fell** (54 → 49).
- **244 of 505 Direct sessions (48.3%)** sit in three cohorts of ≥ 20 sessions at 0% engagement. That part is not growth.
- **New surface:** `/hi/rashifal`, **3,146 impressions, 31 clicks, position 30.7** in W, from **14 impressions** in P. It starts on 2026-12-11 (§3).
- **New finding, filed (#2074):** excluding `/hi/rashifal`, daily impressions step down from **2026-12-14**: **1,823 → 1,332 a day (−27%)**, clicks 24.2 → 15.3 a day, at flat position (§5).
- Against the quarter's lever (OBJECTIVE.md: *the ten highest-impression queries into the top 5*): **0 of the top 10 band pages averages ≤ 5.0** (§1).
- **Four closed issues scored today, three of them misses** (§2): #1322, #1325, #1336 all **MISS**, on the muhurat landing.

---

## 1. The 6–20 band against OBJECTIVE.md

Page mode: `position` is the page's **average across its queries**. W, 100% coverage. The band holds **114 pages, 33,138 impressions, 438 clicks (CTR 1.32%)**; 66 of the 114 have < 20 impressions, so only the top rows carry a conclusion. Among the **24 pages with ≥ 300 impressions** the CTR median is **1.24%** (weighted 1.37%).

| # | page | impr W | clicks | CTR | pos W | impr P | clicks P | pos P | band_opp | read |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | `/learn/7th-lord-placement-marriage-guide/` | 5,653 | 84 | 1.49% | 7.0 | 1,560 | 16 | 7.2 | 255.2 | +262% impr; CTR above median; also the page most touched by automated Direct sessions (§4.1) |
| 2 | `/learn/jupiter-in-10th-house-career/` | 3,926 | 49 | 1.25% | 6.7 | 2,192 | 22 | 7.0 | 186.6 | at the median; daily impressions fall from 151 (12-12) to 75 (12-19) |
| 3 | `/learn/planets-in-7th-house-marriage/` | 2,515 | 18 | **0.72%** | 6.6 | 1,448 | 11 | 6.8 | 132.9 | **CTR below the 1.24% median** at position 6.6 |
| 4 | `/learn/sade-sati/` | 2,049 | 10 | **0.49%** | 12.5 | 2,033 | 19 | **6.6** | 112.9 | **position 6.6 → 12.5**; see §5 and #2074 |
| 5 | `/learn/debilitated-sun-career/` | 1,703 | 14 | 0.82% | 6.5 | 2,904 | 16 | 6.5 | 88.2 | impr −41%, position and clicks flat (16 → 14) |
| 6 | `/learn/rahu-mahadasha-ketu-antardasha/` | 1,673 | 35 | 2.09% | 7.2 | 3,424 | 61 | 6.4 | 65.4 | impr −51%, clicks 61 → 35, position 6.4 → 7.2 (**#1791** open) |
| 7 | `/learn/panch-mahapurush-yoga/` | 1,215 | 8 | **0.66%** | 7.7 | 1,074 | 16 | 7.2 | 64.9 | CTR below median; clicks halved |
| 8 | `/muhurat/griha-pravesh` | 1,447 | 37 | 2.56% | 6.7 | 432 | 20 | 6.5 | 49.8 | +235% impr; best converter in the band; see #1325 score |
| 9 | `/learn/saturn-in-10th-house-career/` | 1,234 | 27 | 2.19% | 6.4 | 504 | 6 | 7.5 | 47.0 | healthy; position 7.5 → 6.4 |
| 10 | `/learn/rahu-in-vedic-astrology/` | 770 | 9 | 1.17% | 8.7 | 211 | 1 | 7.7 | 37.2 | +265% impr, position slipped |

**Top-5 test, query view (20% of impressions, partial).** Of the ten highest-impression visible queries in `gsc-query-page.json`: **5** are the rashifal cluster (`rashifal`, `aaj ka rashifal`, `today rashifal`, `rashifal today`, `आज का राशिफल`), all served by `/hi/rashifal` at positions 25.9–36.7; **5** are topical and all sit in the band: `jupiter in 10th house` (322 impr, 8.1), `rahu mahadasha ketu antardasha` (140, 8.2), `7th house lord saturn in 12th house spouse` (121, 8.4), `guru in 10th house` (114, 8.0), `7th lord` (92, 8.0). **0 of the ten is at ≤ 5.** Within the first forty, only `yes` → `gochar-2026` (55 impr, 3.6; one word, not interpreted), `bhagya chart` (52, 4.9) and `7th lord in 12th house love or arranged marriage` (39, 5.0) are at ≤ 5.

**Outside the band (position ≤ 5.9, ≥ 500 impr).**

| page | impr W | clicks | CTR | pos W | P: impr / clicks / pos |
|---|---:|---:|---:|---:|---|
| `/learn/gochar-2026-planetary-transits/` | 5,209 | 20 | **0.38%** | 3.9 | 3,326 / 27 / 4.9 |
| `/learn/career-during-sade-sati/` | 1,688 | 37 | 2.19% | 5.3 | 1,364 / 25 / 5.4 |
| `/learn/marriage-mahadasha-timing/` | 1,174 | 11 | 0.94% | 5.2 | 679 / 8 / 5.1 |
| `/learn/rahu-mahadasha-career-problems/` | 1,169 | 21 | 1.80% | 5.9 | 1,195 / 22 / 5.7 |
| `/learn/chronic-health-issues-kundli/` | 748 | 21 | 2.81% | 4.8 | 532 / 12 / 4.7 |

`gochar-2026` is the largest CTR gap at a top-5 position (0.38% against 2.19% and 2.81% on peers); tracked by **#1922** (open).

---

## 2. Post-ship scoring

**Rule applied.** A window is clean only if it starts on or after the deploy. W starts 2026-11-22, so a ship deployed on or before 2026-11-21 is scoreable. I read each thread's earlier comments before writing. **#1322, #1325 and #1336 (all deployed 2026-11-21, each with a "pending — scoreable from 2026-12-22" note and a fired timer) became clean today and were scored once.** The earliest remaining pending date is **2026-12-24**.

### 2a. Scored this run (11 comments)

Misses first.

| issue | thesis | predicted | actual (W) | verdict |
|---|---|---|---|---|
| **#1322** muhurat finder honest count + timezone (PR #1323) | an honest count and a named zone make our best-converting landing more usable | `/muhurat/griha-pravesh` bounce ≤ 20% (baseline 8.7%), ≥ 200 impr | bounce **29.1%** (55 sessions, 39 engaged; Organic 27.1%); 1,447 impr; `muhurat_searched` on 26 of 55 landing sessions (47%) | **MISS** on the stated bar; cause not separable (impr 432 → 1,447, same-day ships #1325/#1336) |
| **#1325** next 5 valid dates on the landing (PR #1328) | answering the date query on the page lifts rank and CTR | position ≤ 5.0 (miss if > 5.5), CTR ≥ 5.9%, bounce ≤ 20% | position **6.7**, CTR **2.56%** (37 / 1,447), bounce **29.1%**; P was 6.5, 4.6% on 432 impr | **MISS on all three** |
| **#1336** shareable GET URL + next valid date (PR #1337) | a share link turns a dead end into a return visit | ≥ 10 Direct/Social sessions landing on `/muhurat` with query params | **0**; one `/muhurat` page_location event with `city, days, event, start`; the `valid_count = 0` clause is not measurable (#1834) | **MISS** |
| #1534 landing × event export | a short-stay landing is classed from a number | `ga4-journeys.json` exists and states `coverage_pct` | file exists and was used (51 landings); **no `coverage_pct` key** | **PARTIAL** |
| #1469 muhurat search count | `muhurat_searched` counted GA4 and server-side | both counts for one window | GA4 **53**; no server-side count exists | **PARTIAL** |
| #1432 / #1437 query → page map | report names the serving page per top query | `page` column filled from export | `gsc-query-page.json`, 1,888 rows, 20% coverage, used in §1 and §4.4 | **MET** (both) |
| #953 page-daily export | a ship can be scored from its own deploy date | ≥ 1 row per page-day | 158 pages, 100% coverage; dated the `/hi/rashifal` jump to 12-11 | **MET** |
| #1448 page_location export | privacy fixes become readable | `dimensions: ["pageLocation"]`, 2 of 2 readable | file valid, 456 of 5,767 events (7.9%) carry a query string; #1066 and #1093 readable but windows not clean | **MET** |
| #2050 docs off in production | public schema removed | 3 of 3 paths 404 | `/docs`, `/redoc`, `/openapi.json` all **404** on production (`build_sha` abedac2c…, contains #2056) | **MET** |
| #2051 security headers + self-hosted htmx | 3 headers; 0 unpkg refs | 3 of 3 headers on `/`, `/kundli`, `/ask`; 0 unpkg | all three headers present on all three paths; 0 `unpkg.com` in served HTML (one Jinja comment in `base.html:191`) | **MET**; the CSP is report-only, so it blocks nothing yet |

**Pattern across the muhurat ships (#1322, #1325, #1336).** Three slices on one page, all MISS on their own bars, shipped the same day, so none can be credited or blamed alone. The site's busiest muhurat page still converts: **47% of landing sessions fire `muhurat_searched`**, the best tool rate of any landing (`/` is 49% for `tool_submitted`). What failed is the *prediction* that the changes would hold a 6–9% bounce and lift position and CTR, while impressions tripled.

**Pattern across the position/CTR theses (#1073, #1074, #1075, #835, now #1325):** every heading, title or on-page edit aimed at a page already at 6–9 has scored MISS. Site impressions rose +55.8% meanwhile, so none was held back by its edit, and none was moved by it either.

**Not scored here, no analyst-verifiable metric.** #2052 (length caps, "2 of 2 fields refuse over-length input in the behaviour suite") and #2053 (`npm audit`, 6 of 6 packages) are CI checks; I did not re-run them.

### 2b. Pending — one note each already on the issue; timers written to `/tmp/analyst-timers.txt` (21 lines)

The scheduled dates are **carried from the 2026-12-21 report's list as posted on each issue**; I did not re-derive each deploy date this run, and #1905 keeps its note date (2027-01-11, an `index-status.json` capture, not deploy + 31).

| issue | scoreable from | | issue | scoreable from |
|---|---|---|---|---|
| #1411, #1416 | 2026-12-24 | | #1771 | 2027-01-09 |
| #1430, #1070 | 2026-12-25 | | #1748, #1905 | 2027-01-11 |
| #1017 | 2026-12-26 | | #1861, #1898 | 2027-01-15 |
| #1600, #1606 | 2026-12-30 | | #1912 | 2027-01-18 |
| #1634, #1637 | 2027-01-01 | | #1969 | 2027-01-19 (likely unscoreable) |
| | | | #1639, #1690, #1926 | 2027-01-31 |
| | | | #1571, #1071 primary | 2027-02-28 |

All 21 issues are closed. Three fewer than yesterday's 24: #1322, #1325 and #1336 are scored.

### 2c. Already scored — verdicts as posted on the issue, not re-measured

| issue | verdict |
|---|---|
| #1075, #1074, #1073, #1065, #835, #518, #1066, #1093 | **MISS** |
| #508 | INCONCLUSIVE by the issue's own rule |
| #1229 | PARTIAL; #1226 cannot be scored as written |
| #528 | MET on the stated metric; thesis NOT met |
| #553 | HIT, weakly attributable |
| #1217, #735, #1069 | MET |

Re-read this run:

| item | reading in W | against |
|---|---|---|
| #735 internal traffic | `admin_sessions` **0 on all 28 days** (`admin_status: ok`) | must be 0 from 2026-11-12: holds |
| #1071 guard | `gochar-2026` position **3.9** | ≤ 7.2: holds (CTR is #1922's) |
| #1066 `city=` | **31 events** (29 `/panchang`, 1 `/`, 1 `/muhurat`) | target 0; W straddles #1771 (2026-12-09); cannot separate which days |
| #1093 / #1912 `email=` | **1 event**, on `/` | #1912 deployed 2026-12-18, inside W: baseline, not a result |
| #528 / #1771 `q=` | **137 events**, all `/ask` | W straddles the 2026-12-09 deploy; clean read from the 2027-01-09 window |

**#1068 GA4 vs server kundli ratio — not computable.** GA4 `kundli_generated` = **64** in W (2026-11-22 → 12-19). `kundli-submissions.json` `window.from` is **2026-11-25** and `non_probe_dates` start there, so **3 of W's 28 days (11-22, 11-23, 11-24) are outside it**, and `ga4-events.json` has no per-day split. I did not divide `fresh_generations` (67) by GA4 and I promise no date.

---

## 3. Confounds, before any delta

| confound | reading |
|---|---|
| Other ships | `git log origin/main --since=2026-11-22`: **488 commits**. Recent: Rashifal 2027 hub + Hindi hub, a dozen 2027 festival `/learn` pages, `/learn` title shortening (#1985, #1982), sitewide `lastmod` (#1902), homepage "Coming up" strip and Yearly card (#1906, #1999, #2003), `img` dimensions (#1998), security headers/htmx (#2056, 2026-12-21, outside W's data), the sade-sati H2 (#1809, 2026-12-11). **No site-level delta can be attributed to any one of them.** |
| Seasonality | Year-end. "rashifal", "gochar 2026" and Hindi daily-horoscope demand follow the calendar. Part of +55.8% impressions is demand, and `gochar-2026` demand may fall as the year ends |
| Mix effect on position | Site daily position jumps **6.8 (12-10) → 11.2 (12-11)** and stays 10.2–11.9. **Not a rank loss:** `/hi/rashifal` went from **179 impressions (11-22 → 12-10)** to **2,967 at about 30 (12-11 → 12-19; 30 clicks)**. Impression-weighted site position **excluding `/hi/rashifal`: 6.62 (12-05 → 12-13) → 7.07 (12-14 → 12-19)**; including it, 7.1 → 11.1 |
| Was the page reachable? | `verify-production.yml`, last 30 runs (2026-12-19 → 12-22): **27 success, 2 failure, 1 cancelled.** Both failures are `workflow_dispatch` runs (2026-12-20 13:22Z, 2026-12-21 04:27Z) with `DEPLOY_GATE: timeout` (no new revision appeared), so inconclusive, not a production failure. `llm-usage.json`: 0 HTTP 5xx over 7 days, 0 LLM fallbacks. Production serves `build_sha` abedac2c… |
| Automated traffic | 244 Direct sessions sit in zero-engagement cohorts (§4.1). Any Direct-based delta is suspect; Organic Search has **0 of 775** sessions in such cohorts |
| GSC freshness | The last 3 days of W (12-17 → 12-19) are the least final; §5 states which findings rest on them |
| Sample size | Per-event counts are small: kundli 64, matching 8, numerology 7, dosha 6, subscribe 1, cta_click 36 |

---

## 4. The owner's levers

### 4.1 Growth

| metric | W | P | change |
|---|---:|---:|---:|
| GA4 sessions | 1,289 | 799 | +490 (+61.3%) |
| GA4 active users | 1,097 | 662 | +435 (+65.7%) |
| GA4 new users | 1,095 | 655 | +440 (+67.2%) |
| Engaged sessions | 453 | 348 | +105 (+30.2%) |
| Engaged rate | 35.1% | 43.6% | −8.5 pp |
| Engagement seconds per engaged session | 227 | 268 | −15% |
| GSC impressions / clicks (page-row sum) | 47,968 / 618 | 30,795 / 409 | +55.8% / +51.1% |
| GSC CTR | 1.29% | 1.33% | flat |
| Discover clicks / impressions | **0 / 0 on all 28 days** | | none; a `google / organic` spike is search, not Discover |

**By channel (`ga4-trend.json`; users not summed):**

| channel | sessions W / P | engaged W / P | engaged rate W / P |
|---|---:|---:|---:|
| Organic Search | 775 / 516 (+50.2%) | 400 / 293 | 51.6% / 56.8% |
| Direct | 505 / 281 (+79.7%) | **49 / 54** | **9.7% / 19.2%** |
| AI Assistant | 7 / 4 | 3 / 1 | too small |
| Unassigned, Organic Social, Referral | 3 / 1 / 1 | 0 / 1 / 0 | too small |

**Page groups driving it (`gsc-trend-page.json`, impressions P → W):** `7th-lord-placement-marriage-guide` 1,560 → 5,653 (clicks 16 → 84); **`/hi/rashifal` 14 → 3,146 (0 → 31 clicks)**; `gochar-2026` 3,326 → 5,209 (clicks 27 → 20); `jupiter-in-10th` 2,192 → 3,926; `planets-in-7th-house` 1,448 → 2,515; `muhurat/griha-pravesh` 432 → 1,447; `saturn-in-10th` 504 → 1,234. **Fallers:** `rahu-mahadasha-ketu-antardasha` 3,424 → 1,673; `debilitated-sun-career` 2,904 → 1,703; `sade-sati` flat on impressions, clicks 19 → 10, position 6.6 → 12.5.
**Seasonal vs structural:** evergreen pages (7th-lord, jupiter-in-10th, saturn-in-10th) rose, so part is structural; `/hi/rashifal` and `gochar-2026` follow the calendar.

**Returning users (user-days, not people).** `ga4-trend.json`: W **109 user-days, 9.1%** vs P **89, 12.0%**, `share_delta_pp` **−2.9**. Both blocks `status: ok`, both ≥ 50 user-days (W 1,200 active user-days, P 743), so the share is **down**. `ga4-daily.json` states 9.5% for the same days over a different denominator; I use the trend figure for the comparison. The base is small: a direction, not a size.

**`admin_sessions`:** **0 on all 28 days**, `admin_status: ok`. No internal-traffic leak.

**Spike and watch days.** `spikes` is **empty** (rule: ≥ max(2 × median, median + 10, 15); median 41 active users). `watch` has **6 days** (the same six as yesterday):

| date | active users | top source → landing | zero-engagement sessions | GSC clicks that day | read |
|---|---:|---|---|---:|---|
| 2026-12-05 | 62 | google/organic → `jupiter-in-10th-house-career` (5) | 15 of 45; Singapore 8, Indonesia 3, Vietnam 2 | 29 | mixed |
| 2026-12-06 | 52 | google/organic → `saturn-in-10th-house-career` (5) | engaged 37%, 93.6 s | 27 | **real readers** |
| 2026-12-08 | 60 | Direct → `planets-in-7th-house-marriage` (5) | 20 of 55; Singapore 8, US 7, China 3 | 31 | mixed |
| 2026-12-11 | 52 | google/organic → `7th-lord…` (7) | **30 of 48; Singapore 16** | 23 | **mostly automated** |
| 2026-12-15 | 67 | Direct → `7th-lord…` (11, 0 engaged) | 18 of 56; Singapore 14 | 24 | mixed |
| 2026-12-16 | 51 | google/organic → `7th-lord…` (8) | **26 of 39; Singapore 12** | 21 | **mostly automated** |

GSC clicks on all six days sit at 21–31 against a W range of 12–36, and Discover is 0, so none is a search spike. **None is growth.**

**Automated share of Direct (`ga4-cohorts.json`, W only; no P cohort file, so no netting).** Headline: *244 of 505 Direct sessions fall in cohorts with ≥ 20 sessions and 0% engagement.*

| Direct cohort | sessions | engaged |
|---|---:|---:|
| Chrome / desktop / **Singapore** | 197 | 0 |
| Android WebView / mobile / **China** | 26 | 0 |
| Chrome / desktop / **China** | 21 | 0 |
| Chrome / desktop / United States | 55 | 2 (3.6%; not zero, not counted) |
| **Direct outside the 244** | **261** | **49 (18.8%)** |

244 is a **lower bound**: 182 more Direct sessions sit in cohorts under 20 sessions and are not judged. Organic Search has **0 of 775** sessions in such cohorts, so organic growth is not a bot effect. The Singapore cohort read 131 → 167 → 178 → 193 → **197** across the last five runs (windows overlap: a slide, not five counts). Tracked by **#1364** (open).

### 4.2 Where time is spent (`ga4.json` folded by landing; `verify-first.json`; W)

| landing | sessions | engaged | rate | avg engagement s | pages/session |
|---|---:|---:|---:|---:|---:|
| `/learn/7th-lord-placement-marriage-guide` | 120 | 44 | 37% | 74 | 1.33 |
| `/` | 77 | 43 | 56% | **217** | **4.34** |
| `/learn/jupiter-in-10th-house-career` | 56 | 28 | 50% | 101 | 1.11 |
| `/muhurat/griha-pravesh` | 55 | 39 | **71%** | 63 | 1.91 |
| `/learn/planets-in-7th-house-marriage` | 49 | 10 | **20%** | 16 | 1.04 |
| `/learn/rahu-mahadasha-ketu-antardasha` | 44 | 19 | 43% | 131 | 1.47 |
| `/learn/career-during-sade-sati` | 42 | 21 | 50% | **200** | 1.93 |
| `/learn/gochar-2026-planetary-transits` | 41 | 7 | **17%** | 23 | 1.07 |
| `/learn/rahu-mahadasha-career-problems` | 37 | 8 | 22% | 70 | 1.32 |
| `/learn/chronic-health-issues-kundli` | 30 | 14 | 47% | **223** | 3.04 |
| `/hi/rashifal` | 24 | 13 | 54% | 29 | 1.55 |

**Short-stay landings, classed (`ga4-journeys.json` events per landing).** `7th-lord`, `planets-in-7th-house` and `gochar-2026`: the low rate sits in **Direct** (2 of 34, 0 of 23 and 0 of 23 engaged) while Organic readers engage at 37–45% → **automated, not bad-intent**; the journeys file shows no tool event from them (`planets-in-7th-house`: scroll 2; `gochar-2026`: scroll 1). `rahu-mahadasha-career-problems` (22% overall) is the only one with a genuine low rate among Organic readers on a ~20-session base; its 4 scroll, 1 `kundli_generated`, 1 `cta_click` events say it is not broken. `shukra-venus-in-vedic-astrology` (21 sessions, 0 engaged, 16 Direct) and `gochar-2027-planetary-transits` (19 sessions, 1 engaged, 17 Direct) have no events at all: **automated**.

**Tool funnels (W; per-tool split unavailable, #1834).** Sessions by landing type (`ga4-journeys.json`):

| landing group | sessions | with `tool_submitted` | with `kundli_generated` | with `cta_click` |
|---|---:|---:|---:|---:|
| `/learn/*` landings | 963 (74.5% of 1,292 row-sessions) | **29 (3.0%)** | 23 (2.4%) | 26 (2.7%) |
| `/` | 77 | **35 (45%)** | 25 (32%) | 1 |
| `/muhurat/griha-pravesh` | 55 | 26 (47%) | 0 | 0 (`muhurat_searched` 26) |

Learn articles carry three quarters of landings and send about 3% of them to a tool; the home page and the griha-pravesh page send about half. **#2069** (open) tracks the learn-page CTA.

| event (W, `ga4-events.json`) | count | note |
|---|---:|---|
| `tool_submitted` | 249 | all tools; not splittable |
| `ask_answered` | 104 | |
| `kundli_generated` | 64 | 5.0 per 100 sessions, as events not sessions |
| `muhurat_searched` | 53 | |
| `cta_click` | 36 | top: `chronic-health…` → `/` 5, `name-numerology-explained` → `/numerology` 4, `rahu-mahadasha-ketu-antardasha` → `/dasha` 3. **No row from `7th-lord…`**, the top band page |
| `share` | 26 | |
| `matching_completed` / `numerology_completed` / `dosha_check_completed` | 8 / 7 / 6 | |
| `subscribe_completed` | **1** | |
| `tool_error` | 1 | |

Server-side fresh kundlis (`kundli-submissions.json`, 2026-11-25 → 12-21, last day partial): **67 non-probe**, all 27 marked days non-probe, 1 day unknown. Not compared with GA4 (§2c).

### 4.3 Errors

| source | reading (`llm-usage.json`, 7 days 2026-12-16 → 12-22; 5xx recorded on 7 of 7 days) | tracked? |
|---|---|---|
| LLM fallbacks | **0** | n/a |
| HTTP 5xx | **0** | n/a |
| `verify-production.yml`, last 30 | 27 success, 2 failure (both `DEPLOY_GATE: timeout` dispatches, inconclusive), 1 cancelled | no issue needed |
| LLM calls | **141**, **109 cache hits (77%)**; 264,053 in / 31,460 out tokens | |
| By route: calls, hit rate, tokens per call | `natal` 93, 88%, 6,690; `rashifal` 28, 92%, 4,361; `ask` 15, **0%**, 1,997; `today` 5, 20%, 1,962 | |
| Token ceiling | `peak_day_measured_tokens` **140,856** on 2026-12-18; `peak_day_model_tokens` **79,826** on `openai/gpt-oss-20b` the same day = **40%** of the ~200,000 TPD ceiling for that model | no fallback occurred |

`peak_day_tokens` (15,455) and `peak_day_measured_tokens` (140,856) differ 9× and the file does not define the first; I do not call 140,856 a breach because the ceiling is per model. `rashifal`'s `measured_calls` (35) exceeds its `calls` (28); I did not resolve that. `ask` at 0% hits is expected (per-visitor prompts).

### 4.4 Search demand (visible query share only, **20%** of impressions; partial; W)

| theme | impressions W (P) | position | existing page | note |
|---|---|---:|---|---|
| rashifal cluster: `rashifal` 1,204, `aaj ka rashifal` 545, `today rashifal` 210, `rashifal today` 150, `आज का राशिफल` 144, `राशिफल` 91, `rashi bhavishya` 74 | **~3,000 across 152 queries (all new; 0 in P for `rashifal`)** | 25.8–47 | **`/hi/rashifal`** serves 152 visible queries (2,996 impr); English `/rashifal` has 163 impr at 7.5 | the largest visible cluster. The Hindi page runs about 10 to 20 impressions a day to 12-10, then 265–417 a day from 12-11. Do not add a second page. Hindi URLs are #124 (open); the Rashifal 2027 hub is #1920/#1978 (open) |
| `jupiter in 10th house`, `guru in 10th house`, `jupiter 10th house` | 322 (121), 114, 76 | 8.1, 8.0, 8.8 | `jupiter-in-10th-house-career` | head terms sit at 8 on a 6.7 page average |
| `7th house lord saturn in 12th house spouse`, `7th lord`, `7th lord in 7th house spouse meeting` | 121, 92, 58 (all new vs P) | 8.0–9.1 | `7th-lord-placement-marriage-guide` | |
| `rahu mahadasha ketu antardasha` (+ `…and ketu antardasha effects`) | 140 (362), 54 | 8.2 (6.3), 7.8 | `rahu-mahadasha-ketu-antardasha` | head query impr −61% at +1.9 positions (**#1791**) |
| `sun debilitated in which sign` + variants | 62 (341), 36 (156), 35 (75) | 8.4, 8.9, 7.6 | `debilitated-sun-career` | −82% on the head query; page clicks flat |
| `which mahadasha is best for career` | 47 | 8.9 | served by `rahu-mahadasha-career-problems` | |
| `aries sade sati start and end date` | 53 | 10.2 | `sade-sati` | |
| `after how many years sade sati comes`, `sade sati comes after how many years`, `next sade sati` | 28, 28, 26 | 21–59 | `sade-sati` | definitional queries sit far below the band |
| `yes` → `gochar-2026` | 55 | 3.6 | | one-word query, not interpreted |

Queries with **no page**: none found in the visible 20%. Every top query maps to an existing page (`gsc-query-page.json`; `bhagya chart` has an empty page field, 52 impr at 4.9, which I read as the brand query and did not interpret).

### 4.5 Content opportunities (festival dates from `festivals.py` only)

`FESTIVALS_BY_DATE` holds **three** dates between 2026-12-22 and 2027-02-20.

| date | festival (registry) | days out | existing page | index state (`index-status.json`, generated 2026-12-22T02:58Z) | W impr |
|---|---|---:|---|---|---:|
| 2026-12-23 | Dattatreya Jayanti | **1** | `/learn/dattatreya-jayanti-2026/` | **URL unknown to Google** | 0 |
| **2027-01-15** | Makar Sankranti; Pongal | 24 | `/learn/makar-sankranti-2027/`; `/learn/pongal-2027/` | **URL unknown to Google**; **Discovered, not indexed** | 0 / 0 |
| 2027-02-11 | Vasant Panchami | 51 | `/learn/vasant-panchami-2027/` | Submitted and indexed, crawled 2026-12-12 | 22 (position 10.0) |
| (passed 2026-12-20) | Gita Jayanti | | `/learn/gita-jayanti-2026/` | Discovered, not indexed: never crawled by its own date | 0 |

The pages exist for every date. The gap is **indexing**, not content: Dattatreya Jayanti is tomorrow and unknown to Google; Makar Sankranti is 24 days out. **#1749**, **#1636**, **#2048** are open. **Annual pages whose year is ending:** `gochar-2026` (5,209 impr, position 3.9) is the site's top page; `gochar-2027-planetary-transits` is indexed with **104 impr** (crawled 2026-12-13). `/learn/rashifal-2027/` is indexed, 5 impr; its Hindi twin `/hi/learn/rashifal-2027/` is **Discovered, not indexed**.

### 4.6 Index status (`index-status.json`, 243 of 243 inspected)

| coverageState | URLs |
|---|---:|
| Submitted and indexed | **197** |
| Crawled – currently not indexed | 21 |
| Discovered – currently not indexed | 18 |
| URL is unknown to Google | 7 |
| **not indexed, total** | **46** |
| canonical mismatch / blocked | 0 / 0 |

`stale_in_index` is **188 of 243**, dominated by shared commit timestamps (sitewide edits), not 188 content changes. The eight highest-impression pages are all flagged stale: `/hi/rashifal` (last crawl 2026-12-10, a day before its impressions jumped), `/muhurat/griha-pravesh` (last crawl 2026-12-09), `sade-sati`, `rahu-mahadasha-ketu-antardasha`, `jupiter-in-10th`, `marriage-mahadasha-timing`, `planets-in-7th-house`, `7th-lord` (crawls 12-10 → 12-15). Not-indexed pages with impressions: **5** (`/learn/venus-remedies/` 54, `second-marriage-yoga-kundli` 19, `11th-lord-placement-gains-guide` 17, `love-vs-arranged-marriage-kundli` 13, `/rashifal/virgo` 1); tracked by **#2070**. `/muhurat`, `/dasha`, `/panchang` are all **Discovered, not indexed** (`/dasha` was "unknown to Google" on 12-21; **#1714**).

### 4.7 Privacy-fix state (`ga4-page-locations.json`, W; 456 of 5,767 events carry a query string)

| param | events in W | fix | read |
|---|---:|---|---|
| `q` | **137**, all `/ask` | #528, #1771 (2026-12-09) | W straddles the deploy; clean from the 2027-01-09 window |
| `city` | **31** (`/panchang` 29) | #1066 (2026-11-15), #1771 | still present; cannot say whether after 2026-12-09 (no per-date split) |
| `email` | 1 (`/`) | #1912 (2026-12-18) | baseline |
| `token` | 0 | | |
| `c` | 319 (`/ask`) | n/a | the question *category*, not the question |

### 4.8 The exports wired 2026-12-08

All five present. `gsc-query-page.json` served §1 and §4.4 (20%); `gsc-page-daily.json` explained the position jump (§3) and found the step in §5; `ga4-page-locations.json` §4.7; `ga4-journeys.json` §4.2 (the `tool`, `event_type`, `mode` splits are unavailable, #1834; the file has no `coverage_pct`, scored on #1534); `ga4-cohorts.json` §4.1.

### 4.9 Measurement gaps (last three reports: `2026-12-19.md`, `2026-12-20.md`, `2026-12-21.md`)

| gap | in all three? | open issue | action |
|---|---|---|---|
| Query export is ~20% of impressions | yes | none possible (Google withholds) | page-level proxies |
| Per-tool GA4 funnel (custom dimensions unregistered) | yes | **#1834** | none |
| #1068 ratio not computable | yes | collector exists | not computable while the GA4 window starts before the collector's `window.from` (2026-11-25) |
| No P-window cohort file | yes | **#1364** | none |
| `city=`/`q=` events cannot be split by date | no | #1237 | not filed; the 2027-01-09 clean window resolves it |
| No server-side `muhurat_searched` count | **no** (first time stated, on #1469) | none | **not filed**: it is new this run, so the three-report rule is not met; if it recurs, file one |
| `ga4-journeys.json` carries no `coverage_pct` | no (first time, on #1534) | #1534 is closed | not filed: same reason |

**No new gap issue filed.** Every repeated gap has an open issue or cannot be recovered.

---

## 5. Decay and CTR outliers

| finding | comparison that makes it one | issue |
|---|---|---|
| **Site impressions excl. `/hi/rashifal`: −27% a day from 2026-12-14** | 1,823 a day (12-05 → 12-13, 16,411) → 1,332 a day (12-14 → 12-19, 7,989); clicks 24.2 → 15.3 a day; position 6.62 → 7.07. Five pages carry ~59% of the loss: `gochar-2026` 225 → 83, `jupiter-in-10th` 159 → 78, `sade-sati` 90 → 16, `planets-in-7th-house` 108 → 67, `griha-pravesh` 66 → 28 | **#2074 filed** |
| `rahu-mahadasha-ketu-antardasha` | impr 3,424 → 1,673 (−51%), clicks 61 → 35, position 6.4 → 7.2 | **#1791** open |
| `debilitated-sun-career` | impr 2,904 → 1,703 (−41%), position 6.5 flat, clicks 16 → 14 | none; flat position with flat clicks means a lost low-click query or demand, not a rank loss. A 20% query view cannot say which |
| **`sade-sati` position 6.6 → 12.5** | W 2,049 impr / 10 clicks. Daily impressions 88, 81, 88 on 12-11 → 12-13, then 37, 23, 13, **6, 7, 7** on 12-14 → 12-19; position 4.3, 14.5, 23.9, 19.9 on 12-16 → 12-19. The H2 shipped 2026-12-11 (#1809, tracked on **#1748**, pending to 2027-01-11) | folded into **#2074**. Yesterday I did not file it because it rested on five days; it is now **six** (three with ≥ 4 days of GSC finality) |
| `gochar-2026` CTR 0.38% at position 3.9 | peers 2.19% at 5.3 and 2.81% at 4.8 | **#1922** open |
| `planets-in-7th-house-marriage` CTR 0.72% at 6.6 (2,515 impr) | band median 1.24% | none; I do not propose the change |
| `panch-mahapurush-yoga` CTR 0.66% at 7.7 (1,215 impr) | band median 1.24% | none |

---

## 6. What I could not determine, and the single measurement that would settle it

| gap | why | measurement |
|---|---|---|
| Whether +55.8% impressions is demand or work | 488 commits, seasonal calendar, no holdout | none; a page ship scored from its own deploy date (`gsc-page-daily.json`) is the only attributable read |
| Whether the 12-14 step (#2074) is Google-side, seasonal, or decay | the query export is 20%, and the last days of GSC are least final | the next run's window, then the 2026-12-23 → 12-29 daily series from `gsc-page-daily.json` |
| Why `/hi/rashifal` gained about 2,800 impressions from 12-11 | no query history before it; I do not attribute. Its last crawl is 2026-12-10 | the P-window query rows for that page (the 20% view shows none in P) |
| Whether the muhurat ships (#1322, #1325, #1336) hurt or helped | three ships on one page the same day, impressions ×3.4 in the same window | none available; the `muhurat_searched` rate (47%) is the number to hold later changes to |
| Whether `valid_count = 0` searches ever led to a share-URL landing (#1336) | `valid_count` is not an exported dimension | register the custom dimension (#1834, an owner step) |
| Direct automated share beyond the 244 | 182 more Direct sessions sit in cohorts under 20 | a P-window cohort file (#1364) |
| Whether `city=` is leaking after 2026-12-09 | the export has no date column | `fetch_ga4.py --page-locations --days 7` from 2026-12-10, or the 2027-01-09 window |
| Whether the 21 carried timer dates are still each deploy + 31 | I copied them from the 2026-12-21 list | a per-issue deploy-date check on each |
| `/rashifal-2027` mobile engagement (#1969) | 15 sessions in 28 days, 1 engaged | enough traffic; may never reach 10 engaged |

---

## 7. Filed / posted this run

| action | where |
|---|---|
| **score posted, MISS** | **#1322**, **#1325**, **#1336** |
| score posted, PARTIAL | #1534, #1469 |
| score posted, MET | #1432, #1437, #953, #1448, #2050, #2051 |
| issue filed | **#2074** — site impressions excl. `/hi/rashifal` −27% a day from 2026-12-14 (Evidence Block passes `verify_issue_evidence.py`) |
| pending notes | none new: every issue pending a clean window already has its one note |
| timers written | `/tmp/analyst-timers.txt`, **21 lines** (24 yesterday minus the three scored today) |
| not scored | #2052, #2053 (CI metrics), #1076 (its metric needs a ≥ 56-day series; the export holds 28 days) |
