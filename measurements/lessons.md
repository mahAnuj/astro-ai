# Lessons — last 30 days (generated 2026-12-10T04:51:48Z)

Read this before planning, specifying or ranking. It is the loop's memory of what
failed, what moved nothing, and what rivals do. Built by `scripts/collect_lessons.py`;
deterministic, no LLM.

> **Grounding rule.** A competitor pattern may suggest what to BUILD (structure, tools,
> wording, speed). It never imports an astrological claim: a rule seen on a rival site
> ships only once it traces to `knowledge/*.md`.

## Repeated error themes: act on these

- **copy** — 6 QA FAIL(s): #841, #884, #960, #1000, #1077, #1590
- **grounding** — 20 QA FAIL(s): #841, #845, #859, #875, #1011, #1027, #1057, #1058, #1063, #1077, #1086, #1132, #1150, #1167, #1169, #1345, #1375, #1590
- **i18n** — 6 QA FAIL(s): #875, #1057, #1150, #1511, #1708
- **regression** — 18 QA FAIL(s): #841, #884, #1000, #1002, #1128, #1167, #1169, #1212, #1241, #1262, #1708
- **security** — 8 QA FAIL(s): #841, #846, #1000, #1150, #1162, #1167, #1169
- **tests** — 16 QA FAIL(s): #841, #846, #913, #999, #1027, #1058, #1105, #1167, #1169, #1173, #1212
- **tokens** — 7 QA FAIL(s): #841, #846, #913, #1000, #1105, #1173, #1210

## Why cycles stood down (last 7 days): act on these

22 stand-down comments; reasons: already delivered 16, needs a workflow edit 3, fails the evidence check 2, other 1
- #1107: 10 cycles stood down on it (already delivered) — close it with evidence (`/prioritise`, or a session); never pick it again
- #1437: 3 cycles stood down on it (needs a workflow edit) — a session authors the workflow half; chief routes it

Ranking an issue listed here again, without the fix its line names, repeats a cycle that already built nothing.

## Our errors

- QA FAIL verdicts: 67
- reverted commits on main: 0
- failed verify-production runs: 13
- ops findings now: 3
  - [amber] loop-last-run-failed: agent-prioritise.yml: last run failed
  - [amber] loop-idle: Build lane idle 78% of the last 7d
  - [amber] cycle-tokens: Claude tokens per merged PR rose 53% in 7d

## Our outcomes (analyst verdicts, latest per issue)

counts: HIT 3, INCONCLUSIVE 2, MISS 3, OTHER 12, PENDING 26, UNSCOREABLE 5
- #276: OTHER — BAR MET, not attributable to the CTA
- #311: MISS — MISS
- #329: UNSCOREABLE — UNSCOREABLE at this traffic: 3 vs 10
- #426: MISS — MISS on guard (b)
- #508: INCONCLUSIVE — INCONCLUSIVE by the issue's own rule — the ranking gain it started from is gone
- #518: MISS — MISS on the secondary target, primary click metric unmeasured
- #528: OTHER — MET on the stated metric; the thesis is NOT met — 130 events still carried the question in `page_location`
- #553: HIT — HIT on the number, weakly attributable
- #570: HIT — HIT on the presence test; the "received a click" denominator is unmeasured
- #685: INCONCLUSIVE — INCONCLUSIVE by the issue's own rule — and not a pass
- #735: PENDING — pending — scoreable from 2026-12-12
- #782: OTHER — MET
- #835: PENDING — pending — scoreable from 2026-12-14
- #843: UNSCOREABLE — not scoreable from GA4/GSC
- #1017: PENDING — pending — scoreable from 2026-12-26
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
- #1208: OTHER — MET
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
- #1430: PENDING — pending — scoreable from 2026-12-25
- #1506: OTHER — MET, with a coverage caveat
- #1571: PENDING — pending — scoreable from 2027-02-28
- #1600: PENDING — pending — scoreable from 2026-12-30
- #1606: PENDING — pending — scoreable from 2026-12-30
- #1634: PENDING — pending — scoreable from 2027-01-01
- #1637: PENDING — pending — scoreable from 2027-01-01
- #1639: PENDING — pending — scoreable from 2027-01-31
- #1641: OTHER — MET
- #1690: PENDING — pending — scoreable from 2027-01-31
- #1692: OTHER — MET
- #1771: PENDING — pending — scoreable from 2027-01-09

A MISS is the most useful line here: before proposing work of the same kind, say why this time differs, or do not propose it.

## Competitor patterns

- #1639 [closed] seo: Makar Sankranti / Pongal 2027 has no dated /learn page (festival hub at pos 41.7, 232 impr, 0 c
- #835 [closed] SEO debilitated-sun-career: 480 impressions on 'which sign' questions, 0 clicks — answer-first FAQ +
