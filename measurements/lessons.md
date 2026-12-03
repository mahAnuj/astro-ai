# Lessons — last 30 days (generated 2026-12-03T14:01:58Z)

Read this before planning, specifying or ranking. It is the loop's memory of what
failed, what moved nothing, and what rivals do. Built by `scripts/collect_lessons.py`;
deterministic, no LLM.

> **Grounding rule.** A competitor pattern may suggest what to BUILD (structure, tools,
> wording, speed). It never imports an astrological claim: a rule seen on a rival site
> ships only once it traces to `knowledge/*.md`.

## Repeated error themes: act on these

- **copy** — 9 QA FAIL(s): #815, #833, #841, #884, #960, #1000, #1077, #1590
- **grounding** — 30 QA FAIL(s): #701, #706, #713, #747, #772, #815, #833, #841, #845, #859, #875, #1011, #1027, #1057, #1058, #1063, #1077, #1086, #1132, #1150, #1167, #1169, #1345, #1375, #1590
- **i18n** — 8 QA FAIL(s): #737, #815, #875, #1057, #1150, #1511
- **performance** — 4 QA FAIL(s): #747, #815, #1590
- **regression** — 25 QA FAIL(s): #691, #704, #712, #737, #745, #747, #815, #841, #884, #1000, #1002, #1128, #1167, #1169, #1212, #1241, #1262
- **security** — 11 QA FAIL(s): #712, #747, #841, #846, #1000, #1150, #1162, #1167, #1169
- **tests** — 23 QA FAIL(s): #701, #713, #747, #754, #801, #804, #833, #841, #846, #913, #999, #1027, #1058, #1105, #1167, #1169, #1173, #1212
- **tokens** — 10 QA FAIL(s): #747, #815, #841, #846, #913, #1000, #1105, #1173, #1210

## Our errors

- QA FAIL verdicts: 100
- reverted commits on main: 0
- failed verify-production runs: 11
- ops findings now: 2
  - [amber] loop-last-run-failed: pr-gates.yml: last run failed
  - [amber] loop-starved: 3 of the last 4 build cycles built nothing

## Our outcomes (analyst verdicts, latest per issue)

counts: HIT 2, MISS 1, OTHER 8, PASS 1, PENDING 25, UNSCOREABLE 9
- #272: PASS — PASS on shape; the query-level half is NOT MET
- #276: OTHER — BAR MET, not attributable to the CTA
- #311: MISS — MISS
- #329: UNSCOREABLE — UNSCOREABLE at this traffic: 3 vs 10
- #426: PENDING — pending — scoreable from 2026-12-03
- #508: PENDING — pending — scoreable from 2026-12-04
- #513: UNSCOREABLE — unscoreable at this traffic
- #514: UNSCOREABLE — unscoreable at this traffic
- #515: UNSCOREABLE — unscoreable at this traffic
- #518: PENDING — pending — scoreable from 2026-12-07
- #523: UNSCOREABLE — unscoreable at this traffic
- #528: PENDING — pending — scoreable from 2026-12-10
- #553: HIT — HIT on the number, weakly attributable
- #570: PENDING — pending — not scoreable until the export exists (#782); earliest clean window 2026-12-04
- #685: PENDING — pending — scoreable from 2026-12-04
- #735: PENDING — pending — scoreable from 2026-12-12
- #835: PENDING — pending — scoreable from 2026-12-14
- #843: UNSCOREABLE — not scoreable from GA4/GSC
- #1066: PENDING — pending — scoreable from 2026-12-16; the metric needs an export that does not exist
- #1069: PENDING — pending — scoreable from 2026-12-20
- #1070: PENDING — pending — scoreable from 2026-12-25; blocked on a file nothing writes
- #1073: PENDING — pending — scoreable from 2026-12-17
- #1074: PENDING — pending — scoreable from 2026-12-17; floor at risk
- #1075: PENDING — pending — scoreable from 2026-12-17
- #1080: UNSCOREABLE — not scoreable from GA4/GSC
- #1083: UNSCOREABLE — not scoreable from GA4/GSC
- #1093: PENDING — pending — scoreable from 2026-12-16; the metric needs an export that does not exist
- #1115: OTHER — MET
- #1178: UNSCOREABLE — not scoreable from GA4/GSC
- #1217: OTHER — MET
- #1226: PENDING — pending — scoreable from 2026-12-19
- #1229: PENDING — pending — scoreable from 2026-12-19
- #1236: HIT — HIT, 7 of 7
- #1277: OTHER — MET
- #1322: PENDING — pending — scoreable from 2026-12-22
- #1325: PENDING — pending — scoreable from 2026-12-22
- #1336: PENDING — pending — scoreable from 2026-12-22
- #1400: OTHER — delivered; re-crawl of the ten largest pages is 6 of 10 on the 2026-11-26 capture
- #1409: OTHER — MET
- #1411: PENDING — pending — scoreable from 2026-12-24
- #1416: PENDING — pending — scoreable from 2026-12-24
- #1506: OTHER — MET, with a coverage caveat
- #1571: PENDING — pending — scoreable from 2027-02-28
- #1606: PENDING — pending — scoreable from 2026-12-30
- #1639: PENDING — pending — scoreable from 2027-01-31
- #1641: OTHER — MET

A MISS is the most useful line here: before proposing work of the same kind, say why this time differs, or do not propose it.

## Competitor patterns

- #1639 [closed] seo: Makar Sankranti / Pongal 2027 has no dated /learn page (festival hub at pos 41.7, 232 impr, 0 c
- #835 [closed] SEO debilitated-sun-career: 480 impressions on 'which sign' questions, 0 clicks — answer-first FAQ +
