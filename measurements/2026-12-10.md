# Analyst report — 2026-12-10

**Window W** = 2026-11-10 → 2026-12-07 (28 days, last 3 excluded; GA4 lags 24–48 h, GSC 2–3 days). **Previous window P** = 2026-10-13 → 2026-11-09.
Every number below was read this run from the `/tmp` exports, `gh`, `git` and `festival_registry.py`. "Not determined" means the files do not say; it does not mean zero. GSC dates are Pacific time.

Coverage read before any number:

| export | dimension | coverage | truncated |
|---|---|---|---|
| `gsc-band.json` / `gsc-all.json` | page | **100%** of 39,590 impressions (band prints 84 pages = 27,974 impressions, 71%) | no |
| `gsc-trend-page.json` | page, W vs P | 100% of W; P is the sum of 143 page rows (P total not separately stated) | no |
| `gsc-trend-query.json`, `gsc-query-page.json` | query | **15%** (Google withholds the rest; cannot be recovered) | no |
| `ga4.json` | landing × channel | 100% of 1,035 sessions; 125 landings (110 after folding query strings and slashes) | no |
| `ga4-trend.json`, `ga4-cohorts.json` | totals/channel; cohorts | 100% / 101% | no |
| `ga4-page-locations.json`, `ga4-journeys.json` | events | 100% of 5,467 events; 80 landing × event rows | no |

## 0. Headline

