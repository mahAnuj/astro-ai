# Analyst report — 2026-12-07

Every number below was read this run from the `/tmp` exports, `gh` and `git`. "Not determined" means the files do not say; it does not mean zero.

**Windows.** **W** = 2026-11-07 → 2026-12-04 (28 days, last 3 excluded). **P** = 2026-10-10 → 2026-11-06 (the 28 days before). A number on any other window says so.

## 0. Coverage — read before any number

| Export | Dimension | Window | Coverage | Note |
|---|---|---|---|---|
| `gsc-band.json` | page, position 6–20 | W | whole fetch 100% of 37,251 impressions; **printed band rows 92 = 68% (25,206 impressions)** | `truncated: false`; position is the page's average, not a query's |
| `gsc-all.json` | page | W | 100% (127 pages) | |
| `gsc-trend-page.json` | page | W vs P | 100% of W | P total is the sum of its rows (21,046); its coverage is not stated |
| `gsc-trend-query.json` | query | W vs P | **15%** of W impressions (5,472 of 37,251) | partial view; Google withholds the rest |
| `gsc-daily.json` | date | W | 100% | |
| `ga4.json` | landing × channel | W | 100% of 945 sessions (172 rows, 118 landings) | landings include query strings; I folded them |
| `ga4-daily.json` | date | W | 28 of 28 days with traffic | daily sessions sum to 950 vs 945 in `ga4.json`/`ga4-trend.json` (5-session gap, not filed) |
| `ga4-trend.json` | totals, channel | W vs P | totals | |
| `ga4-events.json` | event | W | 21 events, not truncated | `cta_click` exists only from 2026-11-03, so W holds full history |
| `kundli-submissions.json` | server-side, per day | 2026-11-10 → 12-07 | 2 days unknown | W is not covered by `non_probe_dates` (see section 5) |
| `index-status.json` | URL Inspection per sitemap URL | capture 2026-12-07T02:37Z | 215 of 215 inspected, 0 errors | `impressions_matched` 121 of 127 |
| `llm-usage.json` | route | 2026-12-01 → 12-07 (7 days) | 6 of 7 days recorded for 5xx | |
| `gsc-discover.json` | Discover | W | **0 impressions, 0 clicks every day** | measured zero |
| `ga4-anomalies.json` | spike / watch days | W | 28 days checked | **`spikes` empty; `watch` holds 4 days** |

## 1. The 6–20 band against OBJECTIVE.md (W, page dimension)

Objective as worded: *move the band into the top 5 on the ten highest-impression queries.*

| | Value |
|---|---|
| **The ten highest-impression queries** | **not determinable.** The query export sees 15% of impressions, so the ten cannot be named. The only visible query at position ≤ 5 with real volume is "yes" (147 impressions, position 3.7), not an astrology query. #1432 / #1437 open (query × page export) |
| Band, pages at 6–20 (printed) | 92 pages, 25,206 impressions, 350 clicks, weighted CTR 1.39% (W) |
| Band pages with ≥ 300 impressions | 18 pages, weighted CTR 1.34%, **median CTR 0.95%** (W) |
| Pages at position ≤ 5 with ≥ 100 impressions | 3: `gochar-2026` 5,190 impr at 4.3; `chronic-health-issues-kundli` 648 at 4.3; `purva-phalguni-nakshatra` 100 at 4.5 (W) |

Top of the band, ranked by `band_opportunity` (W, 2026-11-07 → 2026-12-04, band file):

