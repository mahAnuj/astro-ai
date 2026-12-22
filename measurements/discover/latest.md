# /discover report — 2026-12-22

Inputs read first: /tmp/gsc-band.json (window 2026-11-22..12-19, 100% of 47,818 impressions; band rows = 69%), /tmp/ga4.json (1,289 sessions, 100%), /tmp/measure/report.md (analyst 2026-12-21, §4.4 and §4.5 are the inbox), measurements/lessons.md, rivals.json, chief-guidance.md (seo-growth row: file 6–20 band issues and one CTR test).

## Dispatches
- `seo-growth` (foreground): ran, 8 rival fetches, none blocked.
- `product-manager` (foreground): first pass was shallow — it skipped social, corpus and the chief-guidance row. It was re-dispatched to finish them; see "Follow-up" below.

## Filed
- **#2069** (growth, funnel): /learn landers are 963 of 1,289 sessions (75%); only 29 fired `tool_submitted` (3.0%). Top 4 organic learn landers (269 sessions) gave 6 tool sessions. Fix: one contextual CTA after the first answer block. Metric: tool_submitted per landing session, baseline 2.2%, target >5%.
- **#2070** (growth, indexing): `venus-remedies` has 56 impressions and is crawled-not-indexed; 5 more pages with impressions are in the same state. Fix: internal links plus an indexing request.
- Comment on **#1920**: AstroSage Horoscope 2027 structure (12-sign at-a-glance table, transit table, FAQ). Transit content is [UNSOURCED] until checked against knowledge Gochara.
- No `competitor-pattern` issue filed: every pattern found maps to an open issue.

## Analyst inbox (§4.4 / §4.5), item by item
- rashifal cluster, 2,626 impr at pos 26–47 → already #124, #1920, #1978. A second page would cannibalise `/hi/rashifal`. Not filed.
- `jupiter in 10th house` head terms (322+123+76 impr, ~1 click, pos 8) → CTR/title candidate, no open issue. See Follow-up.
- `7th lord` queries (251 impr, pos 7.8–8.9), `which mahadasha is best for career` (53) → map to existing pages; per-query volume too thin to name title words. Not filed.
- rahu-mahadasha → #1791. sade-sati start/end date → #1748/#1979. `sun debilitated` −82% → cannot separate lost demand from lost rank at 19% query coverage. `yes`→gochar-2026 → uninterpretable.
- Festival pages (Dattatreya 12-23, Makar Sankranti/Pongal 01-15, Vasant Panchami 02-11) → pages exist; the gap is indexing: #1636, #1749, #2048. Makar Sankranti is 25 days out and unknown to Google.
- gochar-2027 (84 impr, pos 5.0, 0 clicks) → near #1922 (gochar-2026 CTR). Not filed separately.
- `/festivals` hub (212 impr, pos 22) → indexing/linking cluster above. Not filed.

## Rival gaps
`gsc-query-page.json` coverage_pct is 19% (window 2026-11-21..12-18). Demand = visible-query impressions only.

