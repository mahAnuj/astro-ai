# /prioritise report, 2026-12-14. Verified against origin/main = aacb2026

Produced by the project-manager agent (foreground dispatch). Local main was clean and equal to origin. The only open build branch is PR #1874.

## Inputs
- `measurements/prioritise/latest.md` is dated 2026-11-08, so it is newer than `BACKLOG.md`. BACKLOG.md's last scan is 2026-08-25 and its header says 36 open. Both are caches and both are stale.
- **148 issues are open** (`gh issue list --limit 300`), not ~60. `--limit 100` silently drops the 48 oldest.
- Also read: `/tmp/measure/report.md` (2026-12-14), `measurements/lessons.md`, `measurements/sync/chief-guidance.md` (2026-12-14), `growth_split.py`.
- `AGENT_STATUS.md` is absent (gitignored).
- Production `/health` was not re-probed. PM's comment on #1749 this morning records build_sha f943fa9c, and the main tip since then is measurements-only.

## Environment gaps
- `data/` is absent, so no corpus check was possible. No astrological claim here is source-verified.
- No POST probes and no HTTP repro were run.
- Every `validate_issue.py` call returned NO-REPRO. None of these issues has an HTTP repro. Per #281 that means "not checkable by HTTP probe". Each premise was established by `grep`, `gh pr`, `gh run`, or by reading `measurements/` files.
- `resolve_provenance.py` was run on 33 issues. All 33 are TRUSTED. Items carried forward without running it are marked in the index.

## 60/40 split (`growth_split.py`)
- Today: 1 growth / 3 other, exempt 0, share 0.25.
- W51: 1 / 3.
- Month: 37 growth / 70 other / 13 exempt, share 0.346.
- `must_pick_growth`: true.
- No real exempt item now:
  - #807: last 8 `agent-work` runs succeeded.
  - #936: `agent-prioritise` runs on 12-11 succeeded. The only failure is 12-06.
  - #949: `claude_usage.json` seven_day is now 0.70.
  - #847, #697, #1347: stale (see below).
- Chief direction, followed:
  - Take the next #1749 slice before Gita Jayanti (20 Dec).
  - Do NOT pick #1107 or #1133.
  - seo-growth files band-page issues from `gsc-band.json`.
  - When no growth issue is eligible, build the best other issue.
- Eligible growth supply: **#1749 only**, already in flight (PR #1874). #1714 was not probed; its remainder sits in PR #1716's body, which was not read.
- **Finding for chief and seo-growth: no eligible growth issue beyond #1749. The 60% target needs supply.**

## Queue

**1. #1749 (growth; goals g2/g3/g4/g5): finish what is in flight. Start no new build.**
- Slice 13 (Diwali 2027) is PR #1874 (`partial/1749-diwali-2027`). It is ready, `qa-pass` + `qa:in-cycle`, last commit 05:55Z today. It waits on gates and `agent-merge`.
- Slices 1-12 are merged.
- Next decision point is the 2026-12-21 analyst read on indexing lead time. Every earlier 2027 page shows 0 impressions, and Makar Sankranti was still not indexed 6 days after shipping.
- It serves four of five weekly goals, and chief names it.
- Check `gh run list --workflow=agent-merge.yml` before concluding the PR was refused.
- A second #1749 cycle now would duplicate #1874.

**2. #1861 (growth, `analytics`): repair the Evidence Block, then build.**
- Harm: nothing the loop reads says whether anyone signs in. The analyst has reported the gap in four reports. Returning share is 9.6% (-3.7pp). GA4 shows 0 `login` events.
- `verify_issue_evidence.py 1861` returns FAIL with 3 problems, so no engineer yet. First step: `/discover` or `product-manager` retrofits repro, corpus, tokens, thesis and metric. The filer is the claude App (trusted).
- Then `/feature` for a server-side sign-in count with no LLM call. Small. Needs a metric read after deploy.

**3. #741, then #402 (non-growth, started, priority:high, qa-pass).**
- #402 (ask: life-area coverage) has merged partial PRs #706 and #758. Its 2026-11-13 comment says AC2 is blocked on #741 (ground the ask prompts in `knowledge/` retrieval).
- #741 carries `needs-evidence`. Fixing that is the unblocker.
- Medium size, `/feature` after the evidence retrofit. It touches a prompt, so it needs an astro-auditor dispatch and a token measurement. `prompts/` and `knowledge/` are `TRUST_BOUNDARY`, held for chief.
- Caveat: #741's body was not read. Its position rests on #402's blocking chain. If #741 is not buildable, #402 has no remainder.

