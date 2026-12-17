# Lessons — last 30 days (generated 2026-12-17T02:16:01Z)

Read this before planning, specifying or ranking. It is the loop's memory of what
failed, what moved nothing, and what rivals do. Built by `scripts/collect_lessons.py`;
deterministic, no LLM.

> **Grounding rule.** A competitor pattern may suggest what to BUILD (structure, tools,
> wording, speed). It never imports an astrological claim: a rule seen on a rival site
> ships only once it traces to `knowledge/*.md`.

## Repeated error themes: act on these

- **grounding** — 7 QA FAIL(s): #1150, #1167, #1169, #1345, #1375, #1590
- **i18n** — 4 QA FAIL(s): #1150, #1511, #1708
- **regression** — 12 QA FAIL(s): #1167, #1169, #1212, #1241, #1262, #1708, #1838
- **security** — 5 QA FAIL(s): #1150, #1162, #1167, #1169
- **tests** — 11 QA FAIL(s): #1105, #1167, #1169, #1173, #1212, #1836, #1838
- **tokens** — 3 QA FAIL(s): #1105, #1173, #1210

## Why cycles stood down (last 7 days): act on these

9 stand-down comments; reasons: already delivered 5, other 2, fails the evidence check 1, needs the owner 1
- #1133: 3 cycles stood down on it (already delivered) — close it with evidence (`/prioritise`, or a session); never pick it again

Ranking an issue listed here again, without the fix its line names, repeats a cycle that already built nothing.

## Our errors

- QA FAIL verdicts: 37
- reverted commits on main: 0
- failed verify-production runs: 8
- ops findings now: 3
  - [amber] loop-last-run-failed: agent-research.yml, agent-work.yml: last run failed
  - [red] claude-quota: Claude weekly quota 100% used
  - [amber] token-ceiling: Peak day used 86% of the Groq daily budget

## Our outcomes (analyst verdicts, latest per issue)

counts: HIT 3, INCONCLUSIVE 2, MISS 5, OTHER 14, PENDING 27, UNSCOREABLE 4
- #426: MISS — MISS on guard (b)
- #508: INCONCLUSIVE — INCONCLUSIVE by the issue's own rule — the ranking gain it started from is gone
- #518: MISS — MISS on the secondary target, primary click metric unmeasured
- #528: OTHER — MET on the stated metric; the thesis is NOT met — 130 events still carried the question in `page_location`
- #553: HIT — HIT on the number, weakly attributable
- #570: HIT — HIT on the presence test; the "received a click" denominator is unmeasured
- #685: INCONCLUSIVE — INCONCLUSIVE by the issue's own rule — and not a pass
- #735: OTHER — MET — the tag no longer boots on admin pages
- #782: OTHER — MET
- #835: MISS — MISS on the clicks bar; position held
- #843: UNSCOREABLE — not scoreable from GA4/GSC
- #1017: PENDING — pending — scoreable from 2026-12-26
- #1065: PENDING — pending — scoreable from 2026-12-20
- #1066: MISS — MISS on the stated metric; cause not separable
- #1069: PENDING — pending — scoreable from 2026-12-20
- #1070: PENDING — pending — scoreable from 2026-12-25; blocked on a file nothing writes
- #1073: PENDING — pending — scoreable from 2026-12-17
- #1074: PENDING — pending — scoreable from 2026-12-17; floor at risk
- #1075: PENDING — pending — scoreable from 2026-12-17
- #1080: UNSCOREABLE — not scoreable from GA4/GSC
- #1083: UNSCOREABLE — not scoreable from GA4/GSC
- #1093: MISS — MISS by 1 event — and the one event is not the `/unsubscribe` path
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
- #1408: OTHER — MET
- #1409: OTHER — MET
- #1411: PENDING — pending — scoreable from 2026-12-24
- #1416: PENDING — pending — scoreable from 2026-12-24
- #1430: PENDING — pending — scoreable from 2026-12-25
- #1436: OTHER — MET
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
- #1748: PENDING — pending — scoreable from 2027-01-11
- #1771: PENDING — pending — scoreable from 2027-01-09
- #1861: PENDING — pending — scoreable from 2027-01-15
- #1898: PENDING — pending — scoreable from 2027-01-15
- #1905: PENDING — pending — scoreable from 2027-01-11

A MISS is the most useful line here: before proposing work of the same kind, say why this time differs, or do not propose it.

## Competitor patterns

- #1921 [open] discover: make competitor gap-finding a required weekly step (2 competitor-pattern issues in 18 week
- #1920 [open] seo: no public Rashifal / Horoscope 2027 — AstroSage has 'Horoscope 2027' live; per-Moon-sign yearly
- #1639 [closed] seo: Makar Sankranti / Pongal 2027 has no dated /learn page (festival hub at pos 41.7, 232 impr, 0 c
- #835 [closed] SEO debilitated-sun-career: 480 impressions on 'which sign' questions, 0 clicks — answer-first FAQ +