| | finding |
|---|---|
| Growth is real and it is organic search | GSC clicks **539 vs 285 (+89%)**, impressions 39,590 vs 23,042 page-row sum (**+72%**, P not separately totalled); GA4 Organic Search sessions **673 vs 361 (+86%)**, engaged **373 vs 199 (+87%)** |
| Not all of "+60% sessions" is people | Direct added 87 sessions and **lost 37 engaged ones** (38 vs 75). **115 of 356 Direct sessions** sit in two cohorts of ≥ 20 sessions at 0% engagement (Chrome desktop Singapore 90, Android WebView China 25) |
| Site-wide engagement rate fell | 39.8% of sessions engaged (412 / 1,035) vs 43.7% (282 / 646), driven by Direct |
| Returning share fell | 9.3% vs 14.6% of active user-days, −5.3 pp, both windows `status: ok` with 88 returning user-days each |
| A real decay, now dated | `/learn/rahu-mahadasha-ketu-antardasha/` fell from **152 to 58 impressions a day from 2026-11-15** and has not recovered; filed as **#1791** (three earlier reports said "cause not determined") |
| The objective is still not measurable as worded | "ten highest-impression queries": the query export sees 15% of impressions. The page view (100%) is the proxy |
| Misses and open verdicts | no new MISS scoreable today; see §3. One verdict blocker moved (#1070), one pending note added (#1065) |

## 1. The 6–20 band against OBJECTIVE.md

OBJECTIVE.md: *"Move the 6–20 position band into the top 5 on the ten highest-impression queries."* Source `gsc-band.json`, GSC `dimension: page`, W. In page mode `position` is the page's average across its queries, not any one query's.

| # | page | impr (W) | clicks | CTR | pos (avg) | band opportunity |
|---|---|---|---|---|---|---|
| 1 | /learn/7th-lord-placement-marriage-guide/ | 3,441 | 47 | 1.37% | 6.9 | 159.5 |
| 2 | /learn/jupiter-in-10th-house-career/ | 3,295 | 41 | 1.24% | 6.8 | 156.7 |
| 3 | /learn/planets-in-7th-house-marriage/ | 2,266 | 20 | 0.88% | 6.6 | 116.0 |
| 4 | /learn/debilitated-sun-career/ | 2,205 | 17 | 0.77% | 6.3 | 115.3 |
| 5 | /learn/sade-sati/ | 2,189 | 18 | 0.82% | 11.7 | 113.3 |
| 6 | /learn/rahu-mahadasha-ketu-antardasha/ | 1,887 | 37 | 1.96% | 7.0 | 76.2 |
| 7 | /learn/panch-mahapurush-yoga/ | 1,214 | 15 | 1.24% | 8.0 | 57.8 |
| 8 | /learn/saturn-in-10th-house-career/ | 1,030 | 20 | 1.94% | 6.8 | 41.8 |
| 9 | /learn/rahu-in-vedic-astrology/ | 674 | 1 | 0.15% | 8.4 | 39.4 |
| 10 | /learn/mangal-mars-in-vedic-astrology/ | 731 | 5 | 0.68% | 7.9 | 38.9 |

The ten carry **18,932 impressions and 221 clicks** (47.8% of the property's impressions). The whole band: 84 pages, 27,974 impressions, 386 clicks, **1.38% CTR**.

**Largest page, outside the band:** `/learn/gochar-2026-planetary-transits/` 5,738 impressions, 28 clicks, 0.49% CTR, position **4.2** (P: 1,036 / 15 / 6.2). Already in the top 5, so the objective does not rank it. Its CTR is the lowest of any page above 1,000 impressions. Top-5 pages with ≥ 300 impressions in W: gochar-2026 (4.2), career-during-sade-sati (5.4, 1,558 impr, 2.37%), marriage-mahadasha-timing (5.3, 858, 0.70%), chronic-health-issues-kundli (4.7, 695, 3.17%). Four pages against 84 in the band.

### Ten largest *visible* queries (not the ten largest: `gsc-query-page.json`, W, 15% of impressions)

| query | impr | clicks | pos | serving page |
|---|---|---|---|---|
| jupiter in 10th house | 265 | 1 | 8.4 | /learn/jupiter-in-10th-house-career/ |
| sun debilitated in which sign | 187 | 1 | 6.5 | /learn/debilitated-sun-career/ |
| rahu mahadasha ketu antardasha | 165 | 5 | 6.3 | /learn/rahu-mahadasha-ketu-antardasha/ |
| yes | 95 on gochar-2026 (142 across its pages, trend file) | 0 | 3.7 | gochar-2026 — not an astrology query |
| guru in 10th house | 112 | 0 | 8.5 | jupiter-in-10th-house-career |
| sun is debilitated in which sign | 79 | 0 | 4.6 | debilitated-sun-career |
| which mahadasha is best for career | 70 | 0 | 8.3 | rahu-mahadasha-career-problems |
| jupiter 10th house | 61 | 0 | 9.4 | jupiter-in-10th-house-career |
| sun debilitation degree | 52 | 0 | 6.4 | debilitated-sun-career |
| sun mahadasha | 51 | 0 | 10.7 | sun-mahadasha |

Three pages serve six of the ten (jupiter-in-10th, debilitated-sun, rahu-mahadasha-ketu). Of the ten only "sun is debilitated in which sign" (4.6) sits at position ≤ 5 besides "yes". The objective cannot be scored per query: 85% of impressions are behind hidden queries.

## 2. CTR outliers and decay

Benchmark: the band's own weighted CTR **1.38%** (386 / 27,974, W), not a published table. Rule: position ≤ 8.1, ≥ 300 impressions. Click gap = impressions × 1.38% − clicks.

| page | impr | clicks | CTR | pos | click gap |
|---|---|---|---|---|---|
| /learn/debilitated-sun-career/ | 2,205 | 17 | 0.77% | 6.3 | **13.4** |
| /learn/planets-in-7th-house-marriage/ | 2,266 | 20 | 0.88% | 6.6 | **11.3** |
| /learn/mangal-mars-in-vedic-astrology/ | 731 | 5 | 0.68% | 7.9 | 5.1 |
| /learn/shukra-venus-in-vedic-astrology/ | 487 | 2 | 0.41% | 6.3 | 4.7 |
| /learn/jupiter-in-10th-house-career/ | 3,295 | 41 | 1.24% | 6.8 | 4.5 |
| /learn/guru-jupiter-in-vedic-astrology/ | 314 | 0 | 0.00% | 7.3 | 4.3 |
| gochar-2026 (outside the band, same benchmark) | 5,738 | 28 | 0.49% | 4.2 | ~51 (understated: a position-4 page should beat the band) |

Over-performers: `/muhurat/griha-pravesh` 3.37% (36 clicks, 1,069 impr, gap −21), `/learn/10th-lord-in-6th-house-career/` 3.49% (−16), `/numerology` 3.58%. `/learn/rahu-in-vedic-astrology/` is the worst large page (674 impr, 1 click, 0.15% at position 8.4).

gochar-2026 title/meta: **#1600 shipped the Moon-sign title on 2026-11-29**, so W contains the deploy and is not a score (§3). `planets-in-7th-house-marriage` and `7th-lord-placement-marriage-guide` got new leads on 2026-12-01 (#1643, #1634): W is mostly pre-recrawl for both (§6, lever 6).

### Decay (page, W vs P, `gsc-trend-page.json` plus `gsc-page-daily.json`)

| page | impr P → W | clicks | position P → W | what the daily series shows |
|---|---|---|---|---|
| **/learn/rahu-mahadasha-ketu-antardasha/** | 3,606 → 1,887 (−47.7%) | 52 → 37 | 6.5 → 7.0 | **152 impr/day on 11-10..11-14, 16/day on 11-15..11-19, 58/day on 11-20..12-07**; three page edits merged 11-14, 11-15, 11-16 (#994, #1090, #1122). Head query impressions fell while its position improved (380 → 165 at 7.6 → 6.3, partial view). Cause between the three edits **not determined**; filed **#1791** |
| /learn/sade-sati/ | 1,942 → 2,189 | 12 → 18 | 6.6 → 11.7 | position on the daily series: 5.6–7.3 through 11-20, 8.1–9.0 on 11-21..11-25, then **15.0, 24.5, 25.8, 31.4 on 11-27..11-30** (186 impressions on 11-30), back to 7.5–10.3 from 12-02. So the W average is a four-day excursion on top of a lasting step from about 6.5 to about 8–10. Open: #1748 |
| /learn/vimshottari-dasha-explained/ | 278 → 453 | 2 → 3 | 7.0 → 11.1 | impressions rose, average position fell: broad queries entering (partial view); small numbers |
| /learn/debilitated-sun-career/ | 2,455 → 2,205 | 14 → 17 | 6.7 → 6.3 | flat; clicks up |

Pages gone from search in W (from `gsc-trend-page.json`): pushya-nakshatra 165 → 0, rohini-nakshatra 55 → 0, jupiter-remedies 50 → 0, santan-prapti 26 → 0, ashwini-nakshatra 88 → 13, diwali-muhurat-2026 74 → 4 (expected, past), vivah-muhurat-2027 46 → 2. Index status for these is in §6, lever 6.

**Site-level position was 8.8, 8.3, 9.4 on 11-28, 11-29, 11-30 against 6.0–7.6 on the other days.** That is `/learn/sade-sati/` (above), not a site problem.

## 3. Post-ship scoring

Today is 2026-12-10, so a window is clean only if the deploy was on or before 2026-11-09 (start = today − 31 days). **None of the 49 closed issues with a `thesis:`, a `metric:` and a GSC/GA4 measure (closed since 2026-10-26) was deployed on or before 2026-11-09.** The one clean-window item, #528 (PR #801, merged 2026-11-09), is outside that list, and an earlier run today already scored it (comment on #528 at 2026-12-10T04:39Z: metric met, thesis not met). I re-read its inputs this run: `ga4.json` has no landing row with a visitor-typed `q=` (the three `/ask` rows are `/ask?c=general` 7 sessions, `/ask?c=career` 2, `/ask` 1), while `ga4-page-locations.json` still carries `q=` on **130 events** on `/ask`. Not re-posted.

### What I did on issues this run

| issue | action |
|---|---|
| **#1065** | no analyst note existed. Posted **one**: pending, scoreable from **2026-12-20** (first live capture PR #1264 merged 2026-11-19). Interim, not a score: 0 of the 6 non-rashifal URLs among its 14 show impressions in W (no page row in `gsc-all.json`); the other 8 are rashifal pages I could not match to named signs |
| **#1070** | verdict still pending (2026-12-25), but the **blocker changed**: `ga4-journeys.json` now exists, and `splits.tool` reads `unregistered` (GA4 HTTP 400 on `customEvent:tool`), so no per-tool completion ratio can be formed. Posted once; names the owner step (register `tool`, `event_type`, `mode` in GA4 Custom definitions) |
| **#1791** (new) | the Rahu–Ketu page decay above |
| timers | **28 lines** written to `/tmp/analyst-timers.txt`, one per pending issue (idempotent per key) |

### Pending, with the date each becomes scoreable (notes already on the issues, not repeated)

| issue | thesis in short | deploy | scoreable from |
|---|---|---|---|
| #835 | debilitated-sun "which sign" queries, 0 → ≥ 6 clicks | 2026-11-13 | 2026-12-14 |
| #1066, #1093 | `city=` / `email=` out of GA4 `page_location` | 2026-11-15 | 2026-12-16 |
| #1073, #1074, #1075 | jupiter-in-10th, dated panchang titles, rahu-ketu effects intents | 2026-11-16 | 2026-12-17 |
| #1068, #1071, #1072 | kundli_generated per POST; gochar-2027 guard; "which mahadasha is best for career" | 2026-11-17 | 2026-12-18 |
| #1226, #1229 | `tool_submitted` ≥ 6 of 9 tools; login/language/share events | 2026-11-18 | 2026-12-19 |
| #1065 (new note) | index recrawl suggestions recover impressions | 2026-11-19 | 2026-12-20 |
| #1322, #1325, #1336 | muhurat finder and landing | 2026-11-21 | 2026-12-22 |
| #1411, #1416 / #1430 | `tool_error` events / empty-7th section | 2026-11-23 / 11-24 | 2026-12-24 / 12-25 |
| #1070 | funnel instrumentation | 2026-11-24 | 2026-12-25 |
| #1017 | muhurat finder, all slices | 2026-11-21 | 2026-12-26 |
| #1600, #1606 | gochar-2026 CTR; gochar-2027 indexed | 2026-11-29 | 2026-12-30 |
| #1634, #1637 | plain-word titles | 2026-12-01 | 2027-01-01 |
| #1771 | `/ask` question out of `page_location` | 2026-12-09 | 2027-01-09 |
| #1639, #1690 / #1571, #1071 main metric | calendar-bound windows | 2026-12-01 / 12-04 / 11-28 | 2027-01-31 / 2027-02-28 |

### Direction only on the mixed window (W holds the deploy; these are **not scores**)

| issue | W reading | bar in the issue |
|---|---|---|
| #1017 / #1325 `/muhurat/griha-pravesh` | position 6.8, CTR 3.37%, 1,069 impr; organic bounce 20.5% (44 sessions) | position ≤ 5.0 with CTR ≥ 5.9% on ≥ 200 impr; bounce ≤ 20% (baseline 8.7%). **Watch:** position is 1.8 off the bar and bounce is on it. The issue's CTR baseline was 5.91% on 237 impressions; W is 3.37% on 1,069, lower on 4.5× the impressions, so the ≥ 5.9% bar looks far off at position 6.8. Scoreable 12-22 / 12-26 |
| #1075 rahu-ketu | page CTR 1.96% (guard ≥ 1.4%), head query 6.3 (guard ≤ 7.6) | **but the page's volume halved in the same days (#1791)**; read the 12-17 score with that open |
| #1073 jupiter-in-10th | page position 6.8, CTR 1.24% (guards ≤ 7.4, ≥ 0.92%) | guards currently hold; "jupiter in 10th house" 265 impr at 8.4 |

### Presence tests I can read now

| issue | metric | W reading | read |
|---|---|---|---|
| #1229 | `login`, `language_switched`, `share` each non-zero | `share` 10, `language_switched` 3, **`login` absent from the 22 event names (0)** | partial: 2 of 3. `login` 0 over the 20 post-deploy days in W is not yet a miss (final window ends 2026-12-16 for 28 days, scored 12-19), but nothing says the sign-in path was exercised. `user_identified` is 293 and is a different event |
| #1226 | `tool_submitted` for ≥ 6 of 9 tools | 172 events in total; per-tool split **unavailable** (`tool` unregistered) | cannot be scored as written, same blocker as #1070 |
| #1217 (already MET 2026-12-01) | the four completion events non-zero | matching 7, numerology 5, muhurat 36, dosha 5 (W, all began 2026-11-18, so lower bounds) | still holds |

### Misses, plainly

- **#528: the thesis was not met.** The metric passed on landing rows while 130 events in W still carried the visitor's question; the instrument read the wrong place. Source: `ga4-page-locations.json`, W. (Scored by the earlier run today; re-verified here.)
- **Not re-scored here, on record in `measurements/2026-12-10.md` and the issue threads:** #518 (MISS on pages/session), #426 (position guard breached), #685 / #508 (no pass). I did not re-read their sources this run, so no numbers repeated. The one I can still read: `/learn/*` landings pages/session this run is **1.54 all channels (752 sessions) and 1.80 organic (494)**, against an `#518` target of ≥ 2.0 stated in earlier reports. That is the same direction as the earlier MISS; the window differs.
- **A ship that may have moved the wrong way:** the Rahu–Ketu page (#1791). Three accuracy edits merged 11-14 → 11-16 and the page's daily impressions fell 62% from 11-15. Accuracy edits are correct and stay; what the fall teaches is that removing text which matched queries has a cost nobody measured. Not attributable to one edit.

## 4. Confounds

| confound | read this run |
|---|---|
| Concurrent ships | `git log origin/main --since=2026-11-10`: **363 commits excluding measurement and QA-follow-up subjects**. Content/SEO-relevant ones in W include: gochar-2026 title (11-29), plain-word titles on three pages (12-01), Makar Sankranti page (12-01), four-page internal links (12-04), in-body /muhurat and /dasha links (12-05), four more festival pages (12-08 → 12-10), muhurat finder and landing slices (11-21 → 11-28), many copy-claim removals. No single page movement can be credited from a 28-day window |
| Seasonality | `festival_registry.py` places no festival inside W that the band pages are about. gochar-2026 is year-bound and alone is **+4,702 of the +16,649 page-row impression gain (28.2%)**; the five largest gainers (gochar-2026, 7th-lord, jupiter-in-10th, planets-in-7th, griha-pravesh) are **65.5%**. No year-earlier window exists (site is under a year old), so the seasonal share of the remainder is **not determined** |
| Was the page reachable | `llm-usage.json` (2026-12-04 → 12-10; 6 of 7 days recorded): 0 HTTP 5xx, 0 LLM fallbacks. `verify-production` since 12-03: **28 success, 2 failure** (12-08 20:24Z and 12-10 02:54Z, both `workflow_dispatch`); the 12-10 log shows `DEPLOY_GATE: timeout` and the next run, about 30 s later (head `c940d072`), succeeded, so I read them as the deploy gate waiting on a superseded SHA. I did not probe individual pages |
| Automated traffic | 115 of 356 Direct sessions flagged (§6 lever 1) |
| Sample size | 1,035 sessions in 28 days; per-page engagement rests on 15–60 sessions. Direction only |

## 5. Funnel and journeys

`ga4-events.json`, W (22 event names, 5,467 events): `tool_submitted` 172, `ask_answered` 109, `kundli_generated` 55, `muhurat_searched` 36, `form_start` 33, `cta_click` 31, `share` 10, `matching_completed` 7, `dosha_check_completed` 5, `numerology_completed` 5, `language_switched` 3, `tool_error` 1, **`subscribe_completed` 0**. `muhurat_searched`, `matching_completed`, `numerology_completed` and `dosha_check_completed` began 2026-11-18, so their counts are lower bounds for W; `cta_click` exists since 2026-11-03 and covers all of W. `kundli_generated` and `ask_answered` fired on re-renders until PR #1157 (2026-11-17), so W's 55 and 109 mix both regimes.

**Kundli ratio (`kundli-submissions.json` vs GA4): not computable.** The GA4 window starts 2026-11-10; the collector's `window.from` is 2026-11-13 and `non_probe_dates` begins 2026-11-24 (16 days, to 12-09), so no GA4 window of the default shape can fit. For reference only, server-side `non_probe` over those 16 days is 40 and `fresh_generations` over its 28 days (two unknown) is 58; neither is comparable with GA4's 55 over a different window. One day stands out: **2026-12-04 had 11 fresh generations** (other days 0–4), the same day as the LLM peak (§6, lever 3).

`/learn` landings, W: **752 sessions of 1,035**. Sessions with each event on a `/learn` landing (`ga4-journeys.json`; sets overlap, never add): `cta_click` 23, `kundli_generated` 22, `tool_submitted` 20, `ask_answered` 14. So about **3.1% of `/learn` sessions clicked a call to action** and about 2.9% generated a kundli. Across all landings: sessions with `tool_submitted` 69, `kundli_generated` 40, `ask_answered` 41, `muhurat_searched` 20, `cta_click` 24.

Best-converting landings (sessions, W): `/` 59 sessions with tool_submitted 18, kundli_generated 12, ask_answered 22; `/muhurat/griha-pravesh` 46 sessions with `muhurat_searched` in 17 (**37%**).

Top `cta_click` paths (31 events): `name-numerology-explained` → `/numerology` 5; `career-during-sade-sati` → `/` 4; `sade-sati` → `/kundli` 2 and → `/sade-sati-check` 2.

### Short-stay landings, classed from their events

| landing | sessions (all channels) | engaged | avg engagement per session | events seen in `ga4-journeys.json` | class |
|---|---|---|---|---|---|
| /learn/gochar-2026-planetary-transits | 46 | 16 (35%) | 33 s | **none** | reference reader (top page by impressions; Direct 14 of 46 with 1 engaged) — covered by #1638 |
| /learn/planets-in-7th-house-marriage | 29 | 7 (24%) | **12 s** | **none** | **cannot class**: organic 18 sessions, 7 engaged, 332 s total; Direct 9 with 0 engaged. 2,266 impressions and no tool or CTA event in 28 days. Not covered by #1638 |
| /learn/sun-mahadasha | 17 | 6 (35%) | 14 s | none | cannot class (organic 16 sessions, 239 s total) |
| /learn/marriage-mahadasha-timing | 15 | 5 (33%) | 18 s | none | cannot class |
| /learn/jupiter-in-10th-house-career | 48 | 22 (46%) | 59 s | not listed | organic 41 sessions, 21 engaged; Direct 6 with 1 engaged — covered by #1638 |
| /learn/chronic-health-issues-kundli | 33 | 13 | 106 s | tool_submitted 2, ask 2, cta 2, kundli 2 | works as an entry |

"Broken" is not proven for any page: I did not render them, and no event does not mean the call to action failed to appear. **Planets-in-7th, sun-mahadasha and marriage-mahadasha-timing sit at 12–18 seconds per session with no downstream event and are outside #1638's three pages.** The one measurement that would settle broken vs bad-intent: a rendered check of the first screen at 375 px for the call-to-action block on those three, plus GA4 scroll depth per page (the `scroll` event is 216 in total and is not exported per landing).

## 6. The owner's levers

### Lever 1 — Growth against the previous window

`ga4-trend.json`, `gsc-daily.json`, `ga4-daily.json` (W vs P).

| metric | W | P | change |
|---|---|---|---|
| GA4 sessions | 1,035 | 646 | **+60.2%** |
| GA4 active users | 868 | 522 | +66.3% |
| GA4 new users | 865 | 512 | +68.9% |
| GA4 engaged sessions | 412 | 282 | +46.1% |
| Organic Search sessions / engaged | 673 / 373 | 361 / 199 | **+86.4% / +87.4%** |
| Direct sessions / engaged | 356 / 38 | 269 / 75 | +32.3% / **−49.3%** |
| AI Assistant sessions | 6 | 10 | −40% (small) |
| GSC impressions (property total W; P = sum of page rows) | 39,590 | 23,042 | +72% |
| GSC clicks | 539 | 285 | **+89.1%** |
| GSC CTR | 1.36% | 1.24% | +0.12 pp |
| GSC impression-weighted average position (my calculation from page rows) | 7.03 | 7.01 | flat |
| First 14 vs last 14 days of W: GSC impressions / clicks | 15,897 / 237 → 23,693 / 302 | | +49% / +27% |
| First 14 vs last 14 days of W: GA4 sessions (daily series) | 437 → 601 | | +38% |

- **Growth is page-concentrated, informational and organic.** Group view (page-row sums, W vs P): `/learn/*` impressions 36,581 vs 21,563 and clicks 451 vs 245; `/muhurat*` 1,290 vs 348 and 50 vs 16; `/numerology*` 307 vs 95; `/panchang*` 411 vs 95; `/festivals*` fell 222 vs 288. The growth is the 6–20 band's own pages rising, which is what the quarter's lever predicted; it is not yet in the top 5 on any of the band's ten.
- **Seasonal vs structural: not determined** (no year-earlier window). Fact: 28.2% of the page-row gain is one year-bound page.
- **Returning users:** `ga4-trend.json` — W 88 returning user-days of 951 active user-days = **9.3%**; P 88 of 601 = **14.6%**; **−5.3 pp**, both `status: ok` with ≥ 50 user-days, so the fall is reportable. `ga4-daily.json` gives 9.6% on its own definition (88 user-days, status ok). User-days, not people. New visitors are arriving faster than people come back; that is not evidence that retention fell in absolute terms (returning user-days are equal at 88).
- **`admin_sessions`: 0 on all 28 days** (status ok). No internal-traffic leak since #735.
- **Discover:** 0 clicks and 0 impressions on all 28 days (`gsc-discover.json`, `top_pages` empty). No rise in W is Discover.
- **Daily GA4 series sums to 1,038 sessions vs 1,035 in `ga4.json` / `ga4-trend.json`** (+3, 0.3%); cause not determined; not filed (a 0.3% reconciliation difference).

**Anomaly days.** `ga4-anomalies.json`: `spikes` is empty; `watch` lists six days (median 32 active users, bar 42). Discover is 0 on all of them.

| date | active users | source breakdown | GSC clicks that day | read |
|---|---|---|---|---|
| 2026-11-15 | 51 | google/organic → rahu-mahadasha-ketu-antardasha (6 sessions, 30% engaged, 53 s) | 14 | real readers; GSC clicks do not explain the rise, **not Discover; cause not determined** (GA4 organic also counts other search engines) |
| 2026-11-28 | 48 | direct → /matching; **20 of 41 sessions zero-engagement, 17 Chrome desktop Singapore** | 16 | **~49% automated-looking**, not growth |
| 2026-12-02 | 43 | google/organic → 7th-lord (4 sessions); **16 of 41 zero-engagement** (Singapore 6, China 3, Safari mobile India 4) | 29 | ~39% automated-looking |
| 2026-12-05 | **62** (highest of W) | google/organic → jupiter-in-10th, plus a Direct cluster at 0% engagement; **15 of 45 zero-engagement** (Singapore 8, Indonesia 3, Vietnam 2) | 29 | mixed, ~33% automated-looking, the rest real readers |
| 2026-12-06 | 52 | google/organic → saturn-in-10th (37% engaged, 94 s) | 27 | real readers |
| 2026-12-07 | 42 | google/organic → 7th-lord (23% engaged, 67 s) | 21 | real readers, low engagement |

- **Automated share of Direct** (`ga4-cohorts.json`, W, 101% coverage): **115 of 356 Direct sessions (32%)** are in 2 cohorts of ≥ 20 sessions at 0% engagement (Chrome desktop Singapore 90, Android WebView China 25). A further 168 Direct sessions sit in cohorts under 20 and are not judged; Chrome desktop United States Direct is 48 sessions with 2 engaged. Direct engaged rate 10.7% (38 / 356). **Organic Search: 0 flagged cohorts.** The flag is a lower bound and not proof of automation. Direct net of the 115 flagged is 241 sessions, but the P Direct figure (269) is unfiltered, so no like-for-like Direct delta can be stated.

### Lever 2 — Where time is spent

`verify-first.json` (GA4 engaged sessions) and `ga4.json` (folded), W.

| page | sessions | engaged | rate | avg engaged time per session | GSC impr | pos |
|---|---|---|---|---|---|---|
| /muhurat/griha-pravesh | 46 | 36 | **78%** | 87 s | 1,069 | 6.8 |
| / | 59 | 32 | 54% | 226 s | 258 | 5.9 |
| /learn/rahu-mahadasha-ketu-antardasha | 50 | 26 | 52% | 123 s | 1,888 | 7.0 |
| /learn/7th-lord-placement-marriage-guide | 60 | 24 | 40% | 70 s | 3,441 | 6.9 |
| /learn/jupiter-in-10th-house-career | 48 | 22 | 46% | 59 s | 3,295 | 6.8 |
| /learn/career-during-sade-sati | 38 | 20 | 53% | **244 s** | 1,558 | 5.4 |
| /learn/10th-lord-in-6th-house-career | 33 | 20 | 61% | 119 s | 774 | 7.0 |
| /learn/gochar-2026-planetary-transits | 46 | 16 | **35%** | **33 s** | 5,738 | 4.2 |
| /learn/debilitated-sun-career | 23 | 14 | 61% | 121 s | 2,205 | 6.3 |
| /learn/sade-sati | 28 | 13 | 46% | 179 s | 2,189 | 11.7 |

Site-wide W: 412 engaged of 1,035 (39.8%), 103,749 engagement seconds. Tool landings: `/kundli` 20 sessions (8 engaged, 173 s), `/numerology` 19 (8, 137 s), `/matching` 15 (**3 engaged, 80% bounce**), `/panchang` 13. `/muhurat/griha-pravesh` is the best-engaged page and the one with a working completion event. `/matching` is the weakest tool landing.

### Lever 3 — Errors

| route / check | read (window) | tracked |
|---|---|---|
| HTTP 5xx by route (`llm-usage.json`, 2026-12-04 → 12-10, 6 of 7 days recorded) | **0** | – |
| LLM fallbacks (same window) | **0** | – |
| LLM cache | 141 calls, 79 hits (56%). `natal` 73 calls, 67% hits, 6,670 tokens per measured call; `ask` 31 calls, **0% hits**, 2,004 tokens per call; `rashifal` 28 of 28 hits; `yearly` 4 (2 hits) | – |
| Groq peak day | **2026-12-04, 137,884 measured tokens**, about 69% of the 200,000 TPD figure in CLAUDE.md. Same day as the 11 fresh kundli generations | #925 (open, titled "83%": its figure is from an earlier window) |
| `verify-production` since 12-03 | 28 success, 2 failure (deploy-gate timeouts, §4) | #341 per the earlier run; I did not re-read it |
| GA4 `tool_error` | 1 event in W | scored on #1411 / #1416 |
| `/ask` question leak | `q=` on 130 events (`/ask`), `city=` 16 events (`/panchang` 15, `/muhurat` 1); `email=` 0, `token=` 0 | #1771 pending (2027-01-09); #1066 / #1093 pending (2026-12-16). **W starts 5 days before #1066/#1093's deploy (11-15), so the zeros and the 16 are not scores**; `/ask?q=` is also seen by Clarity (#1774) |

### Search demand

Pages by default. Queries below are the 15% partial view and are labelled.

| theme | evidence (W) | existing page | note |
|---|---|---|---|
| Jupiter in the 10th | "jupiter in 10th house" 265 at 8.4; "guru in 10th house" 112 at 8.5; "jupiter 10th house" 61 at 9.4; "jupiter in pisces 10th house" 33 at 6.9 | /learn/jupiter-in-10th-house-career/ | one page serves four phrasings; no second page |
| Sun debilitation | "sun debilitated in which sign" 187 at 6.5; "sun is debilitated in which sign" 79 at 4.6; "sun debilitation degree" 52 at 6.4 | /learn/debilitated-sun-career/ | highest click gap in §2; #835 scoreable 12-14 |
| 7th-lord combinations | "7th lord" 0 → 43 at 6.8; "7th house lord saturn in 12th house spouse" 0 → 43 at 8.3; "7th lord in 12th house love or arranged marriage" 36 at 5.5 | /learn/7th-lord-placement-marriage-guide/ | new in W |
| Which mahadasha is best for career | 27 → 70 at 8.3 | /learn/rahu-mahadasha-career-problems/ (title says Rahu; the query is generic) | #1072 targeted vimshottari-dasha-explained, but the serving page is this one — scoring input for 12-18 |
| Sun mahadasha | "sun mahadasha" 3 → 51 at 10.7; page 744 impr, 15 clicks | /learn/sun-mahadasha/ | page average 6.7 |
| Sade Sati duration | "after how many years sade sati comes" 26.4, "sade sati comes after how many years" 21.0, "next sade sati" 59.4, "sade sati periods" 47.3 | /learn/sade-sati/ (avg 11.7) | page exists; #1748 open |
| Hindi rashifal | "rashifal" 31 at 49.7 on /hi/rashifal; the English /rashifal 9 at 9.2 | /hi/rashifal, /rashifal | position tail only |
| Vimshottari dasha | "vimshottari dasha" 21 at 44.8; page 7.0 → 11.1 | /learn/vimshottari-dasha-explained/ | page exists |

**Queries with no page:** none identified among the visible 15%; **not determined** for the 85% behind hidden queries. No page is proposed that would cannibalise a ranking page. Cannibalisation among astrology queries: none seen; only "yes" and "bhagya chart" resolve to more than one page.

### Content opportunities

Dates only from `festival_registry.py`, read this run; today is 2026-12-10.

| festival | date in registry | dated page in `templates/learn/` | days |
|---|---|---|---|
| Vivah Panchami | **2026-12-14** | **none** | 4 |
| Gita Jayanti (Mokshada Ekadashi) | **2026-12-20** | **none** | 10 |
| Dattatreya Jayanti (Margashirsha Purnima) | **2026-12-23** | **none** | 13 |
| Makar Sankranti | 2027-01-15 | `makar-sankranti-2027` (deployed 2026-12-01; **Discovered - currently not indexed**) | 36 |
| Pongal (Thai Pongal) | 2027-01-15 | `learn_article_for` returns none for this row; the Makar Sankranti & Pongal page covers it | 36 |

Four pages for later 2027 dates (Vasant Panchami, Maha Shivratri, Holi, Ugadi; their dates are beyond this table's eight-week window, so not read here) shipped 12-08 → 12-10, while the three December dates, which are 4, 10 and 13 days away, have no page. **Measured lead time:** the Makar Sankranti page was deployed 9 days ago and Google has still not crawled it, so a page for 12-14, 12-20 or 12-23 merged now will not be indexed in time. That is #1749's backlog order, not a finding for a new issue. `/festivals` held 222 impressions at position 33.2 (P 288, 32.1).

**Annual pages whose year is ending:** `gochar-2026-planetary-transits` is the top page by impressions (5,738) and loses relevance after 2026-12-31. Its successor `gochar-2027-planetary-transits` is **Discovered - currently not indexed** with `lastCrawlTime` null and 0 impressions; #1606 scores 2026-12-30. **Already past:** `diwali-muhurat-2026` 74 → 4, `karva-chauth-2026`.

### Lever 6 — Index status

`index-status.json`, generated 2026-12-10T09:35Z, 219 of 219 URLs inspected, 0 errors, quota 220 of 2,000 calls.

| coverage state | URLs |
|---|---|
| Submitted and indexed | 170 |
| Crawled - currently not indexed | 24 |
| Discovered - currently not indexed | 16 |
| URL is unknown to Google | 9 |

- **139 of 219 URLs changed after Google's last crawl** (`stale_in_index`). Of the ten highest-impression pages, four are stale: `7th-lord-placement-marriage-guide` (3,441 impr; crawled 2026-11-23, changed 12-01), `planets-in-7th-house-marriage` (2,266; crawled 11-25, changed 12-01), `sade-sati` (2,189; crawled 11-20, changed 11-26), `saturn-in-10th-house-career` (1,030; crawled 11-04, changed 11-27). For the first two, W cannot show the effect of the 12-01 lead edits.
- Not indexed with W or P impressions, ranked: `pushya-nakshatra` (165 in P → 0), `ashwini-nakshatra` (88 → 13), `rohini-nakshatra` (55 → 0), `jupiter-remedies` (50 → 0), `vivah-muhurat-2027` (46 → 2, changed 12-08, last crawled 2026-10-01), `dhana-yoga-wealth-combinations` (40 → 1). All "Crawled - currently not indexed".
- **Hubs `/muhurat`, `/dasha`, `/panchang` are Discovered - currently not indexed** with no crawl (open: #1714). `/learn/gochar-2027-planetary-transits/`, `holi-2027` and `maha-shivratri-2027` are unindexed or unknown (#1606, #1636, #1749).
- Of the 219 URLs, 103 carry zero impressions in W.

### Lever 6b — The five exports wired 2026-12-08

| export | present | what it showed |
|---|---|---|
| `gsc-query-page.json` (#1432) | yes | the serving page beside each top query (§1, search demand); 15% coverage |
| `gsc-page-daily.json` (#953) | yes | dated the Rahu–Ketu fall (§2, #1791) and the sade-sati excursion |
| `ga4-page-locations.json` (#1237) | yes | `q` 130, `city` 16, `email` 0, `token` 0 events; 8.3% of 5,467 events carry a query string; W starts before #1066/#1093's deploy so no zero is a score |
| `ga4-journeys.json` (#1534) | yes | §5; `tool`, `event_type`, `mode` splits **unregistered** (`row_count` 0) |
| `ga4-cohorts.json` (#1364) | yes | automated share of Direct (lever 1) |

All five exist this run, yet the issues that asked for them are still open: **#1448, #1437, #1534, #953, #1432, #1364, #1237**, and #1469 (`muhurat_searched` is now present: 36 events, 20 sessions in W). For `/prioritise` to close with this run's evidence; I may not.

### Lever 7 — Measurement gaps (against the last three reports, 12-07, 12-08, 12-10)

| gap | in all three? | status |
|---|---|---|
| Cause of the Rahu–Ketu impression fall | yes | **dated this run; #1791 filed** |
| The ten highest-impression queries cannot be named | yes | structural (85% hidden); not fileable |
| `ga4-daily.json` sessions vs `ga4.json` | yes (a gap of 3–5 sessions each time) | now +3 (0.3%); not filed, a rounding-scale difference |
| Seasonal share of growth | yes | needs a year-earlier window; not fileable |
| **Per-tool completion ratio (#1070, #1226)** | **no, first seen this run** (journeys export only just wired) | `tool`, `event_type`, `mode` not registered in GA4 Custom definitions. Documented on #1070, the owner step is named in its first comment; **if it is still the gap in the next two reports, file one issue** |
| Kundli server-side vs GA4 ratio | yes | structural for the default GA4 window (starts before the collector's `window.from`); commented on #1068 on 2026-11-26 |
| Scroll depth / first-screen CTA visibility per page | first time named | the settling measurement for the three short-stay pages in §5 |

## 7. What I could not determine

| item | the measurement that would settle it |
|---|---|
| Which of #994, #1090, #1122 (or none) cut the Rahu–Ketu page's impressions | Search Console by query × date for the page, 2026-11-01 → 12-07 (not in any export; #1791 step 1) |
| Whether any single band query reached the top 5 | unavailable: 85% of impressions hidden; a per-query-per-day export would need the Search Analytics API's anonymised limit lifted, which it cannot be |
| Seasonal vs structural growth | a year-earlier window; none exists |
| Per-tool completion ratios | register `tool`, `event_type`, `mode` as GA4 custom dimensions (owner step) |
| Whether `/learn/planets-in-7th-house-marriage` and two others are broken or bad-intent | rendered first-screen check at 375 px plus per-page scroll depth |
| `login` event: unused or broken | GA4 `login` event count after 2026-12-16, or a Google sign-in on the live site |
| Direct-channel growth net of automated sessions | the P-window cohort export (`ga4-cohorts.json` has W only) |
