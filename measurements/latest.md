# Analyst report — 2026-12-03

Every number below was read from the `/tmp` exports this run (plus `gh` and `git` for issues, runs and ships). "Not determined" means the files do not say; it does not mean zero.

**W** = 2026-11-03 → 2026-11-30 (28 days, last 3 excluded). **P** = 2026-10-06 → 2026-11-02 (previous 28 days).

## 0. Sources and coverage

| file | dimension | window | coverage | note |
|---|---|---|---|---|
| `gsc-band.json` / `gsc-all.json` | page | W | 100% of 35,122 impressions (page rows sum to 35,223) | band printed 99 pages at 6–20, 25,151 impressions = 72% of rows |
| `gsc-trend-page.json` | page | W vs P | 100% | 133 pages now, 137 before |
| `gsc-trend-query.json` | query | W vs P | **15%** — Google withholds the rest | cannot name the ten highest-impression queries |
| `gsc-daily.json` | date | W | 100% | 28 days |
| `ga4.json` | landing × channel | W | 100% of 939 sessions | 109 landings after folding query strings and slashes |
| `ga4-daily.json` | date | W | 28 of 28 days with traffic | daily rows sum to 943 sessions against 939 in `ga4.json` (4-session gap, not reconciled) |
| `ga4-trend.json` | totals, channel, returning | W vs P | ok | |
| `ga4-events.json` | eventName | W | 21 events, not truncated | `cta_click` exists only from 2026-11-03 04:42Z |
| `ga4-anomalies.json` | spike days | W | 28 days checked | 0 spikes, 4 watch days |
| `gsc-discover.json` | Discover | W | | 0 clicks and 0 impressions on all 28 days |
| `index-status.json` | URL inspection | generated 2026-12-03T04:27Z | 215 of 215 inspected, 0 errors | |
| `kundli-submissions.json` | server-side | 2026-11-06 → 12-03, today partial | | 10 days marked non-probe |
| `llm-usage.json` | app | 7 days 2026-11-27 → 12-03 | 7 of 7 days of 5xx recorded | |

## 1. The band against OBJECTIVE.md

OBJECTIVE: *move the 6–20 position band into the top 5 on the ten highest-impression queries.*

| item | W | read |
|---|---|---|
| The objective as worded (ten highest-impression **queries**) | **not determinable** | the query export sees 15% of W impressions; the ten cannot be named. The query file's visible top-25 holds one query at ≤5 ("yes", 137 impr, pos 3.8), which is not an astrology query |
| Same objective at page level | pages at position ≤5: **17 pages, 5,988 impressions, 65 clicks** | of 35,223 page-row impressions |
| Band, pages at 6–20 | **99 pages, 25,151 impressions, 356 clicks, weighted CTR 1.42%** | 71% of W impressions sit in the band |
| Band pages with ≥400 impressions | 17 pages, 21,861 impressions, 299 clicks | the band is these 17 pages; the other 82 hold 3,290 impressions |
| Whole property | 35,223 impressions, 494 clicks, CTR 1.40% (page rows) | P: 18,118 impressions, 197 clicks, CTR 1.09% (page rows) |