| Rival | Page (URL) | Feature | Do we have it? (shubhagya.com URL or "no") | Buildable from knowledge/*.md? (file section, "structure only", or [UNSOURCED]) | Demand (our GSC impressions for the matching query and window, or "seasonal") | Disposition (filed #N, or "not filed: <one-line reason>") |
|---|---|---|---|---|---|---|
| AstroSage | https://www.astrosage.com/horoscope/daily-horoscope.asp | Dated list of 12 signs, each linking to its own daily page | https://shubhagya.com/rashifal | structure only | rashifal 1,042 + aaj ka rashifal 545 (GSC 2026-11-21..12-18) | not filed: we already have the page, and the Hindi page is the ranking issue (#124) |
| Astrotalk | https://astrotalk.com/horoscope/daily-horoscope | Life-area cards (love, career, money, health) plus a 5-question FAQ | no | structure only | today rashifal 190 (GSC 2026-11-21..12-18) | not filed: overlaps the open #1978 and #1979 |
| GaneshaSpeaks | https://www.ganeshaspeaks.com/horoscopes/daily-horoscope/ | Daily/Yesterday/Tomorrow/Weekly/Monthly/Yearly tabs and per-area daily links | no | structure only | rashifal today 139 (GSC 2026-11-21..12-18) | not filed: tabs are a product decision; the cheaper lever (Hindi page position ~26-35) is already tracked |
| AstroSage | https://www.astrosage.com/2027/horoscope-2027.asp | 12-sign at-a-glance table, 2027 transit table, per-sign remedy, 6-question FAQ | no (/learn/rashifal-2027/, 4 impr; Hindi twin unknown to Google) | transit table [UNSOURCED] until checked against knowledge Gochara | seasonal (December) | not filed: commented on #1920 |
| Astrotalk | https://astrotalk.com/horoscope/yearly-horoscope | Sign grid, life-area cards, long explainer, 4-question FAQ | no | structure only | seasonal (December) | not filed: duplicate of #1920/#1978 |
| GaneshaSpeaks | https://www.ganeshaspeaks.com/horoscopes/yearly-horoscope/ | Period tabs and a 12-sign "Get Your 2027 Horoscope" link grid | no | structure only | seasonal (December) | not filed: duplicate of #1920 |
| Drik Panchang | https://www.drikpanchang.com/festivals/hindu-festivals.html | Lunar-month sections, Amanta/Purnimanta toggle, Jan–Feb festival cards | https://shubhagya.com/festivals (212 impr, pos 22.0, 0 clicks) | structure only | seasonal (January festivals, 25–52 days out) | not filed: gap is indexing (#1636, #1749, #2048), not hub layout |
| AstroSage | https://www.astrosage.com/festival/ | Grid of ~40 festival articles with years in titles | https://shubhagya.com/festivals | structure only | seasonal (January festivals) | not filed: we already cover the dates with /learn pages |

Blocked: none.
Rival set changes: none.

## Lessons applied
Repeated error themes (grounding, i18n, regression, tests) and #1979 stand-downs (already delivered, close via /prioritise) noted; nothing filed that touches #1979. Did not repeat MISS-type changes without a differing reason; #2069 is a CTA change, unlike the MISSed #1072–#1075 (not re-examined here — flag for the analyst).

## Follow-up (product-manager, second dispatch)
Filed nothing more. Not done, and not claimed:
- **Social step: NOT RUN** — `WebSearch` returned a tool error in the subagent's environment. No r/vedicastrology, r/astrology, Quora or X findings this week.
- **Corpus step: NOT RUN** — `data/` is absent in this checkout (no books present); a search against it would prove nothing. Any rule-shaped issue would carry `corpus: [UNSOURCED]`.
- **chief-guidance product-manager row:** none exists (grep returned nothing); only the seo-growth row was followed.
- **jupiter-in-10th-house head-term CTR issue: NOT filed.** Baseline confirmed (`/learn/jupiter-in-10th-house-career/`, GSC 2026-11-21..12-18): `jupiter in 10th house` 322 impr / 1 click / pos 8.0; `guru in 10th house` 123 / 0 / 7.9; `jupiter 10th house` 76 / 0 / 8.8 = 1 click in 521 impressions. Missing: competing SERP URL and a corpus cite for any new title claim. Zero token cost (title/meta edit). **Next cycle should file it** from a session with WebSearch and `data/`; metric: clicks on the three head terms in the 28 days after deploy vs baseline 1/521.
- Neither #2069 nor #2070 was re-checked by the product-manager against the evidence rule; they were filed by seo-growth.

## Rival step status
Rival step: SHORT — 4 rivals and 8 distinct fetched pages (need 10); seo-growth fetched 8 of the 20 allowed and no fetch failed, so the shortfall is under-fetching, not blocking. Not padded. `check_rival_report.py` exits 1 on the 10-URL minimum for this reason.
