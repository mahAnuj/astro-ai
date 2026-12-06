# Analyst report — 2026-12-06

Every number below was read this run from the `/tmp` exports (plus `gh` and `git`). "Not determined" means the files do not say; it does not mean zero.

**Windows.** **W** = 2026-11-06 → 2026-12-03 (28 days, last 3 excluded). **P** = 2026-10-09 → 2026-11-05 (the 28 days before). Anything on another window says so.

## 0. Coverage first

| export | dimension | window | coverage | note |
|---|---|---|---|---|
| `gsc-band.json` | page | W | 100% of 36,454 impressions; the band printed 92 rows = 24,806 impressions (**68%**) | position is the page's **average** across its queries, not any query's |
| `gsc-all.json` | page | W | 100%, 128 rows | |
| `gsc-trend-page.json` | page | W vs P | 100% | page rows sum to 36,566 vs property 36,454 (row total counts a page-level overlap; I quote the property figure for the site total) |
| `gsc-trend-query.json` | query | W vs P | **15%** of impressions | a partial view; Google withholds the other 85%; I draw no site-wide query conclusion from it |
| `ga4.json` | landing × channel | W | 100% of 969 sessions, 178 rows, 120 landings (109 after folding query strings and slashes) | |
| `ga4-daily.json` | date | W | 28 of 28 days with traffic | daily sessions sum to 973 vs 969 in `ga4.json` (4-session gap, the same gap as the last three reports; not filed) |
| `ga4-trend.json` | channel | W vs P | `status ok` both windows | user-days, not people |
| `ga4-events.json` | event | W | 21 events, not truncated | `cta_click` has existed since 2026-11-03, so W holds full history of it |
| `index-status.json` | URL Inspection | captured 2026-12-06 02:25Z | 215 of 215 inspected, 0 errors | quota 215 of 2,000 |
| `llm-usage.json` | route | 2026-11-30 → 12-06 (7 days) | 5xx days recorded: **7 of 7** | the 5xx gap I noted on 12-01 (2 of 7) is closed |

## 1. The band against OBJECTIVE.md

The objective's own wording is *"the ten highest-impression queries"*. The query export sees 15% of impressions, so **the ten cannot be named: not determinable** (#1432 / #1437 open). The largest visible query at position ≤ 5 is "yes" (143 impressions, position 3.8 in W), which is not an astrology query. What I can report is the **page** view, which is complete.

| W = 2026-11-06 → 12-03 | value | P | change |
|---|---|---|---|
| GSC impressions (site) | **36,454** | page-row sum 20,368 | +79% (row-sum basis; P site total not in a file) |
| GSC clicks (site) | **512** | page-row sum 231 | +122% |
| Site CTR | 1.40% (512 / 36,454) | 1.13% (231 / 20,368) | +0.27 pt |
| Pages at position 6–20 | **92 pages, 24,806 impressions (68% of W), 347 clicks, 1.40% weighted CTR** | | |
| Pages at position 6–20 with ≥ 300 impressions | 17 pages, 21,951 impressions, 299 clicks, 1.36% | | |

### Band, ranked by `band_opportunity` (top 12, W)

| page | impressions | clicks | CTR | position | P impressions → W | P position → W |
|---|---|---|---|---|---|---|
| /learn/jupiter-in-10th-house-career/ | 2,940 | 36 | 1.22% | 6.7 | 1,298 → 2,940 | 6.9 → 6.7 |
| /learn/7th-lord-placement-marriage-guide/ | 2,665 | 35 | 1.31% | 6.9 | 1,010 → 2,665 | 7.3 → 6.9 |
| /learn/debilitated-sun-career/ | 2,287 | 14 | **0.61%** | 6.3 | not in top movers | – |
| /learn/planets-in-7th-house-marriage/ | 2,167 | 20 | 0.92% | 6.5 | 582 → 2,167 | 5.8 → 6.5 |
| /learn/sade-sati/ | 2,028 | 18 | 0.89% | **11.8** | 1,911 → 2,028 | **6.4 → 11.8** |
| /learn/rahu-mahadasha-ketu-antardasha/ | 2,217 | 45 | 2.03% | 6.7 | **3,315 → 2,217** | 6.7 → 6.7 |
| /learn/panch-mahapurush-yoga/ | 1,232 | 17 | 1.38% | 7.6 | 640 → 1,232 | 6.8 → 7.6 |
| /learn/saturn-in-10th-house-career/ | 927 | 16 | 1.73% | 7.2 | 126 → 927 | 7.2 → 7.2 |
| /learn/mangal-mars-in-vedic-astrology/ | 704 | 5 | 0.71% | 7.7 | – | – |
| /learn/rahu-in-vedic-astrology/ | 549 | 1 | **0.18%** | 8.1 | 88 → 549 | 6.6 → 8.1 |
| /learn/sun-mahadasha/ | 693 | 14 | 2.02% | 6.6 | 127 → 693 | 5.5 → 6.6 |
| /muhurat/griha-pravesh | 996 | 36 | 3.61% | 6.9 | 99 → 996 | 5.7 → 6.9 |

