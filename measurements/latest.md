# Analyst report — 2026-12-09

**Window `W` = 2026-11-09 → 2026-12-06** (28 days, last 3 excluded; GSC lags 2–3 days, GA4 24–48 h). **Previous window `P` = 2026-10-12 → 2026-11-08.** Every number below was read from the files named in the run prompt, this run. Read-only on code; I wrote issue comments and filed one issue (section 9).

| export | coverage | truncated | note |
|---|---|---|---|
| `gsc-all.json`, `gsc-band.json`, `gsc-trend-page.json`, `gsc-page-daily.json`, `gsc-daily.json` (page / date mode) | 100% of 39,050 impressions | no | band prints 93 rows = **69%** (27,026 impressions) of them |
| `gsc-query-page.json`, `gsc-trend-query.json` (query mode) | **15%** of 39,050 impressions (5,745) | no | Google withholds anonymised queries; **never conclude about the whole band from it** |
| `ga4.json`, `ga4-trend.json`, `ga4-events.json`, `ga4-journeys.json` | 100% of 1,022 sessions / 5,504 events | no | |
| `ga4-cohorts.json` | 101% (a session can sit in two rows) | no | top 50 of 143 cohorts listed |
| `ga4-page-locations.json` | 100% of 5,504 events | no | events, not pageviews |
| `ga4-daily.json` | 28 of 28 days with traffic | – | daily rows sum to **1,025** vs 1,022 in `ga4.json` (0.3%, same gap as every run; not filed, changes no conclusion) |
| `index-status.json` (generated 2026-12-09T05:44Z) | 216 of 216 sitemap URLs inspected | – | |
| `gsc-discover.json` | – | – | **0 clicks, 0 impressions on all 28 days**; Discover is not a source this window |

---

## 1. The 6–20 position band against OBJECTIVE.md

