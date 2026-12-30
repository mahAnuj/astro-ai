# Lessons — last 30 days (generated 2026-12-30T15:02:39Z)

Read this before planning, specifying or ranking. It is the loop's memory of what
failed, what moved nothing, and what rivals do. Built by `scripts/collect_lessons.py`;
deterministic, no LLM.

> **Grounding rule.** A competitor pattern may suggest what to BUILD (structure, tools,
> wording, speed). It never imports an astrological claim: a rule seen on a rival site
> ships only once it traces to `knowledge/*.md`.

## Repeated error themes: act on these

- **copy** — 2 QA FAIL(s): #2111, #2389
- **grounding** — 4 QA FAIL(s): #2023, #2103, #2124, #2136
- **i18n** — 12 QA FAIL(s): #1708, #2023, #2077, #2080, #2103, #2108, #2111, #2148, #2363, #2389, #2398
- **performance** — 3 QA FAIL(s): #2023, #2109, #2398
- **regression** — 17 QA FAIL(s): #1708, #1838, #1977, #1979, #2023, #2077, #2111, #2112, #2113, #2114, #2161, #2354, #2363, #2389, #2398
- **security** — 2 QA FAIL(s): #2113, #2114
- **tests** — 5 QA FAIL(s): #1836, #1838, #1977, #1979, #2201
- **tokens** — 3 QA FAIL(s): #2103, #2108, #2206

## Why cycles stood down (last 7 days): act on these

19 stand-down comments; reasons: already delivered 8, other 6, needs a workflow edit 3, fails the evidence check 2
- #2173: 3 cycles stood down on it (other) — chief rules on it

Ranking an issue listed here again, without the fix its line names, repeats a cycle that already built nothing.

## Our errors

- QA FAIL verdicts: 35
- reverted commits on main: 0
- failed verify-production runs: 7
- ops findings now: 4
  - [amber] loop-last-run-failed: agent-work.yml, rashifal-generate.yml: last run failed
  - [red] claude-quota: Claude weekly quota 100% used
  - [amber] loop-starved: 2 of the last 4 build cycles built nothing
  - [amber] outbox-noise: Loop comment noise rose: comments per PR 4.81 -> 7.33

## Our outcomes (analyst verdicts, latest per issue)

counts: HIT 2, INCONCLUSIVE 3, MET 25, MET_QUALIFIED 1, MISS 16, OTHER 4, PARTIAL 6, PENDING 13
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
- #1600: MISS — MISS
- #1606: MET — MET
- #1634: PENDING — pending — scoreable from 2027-01-01
- #1637: PENDING — pending — scoreable from 2027-01-01
- #1639: PENDING — pending — scoreable from 2027-01-31
- #1641: MET — MET
- #1690: PENDING — pending — scoreable from 2027-01-31
- #1692: MET — MET
- #1748: PENDING — pending — scoreable from 2027-01-11
- #1749: OTHER — first half MISSED by one day; second half pending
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
- #2245: MET — MET
- #2307: MET — MET
- #2345: PENDING — pending — scoreable from 2027-01-29

A MISS is the most useful line here: before proposing work of the same kind, say why this time differs, or do not propose it.

## Competitor patterns

- #1921 [closed] discover: make competitor gap-finding a required weekly step (2 competitor-pattern issues in 18 week
- #1920 [closed] seo: no public Rashifal / Horoscope 2027 — AstroSage has 'Horoscope 2027' live; per-Moon-sign yearly
- #1639 [closed] seo: Makar Sankranti / Pongal 2027 has no dated /learn page (festival hub at pos 41.7, 232 impr, 0 c
- #835 [closed] SEO debilitated-sun-career: 480 impressions on 'which sign' questions, 0 clicks — answer-first FAQ +