**4. QA follow-up bundle (non-growth, priority:low, ops UI).**
- Issues: #1843, #1833, #1831, #1794, #1761, #1622, #1555, #1485, #1484, #1491, #1490.
- All touch `admin_ops.html` and `ops_*.py` (the #1133 slices), so one PR avoids collisions.
- Harm is low: display accuracy on the admin page. Examples: #1843 counts one failure in two categories, #1833 hides a skipped day when every other day is zero.
- Best probe-able "other" item. Small to medium, `/bug`, normal suite and mutation sweep only.

**5. #1105 (privacy deletion, priority:high): the buildable remainder is done.**
- Merged: #1173 (account deletion), #1214 (natal blob erasure), #1314 and #1596 (privacy copy).
- PR #1214's body says what remains are owner acts: apply the bucket lifecycle rule; `privacy.html` wording (act #5); whether `llm/natal/` joins the 30-day rule (act #4).
- Proposal: file ONE sub-issue naming the owner's single act (apply the bucket lifecycle rule), then close #1105 with the PR list. It does not need a build-lane slot.

**6. Growth supply: a request to seo-growth, not a ticket.** Candidates from `/tmp/measure/report.md`, not verified here:
- `/learn/sade-sati/`: position 6.6 to 11.9, 2,200 impressions.
- `/learn/gochar-2026-planetary-transits/`: 5,851 impressions, CTR 0.44% at position 4.0.
- `/learn/7th-lord-placement-marriage-guide/`: band opportunity 186.

## Stale list (propose closing; nothing was closed)

| # | Evidence |
|---|---|
| #953, #1437, #1448, #1534 | The workflow edits they wait on are in main. `grep` of `.github/workflows/agent-measure.yml` finds `--page-daily` (line 194), `--by query-page` (192), `--page-locations` (196), `--journeys` (198). All four exports exist under `measurements/`. They landed in 0036679f (#1756). The analyst's 12-10 note confirms `gsc-page-daily.json` was present. |
| #1432 | Parent of #1437. Its own comment says it closes when #1437 does. |
| #1076 | PM (11-20) and steward (12-03) both propose closing. The 56-day series and onset date are posted. Finding: no on-site decline. |
| #1107, #1219 | Chief says delivered but open. Not re-verified. |
| #1133 | Delivered per chief and lessons.md. Slices 1-6 merged. Close it and leave the QA follow-ups separate. |
| #807 | Last 8 `agent-work` runs succeeded. |
| #936 | `agent-prioritise` runs 12-11 08:19Z and 18:35Z succeeded. |
| #847, #697 | Chief 12-14: build lane waste 2.4% vs 6.2%. #697 idle is now spent against the quota cap. Not re-measured. |
| #949 | Said "quota 85%". Now 0.70, resets 12-18. The condition is gone. |
| #1347 | "PR ready but unmerged 6h". #1830 merged. Only #1874 is open. |
| #1363 | The PR it names (#1357) is MERGED. |
| #1517 | `qa-on-green.yml:76` now has a `green/idle/red` suffix in the group (339c7dca, #1515). Fix verified by reading only. |
| #1288 | `--paginate` is present in `pr_fix_after_qa.py:84,87` and `red_gates.py:110,139,143`. PR #1591 is merged. `agent-merge.yml` lines 663 and 859 not checked. |
| #1469 | Analyst 11-28: "the premise no longer holds". `muhurat_searched` appears in GA4 (9 events). Remaining items are blocked on a harness permission, not data. |

#1255 and #1207 carry `qa-pass` and merged PRs (#1475, #1271). They were not verified done, so they go to close-on-evidence.

**Closures not executed by me.** The sweep's evidence is mostly by reading and `gh`, and the closing comments require command, output and SHA. Closing is left to the next pass or the owner with the evidence above.

## Blocked list

| # | Waits on | Unblocked disclosure fix |
|---|---|---|
| #1834 | Owner registering GA4 custom dimensions `tool`, `event_type`, `mode`. Evidence Block also FAILS (3 problems). Blocks the scores of #1070, #1226, #1411, #1416. | Not determinable. |
| #1636 | A Search Console "request indexing" the loop cannot make. | The #1749 slices already add pages. |
| #1467, #1468 | #1467 needs a `.claude/settings.json` edit, refused by the harness. #1468 is a workflow edit (act #1). | None. |
| #1659, #1687, #931, #1352 | Workflow edits (act #1). | None. |
| #1105 remainder | Owner acts. | See queue 5. |
| #1791 | Diagnosed 12-11: the removed wording is not the cause, so nothing to restore. | Close or keep as an observation. |
| #1029, #1028, #751, #777 | `data/` corpus absent. | Disclosure copy only. |
| #1781 | Chief: not actionable meanwhile. | None. |
| #1304 | gcloud access on the runner. | None. |

## Explicitly not recommended
- A new #1749 build cycle: #1874 is in flight and earlier slices show no impressions yet.
- #1107 and #1133: delivered. lessons.md says to stand down.
- #1861 or #1834 before their Evidence Blocks are repaired.
- Redesign epic #233 and children #242 to #251: older design backlog, unprobed, tied to no weekly goal.
- Feature proposals #114, #115, #128, #129, #131: no evidence of demand, token or cost risk.
- #1781, #1351, #925: ops amber, no loop lever.
- #1256 "code index": step 1 (#1467) is blocked.

## Deltas against the cache
- New since latest.md (11-08): most of #1749 to #1861, plus the #1133 slice follow-ups.
- Verdicts changed: the workflow-wiring set (#953, #1437, #1448, #1534, #1432) went from blocked on owner act to stale. #1517 and #1288 went from live to delivered.
- Carried forward unchecked: every row with an em-dash.
- BACKLOG.md's 36-issue header and 08-25 verdicts were not used.

## Open-issue index (148 open)

`checked@` = aacb2026. An em-dash means not individually re-verified this pass.

| # | Title (short) | State | checked@ |
|---|---|---|---|
| 1861 | login events absent | queue 2 | aacb2026 |
| 1843, 1833, 1831, 1794, 1761, 1622, 1555, 1485, 1484, 1491, 1490 | QA follow-ups (ops UI) | queue 4 | — |
| 1834 | GA4 custom dimensions | blocked | aacb2026 |
| 1791 | rahu-ketu page impressions fell | blocked / observation | aacb2026 |
| 1781 | tokens per PR +61% | blocked | — |
| 1749 | festival pages | queue 1 (PR #1874) | aacb2026 |
| 1714 | /muhurat /dasha not indexed | live, remainder not probed | — |
| 1687, 1352, 1659, 931 | agent-merge workflow items | blocked (act #1) | — |
| 1636 | indexing request | blocked (owner act) | aacb2026 |
| 1534, 1448, 1437, 1432, 953 | agent-measure exports | propose close | aacb2026 |
| 1517 | qa-on-green group | propose close | aacb2026 |
| 1469 | muhurat_searched | propose close | aacb2026 |
| 1468, 1467 | token hook/workflow | blocked | aacb2026 |
| 1364, 1237, 1207, 1255, 1807, 1783, 1518, 1505 | qa-pass items, merged PRs exist | close-on-evidence | — |
| 1363, 1347 | red PR / unmerged PR | propose close | aacb2026 |
| 1351 | comment noise | not recommended | — |
| 1219 | delivered-but-open | propose close | — |
| 1304 | Cloud Run max-instances | blocked | aacb2026 |
| 1288 | pagination | propose close | aacb2026 |
| 1269 | mobile autofocus | needs-evidence | — |
| 1256, 1254 | token index / step loading | not recommended | — |
| 1246 | weekly-goals tracker | live (tracker) | — |
| 1190, 1189, 1184 | always-on loop designs | not recommended | — |
| 1133 | ops control plane | propose close | — |
| 1107 | tool pages link no article | propose close | — |
| 1105 | privacy deletion | split and close (queue 5) | aacb2026 |
| 1076 | /matching drop | propose close | aacb2026 |
| 1029, 1028 | corpus | blocked | — |
| 1030, 914 | corpus | close-on-evidence | — |
| 975, 918, 911, 821 | agent-merge / qa-on-green / token expiry | — | — |
| 949, 936, 847, 807, 697 | [OPS] priority:high | propose close | aacb2026 |
| 925 | Groq peak | not recommended | — |
| 777, 773, 581 | astrology-correctness | close-on-evidence | — |
| 751 | astrology-correctness | blocked | — |
| 741 | retrieval grounding | queue 3 | — |
| 770, 742, 740 | retrieval | not probed | — |
| 733, 700, 698, 664, 657, 648, 641, 634, 633, 577, 568, 567, 502, 462, 459, 456, 453, 447, 444, 423, 413, 403, 391, 390, 386, 385, 365 | infra / agent loop | — | — |
| 402 | ask life areas | queue 3 (blocked by #741) | aacb2026 |
| 351, 341, 340, 335, 327, 317, 291, 282 | infra / chore | — | — |
| 267 | [SEO] organic 6-20 band | live, owned by seo-growth | — |
| 264, 263, 251 to 242, 233, 203, 198 | redesign / design | not recommended | — |
| 212, 211, 201, 194, 185, 178, 175, 159, 151, 150 | misc older | — | — |
| 140, 131, 129, 128, 115, 114 | feature ideas | not recommended | — |
| 124 | [SEO] Hindi /hi/ URLs | live, priority:high, partial verified 10-31 | — |

## What could not be determined
- Whether #1874 merges and deploys cleanly.
- The ten target queries (the query export sees 15% of impressions).
- Whether #741 is buildable.
- Which of the 40-odd em-dash issues are stale.
