# Analyst report, 2026-12-02

**Windows.** W = 2026-11-02 → 2026-11-29 (28 days; the last 3 days are excluded). P = 2026-10-05 → 2026-11-01 (the previous 28 days, from `ga4-trend.json` and `gsc-trend-*.json`).
Every number was read from the `/tmp` exports this run. "Not determined" means the files do not say. It does not mean zero.

## 0. Coverage — read before any number

| export | dimension | coverage | truncated |
|---|---|---|---|
| `gsc-all.json`, `gsc-band.json`, `gsc-trend-page.json` | page | 100% of 34,481 property impressions (page rows sum to 34,582) | no |
| `gsc-band.json` | page, position 6–20 only | 99 rows printed = 24,564 impressions = **71%** (`emitted_coverage_pct`) | no |
| `gsc-trend-query.json` | query | **15%** of impressions. Google withholds the rest, and it cannot be recovered | no |
| `gsc-daily.json` | date | 100%, 28 days | no |
| `ga4.json` | landing × channel | 100% of 930 sessions (rows sum 929); 180 rows, 118 landings, 108 after folding query strings and slashes | no |
| `ga4-daily.json` | date | 28 of 28 days with traffic | – |
| `ga4-trend.json`, `ga4-events.json` | totals, channel, event | present; 21 event names, 5,455 events | no |
| `gsc-discover.json` | Discover | **0 clicks, 0 impressions on every day of W** | – |
| `measure/index-status.json` | 215 sitemap URLs | 215 of 215 inspected, 0 errors, generated 2026-12-02T16:57Z | – |
| `measure/llm-usage.json` | app LLM calls | 7 days (2026-11-26 → 12-02); 5xx recorded on 6 of 7 days | – |
| `measure/kundli-submissions.json` | server-side kundli | window 2026-11-05 → 12-02, `today_partial` | – |
| `ga4-journeys.json`, `ga4 --page-locations`, `gsc-query-page.json`, per-page-per-day GSC | – | **absent** (see section 7) | – |

---

## 1. The 6–20 band against OBJECTIVE.md

Objective: *move the 6–20 position band into the top 5 on the ten highest-impression queries.*

| measure (GSC page mode, W) | value |
|---|---|
| The objective itself (ten highest-impression **queries**) | **Not determinable.** The query export sees 15% of impressions, so the ten queries cannot be named. The largest visible query that is ≤ 5 is "yes" (136 impressions, position 3.8). It is not an astrology query and has no page I can name |
| Page proxy: pages at position 6–20 | 99 of 135 pages carry 24,564 impressions (71% of the fetch) and 348 clicks, a CTR of **1.42%** |
| Page proxy: the ten highest-impression **pages** | 1 of 10 is at position ≤ 5: `gochar-2026-planetary-transits` (4,187 impressions, 4.6). Near misses: `career-during-sade-sati` 5.4, `rahu-mahadasha-career-problems` 5.7 (both just outside). The other seven sit at 6.4–9.4 |
| Pages ≤ 5 with ≥ 100 impressions | 2: `gochar-2026` (4.6) and `chronic-health-issues-kundli` (580 impressions, 4.4) |

Page position is the page's **average across its queries**, not any one query's. The page proxy is the only readable form of the objective.

**Band list, top 15 by `band_opportunity` (W, page mode, coverage 100%)**

| # | page | impressions | clicks | CTR | position | opportunity |
|---:|---|---:|---:|---:|---:|---:|
| 1 | /learn/debilitated-sun-career/ | 2,469 | 14 | **0.57%** | 6.4 | 134.1 |
| 2 | /learn/jupiter-in-10th-house-career/ | 2,651 | 33 | 1.24% | 6.8 | 126.1 |
| 3 | /learn/7th-lord-placement-marriage-guide/ | 2,359 | 27 | 1.14% | 6.9 | 114.5 |
| 4 | /learn/planets-in-7th-house-marriage/ | 2,126 | 20 | 0.94% | 6.4 | 107.6 |
| 5 | /learn/rahu-mahadasha-ketu-antardasha/ | 2,620 | 50 | 1.91% | 6.6 | 107.2 |
| 6 | /learn/sade-sati/ | 1,932 | 16 | **0.83%** | **9.4** | 99.9 |
| 7 | /learn/panch-mahapurush-yoga/ | 1,241 | 17 | 1.37% | 7.4 | 57.5 |
| 8 | /learn/mangal-mars-in-vedic-astrology/ | 673 | 3 | **0.45%** | 7.8 | 37.4 |
| 9 | /learn/saturn-in-10th-house-career/ | 767 | 13 | 1.69% | 7.2 | 33.0 |
| 10 | /learn/sun-in-10th-house-career/ | 620 | 8 | 1.29% | 6.1 | 29.2 |
| 11 | /learn/manglik-dosh/ | 503 | 5 | 0.99% | 7.4 | 25.2 |
| 12 | /learn/shukra-venus-in-vedic-astrology/ | 457 | 3 | 0.66% | 6.1 | 24.4 |
| 13 | /learn/sun-mahadasha/ | 655 | 16 | 2.44% | 6.5 | 23.3 |
| 14 | /learn/vimshottari-dasha-explained/ | 428 | 3 | 0.70% | 8.5 | 22.7 |
| 15 | /learn/rahu-in-vedic-astrology/ | 393 | 1 | 0.25% | 7.9 | 22.6 |

