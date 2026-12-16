# Analyst report — 2026-12-16

**Window W = 2026-11-16 → 2026-12-13** (28 days; the last 3 days are excluded because GSC lags 2–3 days and GA4 24–48 h). **Previous window P = 2026-10-19 → 2026-11-15.** Every number below was read this run from the `/tmp` exports, `git log origin/main`, `gh`, `src/astro_ai/festival_registry.py`, `src/astro_ai/templates/_subscribe_modal.html` or an issue comment read this run. Nothing is carried from `BACKLOG.md` or memory. Exports were written 2026-12-16 04:10–04:35Z.

**Coverage (read before any figure):**

| Export | Coverage | Note |
|---|---|---|
| GSC `--by page` (`gsc-all.json`, `gsc-band.json`, `gsc-trend-page.json`, `gsc-page-daily.json`) | 100% of 43,417 W impressions, not truncated | page rows sum to 43,542 (+0.3%, Google's own); `--band` printed 88 of 127 pages = 29,488 impressions (68%). P figures from `gsc-trend-page.json` are **page-row sums** (28,501 impressions, 384 clicks), not property totals |
| GSC `--by query` / `query-page` | **16%** / **17%** of W impressions | Google withholds the rest. No conclusion about the whole band from it |
| GA4 landing × channel (`ga4.json`) | 1,111 of 1,111 sessions (100%), 136 landings, 201 rows, not truncated | aggregate by landing before ranking |
| `ga4-trend.json` | W and P present, 4 channels each | users per channel must not be summed |
| `ga4-cohorts.json` | 100% of sessions; top 50 of 164 cohorts listed | zero-engagement is a flag, not a verdict |
| `ga4-page-locations.json` | 100% of 5,331 events, not truncated | events, not pageviews |
| `ga4-journeys.json` | 133 rows, 52 landings, not truncated | `tool`, `event_type`, `mode` splits **unregistered** (HTTP 400) |
| `index-status.json` | 232 of 232 URLs inspected, 0 errors, captured 2026-12-16T04:35Z | |
| `llm-usage.json` | trailing 7 days, 2026-12-10 → 12-16 | the last day is partial |

**This run:** 4 comments posted (#1066 scored, #1093 scored, #1898 pending, #1905 pending), **1 issue filed (#1912)**, `/tmp/analyst-timers.txt` holds **27 lines** (one per issue still pending, #1898 and #1905 new today; #1066 and #1093 dropped because they were scored today).

---

## 1. The 6–20 band against OBJECTIVE.md

OBJECTIVE (`OBJECTIVE.md` line 30): *move the 6–20 position band into the top 5 on the ten highest-impression queries.* **The ten queries cannot be named**: the query export is 16% of impressions. Proxy: the ten highest-impression pages in W (page mode; `position` is the page's average across its queries, not any one query's).

| # | Page (W) | Impr W | Clicks W | CTR W | Pos W | Pos P | Impr P | Clicks P | Top 5 in W? |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `/learn/gochar-2026-planetary-transits/` | 5,729 | 23 | 0.40% | 4.0 | 5.2 | 2,325 | 23 | **yes** (not in P) |
| 2 | `/learn/7th-lord-placement-marriage-guide/` | 4,482 | 64 | 1.43% | 6.9 | 7.2 | 1,514 | 14 | no |
| 3 | `/learn/jupiter-in-10th-house-career/` | 3,820 | 49 | 1.28% | 6.7 | 7.1 | 1,900 | 18 | no |
| 4 | `/learn/planets-in-7th-house-marriage/` | 2,462 | 17 | 0.69% | 6.6 | 6.7 | 1,155 | 11 | no |
| 5 | `/learn/sade-sati/` | 2,249 | 16 | 0.71% | **11.9** | 6.6 | 2,118 | 14 | no (moved away; see §5) |
| 6 | `/learn/debilitated-sun-career/` | 1,874 | 17 | 0.91% | 6.4 | 6.6 | 2,824 | 17 | no |
| 7 | `/learn/career-during-sade-sati/` | 1,636 | 38 | 2.32% | 5.3 | 5.4 | 1,204 | 22 | no (0.3 off) |
| 8 | `/learn/rahu-mahadasha-ketu-antardasha/` | 1,486 | 29 | 1.95% | 7.4 | 6.4 | 3,977 | 67 | no (lost ground) |
| 9 | `/muhurat/griha-pravesh` | 1,336 | 36 | 2.69% | 6.7 | 6.2 | 389 | 21 | no |
| 10 | `/learn/rahu-mahadasha-career-problems/` | 1,230 | 19 | 1.54% | 5.9 | 5.8 | 1,038 | 21 | no (0.9 off) |

**Result: 1 of 10 in the top 5, and it is the year-bound page (gochar-2026), whose CTR is the lowest of the ten (0.40%).** The other nine did not cross into the top 5. Position moved by 1.0 or less on seven of them (best: jupiter-in-10th −0.4, 7th-lord −0.3); rahu-mahadasha-ketu-antardasha lost 1.0 and sade-sati lost 5.3.

| Band facts, W (`gsc-band.json`, page mode, 88 pages at average position 6–20) | Value |
|---|---|
| Impressions in the band | 29,488 (68% of W impressions); 26,313 at position ≤ 10, 3,175 at 11–20 |
| Clicks / aggregate CTR | 392 / 1.33% |
| Median page CTR (29 band pages with ≥ 100 impressions) | 1.06% |
| Largest band opportunities (`band_opportunity`) | 7th-lord guide 204.9 (4,482 impr, pos 6.9); jupiter-in-10th 180.2 (3,820, 6.7); planets-in-7th 130.7 (2,462, 6.6); sade-sati 118.9 (2,249, 11.9); debilitated-sun 95.4 (1,874, 6.4) |

---

## 2. Scores — issues closed in the last 45 days (since 2026-10-31) with a `thesis:` and `metric:`

Of the 400 most recent issues closed since 2026-10-31 (the `gh` read limit I set; I did not check whether more exist), the ones with a `thesis:` and a `metric:` and not a "QA follow-up" were scanned; most carry a code or grep metric that GA4/GSC cannot score. **Scored today: 2. Pending and timer-set: 27. Nothing else came due.**

### Scored this run

| Issue | Predicted (`metric:`) | Actual | Verdict | Window |
|---|---|---|---|---|
| **#1066** privacy: `city=` in GA4 `page_location` | 0 events with `city=` | **28 events** (26 on `/panchang`, 1 `/`, 1 `/muhurat`) | **MISS** — and cause not separable: W holds 23 pre-#1773 days and 5 post; the export has no date; the metric also counts typed cities | W (clean: deploy 2026-11-15) |
| **#1093** privacy: `email=` in GA4 `page_location` | 0 events with `email=` | **1 event**, on `/` (0 on `/unsubscribe`, 0 `token=`) | **MISS by 1 event; the fix itself held** (no `/unsubscribe` row). The event is the newsletter form's GET fallback → **#1912 filed** | W (clean) |

### Pending (posted once, timers written)

| Issue | Scoreable from | Note |
|---|---|---|
| #1073, #1074, #1075 | 2026-12-17 | #1074's sample floor flagged "at risk" in its note |
| #1226, #1229 | 2026-12-19 | |
| #1065, #1069 | 2026-12-20 | |
| #1322, #1325, #1336 | 2026-12-22 | |
| #1411, #1416 | 2026-12-24 | `tool_error` count in W is **1** across all tools; the `tool` split is unregistered (#1834) |
| #1070, #1430 | 2026-12-25 | |
| #1017 | 2026-12-26 | |
| #1600, #1606 | 2026-12-30 | |
| #1634, #1637 | 2027-01-01 | |
| #1771 | 2027-01-09 | **the live leak: `/ask?q=` is still 151 events in W (144 + 7).** Window mixes 5 post-#1773 days; not an effect |
| #1748, **#1905 (new)** | 2027-01-11 | #1905 is a structural read of `index-status.json`, a capture on or before 2027-01-10 |
| #1861, **#1898 (new)** | 2027-01-15 | #1898 baseline: 153 of 232 pages stale in index today |
| #1639, #1690 | 2027-01-31 | |
| #1571 | 2027-02-28 | |

### Misses already on record (not re-posted; listed so they stay prominent)

| Issue | Result |
|---|---|
| #835, #518, #426, #685, #508, #528 | MISS / INCONCLUSIVE / thesis-not-met, scored in earlier runs (each judged clicks or position on a page Google had not recrawled — see #1898) |
| **#1066** (today) | MISS, above |
| **#1093** (today) | MISS by 1 event, above |

---

## 3. Confounds — named before any delta

| Confound | Evidence this run |
|---|---|
| **Concurrent ships** (`git log origin/main --since=2026-11-10`) | Band pages were edited inside W or just before it: 7th-lord/planets-in-7th (11-24 answer-first #1440; 12-01 query-worded leads #1643); jupiter-in-10th (11-16 #1126); rahu-mahadasha-ketu-antardasha (11-14, 11-15, 11-16 #1075 headings); sade-sati (12-11 new H2 #1809; 11-26 #1511); saturn-in-10th (11-27 CTA links). **12-15: #1902 sitemap lastmod touched every learn template.** Site-wide: 12-11 kundli mobile hero (#1824, #1821), 12-09 analytics fix (#1773), 12-15 homepage "Coming up" strip (#1906), ~16 festival `/learn` slices. **No page delta below is attributed to one ship.** |
| **Recrawl lag** | 153 of 232 pages changed after Google's last crawl (`index-status.json`). A page edited in W may not have been re-read by Google in W (this is why #835, #685 etc. read as misses). |
| **Seasonality** | Unmeasurable: no year-earlier window exists. `gochar-2026` (+3,404 impressions, +146%) is a year-end topic; its rise is the calendar until shown otherwise. |
| **Automated traffic in Direct** | ≥ 157 of 403 Direct sessions (39%) sit in two zero-engagement cohorts (§4.1). Direct session growth is not user growth. |
| **Was the page reachable?** | `verify-production`: 29 success, 1 cancelled of the last 30 runs (2026-12-11T22:36Z → 12-16T03:55Z); 0 HTTP 5xx and 0 LLM fallbacks in the 7 days to 12-16 (`llm-usage.json`). No evidence of an outage in W. |
| **Sample size** | 566 clicks and 1,111 sessions in 28 days; most per-page click deltas are 1–10 clicks. Stated per line where it decides the reading. |

---

## 4. The owner's levers

### 4.1 Growth — W vs P

| Metric (GA4, W vs P) | W | P | Δ | Δ% |
|---|---|---|---|---|
| Sessions | 1,111 | 776 | +335 | **+43.2%** |
| Active users | 926 | 646 | +280 | +43.3% |
| New users | 930 | 637 | +293 | +46.0% |
| Engaged sessions | 427 | 340 | +87 | +25.6% |
| Engagement time (s) | 106,262 | 80,483 | +25,779 | +32.0% |
| Engaged rate (engaged ÷ sessions) | 38.4% | 43.8% | −5.4 pp | |
| Engagement seconds per session | 95.6 | 103.7 | −8.1 | |

| Channel (GA4, W vs P) | Sessions W | Sessions P | Δ% | Engaged W | Engaged P | Engaged rate W | Engaged rate P |
|---|---|---|---|---|---|---|---|
| Organic Search | 700 | 475 | **+47.4%** | 376 | 268 | 53.7% | 56.4% |
| Direct | 403 | 293 | +37.5% | 49 | 67 | **12.2%** | 22.9% |
| AI Assistant | 6 | 8 | −25.0% | 2 | 4 | 33% | 50% |
| Unassigned | 3 | 2 | | 0 | 1 | | |

**Reading:** the growth that has users in it is **Organic Search: +225 sessions, +108 engaged sessions (+40.3%)**. Direct added 110 sessions and *lost* 18 engaged sessions.

| Search (GSC, property totals) | W | P (page-row sums) | Δ% |
|---|---|---|---|
| Impressions | 43,417 | 28,501 | +52.8% |
| Clicks | 566 | 384 | +47.4% |
| CTR | 1.30% | 1.35% | −0.05 pp |

| Page group (GSC page rows, impressions / clicks) | W | P |
|---|---|---|
| `/learn/*` | 38,842 / 473 | 26,623 / 327 |
| `/muhurat/*` | 1,660 / 50 | 553 / 26 |
| `/rashifal*` (incl. `/hi/rashifal`) | 1,388 / 11 | 288 / 1 |
| `/panchang*` | 505 / 2 | 103 / 2 |
| `/` | 299 / 17 | 194 / 9 |
| other | 848 / 13 | 740 / 19 |

`/learn` is 89% of W impressions and 84% of clicks. Of the +15,041 impressions in the page rows, `/learn` is +12,219; the four pages that gained most are `gochar-2026` (+3,404), `7th-lord` (+2,968), `jupiter-in-10th` (+1,920), `planets-in-7th` (+1,307). **Seasonal vs structural: not determinable** (no year-earlier window); the 7th-house and 10th-house pages are not obviously calendar topics, `gochar-2026` is.

**Daily shape (GA4 sessions):** the first 7 days of W (11-16 → 11-22) average 21.6 sessions/day; the last 7 (12-07 → 12-13) average 52.9. The step is at 2026-11-23 (42 sessions, from 22 the day before). GSC clicks that day were 36, the window's maximum (CTR 2.86%).

**Returning users** (`ga4-trend.json`, both windows `status: ok`, ≥ 50 user-days): W 98 of 1,023 user-days = **9.6%**; P 91 of 729 = **12.5%**; **−2.9 pp, down** (user-days, not people). `ga4-daily.json` gives 10.0% over W on a slightly different denominator.

**`admin_sessions`:** 0 on all 28 days (`admin_status: ok`). No internal-traffic leak after #735.

**Days in `watch` (0 `spikes`; rule: active users ≥ median 38 + 10 = 48).** Discover is **0 clicks / 0 impressions on every day of W** (`gsc-discover.json`), so none of these is Discover.

| Date | Active users | GSC clicks that day | Source named by `ga4-anomalies.json` | Automated share (zero-engagement sessions) |
|---|---|---|---|---|
| 2026-11-28 | 48 | 16 | top source Direct → `/matching` (2 sessions); Organic on the 7th-house and Rahu pages | 20 of 41 sessions; Chrome/desktop/**Singapore 17**, WebView/China 2 — **automated, not growth** |
| 2026-12-05 | 62 | 29 | google/organic → `/learn/jupiter-in-10th-house-career/` (5), `/panchang` (5) | 15 of 45; Singapore 8, Indonesia 3, Vietnam 2 — mixed; the rest read as real |
| 2026-12-06 | 52 | 27 | google/organic → `/learn/saturn-in-10th-house-career/` (5) | engaged rate 37%, 93.6 s average: **real readers** |
| 2026-12-08 | 60 | 31 | Direct → `/learn/planets-in-7th-house-marriage/` (5) | 20 of 55; Singapore 8, United States 7, China 3 — mixed |
| 2026-12-11 | 52 | 23 | google/organic → `/learn/7th-lord-placement-marriage-guide/` (7) | **30 of 48; Singapore 16**, Cyprus 4, US 3 — mostly automated |
| 2026-12-13 | 48 | 27 | Direct → `/` (8, engaged 62%, 342 s) | 14 of 46; Singapore 9, WebView/China 2 — mixed |

**Automated share of Direct** (`ga4-cohorts.json`, W only; no P cohort file, so the change cannot be netted): Chrome/desktop/**Singapore 131 sessions, 0 engaged**; Android WebView/mobile/**China 26 sessions, 0 engaged** → **157 of 403 Direct sessions (39%), 14% of all 1,111 sessions**, a **lower bound** (cohorts under 20 sessions are not judged; the list shows a further 47 Direct sessions at 0 engaged in sub-20 cohorts, and Chrome/desktop/US Direct is 48 sessions with 3 engaged, 1.1 s average). Floor on real growth if all 157 were removed and P held none: 954 vs 776 = **+22.9%**; if P held some, the figure is higher.

### 4.2 Where time is spent

`verify-first.json` (`busiest_pages.py`, basis GA4 `engagedSessions`, W; avg engagement = seconds per session):

| Page | Sessions | Engaged | Engaged rate | Avg engagement s | GSC impr | Pos |
|---|---|---|---|---|---|---|
| `/` | 67 | 40 | 60% | 237 | 299 | 6.0 |
| `/muhurat/griha-pravesh` | 52 | 37 | 71% | 65 | 1,336 | 6.7 |
| `/learn/7th-lord-placement-marriage-guide` | 81 | 31 | 38% | 78 | 4,482 | 6.9 |
| `/learn/jupiter-in-10th-house-career` | 54 | 27 | 50% | 98 | 3,820 | 6.7 |
| `/learn/career-during-sade-sati` | 41 | 24 | 59% | 236 | 1,636 | 5.3 |
| `/learn/10th-lord-in-6th-house-career` | 31 | 19 | 61% | 146 | 822 | 6.7 |
| `/learn/debilitated-sun-career` | 27 | 17 | 63% | 101 | 1,874 | 6.4 |
| `/learn/rahu-mahadasha-ketu-antardasha` | 35 | 14 | 40% | 115 | 1,486 | 7.4 |
| `/learn/sade-sati` | 29 | 13 | 45% | 227 | 2,249 | 11.9 |
| `/learn/chronic-health-issues-kundli` | 30 | 12 | 40% | 138 | 710 | 4.6 |

**Tool funnels visible (GA4 `landing × event`; sessions are NOT additive across events):** landing `/` (67 sessions): `tool_submitted` 31 sessions (88 events), `ask_answered` 24 (63), `kundli_generated` 21 (29), `matching_completed` 3, `subscribe_completed` 1. Landing `/muhurat/griha-pravesh` (52 sessions): `tool_submitted` 25, `muhurat_searched` 25 (43 events) — the finder is used by about half of its visitors. `/numerology` (9 sessions): `numerology_completed` 4. `/matching` (8): `matching_completed` 1.

**Events in W (GA4, 28 days):** `tool_submitted` 232, `ask_answered` 116, `kundli_generated` 59, `muhurat_searched` 52 (since 11-18), `cta_click` 31, `share` 18, `matching_completed` 8 (since 11-18), `numerology_completed` 6, `dosha_check_completed` 5, `subscribe_completed` 1, `tool_error` 1.

**Kundli: server vs GA4 — ratio not computable.** The GA4 events window is 2026-11-16 → 12-13; `measurements/kundli-submissions.json` lists `non_probe_dates` only from 2026-11-24, so the GA4 window starts before the first marked day. Not computable on #1068 this run; no date is promised. For information only, never divided: GA4 `kundli_generated` = 59 (W); server `totals.non_probe` = 57 over the 22 marked days 11-24 → 12-15, `totals.fresh_generations` = 65 over all known days (see the file's `semantics`: fresh, successful generations, excluding cache hits; **not** a 303 count).

**CTA clicks (`cta_click`, 31 events in W, split available):** top `from → to` pairs: `/learn/name-numerology-explained/ → /numerology` 4; `/learn/chronic-health-issues-kundli/ → /` 3; `/learn/sade-sati/ → /kundli` 3; `/learn/career-during-sade-sati/ → /` 2; `/learn/name-numerology-explained/ → /` 2; `/learn/rahu-mahadasha-career-problems/ → /dasha` 2; `/learn/sade-sati/ → /sade-sati-check` 2. 31 clicks over 1,111 sessions = 2.8 per 100 sessions. Of the ten band pages above only sade-sati (5 clicks), career-during-sade-sati (3) and rahu-mahadasha-career-problems (3) appear as a source; **the 7th-lord, jupiter-in-10th and planets-in-7th guides — three of the top four by clicks — appear as none.**

**Short-stay landings classed (`ga4.json` landing × channel, `ga4-journeys.json`, `ga4-cohorts.json`):**

| Landing (W) | Sessions | Engaged | Class |
|---|---|---|---|
| `/learn/planets-in-7th-house-marriage` | 36 (Direct 22, Organic 14) | 8 | **bad-intent / automated, not a broken page**: Direct 22 sessions, 2 engaged, 58 s total; the same page engages 6 of 14 Organic sessions |
| `/learn/gochar-2026-planetary-transits` | 41 (Direct 22, Organic 19) | 8 | same: Direct 22 → 0 engaged (15 s total); Organic 8 of 19 engaged |
| `/learn/shukra-venus-in-vedic-astrology` | 18 (Direct 14, Organic 4) | 0 | Direct 14 → 0 engaged (1 s total); Organic 4 sessions, 0 engaged — **too few to class** |
| `/learn/gochar-2027-planetary-transits` | 15 (Direct 13, AI Assistant 2) | 1 | Direct 13 → 0 engaged; no Organic |
| `/learn/rahu-mahadasha-career-problems` · `/learn/sade-sati` · `/learn/rahu-in-vedic-astrology` | 30 · 29 · 14 | 8 · 13 · 2 | each has 10 Direct sessions with 0 engaged; Organic engages normally |
| `(not set)` | 16 (Organic 14) | 0 | landing not recorded by GA4; not classifiable |

Pattern: Direct arrivals on deep `/learn` URLs with ~0 s engagement while the same pages engage Organic visitors. It points to non-human or bad-intent Direct traffic, not to a broken page. `scroll` events (234) give depth only, not first-screen visibility, so a page broken for a subset cannot be excluded.

### 4.3 Errors

| Source | Result (stated window) |
|---|---|
| HTTP 5xx (`llm-usage.json`, 2026-12-10 → 12-16, 7 days recorded) | **0** |
| LLM fallbacks (same window) | **0** |
| LLM calls / cache hits (same window) | 145 calls, 87 hits, **60%** hit rate, 58 misses |
| `verify-production.yml`, last 30 runs (2026-12-11T22:36Z → 12-16T03:55Z) | 29 success, **1 cancelled** (workflow_dispatch 2026-12-12T04:15Z), 0 failed |
| GA4 `tool_error` (W) | 1 event; `tool` split unregistered (#1834) |

| Route (7 days to 2026-12-16) | Calls | Hit rate | Input tokens | Output tokens | Tokens per call |
|---|---|---|---|---|---|
| `natal` | 72 | 76% | 113,023 | 19,077 | 6,648 |
| `ask` | 34 | **0%** | 67,795 | 8,676 | 1,993 |
| `rashifal` | 29 | 93% | 254,365 | 23,445 | 4,311 |
| `dasha_deep_dive` | 4 | 75% | 1,504 | 1,549 | 1,504 |
| `today` | 4 | 50% | 3,834 | 745 | 1,917 |
| `matching` | 2 | 0% | 3,894 | 1,300 | 1,947 |

**Budget:** total input 444,415 + output 45,641 tokens in 7 days. `peak_day_measured_tokens` = **172,741 on 2026-12-15**, which is **86% of the 200,000 TPD limit** CLAUDE.md names for the rashifal path; `peak_day_tokens` for the same day reads 21,083 — **two counters 8× apart for one day**, so the 86% rests on the measured one. Tracked: **#925** (open, "peak day used 83% of the Groq daily budget"), **#341** (verify-production gate). 12-15 is a complete day here; the 12-15 report read 150,258 from a partial day.

### 4.4 Search demand

Query data is **16–17% of impressions**; state that beside every line.

| Theme / query (W, `gsc-query-page.json`) | Impr | Clicks | Pos | Page that serves it | Reading |
|---|---|---|---|---|---|
| `aaj ka rashifal` | 371 | 1 | 35.4 | `/hi/rashifal` | position 30–48 on the Hindi page; **`/rashifal` sits at 7.4 on 145 impressions** while the bare query `rashifal` (367 impr, pos 28.8) is served by `/hi/rashifal` — which of two existing pages Google picks is a product question |
| `jupiter in 10th house` / `guru in 10th house` / `jupiter 10th house` | 326 / 127 / 74 | 1 / 0 / 0 | 7.8 / 8.2 / 8.6 | `/learn/jupiter-in-10th-house-career/` | band, 527 impressions at ≤ 8.6, 1 click |
| `sun debilitated in which sign` (+ variant) | 126 + 60 | 1 + 0 | 7.0 / 5.8 | `/learn/debilitated-sun-career/` | #835's miss: demand is real, clicks are not following |
| `rahu mahadasha ketu antardasha` (+ effects) | 108 + 50 | 2 + 2 | 8.6 / 8.1 | `/learn/rahu-mahadasha-ketu-antardasha/` | page lost ground, §5 |
| `which mahadasha is best for career` | 73 | 0 | 8.5 | **`/learn/rahu-mahadasha-career-problems/`** — not `/learn/vimshottari-dasha-explained/`, the page #1072 wrote it for | #1898's finding repeated: the query is served by a different page |
| `7th house lord saturn in 12th house spouse` and its variants | 79, 49, 37 … | 0–2 | 8.2–9.1 | `/learn/7th-lord-placement-marriage-guide/` | band, many long-tail variants, low clicks |
| `sade sati` family (`comes after how many years`, `next sade sati`, `periods`, `2nd sade sati in life`, …) | 15–29 each | 0–1 | 21–66 | `/learn/sade-sati/` | page average 11.9 vs 6.6; #1809's "how often" H2 shipped 12-11, effect not yet scoreable (#1748, 2027-01-11) |
| `bhagya chart` | 52 | 4 | 5.3 | `/` | brand-adjacent |
| `yes` (non-topical) | 67 | 0 | 3.4 | `/learn/gochar-2026-planetary-transits/` | not demand; the 16% view cannot net it out of that page's 5,729 impressions |

**Queries with no page:** not determinable. Every row of `gsc-query-page.json` has a serving page by construction; a query with demand and no matching page would appear only as a query served by an off-topic page. The scan above found none that is clearly off-topic besides the two named; 83% of impressions are anonymised.

### 4.5 Content opportunities (dates from `festival_registry.py`, read this run)

| Festival | Date | Existing page | Index state (`index-status.json`, 2026-12-16T04:35Z) |
|---|---|---|---|
| Gita Jayanti (Mokshada Ekadashi) | **2026-12-20** (4 days) | `/learn/gita-jayanti-2026/` | **URL is unknown to Google**, never crawled |
| Dattatreya Jayanti (Margashirsha Purnima) | **2026-12-23** (7 days) | `/learn/dattatreya-jayanti-2026/` | **URL is unknown to Google**, never crawled |
| Makar Sankranti and Pongal | **2027-01-15** (30 days) | `/learn/makar-sankranti-2027/` (covers both; there is no separate Pongal page) | Discovered – currently not indexed, never crawled |
| Vasant Panchami | **2027-02-11** (57 days) | `/learn/vasant-panchami-2027/` | **Submitted and indexed**, last crawl 2026-12-12T18:57Z |
| Maha Shivratri | 2027-03-06 | `/learn/maha-shivratri-2027/` | outside the 6–8 week window |

The time-bound pages for the next 30 days exist; **none of the first three has ever been crawled**, and the first two festivals fall before the homepage strip (#1905) can be recrawled and scored. Those two are likely to pass unseen by search this year. Demand for them is not in the 16% query view (zero rows read). **Annual pages whose year is ending:** `gochar-2026-planetary-transits` (5,729 impressions, position 4.0, the largest page) is year-bound; its successor `gochar-2027-planetary-transits` is indexed (crawled 2026-12-13, 7 impressions in W). Festivals other than the registry's cannot be named from it (it lists no Lohri, Pausha Putrada Ekadashi or Mauni Amavasya), so none are claimed here.

### 4.6 Index status (`index-status.json`, 232 of 232 inspected, 0 errors)

| State | Count |
|---|---|
| Submitted and indexed | 188 |
| Crawled – currently not indexed | 22 |
| URL is unknown to Google | 18 |
| Discovered – currently not indexed | 4 |
| **Changed after Google's last crawl (`stale`)** | **153** (66%) |
| canonical mismatch / blocked | 0 / 0 |

Ranked by value: `request_indexing` (10 rows) leads with `/learn/vivah-muhurat-2027/` (crawled-not-indexed, 42 → 0 impressions, last crawl 2026-10-01, changed 2026-12-15) and five "2027" pages Google has never seen (`devshayani-ekadashi-2027`, `diwali-2027`, `ganesh-chaturthi-2027`, `ganga-dussehra-2027`, …). `/muhurat` is **Discovered – currently not indexed** and `/dasha` is **unknown to Google** (#1714 open). The homepage's last crawl is 2026-12-15T13:10Z, before #1906 shipped, so it is stale by design today.

### 4.7 The five exports wired 2026-12-08

| Export | Present | What it shows (W) |
|---|---|---|
| `gsc-query-page.json` (#1432) | yes, 17% coverage | §4.4 |
| `gsc-page-daily.json` (#953) | yes, 127 pages, 100% | used for §5; shows the 12-11 `/hi/rashifal` step and the Rahu page's daily |
| `ga4-page-locations.json` (#1237) | yes | 483 of 5,331 events (9.1%) carry a query string. Watched: **`q` 151 events, all `/ask`** (144 + 7, 114 distinct locations) — the visitor's question; **`city` 28** (26 `/panchang`); **`email` 1**; `token` 0. Window starts before #1773 (12-09) so it is not an effect of that fix. A zero proves a fix only for a window that starts after its deploy |
| `ga4-journeys.json` (#1534) | yes | §4.2; `tool`/`event_type`/`mode` splits unavailable (HTTP 400, unregistered, **#1834 owner step**) |
| `ga4-cohorts.json` (#1364) | yes (W only) | §4.1: ≥ 157 of 403 Direct sessions flagged automated |

The five exports exist this run, so #1237, #1432, #1437, #1448, #953, #1364 and #1534 look deliverable on the data side; I cannot close them (project-manager's act) and did not verify the workflow wiring.

---

## 5. Decay and CTR outliers

| Page | Impr W | Impr P | Clicks W | Clicks P | Pos W | Pos P | Reading |
|---|---|---|---|---|---|---|---|
| `/learn/rahu-mahadasha-ketu-antardasha/` | 1,486 | 3,977 | 29 | 67 | 7.4 | 6.4 | **−62.6% impressions, −56.7% clicks.** Daily (`gsc-page-daily.json`): 3–11 impressions/day on 11-16 → 11-19, then mostly 52–80/day from 11-20 to 12-13 (mean about 61; dips of 15 on 12-03 and 39 on 12-04); P averaged about 142/day. The drop starts 11-15/16, **the same days as three edits to the page** (11-14, 11-15, 11-16 #1075) — cause not separable. Open: #1791 |
| `/learn/sade-sati/` | 2,249 | 2,118 | 16 | 14 | **11.9** | 6.6 | Impressions flat; **position fell 5.3**. Daily: 5.6–6.7 until 11-20, 6.9–9.0 on 11-21 → 11-26, **15.0 / 24.5 / 25.8 / 31.4 on 11-27 → 11-30**, back to 10.7 on 12-01, **6.2 on 12-11** (the day #1809 shipped), 8.0 and 7.2 on 12-12 and 12-13. The average hides a four-day excursion. #1748 open and pending |
| `/learn/debilitated-sun-career/` | 1,874 | 2,824 | 17 | 17 | 6.4 | 6.6 | −33.6% impressions at the same clicks; position about the same. Fewer impressions, not a worse position |
| `/learn/vimshottari-dasha-explained/` | 414 | 373 | 4 | 3 | **11.2** | 7.2 | position down 4.0; the "best mahadasha for career" intent is served by another page (§4.4) |
| `/learn/kaal-sarp-dosh/` | 192 | 145 | 1 | 3 | 8.5 | 5.4 | position down 3.1; small sample |
| `/hi/rashifal` | 1,191 | 14 | 10 | 0 | 33.5 | 9.4 | not decay: **new impressions at position ~30–35 from 2026-12-11** (347, 358, 306 impressions on 12-11/12/13; ≤ 19 a day before). It also dilutes the **site-wide GSC average position**: 6.0–7.6 through 12-10 (8.3–9.4 on 11-28 → 11-30, the sade-sati excursion), then **11.2 / 10.2 / 10.6** on 12-11 → 12-13. No code touched `/hi/rashifal` in W (`git log`); cause of Google's change unknown |

**CTR outliers** (band median 1.06%, pages with ≥ 500 impressions and CTR ≤ 0.6 × median):

| Page | Impr | Clicks | CTR | Pos |
|---|---|---|---|---|
| `/learn/rahu-in-vedic-astrology/` | 791 | 4 | 0.51% | 8.5 |

**Low CTR at a good position (not in the band list):** `gochar-2026` 5,729 impr, position **4.0**, CTR **0.40%** (23 clicks) — part of its impressions are the non-topical query "yes". `planets-in-7th-house-marriage` 2,462 impr, 6.6, 0.69%. `sade-sati` 0.71% at 11.9. `debilitated-sun-career` 0.91% at 6.4. These are title/meta-description candidates, not content ones (#1600 and #1634 are the open scores for two of them).

---

## 6. Measurement gaps (this report vs `measurements/2026-12-13.md`, `2026-12-14.md`, `2026-12-15.md`)

| Gap | In all three prior reports? | Open issue | Action |
|---|---|---|---|
| Per-tool funnel (`tool`, `event_type`, `mode` unregistered; owner step) | yes | **#1834** open | covered |
| Direct net of automation vs P | yes | #1364 open; the W cohort file now exists, **no P-window cohort file** | covered; the W half is read in §4.1 |
| Broken page vs bad-intent for short-stay pages | yes | #1638 was closed per the 12-15 report | partly answered in §4.2: Direct short-stays classed bad-intent (same page engages Organic); Organic short-stay at ≤ 4 sessions stays unclassed; first-screen visibility still unmeasured, **not filed again** |
| `kundli_generated` vs server fresh generations | yes | #1272 closed, #1068 pending | covered; not computable again (GA4 window starts before 2026-11-24) |
| Seasonal vs structural growth | yes | none | **not filed:** no work item can produce a year-earlier window |
| Whether `city=` events are residue or an incomplete #1066 fix | yes (12-13, 12-14, 12-15 asked for this day) | #1771 (pending 2027-01-09) | **answered as far as the export allows** (§2): cannot split at 12-09; the settling window is already scheduled |
| What produced the 12-15 token peak | 12-15 only | #925 | the day is now complete: 172,741 measured vs 21,083 counted; the 8× disagreement between two counters is new and below the three-report bar |
| `/hi/rashifal` step persisting | 12-14, 12-15 | none | **three days now** (12-11 → 12-13); not a gap, a stated observation (§5) |
| Demand for Gita / Dattatreya Jayanti | yes | #1749 open | covered; the 16% query view shows none |

**Issues filed this run: 1 — #1912** (newsletter form has no `method`; the one GA4 `email=` event matches its field names). It was not a repeated gap; it came from scoring #1093. No gap in all three reports lacked an open issue.

---

## 7. What I could not determine

| Item | The one measurement that settles it |
|---|---|
| Which single band query reached the top 5 | not available: 84% of W impressions are hidden by Google |
| Whether the 28 `city=` and 151 `q=` events are residue or a live leak | a `--page-locations` window starting after 2026-12-09 (first clean 28-day: 12-10 → 2027-01-06, readable 2027-01-09; `--days 7` is readable from 12-19) |
| Why `analytics.js` did not strip the one `email=` event | a dated, event-named export; the form attribute removes the cause regardless (#1912) |
| Whether Direct growth is positive net of automation | a P-window `ga4-cohorts.json` |
| Whether the 12-11 `/hi/rashifal` step persists past three days | two more days of `gsc-page-daily.json` |
| Why `peak_day_tokens` (21,083) and `peak_day_measured_tokens` (172,741) disagree for 2026-12-15 | the script that writes `llm-usage.json` (not read here) |
| Seasonal share of the +52.8% impression growth | a year-earlier window; none exists |
| Whether the Rahu page's fall is the three edits or Google | the query-level view of 11-14 → 11-20 (82% hidden); #1075's clean window (2026-12-17) |
| Per-tool funnel | register `tool`, `event_type`, `mode` in GA4 Admin (#1834, owner step) |
| Whether #1809 moved sade-sati | #1748's own window, readable 2027-01-11 |
| First-screen visibility per short-stay page | an event that fires on first paint of the answer block; `scroll` is depth only |

---

## 8. Actions taken this run

| Action | Where |
|---|---|
| Scored **#1066** (MISS, cause not separable) | comment on #1066 |
| Scored **#1093** (MISS by 1 event; fix held on `/unsubscribe`) | comment on #1093 |
| Posted pending note, scoreable 2027-01-11 | #1905 |
| Posted pending note, scoreable 2027-01-15 | #1898 |
| Filed **#1912** — newsletter form lacks `method=`, one GA4 `email=` event | new issue, Evidence Block included |
| Wrote 27 timer lines | `/tmp/analyst-timers.txt` |
| Wrote this report | `/tmp/report.md` |

Nothing was edited in code, templates, content or `BACKLOG.md`. One inference to check: in the #1898 note I attribute the rise from 111 to 153 stale pages to the 12-15 and 12-16 template edits, which fits the `changed_at` values read (many rows at 2026-12-15T18:38Z, the #1902 commit) but is not separately measured.
