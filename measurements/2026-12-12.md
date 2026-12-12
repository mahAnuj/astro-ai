# Analyst report — 2026-12-12

**W** = 2026-11-12 → 2026-12-09 (28 days, last 3 days excluded; GSC and GA4). **P** = 2026-10-15 → 2026-11-11. Every number below is read from this run's files unless it says otherwise.

## 0. Coverage first

| Export | Dimension | Coverage (W) | Truncated |
|---|---|---|---|
| `gsc-band.json` / `gsc-all.json` | page | 100% of 40,628 impressions (page rows sum to 40,737) | no |
| `gsc-trend-query.json`, `gsc-query-page.json` | query | **15%** (Google withholds the rest; cannot be recovered) | no |
| `ga4.json` | landing × channel | 100% of 1,076 sessions (rows sum 1,078) | no |
| `ga4-daily.json` | date | 28 of 28 days with traffic; daily sessions sum 1,081 vs 1,076 in `ga4.json` (+5, 0.5%, same gap as earlier reports, not filed) | n/a |
| `ga4-cohorts.json` | channel × browser × device × country | 101%; top 50 of 152 cohorts listed | no |
| `ga4-journeys.json` | landing × event | 82 rows, 25 landings; `splits.tool/event_type/mode` **unregistered** | no |
| `index-status.json` | sitemap URL | 223 of 223 inspected | `partial: false` |
| `gsc-discover.json` | day | 0 impressions, 0 clicks on all 28 days | n/a |

Per-query statements below describe the 15% visible share only. The objective's "ten highest-impression queries" cannot be named from this export.

## 1. The 6–20 position band vs OBJECTIVE.md (GSC, page dimension, W)

