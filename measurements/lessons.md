# Lessons — last 30 days (generated 2026-12-27T01:01:20Z)

Read this before planning, specifying or ranking. It is the loop's memory of what
failed, what moved nothing, and what rivals do. Built by `scripts/collect_lessons.py`;
deterministic, no LLM.

> **Grounding rule.** A competitor pattern may suggest what to BUILD (structure, tools,
> wording, speed). It never imports an astrological claim: a rule seen on a rival site
> ships only once it traces to `knowledge/*.md`.

## Repeated error themes: act on these

- **copy** — 2 QA FAIL(s): #1590, #2111
- **grounding** — 5 QA FAIL(s): #1590, #2023, #2103, #2124, #2136
- **i18n** — 9 QA FAIL(s): #1708, #2023, #2077, #2080, #2103, #2108, #2111, #2148
- **performance** — 3 QA FAIL(s): #1590, #2023, #2109
- **regression** — 13 QA FAIL(s): #1708, #1838, #1977, #1979, #2023, #2077, #2111, #2112, #2113, #2114, #2161
- **security** — 2 QA FAIL(s): #2113, #2114
- **tests** — 5 QA FAIL(s): #1836, #1838, #1977, #1979, #2201
- **tokens** — 3 QA FAIL(s): #2103, #2108, #2206

## Why cycles stood down (last 7 days): act on these

25 stand-down comments; reasons: already delivered 12, other 5, fails the evidence check 4, needs the owner 2, needs a workflow edit 2
- #1979: 3 cycles stood down on it (already delivered) — close it with evidence (`/prioritise`, or a session); never pick it again
- #2173: 3 cycles stood down on it (other) — chief rules on it

Ranking an issue listed here again, without the fix its line names, repeats a cycle that already built nothing.

## Our errors

- QA FAIL verdicts: 31
- reverted commits on main: 0
- failed verify-production runs: 6
- ops findings now: 2
  - [amber] loop-starved: 2 of the last 4 build cycles built nothing
  - [amber] outbox-noise: Loop comment noise rose: duplicate rate 1.3% -> 3.4%; comments per PR 3.51 -> 7.2

## Our outcomes (analyst verdicts, latest per issue)

counts: HIT 2, INCONCLUSIVE 3, MET 22, MET_QUALIFIED 1, MISS 15, OTHER 3, PARTIAL 6, PENDING 15
- #426: MISS — MISS on guard (b)
- #508: INCONCLUSIVE — INCONCLUSIVE by the issue's own rule — the ranking gain it started from is gone
- #518: MISS — MISS on the secondary target, primary click metric unmeasured
- #528: MET_QUALIFIED — MET on the stated metric; the thesis is NOT met — 130 events still carried the question in `page_location`
- #553: HIT — HIT on the number, weakly attributable
- #570: HIT — HIT on the presence test; the "received a click" denominator is unmeasured
- #685: INCONCLUSIVE — INCONCLUSIVE by the issue's own rule — and not a pass
- #735: MET — MET — the tag no longer boots on admin pages
- #782: MET — MET
- #835: MISS — MISS on the clicks bar; position held
- #953: MET — MET
- #1017: MISS — MISS on the primary page, MET on the secondary page
- #1065: MISS — MISS on the primary metric
- #1066: MISS — MISS on the stated metric; cause not separable
- #1067: MET — MET on the GA4 half; the headless full-load half is not measurable
- #1068: OTHER — ratio not computable this run
- #1069: MET — MET on the stated metric's first half; the second half is not measurable from any export
- #1070: PARTIAL — PARTIAL
- #1071: MET — MET
- #1072: MISS — MISS
- #1073: MISS — MISS on the stated metric
- #1074: MISS — MISS
- #1075: MISS — MISS
- #1093: MISS — MISS by 1 event — and the one event is not the `/unsubscribe` path
- #1175: OTHER — NO MEASURABLE EFFECT on the readable proxy; structural half already closed on production evidence
- #1208: MET — MET
- #1217: MET — MET
- #1226: OTHER — cannot be scored as written
- #1229: PARTIAL — PARTIAL
- #1322: MISS — MISS on the stated bounce bar; cause not separable
- #1325: MISS — MISS on all three stated bars
- #1336: MISS — MISS
- #1408: MET — MET
- #1409: MET — MET
- #1411: PARTIAL — PARTIAL
- #1416: PARTIAL — PARTIAL
- #1430: INCONCLUSIVE — INCONCLUSIVE by the issue's own rule
- #1432: MET — MET
- #1436: MET — MET
- #1437: MET — MET
- #1448: MET — MET
- #1469: PARTIAL — PARTIAL
- #1506: MET — MET, with a coverage caveat
- #1534: PARTIAL — PARTIAL
- #1571: PENDING — pending — scoreable from 2027-02-28
- #1600: PENDING — pending — scoreable from 2026-12-30
- #1606: PENDING — pending — scoreable from 2026-12-30
- #1634: PENDING — pending — scoreable from 2027-01-01
- #1637: PENDING — pending — scoreable from 2027-01-01
- #1639: PENDING — pending — scoreable from 2027-01-31
- #1641: MET — MET
- #1690: PENDING — pending — scoreable from 2027-01-31
- #1692: MET — MET
- #1748: PENDING — pending — scoreable from 2027-01-11
- #1771: MISS — MISS
- #1861: PENDING — pending — scoreable from 2027-01-15
- #1898: PENDING — pending — scoreable from 2027-01-15
- #1905: PENDING — pending — scoreable from 2027-01-11
- #1912: PENDING — pending — scoreable from 2027-01-18
- #1926: PENDING — pending — scoreable from 2027-01-31
- #1969: PENDING — pending — scoreable from 2027-01-19; likely unscoreable at this traffic
- #2050: MET — MET
- #2051: MET — MET
- #2099: MET — MET
- #2163: PENDING — pending — scoreable from 2027-01-24
- #2179: MET — MET
- #2230: MET — MET

A MISS is the most useful line here: before proposing work of the same kind, say why this time differs, or do not propose it.

## Competitor patterns

- #1920 [open] seo: no public Rashifal / Horoscope 2027 — AstroSage has 'Horoscope 2027' live; per-Moon-sign yearly
- #1921 [closed] discover: make competitor gap-finding a required weekly step (2 competitor-pattern issues in 18 week
- #1639 [closed] seo: Makar Sankranti / Pongal 2027 has no dated /learn page (festival hub at pos 41.7, 232 impr, 0 c
- #835 [closed] SEO debilitated-sun-career: 480 impressions on 'which sign' questions, 0 clicks — answer-first FAQ +
