# Analyst report — 2026-12-01

**W (current window) = 2026-11-01 → 2026-11-28** (28 days; last 3 days excluded — GSC lags 2–3 days, GA4 24–48 h).
**P (previous window) = 2026-10-04 → 2026-10-31** (28 days).
Every number below was read from the `/tmp` exports this run (plus `gh` for issues and runs). "Not determined" means the files do not say; it does not mean zero.

## 0. Coverage — read before any number

| export | dimension | coverage | truncated |
|---|---|---|---|
| `gsc-all.json`, `gsc-band.json`, `gsc-trend-page.json` | page | 100% of 34,116 property impressions (page rows sum to 34,216) | no |
| `gsc-band.json` | page, position 6–20 only | 101 rows printed = 24,311 impressions = **71%** of the fetch (`emitted_coverage_pct`) | no |
| `gsc-trend-query.json` | query | **14%** — Google withholds the rest; cannot name the ten highest-impression queries | no |
| `gsc-daily.json` | date | 100% (28 days) | no |
| `ga4.json` | landing × channel | 100% of 909 sessions (rows sum 908), 178 rows, 116 landings (106 after folding query strings and slashes) | no |
| `ga4-daily.json` | date | 28 of 28 days with traffic; daily sessions sum to 911 vs 909 in `ga4.json` (2-session gap, not reconciled) | – |
| `ga4-trend.json`, `ga4-events.json` | totals / channel / event | present; events 5,414, 21 names | no |
| `gsc-discover.json` | Discover | **0 clicks, 0 impressions every day of W** | – |
| `measure/index-status.json` | 214 sitemap URLs | 214 of 214 inspected, generated 2026-12-01T10:05Z | – |
| `measure/llm-usage.json` | app LLM calls | 7 days (2026-11-25 → 12-01); 5xx recorded on **5 of 7** days | – |
| `measure/kundli-submissions.json` | server-side kundli | window 2026-11-04 → 12-01, `today_partial` | – |

---

## 1. The 6–20 band against OBJECTIVE.md

Objective: *move the 6–20 band into the top 5 on the ten highest-impression queries.*

| measure (W, GSC page mode unless stated) | value |
|---|---|
| Pages with average position 6–20 | 101 pages, 24,311 impressions (71% of fetch) |
| Ten highest-impression **pages** (`gsc-all.json`) at position ≤ 5.0 | **1 of 10** — `gochar-2026` at 4.6; the other nine sit 5.4–7.4 |
| The objective itself (ten highest-impression **queries**) | **not determinable** — the query export sees 14% of impressions. Among the largest *visible* queries, only "yes" (133 impr, pos 3.7) is ≤ 5, and it is not an astrology query |

Page position is the page's **average across its queries**, not any one query's; the page proxy is the only readable form of the objective.

**Band list, top 15 by `band_opportunity` (W, page mode)**

| # | page | impressions | clicks | CTR | position | opportunity |
|---:|---|---:|---:|---:|---:|---:|
| 1 | /learn/debilitated-sun-career/ | 2,517 | 14 | **0.56%** | 6.3 | 137.0 |
| 2 | /learn/jupiter-in-10th-house-career/ | 2,587 | 33 | 1.28% | 6.9 | 122.2 |
| 3 | /learn/rahu-mahadasha-ketu-antardasha/ | 2,731 | 52 | 1.90% | 6.6 | 111.9 |
| 4 | /learn/7th-lord-placement-marriage-guide/ | 2,257 | 24 | 1.06% | 6.9 | 111.4 |
| 5 | /learn/planets-in-7th-house-marriage/ | 2,059 | 20 | 0.97% | 6.4 | 103.5 |
| 6 | /learn/sade-sati/ | 1,947 | 17 | **0.87%** | 8.3 | 99.8 |
| 7 | /learn/panch-mahapurush-yoga/ | 1,221 | 17 | 1.39% | 7.4 | 56.3 |
| 8 | /learn/mangal-mars-in-vedic-astrology/ | 671 | 3 | **0.45%** | 7.7 | 37.3 |
| 9 | /learn/saturn-in-10th-house-career/ | 722 | 11 | 1.52% | 7.3 | 32.3 |
| 10 | /learn/sun-in-10th-house-career/ | 595 | 8 | 1.34% | 6.2 | 27.7 |
| 11 | /learn/manglik-dosh/ | 499 | 4 | 0.80% | 7.2 | 25.9 |
| 12 | /learn/shukra-venus-in-vedic-astrology/ | 448 | 3 | 0.67% | 6.1 | 23.9 |
| 13 | /learn/sun-mahadasha/ | 642 | 15 | 2.34% | 6.3 | 23.5 |
| 14 | /learn/vimshottari-dasha-explained/ | 440 | 3 | 0.68% | 8.4 | 23.4 |
| 15 | /learn/rahu-in-vedic-astrology/ | 370 | 1 | **0.27%** | 8.0 | 21.2 |

