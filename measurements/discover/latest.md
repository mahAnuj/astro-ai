# /discover report — 2026-12-08

Windows: GSC/GA4 exports 2026-11-08 → 2026-12-05; the analyst's report (2026-12-07) uses 2026-11-07 → 12-04. Both are cited as given.

## What the numbers say
- Growth is real and organic. Sessions rose 588 → 945 (+60.7%). GSC clicks rose 245 → 514 and impressions 21,046 → 37,251. Organic Search sessions doubled (313 → 630).
- Direct traffic is not growth. It had 312 sessions at 11.9% engaged (#1364 open).
- 92% of impressions are `/learn/*`. Most of the band is stuck at position 6–8 with CTR around 1%.
- Query coverage is only 15%, so the ten highest-impression queries cannot be named (#1432 / #1437). This is the largest blocker to judging the objective.
- Lessons applied. #518 (MISS), #426 (MISS) and #311 (MISS) are all content, CTA or title edits on band pages. Nothing in this run repeats that kind of change. The one place it would have, sade-sati, was held back for that reason (see #1748).
- Chief guidance (2026-12-06): growth issues first, in the order #1107, #1635, #1600, #1065, then #1636 and #1714. Nothing found this run outranks them. I followed that guidance. It conflicts with no gate and no rule in CLAUDE.md.

## Dispatches (both foreground, as the command file requires)
1. `seo-growth` ran first. It filed 2 issues and made 2 comments.
2. `product-manager` ran second with seo-growth's findings. It filed **0 issues**.

## Filed this run
| # | What | Why |
|---|---|---|
| #1748 | sade-sati fell from position 6.5 to 11.8 while impressions rose | Part of the drop is a query-mix effect: new definitional queries sit at positions 21–66. The first step is a head-versus-tail query split, a measurement, not a content edit. |
| #1749 | December festival pages: Vivah Panchami 12-14, Gita Jayanti 12-20, Dattatreya Jayanti 12-23 | The advice in it is **do not rush** these pages. Demand is not determinable. Makar Sankranti 2027 is still unindexed 6 days after shipping. Queue 2027 dated pages about 6 weeks ahead. |

Commented rather than re-filed:
- #1600: gochar-2026 has 5,190 impressions at position 4.3 and loses relevance after 12-31, and gochar-2027 is unindexed. The proposal is to request indexing now and add a "see 2027" link from 2026-12-20.
- #1638: the jupiter-in-10th cluster. The title already carries the query words, and the head queries sit at 8.5–9.5 against a page average of 6.7. No title edit is proposed. Hold until #1073 scores on 12-17.

I checked that #1748 and #1749 are open and labelled `growth`. I did not independently re-read the two comments' text.

## Analyst inbox: one line per item
- **jupiter-in-10th cluster:** not filed. Covered by the #1638 comment.
- **sun debilitated in which sign / degree:** not filed. #835 scores 12-14. The page already states Libra, 10° and the degree (lines 7, 12 and 25 of `debilitated-sun-career.html`, per product-manager). Another edit would make #835 unscoreable.
- **which mahadasha is best for career:** not filed. #1072's window is clean on 12-18.
- **rahu-mahadasha-ketu-antardasha, −37.6% impressions at flat position:** not filed. Cause not determinable without #953 and #1432. The page renders, and its head query's position improved from 8.1 to 6.0.
- **sun mahadasha, position 10.3:** not filed. One query on a partial export, while the page sits at 6.6.
- **7th lord in 12th house, love or arranged:** not filed. Two pages already answer it, and a third would be a parallel page.
- **bhagya chart:** not filed. A brand query that needs no content.
- **/matching 4.7 → 11.2:** not filed. #1076 is open.
- **Vivah Panchami, Gita Jayanti, Dattatreya Jayanti:** #1749.
- **Makar Sankranti 2027:** not filed. The page exists (#1645) but is Discovered-not-indexed. #1065 and #1636 track it.
- **Vasant Panchami 2027-02-11:** not filed. 66 days out with no demand evidence. Queue about 6 weeks ahead.
- **gochar-2026 / gochar-2027:** #1600, #1606 and #1071.
- **vivah-muhurat-2027, griha-pravesh, pushya-nakshatra, jupiter-remedies, santan-prapti, chandra (crawled-not-indexed):** not filed. #1636 and #1065.

## Not filed, and why
- **No competitor-pattern issues.** The WebFetch of one astrosage page returned 404, and a Google results page returned no organic results. No rival URL was fetched, and a pattern claim needs a URL. The only existing pattern issues are #1639 and #835 (both closed).
- **No social observations.** reddit.com is blocked for WebFetch, and product-manager had no WebSearch tool in this run. I have no r/vedicastrology, r/astrology or Quora evidence, and I won't invent any. The rival and social steps of the command were therefore not completed.
- **No content issues.** `data/` is absent in this checkout, so no source book was present. A corpus field could only read `[UNSOURCED]` without a line range. `src/astro_ai/knowledge/*.md` is present but is not the books. #1030 is the relevant open issue.
- **No tool-route or CTA work.** #518 missed, and its primary click metric is unmeasured until #1534.
- **No new measurement issues.** #1432, #1437, #953, #1534 and #1364 already cover every gap.
- **No LLM-token features proposed.** Every candidate was static content or SEO at 0 Groq tokens.

## What would change next week's output
1. **Fix the discovery environment.** Give the runner WebSearch and a fetchable path to reddit.com, or accept that rival and social discovery will keep producing nothing. Two runs of that are a pattern worth a decision.
2. **Ship #1432 / #1437** (query × page export). It is the highest-value measurement fix and would let ranking claims be judged against the objective.
3. **Build the existing growth queue** rather than adding to it: #1107, #1635, #1600, #1065, #1636, #1714. The growth share was 0.20 against a 0.60 floor in W49.
4. **Next scoring dates:** #835 on 12-14, #1073 / #1074 / #1075 on 12-17, #1072 on 12-18. Hold edits to those pages until they score.