32 of the 92 band rows are dated `/panchang/<date>` pages: 355 impressions together, which is noise at the bottom of the list, not opportunity.

### CTR outliers (position ≤ 8.1, ≥ 300 impressions, CTR under the band's weighted 1.40%)

| page | impressions | CTR | position | clicks short of band rate | issue tracking |
|---|---|---|---|---|---|
| /learn/gochar-2026-planetary-transits/ (**top page, position 4.4, outside the band**) | 4,872 | **0.60%** | 4.4 | ≈ 39 (at 1.40%) | #1600 open |
| /learn/debilitated-sun-career/ | 2,287 | 0.61% | 6.3 | ≈ 18 | #835 closed, pending to 2026-12-14 |
| /learn/planets-in-7th-house-marriage/ | 2,167 | 0.92% | 6.5 | ≈ 10 | #1635 (per 12-03 report; I did not re-check its state) |
| /learn/rahu-in-vedic-astrology/ | 549 | 0.18% | 8.1 | ≈ 7 | #1637 shipped plain-word titles for Mangal, Shukra, Rahu on 2026-12-01 (inside W); not scoreable |
| /learn/mangal-mars-in-vedic-astrology/ | 704 | 0.71% | 7.7 | ≈ 5 | same #1637 ship |

These are title/meta problems if the position holds. I do not propose the edit.

## 2. Post-ship scoring

413+ issues closed since 2026-10-22; 410 returned by this run's query, of which 202 carry a `thesis:`/`metric:` pair, almost all internal (loop, gates, security). I filtered to those whose metric reads GSC or GA4 and that deployed on or before the first day of W. **None is newly clean today.** A window is clean when it starts on or after the deploy; W starts 2026-11-06.

### Verdicts already posted: unchanged, **not re-posted**

| issue | deploy | verdict on the issue | this run's read (W) | change? |
|---|---|---|---|---|
| **#426** sade-sati date fix, guard (b) | 2026-11-02 | **MISS on the guard** (2026-12-03) | position **11.8** (guard: within ±1 of 6.2), impressions 2,028 (held) | no; same direction |
| **#685** sade-sati title with Moon signs | 2026-11-03 | **INCONCLUSIVE** (2026-12-04) | CTR **0.89%** (18 / 2,028), position 11.8; bar was ≥ 1.2% | no; still short of the bar; still not a pass |
| **#508** `/matching` title/meta | 2026-11-03 | **INCONCLUSIVE** (2026-12-04) | **115** impressions, 3 clicks, position **11.8** (was 4.5); floor was 300 impressions | no |
| **#553** panch-mahapurush `/kundli` link | 2026-10-31 | **HIT on the number, weakly attributable** (2026-12-01) | pages_per_session **1.73** over 30 sessions in W (landing aggregate; this run's channel split not re-derived) | no |
| **#570** `cta_click` | 2026-11-03 | **HIT on presence** (2026-12-04) | **34** `cta_click` events, 19 distinct from→to rows, 5 of 34 (15%) `(not set)` on both paths | verdict stands; the `(not set)` share fell from 25% to 15% |
| **#1692** `request_indexing` | 2026-12-04 | **MET** (2026-12-05) | this capture (12-06) lists all 4 stalled paths: pushya-nakshatra, jupiter-remedies, santan-prapti-children-in-kundli, chandra-moon-in-vedic-astrology | no |