### CTR outliers (band pages ≥ 400 impressions, against the band aggregate of 1.42%; W)

| page | impressions | clicks | CTR | position | gap at 1.42% |
|---|---:|---:|---:|---:|---|
| /learn/debilitated-sun-career/ | 2,469 | 14 | 0.57% | 6.4 | ~21 clicks. This is the largest gap on the site. |
| /learn/sade-sati/ | 1,932 | 16 | 0.83% | 9.4 | ~11 clicks, and the position fell (see Decay) |
| /learn/mangal-mars-in-vedic-astrology/ | 673 | 3 | 0.45% | 7.8 | ~7 clicks |
| /learn/shukra-venus-in-vedic-astrology/ | 457 | 3 | 0.66% | 6.1 | ~3 clicks |
| /learn/vimshottari-dasha-explained/ | 428 | 3 | 0.70% | 8.5 | ~3 clicks |

The gap is a ceiling, not a forecast. At single-digit clicks the CTRs are indicative, not measured.

### Decay (position, W vs P, pages with ≥ 150 impressions in either window)

| page | impressions P → W | clicks P → W | position P → W | note |
|---|---|---|---|---|
| **/learn/sade-sati/** | 1,808 → 1,932 | 12 → 16 | **6.4 → 9.4 (−3.0)** | The largest loss on a band page. #685 changed this page's title on 11-03. Google re-crawled on ~11-20 and the page changed again on 11-26, so the cause is **not determined** |
| **/matching** | 342 → 116 | 2 → 3 | **4.3 → 11.0** | Impressions fell 66%. #508 shortened its title on 11-03. The onset cannot be dated without a per-day page export (#953, open) |
| /learn/vimshottari-dasha-explained/ | 158 → 428 | 1 → 3 | 7.0 → 8.5 | impressions up 171%, position −1.5 |
| /learn/rahu-in-vedic-astrology/ | 92 → 393 | – | 6.9 → 7.9 | impressions up, position −1.0 |
| /festivals | 245 → 260 | 0 → 0 | 29.7 → 39.3 | far below page 1; not a band page |
| /learn/pushya-nakshatra/ | 186 → 0 | 2 → 0 | 7.3 → none | no impressions in W; Google status "Crawled - currently not indexed" |
| /learn/rahu-mahadasha-ketu-antardasha/ | 3,040 → 2,620 | 35 → 50 | 6.8 → 6.6 | impressions −14%, clicks +43%; **not decay** |

Daily site-average position moved from 6–7.4 on 11-02 → 11-27 to **8.8 on 11-28 and 8.3 on 11-29** (`gsc-daily.json`). Two days is not a trend, and I cannot say which pages caused it without the per-page-per-day export.

---

## 2. Scores — closed issues with a `thesis:` and a `metric:`, last 45 days

**Rule applied.** A window is clean when today − 31 days (= 2026-11-01) is on or after the deploy date. **No traffic-metric issue is on a clean window today.** The earliest deploy still unscored is #426 (11-02, due 12-03). Nothing was scored and no repeat note was posted on any issue. I read the comments of every issue below first. Each already carries its single "pending" note.

| issue | result | where |
|---|---|---|
| **#1639** Makar Sankranti 2027 page | **Pending, scoreable from 2027-01-31.** New this run: this issue had no analyst note, so **one note was posted** | issue comment 7352770403. Timer written |
| #553 | Already scored 2026-12-01: HIT on the number (1.79 pages/session on 19 sessions against a ≥ 1.30 floor), weakly attributable | no repeat |
| #1400 | Already scored 2026-11-26: delivered | no repeat |
| #782 | Closed out with a result on 2026-11-09. `ga4-events.json` is present again this run, with `cta_click` = 32 | none needed |