| # | Page | Impr | Clicks | CTR | Pos | Pos in P | Clicks in P |
|---|---|---|---|---|---|---|---|
| 1 | `/learn/jupiter-in-10th-house-career/` | 3,041 | 39 | 1.28% | 6.7 | 6.9 | 10 |
| 2 | `/learn/7th-lord-placement-marriage-guide/` | 2,827 | 38 | 1.34% | 6.9 | 7.3 | 12 |
| 3 | `/learn/debilitated-sun-career/` | 2,257 | 14 | 0.62% | 6.3 | 6.6 | 13 |
| 4 | `/learn/planets-in-7th-house-marriage/` | 2,181 | 20 | 0.92% | 6.5 | 5.8 | 6 |
| 5 | `/learn/sade-sati/` | 2,058 | 19 | 0.92% | **11.8** | 6.5 | 11 |
| 6 | `/learn/rahu-mahadasha-ketu-antardasha/` | 2,118 | 41 | 1.94% | 6.8 | 6.6 | 46 |
| 7 | `/learn/panch-mahapurush-yoga/` | 1,232 | 15 | 1.22% | 7.5 | 6.8 | 10 |
| 8 | `/learn/saturn-in-10th-house-career/` | 941 | 16 | 1.70% | 6.8 | 8.8 | 2 |
| 9 | `/learn/mangal-mars-in-vedic-astrology/` | 708 | 5 | 0.71% | 7.8 | – | – |
| 10 | `/learn/rahu-in-vedic-astrology/` | 588 | 1 | 0.17% | 8.1 | – | – |
| 11 | `/learn/manglik-dosh/` | 560 | 5 | 0.89% | 7.8 | – | – |
| 12 | `/learn/sun-mahadasha/` | 684 | 14 | 2.05% | 6.6 | 5.6 | 4 |
| 13 | `/muhurat/griha-pravesh` | 1,019 | 36 | 3.53% | 6.8 | 5.8 | 9 |

**CTR outliers** (position ≤ 8.2, ≥ 300 impressions, CTR under the 1.34% band weighted rate). These are title / meta problems if the position holds; I propose no edit.

