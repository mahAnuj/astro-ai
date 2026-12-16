# Analyst report — 2026-12-16 run

**Windows.** W = 2026-11-16 → 2026-12-13 (28 days, last 3 excluded for GSC/GA4 lag). P = 2026-10-19 → 2026-11-15. Every number below was read from `/tmp/*.json` or `/tmp/measure/*.json` in this run unless marked "issue thread".
**Coverage.** GSC page mode 100% of 43,417 impressions (page rows sum 43,542; a page can be counted under more than one URL form). GA4 landing × channel 100% of 1,111 sessions. GSC query exports are a **partial view: 16% (`gsc-trend-query`) and 17% (`gsc-query-page`)**; Google withholds the rest and it cannot be recovered. `truncated` is false on every file.
**Scope of this run.** One earlier run today already posted #1066, #1093 and (on #1771's thread) their scores; I did not repeat them.

---

## 0. Objective check — "move the 6–20 band into the top 5 on the ten highest-impression queries"

**The ten queries cannot be named** (the query view is 16–17% of impressions). Proxy: the ten highest-impression **pages** in W (position = the page's average across its queries).

| # | page | impr W | impr P | clicks W | CTR W | pos W | pos P | in top 5? |
|---|---|---:|---:|---:|---:|---:|---:|---|
| 1 | `/learn/gochar-2026-planetary-transits/` | 5,729 | 2,325 | 23 | 0.40% | 4.0 | 5.2 | **yes** (P: no, 5.2) |
| 2 | `/learn/7th-lord-placement-marriage-guide/` | 4,482 | 1,514 | 64 | 1.43% | 6.9 | 7.2 | no |
| 3 | `/learn/jupiter-in-10th-house-career/` | 3,820 | 1,900 | 49 | 1.28% | 6.7 | 7.1 | no |
| 4 | `/learn/planets-in-7th-house-marriage/` | 2,462 | 1,155 | 17 | 0.69% | 6.6 | 6.7 | no |
| 5 | `/learn/sade-sati/` | 2,249 | 2,118 | 16 | 0.71% | 11.9 | 6.6 | no — **fell out of the band's upper half** (transient, see §3) |
| 6 | `/learn/debilitated-sun-career/` | 1,874 | 2,824 | 17 | 0.91% | 6.4 | 6.6 | no |
| 7 | `/learn/career-during-sade-sati/` | 1,636 | 1,204 | 38 | 2.32% | 5.3 | 5.4 | no (0.3 away) |
| 8 | `/learn/rahu-mahadasha-ketu-antardasha/` | 1,486 | 3,977 | 29 | 1.95% | 7.4 | 6.4 | no |
| 9 | `/muhurat/griha-pravesh` | 1,336 | 389 | 36 | 2.69% | 6.7 | 6.2 | no |
| 10 | `/learn/rahu-mahadasha-career-problems/` | 1,230 | 1,038 | 19 | 1.54% | 5.9 | 5.8 | no |

- Top-10 pages = **60.6%** of W impressions. **1 of 10 is in the top 5 now (gochar-2026, 4.0); 0 of 10 were in P** (its P position was 5.2, and the others 5.4–7.2). Impressions grew; position did not cross into the top 5 for the other 9.
- The band list (`gsc-band.json`, 88 pages at average position 6–20, emitted 29,488 of 43,417 impressions = **68%**; band clicks 392) is below in §1.

## 1. The 6–20 band — ranked by `band_opportunity` (W, page mode, `gsc-band.json`)

| rank | page | impr | clicks | CTR | pos | opportunity |
|---:|---|---:|---:|---:|---:|---:|
| 1 | `/learn/7th-lord-placement-marriage-guide/` | 4,482 | 64 | 1.43% | 6.9 | 204.9 |
| 2 | `/learn/jupiter-in-10th-house-career/` | 3,820 | 49 | 1.28% | 6.7 | 180.2 |
| 3 | `/learn/planets-in-7th-house-marriage/` | 2,462 | 17 | 0.69% | 6.6 | 130.7 |
| 4 | `/learn/sade-sati/` | 2,249 | 16 | 0.71% | 11.9 | 118.9 |
| 5 | `/learn/debilitated-sun-career/` | 1,874 | 17 | 0.91% | 6.4 | 95.4 |
| 6 | `/learn/panch-mahapurush-yoga/` | 1,180 | 9 | 0.76% | 7.9 | 61.8 |
| 7 | `/learn/rahu-mahadasha-ketu-antardasha/` | 1,486 | 29 | 1.95% | 7.4 | 60.2 |
| 8 | `/muhurat/griha-pravesh` | 1,336 | 36 | 2.69% | 6.7 | 44.2 |
| 9 | `/learn/saturn-in-10th-house-career/` | 1,163 | 26 | 2.24% | 6.5 | 43.8 |
| 10 | `/learn/rahu-in-vedic-astrology/` | 791 | 4 | 0.51% | 8.5 | 43.5 |

Remaining 78 band pages are in `/tmp/gsc-band.json`. The top 5 hold 14,887 of the band's 29,488 impressions (50.5%).

**CTR outliers** (band median CTR on pages ≥ 300 impressions = **1.12%**, n = 22). Pages at < 60% of it:

| page | impr | clicks | CTR | pos | reading |
|---|---:|---:|---:|---:|---|
| `/learn/rahu-in-vedic-astrology/` | 791 | 4 | 0.51% | 8.5 | title/description problem at a mid-band position |
| `/learn/guru-jupiter-in-vedic-astrology/` | 311 | 1 | 0.32% | 7.1 | same; small n (1 click) |

Also below the median but not flagged by the 60% rule: `planets-in-7th-house-marriage` 0.69% at 6.6 (2,462 impr) and `sade-sati` 0.71% (see §3). The highest-value CTR outlier is outside the band: **gochar-2026 at position 4.0 has 0.40% CTR** and is the subject of the issue filed this run (§2).

## 2. Post-ship scoring — issues closed since 2026-11-01 with a `thesis:` and `metric:`

Method: scanned the 400 closed issues since 2026-11-01 (plus a second query for 2026-11-01..11-12; the first scan already reached 11-01) for `thesis:`/`metric:` lines; I read each issue's own earlier comments before writing. A window is clean when its start (today − 31 = **2026-11-15**) is on/after the deploy.

**Misses, listed first.**

| issue | thesis | verdict | where posted |
|---|---|---|---|
| #835 debilitated-sun query clicks | FAQ wording lifts clicks on "which sign" queries | **MISS on clicks, position held** | scored 2026-12-14 (issue thread) |
| #685 sade-sati title names Moon signs | CTR ≥ 1.2% on ≥ 1,200 impr | **INCONCLUSIVE, not a pass** | scored 2026-12-04 |
| #508 /matching snippet | CTR ≥ 1.0% | **INCONCLUSIVE — the ranking gain it started from is gone** | scored 2026-12-04 |
| #518 learn → tool links | secondary target | **MISS** (primary click metric unmeasured) | scored 2026-12-07 |
| #528 `/ask` question out of `page_location` | 0 landing rows with `q=` | **metric MET, thesis NOT met** — 130 events still carried the question | scored 2026-12-10 |
| #1066 `city=` out of `page_location` | 0 | **MISS** — this run reads `city` = **28 events** (26 `/panchang`, 1 `/`, 1 `/muhurat`) in W, which starts after the 2026-11-15 deploy | scored earlier today; not re-posted |
| #1093 `email=` out of `page_location` | 0 | **MISS by 1 event** — this run reads `email` = **1 event**, on `/` (shape `city,email,lang,rashi`), not on `/unsubscribe` | scored earlier today; not re-posted |

**Hits / met.**

| issue | verdict | note |
|---|---|---|
| #553 panch-mahapurush pages/session | HIT, weakly attributable | scored 2026-12-01 |
| #735 admin sessions 14 → 0 | MET — this run: `admin_sessions` = **0 on all 28 days** of W | scored 2026-12-12 |
| #570 `cta_click` presence | HIT on presence; "received a click" denominator unmeasured | this run: `cta_click` = 31 events, `split_available: true` |
| #1217 completion events | MET | this run W: matching 8, numerology 6, muhurat_searched 52, dosha_check 5 |
| #1115 / #1205 GA4 previous window | MET | `ga4-trend.json` carries current and previous totals |
| #1277 / #1641 returning users | MET | see §4 |
| #1409 / #1408 kundli server-side export | MET | file present |
| #1692 request-indexing ranking | MET | scored 2026-12-05 |
| **#1436 query × page export** | **MET — posted this run** (first comment by analyst on it) | 1,719 rows with `page`, `coverage_pct` 17 |

**Pending (one note already on each issue; timers written to `/tmp/analyst-timers.txt`, 24 lines).** Not rescored.

| issue | metric | scoreable from |
|---|---|---|
| #1075 rahu-mahadasha-ketu-antardasha effects/remedies | position ≤ 7.0 and ≥ 5 clicks | 2026-12-17 |
| #1074 /panchang/{date} titles | CTR ≥ 4.0% on ≥ 150 impr (**floor at risk**) | 2026-12-17 |
| #1073 jupiter-in-10th | position ≤ 7.5, ≥ 4 clicks on the 46 jupiter+10th query rows | 2026-12-17 |
| #1072 / #1071 guard | which-mahadasha-for-career; gochar-2026 position no worse than 7.2 | 2026-12-18 |
| #1068 kundli ratio | GA4 vs server within ±10% | 2026-12-18 (ratio **not computable**, §6) |
| #1226 / #1229 | tool_submitted ≥ 6 of 9 tools; login/language/share non-zero | 2026-12-19 |
| #1065 index-status | ≥ 5 of 14 zero-impression URLs get impressions | 2026-12-20 |
| #1325 / #1322 / #1336 / #1017 muhurat ships | griha-pravesh position ≤ 5.0 and CTR ≥ 5.9%; bounce ≤ 20%; shareable URLs | 2026-12-22 (#1017: 12-26) |
| #1411 / #1416 `tool_error` | countable in GA4 | 2026-12-24 |
| #1430 7th-house pair | analyst scores 28 d after ship | 2026-12-25 |
| #1070 funnel | completion ratio for ≥ 6 of 9 tools | 2026-12-25 (blocked, see §6) |
| #1600 gochar-2026 CTR / #1606 gochar-2027 index | CTR ≥ 1.5% on ≥ 1,000 impr | 2026-12-30 |
| #1771 `q` stripped on pushState | `watch.q` = 0 over a window starting after 2026-12-09 | 2027-01-09 |
| #1861 server-side sign-ins | file present; GA4 `login` vs server | 2027-01-15 |
| #1639 makar-sankranti-2027, #1690 four stalled pages | impressions in a fixed window | 2027-01-31 |
| #1571 / #1071 gochar-2027 | ≥ 300 impr at position ≤ 10 | 2027-02-28 |

**Not scoreable from GA4/GSC (gate or grep metrics):** #1178 (meta description length), #1324, the Manglik / festivals copy corrections (#838, #856, #1758, #1764, #1777–1779, #1790, #1879), #959, #978, #990, #992, #993. Their stated metric is a grep or test count; none claims traffic.

**New finding filed this run — #1922** (early read, **not** the #1600 score): `/learn/gochar-2026-planetary-transits/` (`gsc-page-daily.json`, daily rows summed):

| span | impr | clicks | CTR | weighted pos |
|---|---:|---:|---:|---:|
| 2026-11-16 → 11-28 (13 days with rows, before #1602 merged 2026-11-29) | 2,312 | 14 | **0.61%** | 4.2 |
| 2026-11-29 → 12-13 (15 days, after) | 3,417 | 9 | **0.26%** | 3.9 |

At 0.61% the second span would have had ~21 clicks; it had 9 (Poisson P(X ≤ 9) ≈ 0.003). Position did not worsen. Confounds named in the issue: the visible-query view covers only 422 of the page's 5,729 impressions (7%); December transit demand; the page was edited again by #1608 and the sitemap `lastmod` change #1902. **Attribution to the title change is not established.** The page is 13.2% of W impressions.

## 3. Confounds, before any delta

| confound | reading |
|---|---|
| Other ships in W | `git log origin/main --since=2026-11-16`: **512 commits**. Content in W: festival pages (#1749 slices: Vasant Panchami, Maha Shivratri, Holi, Ugadi, Ram Navami, Akshaya Tritiya, Vat Savitri, Ganga Dussehra, Devshayani, Ganesh Chaturthi, Diwali 2027, Gita Jayanti, Dattatreya, Guru Purnima), in-body `/muhurat`/`/dasha` links (#1716), links to four stalled pages (#1693), plain-word SEO titles for Mangal/Shukra/Rahu (#1647), 7th-lord and planets-in-7th lead rewrites (#1643), sade-sati H2 (#1809), homepage "Coming up" strip (#1906), learn sitemap lastmod (#1902). **With this many concurrent ships, a site-level delta cannot be attributed to any one.** |
| Seasonality | **Cannot be netted.** The repo's first commit is 2026-06-26, so no year-earlier window exists for this property. `gochar-2026` (+3,404 impr, +146%) is a year-end topic: its rise is the calendar until shown otherwise. |
| Was the page reachable? | `llm-usage.json` (7 days to 2026-12-16): `http_5xx_total` 0, `fallbacks` 0. `verify-production.yml`, last 30 runs 2026-12-12 → 12-16: **29 success, 1 cancelled, 0 failed**. |
| Mix effect in site position | Site daily position jumped from 6.5–6.8 (12-08..12-10) to **11.2, 10.2, 10.6 on 12-11..13** (`gsc-daily.json`). Cause: `/hi/rashifal` went from ≤ 19 impressions/day to **347, 358, 306** at position 28–35 on 12-11..13 (`gsc-page-daily.json`). It is a mix shift of low-ranked impressions, **not decay of ranking pages**. |
| `/learn/sade-sati/` position 6.6 → 11.9 | Transient. Daily position (`gsc-page-daily.json`): 5.6–9.0 on 11-16..11-26, **15.0, 24.5, 25.8, 31.4 on 11-27..11-30**, then 7.5–10.3 on 12-01..12-10 and **6.2, 8.0, 7.2 on 12-11..13**. The W average is the four-day excursion, not a durable loss. |
| Sample size | 566 clicks in W. Per-page clicks of 1–10 carry no conclusion; flagged where used. |

## 4. The owner's levers

### 4.1 Growth (W vs P)

| metric | W | P | change |
|---|---:|---:|---:|
| GA4 sessions | 1,111 | 776 | +335 (**+43.2%**) |
| GA4 active users | 926 | 646 | +280 (+43.3%) |
| GA4 new users | 930 | 637 | +293 (+46.0%) |
| GA4 engaged sessions | 427 | 340 | +87 (+25.6%) |
| GA4 engagement seconds / session | 95.6 | 103.7 | −8% |
| GSC impressions (page-row sum) | 43,542 | 28,501 | +15,041 (+52.8%) |
| GSC clicks (page-row sum) | 566 | 384 | +182 (+47.4%) |
| GSC CTR | 1.30% | 1.35% | flat |

| channel (GA4) | sessions W | sessions P | change | engaged W | engaged rate W |
|---|---:|---:|---:|---:|---:|
| Organic Search | 700 | 475 | +47.4% | 376 | 53.7% |
| Direct | 403 | 293 | +37.5% | 49 (P: 67) | **12.2%** |
| AI Assistant | 6 | 8 | −25.0% | 2 | 33.3% |
| Unassigned | 3 | 2 | +50% | 0 | 0% |

- **Organic is the real growth** (+225 sessions, +108 engaged). **Direct grew +110 sessions while its engaged sessions fell 67 → 49 (−26.9%)**: Direct growth is not engagement.
- **Page groups driving the GSC change** (`gsc-trend-page.json`, impr W/P, clicks W/P): `/learn/*` 38,842 / 26,623 impr and 473 / 327 clicks (**89% of W impressions, 84% of clicks**); `/muhurat*` 1,660 / 553 and 50 / 26; `/hi/*` 1,203 / 77 and 10 / 0; `/panchang*` 505 / 103 and 2 / 2; `/festivals` 227 / 295 and 0 / 0. Of the +15,041, `/learn` is +12,219. The four biggest gainers: gochar-2026 (+3,404), 7th-lord (+2,968), jupiter-10th (+1,920), planets-in-7th (+1,307).
- **Seasonal vs structural: not determined** (no year-earlier window; §3). Impressions and sessions rise across the whole window, but `gochar-2026` alone is +3,404.
- **Returning users** (user-days, not people; both `status: ok`, ≥ 50): W **98 user-days, 9.6% of 1,023 active user-days** (`ga4-trend.json`; `ga4-daily.json` says 10.0%); P 91 user-days, 12.5% of 729. **Share is down 2.9 points** while the absolute count rose 91 → 98 — the new-user inflow outgrew the return rate.
- **Discover:** `gsc-discover.json` total 0 clicks, 0 impressions on all 28 days. So no day in the window is explained by Discover.
- **Internal-traffic leak (#735):** `admin_sessions` = 0 on all 28 days; no leak.

**Every day in `watch` (no day reached the `spikes` bar; `spikes` is empty; rule: ≥ max(2 × median, median + 10, 15)):**

| date | active users | median | top source → landing | zero-engagement share | verdict |
|---|---:|---:|---|---|---|
| 2026-11-28 | 48 | — | Direct → `/matching` (2 sessions) | 20 of 41 sessions; Chrome desktop **Singapore 17**, WebView China 2 | **automated share, not growth** |
| 2026-12-05 | 62 | 38 | google / organic → `jupiter-in-10th-house-career` (5) | 15 of 45; Singapore 8, Indonesia 3, Vietnam 2 | mixed; the rest read as real; Discover = 0 that day, so it is search |
| 2026-12-06 | 52 | — | google / organic → `saturn-in-10th-house-career` (5) | engaged rate 37%, 93.6 s | looks like real readers |
| 2026-12-08 | 60 | — | Direct → `planets-in-7th-house-marriage` (5) | 20 of 55; Singapore 8, United States 7, China 3 | mixed; part automated |
| 2026-12-11 | 52 | — | google / organic → `7th-lord-placement-marriage-guide` (7) | **30 of 48; Singapore 16**, Cyprus 4, US 3 | **mostly automated** |
| 2026-12-13 | 48 | — | Direct → `/` (8) | 14 of 46; Singapore 9, WebView China 2 | mixed |

**Automated share of Direct** (`ga4-cohorts.json`, W only; no P cohort file, so the change cannot be netted): Chrome / desktop / **Singapore 131 sessions, 0 engaged**, and Android WebView / mobile / **China 26 sessions, 0 engaged** → **157 of 403 Direct sessions (39.0%)** sit in cohorts of ≥ 20 sessions at 0% engagement. A lower bound: 169 more Direct sessions sit in cohorts under 20 and are not judged. Organic Search: 0 of 700 in zero-engagement cohorts. **Excluding the 157, Direct is 246 sessions with 49 engaged (19.9%).** None of this is growth.

### 4.2 Where time is spent (`verify-first.json`, `ga4.json`; W, landing folded for query string and trailing slash)

| landing group | sessions | engaged | engaged rate | engagement s / session | pages / session |
|---|---:|---:|---:|---:|---:|
| `/learn/*` | 831 (75% of 1,111) | 278 | **33.5%** | 89 | 1.48 |
| `/muhurat*` | 71 | 48 | **67.6%** | 59 | 1.79 |
| `/` | 67 | 40 | 59.7% | **237** | **4.64** |
| other tools and pages | 142 | 61 | 43.0% | 86 | 2.12 |

Top landings by engaged sessions: `/` (40 of 67, 237 s), `/muhurat/griha-pravesh` (37 of 52, 65 s), `/learn/7th-lord-placement-marriage-guide` (31 of 81, 38%, 78 s), `jupiter-in-10th-house-career` (27 of 54, 98 s), `career-during-sade-sati` (24 of 41, 236 s), `10th-lord-in-6th-house-career` (19 of 31, 146 s). Low-yield landings with volume: `planets-in-7th-house-marriage` (36 sessions, 8 engaged, 11 s; **22 of the 36 are Direct with 2 engaged**), `gochar-2026-planetary-transits` (41 sessions, 8 engaged, 26 s; 22 Direct, 0 engaged), `gochar-2027-planetary-transits` (15 sessions: 13 Direct, 0 engaged).

**Tool funnels** (events in W, `ga4-events.json`; sessions per landing from `ga4-journeys.json`, not additive across events):

| step | count | note |
|---|---:|---|
| `tool_submitted` | 232 | per-tool split **unavailable** (`customEvent:tool` unregistered, HTTP 400) |
| `ask_answered` | 116 | |
| `kundli_generated` (GA4) | 59 | landing `/` 21 sessions, 3 `/kundli`, 3 `/learn/sade-sati`, 3 `/learn/chronic-health-issues-kundli`; server count in §6 |
| `muhurat_searched` | 52 | `/muhurat/griha-pravesh` 25 sessions of 52 landings (**48%**) — best tool conversion on the site |
| `cta_click` | 31 | `/learn/name-numerology-explained` → `/numerology` 4, `/learn/chronic-health-issues-kundli` → `/` 3, `/learn/sade-sati` → `/kundli` 3 |
| `share` | 18 | |
| `matching_completed` / `numerology_completed` / `dosha_check_completed` | 8 / 6 / 5 | partial history from 2026-11-18 |
| `subscribe_completed` | 1 | |
| `login` | **absent** from all 22 event names | #1861 now instruments it server-side |

- Learn landings reach `tool_submitted` in **25 sessions of 831 (3.0%)**; the homepage reaches it in 31 of 67 (46%) and griha-pravesh in 25 of 52 (48%). The articles are 75% of sessions and convert at about a fifteenth of the tool pages' rate.
- **Short-stay landings, classed** (`ga4-journeys.json` events per landing): `planets-in-7th-house-marriage` events = `scroll` only (2 sessions); `gochar-2026` = `scroll` (1); `gochar-2027` and `shukra-venus-in-vedic-astrology` have **no event rows**. With 0-engagement Direct cohorts on exactly these landings, they are **bad-intent/automated, not broken pages**: the same pages engage their Organic visitors (planets-in-7th Organic 6 of 14 engaged; gochar-2026 Organic 8 of 19).

### 4.3 Errors per route

| source | reading (7 days to 2026-12-16 unless stated) |
|---|---|
| `llm-usage.json` | 147 calls, 88 cache hits (**59%** hit rate), **0 fallbacks**, **0 HTTP 5xx** over 7 recorded days |
| by route | `natal` 74 calls, 75% hits; `ask` 34 calls, **0% hits** (every call hits the model), ~1,993 tokens/call; `rashifal` 29 calls, 93% hits, 4,311 tokens/measured call; `dasha_deep_dive` 4; `today` 4 (50%); `matching` 2 (0%) |
| token ceiling | `peak_day_tokens` 21,083 and `peak_day_measured_tokens` **172,741** (both on 2026-12-15). I **cannot tell from the file why the two peaks differ by 8×**. If the 172,741 figure is the daily-path total, it is 86% of the ~200,000 TPD ceiling in `CLAUDE.md`; no fallback occurred. Not an error; flagged because it is the nearest-to-ceiling number measured |
| `verify-production.yml` | last 30 runs 2026-12-12 → 12-16: 29 success, 1 cancelled, 0 failed |
| tracking issue for errors | none needed: zero errors and zero fallbacks measured |

### 4.4 Search demand

**Coverage caveat: the query exports are 16–17% of impressions; every statement is about the visible share only.** Pages named below exist; no new page is proposed.

| theme (visible queries, W) | impressions | position | existing page | observation |
|---|---:|---:|---|---|
| `rashifal` / `aaj ka rashifal` / `today rashifal` / `rashifal today` / Hindi `राशिफल` and `आज का राशिफल` / `rashi bhavishya` | 379 + 371 + 75 + 21 + 42 + 42 + 39 = **969** | **28.8–47.6** | `/hi/rashifal` (and `/rashifal`, 12 impr at 9.9 for "rashifal") | the single largest visible demand cluster; the page is far outside the band and earned **10 clicks** on 1,203 impressions. The English `/rashifal` page ranks 9.9 for "rashifal" on 12 impressions |
| `jupiter in 10th house` / `guru in 10th house` / `jupiter 10th house` / `10th house jupiter` | 326 + 127 + 74 + 39 = 566 | 7.8–8.6 | `jupiter-in-10th-house-career` | position 8 on the head term; one page serves all |
| `sun debilitated in which sign` / `sun is debilitated in which sign` | 126 + 60 = 186 | 7.0 / 5.8 | `debilitated-sun-career` | #835's thesis; 1 click on 186 |
| `rahu mahadasha ketu antardasha` (+ effects) | 108 + 50 = 158 | 8.6 / 8.1 | `rahu-mahadasha-ketu-antardasha` | #1075 pending |
| `which mahadasha is best for career` | 73 | 8.5 | `rahu-mahadasha-career-problems` | **served by a different page than the one #1072 improved** (`gsc-query-page`); relevant to the 12-18 score |
| `7th house lord …` long tail (saturn in 12th, 7th lord, 7th lord in 7th house) | 79 + 58 + 49 = 186 | 7.1–9.1 | `7th-lord-placement-marriage-guide` | |
| `aries sade sati start and end date` | 53 | 10.2 | `sade-sati` | |
| `moon gochar 2026` | 48 | 10.0 | `gochar-2026-planetary-transits` | |
| `shubh bhagya` / `bhagya chart` (brand) | 56 + 55 | 1.5 / 5.3 | `/` | brand queries are served by `/`, `/rashifal`, `/kundli` |
| `yes` (non-topical) | 110 | 3.4 | gochar-2026 and 15 other pages | **not demand**; the 16% view cannot net it out of gochar-2026's 5,729 |

- **Queries with no page: not determinable.** Every row of `gsc-query-page.json` has a serving page by construction; absent demand would appear only as an off-topic page. None of the top 25 queries is served by an off-topic page except `yes`.
- **Cannibalisation among visible queries:** `rahu` (31 impr) splits `rahu-in-vedic-astrology` 30 / `rahu-mahadasha-career-problems` 1; `7th lord planet name` splits `planets-in-7th` 16 / `7th-lord` 3; `sun mahadasha and marriage` splits `sun-mahadasha` 18 / `marriage-mahadasha-timing` 2. All are lopsided; none warrants a fix.
- **Position-moving risers/fallers** (`gsc-trend-page.json`): `rahu-mahadasha-ketu-antardasha` impressions **3,977 → 1,486 (−62.6%)**, clicks 67 → 29, position 6.4 → 7.4 (largest loser by clicks; #1075 shipped 2026-11-16, pending). `debilitated-sun-career` 2,824 → 1,874. `panch-mahapurush-yoga` position 7.0 → 7.9 at 1,180 impr. `kaal-sarp-dosh` 5.4 → 8.5 (192 impr). `vimshottari-dasha-explained` 7.2 → 11.2 (414 impr; the visible query `vimshottari dasha` sits at position 52.2). `numerology` 6.2 → 8.0.

### 4.5 Content opportunities (time-bound; dates from `festivals.py`/`festival_registry.py`, queried today for 2026-12-16 → 2027-02-14)

| festival | date (registry) | page exists | index status (`index-status.json`, 2026-12-16 capture) | days from today |
|---|---|---|---|---:|
| Gita Jayanti (Mokshada Ekadashi) | 2026-12-20 | `/learn/gita-jayanti-2026/` | **"URL is unknown to Google"**, never crawled | 4 |
| Dattatreya Jayanti (Margashirsha Purnima) | 2026-12-23 | `/learn/dattatreya-jayanti-2026/` | **"URL is unknown to Google"** | 7 |
| Makar Sankranti / Pongal | 2027-01-15 | `/learn/makar-sankranti-2027/` | **"URL is unknown to Google"** | 30 |
| Vasant Panchami | 2027-02-11 | `/learn/vasant-panchami-2027/` | indexed, crawled 2026-12-12; 3 impr at position 13 | 57 |

- The first two fall before a Googlebot visit is likely; **they will probably pass unseen by search this year**. This is not a content gap: the pages were built (#1878, #1882) and the issue that tracked them (#1749) is open. The missing step is a *request for indexing*, which the loop's URL Inspection access cannot submit.
- **Annual pages whose year is ending:** `gochar-2026` (5,729 impr, position 4.0) is the site's top page and ends with the year; its successor `gochar-2027-planetary-transits` is indexed, crawled 2026-12-13, **7 impressions at position 2.9** in W. `griha-pravesh-muhurat-2026-2027` and `vivah-muhurat-2027` are "Crawled – currently not indexed" (#1636).
- 2027 pages with no crawl yet: `ganga-dussehra`, `devshayani-ekadashi`, `raksha-bandhan`, `ganesh-chaturthi`, `diwali`, `guru-purnima`, `nag-panchami`, `hanuman-jayanti` (all "URL is unknown to Google"); the nearest festival among these is months away.

### 4.6 Index status (`measurements/index-status.json`, generated 2026-12-16T09:50Z; 232 of 232 inspected, 0 errors, 2,000-call quota 232 used)

| | count |
|---|---:|
| Submitted and indexed | **188** |
| Crawled – currently not indexed | 22 |
| URL is unknown to Google | 21 |
| Discovered – currently not indexed | 1 |
| not indexed, total | **44** |
| `stale_in_index` true | 151 |
| canonical mismatch / blocked | 0 / 0 |

- **Not indexed and had impressions in P (lost):** `ashwini-nakshatra` 91 → 0, `rohini-nakshatra` 42 → 0, `vivah-muhurat-2027` 42 → 0, `dhana-yoga-wealth-combinations` 33 → 0, `marriage-delayed` 23 → 0, `muhurat/business` 18 → 0, `santan-prapti-children-in-kundli` 18 → 0, `rahu-remedies` 18 → 0 (Δ against P, `gsc-trend-page.json`). `venus-remedies` is "Crawled – not indexed" yet shows 52 impressions in W.
- **Core pages "URL is unknown to Google":** `/panchang` (sitemap priority 0.8), `/muhurat`, `/dasha` (0.7). Tracked by #1714. I note `/panchang` had 5 sessions landing from google/organic on 2026-12-05 (`ga4-anomalies.json`), so "unknown" here may mean the inspected URL form differs from the one Google serves; I did not resolve that.
- **Stale ranking pages** (changed since the last crawl, W impressions): gochar-2026 5,729 (crawled 12-10), 7th-lord 4,482 (12-10), jupiter-10th 3,820 (12-11), planets-in-7th 2,462 (12-15), sade-sati 2,249 (12-10). **Caveat:** every `changed_at` in `request_indexing` is `2026-12-15T18:38:56Z`, the same timestamp for unrelated pages, which looks like one sitewide commit (#1902, the learn sitemap `lastmod` change) rather than 151 real content edits. `stale: 151` therefore likely **overstates** real staleness; I could not verify this from the file.
- `request_indexing` list (10): vivah-muhurat-2027, devshayani-ekadashi-2027, diwali-2027, ganesh-chaturthi-2027, ganga-dussehra-2027, ashwini-nakshatra, rohini-nakshatra, dhana-yoga, gochar-2026, 7th-lord. **Gita-jayanti and dattatreya are not in the first ten**, though they are 4 and 7 days from their festival.

### 4.7 The five exports wired 2026-12-08 (each present this run)

| export | reading |
|---|---|
| `gsc-query-page.json` (#1432) | 1,719 rows, **17%** coverage; serving page shown in §4.4. Top visible query `rashifal` (379 impr) is served by `/hi/rashifal` at 28.8 |
| `gsc-page-daily.json` (#953) | 127 pages, coverage 100%. Used to score gochar-2026 (#1922) and to explain the sade-sati and `/hi/rashifal` movements (§3). `watchlist: null` |
| `ga4-page-locations.json` (#1237) | **483 of 5,331 events (9.1%)** carry a query string. Watched: **`q` 151 events (all on `/ask`)**, `city` 28, `email` 1, `token` 0. The export has **no date**, so a count in W cannot show whether the 2026-12-09 fix (#1773) holds; the first clean window for that is 2026-12-10 → 2027-01-06 (timer on #1771). `q` = 151 is **not** a verdict on #1773 |
| `ga4-journeys.json` (#1534) | 52 landings, 133 rows; tool/event_type/mode splits **unavailable** (unregistered custom dimensions, #1834) |
| `ga4-cohorts.json` (#1364) | 164 cohorts, coverage 100%; automated share in §4.1 |

**Privacy note, read from `ga4-page-locations.json`:** `/ask` carries `c` (364 events) and `q` (151 events, 107+ distinct locations on `/ask?c=…&q=…`). A visitor-typed question in a third-party property is the privacy concern #528 and #1771 address; this run cannot say how much of the 151 predates the 12-09 fix. Separately, open #1912 (newsletter form with no `method`) is the path behind `email=`.

## 5. Funnel (Landing → form → result → second page)

| step | reading (W) |
|---|---|
| Landing → tool submit | homepage 46% (31 of 67); griha-pravesh 48% (25 of 52); `/learn` 3.0% (25 of 831) |
| Submit → result | `kundli_generated` 59 GA4; `muhurat_searched` 52; completion events for matching, numerology and doshas are single digits (8, 6, 5) |
| Second page | `/` 4.64 pages/session, `/muhurat` 1.79, `/learn` 1.48 |
| Server-side check | `kundli-submissions.json`: 58 non-probe fresh kundlis on `non_probe_dates` 2026-11-24 → 12-16 (23 days); 66 fresh generations over all known days, `probe` null/0 on the 5 days at the end |

## 6. What I could not determine, and the one measurement that would settle each

| gap | why | the measurement |
|---|---|---|
| **The ten highest-impression queries** | query export is 16–17% of impressions | none available: Google withholds the remainder. Page-level proxy used in §0 |
| **#1068 GA4 vs server kundli ratio** | the GA4 events window is 2026-11-16 → 12-13; `non_probe_dates` begin 2026-11-24 and the collector's `window.from` is 2026-11-19, so not every date of the GA4 window is a marked non-probe day. **Not computable.** I did not divide `fresh_generations` by GA4 | a GA4 events window that starts on or after 2026-11-24 (readable once 2026-12-24 + 3 lags) |
| **Per-tool funnel (#1070, #1226)** | `customEvent:tool` / `event_type` / `mode` unregistered (HTTP 400) | registering the three custom dimensions in GA4 Admin (an owner step, #1834) |
| **Whether `q`/`city`/`email` leaks persist after fixes** | `ga4-page-locations.json` has no date | the same export over a window starting 2026-12-10, readable 2027-01-09 (timer on #1771) |
| **Seasonal vs structural** | no year-earlier window; repo begins 2026-06-26, so it cannot exist | not obtainable; state it each run instead of filing |
| **Which gochar-2026 query lost its clicks** | the page's visible queries are 422 of 5,729 impressions | none available; #1922 asks for the early re-read on 2026-12-14 → 12-27 |
| **Real `stale_in_index` count** | every `changed_at` is the same timestamp | a content-only change time per page (not a sitewide commit) |
| **Why `peak_day_tokens` and `peak_day_measured_tokens` differ 8×** | the file defines neither | the field definitions in `llm_stats` |
| **GA4 `login` vs sign-ins** | GA4 has no `login` events at all | `measurements/signins.json` (#1861), from its first run |
| **Discover** | `gsc-discover.json` reads 0 for all 28 days | n/a: a zero is a measurement here |

**Gaps present in all three of the last reports** (2026-12-14, 12-15, 12-16): ten-queries (structural), seasonality (structural), #1226 per-tool split (**open issue #1834**), automated Direct (**open issue #1364**), `page_location` date split (**open #1237 / #1448** and timered on #1771). Every one is either structural or already has an open issue, so **no new gap issue is filed**.

## 7. Actions taken this run

| action | where |
|---|---|
| Scored once: **#1436 MET** | comment on #1436 |
| Filed: **#1922** — gochar-2026 CTR 0.61% → 0.26% at unchanged position since the #1602 title change; early read, not the #1600 score | new issue, Evidence Block included |
| Timers: 24 pending scores written | `/tmp/analyst-timers.txt` (keys `score-<n>`, idempotent) |
| Not posted (already on record): #1066, #1093, #528, #685, #508, #835, #553, #735 and every pending note | the issue threads |
| Not filed (no action beyond what is open): `/hi/rashifal` demand (969 visible impressions at 28.8–47.6, 10 clicks) — named in §4.4 for `discover`/product-manager; `/hi/` URLs are #124 | |