### Pending (all windows contain a deploy; each has its note; timers written)

| issue | thesis, short | scoreable from | interim read this run (W; **not a score**, the window mixes before and after) |
|---|---|---|---|
| #426 sade-sati position guard | position guard | 2026-12-03 | /learn/sade-sati position is 9.4 in W, against 6.4 in P. **This leans against the guard.** I will report it as scored if it holds at the clean window |
| #508 /matching title | CTR | 2026-12-04 | position 4.3 → 11.0, impressions 342 → 116, clicks 2 → 3. **The thesis is already contradicted on position.** The page is still "Submitted and indexed" (last crawled 11-22) |
| #570 cta_click | an event makes link use countable | 2026-12-04 | `cta_click` = **32 events, `split_available: true`**, 15 from/to rows. 8 of the 32 have `(not set)` at both ends. The event began 2026-11-03, so W holds 26 of 28 days |
| #685 sade-sati title | CTR ≥ 1.2% on ≥ 1,200 impressions, position within ±1 of 6.4 | 2026-12-04 | CTR **0.83%** (16/1,932) at position **9.4**, against 0.63% (11/1,754) before. **Below the 1.2% pass line, and the position is outside ±1, so the bar's own rule reads INCONCLUSIVE.** I will say plainly on 12-04 if it stays under the line |
| #735 /admin sessions 14 → 0 | 0 sessions with an /admin landing | 2026-12-12 | `admin_sessions` per day in W: **7 in total, on 11-04 (2), 11-05 (3) and 11-09 (2); 0 on every day 11-10 → 11-29 (20 days)**. This looks met |
| #835 debilitated-sun sign queries | ≥ 6 clicks on ≥ 300 impressions | 2026-12-14 | page 14 clicks on 2,469 impressions, against 10 on 1,996 in P. Query-level clicks are not readable at 15% coverage. The page's CTR is 0.57%, the worst on the site, and shows no response yet |
| #1066, #1093 PII in GA4 URLs | 0 `city=`/`email=` page_locations | 2026-12-16 | **Cannot be measured from these exports** (no `page_location` export) |
| #1073 jupiter-in-10th | weighted position ≤ 7.5 | 2026-12-17 | page 2,651 impressions (P 954), 33 clicks (P 6), position 6.8 (P 7.0). The page is up, but per-query weighting is not readable |
| #1075 rahu-ketu effects/remedies | position ≤ 7.0 | 2026-12-17 | head query "rahu mahadasha ketu antardasha" is at position 6.2 (P 8.5); "…and ketu antardasha effects" 8.0, "what happens in rahu mahadasha and ketu antardasha" 10.5 |
| #1074 /panchang/{date} titles | ≥ 4.0% CTR on ≥ 150 impressions | 2026-12-17 | /panchang* pages as a group: 209 impressions, 4 clicks = **1.9%** (P 73 impressions, 1 click). The 150-impression floor is reached, and CTR is far under 4.0% so far. This group also includes /panchang index pages, so it is not the dated-URL subset the metric names |
| #1071 gochar-2027 | guard 12-18; main bar (≥ 300 impressions at ≤ 10) 2027-02-28 | 2026-12-18 | gochar-2027: **0 impressions, "URL is unknown to Google"**, 15 days after the page's last change |
| #1072 "which mahadasha is best for career" | position ≤ target | 2026-12-18 | the query: 79 impressions (P 7), position 8.5 (P 9.4), 0 clicks |
| #1068, #1175 | see issue | 2026-12-18 | not re-derived this run |
| #1226, #1229 events | `tool_submitted` ≥ 6 of 9 tools; login/language_switched/share | 2026-12-19 | `tool_submitted` 89 in total, with **no per-tool split in the file**; `language_switched` 2, `share` 4, **no `login` row** |
| #1322, #1325, #1336 muhurat finder | bounce, position ≤ 5.0, query-param sessions | 2026-12-22 | /muhurat/griha-pravesh: 876 impressions (P 50), 37 clicks (P 7), position **6.3** (P 6.6), 44 sessions, 39 engaged (89%). **Position is 6.3 against a ≤ 5.0 target** |
| #1411, #1416 tool_error | countable in GA4 | 2026-12-24 | no `tool_error` row among the 21 event names. Absence is expected when no error fired; this is not a result |
| #1070 funnels | `ga4-journeys.json` exists with a non-null completion ratio | 2026-12-25 | the file is still not in `/tmp` (#1534, open) |
| #1606 | gochar-2027 crawled and indexed | 2026-12-30 | still "URL is unknown to Google" |
| #1571 | gochar-2027 ≥ 300 impressions at ≤ 10 | 2027-02-28 | – |

