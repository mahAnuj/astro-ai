# /prioritise report, 2026-12-20. Verified against origin/main = 10c99c0c

Produced by project-manager (read-only, foreground). Local main clean and equal to origin. Only open PR is #2032 (superseded).

## Inputs and environment gaps
- Newer cache: `measurements/prioritise/latest.md` (2026-12-14, aacb2026). `BACKLOG.md` is 2026-08-25 / 36 issues; used for no verdict.
- Open count: 143 (`gh issue list --limit 300`; `--limit 100` silently drops 43).
- `/tmp/measure/report.md` present (analyst, 2026-12-20); ranked against.
- `AGENT_STATUS.md` absent. **`data/` absent: nothing here is source-verified astrologically.** No production probe/POST, `/health` not re-probed.
- `validate_issue.py`: all 8 growth issues probed (#1979 #1978 #1636 #1749 #1922 #1791 #1920 #1714) returned NO-REPRO (shell/jq repros, not HTTP). Per #281 that means "not checkable by HTTP probe"; premises were established from issue/PR comments, `measurements/*.json`, workflow files and `gh run`.
- `resolve_provenance.py` on those 8: all trusted. `verify_issue_evidence.py`: PASS for #1922, #1979, #1978. Other candidates unprobed.

## 60/40 split (`growth_split.py`)
- Today 0 growth / 1 other / 0 exempt (lags up to an hour; cycle comments cite 8/9/4 = 0.471). W52 0/1. Month 79 growth / 120 other / 19 exempt = 0.397. `must_pick_growth`: true.
- No exempt (blocker / [OPS] high) issue has a live harm: #807 last 6 agent-work runs succeeded; #936 prioritise runs 12-19, 12-20 succeeded; #949 seven_day 0.31; #847/#697 stale per chief 12-14.
- Weekly goals (#1246): g1 growth floor 0.6; g2 clicks 640; g3 impressions 49,000; g4 new users 1,100; g5 finish Rashifal 2027 follow-ups.
- Chief direction followed: growth first (#1978/#1979 slices, #1636 links, #1749 Onam slice on 12-21 if analyst read allows); none eligible means best other item, never a stand-down.
- **Finding for seo-growth/chief: growth supply is thin. No eligible growth issue beyond a held #1749 slice and one chief ruling. The 60% target needs supply.** Candidate with no issue: `/hi/rashifal` (2,556 impressions, position 31.0).

## Queue
1. **#1749 (growth; g2-g5)** Onam 2027 slice, buildable from 2026-12-21 not before. Slices 1-13 merged (#1980 12-19); further slices held for the 12-21 analyst indexing read (Makar Sankranti 2027 still "Discovered, not indexed" after 27 days). Caveat: Onam 2027-09-12 is ~8 months out vs the issue's "queue ~6 weeks ahead"; if the read says lead time is long, build it, otherwise next eligible item steps up. Small, `/feature` via `partial/1749-`; festival-date source must be recorded in a comment.
2. **#1978 remaining slice (growth)** Rashifal 2027 per-sign life areas. EN hub (#2016), Hindi blocks (#2023), anchors (#2022) shipped. Remainder: Raman Ch. XII per-house prose (source absent), owner ruling (act #4) on shipping houses-only by 12-28, Hindi review (#2007). Cycle picks it only if a buildable slice exists; else propose a closing sub-issue. Needs astro-auditor.
3. **#1979 item 2 (growth)** gochar-2026 / sade-sati links to the 2027 hub. Needs one chief ruling: "ship now" or "wait until 12-30" (#1600 read confound). Small. NOT recommended inside it: title edits on ranking pages (lessons.md: 4/4 misses, #1072-#1075).
4. **QA follow-up bundle on `/admin/ops` UI (other, priority:low, `/bug`)**: #2038 #2019 #2012 #1843 #1490 #1587 and `partial/1133` follow-ups; one PR to avoid collisions in `admin_ops.html`/`ops_*.py`. Display accuracy on an admin page only. Not probed individually; #1491/#1555 may be delivered.
5. **#741 then #402 (other, priority:high)** ground `ask*` prompts in `knowledge/` retrieval. Both `needs-evidence`; Evidence Block retrofit, astro-auditor, token measurement first. `prompts/`+`knowledge/` are TRUST_BOUNDARY (held for chief). #741 body not read this pass; probe before picking.
6. **#1922 (growth)** gochar-2026 CTR 0.39% at position 4.0 (5,324 impressions). Diagnosis exists (not attributable to #1602, p~0.07). No title edit without a different method; a SERP snippet/schema change with a measured control, filed by seo-growth. Last because not buildable as written.
7. **#1505 item 2 / #1555 residue**: test-count-drop ruling is a chief act. Listed only so it is not re-raised.

## Stale list: proposed closures (NOTHING was closed)
| # | Evidence |
|---|---|
| #953 #1437 #1448 #1534 | At 10c99c0c `grep -n -E "page-daily|by query-page|page-locations|journeys" .github/workflows/agent-measure.yml` hits lines 192,194,196,198 citing these issues; `measurements/` has gsc-page-daily, gsc-query-page, ga4-page-locations, ga4-journeys json. |
| #1432 | Parent of #1437, whose comment says it closes it. |
| #1517 | `qa-on-green.yml` lines 66-78 key the group on branch plus green/idle/red suffix (read, not run). |
| #1288 | `agent-merge.yml` 663, 859 use `gh api --paginate`; per_page=100 at 261/355 are bounded listings. |
| #1363 | PR #1357 state MERGED. |
| #1347 | `gh pr list --state open` shows only #2032. |
| #807 #936 #949 | Runs succeeded / seven_day 0.31 (see above). |
| #847 #697 | Carried from chief 12-14, not re-measured. |
| #1491 #1555 | Per today's cycle comment on #1979: delivered (decision doc "Correction (#1491)"; #1555 items in #1966/#1973/#1984). **Reported, not re-verified.** |
| PR #2032 | Superseded by #2033 (c205355f, closes #2030); CONFLICTING, no labels. |
| #1861 | Already CLOSED. |
| #1076 #1469 | Carried unchecked (no on-site decline; `muhurat_searched` now in GA4). |
| #1791 | Diagnosed 12-11: removed wording not the cause. Close as observation. |
| #1920 | Hubs/per-sign shipped (#1925 #2016 #2022 #2023); remainder lives on #1978/#1979. **ACs not checked; verify first.** |
| #1714 | Slice #1716 merged; remainder unprobed. |
| #1219 #1107 #1133 | Chief says delivered but open; not re-verified. Do not pick #1107/#1133. |
| #1255 #1207 #1364 #1237 #1807 #1783 #1518 | `qa-pass` + merged PRs; leave to close-on-evidence. |

## Blocked
| # | Waits on | Unblocked disclosure / sub-issue |
|---|---|---|
| #1978 residue | Owner ruling (act #4), 12-28 deadline; Raman Ch. XII absent | Sub-issue "disclose houses-only reading, decide by 12-28" |
| #2007 | Hindi native reader | own issue |
| #1979 | chief ruling (item 2); items 5, 7, 8 not buildable | |
| #1636 | Search Console "request indexing" (loop cannot) | in-body links on each new 15 Jan page |
| #1834 | owner registers GA4 custom dimensions | |
| #1895 | owner act: workflow edit (act #1) | |
| #1467 #1468 | harness refuses `.claude/settings.json`; workflow edit | |
| #1659 #1687 #931 #1352 #1304 #568 | workflow edits or gcloud | |
| #1105 | owner acts (lifecycle rule, privacy wording act #5, act #4) | ONE sub-issue naming the lifecycle-rule act; then close with #1173 #1214 #1314 #1596 |
| #1029 #1028 #751 #777 #178 #175 #201 | `data/` absent / source decision | disclosure copy only |
| #1781 #1351 #925 | ops amber, no loop lever | none |

## Explicitly not recommended
- A #1749 build before 12-21 (rows 8+ months out; decision record holds slices).
- Title edits on ranking pages (#1979 item 4, #1922): 4/4 misses in lessons.md.
- #1107, #1133 (delivered).
- Redesign epic #233 and #242-#251; proposals #114 #115 #128 #129 #131 (unprobed, no goal, cost risk).
- #1256 code index (step 1 #1467 blocked).
- #1189 #1190 #1184 always-on spikes.
- #1861 (closed), #1834 (owner-blocked) as work items.

## Deltas
- Since latest.md (12-14): #1861 closed; #1920/#1978/#1979 gained slices (#1925 #2016 #2022 #2023); #1636 gained #2034; #1749 gained #1980, held to 12-21; #1874 no longer open; #1979 item 9 (homepage TTFB) closed as "no lever" (~0.45 s connection, ~14 ms render); month split 0.397.
- Re-verified at 10c99c0c: #1979 #1978 #1920 #1922 #1791 #1749 #1714 #1636 and stale items marked verified.
- New: ~20 QA follow-ups (#2038 #2019 #2012 ...) and #2007.
- Carried unchecked: everything em-dashed.

## Open-issue index (143 open; compressed; em-dash = not re-verified)
| # | Short title | State | checked@ |
|---|---|---|---|
| 1749 | festival pages | queue 1 | 10c99c0c |
| 1978 | Rashifal 2027 life areas | queue 2 | 10c99c0c |
| 1979 | seo rank audit follow-ups | queue 3 | 10c99c0c |
| 2038 2019 2012 1843 1587 1490 1807 1783 1555 1518 1505 1491 | QA follow-ups | queue 4 (1491, 1555 propose close) | — |
| 741 402 | ask grounding | queue 5 | — |
| 1922 | gochar-2026 CTR | queue 6 | 10c99c0c |
| 1920 | 2027 horoscope page | verify ACs, close/reclassify | 10c99c0c |
| 1714 | /muhurat /dasha indexing | remainder unprobed | 10c99c0c |
| 1636 | indexing | blocked | 10c99c0c |
| 1791 | rahu-ketu impressions | propose close | 10c99c0c |
| 2007 1834 1895 | owner/reader blocked | blocked | — |
| 1469 1076 | propose close (carried) | | — |
| 1448 1437 1534 953 1432 | agent-measure exports | propose close | 10c99c0c |
| 1517 1288 | qa-on-green group; pagination | propose close | 10c99c0c |
| 1364 1237 1207 1255 | qa-pass + merged | close-on-evidence | — |
| 1363 1347 807 936 949 | [OPS] condition gone | propose close | 10c99c0c |
| 847 697 | [OPS] build-lane waste | propose close | — |
| 1781 1351 1219 925 | [OPS] amber | not recommended | — |
| 1687 1659 1352 931 1304 568 1468 1467 | workflow/gcloud acts | blocked | — |
| 1256 1254 | tokens/code index | blocked / not recommended | — |
| 1133 1107 | delivered per chief | not recommended | — |
| 1105 | privacy deletion | blocked | — |
| 1029 1028 751 777 914 773 581 211 201 178 175 | astrology correctness | blocked (`data/`) | — |
| 1184 1189 1190 | always-on epic | not recommended | — |
| 1269 1246 1287 | UI proposal / weekly goals | live/tracking | — |
| 1030 | corpus fetch | carried | — |
| 975 918 911 821 770 698 664 657 648 641 634 633 567 502 459 456 453 447 444 423 413 403 391 365 351 341 340 335 327 291 282 | loop/infra chores | carried | — |
| 742 740 194 159 | retrieval/RAG proposals | carried | — |
| 733 700 | chores | carried | — |
| 267 264 263 251-242 233 203 198 | redesign/design epic | not recommended | — |
| 212 185 151 150 140 131 129 128 124 115 114 | older features/SEO/bugs | carried | — |

Caveats: index is grouped, not one row per issue; #124 (`/hi/` URLs, priority:high, seo) and #267 are the oldest SEO items, carried unprobed and worth a probe next pass.