| Page | Impr | Clicks | CTR | Pos | Tracked |
|---|---|---|---|---|---|
| `rahu-in-vedic-astrology` | 588 | 1 | 0.17% | 8.1 | – (title/desc edit #1647 shipped 2026-12-01, inside W, so its effect is mixed into W) |
| `guru-jupiter-in-vedic-astrology` | 301 | 0 | 0.00% | 7.3 | – |
| `debilitated-sun-career` | 2,257 | 14 | 0.62% | 6.3 | – |
| `shukra-venus-in-vedic-astrology` | 462 | 3 | 0.65% | 6.2 | #1647 shipped inside W |
| `mangal-mars-in-vedic-astrology` | 708 | 5 | 0.71% | 7.8 | #1647 shipped inside W |
| `manglik-dosh` | 560 | 5 | 0.89% | 7.8 | – |
| `planets-in-7th-house-marriage` | 2,181 | 20 | 0.92% | 6.5 | #1643 shipped 2026-12-01, inside W |
| `kundali-matching-ashtakoot-guna-milan` | 411 | 4 | 0.97% | 7.2 | – |
| `gochar-2026-planetary-transits` (not in band; position 4.3) | 5,190 | 29 | 0.56% | 4.3 | #1600 open |

**Decay** (W vs P, page dimension; ≥ 100 impressions in both unless stated):

| Page | Impr P → W | Clicks P → W | Pos P → W | Reading |
|---|---|---|---|---|
| `/learn/sade-sati/` | 1,901 → 2,058 | 11 → 19 | 6.5 → **11.8** | position drop of 5.3 off the band's best; clicks still rose. **Cause not determined.** Reference: #426 scored MISS on this page's guard on 2026-12-03 |
| `/matching` | 359 → 111 | 2 → 3 | 4.7 → **11.2** | lost page one; #1076 open |
| `/learn/vimshottari-dasha-explained/` | 234 → 450 | 1 → 4 | 7.1 → 10.6 | more impressions at a worse average |
| `/learn/rahu-mahadasha-ketu-antardasha/` | 3,395 → 2,118 | 46 → 41 | 6.6 → 6.8 | **−37.6% impressions at flat position**; the top page by clicks; the query export shows head query "rahu mahadasha ketu antardasha" 359 → 204 impressions at position 8.1 → 6.0 (partial). **Cause not determined** |
| `/learn/pushya-nakshatra/` | 176 → 0 | 2 → 0 | 7.3 → gone | `Crawled - currently not indexed` (index-status); #1690 tracks 4 such pages |
| `/learn/jupiter-remedies/` | 58 → 0 | 0 → 0 | 6.9 → gone | same |
| `/festivals` | 274 → 234 | 0 → 0 | 32.7 → 34.5 | the hub is nowhere near page one |

Site-level position in `gsc-daily.json` was **8.8, 8.3, 9.4 on 2026-11-28, 11-29, 11-30** against 6.0–7.6 on the other 25 days (7.3 on 12-01). Those are the days at 1,475–1,745 impressions. It fits low-ranked dated `/panchang/*` pages entering; **cause not determined**. A per-day page export (#953, open) settles it. Also unexplained: **36 clicks on 2026-11-23** (CTR 2.86%; every other day of W is 8–29); GA4 had 38 active users that day, under the watch bar (median 30 + 10 = 40), so there is no breakdown.

## 2. Scores — closed issues with `thesis:` + `metric:` (closed since 2026-10-23)

Today − 31 days = 2026-11-06, so a clean window needs a deploy on or before that date. I read every issue's earlier analyst comments before writing.

**Posted this run: one comment, on #518** (see below). **No comment on any other issue**: each pending one already carries its "pending" note, and I post nothing further until its window is clean. All 23 pending issues are written to `/tmp/analyst-timers.txt` (section 2c).

### 2a. Scored (clean window), all ever posted

| Issue | Thesis / metric | Deploy | Verdict | Scored |
|---|---|---|---|---|
| **#518** learn → tool routes | pages/session on `/learn/*` landings ≥ 2.0; sessions reaching /kundli, /matching, /dasha | last slice #754, 2026-11-06 | **MISS on pages/session: 1.63 all channels, 1.89 organic, both < 2.0** (up from 1.33 / 1.39 reference). Primary click metric **not determinable** (no landing × event export, #1534). 9 of 32 `/learn` `cta_click` events went to /kundli, /matching or /dasha | **2026-12-07 (this run)** |
| #426 Saturn exit dates | guard: `sade-sati` GSC position | 2026-11-02 | **MISS on guard (b)** | 2026-12-03 |
| #508 `/matching` title/meta | CTR ≥ 1.0% on ≥ 300 impressions | 2026-11-03 | **INCONCLUSIVE** — the ranking gain it started from is gone (position 4.7 → 11.2 in W) | 2026-12-04 |
| #685 sade-sati title | CTR ≥ 1.2% on ≥ 1,200 impressions | 2026-11-03 | **INCONCLUSIVE and not a pass**; in W the page has 2,058 impressions, 19 clicks, CTR 0.92%, position 11.8 (this run's files) | 2026-12-04 |
| #570 `cta_click` | event rows by from/to path | 2026-11-03 | HIT on presence; click denominator unmeasured | 2026-12-04 |
| #553 panch-mahapurush | pages/session | 2026-10-31 | HIT on the number, weakly attributable | 2026-12-01 |
| #782, #1115, #1217, #1277, #1641 | the export exists | various | MET | various |

### 2b. Pending — one note already posted, nothing new posted

| Issue | Scoreable from | Issue | Scoreable from |
|---|---|---|---|
| #735 admin sessions → 0 | 2026-12-12 | #1226 `tool_submitted` ≥ 6 of 9 tools | 2026-12-19 |
| #528 `q=` in landing | 2026-12-10 | #1229 login / language / share events | 2026-12-19 |
| #835 debilitated-sun clicks | 2026-12-14 | #1322, #1325, #1336 muhurat finder | 2026-12-22 |
| #1066, #1093 PII in GA4 URLs | 2026-12-16 | #1411, #1416 `tool_error` markers | 2026-12-24 |
| #1073, #1074, #1075 | 2026-12-17 | #1070 funnel instrumentation | 2026-12-25 |
| #1068, #1071 (guard), #1072 | 2026-12-18 | #1606 gochar-2027 indexed | 2026-12-30 |
| | | #1639, #1690 | 2027-01-31 |
| | | #1571, #1071 (main metric) | 2027-02-28 |

Presence tests that could resolve early, for the record only (I do not post early): in W, `ga4-events.json` has `tool_submitted` 140, `matching_completed` 7, `numerology_completed` 4, `muhurat_searched` 24, `dosha_check_completed` 4, `share` 7, `language_switched` 2, `subscribe_completed` **0**, and **no `login` row** among the 21 events. So #1229 (needs `login`, `language_switched`, `share` all non-zero) is **not met on W** as it stands.

### 2c. Timers

`/tmp/analyst-timers.txt` holds 23 lines, one per pending issue, in the exact format `target=issue:<n> key=score-<n> due=<date> action=measure:<n>`. #1071 carries its first read (2026-12-18); the main metric is read on 2027-02-28.

## 3. Confounds (named before any delta)

| Confound | Finding |
|---|---|
| **Concurrent ships** | `git log origin/main --since=2026-11-07`: **611 commits** in W, so no single ship can be credited. SEO copy touching band pages inside W: #1647 (Mangal, Shukra, Rahu titles/descriptions, 2026-12-01), #1643 (7th-lord and planets-in-7th leads, 2026-12-01), #1602 (gochar-2026 title, 2026-11-29), #1693 (links to four stalled pages, 2026-12-04, in the last days of W), #1716 (/muhurat and /dasha in-body links, 2026-12-05, after W) |
| **Seasonality** | `festival_registry.py` places no festival inside W that the band pages are about. `gochar-2026` is year-bound and alone is **+4,352 of the +16,325 page-row impression gain (26.7%)**. No year-earlier window exists, so the seasonal share of the rest is **not determined** |
| **Was the page working?** | 59 of 60 `verify-production` runs (2026-11-27 → 12-06) succeeded; the one failure (2026-11-30 05:01Z, run 46356903707) failed in the deploy-wait step with the smoke sweep at `0-bad-of-190`, which matches #341 (the exact deploy gate waiting for a SHA), not a site fault. `llm-usage.json`: 0 fallbacks and 0 5xx in 2026-12-01 → 12-07 |
| **Automated traffic** | Direct sessions add volume and no engagement (section 4). All GA4 deltas that include Direct are flagged |
| **Sample size** | Most per-page click counts are under 50 in 28 days; a 5-click move is noise. Site-level deltas below are large enough to carry (945 vs 588 sessions; 514 vs 245 clicks) |

## 4. Lever 1 — Growth (W vs P)

| Metric | P | W | Change | Coverage / note |
|---|---|---|---|---|
| GA4 sessions | 588 | 945 | **+60.7%** | 100% |
| GA4 active users | 471 | 788 | **+67.3%** | |
| GA4 new users | 462 | 783 | +69.5% | |
| GA4 engaged sessions | 259 | 388 | +49.8% | engaged rate 44.0% → 41.1% |
| Avg engagement per session | 98 s | 110 s | +12% | `engagement_seconds` / sessions, computed |
| GSC impressions | 21,046 | 37,251 | **+77%** | P is the sum of P page rows |
| GSC clicks | 245 | 514 | **+110%** | |
| GSC site CTR | 1.16% | 1.38% | +0.22 pp | computed from the two lines above |

Within W: GA4 sessions in the first 14 days 438, last 14 days 512; GSC impressions 15,607 → 21,644 and clicks 224 → 290 (same split). Growth is still rising at the end of W, not a one-week spike.

**By channel (W vs P; users per channel must not be summed):**

| Channel | Sessions P → W | Engaged sessions P → W | Engaged rate W | Reading |
|---|---|---|---|---|
| **Organic Search** | 313 → 630 (**+101.3%**) | 172 → 349 | 55.4% | the real growth; 147 s avg engagement |
| **Direct** | 257 → 312 (+21.4%) | 78 → **37** (−52.6%) | **11.9%** | sessions up, engaged sessions halved; 37 s avg. Not growth |
| AI Assistant | 13 → 5 (−61.5%) | 8 → 1 | 20% | small numbers; cause not determined |
| Unassigned | 5 → 0 | – | – | gone |

**Which page groups drive the GSC change (W vs P, page rows):**

| Group | Impr P → W | Clicks P → W |
|---|---|---|
| `/learn/*` | 19,493 → 34,446 | 214 → 432 |
| `/muhurat/*` | 267 → 1,221 | 12 → 46 |
| `/panchang/*` (dated) | 82 → 373 | 1 → 4 |
| `/rashifal*` | 228 → 306 | 0 → 1 |
| other | 976 → 1,025 | 18 → 31 |

`/learn` is 92% of W impressions (34,446 of 37,371 page-row total). Top risers: `gochar-2026` 838 → 5,190 (position 6.1 → 4.3), `7th-lord` 1,071 → 2,827, `jupiter-in-10th` 1,358 → 3,041, `planets-in-7th` 642 → 2,181, `/muhurat/griha-pravesh` 127 → 1,019 (clicks 9 → 36).

**Returning users:** `ga4-trend.json`: W 87 returning user-days of 869 = **10.0%**, P 80 of 543 = **14.7%**; both windows `status: ok` with ≥ 50 user-days, so the call is **down 4.7 points**. `ga4-daily.json` gives 10.4% for W on its own base. These are user-days, not people. Absolute returning user-days rose 80 → 87 while new users rose 69.5%: the share fell because arrivals grew faster than returners.

**Structural vs seasonal: not determined** (no year-earlier window; 611 commits). What the data shows: growth is Organic Search, sits on article pages already at position 5–8, and is concentrated in a handful of pages.

**Discover:** 0 clicks and 0 impressions on all 28 days, so no spike in W is Discover.

**Spike / watch days** (`spikes` is empty; `watch` = active users ≥ median 30 + 10 = 40):

| Date | Active users | Source (top) | Automated? | GSC clicks that day | Discover |
|---|---|---|---|---|---|
| 2026-11-10 | 40 | direct → `/matching` (5 sessions) | **mixed: 21 of 35 sessions zero-engagement** (US desktop: 9 `(not set)` browser, 8 Chrome, 2 Edge) | 14 | 0 |
| 2026-11-15 | 51 | google / organic → `/learn/rahu-mahadasha-ketu-antardasha/` (6 sessions, 83% engaged, 242 s); also direct 5 on `/panchang/2026-12-02` at 0% engaged, 3 on `/kundli` at 0% | real readers plus automated direct (Chrome mobile **China 9 sessions at 0%**) | 14 | 0 |
| 2026-11-28 | 48 | direct → `/matching` (2) | **mixed: 20 of 41 zero-engagement, 17 Chrome desktop Singapore** | 16 | 0 |
| 2026-12-02 | 43 | google / organic → `7th-lord` (4 sessions) | **mixed: 16 of 41 zero-engagement** (Singapore desktop 6, China 3, Safari mobile India 4) | 29 | 0 |

Three of four watch days carry zero-engagement direct or China/Singapore/US-desktop sessions. **That share is automated traffic, not growth.** The 11-15 organic share is real readers, cause of the organic bump on that date not determined (GSC clicks 14, flat; Discover 0, so the Discover reading does not apply).

**Internal-traffic leak (`admin_sessions`):** 2 on 2026-11-09 (before the 2026-11-12 cut-off from #735) and **0 on every day from 2026-11-12 → 2026-12-04**. No leak. #735 is pending its own clean window on 2026-12-12.

## 5. Lever 2 — Where time is spent (W)

W-level: 945 sessions, **388 engaged (41.1%)**, 104,344 engagement seconds = **110 s per session**. Organic Search 55.4% engaged at 147 s; Direct 11.9% engaged at 37 s.

Top pages by engaged sessions (`verify-first.json`, basis GA4 `engagedSessions`, W; serving module as the file names it):

| Page | Sessions | Engaged | Engaged rate | Avg engagement | GSC impr | GSC pos |
|---|---|---|---|---|---|---|
| `/muhurat/griha-pravesh` | 45 | 39 | **87%** | 95 s | 1,019 | 6.8 |
| `/` | 59 | 32 | 54% | **262 s** | 240 | 5.7 |
| `/learn/rahu-mahadasha-ketu-antardasha` | 53 | 29 | 55% | 134 s | 2,119 | 6.8 |
| `/learn/jupiter-in-10th-house-career` | 48 | 20 | 42% | 54 s | 3,041 | 6.7 |
| `/learn/10th-lord-in-6th-house-career` | 32 | 19 | 59% | 152 s | 745 | 7.0 |
| `/learn/7th-lord-placement-marriage-guide` | 53 | 18 | **34%** | **47 s** | 2,827 | 6.9 |
| `/learn/career-during-sade-sati` | 35 | 17 | 49% | 225 s | 1,443 | 5.5 |
| `/learn/gochar-2026-planetary-transits` | 42 | 14 | **33%** | **35 s** | 5,190 | 4.3 |
| `/learn/sade-sati` | 26 | 14 | 54% | 211 s | 2,058 | 11.8 |
| `/learn/debilitated-sun-career` | 21 | 12 | 57% | 82 s | 2,257 | 6.3 |

The three biggest impression pages (`gochar-2026`, `7th-lord`, `jupiter-in-10th`) hold readers 35–54 s at 33–42% engaged; #1638 tracks this and is open.

**Tool funnels visible in `ga4-events.json` (W):**

| Event | Count | Note |
|---|---|---|
| `page_view` | 1,782 | |
| `form_start` | 52 | |
| `tool_submitted` | 140 | all tools |
| `kundli_generated` | 54 | |
| `ask_answered` | 113 | |
| `matching_completed` | 7 | `since` 2026-11-18, partial history flag true, W holds it all |
| `numerology_completed` | 4 | same |
| `muhurat_searched` | 24 | same |
| `dosha_check_completed` | 4 | same |
| `cta_click` | 36 | 32 from `/learn/*`; 9 of those to /kundli, /matching or /dasha |
| `subscribe_completed` | **0** | measured zero over W |
| `share` | 7 | |

**Server-side kundli (`kundli-submissions.json`, collector window 2026-11-10 → 12-07, today partial):** 53 fresh generations over known days; `non_probe_dates` are 2026-11-24 → 12-06 (13 days) with `non_probe` summing to **32**; `semantics` states these are `form_kundli` events on a FRESH successful render, not a 303 count. Peak day **2026-12-04 with 11** (the others 0–4). **GA4 vs server ratio: not computable** — the GA4 events window (W = 2026-11-07 → 12-04) starts 17 days before `non_probe_dates` begins, so not every W day is in `non_probe_dates`. Not promised for any date. 2026-12-04's 11 fresh generations sit on a day with 36 GA4 sessions; GSC clicks 19; GA4 daily sessions on 12-04: 36. I cannot say who generated them.

## 6. Lever 3 — Errors

| Source | Window | Finding |
|---|---|---|
| `llm-usage.json` fallbacks | 2026-12-01 → 12-07 | **0** (`fallback_reasons` empty) |
| `llm-usage.json` HTTP 5xx | same | **0** total, `http_5xx_by_route` empty; 6 of 7 days recorded |
| `verify-production.yml` | last 60 runs, 2026-11-27 → 12-06 | 59 success, **1 failure** (2026-11-30 05:01Z): deploy-wait step failed, smoke sweep `0-bad-of-190`. Open **#341** describes this deploy-gate behaviour. Not a route error |
| LLM cache | same 7 days | 146 calls, 87 hits (**59%**), 323,617 input and 52,999 output tokens. Route table: `natal` 76 calls, 73% hit, 6,701 tokens/measured call; `ask` 29 calls, **0% hit**, 2,008 tokens/call; `rashifal` 28 calls, 92% hit, 4,380 tokens/call; `today` 5, `yearly` 4, `monthly` 3, `dasha_deep_dive` 1 |
| Daily tokens | same | `peak_day_tokens` 23,872 and `peak_day_measured_tokens` 137,884, both on 2026-12-04. The two fields use different bases and I cannot say from the file which the 200,000 TPD ceiling is measured against; the larger is 69% of that ceiling |

No route has errors or fallbacks in the window, so there is no new error issue to file. `ask` has no cache by design (a personal question), so its tokens are the free-tier driver at scale: 29 calls × ~2,008 tokens in 7 days is small.

## 7. Lever 4 — Search demand

**Coverage: query export is 15% of W impressions (partial); page export is 100%.** I never conclude about the whole band from queries.

| Theme (query, W; impressions / clicks / position) | Existing page | Reading |
|---|---|---|
| "jupiter in 10th house" 245 / 1 / 8.5; "guru in 10th house" 102 / 0 / 8.5; "jupiter 10th house" 53 / 0 / 9.5; "10th house jupiter" 35; "jupiter in pisces 10th house" 37 / 1 / 7.2 | `/learn/jupiter-in-10th-house-career/` (3,041 impr, pos 6.7) | one page holds the whole cluster at 8–10; the page already exists |
| "sun debilitated in which sign" 196 / 1 / 6.5; "sun is debilitated in which sign" 85 / 0 / 4.7; "sun debilitation degree" 67 / 0 / 6.4 | `/learn/debilitated-sun-career/` | exists; CTR 0.62% |
| "which mahadasha is best for career" 73 / 0 / 8.4 | #1072's answer on the vimshottari / career pages | window for #1072 not yet clean (2026-12-18) |
| "rahu mahadasha ketu antardasha" 204 / 7 / 6.0 and 3 variants (49, 36, 32) | `/learn/rahu-mahadasha-ketu-antardasha/` | the page's head query went 359 → 204 impressions (decay, section 1) |
| "sun mahadasha" 46 / 0 / 10.3 (position 8 → 10.3) | `/learn/sun-mahadasha/` | exists; page-level position 6.6 |
| "7th lord in 12th house love or arranged marriage" 37 / 0 / 5.5 | `/learn/7th-lord-placement-marriage-guide/` (also `love-vs-arranged-marriage-kundli` exists, 14 impr at 6.8) | **two pages answer this; I name both, I do not propose a new one** |
| "bhagya chart" 43 / 3 / 5.4 | `/` and brand | brand-style query, clicks 3 |

**Queries with no page: not determinable** (no query → page map; #1432 / #1437 open). **Pages that fell out:** `/matching` position 4.7 → 11.2 (#1076 open), the four pages in section 8.

## 8. Lever 5 — Content opportunities

Dates read from `festival_registry.py` (`upcoming(date(2026,12,8))`; source recorded in the registry's `SOURCE_NAME`, which I did not re-verify against an almanac this run).

| Date | Festival | Days from 2026-12-07 | Existing page | Demand visible |
|---|---|---|---|---|
| **2026-12-14** | Vivah Panchami | 7 | no `templates/learn/` file by that slug; `/festivals` hub only (pos 34.5, 234 impr) | **no matching query in the 15% export: a gap, not evidence of no demand** |
| **2026-12-20** | Gita Jayanti / Mokshada Ekadashi | 13 | none by slug | same |
| **2026-12-23** | Dattatreya Jayanti | 16 | none by slug | same |
| **2027-01-15** | Makar Sankranti and Pongal | 39 | `/learn/makar-sankranti-2027/` — **not indexed: `Discovered - currently not indexed`**, 0 impressions | none yet; page created 2026-12-01 (#1645) |
| 2027-02-11 | Vasant Panchami | 66 (just outside 8 weeks) | none by slug | |

**Annual pages whose year is ending or newly started:**

| Page | W | Index status |
|---|---|---|
| `/learn/gochar-2026-planetary-transits/` | 5,190 impr, pos 4.3, 29 clicks; year-bound, the #1 page by impressions; the 2026 page loses relevance after 2026-12-31 | indexed |
| `/learn/gochar-2027-planetary-transits/` | 0 impressions | **`Discovered - currently not indexed`** (#1606 pending its window 2026-12-30; #1071 main metric 2027-02-28) |
| `/learn/vivah-muhurat-2027/` | 3 impr (was 50 in P) at position 5 | **`Crawled - currently not indexed`**; changed 2026-12-05, last crawl 2026-10-01 |
| `/learn/griha-pravesh-muhurat-2026-2027/` | 0 (1 in P) | `Crawled - currently not indexed`; changed 2026-12-05, last crawl 2026-08-09 |
| `/learn/diwali-muhurat-2026/`, `/learn/karva-chauth-2026/` | 57 and 2 impr | the festival has passed; demand will not recur until the 2027 pages exist |

## 9. Lever 6 — Index status (`index-status.json`, capture 2026-12-07T02:37Z)

| | Count |
|---|---|
| URLs inspected | 215 of 215 (0 errors, 0 canonical mismatches, 0 blocked) |
| Indexed | 164 |
| **Not indexed** | **51** — Crawled - currently not indexed 27, Discovered - currently not indexed 16, URL is unknown to Google 8 |
| Not indexed by group | learn 28, panchang 18, other 4, rashifal 1 |
| Changed after Google's last crawl (`stale`) | **153** (learn 60, panchang 56, other 37). The file's own note says commit staleness understates `/rashifal*` and `/panchang*` |

Ranked by value (`request_indexing`, 10 URLs; the ask-first-for-2027 rule is the file's own):

| URL | Impr P → W | Reason |
|---|---|---|
| `/learn/7th-lord-placement-marriage-guide/` | 1,071 → 2,827 | changed 2026-12-01 after Google's last crawl 2026-11-23; indexed |
| `/learn/planets-in-7th-house-marriage/` | 642 → 2,181 | changed 2026-12-01, last crawl 2026-11-25 |
| `/learn/pushya-nakshatra/` | 176 → 0 | Crawled-not-indexed, lost its impressions |
| `/learn/jupiter-remedies/` | 58 → 0 | same |
| `/learn/santan-prapti-children-in-kundli/` | 33 → 0 | same |
| `/learn/chandra-moon-in-vedic-astrology/` | 30 → 0 | same |
| `/learn/vivah-muhurat-2027/` | 50 → 3 | see section 8 |
| `/learn/griha-pravesh-muhurat-2026-2027/` | 1 → 0 | see section 8 |
| `/learn/gochar-2027-planetary-transits/`, `/learn/makar-sankranti-2027/` | 0 → 0 | Discovered-not-indexed, never crawled |

Highest-value stale pages by W impressions: `sade-sati` 2,058 (changed 2026-11-26, last crawl 2026-11-20), `career-during-sade-sati` 1,443, `/muhurat/griha-pravesh` 1,019 (changed 2026-12-05, **last crawl 2026-11-08**), `saturn-in-10th-house-career` 941 (last crawl 2026-11-04), `mangal-mars` 708, `sun-mahadasha` 684. `/muhurat` is `Discovered - currently not indexed` and `/dasha` is `URL is unknown to Google` (#1714 open). `/matching` is indexed (last crawl 2026-11-22), so its position fall is **not** an index loss.

## 10. Lever 7 — Measurement gaps

Compared with the two most recent reports I read this run (`measurements/2026-12-04.md` and `measurements/2026-12-06.md`). I did not read a third report, so the three-in-a-row filing test is applied to those two plus this run.

| Gap | In the last reports? | Open issue | Action |
|---|---|---|---|
| The ten highest-impression **queries** cannot be named (15% query coverage); no query → page map | yes, 12-04 and 12-06, and this run | **#1432 / #1437** open | covered; no new issue |
| No per-day page export: the 11-28/29/30 position drop and the 11-23 click spike have no cause | yes, 12-04 and 12-06, and this run | **#953** open | covered |
| No landing × event export, so #518's click metric and the learn-article funnel cannot be measured | yes (#518 note, 12-04) and this run | **#1534** open | covered |
| Direct channel cannot be split into real and automated (313 sessions, 11.9% engaged) | yes | **#1364** open | covered |
| GA4 vs server-side kundli ratio, W never fits `non_probe_dates` | yes, 11-26 and this run | #1068 note (gap was filed as #1272 on 2026-11-20, per that note; its state not checked) | no promise of a date, per the definition |
| GA4 daily vs `ga4.json` sessions off by 5 | yes, 4-session gap in the 12-06 report | none | 5 of 945 (0.5%); **not filed** |
| `login` and `subscribe_completed` do not appear in W | new this run | #1229 pending | noted, no issue yet; #1229's own window closes 2026-12-19 |

**No new issue filed: every gap that repeats already has an open issue, and no finding this run needs new action beyond what is open.**

## 11. What I could not determine, and the one measurement that settles each

| Not determined | Measurement that settles it |
|---|---|
| Whether the band's ten highest-impression queries moved to the top 5 | a query × page export with coverage (#1432 / #1437) |
| Why `/learn/sade-sati/` fell to 11.8 and `/matching` to 11.2 | a per-day page export (#953) to date the onset |
| Why `rahu-mahadasha-ketu-antardasha` lost 37.6% of impressions at flat position | the same, plus its query-level series |
| #518's primary metric (sessions reaching a tool from a learn landing) | a landing × event export (#1534) |
| What share of Direct is real | a source / bot-split export (#1364) |
| Whether growth is structural or seasonal | a year-earlier window; none exists yet |
| Cause of the 11-23 click spike (36 clicks) | #953 |
| Whether any unindexed 2027 page is blocked or just not crawled | `request_indexing` action on the two Discovered pages, then a re-capture after Google's crawl |