**Not scoreable from GA4 or GSC (structural counts, noted once earlier):** #1178, #1177, #1176.

### Misses and contradictions so far

Nothing is *scored* a miss today. These interim reads lean against their thesis, and I will state them as plainly on the scoring day as I would a hit:

| issue | the read |
|---|---|
| **#685** | CTR 0.83% against a 1.2% pass line, and the position fell 6.4 → 9.4 |
| **#508** | `/matching` fell from position 4.3 to 11.0 and from 342 to 116 impressions after its title was shortened. The cause is not determined |
| **#1074** | the /panchang* group is at 1.9% against a 4.0% target |
| **#1322, #1325, #1336** | position 6.3 against a ≤ 5.0 target |
| **#1071, #1606** | gochar-2027 is still unknown to Google 15 days after publication |

---

## 3. Confounds, before any delta below

| confound | state |
|---|---|
| Concurrent ships | `git log origin/main --since=2026-11-02 --until=2026-11-30` shows **583 commits**. Content ships inside W bearing on pages above: #508 /matching title and #685 sade-sati title (11-03), #835 debilitated-sun (11-13), #1073 / #1075 (11-16), #1072 / #1071 (11-17), muhurat finder #1322 / #1325 / #1336 (11-21), gochar-2026 title (11-29). **With this many ships in one window I cannot attribute any movement to one of them.** After W: #1634 7th-lord pages (12-01), #1637 plain-word titles for Mangal, Shukra and Rahu pages (12-01), #1639 Makar Sankranti (12-01) |
| Seasonality | No year-earlier window exists (the site is too young), so seasonal and structural cannot be separated. `gochar-2026` (+3,622 impressions) is a year-end transit topic and is probably calendar-driven; not separable. Marriage-timing and Griha Pravesh (muhurat) pages also rose, and December is wedding and house-warming season |
| Page reachable? | `verify-production`: 19 of the last 20 runs succeeded. The one failure was on 2026-11-30T05:01Z, and I did not read its cause this run. `llm-usage.json` reports 0 fallbacks and 0 HTTP 5xx over the 7-day window, which has 6 of 7 days recorded. Traffic was reaching working pages |
| Automated traffic | 4 watch days carry automated sessions (section 4). I have **not** removed them from the totals; the effect is on Direct, not on Organic |
| Sample size | 930 sessions in 28 days. Most page-level deltas have single-digit clicks. Treat any page with fewer than 20 clicks as indicative |

---

## 4. Lever 1 — Growth (W vs P)

### Totals

| metric | P | W | change | source |
|---|---:|---:|---:|---|
| GA4 sessions | 500 | **930** | **+86.0%** | `ga4-trend.json` |
| GA4 active users | 387 | **781** | **+101.8%** | same |
| GA4 new users | 378 | 771 | +104.0% | same |
| GA4 engaged sessions | 222 | 387 | +74.3% | same |
| Engaged-session rate (engaged ÷ sessions) | 44.4% | 41.6% | −2.8 pp | derived from the two rows above |
| Engagement seconds per session | 101.7 | 108.8 | +7% | derived |
| GSC impressions (page-row sums) | 17,446 | 34,582 | +98.2% | `gsc-trend-page.json` |
| GSC clicks (page-row sums) | 190 | 489 | +157% | same |
| GSC CTR | 1.09% | 1.41% | +0.32 pp | derived |

### By channel (sessions; `active_users` cannot be added across channels)

| channel | P | W | change | engaged P → W | engaged rate P → W |
|---|---:|---:|---:|---|---|
| **Organic Search** | 257 | **603** | **+134.6%** | 137 → 335 | 53.3% → 55.6% |
| Direct | 218 | 322 | +47.7% | 72 → **51** | **33.0% → 15.8%** |
| AI Assistant | 19 | 5 | −73.7% | 12 → 0 | 63% → 0% |
| Unassigned | 7 | 0 | gone | – | – |