Band: 85 pages at average position 6–20, **28,747 impressions (71% of the property's 40,628), 394 clicks, weighted CTR 1.37%**. `emitted_coverage_pct` 71. A page's position is its average across its queries. The median CTR in the band is 0 (most rows have no clicks), so the benchmark is the weighted 1.37%.

| # | Page | Impr | Clicks | CTR | Pos | Opportunity | Status |
|---|---|---:|---:|---:|---:|---:|---|
| 1 | /learn/7th-lord-placement-marriage-guide/ | 3,788 | 53 | 1.40% | 6.8 | 174.3 | edited 2026-12-01 (#1643); crawled 12-10, not stale |
| 2 | /learn/jupiter-in-10th-house-career/ | 3,531 | 45 | 1.27% | 6.7 | 166.9 | #1073 shipped 11-16; score due 12-17 |
| 3 | /learn/planets-in-7th-house-marriage/ | 2,314 | 17 | **0.73%** | 6.6 | 121.8 | **stale in Google's index** (crawled 11-25, changed 12-01); 34 landing sessions, **10.8 s** per session |
| 4 | /learn/sade-sati/ | 2,194 | 17 | 0.77% | **11.9** | 114.6 | position fell 6.6 → 11.9 (see §3); **stale** (changed 12-11 after the 12-10 crawl) |
| 5 | /learn/debilitated-sun-career/ | 2,105 | 18 | 0.86% | 6.2 | 108.3 | #835 pending (12-14) |
| 6 | /learn/rahu-mahadasha-ketu-antardasha/ | 1,711 | 35 | 2.05% | 7.2 | 67.7 | **impressions −55% vs P** (§3); #1791 open |
| 7 | /learn/panch-mahapurush-yoga/ | 1,230 | 14 | 1.14% | 8.0 | 59.8 | |
| 8 | /learn/saturn-in-10th-house-career/ | 1,101 | 22 | 2.00% | 6.7 | 44.1 | **stale** (crawled 11-04, changed 11-27) |
| 9 | /learn/rahu-in-vedic-astrology/ | 741 | 3 | **0.40%** | 8.3 | 41.5 | **stale** (crawled 11-11, changed 11-14) |
| 10 | /learn/mangal-mars-in-vedic-astrology/ | 720 | 6 | 0.83% | 7.9 | 37.2 | |

**Against the objective:** no page in the ten largest band pages reached the top 5 in W. One page left the band upward and is not in this table: `/learn/gochar-2026-planetary-transits/` (position 4.1, §2).

## 2. CTR outliers (benchmark: band's own weighted CTR 1.37%, GSC W)

| Page | Impr | Clicks | CTR | Pos | Click gap at 1.37% | Note |
|---|---:|---:|---:|---:|---:|---|
| /learn/gochar-2026-planetary-transits/ | 5,864 | 26 | **0.44%** | 4.1 | **≈ 54** | the largest gap on the site. #1600 (title/description, deployed 2026-11-29) pending, scoreable 2026-12-30. 10 days before vs 10 days after the deploy, from `gsc-page-daily.json`: CTR 0.62% (11/1,764) → 0.32% (8/2,507), position 4.29 → 3.91. **Interim, not a score:** Google crawled the page 2026-12-10, so most of the after window ran on the old snippet. 46 landing sessions, 31.9 s per session |
| /learn/planets-in-7th-house-marriage/ | 2,314 | 17 | 0.73% | 6.6 | ≈ 15 | stale index; 10.8 s per session |
| /learn/sade-sati/ | 2,194 | 17 | 0.77% | 11.9 | ≈ 13 | position issue, not a snippet issue |
| /learn/debilitated-sun-career/ | 2,105 | 18 | 0.86% | 6.2 | ≈ 11 | #835 pending |
| /learn/rahu-in-vedic-astrology/ | 741 | 3 | 0.40% | 8.3 | ≈ 7 | stale index |

Over-performers (same window): `/muhurat/griha-pravesh` 3.35% (36 clicks on 1,076), `/learn/10th-lord-in-6th-house-career/` 3.41% (26 on 762), `/learn/rahu-mahadasha-ketu-antardasha/` 2.05%.

## 3. Decay (GSC page, W vs P)

| Page | Impr P → W | Clicks P → W | Pos P → W | Reading |
|---|---|---|---|---|
| /learn/rahu-mahadasha-ketu-antardasha/ | 3,778 → 1,711 (−55%) | 57 → 35 | 6.5 → 7.2 | the biggest loser. Query view (15% coverage): "rahu mahadasha ketu antardasha" 401 → 135 impressions at position 7.3 → 6.7, so position held while impressions fell. #1075 (deployed 2026-11-16) is the ship on this page and sits inside the window; **it cannot be scored, and the decay cannot be pinned on it or on anything else.** #1791 tracks the fall |
| /learn/debilitated-sun-career/ | 2,580 → 2,105 (−18%) | 14 → 18 | 6.6 → 6.2 | query "sun debilitated in which sign" 242 → 170 |
| /learn/sade-sati/ | 2,011 → 2,194 (+9%) | 13 → 17 | 6.6 → **11.9** | position lost, impressions held |
| /learn/pushya-nakshatra/, rohini-nakshatra, jupiter-remedies, vivah-muhurat-2027, dhana-yoga-wealth-combinations | 153 / 51 / 47 / 45 / 40 → **0** | | | five pages gone from search entirely. `vivah-muhurat-2027` is "Crawled - currently not indexed" and `rohini-nakshatra` is too. #1690 and #1636 cover part of this |
| /learn/ashwini-nakshatra/ | 97 → 2 | 1 → 0 | 7.6 → 4 | "Crawled - currently not indexed" |
| /learn/diwali-muhurat-2026/ | 74 → 4 | | | seasonal: Diwali has passed |

Site level: 121 pages with impressions in W vs 140 in P.

## 4. Score of closed issues (thesis + metric)

Checked: 305 issues closed since 2026-10-28 carry `thesis:` and `metric:` lines; most are deterministic (grep or gate) and carry "no GSC claim". Those with a GA4/GSC metric were read against their own earlier comments.

### Posted this run

| Issue | Verdict | Predicted | Actual |
|---|---|---|---|
| **#735** admin sessions in GA4 | **MET** | `/admin*` landings 14 → 0 | **0** landings and `admin_sessions` 0 on all 28 days (W 2026-11-12 → 12-09, clean: deploy 2026-11-11). Secondary `(not set)` landing: 14 of 1,076 sessions, unexplained, not filed |
| **#1408** day-coverage field on kundli totals | **MET** | 0 → 1 field by 2026-12-18 | `totals.non_probe_dates` present, 18 dates (11-24 → 12-11) |

### Pending (window not clean; the one note is already on each issue, timers re-written to `/tmp/analyst-timers.txt`)

| Issue | Scoreable from | Note |
|---|---|---|
| #835 debilitated-sun query clicks | 2026-12-14 | |
| #1066, #1093 `city=` / `email=` out of GA4 | 2026-12-16 | `ga4-page-locations.json` W shows `email=` 0, `city=` **22 events** (21 on /panchang). W starts 2026-11-12, three days before the 11-15 deploy, so this is **not** a score; a clean window starts 11-15 |
| #1075, #1073, #1074 | 2026-12-17 | interim for #1075 / #1073 in §3 and §1; not scored |
| #1072, #1068, #1071 (guard) | 2026-12-18 | #1068: kundli ratio **not computable**, see §7 |
| #1226, #1229 | 2026-12-19 | #1226 cannot be scored as written, see below |
| #1065 | 2026-12-20 | |
| #1322, #1325, #1336 | 2026-12-22 | `/muhurat/griha-pravesh` interim: CTR 3.35% at position 6.7 on 1,076 impressions, vs the target of position ≤ 5.0 and CTR ≥ 5.9%. Not clean until 12-22 |
| #1411, #1416 | 2026-12-24 | `tool_error` has 1 event in W; per-tool split unavailable |
| #1070 | 2026-12-25 | blocked on #1834 (filed this run) |
| #1017 | 2026-12-26 | |
| #1600, #1606 | 2026-12-30 | |
| #1771 | 2027-01-09 | `q=` is still on **132 events** (all `/ask`) in W; W starts 12-03, six days before the 12-09 deploy, so not a score |
| #1639, #1690 | 2027-01-31 | |
| #1571, #1071 (main) | 2027-02-28 | |

**Unscoreable as written:** #1226 (`tool_submitted` for ≥ 6 of 9 tools): the total is 188 events in W, but `customEvent:tool` is not registered, so no per-tool count exists. #1229: `login` has no event row in W (`share` 15, `language_switched` 3, `subscribe_completed` 0); the events began 2026-11-18, so W holds partial history.

### Misses from earlier scores, kept visible (read from the issues' own comments, not re-measured here)

| Issue | Verdict posted | Date |
|---|---|---|
| #426 | **MISS** on the position guard | 2026-12-03 |
| #685 | INCONCLUSIVE by its own rule, not a pass | 2026-12-04 |
| #508 | INCONCLUSIVE, the ranking gain it started from is gone | 2026-12-04 |
| #518 | **MISS** on the secondary target; primary click metric unmeasured | 2026-12-07 |
| #528 | metric met, **thesis not met** (130 events still carried the question) | 2026-12-10 |

## 5. Confounds

| Confound | Reading |
|---|---|
| Concurrent ships | `git log origin/main --since=2026-11-12` shows **554 commits**. Content and SEO ships in W: 11-16 (#1075, #1073, #1074), 11-21 (#1325, #1336, #1322), 11-24 (#1440), 11-29 (#1602 gochar-2026), 12-01 (#1643 7th-lord and planets-in-7th, #1647, #1645), 12-04 (#1693 links), 12-05 (#1716), 12-08/09/10 (#1757, #1769, #1775, #1785 festival pages). Six pages carry a ship inside W, so **no site-level delta is attributable to one ship** |
| Seasonality | Gochar interest rises into the new year: `gochar-2026` alone is +4,469 of the +15,785 net page-impression gain (28%). Six pages (gochar-2026, 7th-lord, jupiter-in-10th, planets-in-7th, saturn-in-10th, griha-pravesh) are +11,723 (74%). Festival demand is not visible in W: the next listed festival is 2026-12-14 |
| Index lag | **113 of 223** URLs changed after Google's last crawl (`index-status.json`). `sade-sati`, `planets-in-7th-house-marriage`, `saturn-in-10th-house-career` and `rahu-in-vedic-astrology` are among the top-impression stale pages. A title or lead edit Google has not re-fetched cannot have moved CTR |
| Was the page reachable? | `verify-production.yml`, last 30 runs: 24 success, **3 failure** (2026-12-08 20:24Z, 12-10 02:54Z, 12-11 20:23Z), 3 cancelled. I did not read a failure cause; the log I pulled shows the deploy-gate script header only. `llm-usage.json` L7: 0 HTTP 5xx on the 5 recorded days, 0 LLM fallbacks. No outage is visible in what I read |
| Sample size | 1,076 sessions in 28 days. Most per-page deltas are 5 to 30 sessions |
| Automated traffic | §6 |

## 6. The owner's levers

### 6.1 Growth (W vs P)

| Metric | P | W | Change | Source |
|---|---:|---:|---:|---|
| GA4 sessions | 703 | 1,076 | **+53.1%** | `ga4-trend.json` |
| GA4 active users | 578 | 898 | +55.4% | `ga4-trend.json` |
| GA4 new users | 567 | 900 | +58.7% | `ga4-trend.json` |
| GA4 engaged sessions | 295 | 437 | +48.1% | `ga4-trend.json` |
| GA4 engagement seconds | 71,230 | 107,866 | +51.4% | `ga4-trend.json` |
| GSC impressions (page rows) | 24,952 | 40,737 | +63% | `gsc-trend-page.json` |
| GSC clicks | 320 | 548 | **+71%** | `gsc-trend-page.json` |
| Returning share of daily active users (user-days) | 13.7% (90 of 658) | 9.4% (93 of 989) | **−4.3 pp, down** | `ga4-trend.json`, both windows `status: ok`, ≥ 50 user-days |

| Channel | Sessions P → W | Engaged sessions P → W | Engaged rate W |
|---|---|---|---:|
| Organic Search | 391 → 698 (+78.5%) | 213 → 389 (+82.6%) | 55.7% |
| Direct | 296 → 373 (+26.0%) | 74 → 46 (**−37.8%**) | **12.3%** |
| AI Assistant | 11 → 6 | 7 → 2 | 33% |
| Unassigned | 5 → 2 | 1 → 0 | 0% |

- **Structural or seasonal:** Organic Search adds 307 of the 373 extra sessions (82%). Within W, the first 14 days vs the last 14: GSC impressions 16,522 → 24,106, clicks 234 → 314, GA4 sessions 446 → 635. The rise is a trend across W, not a single day. Position held at 6.0–7.6 in W except 2026-11-28 → 11-30 (8.8, 8.3, 9.4). The gain is concentrated in six pages (§5).
- **Direct is not growth.** It added 77 sessions and lost 28 engaged sessions. **122 of 373 Direct sessions (33%) sit in two cohorts of ≥ 20 sessions at 0% engagement**: Chrome desktop Singapore 99, Android WebView China 23. This is a lower bound; 175 more Direct sessions sit in cohorts under 20 and are not judged. A P-window cohort export does not exist, so **Direct growth net of automation is not determinable.** Organic Search has 0 flagged cohorts. #1364 and #1638 are open.
- **Discover:** 0 impressions and 0 clicks on all 28 days. Every anomaly day that said "google/organic with flat clicks usually means Discover" is therefore not Discover.
- **Spike days:** `ga4-anomalies.json` lists 0 spikes and 7 watch days (+1 omitted). Source of each:

| Date | Active users | Source and landing | Engagement | GSC impr / clicks | Reading |
|---|---:|---|---|---|---|
| 2026-11-15 | 51 | google organic → `rahu-mahadasha-ketu-antardasha` (6) | 30% engaged, 52.9 s | 1,110 / 14 | real readers |
| 2026-11-28 | 48 | direct → `/matching` (2) | **20 of 41 zero-engagement**, Chrome desktop Singapore 17 | 1,475 / 16 | **~49% automated-looking**; not growth |
| 2026-12-02 | 43 | google organic → `7th-lord` (4) | **16 of 41 zero-engagement** (Singapore 6, China 3, Safari India 4) | 1,717 / 29 | ~39% automated-looking |
| 2026-12-05 | 62 | google organic → `jupiter-in-10th` (5) | **15 of 45 zero-engagement** (Singapore 8, Indonesia 3, Vietnam 2) | 1,918 / 29 | ~33% automated-looking; the rest real readers |
| 2026-12-06 | 52 | google organic → `saturn-in-10th` (5) | 37% engaged, 93.6 s | 1,970 / 27 | real readers |
| 2026-12-08 | 60 | direct → `planets-in-7th-house-marriage` (5) | **20 of 55 zero-engagement** (Singapore 8, US 7, China 3) | 1,840 / 31 | ~36% automated-looking |
| 2026-12-09 | 43 | google organic → `career-during-sade-sati` (5) | 38% engaged, 50.9 s | 1,887 / 19 | real readers |

- **Internal-traffic leak (#735):** `admin_sessions` is **0 on all 28 days** of W. No leak.
- **Returning users:** `ga4-daily.json` gives 93 user-days, 9.8%, `status: ok`; the share is down against P in `ga4-trend.json` (13.7% → 9.4%). These are user-days, not people.

### 6.2 Where time is spent (GA4 landing, W; `verify-first.json`)

| Page | Sessions | Engaged | Avg engagement s per engaged session | Per session s | GSC impr / pos |
|---|---:|---:|---:|---:|---|
| /muhurat/griha-pravesh | 49 | 37 (76%) | 83 | 83 | 1,076 / 6.7 |
| / | 62 | 35 (56%) | 229 | 229 | 265 / 5.9 |
| /learn/rahu-mahadasha-ketu-antardasha | 52 | 26 (50%) | 114 | 114 | 1,712 / 7.2 |
| /learn/7th-lord-placement-marriage-guide | 65 | 25 (38%) | 67 | 67 | 3,788 / 6.8 |
| /learn/jupiter-in-10th-house-career | 52 | 25 (48%) | 65 | 65 | 3,531 / 6.7 |
| /learn/career-during-sade-sati | 41 | 22 (54%) | 246 | 246 | 1,574 / 5.3 |
| /learn/gochar-2026-planetary-transits | 46 | 14 (30%) | **32** | 32 | 5,864 / 4.1 |
| /learn/planets-in-7th-house-marriage | 34 | 8 (24%) | **11** | 11 | 2,314 / 6.6 |

- `/learn/*` landings are **74%** of sessions (GA4 W, landing folded of query and trailing slash).
- Site engagement time: 107,866 s over 1,076 sessions, **100 s per session**.
- The tool funnels visible: `tool_submitted` 188 events (total only), `kundli_generated` 57, `ask_answered` 108, `muhurat_searched` 41, `cta_click` 32, `matching_completed` 7, `numerology_completed` 6, `dosha_check_completed` 5, `subscribe_completed` 0 (event window 2026-11-12 → 12-09; four of these events began 2026-11-18, so they are lower bounds). `form_start` 27. Most `tool_submitted` come from `/` (22 sessions) and `/muhurat/griha-pravesh` (19 sessions, all with `muhurat_searched`).
- **Short-stay landings, classed from events** (`ga4-journeys.json`): `planets-in-7th-house-marriage` has no tool or CTA event in W, organic readers there engaged 8 of 34 sessions at 368 s in total, and Direct sessions on it are mostly zero-engagement. I **cannot class it as broken or bad-intent**: the file has no scroll or first-screen event. `gochar-2026`: organic sessions engage 30% at 32 s; the page ranks at 4.1 and holds readers poorly. #1638 (open) covers the top three landings.
- Top CTA paths (`cta_click` 32 events): `/learn/name-numerology-explained/` → `/numerology` 4; `/learn/sade-sati/` → `/kundli` 2 and → `/sade-sati-check` 2; `/learn/chronic-health-issues-kundli/` → `/` 3.

### 6.3 Errors

| Source | Reading (window) | Tracked by |
|---|---|---|
| `llm-usage.json` (7 days, 2026-12-06 → 12-12) | 100 LLM calls, 61 cache hits (61%), **0 fallbacks**, **0 HTTP 5xx** on 5 recorded days of 7. Tokens per call: natal 6,697, rashifal 4,238, ask 1,993. Peak measured day 2026-12-10, 72,291 tokens | no error to track |
| `verify-production.yml`, last 30 runs | 24 success, **3 failure** (12-08, 12-10, 12-11), 3 cancelled | cause not read this run; #341 describes a deploy-gate wait that can fail on a measurements-only HEAD. No open issue is named for these three |
| GA4 `tool_error` | 1 event in W | #1411, #1416 closed; per-tool split blocked (#1834) |
| GA4 `page_location` carrying visitor text | `q=` 132 events on `/ask`, `city=` 22 events | #528 scored, #1771 pending |

Gaps in the 5xx record: 2 of the 7 days have no 5xx data.

### 6.4 Search demand (GSC query, **15% coverage**; query → serving page from `gsc-query-page.json`)

| Query (visible share) | Impr W | Pos | Clicks | Serving page | Note |
|---|---:|---:|---:|---|---|
| jupiter in 10th house | 300 (P 93) | 8.3 | 1 | /learn/jupiter-in-10th-house-career/ | a rising head query at 0.3% CTR; also "guru in 10th house" 116, "jupiter 10th house" 68 |
| sun debilitated in which sign | 170 (P 242) | 6.3 | 1 | /learn/debilitated-sun-career/ | falling; #835 targets it |
| rahu mahadasha ketu antardasha | 135 (P 401) | 6.7 | 4 | /learn/rahu-mahadasha-ketu-antardasha/ | decay, §3 |
| which mahadasha is best for career | 72 | 8.3 | 0 | /learn/rahu-mahadasha-career-problems/ | #1072 targeted another page; the serving page is this one (mapping fact already on #1072) |
| 7th house lord saturn in 12th house spouse | 52 (P 0) | 8.3 | 0 | /learn/7th-lord-placement-marriage-guide/ | new |
| aries sade sati start and end date | 49 (P 0) | 10.2 | 0 | /learn/sade-sati/ | a date-specific question on a page whose position fell to 11.9 |
| sun mahadasha | 51 (P 4) | 10.8 | 0 | /learn/sun-mahadasha/ | |
| rashifal | 49 | 42.0 | 0 | /hi/rashifal 39, /rashifal 10 | position 42, no demand to win at this rank |
| yes | 136 | 3.6 | 0 | /learn/gochar-2026-planetary-transits/ 90 | not an astrology query; ignore |
| bhagya chart | 52 | | 5 | / 48 | brand-like |

Queries with **no page**: none found. Every visible query above maps to an existing page, and I name that page rather than propose a new one. Pages that would cannibalise a ranking page are not proposed.

### 6.5 Content opportunities (dates only from `festivals.py`, next 6–8 weeks to 2027-02-06)

| Date | Festival (`festivals.py`) | Existing page | Open issue |
|---|---|---|---|
| 2026-12-14 | Vivah Panchami | none in `/learn` | #1749 (a page built now would not be indexed in time) |
| 2026-12-20 | Gita Jayanti (Mokshada Ekadashi) | none | #1749 |
| 2026-12-23 | Dattatreya Jayanti | none | #1749 |
| 2027-01-15 | Makar Sankranti and Pongal | `/learn/makar-sankranti-2027` exists (shipped 2026-12-01, #1645) | #1639 pending, 2027-01-31 |

- Other festival pages already in the tree: `vasant-panchami-2027`, `holi-2027`, `maha-shivratri-2027`, `ugadi-gudi-padwa-2027`, `ram-navami-2027`, `hanuman-jayanti-2027`, `akshaya-tritiya-2027`, `vat-savitri-2027`. Index status of the dated pages: `gochar-2027` **unknown to Google**, `hanuman-jayanti-2027` unknown to Google, `akshaya-tritiya-2027` "Discovered - currently not indexed", `vivah-muhurat-2027` and `griha-pravesh-muhurat-2026-2027` "Crawled - currently not indexed".
- **Annual pages whose year is ending:** `gochar-2026` is the top page by impressions (5,864) and its year ends in 19 days; its successor `gochar-2027` is not known to Google (#1071, #1606, #1636). `diwali-muhurat-2026` fell 74 → 4 impressions (Diwali has passed).
- Dates not in `festivals.py` between now and 2027-02-06 (for example Lohri) are not stated here.

### 6.6 Index status (`index-status.json`, generated 2026-12-12T04:32Z)

| Count | Value |
|---|---:|
| URLs inspected | 223 of 223 (quota 223 of 2,000 calls) |
| Indexed | 180 |
| Not indexed | **43** |
| Changed after Google's last crawl (`stale`) | **113** |
| Canonical mismatch / blocked / errors | 0 / 0 / 0 |

Not indexed, ranked by value: `/learn/marriage-delayed/` (Crawled - currently not indexed, 18 → 7 impressions), `/learn/ashwini-nakshatra/` (97 → 2), `/muhurat/business` (17 → 1), `/learn/vivah-muhurat-2027/` (45 → 0), `/learn/rohini-nakshatra/` (51 → 0). `/muhurat`, `/dasha` and `/panchang` are "Discovered - currently not indexed" with 0 impressions, covered by #1714. The `request_indexing` list's first row is `vivah-muhurat-2027`.

### 6.7 The five exports wired 2026-12-08

| Export | Reading (W unless stated) |
|---|---|
| `gsc-query-page.json` (#1432) | 1,612 query × page rows, 15% coverage, used in §6.4 |
| `gsc-page-daily.json` (#953) | 121 pages. Used for the interim #1600 reading in §2. Each page's days with no row are not zero |
| `ga4-page-locations.json` (#1237) | 436 of 5,551 events (7.9%) carry a query string. Watched params: `q=` 132, `city=` 22, `email=` 0, `token=` 0. Window starts 2026-11-12, before the #1066 (11-15) and #1771 (12-09) deploys, so a non-zero here is not a failed fix |
| `ga4-journeys.json` (#1534) | event totals in §6.2; the tool, event_type and mode splits are unregistered |
| `ga4-cohorts.json` (#1364) | 122 of 373 Direct sessions in two zero-engagement cohorts (§6.1) |

## 7. What I could not determine

| Gap | The one measurement that settles it | Status |
|---|---|---|
| Per-tool funnel (which tool was submitted, which errored) | register `tool`, `event_type`, `mode` as GA4 custom dimensions | in the 2026-12-10, 2026-12-11 and this report; **filed as #1834 this run** |
| GA4 `kundli_generated` vs server fresh generations (#1068) | **ratio not computable.** GA4 events window is 2026-11-12 → 12-09, which starts before `window.from` 2026-11-15 and includes 2026-11-12 → 11-23, not in `non_probe_dates` (18 dates, 11-24 → 12-11). Sum of `days[].non_probe` over 11-24 → 12-09 is 40, but there is no GA4 count for that sub-window | stated, no date promised |
| Direct growth net of automation | a cohort export for P | #1364 open |
| Why 3 `verify-production` runs failed | read the failing step's log | not filed; 3 of 30 runs is below the threshold of a repeated gap |
| Broken page vs bad-intent landing for `planets-in-7th-house-marriage` and `gochar-2026` | scroll depth or first-screen visibility | in the last three reports; **#1638 is open** and covers the top three |
| Scoring #1600 and the other page ships from their own deploy dates | enough post-crawl days | clean on 2026-12-30 |
| The 14 `(not set)` landings | no export names them | 1.3% of sessions, not filed |
| `muhurat_searched` | now **present**: 41 events in W (began 2026-11-18). #1469, "absent from GA4 in every report", is out of date; I did not edit it | for the next prioritise |

## 8. Issues filed and comments posted this run

| Action | Where |
|---|---|
| Score posted, MET | #735 |
| Score posted, MET | #1408 |
| Issue filed (label `growth`), GA4 custom dimensions unregistered | **#1834** |
| Timers written | `/tmp/analyst-timers.txt`, 25 lines (every pending issue above) |

I wrote no code and no `BACKLOG.md` edit.
