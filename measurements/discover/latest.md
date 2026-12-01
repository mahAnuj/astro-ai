# /discover report — 2026-12-01

Order followed: analyst data (`/tmp/gsc-band.json`, `/tmp/ga4.json`, `/tmp/measure/report.md`), `lessons.md` and `chief-guidance.md`. Then `seo-growth` (foreground), then `product-manager` (foreground). I did not do either role's work myself.

## What the numbers say (window 2026-11-01 → 11-28, analyst's figures)
- Site: 34,116 impressions, 480 clicks (CTR 1.41%). GA4 sessions 489 → 909 against the previous 28 days. Organic Search supplies 82% of the added sessions.
- The 6–20 band holds 101 pages, 24,311 impressions and 337 clicks (CTR 1.39%). Only 1 of the 10 highest-impression pages is at position ≤ 5.
- The ten top *queries* cannot be named, because the query export covers only 14% of impressions (#1432).
- Four spike days each carry an automated block of sessions. Direct traffic lost engaged sessions (#1364).
- Most CTR edits are pending and not scoreable until 12-03 → 12-17: #426, #508, #685, #835, #1073, #1075.
- Lessons applied:
  - #311 (title edit) is a MISS. Title edits on pages with a pending edit were not repeated.
  - #508 is already contradicted on position, so no `/matching` title edit.
- Chief guidance (seo-growth row): "File band-page issues for the top 3 pages in latest.md section 1". The top 3 pages already carry pending edits (#835, #1073, #1075), so seo-growth took the next band pages with no pending edit. I judged this consistent with the guidance's intent and it conflicts with no gate.

## Filed (6, all labelled `growth`; I checked each exists and is open)
| # | issue | one-line why |
|---|---|---|
| 1636 | Indexing: vivah-muhurat-2027, griha-pravesh-muhurat-2026-2027 not indexed; gochar-2027 unknown to Google | An unindexed page cannot rank, in wedding season. The sibling tool page has 845 impressions at 3.91% CTR. Needs a Search Console request, which is a human act. |
| 1634 | /learn/7th-lord-placement-marriage-guide/: 2,257 impr, 1.06% CTR, pos 6.9 | Answer-first leads in the visible per-house query wording. No title re-edit, because the title changed 11-24 after Google's 11-23 crawl. |
| 1635 | /learn/planets-in-7th-house-marriage/: 2,059 impr, 0.97% CTR, pos 6.4 | The page does not answer "which/best planet" or stellium queries. A "best planet" claim ships only if sourced in `knowledge/*.md`, otherwise it is `[UNSOURCED]` and dropped. |
| 1637 | mangal-mars, rahu-in-vedic, shukra: 0.27–0.67% CTR | Generic titles with no `seo_title`. Judge the three pooled (1,489 impr, 7 clicks), since single pages are indicative only. |
| 1638 | Funnel: short-stay top landings | Organic engagement is about 45–50%. Direct zero-engagement sessions inflate the short stays, so no redesign was filed. The real gap is no next step on the article, which ties to #518 and #1364. |
| 1639 | /learn/makar-sankranti-2027/ (Makar Sankranti and Pongal, 2027-01-15) | Competitor pattern (Drik Panchang, one page per festival). Hub `/festivals` is at pos 41.7 with 232 impr and 0 clicks. Date checked on Drik's 2027 calendar on 12-01. Corpus is `[UNSOURCED]` for any punya-kaal or phala claim, so the page states the date, source and convention only. 0 tokens per request. |

Not filed as new: #1600 already covers the gochar-2026 CTR.

## Deliberately not filed
- **Vivah Panchami 12-14, Gita Jayanti 12-20, Dattatreya Jayanti 12-23.** Dates match Drik's 2026 page, checked 12-01. 13–22 days is too short to be crawled and indexed. No demand is visible, and the `/festivals` hub covers them. #1636 shows the existing dated pages are not indexing.
- **Kalabhairav Jayanti.** It was today, with no demand visible.
- **Jupiter-in-10th queries without "career" (pos 9.7–10.7).** #1073 (deployed 11-16, scoreable 12-17) targets exactly these. A title edit on this page is the #311 MISS kind.
- **"bhagya chart" (35 impr, 3 clicks).** Volume is too low to measure.
- **Sun-debilitated, rahu-ketu, 10th-lord-6th, cheiro numerology, yelinati-sani queries.** Pages exist and the analyst said "none". #835, #1075 and others are pending. A new page would cannibalise.
- **"yes" (133 impr).** Not an astrology query.
- **"which mahadasha is best for career" and "vimshottari dasha" (pos 36.8, 12 impr).** #1072 is pending and the volume is too low.
- **Diwali-2026 rollover and a 2027 Diwali page.** There are 70 impressions and the festival is 11 months away.
- **/matching.** The analyst advised no further title edit until #1076 dates the onset.
- **Measurement-gap items from the analyst (§9).** Each repeated gap already has an open issue (#1432, #1364, #953/#1076, #1272). The two new gaps (5xx coverage, prior-window returning users) are below the analyst's own filing bar.
- **Other rival patterns.** None had enough evidence for a full Evidence Block.

## Limits of this run (stated, not hidden)
- **No social pass.** `WebSearch` was not available to the product-manager, so there is no r/vedicastrology, r/astrology, Quora or X evidence. No social claim is made anywhere. This is a gap to fix in the environment.
- **`data/` was absent from this checkout.** No source books were present, so only `knowledge/*.md` was searched. Any "unsourced" finding rests on a partial corpus, and the issues mark corpus `[UNSOURCED]` conservatively.
- **Rival evidence is WebFetch only.** Several guessed Drik and AstroSage URLs returned 404, and the Google SERP fetch returned nothing.
- **Query-level evidence covers 14% of impressions.**
- **Weekly-goal id.** The weekly-goal id was not set on the issues, because the `weekly-goals` comment was not read. Someone should add it.
- **Subagent outputs.** I received both subagent reports in full. Issue existence and labels were verified with `gh`. The issue bodies' Evidence Blocks were not re-audited by me.

## Next scoring
Pending timers from the analyst (not re-filed here): #426 12-03, #508 and #685 12-04, #518 12-07, #835 12-14, #1073 and #1075 12-17. #1636 is a precondition for scoring anything on the two muhurat pages.
