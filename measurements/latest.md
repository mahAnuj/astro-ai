# Analyst report — 2026-12-12

**Windows.** W = 2026-11-12 → 2026-12-09 (28 d; last 3 days excluded for GA4/GSC lag). P = 2026-10-15 → 2026-11-11 (the previous 28 d). No window includes today.
**Coverage.** GSC page dimension 100% of 40,628 impressions (not truncated). GSC query dimension **15%** (partial; Google withholds the rest). GA4 landing × channel 100% of 1,076 sessions (not truncated).
**Read-only.** No code touched. No new issue comments or issues this run (reasons in §2 and §7). A report for today already exists at `measurements/2026-12-12.md`. This run read the same files.

## 1. The 6–20 band against OBJECTIVE.md (W 2026-11-12 → 12-09, GSC page mode)

OBJECTIVE: *move the 6–20 band into the top 5 on the ten highest-impression queries.* Queries cannot be named (15% visible), so the proxy is the ten highest-impression **pages**, whose position is a page average (not any one query's).

| Measure | W | P | Read |
|---|---:|---:|---|
| Site impressions | 40,628 (page rows 40,737) | 24,952 (sum of page rows) | +63% |
| Site clicks | 548 | 320 | +71% |
| Site CTR | 1.35% | 1.28% | flat |
| Pages at position 6–20 | 85 pages, 28,747 impressions (71% of emitted), 394 clicks | n/a | band CTR 1.37% impression-weighted, **1.14% median** (31 pages with ≥100 impressions) |
| Top-10 pages by impressions at position ≤ 5.0 | **1 of 10** (gochar-2026, 4.1) | 0 of 10 | objective not met; one page crossed |

Weekly site totals (GSC daily): impressions 7,718 → 8,804 → 11,565 → 12,541; clicks 112 → 122 → 153 → 161 (weeks starting 11-12, 11-19, 11-26, 12-03). It is rising every week.

### Band list, ranked by `band_opportunity` (top 12)

| # | Page | Impr | Clicks | CTR | Pos | Note |
|---|---|---:|---:|---:|---:|---|
| 1 | /learn/7th-lord-placement-marriage-guide/ | 3,788 | 53 | 1.40% | 6.8 | impressions ×2.8 vs P (1,368) |
| 2 | /learn/jupiter-in-10th-house-career/ | 3,531 | 45 | 1.27% | 6.7 | ×2.1 vs P; head query "jupiter in 10th house" 300 impr at 8.3 |
| 3 | /learn/planets-in-7th-house-marriage/ | 2,314 | 17 | **0.73%** | 6.6 | CTR below band median; 34 sessions, 76% bounce, 11 s engaged (§5) |
| 4 | /learn/sade-sati/ | 2,194 | 17 | **0.77%** | **11.9** | position 6.6 → 11.9, decay (§3) |
| 5 | /learn/debilitated-sun-career/ | 2,105 | 18 | 0.86% | 6.2 | impressions −18% vs P; #835 pending |
| 6 | /learn/rahu-mahadasha-ketu-antardasha/ | 1,711 | 35 | 2.05% | 7.2 | impressions −55% vs P (3,778); #1791 tracks it |
| 7 | /learn/panch-mahapurush-yoga/ | 1,230 | 14 | 1.14% | 8.0 | position 6.8 → 8.0 |
| 8 | /learn/saturn-in-10th-house-career/ | 1,101 | 22 | 2.00% | 6.7 | ×4.2 vs P |
| 9 | /learn/rahu-in-vedic-astrology/ | 741 | 3 | **0.40%** | 8.3 | CTR outlier |
| 10 | /learn/mangal-mars-in-vedic-astrology/ | 720 | 6 | 0.83% | 7.9 | |
| 11 | /learn/sun-in-10th-house-career/ | 750 | 11 | 1.47% | 6.0 | |
| 12 | /learn/mercury-remedies/ | 704 | 11 | 1.56% | 6.2 | |

Other CTR outliers in the band, ≥300 impressions and CTR under 0.85%:

| Page | Impr | CTR | Pos |
|---|---:|---:|---:|
| /learn/shukra-venus-in-vedic-astrology/ | 495 | 0.61% | 6.3 |
| /learn/vimshottari-dasha-explained/ | 447 | 0.67% | 10.9 |
| /learn/guru-jupiter-in-vedic-astrology/ | 318 | **0.00%** (0 clicks) | 7.1 |

**Best CTR outlier outside the band: `/learn/gochar-2026-planetary-transits/`.** It has 5,864 impressions (the most on the site) at position 4.1 and only 26 clicks, **0.44% CTR**, against the band median of 1.14%.

## 2. Post-ship scores (issues closed in the last 45 days with `thesis:` and `metric:`)

Rule applied: score once when W starts on or after the deploy. Every ship that is clean this run was already scored, and every other one already has its single "pending" note. **Nothing new is posted.** I read each thread first.

### 2a. Already scored, no change (unchanged verdicts stay here, not on the issue)

| Issue | Ship / metric | Verdict on the thread |
|---|---|---|
| #426 | Saturn exit date fix; `/learn/sade-sati/` position within ±1 of 6.2 and impressions not down >20% | **MISS** (2026-12-03). Page is now at 11.9 (W) vs 6.6 (P) on 2,194 vs 2,011 impressions (§3), which agrees with the MISS |
| #685 | sade-sati title naming Moon signs; CTR ≥1.2% on ≥1,200 impr | **INCONCLUSIVE** (2026-12-04). W CTR is 0.77%, position outside ±1 |
| #508 | /matching title; CTR ≥1.0% on ≥300 impr | **INCONCLUSIVE** (2026-12-04). W: 121 impr, 4.13% CTR, position 10.8 (below the 300-impression floor) |
| #553 | panch-mahapurush; pages_per_session ≥1.30 | **HIT** (2026-12-01) |
| #570 | `cta_click` events | **HIT** (2026-12-04). W holds 32 `cta_click` events with a from/to split |
| #735 | `/admin*` landings 14 → 0 | **MET** (posted today). `admin_sessions` is 0 on 28 of 28 days of W (§4.1) |
| #528 | /ask `q=` in landing | MET on the stated metric (2026-12-10) |
| #1277, #1641, #1115, #1205, #1217, #782 | analytics presence tests | MET |
| #843, #1178 | not scoreable from GA4/GSC | recorded |

**Misses are #426 and, in effect, #685 and #508 (inconclusive).** Every titles-and-description ship scored so far moved nothing measurable: #311 MISS, #426 MISS, #685 INCONCLUSIVE, #508 INCONCLUSIVE.

### 2b. Pending, one note each, nothing posted (due = first clean window; a timer line is in `/tmp/analyst-timers.txt` for each)

| Issue | Due | Early read from this run's data (NOT a score) |
|---|---|---|
| #835 debilitated-sun-career | 2026-12-14 | the head query "sun debilitated in which sign" is 170 impr vs 242 in P, 1 click, position 6.3. Falling, not rising |
| #1093, #1066 privacy `city=` / `email=` | 2026-12-16 | `ga4-page-locations.json` W: `email=` **0** events, `city=` **22** (21 on /panchang, 1 on /muhurat) of 5,551. The `city=` count is for a window that starts before 12-16, so it proves nothing about the fix until the first post-deploy window |
| #1075 rahu-ketu effects rows | 2026-12-17 | page 35 clicks at 7.2 (P: 57 clicks at 6.5). The target was ≥5 clicks and position ≤7.0. Position is missed and impressions fell 55% |
| #1074 /panchang/{date} titles | 2026-12-17 | dated panchang rows are all under 160 impressions each (e.g. 2026-12-02: 154 impr, 1 click). The sample floor is at risk, as the note says |
| #1073 jupiter-in-10th | 2026-12-17 | page 3,531 impr, 45 clicks, position 6.7 (P: 1,688, 15, 6.9). The target was position ≤7.5 and ≥4 clicks: leading |
| #1072 mahadasha-for-career | 2026-12-18 | serving page is `/learn/rahu-mahadasha-career-problems/` at 8.3, not the page that was changed (mapping fact on the thread, 12-09) |
| #1071 gochar-2027 | guard 2026-12-18; main 2027-02-28 | gochar-2027 is still "Discovered - currently not indexed", 0 impressions. Guard page gochar-2026 is at 4.1 (bar ≤7.2): leading |
| #1068 kundli ratio | 2026-12-18 | not computable (§4.4). The server-side collector covers `non_probe_dates` 11-24 → 12-12, and the GA4 events window starts 11-12 |
| #1226, #1229 | 2026-12-19 | `tool_submitted` 188 events; `share` 15, `language_switched` 3 in W. `login` is **absent** (not in the 22 event names) |
| #1065 | 2026-12-20 | index-status now exists (§6) |
| #1336, #1325, #1322 muhurat | 2026-12-22 | /muhurat/griha-pravesh: 1,076 impr, 36 clicks, **3.35% CTR**, position 6.7 (P: 280 impr, 15 clicks, 6.1); bounce 24%. The #1325 bar is position ≤5.0 and CTR ≥5.9%: **not reached so far**, impressions ×3.8 |
| #1070 funnels | 2026-12-25 | `tool`, `event_type`, `mode` custom dimensions still unregistered (HTTP 400). Filed as #1834 |
| #1017 | 2026-12-26 | same /muhurat/griha-pravesh read as #1325; `/muhurat/vidyarambh` 192 impr, 8 clicks, 4.17% |
| #1600 gochar-2026 title | 2026-12-30 | **see below** |
| #1606 gochar-2027 crawl | 2026-12-30 | still "Discovered - currently not indexed" (index-status 2026-12-12). Leading toward MISS |
| #1771 /ask `q=` leak | 2027-01-09 | `q=` still present on **132 events, all /ask**, in W; W starts before #1773's merge on 12-09, so it says nothing about the fix yet |
| #1639, #1690 | 2027-01-31 | makar-sankranti-2027 is "URL is unknown to Google". The four stalled /learn pages are not re-scored until January |
| #1571 | 2027-02-28 | n/a |

**#1600 early read, not a score.** Per `gsc-page-daily.json`, split at the 2026-11-29 deploy of PR #1602, with 11-29 itself excluded because it is the deploy day:

| segment | days | impressions | clicks | CTR | impressions-weighted position |
|---|---:|---:|---:|---:|---:|
| before, 2026-11-12 → 11-28 | 17 | 3,242 | 18 | 0.56% | 4.20 |
| after, 2026-11-30 → 12-09 | 10 | 2,507 | 8 | **0.32%** | 3.91 |

The bar is ≥1.5% on ≥1,000 impressions at position within ±1.5 of 4.7. Both segments are far below it. The direction is down, on 8 clicks. This is the third band/title ship in a row (#311, #685, #508) where CTR did not move; the pending note stays, and the verdict comes at 2026-12-30.
Confounds: 5,864 impressions now vs 1,395 in P is a demand and query-mix change (a query "yes" alone gave 96 impressions at 3.6 with 0 clicks, per the 12-09 note); page CTR is diluted whatever the title says.

## 3. Decay and CTR outliers (W vs P, GSC page mode, both windows ≥100 impressions)

| Page | Position P → W | Impressions P → W | Finding |
|---|---|---|---|
| /learn/sade-sati/ | 6.6 → **11.9** | 2,011 → 2,194 | the largest position loss on a page with >1,000 impressions. `index-status` says "changed after Google's last crawl" (changed 12-11, crawled 12-10), so H2 #1809 is not yet in the index |
| /learn/rahu-mahadasha-ketu-antardasha/ | 6.5 → 7.2 | 3,778 → 1,711 | impressions −55%, clicks 57 → 35, query "rahu mahadasha ketu antardasha" 401 → 135. #1791 is named in `measurements/2026-12-10.md` (I did not re-check its state) |
| /learn/vimshottari-dasha-explained/ | 7.2 → 10.9 | 313 → 447 | |
| /learn/kaal-sarp-dosh/ | 5.4 → 7.5 | 135 → 211 | |
| /numerology | 5.7 → 8.2 | 117 → 321 | |
| /matching | 8.1 → 10.8 | 101 → 121 | |
| /learn/ (hub) | 10.4 → 12.7 | 133 → 153 | |

Pages that lost all impressions: pushya, rohini, jupiter-remedies, vivah-muhurat-2027 (45 → 0), dhana-yoga, santan-prapti, chandra-moon, marriage-timing-kundli. Rohini, dhana-yoga, santan-prapti and vivah-muhurat-2027 are "Crawled - currently not indexed". Diwali-muhurat-2026 is past its date (74 → 4), which is seasonal.

## 4. The owner's levers

### 4.1 Growth (GA4 W vs P, `ga4-trend.json`)

| | W | P | Δ |
|---|---:|---:|---:|
| Sessions | 1,076 | 703 | **+53.1%** |
| Active users | 898 | 578 | +55.4% |
| New users | 900 | 567 | +58.7% |
| Engaged sessions | 437 | 295 | +48.1% |
| Engagement rate | 40.6% | 42.0% | −1.4 pp |
| Engagement seconds per session | 100 | 101 | flat |

| Channel (W vs P) | Sessions | Engaged sessions | Engaged rate |
|---|---:|---:|---:|
| Organic Search | 698 vs 391 (**+78.5%**) | 389 vs 213 | 55.7% vs 54.5% |
| Direct | 373 vs 296 (+26.0%) | 46 vs 74 | **12.3% vs 25.0%** |
| AI Assistant | 6 vs 11 (−45%) | 2 vs 7 | |
| Unassigned | 2 vs 5 | | |

Organic accounts for 307 of the 373 added sessions (82%). It is the real growth, and it is engaged at the same rate as before. GA4 weekly sessions: 225 → 221 → 270 → 365. The last week is the largest by a wide margin.

**Returning users (user-days, both windows status ok, both ≥50 user-days):** W 93 user-days, 9.4% of 989 active user-days; P 90 of 658, 13.7%. **The returning share is DOWN 4.3 pp**, because new traffic grew faster than returning (the count is flat, 90 → 93). The daily export gives 9.8% on a different base (user-days with newVsReturning set), so I quote the trend file for the comparison.

**Admin leak.** `admin_sessions` is 0 on all 28 days (sum 0, `admin_status: ok`). No leak, so nothing to file.

**Discover.** `gsc-discover.json` is 0 clicks and 0 impressions on all 28 days. So "google / organic, flat Search Console clicks" in the anomaly text does **not** mean Discover here. It is ordinary organic.

**Spikes and watch days** (`ga4-anomalies.json`): `spikes` is empty. `watch` has 7 days, with 1 more omitted by the file:

| Date | Active users (median 32) | Source named | Automated share | Same-day GSC clicks | Verdict |
|---|---:|---|---|---:|---|
| 2026-12-05 | 62 | google / organic, jupiter-in-10th | 15 of 45 sessions zero-engagement: Chrome desktop Singapore 8, Indonesia 3, Vietnam 2 | 29 | mixed; part automated |
| 2026-12-08 | 60 | (direct) on planets-in-7th-house-marriage; google / organic | 20 of 55 zero-engagement: Singapore 8, US 7, China 3 | 31 | mixed; part automated |
| 2026-12-06 | 52 | google / organic, saturn-in-10th | none flagged | 27 | real readers |
| 2026-11-15 | 51 | google / organic, rahu-ketu page (6 sessions, 83% engaged) | none flagged | 14 | real readers |
| 2026-11-28 | 48 | (direct) /matching | 20 of 41 zero-engagement: Singapore 17 | 16 | **mostly automated** (Chrome desktop Singapore) |
| 2026-12-02 | 43 | google / organic, 7th-lord | 16 of 41 zero-engagement | 29 | mixed |
| 2026-12-09 | 43 | google / organic, career-during-sade-sati | none flagged | 19 | real readers |

Automated Direct traffic is reported as such, not as growth. `ga4-cohorts.json` (W only): **122 of 373 Direct sessions (33%) sit in 2 cohorts of ≥20 sessions with 0% engagement**. The larger is Chrome / desktop / Singapore, 99 sessions, 0 engaged. Direct from Chrome / desktop / United States is another 51 sessions with 2 engaged, which is not flagged zero but looks similar. Organic Search has 0 such cohorts. Direct sessions net of the 122 flagged: 251 (a lower bound on the automated share, since cohorts under 20 sessions are not judged). There is no P-window cohort file, so whether Direct growth net of automation is positive is **not determined** (#1364 open).

### 4.2 Where time is spent (`verify-first.json`, `ga4.json`, W)

| Page (landing, sessions) | Engaged / rate | Avg engagement | GSC impr / pos | Read |
|---|---|---:|---|---|
| /muhurat/griha-pravesh (49) | 37 / 76% | 83 s | 1,076 / 6.7 | best page; 2.1 pages/session; 24% bounce |
| / (62) | 35 / 56% | **229 s** | 265 / 5.9 | 4.55 pages/session |
| /learn/rahu-mahadasha-ketu-antardasha (52) | 26 / 50% | 114 s | 1,712 / 7.2 | |
| /learn/7th-lord-placement-marriage-guide (65) | 25 / 38% | 67 s | 3,788 / 6.8 | most sessions, low engagement |
| /learn/jupiter-in-10th-house-career (52) | 25 / 48% | 65 s | 3,531 / 6.7 | |
| /learn/career-during-sade-sati (41) | 22 / 54% | **246 s** | 1,574 / 5.3 | longest-read article, 2.34 pages/session |
| /learn/gochar-2026-planetary-transits (46) | 14 / **30%** | **32 s** | 5,864 / 4.1 | top impressions, worst engagement; 70% bounce |
| /learn/planets-in-7th-house-marriage (34) | 8 / 24% | **11 s** | 2,314 / 6.6 | 76% bounce, 1.03 pages/session |

Short-stay landings. The top three have 30–48% engaged rates and #1638 covers them. The scroll-depth or first-screen measurement that would split "broken page" from "bad-intent query" is **not yet measured**.

### 4.3 Errors

| Source | Count (window) | Tracked by |
|---|---|---|
| `llm-usage.json` (7 d to 2026-12-12) | 112 LLM calls, 69 cache hits, 61% hit rate, **0 fallbacks**, 0 HTTP 5xx | n/a |
| Tokens (7 d) | 265,674 in / 32,244 out; peak measured day 72,291 (2026-12-10) | within the budget in CLAUDE.md |
| 5xx record | 6 of 7 days recorded | gap: 1 day has no data |
| `ga4-events` `tool_error` | 1 event in W | no issue; one event is not a defect |
| `verify-production.yml`, last 30 runs | 25 success, 3 cancelled, **2 failure** (2026-12-10 02:54Z, 2026-12-11 20:23Z) | not tracked |

By route (7 d): natal 55 calls (70% hit, 6,656 tokens per measured call), rashifal 28 (100% hit), ask 22 (0% hit, 1,989), today 4, matching 1, dasha_deep_dive 1, monthly 1.
Both `verify-production` failures read the same: *"/health never reported build_sha … within ~12 min"* (the 12-10 run waited for `a32d000` and saw `c940d07`, the 12-11 run waited for `51ec5c4` and saw `f5aa26a`). That is a deploy-lag or superseded-build failure, not a site error. I did not file it: two runs of 30, with a known cause class, below the repeat threshold.

### 4.4 Funnel (`ga4-events.json`, `kundli-submissions.json`)

| Event (W) | Count |
|---|---:|
| page_view / sessions | 1,926 / 1,076 |
| tool_submitted | 188 (22 sessions from `/`, 19 from /muhurat/griha-pravesh) |
| ask_answered | 108 |
| kundli_generated | 57 |
| muhurat_searched | 41 (began 2026-11-18, partial history) |
| cta_click | 32 (19 distinct from/to pairs, mostly /learn → `/` or the tool) |
| form_start | 27 |
| share | 15 |
| matching_completed / numerology_completed / dosha_check_completed | 7 / 6 / 5 |
| subscribe_completed | **0** |
| login | **absent** |

`kundli_generated` per 1,076 sessions is 5.3%. Kundli ratio (#1068): **not computable.** The collector's `non_probe_dates` are 2026-11-24 → 12-12, and the GA4 events window starts 2026-11-12, so the window does not fit. I take no ratio and promise no date. `totals.fresh_generations` is 58 over the collector window 2026-11-15 → 12-12 and is not divided by GA4.

### 4.5 Search demand (GSC query dimension, **15% coverage, partial**; serving page from `gsc-query-page.json`)

| Query | Impr W (P) | Pos | Serving page |
|---|---:|---:|---|
| jupiter in 10th house | 300 (93) | 8.3 | /learn/jupiter-in-10th-house-career/ (rising; sibling queries "guru in 10th house" 116, "jupiter 10th house" 68) |
| sun debilitated in which sign | 170 (242) | 6.3 | /learn/debilitated-sun-career/ (falling) |
| rahu mahadasha ketu antardasha | 135 (401) | 6.7 | /learn/rahu-mahadasha-ketu-antardasha/ |
| which mahadasha is best for career | 72 (27) | 8.3 | /learn/rahu-mahadasha-career-problems/ (not the page #1072 changed) |
| 7th house lord saturn in 12th house spouse | 52 (0) | 8.3 | /learn/7th-lord-placement-marriage-guide/ |
| aries sade sati start and end date | 49 (0) | 10.2 | /learn/sade-sati/ |
| sun mahadasha | 51 (4) | 10.8 | /learn/sun-mahadasha/ |
| bhagya chart | 52 (19) | 5.4 | home (5 clicks, the brand-adjacent query) |

All the demand has an existing page, so there are no queries with no page in this export. Product-manager decides; I propose nothing new.

### 4.6 Content opportunities (time-bound, dates from `festival_registry.py` only)

| Event | Date in registry | Existing page | Index status (2026-12-12) |
|---|---|---|---|
| Makar Sankranti / Pongal | 2027-01-15 | `/learn/makar-sankranti-2027/` | **unknown to Google** |
| Vasant Panchami | 2027-02-11 | `/learn/vasant-panchami-2027/` | Discovered, not indexed |
| Maha Shivratri, Holi 2027 | not read this run | `/learn/maha-shivratri-2027/`, `/learn/holi-2027/` | unknown to Google |
| Ugadi / Gudi Padwa, Ram Navami, Hanuman Jayanti, Akshaya Tritiya, Vat Savitri 2027 | not read this run | pages exist | Ugadi indexed (crawled 2026-12-12); the rest unknown or discovered |
| gochar-2026 | year ends 2026-12-31 (the site's #1 page by impressions) | gochar-2027 exists | Discovered, not indexed, 0 impressions |

The 6–8 week window ends about 2027-02-06. Sankranti falls inside it and the page is not yet known to Google. Vasant Panchami falls just after it.

### 4.7 Index status (`measurements/index-status.json`, 2026-12-12, 223 sitemap URLs)

| | Count |
|---|---:|
| Inspected | 223 |
| Indexed | 180 |
| **Not indexed** | **43** |
| Stale ("changed after Google's last crawl") | **113** |
| Canonical mismatch / blocked / errors | 0 / 0 / 0 |

Highest-value stale pages: planets-in-7th-house-marriage (2,314 impr, changed 12-01, crawled 11-25), sade-sati (2,194, changed 12-11, crawled 12-10), saturn-in-10th-house-career (1,101), rahu-in-vedic-astrology (741), vimshottari-dasha-explained (447). 54 stale pages have impressions. Not indexed with value: vivah-muhurat-2027 (lost 45 → 0 impressions), rohini, dhana-yoga, santan-prapti (all "Crawled - currently not indexed"). #1636 is open on the two muhurat pages.

### 4.8 The five newer exports (#1432, #953, #1237, #1534, #1364)

| Export | Present | Read |
|---|---|---|
| `gsc-query-page.json` | yes | used in §4.5. Partial, 15% of impressions |
| `gsc-page-daily.json` | yes | used for #1600 (§2b). page ships can be scored from their own deploy date once enough post-crawl days exist |
| `ga4-page-locations.json` | yes | 436 of 5,551 events (7.9%) carry a query string. `q=` 132 (all /ask), `city=` 22, `email=` 0, `token=` 0. W starts before the #1773 and #1066 deploys, so these zeros are not yet evidence of a fix |
| `ga4-journeys.json` | yes | `tool`, `event_type`, `mode` splits unavailable (unregistered; #1834) |
| `ga4-cohorts.json` | yes | see §4.1; W only |

## 5. Confounds, stated before any delta

| Confound | What I checked |
|---|---|
| Concurrent ships | `git log origin/main --since=2026-11-12` shows 561 commits, most of them measurements and sync reports (I did not check whether the clone is shallow). Content ships in W seen in that log: gochar-2026 title (#1602, 11-29), 2027 festival pages (11-19 onward), sade-sati H2 (#1809, 12-11), in-body /muhurat and /dasha links (#1716), four stalled-page links (#1693, 12-04). Several landed in W, so **no site-level delta is attributed to any one of them** |
| Seasonality | December: festival and muhurat queries (griha-pravesh +3.8× impressions) and gochar-2026 (×4.2) are calendar-driven. Seasonal share of growth is **not determined** (no year-earlier window) |
| Page reachable | `verify-production` 25/30 success; two failures were build_sha lag. 0 HTTP 5xx and 0 LLM fallbacks in the last 7 days. No evidence of a broken page in W |
| Bot traffic | 33% of Direct is flagged automated (§4.1). Organic is clean on the same test |
| Sample | most pages have <50 sessions in W. A page-level engagement figure under ~30 sessions is not a conclusion |

## 6. What the numbers say

1. **Growth is real and it is organic.** Organic Search +78.5% sessions at an unchanged engaged rate, impressions +63%, and clicks +71%. The same cannot be said for Direct, whose engaged rate fell from 25.0% to 12.3% while a third of it is automated.
2. **The objective is moving by one page.** One of the ten highest-impression pages is now at ≤5.0. Everything else in the band is at 6–8 or worse, and sade-sati has fallen out of it to 11.9.
3. **Titles and descriptions have not moved CTR in any scored ship** (#311, #426, #685, #508). The early read on #1600 is the same direction (0.56% → 0.32%). Do not file a fifth.
4. **The best lever visible is engagement on pages that already rank:** gochar-2026 (32 s), planets-in-7th (11 s), 7th-lord (67 s) and jupiter-in-10th (65 s) bring most of the impressions and lose most readers.
5. **Returning share fell 4.3 pp** (13.7% → 9.4%). The returning count is flat, so a growing new-visitor base is not coming back.

## 7. What I could not determine

| Item | The one measurement that settles it |
|---|---|
| Which single band query reached the top 5 | not available: 85% of impressions are hidden by Google |
| Whether Direct growth net of automation is positive | a P-window `ga4-cohorts.json` (#1364 open) |
| Broken page vs bad-intent query for the short-stay pages | scroll depth or first-screen visibility per page (#1638 open) |
| Per-tool funnel | register `tool`, `event_type`, `mode` as GA4 custom dimensions (owner step; #1834 filed per `measurements/2026-12-12.md`, state not re-checked) |
| Seasonal vs structural growth | a year-earlier window; none exists |
| `login` event: unused or broken | one real sign-in on the live site, or a `login` count after 2026-12-16 |
| `kundli_generated` vs server fresh generations | a GA4 events window that starts on or after 2026-11-24 |
| Maha Shivratri, Holi and the later 2027 festival dates | not read this run; read `festival_registry.py` before quoting any |
| Cause of the 2 `verify-production` failures | cause class read from the log (deploy-lag); not investigated further |
| Whether #1809 moved sade-sati | #1748's own window, read 2027-01-11 |

**Issues filed this run: 0.** Measurement gaps repeated in three reports already have open issues (#1834 per-tool, #1638 first-screen, #1364 Direct automation). No other measurement gap is in all three and unfiled.
**Timers:** `/tmp/analyst-timers.txt` holds 24 lines, one per issue still pending.