**The misses, plainly.** Three title or date edits on band pages (#426, #685, #508) have no hit in this window. Both pages sit at a worse position than at deploy (sade-sati 6.4 → 11.8, `/matching` 4.5 → 11.8), and the one CTR figure that rose (matching 2.7% in the earlier read) rests on 3 clicks. I cannot attribute the position falls to the edits: 411 commits landed in W, and the sade-sati page itself took 4 commits in W. I also cannot show the edits were harmless. For sade-sati the clicks rose 11 → 18 at a flat impression count, so it is **not** a clean decay, and part of the falling average comes from newly matched long-tail queries (below). The family "retitle a band page" has no measured gain in this repo so far.

### Pending — no new comment posted (each already carries "pending — scoreable from …"); timers written to `/tmp/analyst-timers.txt` (25 lines)

| issue | scoreable from | waits for | read-ahead from W (not a score) |
|---|---|---|---|
| #518 | **2026-12-07 (tomorrow)** | lead-to-tool routes on /learn; `pages_per_session` ≥ 2.0 | last slice (#754) merged 2026-11-06 18:32Z, so W holds the deploy day |
| #528 | 2026-12-10 | `/ask` `q=` landing rows 1 → 0 | `/ask` is 9 sessions in W; query-string split not re-derived |
| #735 | 2026-12-12 | admin landings 14 → 0 | **`admin_sessions` = 0 on every day 2026-11-12 → 12-03** (one nonzero day, 2026-11-09, 2 sessions, before the fix). No leak in W. Not a score; window is not clean |
| #835 | 2026-12-14 | debilitated-sun query clicks ≥ 6 | page: 14 clicks / 2,287 impressions in W; per-query clicks not in the partial query file |
| #1066, #1093 | 2026-12-16 | **cannot be scored: no `page_location` export** (#1237, #1448 open) | – |
| #1073, #1074, #1075 | 2026-12-17 | jupiter-10th, panchang dated titles, rahu-ketu intents | – |
| #1068, #1071 (guard), #1072 | 2026-12-18 | #1068: see section 6 | – |
| #1226, #1229 | 2026-12-19 | `tool_submitted` **111** in W with no per-tool split in this export; `language_switched` 2, `share` 5, `subscribe_completed` 0 | not MET on this read; window not clean |
| #1322, #1325, #1336 | 2026-12-22 | muhurat finder ships | `muhurat_searched` **24** in W (since 2026-11-18, partial history) |
| #1411, #1416 | 2026-12-24 | `tool_error` markers | – |
| #1070 | 2026-12-25 | funnel instrumentation | – |
| #1606 | 2026-12-30 | gochar-2027 indexed | still `URL is unknown to Google` in the 12-06 capture |
| #1639 | 2027-01-31 | Makar Sankranti 2027 impressions | `makar-sankranti-2027` is `Discovered - currently not indexed`, no crawl |
| #1690 | 2027-01-31 | four stalled pages indexed and ≥ 150 impressions in 2027-01-01..01-28 | 0 impressions in W on all four |
| #1571, #1071 (main) | 2027-02-28 | gochar-2027 impressions | – |

Not scoreable at this traffic (earlier note stands): #843 (14 sessions in 28 days).

## 3. Confounds, before any delta in this report

| confound | what the files say |
|---|---|
| Concurrent ships | **411 non-measurement commits** on `origin/main` since 2026-11-06; **87** touch `templates/learn` or `learn_registry.py`. Template edits in W: jupiter-in-10th 9, debilitated-sun 6, gochar-2026 5, sade-sati 4. **I cannot attribute any page-level movement to one ship.** |
| Seasonality | `festival_registry.py` places no festival inside W that the band pages are about. `gochar-2026` is year-bound and alone is **+4,074 of the +16,198 page-row impression gain (25%)** (4,872 vs 798). No year-earlier window exists, so the seasonal share is **not determined**. |
| Reachability | `verify-production` passed on every one of the last 20 runs (2026-12-02 → 12-06, newest `bc2a96d6`). `llm-usage.json` shows **0 5xx and 0 LLM fallbacks in 2026-11-30 → 12-06**. This week's pages were reachable. I have no equivalent file for 11-06 → 11-29. |
| Sample size | GA4: 969 sessions in W, 9 landings with ≥ 30 sessions; a page-level engagement rate on 20–50 sessions moves ±15 points on 3 sessions. Most page-level GA4 deltas are noise. GSC page counts are solid down to ~100 impressions. |
| Window position drift | Site-level GSC position was **8.8, 8.3, 9.4 on 11-28, 11-29, 11-30** against 6.0–7.4 on every other day of W (7.3 on 12-01, 6.8 on 12-02, 7.6 on 12-03). These are the days at 1,475–1,745 impressions. It fits low-ranked pages entering (dated `/panchang/*` at 8–10). **Cause not determined**; a per-day page export (#953, open) settles it. |

## 4. Levers

### Lever 1 — Growth, W vs P (`ga4-trend.json`, `gsc-trend-page.json`, `gsc-daily.json`)

| metric | W | P | change |
|---|---|---|---|
| GA4 sessions | **969** | 539 | +430 (**+79.8%**) |
| GA4 active users | **817** | 424 | +393 (+92.7%) |
| GA4 new users | 808 | 416 | +392 (+94.2%) |
| GA4 engaged sessions | 386 | 244 | +142 (+58.2%) |
| engaged-session rate | 39.8% (386/969) | 45.3% (244/539) | **−5.5 pt** |
| engagement seconds | 100,217 | 55,412 | +80.9% |
| returning user-days (share) | 87 (**9.7%** of 896 active user-days) | 78 (**15.8%** of 494) | **−6.1 pp**; both windows `status ok`, ≥ 50 user-days, so **down** |
| GSC clicks, 14 days first half → second half of W | 230 → 282 | | rising inside W |
| GSC impressions, first → second half of W | 15,658 → 20,796 | | rising inside W |

| channel (W vs P) | sessions | engaged sessions (rate) | read |
|---|---|---|---|
| Organic Search | **632 vs 291** (+117%) | 343 vs 162 (54% vs 56%) | **the real growth**; engagement rate held |
| Direct | 332 vs 232 (+43%) | **41 vs 74 (12% vs 32%)** | grew while engaged sessions **fell** 45%; the mix that looks automated (see anomalies) |
| AI Assistant | 6 vs 12 (−50%) | 1 vs 8 | small numbers; cause not determined |
| Unassigned | 0 vs 5 | – | gone |

**Which page groups drive the GSC change (impressions W vs P, `gsc-trend-page.json`):** `/learn` 33,697 vs 18,891 (clicks 434 vs 201); `/muhurat` 1,188 vs 237 (clicks 45 vs 10, nearly all `griha-pravesh` 996 vs 99); `/panchang` 364 vs 80; `/numerology` 245 vs 58; `/matching` **115 vs 354** (position 4.5 → 11.8). Six pages carry most of the change: gochar-2026 (+4,074), 7th-lord (+1,655), jupiter-in-10th (+1,642), planets-in-7th (+1,585), griha-pravesh (+897), saturn-in-10th (+801).

**Structural vs seasonal: not determined** (no year-earlier window; 411 commits). What the data shows: growth is organic search, it sits on article pages already at position 5–8, and it is concentrated in a handful of pages. The +80% sessions is not all growth: the Direct channel added 100 sessions and lost 33 engaged ones.

**Against the weekly goals on #1246 (W49, week ending 2026-12-06; my window ends 12-03, so this is a read, not the goal's own scoring):**

| goal | target | W reading | note |
|---|---|---|---|
| g2 GSC clicks, 28 d | 500 | **512** | at target on this window |
| g3 GSC impressions, 28 d | 34,500 | **36,454** | at target on this window |
| g5 GA4 users, 28 d | 800 | **817** | at target on this window; includes the Direct mix above |

**Anomaly days (`ga4-anomalies.json`: 0 spikes, 5 watch days; each named):**

| date | active users (median 30) | source | engagement | read |
|---|---|---|---|---|
| 2026-11-06 | 57 | direct → `/rashifal/aries` (6), `/r/zzzzzz` (3), tool pages; 19 of 50 sessions zero-engagement (desktop US) | mixed | **mixed: part automated**; GSC clicks 17, Discover 0 |
| 2026-11-10 | 40 | direct → `/matching` (5), `/numerology` (4), bing → `/numerology` (4); 21 of 35 zero-engagement, desktop US | mixed | **mixed: ~60% automated-looking**; not growth |
| 2026-11-15 | 51 | google / organic → `/learn/rahu-mahadasha-ketu-antardasha/` (6, 83% engaged, 242 s) plus direct 5 on `/panchang/2026-12-02` at 0% engaged | real readers plus direct automated | GSC clicks 14, **Discover 0**, so the Discover reading does not apply; cause of the organic share not determined |
| 2026-11-28 | 48 | direct → `/matching`; **20 of 41 sessions zero-engagement, 17 Chrome desktop Singapore** | mixed | **mixed: ~49% automated-looking**; GSC clicks 16; Discover 0; the same day GSC average position fell to 8.8 |
| 2026-12-02 | 43 | google / organic → 7th-lord (4 sessions at 6 s), jupiter-in-10th (4); 16 of 41 zero-engagement (desktop Singapore 6, China 3) | mixed | **mixed: ~39% automated-looking**; GSC clicks 29 |

Automated traffic is **not growth**. Also unexplained: `gsc-daily.json` has **36 clicks on 2026-11-23** (CTR 2.86%; every other day of W is 8–29), and GA4 had 38 active users that day, under the watch bar, so there is no breakdown. Cause not determined (#953 settles it).

Google Discover: **0 clicks, 0 impressions on all 28 days** (`gsc-discover.json`; 0 pages). `admin_sessions` 0 on every day from 2026-11-12. No internal-traffic leak to file.

### Lever 2 — Where time is spent (`verify-first.json`, `ga4.json`, W)

| page (landing, query string folded) | sessions | engaged sessions (rate) | avg engagement | GSC impressions | position |
|---|---|---|---|---|---|
| /muhurat/griha-pravesh | 46 | 40 (**87%**) | **94 s** | 996 | 6.9 |
| / | 58 | 31 (53%) | 220 s | 237 | 5.7 |
| /learn/rahu-mahadasha-ketu-antardasha | 55 | 30 (55%) | 130 s | 2,218 | 6.7 |
| /learn/career-during-sade-sati | 37 | 20 (54%) | 242 s | 1,425 | 5.5 |
| /learn/jupiter-in-10th-house-career | 49 | 19 (**39%**) | **53 s** | 2,940 | 6.7 |
| /learn/7th-lord-placement-marriage-guide | 54 | 18 (**33%**) | **53 s** | 2,665 | 6.9 |
| /learn/10th-lord-in-6th-house-career | 28 | 18 (64%) | 174 s | 730 | 7.1 |
| /learn/gochar-2026-planetary-transits | 43 | 14 (**33%**) | **35 s** | **4,872** | 4.4 |
| /learn/sade-sati | 26 | 14 (54%) | 211 s | 2,028 | 11.8 |
| /learn/debilitated-sun-career | 20 | 10 (50%) | 60 s | 2,287 | 6.3 |

The three highest-impression pages (gochar-2026, jupiter-in-10th, 7th-lord) hold readers 35–53 s with 33–39% engaged (#1638 open on this). The tool funnels visible: `/muhurat/griha-pravesh` is the best-engaged page of the ten at 87%; `/matching` has 15 sessions, 2 engaged (**87% bounce**), `/numerology` 19 sessions, 8 engaged, `/kundli` 21 sessions, 8 engaged.

`cta_click` (W, 34 events): `/learn/name-numerology-explained/` → `/numerology` 5, `/learn/career-during-sade-sati/` → `/` 4, `/learn/sade-sati/` → `/kundli` 2 and → `/sade-sati-check` 2, others 1–2. 5 of 34 carry `(not set)` on both paths.

### Lever 3 — Errors (`llm-usage.json`, 2026-11-30 → 12-06; `verify-production.yml` runs)

| route | calls | hits (rate) | tokens per call | errors / fallbacks | tracked? |
|---|---|---|---|---|---|
| natal | 77 | 59 (76%) | 6,683 | 0 | – |
| ask | 34 | 0 (**0%**) | 2,003 | 0 | 0 hits of 34 calls; whether that is intended I did not check |
| rashifal | 28 | 26 (92%) | 4,379 | 0 | – |
| today / yearly / monthly / dasha_deep_dive | 5 / 4 / 4 / 1 | 2 / 2 / 1 / 0 | 1,932 / 2,972 / 2,099 / 1,512 | 0 | – |

Totals: 153 calls, hit rate 58%, **0 fallbacks, 0 HTTP 5xx on all 7 days**, 326,238 input tokens in 7 days. Peak day by tokens: 2026-12-04 (137,884 measured). `verify-production`: **20 of the last 20 runs success** (2026-12-02 19:26Z → 2026-12-06 01:49Z). **No route has errors; no issue to file.**

### Lever 4 — Search demand (`gsc-all.json`, `gsc-trend-query.json`; the query file has **15% coverage**)

| theme (visible queries only) | queries | impressions | clicks | existing page | read |
|---|---|---|---|---|---|
| "X in 10th house" (jupiter, guru, sun, saturn) | 123 (career/10th) | 1,176 | 7 | `/learn/jupiter-in-10th-house-career/` (pos 6.7), `/learn/saturn-in-10th-house-career/` | "jupiter in 10th house" **242 impressions, position 8.5, 1 click**; "guru in 10th house" 93 at 8.2, 0 clicks |
| sun debilitation | – | "sun debilitated in which sign" 203 at 6.6, "sun is debilitated in which sign" 93 at 5.1, "sun debilitation degree" **67 (new) at 6.5**, all ≤ 1 click | | `/learn/debilitated-sun-career/` | #835 targets exactly this; pending to 12-14 |
| rahu–ketu mahadasha | 79 queries on "rahu" | 695, 16 clicks | | `/learn/rahu-mahadasha-ketu-antardasha/` | head query "rahu mahadasha ketu antardasha" **339 → 224 impressions**, position 8.3 → 5.9; page impressions −33% at a flat 6.7: **the one decay on a page that earns clicks** (45 clicks, the top page); cause not determined |
| "which mahadasha is best for career" | 1 | 73 at 8.4, 0 clicks | | #1072 section on the page it points to | pending to 12-18 |
| sade sati follow-ups | 120 queries | 391, 1 click | | `/learn/sade-sati/`, `/learn/career-during-sade-sati/` | new long-tail queries at 21–66 ("sade sati comes after how many years" 29 at 21.0, "astrology sade sati" 28 at **66.0**, "next sade sati" 26 at 59.4): they dilute the page's average position |
| marriage / 7th | 199 | 682, 9 clicks | | 7th-lord, planets-in-7th (CTR 1.31%, 0.92%) | "7th lord in 12th house love or arranged marriage" 37 at 5.6, 0 clicks |

**Queries with no page: not determinable.** No query → page map exists (#1432 / #1437 open). I name existing pages where the topic is plain and propose none. **Pages that fell out:** `/matching` 354 → 115 impressions, position **4.5 → 11.8** (#1076 open); `/learn/pushya-nakshatra/` 180 → 0 (gone), `/learn/jupiter-remedies/` 60 → 0, `/learn/santan-prapti-children-in-kundli/` 36 → 0, `/learn/chandra-moon-in-vedic-astrology/` 31 → 0 (all four `Crawled - currently not indexed`, tracked by #1690).

**Dated Panchang demand:** `/panchang/2026-12-02` had 154 impressions at position 9.7 in W; dated panchang pages total 355 impressions in the band. `/festivals` (the hub): **247 impressions at position 35.4, 0 clicks**, versus 267 at 31.3 in P: 4 positions lower.

### Lever 5 — Content opportunities (festival dates from `festival_registry.py`; next 8 weeks = to 2027-01-31)

| date (registry) | festival | existing page | visible demand in `gsc-trend-query.json` |
|---|---|---|---|
| **2026-12-14** | Vivah Panchami | none; only the `/festivals` hub (position 35.4) | **no matching query visible** (partial export; this is a gap, not "no demand") |
| **2026-12-20** | Gita Jayanti | none; hub only | none visible |
| **2026-12-23** | Dattatreya Jayanti (registry notes a kshaya Purnima, fixed by pradosh) | none; hub only | none visible |
| 2027-01-15 | Makar Sankranti and Pongal | `/learn/makar-sankranti-2027/` (**`Discovered - currently not indexed`**, no crawl) | none visible; #1639 tracks it |
| 2027-02-11 (just past the 8-week edge) | Vasant Panchami | none | none visible |

Annual pages whose year is ending: `/learn/gochar-2026-planetary-transits/` (4,872 impressions, the top page; successor `gochar-2027` is `URL is unknown to Google`, #1606 pending), `/learn/diwali-muhurat-2026/` (63 impressions at 11.6 in W; Diwali is past), `/learn/karva-chauth-2026/` (past). `/learn/griha-pravesh-muhurat-2026-2027/` and `/learn/vivah-muhurat-2027/` are `Crawled - currently not indexed` and are in `request_indexing` (#1636 open). **Dates are quoted from `festival_registry.py`; I did not verify them against an almanac this run.** No page proposal here: product-manager decides.

### Lever 6 — Index status (`index-status.json`, captured 2026-12-06 02:25Z)

| status | URLs |
|---|---|
| Submitted and indexed | **165** of 215 |
| Crawled - currently not indexed | 27 |
| Discovered - currently not indexed | 12 |
| URL is unknown to Google | 11 |
| canonical mismatch / blocked / errors | 0 / 0 / 0 |
| changed after Google's last crawl (`stale`) | 153 |

**Not-indexed with impressions in W (11 pages, total 87):** ashwini-nakshatra 33 (last crawl 2026-09-18), swati-nakshatra 14, marriage-delayed 12, rohini-nakshatra 6, rahu-remedies 4, dhana-yoga 4, muhurat/business 3 (**last crawl 2026-07-31**), hasta-nakshatra 3, ketu-remedies 3, vivah-muhurat-2027 3 (50 in P), marriage-timing-kundli 2. Value is low; these are the losing pages from P.

**Highest-value stale pages** (changed after Google's last crawl, W impressions): `/learn/7th-lord-placement-marriage-guide/` 2,665 (changed 12-01, last crawled **11-23**), `/learn/planets-in-7th-house-marriage/` 2,167 (changed 12-01, last crawled 11-25), `/muhurat/griha-pravesh` 996. `/muhurat` and `/dasha` are `URL is unknown to Google` (#1714 open). The `request_indexing` list (10 URLs) holds the four stalled /learn pages, both 2027 muhurat pages, gochar-2027 and makar-sankranti-2027, plus the two 7th-house pages. The quota is not a constraint (215 of 2,000).

### Lever 7 — Measurement gaps (this run against the last three reports: 2026-12-01, 12-03, 12-04)

| gap | in all three? | open issue | action |
|---|---|---|---|
| ten highest-impression **queries** not determinable (15% coverage) | yes | **#1432**, #1437 | none, covered |
| per-day page export, so the 11-28 → 11-30 position drift and the 11-23 click spike have no cause | yes | **#953** open | none, covered |
| GA4 `page_location` not exported (#1066, #1093 cannot be scored) | in the 12-01 and 12-04 reports | **#1237**, #1448 open | none, covered |
| queries with no page | yes | #1432 / #1437 | none, covered |
| Direct channel cannot be split into human and automated | yes | **#1364**, #1638 open | none, covered |
| GA4 daily rows sum to 973 vs 969 in `ga4.json` | yes (879/882, 909/911, 939/943) | none | **not filed**: a 0.4% gap, probably sessions spanning midnight (unconfirmed), changes no conclusion |
| 5xx per route | no longer a gap: 7 of 7 days recorded | – | closed |
| `muhurat_searched` absent from GA4 (#1469) | no longer a gap: **24 events in W** (since 2026-11-18) | #1469 open | its own state is for the owner of that issue; I measured 24 |
| prior-window returning users | closed by #1641: both windows `status ok` | – | closed |

**Every gap repeated in all three reports has an open issue.** No new issue filed for a gap.

## 5. Decay (the page that earns clicks)

| page | P → W impressions | clicks | position | finding |
|---|---|---|---|---|
| `/learn/rahu-mahadasha-ketu-antardasha/` | 3,315 → 2,217 (−33%) | 41 → 45 | 6.7 → 6.7 | the top page by clicks lost a third of impressions at a flat average position; head query 339 → 224 impressions. **Cause not determined**; the 4 template edits in W are a confound |
| `/learn/sade-sati/` | 1,911 → 2,028 | 11 → 18 | 6.4 → **11.8** | position average fell 5.4 while clicks rose 64%; long-tail queries at 21–66 entered. **Not clean decay**; the partial query file cannot say how much of the fall is query mix. #1437 would settle it |
| `/matching` | 354 → 115 | 2 → 3 | 4.5 → **11.8** | a tool page that fell out of the top 5; #1076 open. Confounded: #508 retitled it on 2026-11-03 (outside W, inside P's last days) |
| `/learn/vimshottari-dasha-explained/` | 214 → 440 | 1 → 3 | 7.1 → 9.7 | more impressions at a worse average, likely broader queries matched |
| `/festivals` | 267 → 247 | 0 → 0 | 31.3 → 35.4 | not in the band; position 35 |

I filed no decay issue: the one candidate with no tracker is rahu-mahadasha-ketu-antardasha, and its cause is not determined. The measurement that settles it is the query → page map (#1432 / #1437).

## 6. Funnel (`ga4-events.json`, `kundli-submissions.json`)

| step (W, GA4 event counts) | count |
|---|---|
| session_start | 972 |
| page_view | 1,724 |
| feature_view | 443 |
| form_start | 55 |
| tool_submitted | 111 |
| kundli_generated | 41 |
| ask_answered | 102 |
| muhurat_searched | 24 (since 2026-11-18) |
| matching_completed / numerology_completed / dosha_check_completed | 7 / 4 / 4 (since 2026-11-18) |
| cta_click | 34 |
| share / language_switched | 5 / 2 |
| subscribe_completed | **0** |

**Ratio of server-side fresh kundlis to GA4 `kundli_generated` (#1068): not computable.** The GA4 window starts 2026-11-06; the collector's `window.from` is 2026-11-09 and its `non_probe_dates` begin 2026-11-24, so no GA4 window fits inside the marked days. I do not divide `totals.fresh_generations` (51) by GA4. Server-side `non_probe` days sum to 28 over 12 marked days (2026-11-24 → 12-05); **2026-12-04 alone holds 11 fresh generations** against 0–3 on every other day, which I cannot explain from these files (GA4 for 12-04 is not in W). The largest step loss in W is session → `form_start` (972 → 55, 5.7%), but `form_start` fires on pages with a form, so it is not a funnel denominator I can defend.

## 7. Issues filed or commented this run

| action | detail |
|---|---|
| new issue | **none**: every finding with an action has an open issue (#1600, #1638, #1364, #1432, #1437, #953, #1237, #1076, #1714, #1636) or its cause is not determinable from these files |
| new issue comment | **none**: no issue became clean in W (the nearest is #518, scoreable 2026-12-07); the pending notes are already on each issue |
| timers | `/tmp/analyst-timers.txt`, 25 lines, one per pending issue (idempotent keys) |

## 8. What I could not determine, and the measurement that would settle it

| not determined | measurement |
|---|---|
| the ten highest-impression queries (the objective's wording) | `gsc-query-page.json` (#1437) |
| cause of the 11-28 → 11-30 site position drift and the 11-23 click spike | the per-day page export (#953) |
| structural vs seasonal growth | a year-earlier window; none exists (the site is under a year of data) |
| what share of Direct sessions is automated | #1364 |
| why rahu-mahadasha-ketu-antardasha lost a third of impressions | #1437 |
| why 2026-12-04 has 11 fresh kundlis | the 12-04 GA4 day and event log, not in this run's window |
| whether the Direct growth is one source | a landing × country export for Direct (partly in `ga4-anomalies.json` for the 5 watch days only) |

**Not scored this run, and why.** Nothing was scored: no issue was clean. #518 is the next, tomorrow.