OBJECTIVE.md: *"Move the 6–20 position band into the top 5 on the ten highest-impression queries."* The ten highest-impression **queries** are not determinable (15% coverage; the objective's wording is about queries). What can be said is about **pages** (100% coverage) and about the visible queries.

| W 2026-11-09 → 12-06, `dimension: page` | value |
|---|---|
| Pages at position 6–20 | **93 pages, 27,026 impressions, 371 clicks (1.37%)** — 69% of the site's impressions |
| Of those, at position ≤ 10 | 80 |
| Median CTR of band pages with ≥ 200 impressions | **1.27%** (the comparison base for outliers below) |
| `/learn/*` share of all page-row impressions | **36,067 of 39,178 = 92.1%** |

**The ten highest-impression pages and where they sit (W):**

| # | page | impr | clicks | position | in top 5? |
|---|---|---|---|---|---|
| 1 | `/learn/gochar-2026-planetary-transits/` | 5,610 | 31 | 4.3 | **yes** (only one of ten) |
| 2 | `/learn/7th-lord-placement-marriage-guide/` | 3,232 | 42 | 6.9 | no |
| 3 | `/learn/jupiter-in-10th-house-career/` | 3,201 | 41 | 6.8 | no |
| 4 | `/learn/planets-in-7th-house-marriage/` | 2,240 | 19 | 6.6 | no |
| 5 | `/learn/debilitated-sun-career/` | 2,224 | 16 | 6.3 | no |
| 6 | `/learn/sade-sati/` | 2,143 | 18 | 11.8 | no |
| 7 | `/learn/rahu-mahadasha-ketu-antardasha/` | 2,008 | 40 | 7.0 | no |
| 8 | `/learn/career-during-sade-sati/` | 1,507 | 35 | 5.4 | no (0.4 away) |
| 9 | `/learn/panch-mahapurush-yoga/` | 1,255 | 15 | 7.9 | no |
| 10 | `/learn/rahu-mahadasha-career-problems/` | 1,158 | 16 | 6.0 | no |

**Top band opportunities by `impressions × achievable CTR gain`** (from `gsc-band.json`, W; page-mode position is the page's average across its queries, not any one query's):

| page | impr | clicks | CTR | pos | opportunity |
|---|---|---|---|---|---|
| `/learn/7th-lord-placement-marriage-guide/` | 3,232 | 42 | 1.30% | 6.9 | 151.9 |
| `/learn/jupiter-in-10th-house-career/` | 3,201 | 41 | 1.28% | 6.8 | 151.1 |
| `/learn/debilitated-sun-career/` | 2,224 | 16 | 0.72% | 6.3 | 117.4 |
| `/learn/planets-in-7th-house-marriage/` | 2,240 | 19 | 0.85% | 6.6 | 115.4 |
| `/learn/sade-sati/` | 2,143 | 18 | 0.84% | 11.8 | 110.6 |
| `/learn/rahu-mahadasha-ketu-antardasha/` | 2,008 | 40 | 1.99% | 7.0 | 80.5 |
| `/learn/panch-mahapurush-yoga/` | 1,255 | 15 | 1.20% | 7.9 | 60.3 |
| `/learn/saturn-in-10th-house-career/` | 999 | 18 | 1.80% | 6.7 | 41.9 |
| `/muhurat/griha-pravesh` | 1,062 | 37 | 3.48% | 6.8 | 26.7 |

**CTR outliers** (band pages, ≥ 200 impressions, position ≤ 8.5, CTR under 0.8% against the 1.27% median):

| page | impr | clicks | CTR | pos |
|---|---|---|---|---|
| `/learn/debilitated-sun-career/` | 2,224 | 16 | 0.72% | 6.3 |
| `/learn/mangal-mars-in-vedic-astrology/` | 731 | 4 | 0.55% | 7.8 |
| `/learn/rahu-in-vedic-astrology/` | 655 | 1 | 0.15% | 8.3 |
| `/learn/shukra-venus-in-vedic-astrology/` | 485 | 2 | 0.41% | 6.2 |
| `/learn/guru-jupiter-in-vedic-astrology/` | 309 | 0 | 0.00% | 7.3 |

The last four are covered by #1637 (pending, scoreable 2027-01-01). `debilitated-sun-career` is #835's page (pending, 2026-12-14).

**Visible top queries** (`gsc-query-page.json`, **15% coverage, not the top ten**): "jupiter in 10th house" 251 impr, pos 8.4; "sun debilitated in which sign" 190, pos 6.5; "rahu mahadasha ketu antardasha" 184, pos 6.2; "guru in 10th house" 111, pos 8.4; "sun is debilitated in which sign" 79, pos 4.6 (the only one of these in the top 5); "which mahadasha is best for career" 70, pos 8.3; "sun debilitation degree" 57, pos 6.5. The query `yes` has 96 impressions at pos 3.6 on the gochar-2026 page with 0 clicks: it is noise that lifts that page's impressions and drags its CTR.

---

## 2. Scores — issues closed in the last 45 days (since 2026-10-25) with a `thesis:` and a `metric:`

Scoring rule applied: a window is clean when `today − 31` (2026-11-08) is on or after the deploy. **No issue became newly clean this run.** Nothing was scored; three new "pending" notes were posted, and the timers are in `/tmp/analyst-timers.txt` (26 lines).

**Already scored once** (earlier runs; not re-posted):

| issue | verdict | where |
|---|---|---|
| #685 `/learn/sade-sati/` title | INCONCLUSIVE by its own rule, not a pass | scored 2026-12-04 |
| #508 `/matching` title | INCONCLUSIVE — the ranking gain it started from is gone | scored 2026-12-04 |
| #518 learn → tool routes | **MISS** on the secondary target, primary click metric unmeasured | scored 2026-12-07 |

**Misses and warnings visible now, stated as plainly as hits:**

| item | what the files show | status |
|---|---|---|
| **#518 / the routes to a tool** | Of the five highest-impression pages — gochar-2026 (45 sessions), 7th-lord (58), jupiter-in-10th (53), planets-in-7th (29), debilitated-sun (24) — **209 sessions in W fired none of the nine tracked events** (all five are absent from the 23 landings in `ga4-journeys.json`, which is keyed on the landing without its query string; not one of the 32 `cta_click` events has a `from_path` on them, `ga4-events.json`). Learn landings overall: 740 sessions (72.4% of 1,022), **24 sessions with a `cta_click` (3.2%)**, **21 with `kundli_generated` (2.8%)**; landing `/` exactly: 51 sessions, **12 with `kundli_generated` (23.5%)**. Sessions are not additive across events. | not a new score; #1638 is open on this |
| **#1075** rahu-mahadasha-ketu-antardasha | page impressions 3,507 → 2,008 (−42.7%), clicks 50 → 40, position 6.5 → 7.0 (`gsc-trend-page.json`). Per day (`gsc-page-daily.json`) the page ran 138–173 a day to 11-14, **58 on 11-15, 11 on 11-16, 3–5 on 11-17 → 11-19**, then 54–80 a day. The fall **starts the day before** #1075's deploy (2026-11-16 04:15Z), so it is not the ship; the head query's impressions halved (365 → 184) while its position improved (7.8 → 6.2). | pending 2026-12-17 |
| **#1430** impressions guard | 7th-lord + planets-in-7th carry 5,472 impressions in W against the 3,008 the issue started from: the "within ±15%" guard is already broken, and #1634 (2026-12-01) edits the same two pages inside the clean window | pending note posted today, 2026-12-25 |
| **#1600** early read | CTR 0.68% (25/3,684, 20 days before) → **0.33% (6/1,811, 7 days after)**; weighted position 4.36 → 4.09. 6 clicks, Google crawled 2026-11-30 (after the change). Not a score; the bar is ≥ 1.5%. | pending note posted today, 2026-12-30 |
| **#1017 / #1322 / #1325 / #1336** | `/muhurat/griha-pravesh` position 6.8 in W against the 5.0 bar (best day since 11-22: 5.4); **Google last crawled it 2026-11-08, before every slice** (`index-status.json`, `stale_in_index: true`) | pending, 12-22 and 12-26 |
| **#1072** | the query it targets is served by a different page (`rahu-mahadasha-career-problems`), so the edited page may show zero rows | note posted today |

**Pending, one note each, timers set** (deploy + 31 days unless the issue fixes its own window):

| issue | deploy (merge, UTC) | scoreable from | note |
|---|---|---|---|
| #528 `/ask` q out of URL | 2026-11-09 00:53 | 2026-12-10 (tomorrow) | landing metric; **see #1771** — the event-level export disagrees |
| #735 `/admin/*` out of GA4 | – | 2026-12-12 | `admin_sessions`: 2 total, **both on 2026-11-09, 0 on every day from 2026-11-12** |
| #835 debilitated-sun lede | 2026-11-13 00:29 | 2026-12-14 | |
| #1066, #1093 query strings out of page_location | 2026-11-15 | 2026-12-16 | this run's `ga4-page-locations.json` window starts 6 days before them; cannot score (comment on #1237) |
| #1073, #1075 | 2026-11-16 | 2026-12-17 | |
| #1071, #1072, #1175 | 2026-11-17 | 2026-12-18 | |
| #1068 kundli ratio | 2026-11-17 | 2026-12-18 | ratio **not computable** again, see section 5 |
| #1067, #1070, #1074, #1229 | timers already set | 2026-12-17 / 12-18 / 12-25 / 12-19 | analytics and SEO-title items; not read this run |
| #1322, #1325, #1336 | 2026-11-21 | 2026-12-22 | |
| #1430 (**new note**) | 2026-11-24 10:12 | 2026-12-25 | |
| #1017 (**new note**) | last slice 2026-11-25 14:10 | 2026-12-26 | |
| #1600 (**new note**) | 2026-11-29 05:11 | 2026-12-30 | |
| #1606 | 2026-11-29 12:44 | 2026-12-30 | |
| #1634, #1637 | 2026-12-01 | 2027-01-01 | |
| #1639 | 2026-12-01 14:07 | 2027-01-31 (issue's own window 2027-01-01 → 01-28) | |
| #1690 | 2026-12-04 09:33 | 2027-01-31 | |

**Not scored by GA4/GSC, and why:** #1546 (redirecting hrefs 20 → 0: a count of rendered links, merged 2026-11-27; its thesis about crawl budget has no GA4/GSC reading), #1341 (a render check on five event types), #1758 (copy removal for sourcing).

**The other 152 closed issues in the window that carry a `thesis:` line** are grounding, correctness, privacy, infrastructure or analytics-instrumentation fixes, and their metrics are not GA4/GSC measures. I did not post on them. How I found them: closed issues since 2026-10-25 (412 listed), excluding `QA follow-up:` titles, with both a `thesis` and a `metric` line or heading (206), minus those that already carry an analyst note or timer (54). **I scored on titles for this last cut, not by reading every body**, so one traffic-facing issue with an unusual title could be in that 152.

---

## 3. Confounds

| confound | what was measured |
|---|---|
| **Concurrent ships** (`git log origin/main --since=2026-11-09`) | 592 commits, **344 that are not report/measurement commits**; **244** touch `src/astro_ai/`; **85** touch `/learn` templates or `learn_registry.py`. So no page-level move in W can be credited to one ship without the per-day split. Only a per-page-per-day view (`gsc-page-daily.json`) can separate them, and only for pages whose deploy day is known. |
| **Seasonality** | `gochar-2026-planetary-transits` is a transit-year page: 953 → 5,610 impressions (+4,657, 27.6% of the whole site's +16,900) and it **loses relevance after 2026-12-31**. Festival pages are calendar-driven. No year-earlier window exists. |
| **Google-side gaps** | site impressions fall to 908, 811, 798, 815 on 2026-11-16 → 11-19 (against ~1,300 the week before), and `7th-lord` (16, none, 4, 1, 1) and `rahu-mahadasha-ketu` (58, 11, 4, 5, 3) collapse on the same days. This starts before the 11-16 deploys, so it is not them, and the cause is not determinable. |
| **A transient position drop** | `/learn/sade-sati/` ran position **15.0, 24.5, 25.8, 31.4 on 2026-11-27 → 11-30**, then 10.7 on 12-01. That one page explains the site-level position drift on those days (daily position 6.9 on 11-27, 8.8, 8.3, 9.4 on 11-30). Earlier reports asked whether the 2026-11-03 title edit caused or masked the fall: the per-day series shows the page at 5.6–7.3 through 11-20, 6.9–9.0 on 11-21 → 11-26, then the crash, so it is a late-November event, not an onset at the title. A copy edit merged 2026-11-26 (#1511); `index-status.json` puts Google's last crawl of the page at 2026-11-20, so I cannot say the edit was seen. |
| **Page reachability** | `/health` and `verify-production`: 29 of 30 recent runs succeeded; the one failure was 2026-12-08T20:24:39Z (workflow_dispatch, head `0872bf36`), followed by successes at 20:25, 20:58 and 23:11 on later SHAs. The log I read showed the generic script text, not which error branch fired, so I cannot say what failed. HTTP 5xx: **0 in 5 of 7 recorded days** (`llm-usage.json`), 2 days unrecorded. |
| **Non-reader traffic** | 30.7% of Direct sessions are in two zero-engagement cohorts (section 4.1); Direct growth is not user growth. |
| **Sample size** | band pages with < 200 impressions and any per-page CTR from fewer than 10 clicks are noise and are not ranked above. |

---

## 4. The owner's levers

### 4.1 Growth — W against P

| metric | W | P | change |
|---|---|---|---|
| GA4 sessions | 1,022 | 624 | **+63.8%** |
| active users | 858 | 502 | +70.9% |
| new users | 852 | 492 | +73.2% |
| engaged sessions | 413 | 271 | +52.4% |
| engaged rate | 40.4% | 43.4% | −3.0 pp |
| engagement seconds per session | 101.5 | 101.5 | flat |
| GSC impressions (sum of page rows) | 39,050 | 22,150 | +76.3% |
| GSC clicks | 539 | 267 | **+101.9%** |
| GSC CTR | 1.38% | 1.21% | +0.17 pp |
| returning share (user-days, both windows `status ok`, ≥ 50 user-days) | **9.6%** (90 of 940) | 14.6% (84 of 577) | **−5.0 pp: down** |

`ga4-daily.json` gives 10.0% for W (a different denominator: it excludes `(not set)`); I quote the trend file for the window-to-window call.

**By channel (`ga4-trend.json`, sessions / engaged sessions):**

| channel | W | P | change |
|---|---|---|---|
| Organic Search | 668 / 374 | 337 / 185 | **+98.2% / +102.2%** |
| Direct | 349 / 38 | 270 / 77 | +29.3% / **−50.6%** |
| AI Assistant | 5 / 1 | 12 / 8 | −58.3% / −87.5% |
| Unassigned | 0 / 0 | 5 / 1 | gone |

**All of the growth in engaged sessions is Organic Search (+189); Direct engaged sessions fell by 39.** The non-reader share, from `ga4-cohorts.json`: Direct 349 sessions at 10.9% engaged; **107 (30.7%) sit in two cohorts of ≥ 20 sessions at 0% engagement** — Chrome / desktop / Singapore **82 sessions, 0 engaged, 0 s**, and Android WebView / mobile / China **25 sessions, 0 engaged**. A lower bound: 170 further Direct sessions are in cohorts under 20 and not judged. Organic has 0 flagged cohorts. "Flagged" is not "proven bot". Posted on #1364.

**Which pages drive the change (`gsc-trend-page.json`, impressions P → W, clicks P → W):**

| page | impr | clicks | position |
|---|---|---|---|
| gochar-2026 | 953 → 5,610 | 12 → 31 | 6.2 → 4.3 |
| 7th-lord-placement-marriage-guide | 1,199 → 3,232 | 13 → 42 | 7.3 → 6.9 |
| jupiter-in-10th-house-career | 1,493 → 3,201 | 13 → 41 | 6.9 → 6.8 |
| planets-in-7th-house-marriage | 778 → 2,240 | 8 → 19 | 5.9 → 6.6 |
| `/muhurat/griha-pravesh` | 171 → 1,062 | 12 → 37 | 5.8 → 6.8 |
| saturn-in-10th-house-career | 200 → 999 | 2 → 18 | 8.4 → 6.7 |

These six are **+11,550 of the +16,900 impressions (68.3%)**. **Seasonal vs structural:** the gochar-2026 share (27.6%) is seasonal by construction; the rest I cannot call structural or seasonal, because there is no year-earlier window (the site has under a year of data). Pages that lost ground: rahu-mahadasha-ketu (−1,499), `/learn/pushya-nakshatra/` 168 → 0, `/learn/jupiter-remedies/` 55 → 0, `/learn/santan-prapti-children-in-kundli/` 27 → 0, `/matching` 151 → 117 at position 6.7 → 10.7, `/learn/sade-sati/` position 6.6 → 11.8 (see the transient above). 27 pages are new this window; 42 are gone (452 impressions in P).

**Weekly shape (`gsc-daily.json`, `ga4-daily.json`):**

| week | GSC impressions | GSC clicks | GA4 sessions | GA4 active users (summed daily) |
|---|---|---|---|---|
| 11-09 → 11-15 | 9,185 | 145 | 281 | 249 |
| 11-16 → 11-22 | 6,747 | 77 | 151 | 127 |
| 11-23 → 11-29 | 10,809 | 161 | 286 | 256 |
| 11-30 → 12-06 | 12,309 | 156 | 307 | 271 |

**Every day in `spikes` and `watch`** (`ga4-anomalies.json`: `spikes` is empty; `watch_omitted` 0). Rule: active users ≥ median + 10 = 42 (median 32). Checked against `gsc-discover.json` (0 on every date) and `gsc-daily.json`:

| date | active users | source named by the file | automated share | search clicks / impressions that day | reading |
|---|---|---|---|---|---|
| 2026-11-15 | 51 | google / organic, landing `rahu-mahadasha-ketu-antardasha`, mostly India Chrome mobile; engaged 30%, 52.9 s | none flagged | 14 / 1,110 (below neighbours) | real readers per GA4; **not explained by GSC or Discover**, cause undetermined |
| 2026-11-28 | 48 | (direct), landing `/matching`, mostly **Chrome desktop Singapore** | **20 of 41 sessions zero engagement** (Singapore 17, China 3) | 16 / 1,475 | **automated, not growth** |
| 2026-12-02 | 43 | google / organic, landing `7th-lord-placement-marriage-guide` | **16 of 41 zero engagement** (Singapore 6, India Safari 4, China 3) | 29 / 1,717 | mixed |
| 2026-12-05 | 62 (window peak) | google / organic, landing `jupiter-in-10th-house-career` | **15 of 45 zero engagement** (Singapore 8, Indonesia 3, Vietnam 2) | 29 / 1,918 | mixed; search impressions are the second-highest day, so the real part is search |
| 2026-12-06 | 52 | google / organic, landing `saturn-in-10th-house-career`; engaged 37%, 93.6 s | none flagged | 27 / 1,970 (highest day) | real readers |

**The 2026-11-23 click spike** (36 clicks on 1,260 impressions): `gsc-page-daily.json` puts it on **19 pages, none above 4 clicks** (jupiter-in-10th 4, griha-pravesh 4, sun-mahadasha 4, chronic-health 3). It is not one page or one query. GA4 shows 42 sessions that day, not a spike.

**`admin_sessions`:** 2 in W, **both on 2026-11-09**; **0 on every day from 2026-11-12**. No internal-traffic leak (#735).

### 4.2 Where time is spent (`verify-first.json`, `ga4.json`; W)

| page | sessions | engaged | rate | avg engagement | impr | clicks | pos |
|---|---|---|---|---|---|---|---|
| `/muhurat/griha-pravesh` | 47 | 41 | **87%** | 94 s | 1,062 | 37 | 6.8 |
| `/` | 58 | 32 | 55% | **241 s** | 256 | 15 | 5.9 |
| rahu-mahadasha-ketu-antardasha | 54 | 29 | 54% | 128 s | 2,009 | 40 | 7.0 |
| jupiter-in-10th-house-career | 53 | 24 | 45% | 62 s | 3,201 | 41 | 6.8 |
| 7th-lord-placement-marriage-guide | 58 | 23 | 40% | 70 s | 3,232 | 42 | 6.9 |
| 10th-lord-in-6th-house-career | 36 | 21 | 58% | 144 s | 764 | 28 | 7.1 |
| career-during-sade-sati | 34 | 17 | 50% | 232 s | 1,507 | 35 | 5.4 |
| **gochar-2026-planetary-transits** | 45 | 15 | **33%** | **33 s** | **5,610** | 31 | 4.3 |
| debilitated-sun-career | 24 | 14 | 58% | 116 s | 2,224 | 16 | 6.3 |
| sade-sati | 26 | 13 | 50% | 196 s | 2,143 | 18 | 11.8 |

The page with the most impressions is the page with the shortest stay. Of its 45 sessions, 25 are Organic (12 engaged, 48%), 14 are Direct on the bare URL (1 engaged) and 6 are Direct on `?hl=` variants (2 engaged).

**Short-stay landings classed from their events (`ga4-journeys.json`, `ga4.json` by channel):**

| landing (W) | sessions | engaged | events from it | class |
|---|---|---|---|---|
| `/learn/planets-in-7th-house-marriage/` | 29 | 7 | **none** | Organic 18 sessions, 7 engaged, 61% bounce, page works; **Direct 11 sessions (2 of them with in-app-browser parameters), 0 engaged, ~14 s total**: non-reader traffic, not a broken page |
| `/learn/sun-mahadasha/` | 17 | 6 | **none** | 16 are Organic, 37.5% engaged, 62.5% bounce, 15 s average: rendered and read by some; cannot split further without an event |
| `/matching` | 14 | 2 | `matching_completed` 1 session, `tool_submitted` 1 | **Direct 10 sessions, 0 engaged, 11 s**: non-reader; page works (a completion exists) |
| `/learn/gochar-2026-planetary-transits/` | 45 | 15 | **none** | informational / bad-intent for the tool; 20 of 45 sessions are Direct with 3 engaged; not broken (12 of 25 Organic sessions engaged) |
| `/learn/gochar-2027-planetary-transits/` | 11 | 1 | **none** | 9 Direct, 0 engaged, 0 s; 2 AI Assistant; **0 impressions** — all the traffic is non-search |

### 4.3 Errors

| source | reading |
|---|---|
| LLM fallbacks (`llm-usage.json`, 7 days to 2026-12-09) | **0**, no fallback reasons |
| HTTP 5xx | **0 in 5 of 7 recorded days**; 2 days not recorded |
| Calls / cache | 142 calls, 77 hits (54%); `natal` 69 calls, 68% hit, 6,680 tokens/call (22 measured); **`ask` 36 calls, 0% hit, 2,010 tokens/call**; `rashifal` 28/28 hit; `yearly` 4, `monthly` 2, `dasha_deep_dive` 2, `today` 1 |
| Tokens | 247,307 in / 48,225 out in 7 days. The file reports `peak_day_tokens` 23,872 and `peak_day_measured_tokens` **137,884** (both 2026-12-04). I cannot say which model's 8,000 TPM / daily bucket that landed on (no per-model split); 137,884 would be 69% of the 200,000 TPD figure if it were one model |
| 2026-12-04 | 11 fresh kundlis that day (`kundli-submissions.json`, usual 0–4) — the likely load behind the token peak. GA4 shows 36 sessions that day, not a spike. Why 11 is not in any file |
| `tool_error` | 1 event in W (`ga4-events.json`) |
| `verify-production.yml` | see section 3 |

`ask`'s 0% hit rate is by design (a question is personal). No open issue tracks any error route, and none is warranted by these counts.

### 4.4 Search demand (partial: `gsc-query-page.json`, `gsc-trend-query.json`, **15% coverage**)

| theme | visible impressions | position | existing page | note |
|---|---|---|---|---|
| Jupiter in the 10th ("jupiter in 10th house", "guru in 10th house", "jupiter 10th house") | 251 + 111 + 56 | 8.4 / 8.4 / 9.5 | `/learn/jupiter-in-10th-house-career/` | "jupiter in 10th house" 81 → 251 impressions; position 10.3 → 8.4. #1073 (pending) |
| Debilitated Sun ("sun debilitated in which sign", "sun debilitation degree") | 190 + 79 + 57 + 36 + 32 + 31 | 4.6–9.3 | `/learn/debilitated-sun-career/` | 2 clicks across ~425 impressions of this family. #835 (pending) |
| Rahu mahadasha / Ketu antardasha | 184 + 52 + 34 + 30 | 6.1–10.7 | `/learn/rahu-mahadasha-ketu-antardasha/` | head query **365 → 184 impressions while position improved 7.8 → 6.2** |
| "which mahadasha is best for career" | 70 (27 in P) | 8.3 | **`/learn/rahu-mahadasha-career-problems/`**, not the page #1072 built | noted on #1072 |
| 7th-lord long tail ("7th house lord saturn in 12th house spouse" 41, "7th lord in 12th house love or arranged marriage" 37) | new in W | 5.6–8.3 | `/learn/7th-lord-placement-marriage-guide/` | #1634 (pending) |
| Sade Sati definitions ("sade sati comes after how many years" 29, "after how many years sade sati comes" 28, "astrology sade sati" 28, "next sade sati" 26, "sade sati periods" 25, "2nd sade sati in life" 23) | ~160 | **21.0–66.0** | `/learn/sade-sati/` | the page serves them far from page one; the page's own average is 11.8 |
| "moon gochar 2026" | 30 | 10.5 | `/learn/gochar-2026-planetary-transits/` | #1600 |
| "rashifal" / "राशिफल" / "rashi bhavishya" | 30 + 20 + 15 (Hindi) | 51 / 66.4 / 55.6 | `/hi/rashifal` | the English `/rashifal` ranks 9.2 for the same query on 9 impressions; the Hindi page is served at 51 |
| "vimshottari dasha" | 22 | 45.2 | `/learn/vimshottari-dasha-explained/` | head term, far off |
| "bhagya chart" | 40 | 5.1 | `/` | brand-adjacent, 3 clicks |

**Queries with no page:** not determinable from a 15% export. Every query shown is served by some existing page, so "no page" cannot be read from `gsc-query-page.json`; I name the existing page above and propose none.

### 4.5 Content opportunities (dates only from `festival_registry.py`, source Drik Panchang; I assert no date)

| item | date in the registry | existing page | note |
|---|---|---|---|
| Vivah Panchami | 2026-12-14 | none | 5 days out |
| Gita Jayanti | 2026-12-20 | none | 11 days out |
| Dattatreya Jayanti | 2026-12-23 | none | 14 days out |
| Makar Sankranti and Pongal | 2027-01-15 | `/learn/makar-sankranti-2027/` | **URL unknown to Google** (see 4.6) |
| Vasant Panchami | 2027-02-11 | `/learn/vasant-panchami-2027/` | **URL unknown to Google**; outside 8 weeks |
| Annual pages whose year is ending | – | `gochar-2026` (5,610 impressions, #1 page), `diwali-muhurat-2026`, `karva-chauth-2026` | the gochar-2026 successor `gochar-2027` is **Discovered – currently not indexed, 0 impressions** (#1606, 2026-12-30) |

### 4.6 Index status (`index-status.json`, 2026-12-09T05:44Z, 216 URLs)

| count | value |
|---|---|
| indexed / not indexed | **167 / 49** |
| not indexed by reason | Crawled – currently not indexed **25**; Discovered – currently not indexed **16**; URL unknown to Google **8** |
| changed after Google's last crawl (stale) | 146 |
| canonical mismatch / blocked / errors | 0 / 0 / 0 |

Ranked by value (`request_indexing`, lost demand first):

| URL | state | impressions P → W | last crawl |
|---|---|---|---|
| `/learn/pushya-nakshatra/` | Crawled – not indexed | **168 → 0** | 2026-10-29 |
| `/learn/jupiter-remedies/` | Crawled – not indexed | 55 → 0 | 2026-09-18 |
| `/learn/vivah-muhurat-2027/` | Crawled – not indexed | 48 → 2 | 2026-10-01 |
| `/learn/santan-prapti-children-in-kundli/` | Crawled – not indexed | 27 → 0 | 2026-09-18 |
| `/learn/7th-lord-placement-marriage-guide/` | indexed, **changed after last crawl** | 1,199 → 3,232 | 2026-11-23 (edit 12-01) |
| `/learn/planets-in-7th-house-marriage/` | indexed, changed after last crawl | 778 → 2,240 | 2026-11-25 (edit 12-01) |
| `/learn/gochar-2027-planetary-transits/` | Discovered – not indexed | 0 → 0 | never |
| `/learn/makar-sankranti-2027/`, `/learn/vasant-panchami-2027/` | **URL unknown to Google** | 0 → 0 | never |
| `/learn/griha-pravesh-muhurat-2026-2027/` | Crawled – not indexed | 0 → 0 | 2026-08-09 |

Requesting indexing in Search Console is a human action; it is not mine. The four pages named by #1690 are still Crawled – not indexed (its links merged 2026-12-04, too recent to read).

### 4.7 The five exports wired 2026-12-08

| export | what it shows |
|---|---|
| `gsc-query-page.json` (#1432) | 1,531 query × page rows, 15% of impressions. Used in 4.4; **it still does not name the ten highest-impression queries** |
| `gsc-page-daily.json` (#953) | scored #1600 from its deploy day (section 2); located the 11-27 → 11-30 sade-sati drop (section 3); showed the 11-23 click spike is 19 pages, not one |
| `ga4-page-locations.json` (#1237) | 452 of 5,504 events (8.2%) carry a query string. **`q` 129 events, all `/ask` (118 events over 87 locations, plus 11 over 10 with `ctx`)**; `city` 20; `email` 0; `token` 0. **None of the three fixes is scoreable from this window**: it starts before #1066/#1093 (merged 11-15) and on #801's deploy day (11-09). `q` filed as **#1771**; the `c` parameter (328 events) and in-app-browser parameters are not personal text |
| `ga4-journeys.json` (#1534) | 23 landings; used in 4.2 and in the learn → tool figures in section 2. `tool`, `event_type`, `mode` splits are **unregistered custom dimensions** in GA4 (HTTP 400), an owner step on #1070 |
| `ga4-cohorts.json` (#1364) | the Direct split in 4.1 |

**Funnel counts, W (`ga4-events.json`):** `tool_submitted` 159, `ask_answered` 108, `kundli_generated` **53**, `form_start` 40, `cta_click` 32, `muhurat_searched` 32 (since 11-18), `share` 10, `matching_completed` 7, `numerology_completed` 5, `dosha_check_completed` 4, `language_switched` 3, `subscribe_completed` **0**, `login` absent. `dasha_deep_dive_viewed` 3. Organic pages per session on learn landings: **1.81** (268 of 491 sessions engaged, 54.6%); all Organic Search 2.06.

---

## 5. Server-side kundlis (`kundli-submissions.json`, collector window 2026-11-12 → 2026-12-09, `today_partial`)

| value | |
|---|---|
| `totals.fresh_generations` | **56** over the known days (2 unknown: 11-17 and today) |
| `totals.non_probe` | 37, over the 15 `non_probe_dates` (2026-11-24 → 12-08) |
| 2026-12-04 | **11** fresh generations in one day (next highest 4) |
| GA4 `kundli_generated` (W) | 53 |

**Ratio not computable.** GA4's window is 2026-11-09 → 12-06; `non_probe_dates` starts 2026-11-24, so 15 of GA4's 28 days are outside it (and `window.from` is 2026-11-12). The verdict has not changed since the 2026-11-26 note on #1068, so nothing was re-posted. I do not promise a date. I did not divide `fresh_generations` by GA4.

---

## 6. Measurement gaps against my last three reports (2026-12-06, 12-07, 12-08)

| gap | in all three? | now | open issue |
|---|---|---|---|
| ten highest-impression queries | yes | **still a gap** — 15% coverage even with the query × page export | #1432 / #1437 open; **covered** |
| per-day page export (11-23 spike, 11-28 drift, sade-sati / matching onset) | yes | **closed this run** by `gsc-page-daily.json` (#953 still open for the wiring; the content is read) | #953 |
| GA4 `page_location` | in all three | **partly closed**: the export exists; the clean window for #1066 / #1093 starts 2026-11-16 and is scored 2026-12-16 | #1237, #1448 |
| Direct split into real and automated | yes | **partly closed**: 107 of 349 flagged, lower bound | #1364, #1638 |
| landing × event (#518's click metric) | yes | **closed** by `ga4-journeys.json`; custom-dimension splits still unregistered | #1534, #1070 |
| GA4 vs server-side kundli ratio | yes | still not computable | #1272 open, #1068 note |
| GA4 daily vs `ga4.json` sessions | yes (1,025 vs 1,022 now) | 0.3%, unexplained | none — **not filed**, changes no conclusion |
| `login` and `subscribe_completed` absent in W | 12-07, 12-08 and now | `subscribe_completed` is 0 (a measurement), `login` absent | #1229, window closes 2026-12-19 |
| 5xx per route | no | 5 of 7 days recorded | not in all three |
| causes of the 11-15 → 11-19 impressions gap and the 12-04 token peak / 11 kundlis | new | **cause not determinable from any export** | none; see section 8 |

**Every gap that repeats has an open issue. No gap issue was filed.** One finding issue was filed (#1771, section 9).

---

## 7. Findings that need action

| # | finding | evidence | where |
|---|---|---|---|
| 1 | **A visitor's /ask question may still reach GA4** after #801 | `ga4-page-locations.json` W: `q` on 129 `/ask` events, 87 distinct locations; the window starts on the deploy day, so deploy-day artefact vs live leak is unknown; a 7-day window decides it | **#1771** filed |
| 2 | The top page by impressions (5,610) produces no funnel event | 209 sessions across the five top content pages, 0 tracked events; 3.2% of learn-landing sessions fire a `cta_click` | #1638 (open) and #518's MISS; no new issue |
| 3 | Direct traffic is inflating sessions without readers | 107 of 349 Direct sessions flagged, Direct engaged −50.6% while sessions +29.3% | #1364 (comment posted) |
| 4 | Indexing: the 2027 festival pages and gochar-2027 are not indexed or unknown | `index-status.json` | owner action in Search Console; the cycle cannot request indexing |

---

## 8. What I could not determine, and the one measurement that settles each

| not determined | measurement |
|---|---|
| the ten highest-impression **queries** and whether they reached the top 5 | a query export with coverage above 15%, or the objective rewritten in pages |
| whether `/ask?q=` still reaches GA4 | `fetch_ga4.py --page-locations --days 7` (in #1771) |
| structural vs seasonal growth | a year-earlier window; none exists |
| why site impressions fell on 2026-11-15 → 11-19 and why `sade-sati` dropped to position 15–31 on 11-27 → 11-30 | none of the exports names Google's side; a repeat would show it |
| what fired on 2026-11-15 (51 active users, GSC and Discover do not show it) | a per-day landing × source export for that date |
| why 2026-12-04 has 11 fresh kundlis and the peak token day | the server event log by hour for that date; no export reads it |
| which model's bucket the 137,884-token peak landed on | `llm-usage.json` split by model |
| which verify-production error branch fired on 2026-12-08T20:24Z | the failed run's log section, not read |
| whether any festival date in 4.5 is right for a given tradition | not mine to assert; `festival_registry.py` names its source |
| whether one traffic-facing issue sits in the 152 closed thesis issues I did not read | read the 152 bodies (I cut by title) |
| the GA4 vs server-side kundli ratio | a GA4 window that starts on or after 2026-11-24; no promise of a date |

---

## 9. Posted and filed this run

| action | where |
|---|---|
| pending note, scoreable 2026-12-30, with the early CTR read | #1600 |
| pending note, scoreable 2026-12-25; guard already broken; #1634 confound | #1430 (corrected once for a count of gap days) |
| pending note, scoreable 2026-12-26; Google's last crawl predates the slices | #1017 |
| mapping fact: the query is served by another page | #1072 |
| first reading of the page-location export | #1237 |
| first reading of the cohort export | #1364 |
| **new issue** (privacy, `/ask?q=`) | **#1771** |
| timers, 26 lines | `/tmp/analyst-timers.txt` |

No comment was repeated on #685, #508, #518, #1068 or any note already carrying a verdict. No code, template, content or `BACKLOG.md` was touched.