**CTR outliers** (against the band's own aggregate; the band median CTR is ~0 because of zero-click rows, so I do not use it). Aggregate band CTR was not printed by the file this run; I compare against the pages that win in the same band: griha-pravesh 3.91% (845 impr, 6.3), 10th-lord-in-6th 3.88% (748, 7.3), numerology 4.27% (234, 6.4).

| page (W) | impressions | clicks | CTR | position | note |
|---|---:|---:|---:|---:|---|
| /learn/debilitated-sun-career/ | 2,517 | 14 | 0.56% | 6.3 | largest absolute gap in the band; #835 edit shipped 2026-11-13 |
| /learn/gochar-2026-planetary-transits/ | 4,129 | 30 | **0.73% at position 4.6** | 4.6 | top page and worse CTR than the band at a better position; the Moon-sign title fix (#1600 / PR #1602) shipped 2026-11-29, **after W** |
| /learn/sade-sati/ | 1,947 | 17 | 0.87% | 8.3 | #685 title edit shipped 2026-11-03 (inside W) |
| /learn/planets-in-7th-house-marriage/ | 2,059 | 20 | 0.97% | 6.4 | |
| /learn/mangal-mars-in-vedic-astrology/ | 671 | 3 | 0.45% | 7.7 | single-digit clicks: indicative only |
| /learn/rahu-in-vedic-astrology/ | 370 | 1 | 0.27% | 8.0 | single-digit clicks: indicative only |
| /learn/guru-jupiter-in-vedic-astrology/ | 268 | 0 | 0% | 7.4 | single-digit clicks: indicative only |

### Decay (GSC page trend, W vs P, pages with ≥100 impressions in both windows unless stated)

| page | impressions P → W | clicks P → W | position P → W | note |
|---|---|---|---|---|
| **/matching** | 340 → 114 | 2 → 2 | **4.3 → 11.2** | a tool page that fell out of the top 5. **Confounded**: #508 shortened its title on 2026-11-03, inside W. Onset undatable without the per-day page export (#953, #1076 open). Cause not determined |
| /learn/sade-sati/ | 1,754 → 1,947 | 11 → 17 | 6.4 → 8.3 | impressions up, position worse by 1.9; #685 title edit inside W |
| /learn/vimshottari-dasha-explained/ | 128 → 440 | 1 → 3 | 6.7 → 8.4 | more impressions at a worse average — likely newly matched broader queries; not determined |
| /festivals | 250 → 232 | 0 → 0 | 30.0 → 41.7 | zero clicks in both windows |
| /rashifal | 150 → 96 | 0 → 1 | 8.7 → 6.6 | impressions down 36%; position better |
| /learn/rahu-mahadasha-ketu-antardasha/ | 2,916 → 2,731 | 33 → 52 | 6.8 → 6.6 | impressions −6%, clicks +58%: not decay |

Pages that lost impressions only because their query set vanished (`is_gone`): 30 pages; 35 pages are new. Both are small (≤ 26 impressions each in P).

---

## 2. Scores — closed issues with `thesis:` and `metric:`, last 45 days

Closed since 2026-10-17: 300 issues; 63 carry a literal `thesis:` and `metric:` (excluding the "QA follow-up" batch issues). 40 of those have a traffic or GA4/GSC metric. **No issue is on a clean window today**: the earliest deploy among them is 2026-11-03 (#570, #685), whose clean window starts 2026-12-04 (deploy + 31 days). Every issue below already carries its one "pending — scoreable from …" note from an earlier run (I read the comments of each), so **nothing new was posted on them**, except one:

| issue | result | where |
|---|---|---|
| **#1217** completion events for matching, numerology, muhurat, doshas | **MET**: `muhurat_searched` 13, `matching_completed` 6, `dosha_check_completed` 4, `numerology_completed` 3, all non-zero since 2026-11-18 (`journey_events.since`) | **posted once on #1217** (presence test, so it does not need a clean window; same basis as the earlier #1277 and #1115 MET) |

**Pending, with timers (21 lines in `/tmp/analyst-timers.txt`):**

| issue | thesis (short) | scoreable from | interim read this run (W, **not a score**: window contains the deploy) |
|---|---|---|---|
| #570 cta_click | an event turns "was the link used" into a count | 2026-12-04 | The earlier "unscoreable until the export exists" premise is now false: `ga4-events.json` carries `cta_click` **32 events with `split_available: true`**, 15 from/to rows, 8 events with `(not set)` at both ends. Event began 2026-11-03, so W holds 26 of 28 days. The metric's pass (≥ 1 row per clicked tool-linked article) is plausibly met already; I score it on 12-04 with a full window |
| #685 sade-sati title | CTR ≥ 1.2% on ≥ 1,000 impr | 2026-12-04 | CTR 0.87% (17/1,947) at pos 8.3, against 0.63% (11/1,754) before. **Below the 1.2% pass line so far, and position worsened.** The note of 2026-11-24 stands: Google re-crawled ~2026-11-20, so only ~12 of W's days could show the new title |
| #735 /admin sessions | 14 → 0 | 2026-12-12 | `admin_sessions` per day: 7 in total, on 11-04 (2), 11-05 (3), 11-09 (2); **0 on every day 2026-11-10 → 11-28** (19 days). Looks met; a clean window decides |
| #835 debilitated-sun queries | clicks on sun/debilitated + sign queries | 2026-12-14 | page 14 clicks vs 11 in P at 2,517 vs 1,928 impressions; query-level clicks not readable at 14% coverage |
| #1066, #1093 PII in GA4 URLs | 0 `city=` / `email=` page_locations | 2026-12-16 | nothing in these exports reads `page_location`. **Cannot be measured from the exports** (known, noted on both issues) |
| #1073 jupiter-in-10th | weighted position ≤ 7.5 on 46 queries | 2026-12-17 | page 2,587 impr (P 847), 33 clicks (P 4), pos 6.9 (P 7.1); queries without "career" ("jupiter in 10th house" 189 impr, pos 9.7) still ~1–3 places off |
| #1075 rahu-ketu effects/remedies | position ≤ 7.0 | 2026-12-17 | head query pos 6.3 (P 8.5); variants 6.5–10.6 |
| #1074 /panchang/{date} titles | ≥ 4.0% CTR on ≥ 150 impr | 2026-12-17 | 55 dated pages: 193 impr, 3 clicks = **1.55%** (P 71 impr, 1 click). Impression floor reached, CTR far below 4.0% so far |
| #1071 gochar-2027 | guard 12-18; main (≥ 300 impr at pos ≤ 10) 2027-02-28 | 2026-12-18 / 2027-02-28 | gochar-2027: **0 impressions, "Discovered – currently not indexed"** (index file). In-body links shipped 11-29 |
| #1072 best mahadasha for career | position ≤ target | 2026-12-18 | "which mahadasha is best for career" 75 impr (P 6), pos 8.5 (P 9.3), 0 clicks |
| #1226, #1229 events | tool_submitted ≥ 6 of 9 tools; login / language_switched / share | 2026-12-19 | `tool_submitted` 83 total, **no per-tool split in the file**; `language_switched` 2, `share` 4, **`login` absent** |
| #1322, #1325, #1336 muhurat finder | bounce, position ≤ 5.0, query-param sessions | 2026-12-22 | /muhurat/griha-pravesh: 845 impr (P 51), 33 clicks (P 7), pos 6.3 (P 6.4), 41 sessions, 36 engaged, bounce 12%. **Position is still 6.3 against a ≤ 5.0 target** |
| #1411, #1416 tool_error | countable in GA4 | 2026-12-24 | no `tool_error` row in the 21 event names. Absence is expected when no error fired; not a result |
| #1070 funnels | `ga4-journeys.json` exists with a non-null completion ratio | 2026-12-25 | the file is still not in `/tmp` (earlier note: "blocked on a file nothing writes") |
| #1606 | gochar-2027 crawled + indexed | 2026-12-30 | still unknown/discovered, links only 2 days old |
| #1571 | gochar-2027 ≥ 300 impr at ≤ 10 | 2027-02-28 | – |

**Not scoreable from GA4/GSC (structural counts, already noted once):** #1178, #1177, #1176. #1341 (muhurat top-pick card, closed 2026-11-25) has a form-state metric, not a traffic one; no analyst note on it, and none needed.

**Misses so far, stated as plainly as hits.** Nothing is *scored* a miss today. Two interim reads lean against their thesis and I will not soften them on 12-04 and 12-17: **#685** (0.87% CTR against a 1.2% pass line, position down) and **#1074** (1.55% against 4.0%). Both have a real confound (late re-crawl; 55 low-impression pages), and neither is a verdict yet.

---

## 3. Confounds

| confound | state |
|---|---|
| Concurrent ships | 615 commits on `origin/main` since 2026-11-01. Content ships inside W that bear on the pages above: #508 /matching title (11-03), #685 sade-sati title (11-03), #835 debilitated-sun (11-13), #1073 / #1075 (11-16), #1072 and #1071 (11-17), muhurat finder #1322 / #1325 / #1336 (11-21), top-page `gochar-2026` title (11-29, after W). **With this many ships in one window I cannot attribute any movement to one of them.** |
| Seasonality | No year-earlier window exists (site too young; goes away about 2027-10). `gochar-2026` (+3,621 impressions) is a year-end transit topic and may be calendar-driven; not separable |
| Page reachable? | verify-production: 19 of the last 20 runs succeeded; the one failure (2026-11-30T05:01Z, `workflow_dispatch`, HTTP 400 on the natal reading) is a single self-cleared run. 0 LLM fallbacks and 0 HTTP 5xx on the 5 recorded days of 7. Traffic was reaching working pages |
| Automated traffic | Direct has an automated component (§4); organic does not show one |
| Sample size | 909 sessions in W; most single-page deltas are tens of sessions. Query-level reads are 14% coverage |
| Index lag | Google's last crawl predates the last edit on most pages (§8), so a page edit inside W may not have been seen by Google |

---

## 4. Lever 1 — Growth (W vs P)

**Site level (GA4 `ga4-trend.json`, W vs P; GSC page-row sums, coverage 100%)**

| metric | P | W | change |
|---|---:|---:|---:|
| GA4 sessions | 489 | 909 | **+85.9%** |
| GA4 active users | 377 | 761 | +101.9% |
| GA4 new users | 368 | 751 | +104.1% |
| GA4 engaged sessions | 213 | 385 | +80.8% |
| GA4 engagement seconds / session | 100.6 | 110.6 | +10% (computed from the totals) |
| GSC impressions (page-row sums) | 16,636 | 34,216 | +105.7% |
| GSC clicks (page-row sums) | 182 | 480 | +163.7% |
| Returning users (W only; no P figure exists) | – | 88 user-days = **10.9%** of daily active users | P window unavailable |

**By channel (GA4)**

| channel | sessions P → W | engaged sessions P → W | engaged rate W |
|---|---|---|---:|
| Organic Search | 250 → 593 (**+137%**) | 129 → 332 | **56%** |
| Direct | 214 → 311 (+45%) | 71 → **52** (−27%) | **16.7%** (P 33.2%) |
| AI Assistant | 19 → 5 (−74%) | 12 → 0 | 0% |
| Unassigned | 7 → 0 | 1 → 0 | – |

Organic Search is **+343 of the +420 added sessions (82%)**. Direct grew while its engaged sessions fell, which is the signature of automated or low-intent traffic, not of growth.

**Weekly shape (GSC / GA4, W)**

| week | GSC impressions | GSC clicks | CTR | GA4 sessions |
|---|---:|---:|---:|---:|
| 11-01 → 11-07 | 7,929 | 101 | 1.27% | 203 |
| 11-08 → 11-14 | 9,115 | 150 | 1.65% | 255 |
| 11-15 → 11-21 | 6,620 | 75 | 1.13% | 185 |
| 11-22 → 11-28 | 10,452 | 154 | 1.47% | 268 |

The 11-15 → 11-21 dip (daily impressions 798–1,110, sessions 14–26) is a real trough, cause not determined. GSC average position was 8.8 on 11-28 against 6.0–7.4 on every other day of W; the last GSC day is the least final, so I do not read it as decay.

**Which page groups drive the change (GSC page rows, impressions P → W)**

| group | P | W | delta | clicks P → W |
|---|---:|---:|---:|---:|
| /learn/* articles | 15,340 | 31,834 | **+16,494 (94% of the +17,580 delta)** | 155 → 410 |
| /muhurat/* | 183 | 984 | +801 | 9 → 38 |
| /panchang/* | 71 | 193 | +122 | 1 → 3 |
| /hi/* | 26 | 90 | +64 | 0 → 0 |
| tools / home / other | 832 | 974 | +142 | 17 → 28 |
| /rashifal* | 184 | 141 | −43 | 0 → 1 |

Six pages carry 10,093 of the delta (57%): gochar-2026 (+3,621), jupiter-in-10th (+1,740), planets-in-7th (+1,717), 7th-lord (+1,671), griha-pravesh (+794), career-during-sade-sati (+687). **Structural vs seasonal: not determined** — no year-earlier window, and 615 commits make a before/after attribution impossible. What is structural in the data: the growth is organic search, it sits on article pages already at position 5–8, and it is concentrated in a handful of pages.

**Every day in `watch` (no day reached the spike bar; `spikes` is empty):**

| date | active users (median 29) | source named by `ga4-anomalies.json` | what it is |
|---|---:|---|---|
| 2026-11-06 | 57 | top landing /rashifal/aries from direct (6 sessions); 19 of 50 sessions zero-engagement, mostly "(not set)" and Chrome desktop, United States | **mixed: ~38% looks automated**, rest real readers |
| 2026-11-10 | 40 | direct → /matching; 21 of 35 sessions zero-engagement, desktop, United States | **mixed: 60% looks automated** |
| 2026-11-15 | 51 | google / organic → /learn/rahu-mahadasha-ketu-antardasha (6 sessions, 83% engaged, 242 s); 9 China mobile sessions zero-engaged | **real readers on the Rahu page**, plus a small automated tail. Discover is 0 on that date and the 14 GSC clicks that day are not flat-and-unexplained, so the "Discover" hint in the file does not apply |
| 2026-11-28 | 48 | direct → /matching; 20 of 41 sessions zero-engagement, 17 of them Chrome desktop Singapore | **mixed: ~49% looks automated** |

Automated or zero-engagement direct traffic is therefore reported as such and **not counted as growth**: on three of the four watch days it is 38–60% of that day's sessions.

**Internal-traffic leak check (`admin_sessions`, must be 0 from 2026-11-12, #735):** 0 on every day 2026-11-12 → 11-28. The only nonzero days (11-04, 11-05, 11-09) precede the cut. **No leak, nothing to file.**

**Discover:** 0 clicks and 0 impressions on all 28 days.

---

## 5. Lever 2 — Where time is spent (`verify-first.json`, `ga4.json`, W; sessions folded by path)

| page | sessions | engaged | engaged rate | avg engagement | GSC impr (pos) | notes |
|---|---:|---:|---:|---:|---|---|
| /learn/rahu-mahadasha-ketu-antardasha | 65 | 37 | 57% | 112 s | 2,732 (6.6) | busiest organic page |
| /muhurat/griha-pravesh | 41 | 36 | **88%** | 87 s | 845 (6.3) | best engagement, bounce 12%, 2.3 pages/session |
| / | 58 | 34 | 59% | **247 s** | 212 (5.3) | 4.49 pages/session; the tool entry point |
| /learn/10th-lord-in-6th-house-career | 31 | 21 | 68% | 170 s | 748 (7.3) | |
| /learn/career-during-sade-sati | 34 | 18 | 53% | 241 s | 1,397 (5.4) | |
| /learn/jupiter-in-10th-house-career | 41 | 17 | 41% | 66 s | 2,587 (6.9) | |
| /learn/gochar-2026-planetary-transits | 46 | 16 | **35%** | **38 s** | **4,129 (4.6)** | the top page ranks and does not hold readers |
| /learn/7th-lord-placement-marriage-guide | 44 | 15 | 34% | 45 s | 2,257 (6.9) | |
| /learn/sade-sati | 25 | 15 | 60% | 217 s | 1,947 (8.3) | |
| /learn/panch-mahapurush-yoga | 28 | 12 | 43% | 201 s | 1,221 (7.4) | |

Other landings of note (GA4, W): /kundli 23 sessions, 10 engaged, 147 s, 2.91 pages/session; /numerology 19 sessions, 8 engaged, 135 s; **/matching 14 sessions, 1 engaged, 17 s, 93% bounce** (11 of the 14 are Direct); /learn/chronic-health-issues-kundli 26 sessions, 6 engaged, 21 s; /learn/financial-struggles 10 sessions, 0 engaged (all Direct).

**Funnel (W, `ga4-events.json`; partial history marked):**

| step | count | note |
|---|---:|---|
| page_view | 1,632 | |
| form_start | 76 | |
| tool_submitted | 83 | no per-tool split in the file |
| kundli_generated | 45 | |
| ask_answered | 117 | the most-used interactive feature |
| muhurat_searched | 13 · matching_completed 6 · dosha_check_completed 4 · numerology_completed 3 | since 2026-11-18, partial |
| cta_click | 32 (partial from 11-03) | 8 with `(not set)` ends; learn → tool: name-numerology-explained → /numerology 5; sade-sati → /kundli 2 and → /sade-sati-check 2; career-during-sade-sati → /sade-sati-check 1; kaal-sarp-dosh → /kaal-sarp-check 1; panch-mahapurush-yoga, saturn-in-10th, sun-in-10th → /kundli 1 each; rahu-mahadasha-ketu-antardasha, rahu-mahadasha-career-problems → /dasha 1 each |
| subscribe_completed | **0** | a measured zero over W |

**GA4 vs server-side kundli ratio: not computable.** The GA4 events window starts 2026-11-01, before `kundli-submissions.json` `window.from` (2026-11-04), and only 9 dates are in `non_probe_dates` (11-08 and 11-24 → 12-01). `totals.fresh_generations` (44) is over every known day and must not be divided by GA4's 45. Already noted once on #1068; not re-posted.

---

## 6. Lever 3 — Errors

| source | finding | tracked by |
|---|---|---|
| `llm-usage.json`, 7 days 2026-11-25 → 12-01 | **0 fallbacks, 0 HTTP 5xx** on the 5 recorded days of 7. 155 calls, 112 cache hits (72%), 146,337 input / 26,605 output tokens | nothing to track |
| by route | natal 91 calls (86% hit, 6,707 tokens/measured call); rashifal 28 (100%); **ask 20 calls, 0% hit, 1,999/call**; today 10 (40%); monthly 4 (25%); matching 2 (0%) | the free-tier concern is `ask` and `natal`, not an error |
| budget | `peak_day_measured_tokens` 34,941 on 2026-11-27 = **17% of a 200,000 TPD ceiling**; the file also carries `peak_day_tokens` 5,915 on 11-28 and I cannot tell from the file why they differ | #925 (open, "peak day 83% of the Groq daily budget") is older than these numbers; this run's reading is 17% |
| `verify-production.yml`, last 20 runs | 19 success, 1 failure: 2026-11-30T05:01Z `workflow_dispatch`, head `eef63b51`; the next run (11-30T19:17Z, schedule) passed | single self-cleared run; no open issue, none needed |
| open error issues | none about 5xx, fallbacks or verify failures | – |

5xx coverage: 2 of 7 days have no record. This is the first run I have seen it at 5 of 7, so the gap is closing and is not filed.

---

## 7. Lever 4 — Search demand

Query level is **14% of W impressions**: what follows describes only the visible share. Page-level sections above are the full view.

| theme (W, `gsc-trend-query.json`) | visible impr (P → W) | position | clicks | page that serves it | note for product-manager |
|---|---|---|---:|---|---|
| "sun debilitated … which sign / degree" ("sun debilitated in which sign" 267 [P 124], "sun is debilitated in which sign" 131, "sun debilitation degree" 64 [new]) | rising | 5.8–8.9 | 1 | **/learn/debilitated-sun-career/** (exists; #835) | do not propose a new page |
| "rahu mahadasha ketu antardasha" and variants (280 / 44 / 43 / 35 / 33 / 31 …) | steady | 6.3–10.6 | 10 on the head query | **/learn/rahu-mahadasha-ketu-antardasha/** (exists; #1075) | none |
| "jupiter in 10th house", "guru in 10th house", "jupiter 10th house" (189 [P 41], 103 [28], 31 [3]) | up 4–10× | 8.2–10.7 | 1, 0, 0 | **/learn/jupiter-in-10th-house-career/** (exists; #1073) | queries without the word "career" sit 9.7–10.7, one place off page one |
| "which mahadasha is best for career" (75, P 6) | up | 8.5 | 0 | exists via #1072 | none until #1072 scores |
| "7th lord in 12th house love or arranged marriage" (31, new) | new | 6.1 | 0 | /learn/7th-lord-placement-marriage-guide (exists) | none |
| "10th lord in 6th house" (69, P 37) | up | 8.9 | 1 | /learn/10th-lord-in-6th-house-career (exists, CTR 3.88%) | none |
| "bhagya chart" (35, P 15) | up | 6.2 | 3 | home / brand | only branded query visible; 8.6% CTR |
| **"yes"** (133, P 28) | up | 3.7 | 0 | **no page I can name**; not an astrology query | not demand to build for; flagged only because it is the 4th-largest visible query |
| festival terms ("tomorrow which day festival" 8 at 20.4, "festival calendar 2026" 4 at 76.5, "hindu festival today" 3 at 87.3) | tiny | 20–88 | 0 | `/festivals` (exists; 232 impr at pos 41.7, 0 clicks) | no event page ranks; #1639 is open for Makar Sankranti / Pongal |
| "janmakundli" (10, pos 9.0) | – | 9.0 | 0 | /kundli (exists) | none |

**Queries with no page:** none I can name from the visible 14%; the query → page map (#1436 shipped the exporter) is **not among this run's files**, so which page serves each visible query is inferred from the query text, not read.

---

## 8. Lever 5 — Content opportunities (time-bound)

Dates are the rows of `festivals.py` as returned by `festivals_for_date`, 2026-12-01 → 2027-01-25. **They are not checked against an almanac**; a page built from them must record its source beside each date (CLAUDE.md, "verify before you claim").

| date (registry) | festival | existing page | demand visible |
|---|---|---|---|
| 2026-12-01 | Kalabhairav Jayanti | `/festivals` listing only | none |
| 2026-12-14 | Vivah Panchami | `/festivals` listing | none |
| 2026-12-20 | Gita Jayanti (Mokshada Ekadashi) | `/festivals` listing | none |
| 2026-12-23 | Dattatreya Jayanti (Margashirsha Purnima) | `/festivals` listing | none |
| 2027-01-15 | Makar Sankranti; Pongal | `/festivals` listing | none (#1639 open) |

No `/learn` article exists for any of them (`templates/learn` has only `gochar-2026`, `gochar-2027`, `diwali-muhurat-2026`, `karva-chauth-2026`, `vivah-muhurat-2027`, `griha-pravesh-muhurat-2026-2027` among date-bound pages). `/festivals` itself is at position 41.7, so a `/learn` article would not cannibalise a ranking page.

**Annual pages whose year is ending**

| page | state (W / index status) |
|---|---|
| /learn/gochar-2026-planetary-transits/ | **4,129 impr (top page), pos 4.6, 0.73% CTR, 35% engaged, 38 s.** Year-bound. Successor `/learn/gochar-2027-planetary-transits/` is "unknown to Google / discovered" in the index file and has 0 impressions |
| /learn/vivah-muhurat-2027/ | 11 impr (P 54), pos 9.0; **Crawled – currently not indexed**, last crawl 2026-10-01, changed 2026-11-28 |
| /learn/griha-pravesh-muhurat-2026-2027/ | 0 impr (P 8); **Crawled – currently not indexed**, changed 2026-11-28, while the tool page `/muhurat/griha-pravesh` holds 845 impr at 6.3 and 3.91% CTR |
| /learn/diwali-muhurat-2026/ | year-bound, event passed (not re-measured this run) |

---

## 9. Lever 6 — Index status (`index-status.json`, generated 2026-12-01T10:05Z, 214 URLs, 214 inspected)

| measure | value |
|---|---:|
| Indexed (PASS) | 164 |
| Not indexed (NEUTRAL) | **50** (Crawled – currently not indexed 27; Discovered – currently not indexed 16; URL is unknown to Google 7) |
| Not indexed by section | /learn 27, /panchang 19, /muhurat 2, /dasha 1, /hi 1 |
| Canonical mismatch / blocked / errors | 0 / 0 / 0 |
| "stale" (changed after Google's last crawl) | 164 of 164 indexed — **flags every indexed page, so it does not discriminate**; I do not rank by it |

Not-indexed pages by value (W impressions, GSC page mode): /learn/ashwini-nakshatra/ 58, swati-nakshatra 19, marriage-delayed 16, rohini-nakshatra 14, dhana-yoga-wealth-combinations 14, ketu-remedies 13, vivah-muhurat-2027 11, rahu-remedies 8. All at sitemap priority 0.7. Open: **#1636** (vivah-muhurat-2027, griha-pravesh-muhurat-2026-2027, gochar-2027), **#1065** (tracking). `request_indexing` lists 10 URLs: 3 year-bound not-indexed pages, then the high-impression pages changed after their last crawl (7th-lord, planets-in-7th, sade-sati, career-during-sade-sati, rahu-mahadasha-career-problems, griha-pravesh, saturn-in-10th).

---

## 10. Lever 7 — Measurement gaps (this run against the last three reports: 2026-11-29, 2026-11-30, today's earlier report)

| gap | repeated in all three? | open issue | action |
|---|---|---|---|
| ten highest-impression **queries** not determinable (14% coverage) | yes | **#1432** | none, covered |
| Direct channel's automated share not sized (now visible per day in `ga4-anomalies.json` on 3 of 4 watch days, but not for the whole channel) | yes | **#1364** | none, covered |
| per-day page export, so `/matching` and other onsets are undatable | yes | **#953**, **#1076** | none, covered |
| server-side vs GA4 kundli ratio | yes | **#1272** | none, covered |
| query → page map not in this run's files | partial | **#1436** is closed (exporter shipped), the run does not call it | **not filed**: appears in this report only; if it is absent in the next two, file one issue |
| `tool_submitted` has no per-tool split | no (first noticed here) | #1226 pending | not filed |
| `page_location` not exported, so #1066 / #1093 cannot be scored | not confirmed: I read only the 2026-12-01 earlier report, which does not list it; the gap is stated on both issues' own pending notes | none open (both closed) | **not filed**: I cannot show it in three reports. If it appears in the next two, file one issue |
| seasonal vs structural (no year-earlier window) | yes | none | structural impossibility; no issue |
| prior-window returning users | yes (in the three earlier reports and this one) | none was open | **FILED: #1641** (this run). The last report said it would file if the gap persisted; it did |

**Issues filed this run: #1641** (ga4-trend.json carries no returning users for the previous window). Every other repeated gap already has an open issue.

---

## 11. What I could not determine, and the single measurement that settles each

| unknown | settled by |
|---|---|
| Whether any of the ten highest-impression queries is in the top 5 | `fetch_gsc.py --by query-page` over W (#1432) |
| Whether Direct's loss of engaged sessions is all automated | a Direct cohort split by country/device/engagement over the whole channel (#1364) |
| Whether `/matching`'s fall from 4.3 to 11.2 began at #508's deploy (11-03) or before | a committed `--page-daily` export (#953, #1076) |
| Whether the kundli GA4/server ratio is within ±10% | a GA4 events window that begins on or after `kundli-submissions.json` `window.from`, restricted to `non_probe_dates` (#1272) |
| Whether the +106% impressions is seasonal or structural | a year-earlier window — not available |
| Whether #1066 / #1093 passed | a GA4 `page_location` report filtered on `city=` / `email=` |
| Per-tool `tool_submitted` for #1226 | a GA4 events export split by the tool parameter |
| Why `peak_day_tokens` (5,915) and `peak_day_measured_tokens` (34,941) differ | the field definitions in `llm-usage.json`'s writer (I did not read the script) |
| Whether #685 / #835 CTR edits worked | a clean window after Google re-crawls: 2026-12-04 (#685), 2026-12-14 (#835) |

---

## 12. Handback summary

- **Band:** 101 pages at 6–20, 24,311 impressions (W). 1 of the ten highest-impression pages is at ≤ 5.0; the query-level objective is not determinable at 14% coverage.
- **Growth:** sessions 489 → 909 (+86%), organic +137%; impressions +106%, clicks +164%. 94% of the impression gain is /learn articles; six pages are 57% of it. Direct grew +45% with engaged sessions −27%, and three of four watch days are 38–60% zero-engagement traffic, so it is not counted as growth.
- **Scores:** 1 posted (#1217 MET). 20 others pending with timers, none yet on a clean window. Interim reads leaning against thesis: #685 (0.87% vs 1.2% pass line), #1074 (1.55% vs 4.0%), #1322/#1325/#1336 (position 6.3 vs ≤ 5.0 target).
- **Decay:** `/matching` 4.3 → 11.2 (confounded by #508), `/learn/sade-sati/` 6.4 → 8.3, `/festivals` 30.0 → 41.7.
- **Errors:** 0 fallbacks, 0 5xx on 5 of 7 recorded days; one self-cleared verify-production failure in 20 runs.
- **Leak check:** `admin_sessions` 0 on every day since 2026-11-12.
- **Filed:** #1641 (previous-window returning users, a gap repeated in every report).
- **Timers:** 21 lines in `/tmp/analyst-timers.txt`.
