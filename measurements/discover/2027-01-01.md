# /discover report, 2027-01-01

Order followed: the analyst's numbers (`/tmp/measure/report.md`, `gsc-band.json`, `ga4.json`, `leave-check.json`, `growth-path.json`), `lessons.md` and chief's guidance, then `seo-growth` (foreground, first), then `product-manager` (foreground, with seo-growth's findings). I made no issue or code edit myself. I checked that #2429, #2430, #2431, #2432, #2433, #2436 and #2437 exist, are open and carry the `growth` label.

## Headline

- **Filed 7 `growth` issues** (5 by seo-growth, 2 by product-manager), plus 2 comments on existing issues. Each issue body passed `scripts/verify_issue_evidence.py` in the agent that filed it. I spot-read #2429's Evidence Block and it is complete.
- **All four stages of the path had no owner, and all four now have one.** The answers are in `## The path to a regular reader` below, and `growth_path.py check` exited 0.
- **The lever is really one page.** 8 of the 10 highest-impression queries are Hindi-rashifal queries on `/hi/rashifal` at positions 10 to 25. 0 of 10 are in the top 5 (best 6.6), in a query view that covers only 30% of impressions. seo-growth's suggested reading, for chief to rule on: count the Latin "rashifal" and "bhavishya" queries on `/hi/rashifal` as one series and the other pages' top queries as another. The only winnable ones today are the two "rashi bhavishya" queries at positions 10.8 and 10.0. #2345 (Latin-script title, scoreable 2027-01-29) is the test for them, so no second wording change was filed on that page.
- **I did not file title rewrites of pages that already rank.** The record is 11 MISS to 2 hits for that kind (`latest` report §3), and #1600 was scored MISS on 12-30. The issues filed change what a reader can do (#2429, #2430), or add a page or a block (#2431 to #2433, #2436, #2437). Those are not shown to work either: the eleven "Slice of #267" answer-first and list blocks are unscored until 2027-01-25.

## Issues filed

| # | Stage or page | What | Why it is not a MISS kind |
|---|---|---|---|
| #2429 | signup (also `competitor-pattern`) | The daily-email box opens only at visits 2 and 5 (`SHOW_AT_VISITS = [2, 5]`). Offer it on the first visit on the rashifal hub and on each sign's page, using the existing box. Stage reads 1 of 572 engaged sessions; about 88% of a day's readers are on a first visit. AstroSage's daily page carries the offer. | It changes what a reader can do, and it is not #2352 or #2358, which act on visit 2 and after a kundli. |
| #2430 | return | The rashifal hub remembers the last-opened sign in the reader's own browser and offers one tap to it on the next visit. The stage reads 11.5%, flat. | Same. seo-growth states that the reason to come back is the email in #2429. |
| #2431 | `/learn/pushya-nakshatra` | A "Pushya masam" disambiguation block. Three visible queries, 24 impressions, positions 7.7 to 9.4, 0 clicks. It makes no claim about the month, because month-level rules are UNSOURCED in `vedic_reference.md`. | A block, not a rewrite. It asks QA to re-check an existing muhurta line. |
| #2432 | `/learn/sun-mahadasha` | "sun mahadasha and marriage" (16 impressions, position 6.6, 0 clicks): the page answers it at line 104 of 150, and the "In short" box does not. | Same kind as the unscored #267 slices. |
| #2433 | `/learn/the-9-grahas-overview` | No list of the nine above line 40, and it links 1 of 9 graha articles. "grah list" and "9 grahas" rank 8 to 12. 559 impressions, CTR 0.54%. | Same kind. |
| #2436 | new `/moon-sign` tool (product-manager) | Find your Moon sign from a date alone. I did not re-run the measurement; product-manager reports that with the site's ephemeris (Lahiri, IST) the Moon stays in one sign all day on 205 of 365 days of 2027 (56%), and the page gives both signs and the change time on the rest. No LLM call. Three pages send readers to the full kundli form for this step. | A new page. **Weak demand, stated in the issue:** 4 visible impressions, and a kill rule of under 100 impressions 28 days after indexing is recorded as a MISS. Competing: "not checked" (Brave 429; guessed rival URLs returned 404). |
| #2437 | new Saturn Mahadasha article (product-manager) | Mahadasha-led pages earn 5,339 impressions, 86 clicks (1.6% against the band's 1.19%). Saturn's 19 years are one section of `shani-saturn` (80 impressions). Corpus is `vedic_reference.md:794-821` and `grahas.md:85`; "worst combination" verdicts are forbidden. | A new page, and #1606 (a new page crawled in 14 days) is MET. It states why it differs from the #1072 MISS, which added text to an existing page. |

**Comments posted:**
- **#2429:** product-manager's seven-day reading, as chief asked. Sign-ups cannot be read at seven days, because the baseline is 0.25 a week and one sign-up has a 22% chance on baseline alone. The reading is a reach check for 2027-01-05, with `trigger` split `auto` (#2352, #2358), `button` (#2429) and `story`. The 28-day bar (due 2027-01-26) decides. Below 5 `subscribe_shown` in total it is INCONCLUSIVE.
- **#2070:** the six not-indexed pages with live impressions (128 in all) are missing from `request_indexing`, so the analyst should say whether each was requested before it scores "not indexed" as a miss. In-body link counts do not separate indexed from not-indexed pages (median 3 against 2.5).
- **#2345:** the "rashi bhavishya" family on `/hi/rashifal` totals 924 impressions. This is the seo-growth comment and I did not read its text.

## Not filed, and why

| Item | Reason |
|---|---|
| `/numerology` (chief's candidate) | Visible queries are "chinese" and "cheiro" calculators: off-topic or unsourced. |
| `/learn/kaal-sarp-dosh` (chief's candidate) | The largest visible query is "consultation", a paid-service intent. The rest total 15 impressions. |
| `/learn/manglik-dosh` (chief's candidate) | #2205 is in flight, and the cancellation rules are already on the page. |
| `/learn/vimshottari-dasha-explained` (chief's candidate) | 31 visible impressions, and the head query sits at position 50. |
| `/learn/debilitated-sun-career` | #835 is a MISS of the same kind. |
| `/learn/sade-sati` ("aries sade sati start and end date", 52 impressions at position 10.4) | #2176 and #2267 shipped and are pending (due 2027-01-25 and 01-26). The other queries sit at positions 23 to 67, and the page has a long MISS history. |
| 2027 festival queries (`holi 2027`, `malamas 2027`, Makar Sankranti, Pongal, Vasant Panchami) | The pages exist. #1639 scores 2027-01-31. `vivah-muhurat-2027` already says there is no Adhik Maas in 2027 (lines 33 to 38). Makar Sankranti already answers "14 or 15 January" (lines 14 to 31). |
| `/rashifal/2027` and `/hi/rashifal/2027` ("URL is unknown to Google") | Tracked in #2307 and #2314. |
| `/rashifal` against `/hi/rashifal` splitting the English "rashifal" query | Product-manager reports hreflang correct both ways and distinct titles (tested with TestClient). Cause unknown, and #2345 scores 2027-01-29. |
| Request-indexing ranking fix | 128 impressions is under 0.2% of the window, and the request is an owner step. Moved to a comment on #2070. |
| Lohri, Uttarayana, Mauni Amavasya pages (GaneshaSpeaks) | Late (Lohri 13 days out, Mauni Amavasya 36), 0 impressions in 2,585 visible rows, and no verified date source (Drik's list omits Lohri). |
| Life-area or "tomorrow" daily pages (Astrotalk, GaneshaSpeaks) | No visible demand. Any per-area daily rule is [UNSOURCED] (the Moon's per-house Gochara is #2103, a qa-fail). They lead with a paid consultation funnel the site does not sell. |
| Saved-chart tab and sample report (Astrotalk kundli) | `/kundli` has only 16 landing sessions, and #2069 owns the kundli stage while it is scored. |
| Paid upsell, 50+ page report (AstroSage kundli) | A revenue decision, which is the owner's act #4. |
| Education area in the yearly horoscope (GaneshaSpeaks) | Needs a source, so [UNSOURCED], and no query asks for it. |
| Calendar PDF (Drik Panchang) | No query asks for it in the 30% view. |

## Where readers leave

- **Page:** `/learn/7th-lord-placement-marriage-guide`: 7 of 87 sessions went on (8%), 2026-12-16 to 2026-12-29, Direct left out.
- **Issue:** none filed. PR #2185 (for #2069, merged 2026-12-25, scoreable 2027-01-25) moved the reader-specific chart tip to just after "In short". A second change to the same step would be scored as one.
- **Next candidate:** `/hi/rashifal` (10 of 170, 6%) is not free either. #2165, #2318, #2352 and #2358 are all unscored.
- **Gap in the script (seo-growth):** `leave-check.json` `being_scored` is empty, because it only knows issues it filed itself.
- **Oddity to watch (seo-growth):** `ga4-events.json` has no `cta_click` row from the 7th-lord page in 2026-11-30 to 12-27 despite 153 sessions. That is the number #2185 should move.

## Contradictions and caveats

- **The returning-share figure differs between two sources.** The analyst's report says 9.1% (`ga4-trend.json`). `growth-path.json`, which leaves automated visits out, says 11.5% (133 of 1,155). I do not know which denominator is right. The path block uses the second, because that is the file the check reads.
- **Product-manager could not do the social step as specified.** It had no WebSearch tool, so it used WebFetch on Brave's public search. Reddit, Quora and old.reddit returned 403, DuckDuckGo gave a captcha and Brave returned 429 after about six queries. Every social finding is a search-result title or snippet and no thread was read. Queries: sade sati ending, marriage timing by dasha and 7th house, reading mahadasha and antardasha, Makar Sankranti and Pongal 2027 "14 or 15", Saturn mahadasha, Venus mahadasha, no birth time or Moon sign. The muhurat and rival queries were cut short by the 429s.
- **The corpus was not searched.** `data/` is absent in this checkout and `corpus_search.py` was not run. Citations are to `knowledge/*.md` by line and nothing beyond them is asserted. #2431 is flagged for a source check before build.
- **Short of chief's ask.** Chief asked for three ready issues from the band and the decay tables. Five were filed, but the band-page ones are small (#2431 is 24 impressions, #2432 is 16). The band's big pages are each held by an unscored change. A more honest read for chief: the next ready supply has to come from new surfaces and stages (#2429, #2430, #2436, #2437), and the page-level tuning is waiting on the 2027-01-25 scores.
- **Chief's claim that seo-growth "filed no 6-20 band issues"** was true on 12-29. It is answered in part by #2431 to #2433.
- **Workflow and quota:** `lessons.md` shows Claude weekly quota at 100% (red). Chief's guidance says quota, not supply, limits growth cycles until the 01-01 06:00Z reset. It has passed now, and I did not re-read `claude_usage.json`.
- **Nothing here is scored yet.** Each issue carries a metric the analyst scores 28 days after deploy. #2429 and #2430 are the two that move the path stages.

## The path to a regular reader

- found: 0 of the 10 most-seen searches rank in the top 5 (2026-11-30 to 2026-12-27); eight of the ten are Hindi-rashifal queries on one page, `/hi/rashifal`, at positions 16 to 25. #2345 (Latin-script name in its title and description, closed 2026-12-29, scoreable 2027-01-29) is the change in flight for exactly those queries, so no second change to the same page is filed until it is scored.
<!-- growth-path: found #2345 -->
- kundli: 12.8 kundlis per 100 engaged sessions (73 of 572). #2069 (PR #2185, merged 2026-12-25) moved the "see your own chart" tip to directly after "In short" on the four busiest learn pages; it is the change to this stage still being scored (scoreable 2027-01-25). A second change to the same step would be scored as one.
<!-- growth-path: kundli #2069 -->
- signup: 0.2 per 100 engaged sessions (1 of 572). The box opens only from visit 2, so a first-time reader is never offered the daily email; #2429 puts the offer on the rashifal hub and sign pages for the first visit, with the existing box.
<!-- growth-path: signup #2429 -->
- return: 11.5% of a day's readers had been here before (133 of 1,155), flat against 11.6%. #2430 has the rashifal hub remember the reader's sign in their own browser and offer it as one tap on day two; the reason to come back itself is the email in #2429.
<!-- growth-path: return #2430 -->

## Rival gaps

`measurements/gsc-query-page.json` coverage_pct: 30 (2,585 rows, 20,319 of 68,317 impressions, 2026-11-30 to 2026-12-27). Demand figures below are from that partial view; a query not in it is not shown as zero demand.

| Rival | Page (URL) | Feature | Do we have it? (shubhagya.com URL or "no") | Buildable from knowledge/*.md? (file section, "structure only", or [UNSOURCED]) | Demand (our GSC impressions for the matching query and window, or "seasonal") | Disposition (filed #N, or "not filed: <one-line reason>") |
|---|---|---|---|---|---|---|
| AstroSage | https://www.astrosage.com/horoscope/daily-horoscope.asp | "Daily Horoscope on Email" offer on the daily page itself, 12-sign grid, a Tomorrow link | partly: sign grid at /rashifal and /hi/rashifal; the email box opens only from visit 2; no tomorrow link | structure only (an offer and a link; no astrology text) | `rashifal` 4,546 impr pos 16.9; `aaj ka rashifal` 2,106 impr pos 24.9 (2026-11-30 to 12-27) | filed #2429 |
| Astrotalk | https://astrotalk.com/horoscope/daily-horoscope | daily page leads with a free-consultation offer; life-area daily pages (love, career, money, health); yesterday and tomorrow links | no (no daily life-area pages) | [UNSOURCED] for any daily per-area rule (the Moon's per-house Gochara is #2103, a qa-fail); structure only for the layout | 0 visible impressions for love/career/money/health rashifal queries in 2,585 rows | not filed: no visible demand, and the consultation funnel is a paid service this site does not sell |
| GaneshaSpeaks | https://www.ganeshaspeaks.com/horoscopes/daily-horoscope/ | date tabs for yesterday and tomorrow, topic daily pages, each sign's 2027 linked under the reading | partly: a sign's page links the same sign's 2027 (PR #2318) | structure only | `kal ka rashifal` / `tomorrow rashifal`: 0 visible impressions; the "tomorrow" rows are muhurat queries (13 impr on /muhurat/griha-pravesh) | not filed: no visible demand for tomorrow or yesterday rashifal, and the reading is made for today |
| AstroSage | https://www.astrosage.com/2027/horoscope-2027.asp | 12-sign at-a-glance table, transit table with dates, per-sign block with a remedy, FAQ, free eBooks | /rashifal/2027 and /hi/rashifal/2027 (12 signs, life-area blocks), /learn/gochar-2027-planetary-transits/ | knowledge/vedic_reference.md §2A Gochara for the stories (#1920); eBook is structure only | seasonal; `/learn/rashifal-2027/` 10 impr pos 6.6, `/rashifal/2027` still unknown to Google on 2026-12-30 | not filed: the page exists, indexing is tracked in #2307 and #2314 |
| Astrotalk | https://astrotalk.com/horoscope/yearly-horoscope | per-sign yearly pages, separate love/career/money/health pages, 2027 transits linked | /rashifal/2027 with life-area blocks per sign (#2023, #2061, #2073) | structure only | seasonal (as above) | not filed: exists |
| GaneshaSpeaks | https://www.ganeshaspeaks.com/horoscopes/yearly-horoscope/ | per-sign yearly pages with love, health, money, career and education areas | /rashifal/2027 life-area blocks; no "education" or "studies" in learn/rashifal-2027.html (grep -c 0) | structure only; an education area would need a source, so [UNSOURCED] | seasonal (as above) | not filed: exists except education, and no query asks for it in the 30% view |
| Drik Panchang | https://www.drikpanchang.com/festivals/hindu-festivals.html | festivals grouped by lunar month, Amanta/Purnimanta toggle, Jan-Feb 2027 lists Makar Sankranti, Thai Pongal, Vasant Panchami; Lohri absent | /festivals, /learn/makar-sankranti-2027/, /learn/pongal-2027/, /learn/vasant-panchami-2027/ | structure only; the page states which convention it uses (CLAUDE.md) | seasonal; makar-sankranti 91 impr pos 9.3, pongal 73 impr pos 17.6, 0 clicks | not filed: pages exist and #1639 scores on 2027-01-31 |
| AstroSage | https://www.astrosage.com/festival/ | card list of festivals, Makar Sankranti 2027, Basant Panchami 2027 and Holi 2027 in the menu | /learn/holi-2027/, /learn/makar-sankranti-2027/, /learn/vasant-panchami-2027/ | structure only | `holi 2027` 28 impr pos 13.6 (58 visible impr for the family) | not filed: pages exist; the 2027 festival set is #2048 |
| GaneshaSpeaks | https://www.ganeshaspeaks.com/festival-calendars/ | month-by-month list; January 2027 names Lohri (14 Jan) and Uttarayana; February names Mauni Amavasya (6 Feb) | no (no Lohri, Uttarayana or Mauni Amavasya page) | structure only for the list; the dates are unverified (Drik's list omits Lohri) and any custom is [UNSOURCED] | seasonal; 0 impressions for `lohri` or `mauni` in 2,585 rows | not filed: late (Lohri is 13 days out, Mauni Amavasya 36), no visible demand, and no verified source for the dates |
| Drik Panchang | https://www.drikpanchang.com/calendars/indian/indiancalendar.html | month list with lunar-day labels, previous/next year links, PDF download of the calendar | /festivals with the tithi on each festival page; no calendar PDF | structure only | seasonal; `/festivals` 148 impr pos 16.5, 0 clicks | not filed: no query asks for a calendar download in the 30% view |
| AstroSage | https://www.astrosage.com/kundli/ | one form with a collapsible settings panel (ayanamsa, chart style), 50+ page report download, sign-in to save charts, paid upsell | /kundli (one form, PDF download button); no upsell | structure only; the upsell is the owner's act #4 | `/kundli` 472 impr pos 12.4, 2 clicks | not filed: the form and the PDF exist, the stage is owned by #2069, and a paid upsell is not ours to build |
| Astrotalk | https://astrotalk.com/freekundli | New Kundli and Saved Kundli tabs, a note that the birth time fixes the Lagna, a sample report downloadable before entering details | partly: birth details kept in a signed cookie (kundli_landing FAQ); no sample report; no saved tab | structure only | `/kundli` 472 impr pos 12.4; stage `kundli` 12.8 per 100 engaged sessions | not filed: #2069 owns the kundli stage while it is scored, and the saved-chart idea for the daily pages is #2430 |

Blocked: none. All 12 fetches returned a page on the first try.

Rival set changes: none proposed. The Astrotalk and AstroSage festival and daily pages describe a list with no dated detail, so they show layout only.

Seasonal checklist (`.claude/commands/discover.md`): December next-year horoscope exists (`/rashifal/2027`, `/hi/rashifal/2027`); January festivals Makar Sankranti and Pongal exist, Lohri and Uttarayana do not and are not filed (reason in the Ganesha row); March Ugadi page exists (`/learn/ugadi-gudi-padwa-2027/`).
