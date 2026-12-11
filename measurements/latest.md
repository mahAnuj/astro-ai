# Analyst report — 2026-12-11

Every number below was read this run from the `/tmp` exports, `gh`, `git` and `festival_registry.py`. "Not determined" means the files do not say; it does not mean zero. GSC dates are Pacific time.

**Windows.** **W** = 2026-11-11 → 2026-12-08 (28 days, last 3 excluded; GA4 lags 24–48 h, GSC 2–3 days). **P** = 2026-10-14 → 2026-11-10. Today − 31 days = 2026-11-10, so a score is clean only for a deploy on or before 2026-11-10.

## 0. Headline

| | finding |
|---|---|
| Growth is real but is not all people | GA4 sessions 1,059 vs 677 (**+56.4%**, W vs P). **Organic Search added 319 of the 382 extra sessions** (691 vs 372, +85.8%) and its engaged sessions nearly doubled (387 vs 200, +93.5%). Direct added 74 sessions and **lost 36 engaged ones** (40 vs 76). |
| Objective line | The ten highest-impression queries **cannot be named** (query export covers 15% of impressions). On the page export, **no page in the ten largest band pages (by opportunity) reached the top 5 in W**. One moved away: `/learn/sade-sati/` 6.6 → 11.8. |
| Top 5 is held by three pages | Only 3 pages hold a page-average position ≤ 5 in W: `gochar-2026` 4.2 (5,813 impr), `chronic-health-issues-kundli` 4.6 (697), `purva-phalguni-nakshatra` 4.6 (106). |
| Scores this run | **0 new scores** (no deploy on or before 2026-11-10 is unscored). **1 new pending note** (#1748). Timers: 30 lines written. |
| New issue filed | **None.** Every finding that needs action is already an open issue (#1791, #1364, #1638, #1714, #1636, #1749). |

## 1. The 6–20 position band against OBJECTIVE.md

Source `gsc-band.json`, GSC `dimension: page`, W. Coverage: **100%** of 40,174 impressions fetched; the band list printed **84 pages = 28,416 impressions (71%)**, `truncated: false`. A page's `position` here is the **average across its queries**, not any one query's.

| | W | P |
|---|---|---|
| Band pages (6–20) | 84 pages, 28,416 impr, 399 clicks, **weighted CTR 1.40%** | not fetched as a band; page rows below |
| Site (page rows, `gsc-trend-page.json`) | 40,280 impr, 556 clicks, CTR 1.38% | 23,921 impr, 296 clicks, CTR 1.24% |
| Change | impressions **+68.4%**, clicks **+87.8%** | |

By position bucket (band pages, W): 6–8: 23,297 impr; 8–11: 2,279; 11–20: 2,840. The band is almost entirely a position 6–8 band.

### Ten largest band pages by `band_opportunity`

| page | W impr | W clicks | W CTR | W pos | P impr | P pos | read |
|---|---|---|---|---|---|---|---|
| `/learn/7th-lord-placement-marriage-guide/` | 3,622 | 49 | 1.35% | 6.9 | 1,310 | 7.3 | volume ×2.8, position flat |
| `/learn/jupiter-in-10th-house-career/` | 3,418 | 45 | 1.32% | 6.7 | 1,623 | 6.9 | volume ×2.1, position flat |
| `/learn/sade-sati/` | 2,219 | 17 | 0.77% | **11.8** | 1,967 | 6.6 | **position worse by 5.2** (see §2) |
| `/learn/planets-in-7th-house-marriage/` | 2,251 | 20 | 0.89% | 6.6 | 909 | 6.1 | volume ×2.5, position 0.5 worse |
| `/learn/debilitated-sun-career/` | 2,164 | 18 | 0.83% | 6.2 | 2,515 | 6.6 | CTR 0.83% at 6.2: the largest click gap in the band |
| `/learn/rahu-mahadasha-ketu-antardasha/` | 1,798 | 37 | 2.06% | 7.1 | 3,699 | 6.5 | **impressions −51%**; #1791 |
| `/learn/panch-mahapurush-yoga/` | 1,235 | 15 | 1.21% | 7.9 | 813 | 6.9 | position 1.0 worse |
| `/learn/saturn-in-10th-house-career/` | 1,066 | 21 | 1.97% | 6.7 | 241 | 8.1 | volume ×4.4, position 1.4 better |
| `/learn/rahu-in-vedic-astrology/` | 708 | 1 | **0.14%** | 8.3 | 72 | 6.3 | worst CTR of any large page |
| `/learn/mangal-mars-in-vedic-astrology/` | 729 | 6 | 0.82% | 7.8 | 407 | 7.3 | |

Across these ten, impressions are 19,210 and clicks 229. **Volume rose; position did not.** The gain is more impressions at the same rank, not rank.

## 2. CTR outliers and decay

### CTR outliers (benchmark: the band's own weighted CTR **1.40%**, not a published table; rule position ≤ 8.1 and ≥ 300 impr; click gap = impr × 1.40% − clicks; W)

| page | impr | clicks | CTR | pos | click gap |
|---|---|---|---|---|---|
| `/learn/debilitated-sun-career/` | 2,164 | 18 | 0.83% | 6.2 | +12.4 |
| `/learn/planets-in-7th-house-marriage/` | 2,251 | 20 | 0.89% | 6.6 | +11.6 |
| `/learn/guru-jupiter-in-vedic-astrology/` | 322 | 0 | 0% | 7.3 | +4.5 |
| `/learn/mangal-mars-in-vedic-astrology/` | 729 | 6 | 0.82% | 7.8 | +4.2 |
| `/learn/shukra-venus-in-vedic-astrology/` | 488 | 3 | 0.61% | 6.3 | +3.9 |
| Over-performers | `/muhurat/griha-pravesh` 3.48% (−22.1), `/learn/10th-lord-in-6th-house-career/` 3.81% (−18.3), `/learn/rahu-mahadasha-ketu-antardasha/` 2.06% (−11.8) | | | | |

Outside the band, `gochar-2026` is the biggest gap on the site: **5,813 impr, 28 clicks, 0.48% at position 4.2**, a gap of about 53 clicks at 1.40%. Its title/description ship (#1600, 11-29) is pending (§3).

### Decay (page, W vs P, `gsc-trend-page.json`, `gsc-page-daily.json`)

| page | impr P → W | clicks P → W | pos P → W | read |
|---|---|---|---|---|
| `/learn/rahu-mahadasha-ketu-antardasha/` | 3,699 → 1,798 | 54 → 37 | 6.5 → 7.1 | weekly impressions in W: 670 / 318 / 437 / 373 (11-11…17, 11-18…24, 11-25…12-01, 12-02…12-08). **Google recrawled the page 2026-12-11 02:38Z, after its last edit (2026-11-16)**, and `index-status.json` shows it indexed and not stale. The "Google ranks an old copy" explanation is closed as of this capture. Open: **#1791** |
| `/learn/sade-sati/` | 1,967 → 2,219 | 13 → 17 | 6.6 → **11.8** | the page-average mixes the head query with long-tail queries at 21–66 ("next sade sati" 59.4, "sade sati comes after how many years" 21.0). #1809 shipped an H2 on 12-11, after W. Pending note posted on #1748 |
| `/learn/rahu-in-vedic-astrology/` | 72 → 708 | 1 → 1 | 6.3 → 8.3 | volume ×10, one click |
| `/learn/vimshottari-dasha-explained/` | 297 → 454 | 2 → 3 | 7.0 → 11.0 | position 4.0 worse |
| `/numerology` | 109 → 309 | 6 → 9 | 5.6 → 8.1 | position 2.5 worse, impressions ×2.8 |
| Dropped out entirely (impr ≥ 40 in P, 0 in W) | `/learn/pushya-nakshatra/` 161 → 0, `/learn/rohini-nakshatra/` 54 → 0, `/learn/jupiter-remedies/` 49 → 0, `/learn/dhana-yoga-wealth-combinations/` 41 → 0 | | | `index-status.json`: pushya aside, rohini and dhana-yoga are *Crawled – currently not indexed* |

## 3. Post-ship scoring

A clean window needs a deploy on or before **2026-11-10**. Of the closed issues carrying a `thesis:` and a `metric:`, the ones deployed on or before that date are **already scored** (read from their threads, not re-measured):

| issue | deploy | verdict on the thread | date posted |
|---|---|---|---|
| #426 sade-sati Saturn-exit dates | 2026-11-02 | **MISS on guard (b)** | 2026-12-03 |
| #508 `/matching` title | 2026-11-03 | **INCONCLUSIVE**, the ranking gain it started from is gone | 2026-12-04 |
| #685 sade-sati title | 2026-11-03 | **INCONCLUSIVE, not a pass** | 2026-12-04 |
| #518 learn → tool routes | 2026-11-06 | **MISS** on pages/session | 2026-12-07 |
| #528 `/ask` question out of the URL | 2026-11-09 | **metric MET, thesis NOT met** (130 events still carried the question) | 2026-12-10 |
| #553 panch-mahapurush matching claim | 2026-10-31 | **HIT, weakly attributable** | 2026-12-01 |
| #570 `cta_click` event | 2026-11-03 | **HIT** on presence; denominator unmeasured | 2026-12-04 |
| #843 per-word compounds | 2026-11-10 | not scoreable from GA4/GSC | 2026-11-17 |

**Nothing is scoreable for the first time today.** #735 (PR #877, merged 2026-11-11 02:38Z) is one day short: W starts 2026-11-11 and today − 31 = 2026-11-10, which is before the deploy date, so W still holds the deploy day. It becomes clean tomorrow; its timer fires 2026-12-12.

### What I did on issues this run

| issue | action |
|---|---|
| **#1748** | no analyst note existed for #1809 (merged 2026-12-11). Posted **one**: pending, scoreable from **2027-01-11**, with the pre-deploy baseline (W: 2,219 impr, 17 clicks, 0.77%, position 11.8; clicks by week 6 / 5 / 2 / 4) and the confounds. Names that the head-query bar (≤ 8) is unreadable at 15% query coverage, so the clicks bar (≥ 30 per 28 days at ≥ 2,000 impr) is the scoreable one |
| every other pending issue | note already on the thread; **nothing re-posted** |
| timers | **30 lines** written to `/tmp/analyst-timers.txt`, one per pending issue (idempotent per key) |
| #1774 (closed 12-11) | metric is a grep count of a URL sanitiser, no GA4/GSC measure: not scoreable, no note |
| #1777 / #1778 / #1779 / #1790 | each states "no GSC claim made": not scoreable, no note |

### Pending, with the date each becomes scoreable (notes already on the issues)

| issue | thesis in short | deploy | scoreable from |
|---|---|---|---|
| #735 | `/admin/*` out of GA4 | 2026-11-11 | **2026-12-12** |
| #835 | debilitated-sun "which sign" queries, 0 → ≥ 6 clicks | 2026-11-13 | 2026-12-14 |
| #1066, #1093 | `city=` / `email=` out of GA4 `page_location` | 2026-11-15 | 2026-12-16 |
| #1073, #1074, #1075 | jupiter-in-10th, dated panchang titles, rahu-ketu intents | 2026-11-16 | 2026-12-17 |
| #1068, #1071 (guard), #1072 | kundli_generated per POST; gochar-2027 guard; "which mahadasha is best for career" | 2026-11-17 | 2026-12-18 |
| #1226, #1229 | `tool_submitted` ≥ 6 of 9 tools; login / language / share | 2026-11-18 | 2026-12-19 |
| #1065 | index recrawl suggestions recover impressions | 2026-11-19 | 2026-12-20 |
| #1322, #1325, #1336 | muhurat finder and landing | 2026-11-21 | 2026-12-22 |
| #1411, #1416 | `tool_error` events | 2026-11-23 | 2026-12-24 |
| #1430, #1070 | empty-7th section; funnel instrumentation | 2026-11-24 | 2026-12-25 |
| #1017 | muhurat finder, all slices | 2026-11-21 | 2026-12-26 |
| #1600, #1606 | gochar-2026 CTR; gochar-2027 indexed | 2026-11-29 | 2026-12-30 |
| #1634, #1637 | plain-word titles | 2026-12-01 | 2027-01-01 |
| #1771 | `/ask` question out of `page_location` | 2026-12-09 | 2027-01-09 |
| #1748 (new) | sade-sati "how often" H2 | 2026-12-11 | 2027-01-11 |
| #1639, #1690 | calendar-bound windows | 2026-12-01 / 12-04 | 2027-01-31 |
| #1571, #1071 main metric | gochar-2027 impressions | 2026-11-28 | 2027-02-28 |

### Direction only on the mixed window (W holds the deploy; **not scores**)

| issue | W reading | bar in the issue |
|---|---|---|
| #1017 / #1325 `/muhurat/griha-pravesh` | position 6.7, CTR 3.48%, 1,064 impr; 49 sessions, **76% engaged**, bounce 24% | position ≤ 5.0 with CTR ≥ 5.9% on ≥ 200 impr; bounce ≤ 20% (baseline 8.7%). Position is 1.7 off the bar; CTR 3.48% on 4.5× the baseline impressions. The bounce is above the 20% bar on W's 49 sessions (all channels). Scoreable 12-22 / 12-26 |
| #1075 rahu-ketu | page CTR 2.06% (guard ≥ 1.4%), position 7.1 | the page's volume halved in W (#1791); read the 12-17 score with that open |
| #1073 jupiter-in-10th | CTR 1.32%, position 6.7 (guards ≤ 7.4, ≥ 0.92%) | guards currently hold |
| #1600 gochar-2026 | position **4.2**, CTR 0.48%, 5,813 impr | bar ≥ 1.5% at ≥ 1,000 impr, position within ±1.5 of 4.7; W is 0.48%, far below on 5× the impressions. Deploy 11-29 is inside W. Scoreable 12-30 |

### Presence tests I can read now

| issue | metric | W reading | read |
|---|---|---|---|
| #1229 | `login`, `language_switched`, `share` each non-zero | `share` 14, `language_switched` 3, **`login` absent from the 22 event names** | partial, 2 of 3. `login` absence is in four reports running, but a zero for an event with no verified start is not a measurement (journeys `since: null`). Final window scored 12-19 |
| #1226 | `tool_submitted` for ≥ 6 of 9 tools | 181 events in total; **per-tool split unavailable** (`customEvent:tool` unregistered, GA4 HTTP 400) | cannot be scored as written; same blocker as #1070 |
| #1411 / #1416 | `tool_error` countable in GA4 | **1** event in W; per-tool split unavailable (same blocker) | the event exists; which tool fired it cannot be read |
| #1217 (already MET 2026-12-01) | four completion events non-zero | matching 7, numerology 5, muhurat 38, dosha 5 (all began 2026-11-18, so lower bounds) | still holds |

### Misses, plainly

- **#528: the thesis was not met.** The metric passed on landing rows while 130 events in W still carried the visitor's question in `page_location` (`ga4-page-locations.json`: `q` 132 events, all on `/ask`; the later fix #1773 merged 12-09, after W). The instrument read the wrong place.
- **#426, #518, #685, #508**: on record above; not re-measured here. Over this run's W, `/learn/*` landings: **1.54 pages/session all channels (789 sessions), 1.82 organic (511)**, against #518's target of ≥ 2.0. Still a miss on the number.
- **A ship that may have moved the wrong way: the Rahu–Ketu page** (#1791). Three accuracy edits merged 11-14 → 11-16, and the page's volume fell and has not come back, now with Google's recrawl after all three. Not attributable to one edit.
- **`/learn/sade-sati/`** is the page with the most scored edits (#426 MISS, #685 INCONCLUSIVE, #1511 and #1809 unscored) and the worst position drop in the band. Four edits to one page, none cleanly measurable.

## 4. Confounds

| confound | evidence | effect on reading |
|---|---|---|
| **Concurrent ships** | 216 commits touching `src/` or `pyproject.toml` merged in W (`git log origin/main --since=2026-11-11 --until=2026-12-09`). Band pages carry up to 9 edits each: jupiter-in-10th 9 (11-14 → 11-16), 7th-lord 5, planets-in-7th 7, debilitated-sun 6, sade-sati 5, rahu-ketu 3 | **No single ship can be credited with a band movement.** Most are accuracy edits, not ranking edits |
| **A site-wide step on 2026-11-24** | `7th-lord` daily impressions 54–84 (11-20…23) → 152 (11-24) → 163–245 after; `jupiter-in-10th` 107 → 146 → 198; `planets-in-7th` 46 → 95 → 126. **#1440 (empty-7th section, merged 11-24) touched only two of those three pages**; `jupiter-in-10th` was not edited in that window and rose the same day. Site impressions 1,260 (11-23) → 1,594 (11-24) → 1,720 (11-25) | not attributable to #1440 or #1643. Cause **not determined**; reads as a Google-side re-rank |
| **Seasonality** | `festival_registry.py` places no festival in W that the band pages are about. `gochar-2026` is year-bound: **+4,666 of the +16,359 page-row impression gain (28.5%)**. No year-earlier window exists, so the seasonal share of the rest is not determinable | do not read the +68% as work |
| **Was the page reachable?** | `verify-production.yml`, last 30 runs (2026-12-05 → 12-11): 27 success, **2 failure, 1 cancelled**. Both failures are deploy-wait timeouts, not page assertions: run on `0872bf3` (12-08 20:24Z) and on `a32d000` (12-10 02:54Z) logged "serving build_sha bc2a96d / 84c042f, want …" for every try. `/health` now returns `ok: true`, `build_sha` 8812694f. `llm-usage.json`, 7 days: 0 5xx, 0 LLM fallbacks | no page outage visible. I did not probe individual pages. `8812694f` does not resolve in this shallow clone, so I did not tie it to a commit |
| **Automated traffic** | §5 and Lever 1 | GA4 session growth overstates human growth |
| **Sample size** | 84 band pages, 556 clicks in 28 days; most per-page clicks are 0–50 | a position or CTR change on a page with < 20 clicks is noise; I say so where it applies |

## 5. Funnel and journeys

Sources: `ga4-events.json` (W, 22 event names, 5,558 events, not truncated), `ga4-journeys.json` (landing × event, 24 landings, 80 rows, not truncated), `kundli-submissions.json`.

| step | W | note |
|---|---|---|
| GA4 sessions | 1,059 | |
| `page_view` events | 1,924 | |
| `form_start` events | 29 | |
| `tool_submitted` events | 181 (74 sessions in the landing × event rows) | per-tool split unavailable |
| `kundli_generated` events | 57 (42 sessions) | |
| `ask_answered` events | 108 (42 sessions) | |
| `muhurat_searched` events | 38 (21 sessions) | began 2026-11-18 |
| `matching_completed` / `numerology_completed` / `dosha_check_completed` | 7 / 5 / 5 | began 2026-11-18, lower bounds |
| `cta_click` events | 33 | to `/` 14, `/kundli` 6, `/numerology` 4, `/dasha` 3, `/sade-sati-check` 3, `/ask` 2, `/manglik-check` 1 |
| `subscribe_completed` | 0 | no verified start date; not yet a measurement |

- **Learn landings → a tool.** Of 789 `/learn/*` landing sessions, **24 sessions generated a kundli (3.0%)** and 25 had a `cta_click`. The best-converting landing is `/muhurat/griha-pravesh`: **18 of its 49 sessions (37%)** fired `muhurat_searched` and `tool_submitted`.
- **Kundli, server-side vs GA4: ratio not computable.** The GA4 window (W, starts 2026-11-11) starts before the collector's `window.from` (2026-11-14), and `totals.non_probe_dates` begins 2026-11-24. For the record, server-side: **58 fresh kundlis 2026-11-14 → 12-11** (12-11 partial; one unknown day), **42 non-probe over the 18 days 11-24 → 12-11**. I did not divide.

### Short-stay landings, classed from their channel split and events

| landing (W) | Organic (sessions / engaged / s per session) | Direct (same) | journey events | class |
|---|---|---|---|---|
| `gochar-2026` | 28 / 13 / 52 s | 21 / 2 / 3 s | none | **bad-intent Direct share**, not broken: organic readers engage at 46% |
| `7th-lord-placement-marriage-guide` | 52 / 24 / 81 s | 10 / 0 / 0 s | none | same: organic 46% engaged |
| `jupiter-in-10th-house-career` | 45 / 24 / 71 s | 7 / 1 / 3 s | none | same: organic 53% engaged |
| `planets-in-7th-house-marriage` | 19 / 7 / 17 s | 16 / 1 / 2 s | none | **weak even among organic readers (37% engaged, 17 s)**: the one page where the short stay is not only Direct. Cause not determined |
| `rahu-in-vedic-astrology` | 2 / 1 / 144 s | 9 / 0 / 0 s | none | Direct-only (9 of 11 sessions) |
| `shukra-venus-in-vedic-astrology` | 2 / 0 / 0 s | 8 / 0 / 0 s | none | Direct-only |

None of these shows evidence of a broken page: organic readers engage on all but `planets-in-7th`. **Scroll depth and first-screen visibility are not measured** (gap, §7). #1638 (open) covers the top three.

## 6. The owner's levers

### Lever 1 — Growth against the previous window

| metric | W | P | change |
|---|---|---|---|
| GA4 sessions | 1,059 | 677 | **+382 (+56.4%)** |
| GA4 active users | 887 | 551 | +336 (+61.0%) |
| GA4 new users | 886 | 541 | +345 (+63.8%) |
| GA4 engaged sessions | 429 | 284 | +145 (+51.1%) |
| Engaged rate | 40.5% | 41.9% | −1.4 pp |
| Engagement seconds per session | 101.9 | 100.9 | flat |
| GSC clicks | 556 | 296 | **+260 (+87.8%)** |
| GSC impressions (page rows) | 40,280 | 23,921 | +68.4% |

`ga4-daily.json` sums to 1,064 sessions vs 1,059 in `ga4.json` and `ga4-trend.json` (+5, 0.5%; same gap as the last three reports, not filed: see §7).

**By channel (W vs P, sessions / engaged sessions)**

| channel | W | P | read |
|---|---|---|---|
| Organic Search | 691 / 387 | 372 / 200 | **+85.8% sessions, +93.5% engaged**; 0 of 691 sit in zero-engagement cohorts of ≥ 20 sessions. GA4 organic and GSC clicks agree (+86% vs +88%) |
| Direct | 364 / 40 | 290 / 76 | **+74 sessions, −36 engaged**. 11.0% engaged |
| AI Assistant | 7 / 2 | 10 / 7 | small numbers |
| Unassigned | 0 / 0 | 5 / 1 | gone |

**Automated share of Direct** (`ga4-cohorts.json`, W only, coverage 101%; a flag, not a verdict): **123 of 364 Direct sessions (34%)** sit in two cohorts of ≥ 20 sessions at 0% engagement: **Chrome desktop Singapore 98** and **Android WebView China 25**. That is a lower bound. In the top-50 cohorts, 218 of 327 listed Direct sessions have no engaged session at all. A P-window cohort export does not exist, so **Direct growth net of automation is not determinable**. #1364 (open).

**Returning users** (user-days, not people). `ga4-trend.json`: W 90 returning user-days, share 9.2%; P 88, share 14.0%; **share −4.8 pp**; both windows `status: ok` with ≥ 50 user-days, so I call the share **down**. Returning user-days are flat (88 → 90) while active user-days rose 630 → 973. `ga4-daily.json` gives 9.6% for W on a different denominator.

**Internal traffic.** `admin_sessions` is **0 on all 28 days** in W (`admin_status: ok`), and no landing starts `/admin`. #735 holds.

**Discover.** `gsc-discover.json`: **0 clicks, 0 impressions on every day of W.** No spike or watch day is Discover.

**Spike and watch days** (`ga4-anomalies.json`: bar = max(2 × median, median + 10, 15) = 64; median 32). **No day reaches the spike bar; the highest is 62.** Seven watch days:

| date | active users | top source → landing | automated-looking | GSC clicks / impr that day | Discover | read |
|---|---|---|---|---|---|---|
| 2026-11-15 | 51 | google/organic → `rahu-mahadasha-ketu-antardasha` (6 sessions) | none flagged; 30% engaged, 53 s | 14 / 1,110 | 0 | real readers; GSC clicks do not explain the rise; **cause not determined** (GA4 organic also counts other engines) |
| 2026-11-28 | 48 | direct → `/matching` (2) | **20 of 41 sessions zero-engagement**, Chrome desktop Singapore 17 | 16 / 1,475 | 0 | **~49% automated-looking**, not growth |
| 2026-12-02 | 43 | google/organic → `7th-lord` (4) | **16 of 41** (Singapore 6, China 3, Safari mobile India 4) | 29 / 1,717 | 0 | ~39% automated-looking |
| **2026-12-05** | **62** | google/organic → `jupiter-in-10th` (5, 60% engaged, 128 s) | **15 of 45** (Singapore 8, Indonesia 3, Vietnam 2) | 29 / 1,918 | 0 | ~33% automated-looking, the rest real readers |
| 2026-12-06 | 52 | google/organic → `saturn-in-10th` (5) | none flagged; 37% engaged, 94 s | 27 / 1,970 | 0 | real readers |
| 2026-12-07 | 42 | google/organic → `7th-lord` (4) | none flagged; 23% engaged, 67 s | 21 / 1,835 | 0 | real readers, low engagement |
| 2026-12-08 | 60 | direct → `planets-in-7th-house-marriage` (5, 4.8 s) | **20 of 55** (Singapore 8, US 7, China 3) | 31 / 1,840 | 0 | ~36% automated-looking |

**Seasonal vs structural: not determined** (no year-earlier window). Fact: 28.5% of the page-row impression gain is one year-bound page.

### Lever 2 — Where time is spent

`verify-first.json` (basis GA4 `engagedSessions`, W; seconds are engagement per session):

| page | sessions | engaged | engaged rate | avg engagement | GSC impr / clicks / pos |
|---|---|---|---|---|---|
| `/muhurat/griha-pravesh` | 49 | 37 | 76% | 82 s | 1,064 / 37 / 6.7 |
| `/` | 61 | 33 | 54% | 228 s | 263 / 16 / 5.9 |
| `/learn/rahu-mahadasha-ketu-antardasha` | 51 | 27 | 53% | 123 s | 1,799 / 37 / 7.1 |
| `/learn/jupiter-in-10th-house-career` | 52 | 25 | 48% | 62 s | 3,418 / 45 / 6.7 |
| `/learn/7th-lord-placement-marriage-guide` | 62 | 24 | 39% | 68 s | 3,622 / 49 / 6.9 |
| `/learn/career-during-sade-sati` | 39 | 21 | 54% | **273 s** | 1,566 / 39 / 5.3 |
| `/learn/10th-lord-in-6th-house-career` | 34 | 21 | 62% | 117 s | 762 / 29 / 7.0 |
| `/learn/debilitated-sun-career` | 25 | 17 | 68% | 135 s | 2,164 / 18 / 6.2 |
| `/learn/gochar-2026-planetary-transits` | 49 | 15 | **31%** | 31 s | 5,813 / 28 / 4.2 |
| `/learn/chronic-health-issues-kundli` | 35 | 15 | 43% | 123 s | 697 / 23 / 4.6 |

By landing group (`ga4.json`, W, sessions / engaged rate / engagement s per session / pages per session):

| group | sessions | engaged | s per session | pages/session |
|---|---|---|---|---|
| All | 1,061 | 40.4% | 101.7 | 1.81 |
| Organic Search | 690 | 56.1% | 139.8 | 2.09 |
| `/learn/*` organic | 511 | 55.0% | 140.9 | 1.82 |
| `/learn/*` all channels | 789 | 37.5% | 95.5 | 1.54 |
| Home and tool landings (`/`, `/kundli`, `/matching`, `/numerology`, `/muhurat`, `/dasha`, `/ask`, `/panchang`) | 135 | 49.6% | 185.1 | **3.66** |
| `/muhurat/*` | 68 | 72.1% | 82.2 | 2.11 |
| `/panchang*` | 29 | 37.9% | 97.2 | 2.72 |
| `/rashifal*` | 20 | 55.0% | 128.1 | 1.75 |
| `/festivals` | 5 | **0%** | 0 | 1.00 |

The tool landings run at 3.66 pages per session against 1.54 on `/learn/*`; `/muhurat/griha-pravesh` and `career-during-sade-sati` are the pages where people stay. **The 13 sessions landing on `(not set)` (all Organic Search, 0% engaged) are not a page.**

### Lever 3 — Errors

| source | reading (window) | tracked |
|---|---|---|
| `llm-usage.json` (7 days, 2026-12-05 → 12-11) | 115 calls, 73 cache hits (**63%**), 0 fallbacks, **0 5xx**; `http_5xx_days_recorded` **6 of 7**, so "0 5xx" covers 6 days | none needed |
| By route | `natal` 58 calls (74% hit, 6,693 tokens per measured call); `rashifal` 28 (100% hit); **`ask` 22 (0% hit, 1,993 tokens/call)**; `today` 4; `matching` 1; `dasha_deep_dive` 1; `monthly` 1 | |
| Tokens | 208,894 in + 31,305 out = 240,199 over 7 days; peak measured day **72,291 on 2026-12-10**, 36% of the 200,000 TPD observed ceiling; the file's other peak figure is 9,144 on 12-07 (a different basis, not reconciled) | within budget |
| `verify-production.yml` (last 30 runs, 12-05 → 12-11) | 27 success, 2 failure, 1 cancelled; both failures are deploy-wait timeouts (§4) | #341 is the open wait-for-SHA issue |
| `tool_error` | 1 event in W | per-tool split unavailable |
| Open issues touching verification | #975 (issues closed before verify), #341, #340, #423 | none is about a route error |

### Search demand

Query coverage **15%** of impressions (`gsc-query-page.json`: 1,591 rows, 5,907 impressions). Never conclude on the whole from it.

| theme | visible queries (W) | existing page | read |
|---|---|---|---|
| Jupiter in the 10th | "jupiter in 10th house" 285 impr at 8.3; "guru in 10th house" 111 at 8.6; "jupiter 10th house" 66 at 9.5 | `/learn/jupiter-in-10th-house-career/` | band, three phrasings split across positions 8–10 |
| Sun debilitation | "sun debilitated in which sign" 178 at 6.3; "sun is debilitated in which sign" 77 at 4.7; "sun debilitation degree" 47 at 6.4 | `/learn/debilitated-sun-career/` | #835 shipped; scoreable 12-14 |
| Rahu–Ketu dasha | "rahu mahadasha ketu antardasha" 149 at 6.5 (5 clicks); "…effects" 48 at 8.2 | `/learn/rahu-mahadasha-ketu-antardasha/` | head query fell 393 → 149 impr; #1791 |
| Career dasha | "which mahadasha is best for career" 70 at 8.3 | `/learn/rahu-mahadasha-career-problems/` (not the page that #1072 targets) | #1072 scoreable 12-18; **the query is served by a page other than the one the issue edited** |
| 7th lord | "7th lord" 44 at 6.9; "7th house lord saturn in 12th house spouse" 44 at 8.2; "7th lord in 12th house love or arranged marriage" 36 at 5.5 | `/learn/7th-lord-placement-marriage-guide/` | |
| Sade Sati definitional | "aries sade sati start and end date" 48 at 10.2; "sade sati comes after how many years" 29 at 21.0; "next sade sati" 26 at 59.4 | `/learn/sade-sati/` | the "how often" H2 (#1809) answers exactly this cluster; #1748 scores it |
| Brand | "bhagya chart" 45 impr at 5.1 (4 clicks) → `/` | `/` | |
| Hindi rashifal | "rashifal" 38 impr at **51.4** → `/hi/rashifal`; 9 at 9.2 → `/rashifal` | `/hi/rashifal`, `/rashifal` | the English page ranks 9.2, the Hindi one 51.4 for the same query; two pages split it |

**"yes"** (93 impr at 3.7 on `gochar-2026`, plus 20 other pages) is the top visible "top-5" query and is not an astrology query. **Queries with no page: none identified in the visible 15%; not determined for the 85% hidden.** No page is proposed that would cannibalise a ranking page.

### Content opportunities (dates from `festival_registry.py`, read this run; today 2026-12-11, window to 2027-02-05)

| date | festival | days away | existing page | read |
|---|---|---|---|---|
| 2026-12-14 | Vivah Panchami (major) | 3 | **none** (`/festivals` hub only, 5 sessions, 0% engaged in W) | #1749 covers; the date is 3 days out |
| 2026-12-20 | Gita Jayanti (Mokshada Ekadashi) (major) | 9 | **none** | #1749 |
| 2026-12-23 | Dattatreya Jayanti (Margashirsha Purnima) (major) | 12 | **none** | #1749 |
| 2027-01-15 | Makar Sankranti and Pongal (major) | 35 | `makar-sankranti-2027` exists (*Discovered – currently not indexed*, never crawled); Pongal has no page of its own | #1639 scoreable 2027-01-31 |

Eight 2027 festival pages shipped 12-08 → 12-11 (Vasant Panchami, Maha Shivratri, Holi, Ugadi, Ram Navami, Hanuman Jayanti, Akshaya Tritiya, Vat Savitri): all **"URL is unknown to Google"**, the oldest 3 days old. Nothing to conclude yet.

**Annual pages whose year is ending.** `gochar-2026` is the largest page on the site, **14.4% of W impressions (5,813 of 40,280)**, and it is year-bound: 20 days of 2026 remain. Its successor `gochar-2027` has been live since 2026-11-17 and is **still *Discovered – currently not indexed*, never crawled, in 24 days**. It is the first entry the index-status suggestion list names for the year. #1606, #1571, #1636 are open.

### Lever 6 — Index status

`index-status.json` (generated 2026-12-11T11:10Z; **223 of 223 inspected, 0 errors**, quota 223 of 2,000):

| | count |
|---|---|
| Indexed (*Submitted and indexed*) | 177 |
| Not indexed | **46**: *Crawled – currently not indexed* 22, *URL is unknown to Google* 17, *Discovered – currently not indexed* 7 |
| Not indexed, by group | `/learn/` 30, `/panchang` 12, `/muhurat` 2, other 1, `/hi/` 1 |
| Changed after Google's last crawl (`stale_in_index`) | **118** |
| Canonical mismatch / blocked | 0 / 0 |

Highest-value stale pages (changed after the last crawl, ranked by W impressions): `planets-in-7th-house-marriage` 2,251 (changed 12-01, last crawl 11-25), **`sade-sati` 2,219 (changed 12-11 09:11Z, last crawl 12-10 14:30Z)**, `saturn-in-10th-house-career` 1,066 (changed 11-27, crawl 11-04), `rahu-in-vedic-astrology` 708 (changed 11-14, crawl 11-11), `chronic-health-issues-kundli` 697.

Not indexed with demand in P that is now gone: `ashwini-nakshatra` (93 → 7), `rohini-nakshatra` (54 → 0), `vivah-muhurat-2027` (46 → 1), `dhana-yoga-wealth-combinations` (41 → 0). `/muhurat` is *URL is unknown to Google* and `/dasha` *Discovered – currently not indexed*: **#1714**.

### Lever 6b — The five exports wired 2026-12-08

| export | present | reading |
|---|---|---|
| `gsc-query-page.json` (#1432) | yes | 15% coverage; used in Search demand above. **#1432 / #1437 can close on this run's evidence** (for `/prioritise`; I may not) |
| `gsc-page-daily.json` (#953) | yes, 121 pages, 100% coverage | used for the 11-24 step and the Rahu–Ketu weekly series |
| `ga4-page-locations.json` (#1237) | yes, 100% coverage | **451 of 5,558 events (8.1%) carry a query string**. Watched: `q` **132 events**, all on `/ask`; `city` 22 (21 on `/panchang`, 1 on `/muhurat`); `email` 0; `token` 0. **W starts before #1773 (merged 12-09), so `q` still present is expected; this is not a post-fix reading.** `city` 22 in W is not a post-fix reading either: W starts four days before #1091 (merged 2026-11-15). #1066 is scored 12-16 on a window that starts after its deploy. `email` 0 across the whole of W |
| `ga4-journeys.json` (#1534) | yes | §5; `tool`, `event_type`, `mode` splits **unregistered** |
| `ga4-cohorts.json` (#1364) | yes | automated share of Direct, Lever 1 |

### Lever 7 — Measurement gaps (against the last three reports: 12-07, 12-08, 12-10)

| gap | in all three? | action |
|---|---|---|
| Cause of the Rahu–Ketu impression fall | yes | **#1791 open**; recrawl evidence added in §2 |
| The ten highest-impression queries cannot be named | yes | structural (85% hidden); not fileable |
| `ga4-daily.json` sessions vs `ga4.json` | yes (gap of 3–5 sessions each time; +5, 0.5% this run) | **not filed**: a rounding-scale reconciliation difference with no decision hanging on it. Say so each time rather than file |
| Seasonal share of growth | yes | needs a year-earlier window; not fileable |
| `login` event absent | 12-07, 12-08, 12-10 and now | #1229 pending (final window scored 12-19). Not a gap I can close: the event has no verified start date |
| **Per-tool completion ratio** (#1070, #1226, #1411, #1416) | **second report** (12-10 was the first) | `customEvent:tool`, `event_type`, `mode` not registered in GA4 Custom definitions, an owner step named on #1070. **If it is still the gap in the next report, file one issue** |
| **Scroll depth / first-screen visibility** | second report (12-10 was the first) | settles the `planets-in-7th` question in §5. Same: file if it appears in the next report |
| Kundli server-side vs GA4 ratio | yes | structural: the default GA4 window starts before the collector's `window.from`; no date promised |

**No new issue filed:** every gap that repeats has an open issue or is structural, and no finding this run needs action beyond what is open.

## 7. What I could not determine

| item | the measurement that would settle it |
|---|---|
| Whether any single band query reached the top 5 | unavailable: 85% of impressions hidden |
| Why three 7th-house and Jupiter pages stepped up together on 2026-11-24 | a query × date export for those pages for 11-20 → 11-27 (not in any export) |
| Whether Direct growth, net of automation, is positive | a P-window `ga4-cohorts.json` |
| Why `planets-in-7th-house-marriage` loses organic readers (37% engaged, 17 s) | a rendered first-screen check at 375 px plus per-page scroll depth |
| Whether `login` is unused or broken | GA4 `login` count after 2026-12-16, or one sign-in on the live site |
| Per-tool completion ratios | register `tool`, `event_type`, `mode` in GA4 Custom definitions (owner step) |
| `8812694f` (the live `build_sha`) against `origin/main` | an unshallow clone; this checkout is shallow |
| Whether the sade-sati H2 (#1809) moved the page | #1748's own window: 2026-12-11 → 2027-01-07, read 2027-01-11 |
