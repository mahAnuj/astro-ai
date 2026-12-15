# /discover report — 2026-12-15

Window: GSC/GA4 2026-11-15 → 2026-12-12. Read first: `/tmp/gsc-band.json`, `/tmp/ga4.json`, `/tmp/measure/report.md` (analyst, 12-14), `measurements/lessons.md`, `measurements/sync/chief-guidance.md`.

Dispatches: `seo-growth` (foreground, first), then `product-manager` (foreground).

## Headline
Sessions are up 57% and organic up 67% against the prior window, and 1 of the top-10 pages is in the top 5. Six content and SEO ships (#835, #518, #426, #685, #508, #528) missed or were inconclusive. This run therefore avoided more copy edits to band pages Google has not recrawled.

## Filed: 1
- **#1898** (`growth`, from seo-growth): the sitemap `<lastmod>` is month-precision, taken from `Article.last_updated`.
  - By seo-growth's script, 74 of 94 learn templates were last committed in a later month than their `last_updated`. That is an upper bound.
  - `index-status.json` shows 111 pages changed after Google's last crawl. Five of them are band pages: planets-in-7th, sade-sati, saturn-in-10th, rahu-in-vedic and vimshottari-dasha-explained.
  - Proposed fix: a truthful day-precision lastmod, enforced by a gate, plus a human Request-indexing step. No copy changes.
  - Why it is not a repeat of the MISS ships: it changes no copy and is judged on stale count and crawl lag, not clicks. It costs 0 Groq tokens.

## Commented on existing issues: 2
- **#1636:** makar-sankranti-2027 is discovered-not-indexed and was never crawled, 31 days before the festival. Proposed Request-indexing and an inbound link from a frequently crawled page.
- **#1749:** the Gita Jayanti and Dattatreya Jayanti pages exist (200). Only indexing remains, and demand is unmeasured.

## Inbox items not filed (one line each)
- **sade-sati (position 11.9, head term "sade sati" at 26.5):** #1748 shipped on 12-11 and its score is pending until 2027-01-11. A new edit would be the fourth to one page and would confound it. The 11.9 average is mostly a three-day collapse on 11-28 to 11-30; the daily position was back to 7.5–10.7 from 12-01. The head term shows only 15 impressions.
- **"aries sade sati start and end date" (52 impressions, pos 10.2):** too thin. A per-sign date table is computable from `chart.py` at 0 tokens, so revisit after #1748 scores.
- **/hi/rashifal ("rashifal", "aaj ka rashifal" at pos 31–37):** 347 of 527 impressions came on one day (12-11), so persistence is unknown. hreflang and canonicals are correct. Revisit if it holds next window.
- **gochar-2027 (0 impressions):** expected while "gochar 2026" holds the query. It is indexed and linked; #1606 and #1636 cover it.
- **gochar-2026 CTR (0.44%):** #1600 is CLOSED, though the analyst treats it as pending. Per the analyst, 82 of 130 impressions on that page come from the query "yes", so the true CTR is undetermined.
- **Returning share (13.0% → 9.7%):** dilution, not loss. Returning user-days rose from 87 to 99 while new users grew 59%. One window only.
- **"jupiter in 10th house" and "guru in 10th house":** the page is top-3 and has had about ten edits. #1073 is the same kind of change and is unscored. Nothing justifies a new edit without a rival structure to point to.
- **"7th lord", "7th house lord saturn in 12th house spouse":** #1430, #1634 and #1635 are pending. A per-house reading needs a `knowledge/*.md` source, and `data/` was absent.
- **"which mahadasha is best for career":** #1072 added the section on 11-17, after Google's 10-24 crawl, so this is a staleness problem, covered by #1898, not a content problem.
- **"sun mahadasha" (12 → 44 impressions):** too small and the cause is unknown.
- **Gita and Dattatreya Jayanti:** pages exist (#1749). With the festivals on 12-20 and 12-23, a new page cannot be indexed in time. Demand is unmeasured: no query in the 15% export mentions either.
- **Funnel:** `kundli_generated` is 55 of 1,113 sessions and `form_start` is 9, so `form_start` looks under-instrumented. #1834 blocks any per-tool number and no duplicate was filed.
- **Vivah Panchami:** the page returns 404 and its date (12-14) has passed.

## Competitor patterns: 0 filed, and why
The rival and social steps were **blocked, not done**.
- WebSearch was unavailable. Google and DuckDuckGo returned error or bot-challenge pages, and Bing returned irrelevant results.
- Reddit was blocked for WebFetch. Quora and X were unreachable.
- Direct guesses at rival URLs on astrosage, astrotalk, astroyogi and drikpanchang all returned 404, so no rival page was fetched and no pattern can be recorded truthfully.
- Open competitor-pattern issues on file: #203 (open) and #1639 and #835 (closed).

**Process fix for next run:** keep a short list of fetchable rival URLs in the repo for this step. Without one, discovery can only report that it was blocked.

## Corpus
`data/` does not exist in this checkout, so no books were present and `corpus_search.py` could not return a line range. Any rule-shaped issue would have had to be `[UNSOURCED]`. None was filed.

## Chief guidance
The row for seo-growth says "file band-page issues from `gsc-band.json`". It was followed in spirit: the band pages were examined, and one cause shared across them (staleness) was filed instead of 88 copy edits. It was not followed literally, because `lessons.md` records six missed copy ships and no band-page edit is scoreable until Google recrawls.

## Limits
- The query export covers 15% of impressions, so band queries cannot be named.
- Token cost: nothing proposed needs Groq tokens.
- Nothing was built, closed or pushed.