Band list, ranked by `band_opportunity` (page mode: `position` is the page's average across its queries). "Clicks at band rate" = impressions × 1.42% − actual clicks, a ceiling not a forecast.

| page | impr | clicks | CTR | position | clicks at band rate |
|---|---|---|---|---|---|
| /learn/debilitated-sun-career/ | 2,418 | 13 | 0.54% | 6.3 | +21 |
| /learn/jupiter-in-10th-house-career/ | 2,720 | 34 | 1.25% | 6.8 | +5 |
| /learn/7th-lord-placement-marriage-guide/ | 2,440 | 30 | 1.23% | 6.9 | +5 |
| /learn/planets-in-7th-house-marriage/ | 2,161 | 19 | 0.88% | 6.4 | +12 |
| /learn/sade-sati/ | 2,026 | 16 | 0.79% | **11.5** | +13 |
| /learn/rahu-mahadasha-ketu-antardasha/ | 2,547 | 49 | 1.92% | 6.6 | at/above band rate |
| /learn/panch-mahapurush-yoga/ | 1,255 | 17 | 1.35% | 7.4 | +1 |
| /learn/mangal-mars-in-vedic-astrology/ | 683 | 3 | 0.44% | 7.8 | +7 |
| /learn/saturn-in-10th-house-career/ | 804 | 14 | 1.74% | 7.1 | at/above |
| /learn/sun-in-10th-house-career/ | 659 | 8 | 1.21% | 6.1 | +1 |
| /learn/manglik-dosh/ | 504 | 5 | 0.99% | 7.4 | +2 |
| /learn/shukra-venus-in-vedic-astrology/ | 470 | 3 | 0.64% | 6.1 | +4 |
| /learn/rahu-in-vedic-astrology/ | 435 | 1 | 0.23% | 8.1 | +5 |
| /learn/sun-mahadasha/ | 671 | 16 | 2.38% | 6.6 | at/above |
| /learn/vimshottari-dasha-explained/ | 433 | 3 | 0.69% | 8.9 | +3 |
| /muhurat/griha-pravesh | 917 | 39 | 4.25% | 6.2 | at/above |

**CTR outliers** (good position, poor click-through; a title/snippet question): debilitated-sun-career (0.54% at 6.3), mangal-mars (0.44% at 7.8), rahu-in-vedic (0.23% at 8.1), shukra-venus (0.64% at 6.1), planets-in-7th (0.88% at 6.4). **debilitated-sun-career** shipped #835 on 2026-11-13, inside W, so W mixes before and after. **mangal-mars, shukra-venus and rahu-in** had their plain-word title and description in #1637 / #1647 on 2026-12-01, after W, so W is a pre-edit reading for those three. **planets-in-7th** has #1635 open and no edit that I found. None is a clean post-edit CTR (see §3).

**Decay** (impressions ≥100 in both windows, position worse by ≥1.5): `/learn/sade-sati/` 6.5 → 11.5 (impr 1,852 → 2,026); `/matching` 4.3 → 11.2 (impr 346 → 111); `/learn/vimshottari-dasha-explained/` 7.1 → 8.9 (173 → 433); `/festivals` 29.0 → 37.6 (247 → 266, 0 clicks). Sade-sati and vimshottari gained impressions while the average worsened, which fits new long-tail queries entering at low ranks; the query-by-page map that would settle it is #1432 / #1437 (open). `/matching` onset is undatable without the per-day page export (#953, #1076, both open). **Gone** pages: `/learn/pushya-nakshatra/` 184 → 0, `/learn/jupiter-remedies/` 72 → 0, `/learn/ketu-in-vedic-astrology/` 23 → 0, `/learn/surya-sun-in-vedic-astrology/` 22 → 0; the index file lists all four as "Crawled - currently not indexed".

## 2. Scores — closed issues with a `thesis:` and `metric:` (last 45 days)

**Rule applied:** a window is clean when its start (today − 31 = 2026-11-02) is on or after the deploy. Every ship below deployed after 2026-11-02, so none can be scored on a clean window today. Pending notes already exist on each issue; none was repeated. Timers for every pending issue are in `/tmp/analyst-timers.txt` (12 lines).

| issue | thesis / metric | deploy | state this run | next |
|---|---|---|---|---|
| #1641 returning users in `ga4-trend.json` | non-null for both windows, ≥50 user-days each | 2026-12-01 | **MET.** 87 returning user-days of 868 (10.0%) in W vs 77 of 467 (16.5%) in P, −6.5 pp. **Posted on the issue now.** | none |
| #1409 `kundli-submissions.json` exists | file present after first run | 2026-11-23 | **MET** (file, 28 day rows, 43 fresh generations, 15 non-probe over 10 marked days). Ratio to GA4 `kundli_generated` **not computable** (see §4.5). **Posted on the issue now.** | none |
| #1217 completion events | all four names non-zero in 28 days | 2026-11-18 | already MET on 2026-12-01; unchanged. Counts now: `matching_completed` 7, `muhurat_searched` 21, `dosha_check_completed` 4, `numerology_completed` 3 (partial history, since 2026-11-18) | — |
| #1229 login, language_switched, share | all three non-zero in 28 days; `subscribe_completed` split by `from_path` | 2026-11-18 | **not yet.** `share` 4, `language_switched` 2, `login` has **no row** in W, `subscribe_completed` 0. 12 of the 28 deploy-window days are in W | 2026-12-19 |
| #685 sade-sati title names Moon signs | CTR ≥1.2% on ≥1,200 impr, position within ±1 of 6.4; outside = INCONCLUSIVE | 2026-11-03 10:58Z | **pending.** Early read only: 0.79% on 2,026 impr at **11.5**, so position is already outside its own ±1 guard, which makes the verdict INCONCLUSIVE, not a miss. W contains the deploy | 2026-12-04 |
| #570 `cta_click` | ≥1 event row per tool-linked article that got a click | 2026-11-03 04:42Z | **pending.** The export now exists: 32 `cta_click` events in W, split available, 8 of 32 with `(not set)` paths. The metric needs per-article click counts against a clean window; not scored | 2026-12-04 |
| #518 learn → tool routes | sessions reaching /kundli, /matching, /dasha from /learn landings, 28 d post | last slice 2026-11-06 | **pending** | 2026-12-07 |
| #528 `q=` in landing rows | 1 → 0 with `/ask` still recorded | 2026-11-09 | **pending** | 2026-12-10 |
| #1075 rahu-ketu antardasha intents | effects+remedies rows ≤7.0 weighted, ≥5 clicks | 2026-11-16 | **pending.** Early read, query view at 15% coverage: "rahu mahadasha ketu antardasha effects" 33 impr, 1 click, pos 7.1; "…and ketu antardasha effects" 44 impr, 1 click, pos 7.8. Page 2,547 impr, 49 clicks, CTR 1.92% at 6.6 (P: 3,091 impr, 36 clicks, 6.8) | 2026-12-17 |
| #1073 jupiter-in-10th | 46 rows ≤7.5, ≥4 clicks | 2026-11-16 | **pending.** Page 2,720 impr (P 1,049), 34 clicks (P 6), pos 6.8 (P 7.0), CTR 1.25% (guard: ≥0.92%, met on this mixed window) | 2026-12-17 |
| #1071 gochar-2027 | ≥300 impr at ≤10 by 2027-02-25; guard gochar-2026 ≤7.2 | 2026-11-17 | **pending.** Guard: gochar-2026 pos 4.5 now (P 5.9), inside it. gochar-2027 has 0 impressions and is **"Discovered - currently not indexed"**, never crawled | guard 2026-12-18; main 2027-02-28 |
| #1325 / #1322 / #1336 muhurat landing, headline, share URL | griha-pravesh pos ≤5.0 and CTR ≥5.9% on ≥200 impr, bounce ≤20%; share-URL landings ≥10 | 2026-11-21 | **pending.** Early read, W mixes before and after: griha-pravesh 917 impr, 39 clicks, CTR 4.25%, pos 6.2; GA4 46 sessions, bounce 11%, 89% engaged, 88 s. Baseline in the issue was 237 impr, 6.1, 5.91%. Not read for #1336 | 2026-12-22 |
| #1606 gochar-2027 crawl | `lastCrawlTime` non-null, `coverageState` indexed | 2026-11-29 | **pending.** This run's index file: `lastCrawlTime` null, "Discovered - currently not indexed" | 2026-12-30 |
| #1639 makar-sankranti-2027 / #1571 | impressions in 2027-01 / 2027-02 windows | 2026-12-01 / 11-28 | **pending.** makar-sankranti-2027 is also "Discovered - currently not indexed" | 2027-01-31 / 2027-02-28 |
| #523, #513 rashifal | email re-open, `/rashifal/*` sessions | 10-25, 11-07 | unscoreable at this traffic (posted once on 2026-11-09). `/rashifal` page impr 187 → 136 | — |
| #311, #329, #276 | | | scored earlier: #311 MISS, #329 unscoreable (3 vs 10), #276 bar met but not attributable. Nothing new | — |

**Misses and contradicted theses, stated plainly (carried, none new this run):** #311 missed its bar; #329 never reached a sample; #276's bar was met but is not attributable to its CTA; #508's thesis (`/matching` held near position 4.3) is contradicted on the numbers (4.3 → 11.2), and #685's position guard is already outside ±1 as above. **The largest CTR gap on the site, debilitated-sun-career (0.54% on 2,418 impr), had #835 shipped on 2026-11-13 and is still the largest; the next, planets-in-7th (0.88%), has no edit shipped yet (#1635 open).** Whether #835 moved anything is a mixed-window reading and is not scored.

## 3. Confounds (named before any delta)

| confound | what I read |
|---|---|
| Concurrent ships | 608 commits on `origin/main` since 2026-11-03. Content ships inside W that bear on the pages above: #508 `/matching` title and #685 sade-sati title (11-03), #835 debilitated-sun (11-13), #1073 and #1075 (11-16), #1071 gochar-2027 and #1072 (11-17), #1325 griha-pravesh landing dates (11-21), #1600 gochar-2026 title (11-29). More than one ship touches most top pages, so **no delta in §1 is attributed to one ship** |
| Index lag | 159 of 215 sitemap URLs are flagged "changed after Google's last crawl" (the file notes commit staleness overstates `/rashifal*` and `/panchang*`). An edit Google has not re-fetched cannot have moved CTR. Largest stale pages by impressions: 7th-lord (2,440; crawled 11-23, changed 12-01), planets-in-7th (2,161; crawled 11-25, changed 12-01), sade-sati (2,026; crawled 11-20, changed 11-26), career-during-sade-sati (1,437), griha-pravesh (917; crawled 11-08, changed 11-28). gochar-2026's new title *was* crawled (changed 11-29 18:26Z, crawled 11-30 04:10Z), so at most one day of W shows it |
| Seasonality | `festival_registry.py` carries Devuthani Ekadashi on 2026-11-20 (row read, not independently verified), which falls in W and opens the wedding and house-warming season: it is a plausible, **unproven**, share of griha-pravesh going 51 → 917 impressions. `gochar-2026` is year-bound and supplies +3,662 of the +17,105 page-row impression gain (21%). No year-earlier window exists, so seasonal share cannot be stated |
| Was the page reachable? | `verify-production`: last 30 runs (2026-11-28 → 12-02) = 29 success, 1 failure (2026-11-30T05:01Z, run 46356903707); the failed step was `#216/#218 rule sources cite a book the repo holds`, the smoke step shows 0-bad-of-190, and every later run is green. LLM 5xx: 0 on 7 of 7 recorded days; fallbacks 0 |
| Sample size | most single pages have under 50 clicks in W. Single-digit click counts (mangal-mars 3, shukra 3, rahu-in 1) are indicative only |

## 4. The owner's levers

### 4.1 Growth (W vs P)

| metric | P | W | change | note |
|---|---|---|---|---|
| GA4 sessions | 508 | **939** | +84.8% | |
| GA4 active users | 398 | 789 | +98.2% | |
| GA4 new users | 388 | 780 | +101.0% | |
| GA4 engaged sessions | 225 | 387 | +72.0% | engaged rate 44.3% → 41.2% |
| Organic Search sessions | 262 | **612** | +133.6% | engaged 142 → 336 (54.2% → 54.9%): real readers, stable quality |
| Direct sessions | 222 | 322 | +45.0% | engaged 71 → **49** (32.0% → 15.2%): the weak cohort |
| AI Assistant sessions | 19 | 6 | −68.4% | |
| GSC impressions (page rows) | 18,118 | 35,223 | +94.4% | |
| GSC clicks | 197 | **494** | +150.8% | CTR 1.09% → 1.40% |
| Returning user-days / share | 77 / 16.5% | 87 / 10.0% | **−6.5 pp** | both windows ok, ≥50 user-days; new users doubled, so this is dilution, not loss (returning user-days rose 77 → 87) |
| Discover | | 0 clicks, 0 impr | | on all 28 days |

Which pages drove it: **/learn took +15,857 of +17,105 impressions (93%) and +248 of +297 clicks (84%)**. Six pages carry +10,354 impressions (61%): gochar-2026 +3,662, planets-in-7th +1,785, 7th-lord +1,675, jupiter-in-10th +1,671, griha-pravesh +866, panch-mahapurush +695. `/muhurat*` 184 → 1,074 impressions, clicks 9 → 45. `/numerology` 44 → 228 impressions, clicks 3 → 10. `/matching` the other way, 346 → 111.

Shape inside W: impressions fell to 798–908 on 11-16 → 11-19 (position stayed 6.0–7.4) and rose to 1,594–1,745 on 11-24 → 11-30; sessions 489 in the first 14 days, 454 in the last 14, while impressions went 16,729 → 18,393 and clicks 246 → 248. **GSC average position was 8.8, 8.3 and 9.4 on 11-28, 11-29, 11-30 against 6.0–7.4 on each of the 25 days before.** That is now three consecutive days at the highest impression counts of W, not one, so it is not only "last day not final"; impressions at those days rose while position worsened, which fits low-ranked pages (for example dated `/panchang/*`) entering. **Cause not determined**; the per-day page export (#953, open) is the measurement that settles it.

Structural or seasonal: mostly structural (a spread over ~130 `/learn` pages plus tools) except gochar-2026 (21% of the gain, year-bound).

**Watch days** (`ga4-anomalies.json`: 0 spikes; 4 days at or above median 30 + 10; Discover 0 on every one):

| date | active users | top source and landing | engagement | read |
|---|---|---|---|---|
| 2026-11-06 | 57 | direct → `/rashifal/aries` (6 sessions) | 19 of 50 sessions zero-engagement, mostly (not set) desktop US | **mixed; ~38% looks automated**, remainder readers |
| 2026-11-10 | 40 | direct → `/matching` (5 sessions) | 21 of 35 zero-engagement, US desktop | **mixed; ~60% looks automated** |
| 2026-11-15 | 51 | google/organic → rahu-ketu antardasha (6 sessions, 83% engaged, 242 s) | | readers on mobile in India. Discover = 0 and GSC clicks that day = 14, so the usual "flat search clicks means Discover" reading does **not** apply; **cause not determined**. Also 5 direct sessions on `/panchang/2026-12-02` at 0% engaged and 1.6 s (automated-looking) |
| 2026-11-28 | 48 | direct → `/matching` (2 sessions) | 20 of 41 zero-engagement, 17 of them Chrome desktop Singapore | **mixed; ~49% looks automated** |

Three of four watch days carry automated-looking direct traffic aimed at `/matching` or a tool page. They are not growth. `/matching` is also the page that lost 7 positions (§1); whether the two are related is not determined. The Direct channel's automated share cannot be sized (#1364, open).

**Internal traffic:** `admin_sessions` per day is nonzero on 2026-11-04 (2), 11-05 (3), 11-09 (2), all **before** #735 (2026-11-12). **Zero on every day from 2026-11-12 to 11-30. No leak.** The 7 Direct sessions landing on `/admin/ops` match those 7.

### 4.2 Where time is spent (`verify-first.json`, `ga4.json`, W)

| page | sessions | engaged | engaged rate | avg engagement | GSC impr / pos |
|---|---|---|---|---|---|
| /muhurat/griha-pravesh | 46 | 41 | 89% | 88 s | 917 / 6.2 |
| /learn/rahu-mahadasha-ketu-antardasha | 61 | 33 | 54% | 114 s | 2,548 / 6.6 |
| / | 56 | 32 | 57% | 242 s | 227 / 5.2 |
| /learn/10th-lord-in-6th-house-career | 32 | 22 | 69% | 168 s | 718 / 7.2 |
| /learn/career-during-sade-sati | 35 | 18 | 51% | 250 s | 1,437 / 5.4 |
| /learn/jupiter-in-10th-house-career | 42 | 17 | 40% | 62 s | 2,720 / 6.8 |
| /learn/7th-lord-placement-marriage-guide | 49 | 17 | 35% | 54 s | 2,440 / 6.9 |
| /learn/gochar-2026-planetary-transits | 45 | 14 | 31% | **36 s** | **4,304 / 4.5** |
| /learn/sade-sati | 26 | 14 | 54% | 203 s | 2,026 / 11.5 |
| /learn/mercury-remedies | 17 | 12 | 71% | 259 s | 565 / 6.0 |

The three highest-impression pages (gochar-2026, jupiter-in-10th, 7th-lord) hold readers 36–62 s with 31–40% engaged; #1638 is open on exactly this and #1600 / #1635 cover their CTR. Weakest landings by time with ≥10 sessions: `/learn/sun-mahadasha` 17 sessions, 8 s average; `/learn/marriage-mahadasha-timing` 10 sessions, 4 s; `/learn/chronic-health-issues-kundli` 26 sessions, 21 s, bounce 77% (position 4.4, 595 impr). Tool landings: `/kundli` 20 sessions, 136 s; `/numerology` 18, 135 s; `/matching` 15 sessions, 2 engaged, 87% bounce.

### 4.3 Errors (`llm-usage.json`, 2026-11-27 → 12-03; `verify-production`)

| route | calls | cache hits | hit rate | tokens per call | note |
|---|---|---|---|---|---|
| natal | 75 | 64 | 85% | 6,727 (11 measured) | |
| rashifal | 28 | 26 | 92% | 4,379 (27 measured) | |
| ask | 15 | 0 | 0% | 1,996 | personal, uncached by design |
| today | 5 | 2 | 40% | 1,934 | |
| monthly | 4 | 1 | 25% | 2,101 | |
| matching | 2 | 0 | 0% | 1,838 | |
| total | 129 | 93 | 72% | | 237,990 in + 34,833 out = 272,823 tokens over 7 days |

- Fallbacks **0**, HTTP 5xx **0 on 7 of 7 recorded days**. No route has errors or fallbacks this window.
- `peak_day_measured_tokens` **136,460 on 2026-12-02 = 68% of the 200,000 TPD ceiling** (CLAUDE.md figure for the daily rashifal path), against `peak_day_tokens` 13,640 for the same day. The file does not say why those two differ by 10×, and I cannot tell from it. #925 (peak day at 83% of the daily budget) is open and covers this class. That one day is 50% of the 7-day total.
- `verify-production`: see §3, one failure on 11-30, then green. No open issue is needed.

### 4.4 Search demand (query file is **15% coverage**; page-level statements are at 100%)

Visible themes at 5–20, with the existing page named. No page is proposed where one ranks.

| query (W) | impr | clicks | position (P) | existing page | read |
|---|---|---|---|---|---|
| rahu mahadasha ketu antardasha | 256 | 10 | 6.1 (8.5) | /learn/rahu-mahadasha-ketu-antardasha/ | only visible query with clicks above single digits; position improved 2.4 |
| sun debilitated in which sign / sun is debilitated in which sign | 245 / 111 | 1 / 0 | 6.9 / 5.6 | /learn/debilitated-sun-career/ (2,418 impr, 0.54%) | #835 targets these; **1 click on 356 impr (0.3%)** at 5.6–6.9 is the clearest query-level CTR gap |
| jupiter in 10th house / guru in 10th house / jupiter 10th house | 220 / 90 / 38 | 1 / 0 / 0 | 8.9 / 8.3 / 10.0 | /learn/jupiter-in-10th-house-career/ | position 8–10, one click on 348 impr |
| which mahadasha is best for career | 80 | 0 | 8.5 (9.1) | /learn/vimshottari-dasha-explained/ or /learn/marriage-mahadasha-timing/ — which one serves it is **not determined** without #1432 | |
| sun debilitation degree | 65 | 0 | 6.5 (new) | /learn/debilitated-sun-career/ mentions degree 3 times (grep); whether it answers the query is not determined | |
| sun mahadasha | 41 | 0 | 10.2 (6.5) | /learn/sun-mahadasha/ exists (671 impr at 6.6, CTR 2.38%) | the query lost 3.7 positions while the page average held; not determined why |
| 7th lord in 12th house love or arranged marriage | 33 | 0 | 5.8 (11.0) | /learn/7th-lord-placement-marriage-guide/ | gained 5 positions |
| sade sati comes after how many years | 29 | 0 | 21.0 (new) | /learn/sade-sati/ states the first-cycle age window | position 21 on a page averaging 11.5 |

"yes" (137 impr at 3.8, 0 clicks) is not an astrology query and carries nothing. Pages with **no ranking page I found**: none identified from the visible queries; the 85% hidden share cannot be checked.

### 4.5 Funnel (`ga4-events.json`, `kundli-submissions.json`)

| step (W, events) | count |
|---|---|
| sessions / page_view | 939 / 1,664 (1.77 pages per session) |
| feature_view | 518 |
| form_start | 69 |
| tool_submitted | 92 |
| kundli_generated | **42** (4.5 per 100 sessions; events, not people) |
| ask_answered | 108 |
| cta_click | 32 (8 with `(not set)` path; largest known: name-numerology-explained → /numerology 5, career-during-sade-sati → / 3) |
| matching_completed / muhurat_searched / dosha_check_completed / numerology_completed | 7 / 21 / 4 / 3 (since 11-18) |
| subscribe_completed | 0 |

**Ratio of server-side fresh kundlis to GA4 `kundli_generated`: not computable.** The GA4 window (2026-11-03 → 11-30) starts before the collector's `window.from` (2026-11-06) and holds 20 days that are not in `non_probe_dates` (only 11-08 and 11-24 → 11-30 are). `totals.fresh_generations` 43 is not divided by GA4.

### 4.6 Content opportunities (dates read from `festival_registry.py`; **not independently verified this run**)

| festival | date in registry | existing page | state |
|---|---|---|---|
| Vivah Panchami | 2026-12-14 | no `/learn` article found by name | `/festivals` is the only surface: 266 impr at position 37.6, 0 clicks |
| Gita Jayanti | 2026-12-20 | none found | same |
| Dattatreya Jayanti | 2026-12-23 | none found | same |
| Makar Sankranti and Pongal | 2027-01-15 | `/learn/makar-sankranti-2027/` | live since 2026-12-01, **"Discovered - currently not indexed"**, 0 impressions |
| Vasant Panchami | 2027-02-11 | none found | |
| Annual pages ending their year | | `/learn/gochar-2026-planetary-transits/` (4,304 impr, 21% of the window's gain); `/learn/diwali-muhurat-2026/` (69 impr, pos 11.3); `/learn/karva-chauth-2026/` (2 impr) | |

The 2026 → 2027 hand-over matters most: gochar-2026 is the top page by impressions and its demand moves to gochar-2027, which Google has **never crawled**. Kalabhairav Jayanti (registry date 2026-12-01) has passed.

### 4.7 Index status (`index-status.json`, generated 2026-12-03T04:27Z)

| count | value |
|---|---|
| inspected / indexed / not indexed | 215 / 162 / 53 |
| changed after Google's last crawl (`stale`) | 159 |
| canonical mismatch / blocked / errors | 0 / 0 / 0 |

Not indexed, ranked by W impressions: 16 `/learn` and `/muhurat` pages "Crawled - currently not indexed" with impressions (ashwini-nakshatra 50, swati-nakshatra 17, marriage-delayed 13, rohini-nakshatra 10, ketu-remedies 9, dhana-yoga 9, vivah-muhurat-2027 8, rahu-remedies 7, …), then 20 `/panchang/*` URLs (plus `/hi/rashifal/virgo`) and 13 more `/learn` URLs with 0 impressions; "Discovered" or "unknown to Google", and the **tool and hub pages `/muhurat`, `/dasha`, `/panchang` ("Discovered - currently not indexed", 0 impressions)**. **Gochar-2027 and makar-sankranti-2027 are "Discovered - currently not indexed" with no crawl.** The script's own `request_indexing` list ranks `vivah-muhurat-2027`, `gochar-2027`, `griha-pravesh-muhurat-2026-2027` and `makar-sankranti-2027` first. That is a Search Console action, which I cannot take.

### 4.8 Measurement gaps (own last three reports: 2026-11-29, 11-30, 12-01)

| gap | in all three? | open issue |
|---|---|---|
| ten highest-impression queries (query export at 14–15%) | yes | #1432, #1437 |
| `/matching` position-decay onset undatable (no per-day page export) | yes | #953, #1076 |
| Direct channel's automated share not sized | yes | #1364 |
| GA4 `page_location` PII (#1066, #1093 cannot be scored) | yes | #1237 |
| 5xx per route | closing: 7 of 7 days recorded this run | — |

Every gap that recurs already has an open issue. **No new gap issue is filed.** New this run: the daily GSC position jump on 11-28 → 11-30 is a fourth thing the per-day page export (#953) would settle, and #953 already names it by purpose.

## 5. Issues filed and comments posted

| action | where |
|---|---|
| comment: #1641 **MET** | https://github.com/mahAnuj/astro-ai/issues/1641#issuecomment-7367745338 |
| comment: #1409 **MET, thesis comparison not computable** (corrected once: the first copy said 17 unmarked days, it is 20) | https://github.com/mahAnuj/astro-ai/issues/1409#issuecomment-7367745627 |
| issues filed | **none.** Each finding with an action behind it is already tracked: #1638, #1600, #1635 (top-page engagement and CTR), #1076 and #953 (`/matching`), #1432 / #1437 (queries), #1364 (Direct), #1237 (page_location), #925 (peak day) |
| timers | `/tmp/analyst-timers.txt`: 12 lines, `score-685` and `score-570` due 2026-12-04, then 12-07, 12-10, 12-17 (×2), 12-18, 12-19, 12-22 (×3), 12-30 |

## 6. What I could not determine, and the one measurement that settles each

| not determined | settles it |
|---|---|
| the ten highest-impression queries (OBJECTIVE's own wording) | the query × page export (#1432 / #1437); the 85% withheld share cannot be recovered |
| why GSC average position went 8.8 / 8.3 / 9.4 on 11-28 → 11-30 | the per-day page export (#953) |
| whether the `/matching` fall (4.3 → 11.2) and the automated direct visits to `/matching` on 11-10 and 11-28 are related | #953 plus a Direct-channel cohort file (#1364) |
| why the 2026-11-15 organic watch day is not Discover | a per-day, per-page GSC click series for that date |
| whether the griha-pravesh jump (51 → 917 impr) is the season or the #1325 landing | a per-day page export; there is no year-earlier window |
| why `peak_day_measured_tokens` (136,460) and `peak_day_tokens` (13,640) differ | the usage file's own definition; a comment on #925 would carry it |
| the 4-session gap between `ga4-daily.json` (943) and `ga4.json` (939) | not reconciled; it is under 0.5% |
| which page serves "which mahadasha is best for career" and "sun debilitation degree" | #1432 |
| festival dates in §4.6 | not checked against an almanac this run; read from the registry, which cites its own sources |