**Read.** Real growth is organic: +346 sessions, and +198 engaged sessions. Direct added 104 sessions but lost 21 engaged sessions, so direct growth is low-quality traffic and is partly automated (the watch days below). AI Assistant referrals nearly vanished (19 → 5), which is small in absolute terms.

### Which page groups drive the change (GSC, page-row sums, W vs P)

| group | impressions P → W | clicks P → W |
|---|---|---|
| /learn/* | 16,127 → **32,111** (+99%) | 161 → **414** |
| /muhurat* | 183 → 1,020 | 9 → 43 |
| /panchang* | 73 → 209 | 1 → 4 |
| /rashifal* | 187 → 137 | 0 → 1 |
| home and tool pages | 876 → 1,105 | 19 → 27 |

Top risers by impressions: gochar-2026 565 → 4,187 (position 5.9 → 4.6); planets-in-7th-house-marriage 348 → 2,126; jupiter-in-10th-house-career 954 → 2,651; 7th-lord-placement-marriage-guide 670 → 2,359; muhurat/griha-pravesh 50 → 876; panch-mahapurush-yoga 552 → 1,241; career-during-sade-sati 744 → 1,392; sun-mahadasha 35 → 655.
**Structural vs seasonal:** not separable (no year-earlier window). Gochar and muhurat topics are calendar-linked. The 7th-house and 10th-house pages are evergreen, so they are more likely structural, but 583 commits in W means I cannot say what caused them.

### Returning users

| | P | W |
|---|---:|---:|
| Returning user-days (`ga4-trend.json`, status ok both) | 76 of 456 active user-days | 88 of 860 |
| Share | 16.7% | **10.2%** |
| Change | | **−6.5 pp, down** |

Both windows are status `ok` with ≥ 50 user-days, so I call the share **down**. `ga4-daily.json` gives 10.6% for W by its own count. These are user-days, not people. The fall is consistent with the new-visitor inflow (new users 378 → 771). It is not evidence of lost loyalty, but there is no growth in returning visitors either.

### Spikes and watch days (`ga4-anomalies.json`; rule: active users ≥ max(2 × median, median + 10, 15); median 30)

**Spikes: 0.** Watch days: 4. Discover is 0 clicks on every day of W, so none of them is Discover.

| date | active users | source and cause, from the anomaly file | GSC clicks that day | verdict |
|---|---:|---|---:|---|
| 2026-11-06 | 57 | MIXED: 19 of 50 sessions had zero engagement ((not set)/Chrome, desktop, US); direct /rashifal/aries 6 sessions at 17% engaged | 17 | **Part automated.** Not growth |
| 2026-11-10 | 40 | MIXED: 21 of 35 sessions had zero engagement (US desktop); direct /matching 5 sessions at 0%; direct and bing /numerology 4 each | 14 | **Part automated.** Not growth |
| 2026-11-15 | 51 | google/organic /learn/rahu-mahadasha-ketu-antardasha 6 sessions at 83% engaged. Also: Chrome mobile India 17 sessions (59% engaged), **Chrome mobile China 9 sessions at 0% engaged**, and direct /panchang/2026-12-02 5 sessions at 0% (a future-dated URL on 11-15) | 14 | Mostly real readers from India. China mobile and the future panchang hits look **automated** |
| 2026-11-28 | 48 | MIXED: 20 of 41 sessions had zero engagement (**Chrome desktop, Singapore 17**) | 16 | **Part automated.** Not growth |

Across those 4 days, about 60 to 69 sessions of 930 (6–7%) sit in zero-engagement clusters from one country or browser. All of that is **automated traffic, not growth**.

**Internal-traffic leak check (`admin_sessions`):** 0 on every day from 2026-11-12 → 11-29. The nonzero days (11-04, 11-05, 11-09) are all before #735's cut-off. **No leak. Nothing to file.**

### GSC clicks, one outlier

2026-11-23: 36 clicks on 1,260 impressions (CTR 2.86%; the other 27 days run 0.9%–1.9%). I cannot attribute it, because there is no per-page-per-day export (#953). That one day is 7% of W's 489 clicks.

---

## 5. Lever 2 — Where time is spent

`verify-first.json` (basis: GA4 engaged sessions) and `ga4.json`, W; landing paths folded across channels and query strings.

| page | sessions | engaged | engaged rate | avg engagement s | GSC impressions | position | note |
|---|---:|---:|---:|---:|---:|---:|---|
| /muhurat/griha-pravesh | 44 | 39 | **89%** | 91 | 876 | 6.3 | the best converter; a tool page, pages/session 2.30 |
| /learn/rahu-mahadasha-ketu-antardasha | 62 | 34 | 55% | 112 | 2,621 | 6.6 | the top organic landing |
| / | 57 | 33 | 58% | **242** | 221 | 5.3 | pages/session 4.42, the deepest visit on the site |
| /learn/10th-lord-in-6th-house-career | 31 | 21 | 68% | 170 | 737 | 7.2 | |
| /learn/career-during-sade-sati | 35 | 18 | 51% | 250 | 1,392 | 5.4 | |
| /learn/jupiter-in-10th-house-career | 41 | 16 | **39%** | 63 | 2,651 | 6.8 | big impressions, weak engagement |
| /learn/7th-lord-placement-marriage-guide | 47 | 15 | **32%** | 54 | 2,359 | 6.9 | same pattern |
| /learn/sade-sati | 25 | 15 | 60% | 217 | 1,932 | 9.4 | |
| /learn/gochar-2026-planetary-transits | 43 | 14 | **33%** | **37** | 4,187 | 4.6 | the biggest page by impressions has the shortest stay among the top 10 |
| /learn/panch-mahapurush-yoga | 28 | 12 | 43% | 201 | 1,241 | 7.4 | |

**Tool landings (sessions, engaged):** /kundli 22 (9), /numerology 18 (7), /matching **14 (1)**, /ask 9 (5), /muhurat index 5 (2), /sade-sati-check 4 (1), /dasha 2 (0), /panchang/<dated URL>s 15 sessions, 1 engaged (7 of them on /panchang/2026-12-02, 0 engaged).

**Weak spots.** Three of the five largest impression pages convert below 40% engaged: 7th-lord-placement 32%, gochar-2026 33% (37 s) and jupiter-in-10th 39%. `/learn/chronic-health-issues-kundli` has 26 sessions, 6 engaged (23%) and 21 s average.
**Site-wide:** engaged-session rate is 41.6% (387 of 930). Organic is 55.6%. Direct is 15.8%.

**Funnel from `ga4-events.json` (W, counts, not people):** sessions 932 → `form_start` 72 → `tool_submitted` 89 → `kundli_generated` 43 → `cta_click` 32 → `subscribe_completed` **0**. `ask_answered` is 109. `matching_completed` 6, `numerology_completed` 3, `dosha_check_completed` 4, `muhurat_searched` 19. Those four events began 2026-11-18, so each is a partial-history count.
**Kundli ratio (server-side fresh kundlis against GA4 `kundli_generated`):** **not computable.** The GA4 window (2026-11-02 → 11-29) starts before the collector's `window.from` (11-05), and only 10 days are in `non_probe_dates` (11-08, 11-24 → 12-02). I am not taking any ratio.

---

## 6. Lever 3 — Errors

| source | read | issue tracking it |
|---|---|---|
| `llm-usage.json`, 7 days (2026-11-26 → 12-02): 147 calls, 104 cache hits (**70%**) | **0 fallbacks, 0 HTTP 5xx** on 6 of 7 recorded days | none needed |
| Tokens: 256,475 in, 37,802 out over 7 days | peak day 2026-12-02: 13,640 tokens (the file also gives a "measured" peak of 136,460 for the same day, which is the figure that matters against the free tier. Neither figure is a per-minute rate, so I cannot check the 8,000 TPM ceiling from this file) | none |
| `verify-production`, last 20 runs | 19 success, **1 failure** (2026-11-30T05:01Z). Its cause was not read this run | none found by title search |

By route (7 days):

| route | calls | hit rate | tokens per measured call | error or fallback |
|---|---:|---:|---:|---|
| natal | 85 | 85% | 6,727 | 0 |
| rashifal | 28 | 92% | 4,379 | 0 |
| ask | 18 | **0%** | 1,997 | 0. Every call is a miss, as expected for a personal question |
| today | 10 | 40% | 1,926 | 0 |
| monthly | 4 | 25% | 2,101 | 0 |
| matching | 2 | 0% | 1,838 | 0 |

No route shows errors or fallbacks in this window. **Nothing to file under errors.**

---

## 7. Lever 4 — Search demand (`gsc-all.json` pages at 100% coverage; `gsc-trend-query.json` at 15%, so read as a sample)

| theme | impressions, position (W) | existing page | read |
|---|---|---|---|
| **Which sign is the Sun debilitated in** | "sun debilitated in which sign" 255 (P 136), position 6.9; "sun is debilitated in which sign" 120, 5.8; "sun debilitation degree" 65, 6.5 (new, P 0) | `/learn/debilitated-sun-career/` (0.57% CTR, the worst gap on the site) | **The page exists and ranks; the problem is click-through, not coverage.** Do not make a second page |
| Jupiter in the 10th house | "jupiter in 10th house" 201 (P 52), position **9.4**; "guru in 10th house" 94, 8.3; "jupiter 10th house" 35, 10.2; "10th house jupiter" 30, 9.9 | `/learn/jupiter-in-10th-house-career/` (position 6.8 as a page, but the head queries without "career" sit at 9–10) | the head queries are 3–5 places off page one on one existing page |
| Rahu mahadasha / ketu antardasha | "rahu mahadasha ketu antardasha" 268, 6.2; several variants at 6.4–10.5 | `/learn/rahu-mahadasha-ketu-antardasha/` | on the best-performing page; query set is broad |
| Which mahadasha is best for career | 79 (P 7), position 8.5 | answer section on `/learn/vimshottari-dasha-explained/` (#1072) | demand is growing from a tiny base |
| 7th lord in the 12th, love or arranged marriage | "7th lord in 12th house love or arranged marriage" 34 (new), position 6.0 | `/learn/7th-lord-placement-marriage-guide/` | covered by an existing page |
| "yes" | 136 impressions, position 3.8 | **no page I can name** | not an astrology intent; ignore |
| "bhagya chart" | 36 (P 15), position 6.1, 3 clicks | brand-adjacent; `/` ranks 5.3 | a small branded signal |

**Queries with no page:** none found in the visible 15% that is an astrology theme without an existing page. The other 85% of query impressions cannot be named, so this is **a lower bound, not a finding of absence.**

---

## 8. Lever 5 — Content opportunities (dates from `festival_registry.py` only; next ~8 weeks, 2026-12-02 → 2027-01-31)

| date | festival (registry) | learn page | state |
|---|---|---|---|
| 2026-12-14 | Vivah Panchami (major) | none | no dated page; **no impressions data exists for this theme in W** |
| 2026-12-20 | Gita Jayanti (major) | none | same |
| 2026-12-23 | Dattatreya Jayanti (major) | none | same |
| 2027-01-15 | Makar Sankranti and Pongal (major, solar; registry 2027-01-15) | `/learn/makar-sankranti-2027/` shipped 2026-12-01 (#1639) | **Google status "URL is unknown to Google", 0 impressions.** First on `request_indexing`; the owner must submit it |

The registry lists **no Lohri and no Ekadashi** in this window, so I name no date for them.
I name the demand and the existing page; product-manager decides what to build. For the three December festivals there is no measured demand either way, so I am **not** proposing pages.

**Annual pages whose year is ending:**

| page | state |
|---|---|
| `/learn/gochar-2026-planetary-transits/` | the single biggest page: 4,187 impressions, 29 clicks, position 4.6. Its successor `gochar-2027-planetary-transits` is **unknown to Google** (last changed 2026-11-17, never crawled) |
| `/learn/vivah-muhurat-2027/` | "Crawled - currently not indexed" (last crawl 2026-10-01); changed 2026-12-01; 11 impressions |
| `/learn/griha-pravesh-muhurat-2026-2027/` | "Crawled - currently not indexed" (last crawl 2026-08-09); 0 impressions |
| `/learn/diwali-muhurat-2026/`, `/learn/karva-chauth-2026/` | the event is past; `diwali-muhurat-2026` still had 70 impressions at position 11.3 in W |

---

## 9. Lever 6 — Index status (`measure/index-status.json`, 2026-12-02T16:57Z)

| measure | value |
|---|---|
| URLs inspected | 215 of 215, 0 errors, **0 canonical mismatches, 0 blocked** |
| Indexed (PASS) | 162 |
| **Not indexed** | **53**: "Crawled - currently not indexed" 28, "URL is unknown to Google" 14, "Discovered - currently not indexed" 11. By path: /learn 28, /panchang 21, /muhurat 2, /dasha 1, /hi 1 |
| Changed after Google's last crawl (`stale`) | 161 |

Ranked by value (impressions in W):

| page | status | impressions | note |
|---|---|---:|---|
| /learn/7th-lord-placement-marriage-guide/ | indexed, **changed 12-01 after the 11-23 crawl** | 2,359 | top-3 band page; request indexing |
| /learn/planets-in-7th-house-marriage/ | indexed, changed 12-01 after the 11-25 crawl | 2,126 | band #4 |
| /learn/sade-sati/ | indexed, changed 11-26 after the 11-20 crawl | 1,932 | the page whose position fell 6.4 → 9.4. **A re-crawl is the first thing to check** |
| /learn/career-during-sade-sati/ | indexed, changed 11-27 after the 11-23 crawl | 1,392 | |
| /learn/rahu-mahadasha-career-problems/ | indexed, changed 11-27 after the 11-11 crawl | 1,177 | 21 days behind |
| /muhurat/griha-pravesh | indexed, changed after the 11-08 crawl | 876 | |
| /learn/ashwini-nakshatra/ | **not indexed** (crawled 09-18) | 55 | the highest-impression not-indexed page |
| /learn/vivah-muhurat-2027/ | not indexed | 11 | `request_indexing` |
| /learn/gochar-2027-planetary-transits/ | **unknown to Google** | 0 | `request_indexing`, 15 days since publication |
| /learn/makar-sankranti-2027/ | **unknown to Google** | 0 | `request_indexing`; deadline in #1639 is 2026-12-20 |

Pages already re-crawled after their last change: gochar-2026 (crawled 11-30, changed 11-29), debilitated-sun-career (crawled 11-28, changed 11-22), jupiter-in-10th (11-25, changed 11-16), rahu-ketu-antardasha (11-23, changed 11-16) and panch-mahapurush-yoga (12-01, changed 10-31).
I have no write path to Search Console, so the `request_indexing` list is for the owner.

---

## 10. Lever 7 — Measurement gaps (this run against my last three reports: 2026-11-29, 11-30, 12-01)

| gap this run | in all three earlier reports? | open issue | action |
|---|---|---|---|
| The ten highest-impression **queries** (15% query coverage) | yes | Google withholds the rest, so it **cannot be fixed**. #1437 (`gsc-query-page.json`) is open and is the closest available proxy | none new |
| Per-page-per-day GSC (cannot date the /matching and sade-sati falls, or the 11-23 click outlier) | yes | **#953** open | none new |
| `ga4-journeys.json`: landing × event, so short-stay landings and funnel drop-out cannot be classed | yes | **#1534** open | none new |
| GA4 `page_location` export (PII check for #1066/#1093) | yes | **#1448** open | none new |
| Per-tool `tool_submitted` split (#1226) | yes | covered by #1534 | none new |
| `login` event absent (#1229) | yes | tracked on #1229, not yet scoreable | none |
| Kundli server-side vs GA4 ratio | yes | #1068 | not computable, per the rule |
| Engagement time per page | **no: measured now** (`ga4.json`, section 5) | – | resolved |

**No new issue filed.** Every gap that appears in all three reports already has an open issue.

---

## 11. Issues filed or comments posted this run

| action | where |
|---|---|
| One "pending, scoreable from 2027-01-31" note | **#1639** (issue comment 7352770403) |
| New issues | **none**. Section 3 and section 10 found nothing that is both unfiled and needs action by itself |
| Timers | 28 lines in `/tmp/analyst-timers.txt`: every pending issue above. #553 (scored 12-01) and #1400 (scored 11-26) are not on the list |

**What needs the owner (the only things I cannot do):** submit the four `request_indexing` URLs in Search Console: `makar-sankranti-2027`, `gochar-2027-planetary-transits`, `vivah-muhurat-2027` and `griha-pravesh-muhurat-2026-2027`. Also re-crawl `/learn/sade-sati/` and the 7th-house pages.

## 12. What I could not determine, and the one measurement that settles each

| unknown | the measurement |
|---|---|
| Whether the objective (ten highest-impression queries into the top 5) is moving | a query export with higher coverage. None exists, so the page proxy stands |
| Why `/learn/sade-sati/` fell 6.4 → 9.4 and `/matching` fell 4.3 → 11.0 | the per-page-per-day GSC export (#953) |
| What caused the 36-click day on 11-23 | the same export |
| Why the daily average position slipped to 8.8 and 8.3 on 11-28 and 11-29 | the same export |
| Whether the failed `verify-production` run on 11-30 mattered | its run log, which I did not read |
| The share of Direct traffic that is automated, beyond the 4 watch days | `ga4-journeys.json` (#1534) |
