# Lessons — last 30 days (generated 2026-12-25T11:14:38Z)

Read this before planning, specifying or ranking. It is the loop's memory of what
failed, what moved nothing, and what rivals do. Built by `scripts/collect_lessons.py`;
deterministic, no LLM.

> **Grounding rule.** A competitor pattern may suggest what to BUILD (structure, tools,
> wording, speed). It never imports an astrological claim: a rule seen on a rival site
> ships only once it traces to `knowledge/*.md`.

## Repeated error themes: act on these

- **copy** — 2 QA FAIL(s): #1590, #2111
- **grounding** — 5 QA FAIL(s): #1590, #2023, #2103, #2124, #2136
- **i18n** — 10 QA FAIL(s): #1511, #1708, #2023, #2077, #2080, #2103, #2108, #2111, #2148
- **performance** — 3 QA FAIL(s): #1590, #2023, #2109
- **regression** — 13 QA FAIL(s): #1708, #1838, #1977, #1979, #2023, #2077, #2111, #2112, #2113, #2114, #2161
- **security** — 2 QA FAIL(s): #2113, #2114
- **tests** — 4 QA FAIL(s): #1836, #1838, #1977, #1979
- **tokens** — 2 QA FAIL(s): #2103, #2108

## Why cycles stood down (last 7 days): act on these

19 stand-down comments; reasons: already delivered 11, other 3, fails the evidence check 2, needs the owner 2, needs a workflow edit 1
- #1979: 4 cycles stood down on it (already delivered) — close it with evidence (`/prioritise`, or a session); never pick it again

Ranking an issue listed here again, without the fix its line names, repeats a cycle that already built nothing.

## Our errors

- QA FAIL verdicts: 32
- reverted commits on main: 0
- failed verify-production runs: 7
- ops findings now: 2
  - [amber] loop-last-run-failed: agent-prioritise.yml: last run failed
  - [amber] outbox-noise: Loop comment noise rose: duplicate rate 2.0% -> 3.3%

## Our outcomes (analyst verdicts, latest per issue)

counts: HIT 2, INCONCLUSIVE 2, MET 21, MET_QUALIFIED 1, MISS 13, OTHER 4, PARTIAL 5, PENDING 19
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
- #1017: PENDING — pending — scoreable from 2026-12-26
- #1065: MISS — MISS on the primary metric
- #1066: MISS — MISS on the stated metric; cause not separable
- #1067: MET — MET on the GA4 half; the headless full-load half is not measurable
- #1068: OTHER — ratio not computable this run
- #1069: MET — MET on the stated metric's first half; the second half is not measurable from any export
- #1070: PENDING — pending — scoreable from 2026-12-25; blocked on a file nothing writes
- #1071: MET — MET
- #1072: MISS — MISS
- #1073: MISS — MISS on the stated metric
- #1074: MISS — MISS
- #1075: MISS — MISS
- #1093: MISS — MISS by 1 event — and the one event is not the `/unsubscribe` path
- #1115: MET — MET
- #1175: OTHER — NO MEASURABLE EFFECT on the readable proxy; structural half already closed on production evidence
- #1208: MET — MET
- #1217: MET — MET
- #1226: OTHER — cannot be scored as written
- #1229: PARTIAL — PARTIAL
- #1322: MISS — MISS on the stated bounce bar; cause not separable
- #1325: MISS — MISS on all three stated bars
- #1336: MISS — MISS
- #1400: OTHER — delivered; re-crawl of the ten largest pages is 6 of 10 on the 2026-11-26 capture
- #1408: MET — MET
- #1409: MET — MET
- #1411: PARTIAL — PARTIAL
- #1416: PARTIAL — PARTIAL
- #1430: PENDING — pending — scoreable from 2026-12-25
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
- #1771: PENDING — pending — scoreable from 2027-01-09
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

A MISS is the most useful line here: before proposing work of the same kind, say why this time differs, or do not propose it.

## Competitor patterns

- #1920 [open] seo: no public Rashifal / Horoscope 2027 — AstroSage has 'Horoscope 2027' live; per-Moon-sign yearly
- #1921 [closed] discover: make competitor gap-finding a required weekly step (2 competitor-pattern issues in 18 week
- #1639 [closed] seo: Makar Sankranti / Pongal 2027 has no dated /learn page (festival hub at pos 41.7, 232 impr, 0 c
- #835 [closed] SEO debilitated-sun-career: 480 impressions on 'which sign' questions, 0 clicks — answer-first FAQ +
