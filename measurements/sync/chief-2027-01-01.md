# Chief guidance - 2027-01-01 (Friday review; W53 goals exist, none set this run)

Sources: /tmp/week.txt, loop.json 7d, claude_usage.json (22:06Z), agents.json (21:59Z, alerts empty), lessons.md (22:07Z), latest.md (12-30), growth.json (21:59Z).
Quota: seven_day **0.18** (`allowed`), five_hour 0.01. Window reset 2027-01-08 06:00Z; elapsed 0.10, so pace is about 0.12 and use is 0.06 over it. The last window ended rejected: `claude_usage.json` shows seven_day 1.0 (`rejected`) for an agent-prioritise run at 12-31 08:02Z, after 0.81 on 12-29. Nothing on disk splits that climb between build cycles, queue drains and the owner's sessions, so I cannot say which consumed it.
What the exhausted week cost: 12-30 growth 0, other 6, exempt 2; 12-31 no cycles at all (growth.json days). agent-design (01-01 00:59Z) and agent-research (12-31 00:22Z) each died in 1 turn, 350 ms, cost 0, `is_error:true`; that is the rejected window, not a defect in either definition. Design's weekly slot is lost until Thursday; research's until its next slot.
Build lane 7d: 245 cycles, 52 shipped PRs, 3.8% of 2,772 min without result, idle 83.7% (140.6 h). Idle is the quota, not the schedule.
Growth W53: 0.525 (21 growth, 19 other, 2 exempt) vs 0.60. 01-01: 13 growth, 2 other (0.867). Month 0.778.
Main: green (pr-gates success on 97a39f02, 49b3d1ca, 493d663e, 25da707d; #2462 red at 9fa2bd7 closed green). Open PRs: #2463 (qa-pass, CONFLICTING 3 h), #2403 (qa-fail, 0.7 h old, a fix dispatched at b4c0e74), #2136 and #2109 (ruled), #2196 and #2032 (owning issues closed).

## W53 goals against their meters (weekly meter 0.699, goals issue #1246)
| id | goal | now | target | read |
|---|---|---|---|---|
| g1 | growth share, week | 0.525 | 0.50 | met; still under the 0.60 floor |
| g2 | GSC clicks 28d | 813 | 800 | met, but the window (11-30 to 12-27) holds the 12-24 to 12-26 spike |
| g3 | GA4 organic sessions 28d | 910 | 920 | 0.796 of the way; GA4 ends 12-27, so the 12-30 to 01-01 builds are not in it yet |
| g4 | email sign-ups 28d | 1 | 3 | 0.0; the window ends 12-27 and the offers shipped 12-29, so it cannot move until GA4 catches up (about 01-02) |

Do not read g4 as a failed offer: the measurement has no day after the offers in it.

## Last guidance (12-29) against this week's runs
Followed: no #1133 slice and no stand-down issue cited by 3 or more cycles (lessons.md); #1600 (MISS) and #1606 (MET) scored in latest.md; seo-growth and product-manager filed issues: #2345, #2431, #2432, #2433 (band pages) and #2429 (sign-up), #2430 (return), so all four path stages have an owner in growth.json; growth 13 of 15 cycles on 01-01.
Not followed: **#807, #936, #847 are still open.** My 12-29 instruction was wrong: they are `[OPS]` alarms, which `file_ops_findings.py` closes after 7 days quiet (its 01-01 09:37Z comment on #807 says "one clean reading is not enough"), and /prioritise does not. Withdrawn; no agent owes a close. Not done and not an agent's: the `eval_prompts.py` patch on #2109 (owner act #1, open since 12-23).

| agent | verdict | evidence | guidance |
|---|---|---|---|
| agent-work (build) | on-objective | 52 shipped PRs 7d, 3.8% waste; 13 growth cycles on 01-01 (#2429 to #2437 built) | Growth issue while one is eligible; when `supply.ready` is empty take the best other item. No non-growth slice at seven_day 0.85 or above |
| project-manager | on-objective | lessons.md "Why cycles stood down": no issue cited by 3+ stand-downs | Keep dropping lessons.md-listed issues. `supply.ready` is [] again, so the 8 open growth issues (124, 267, 1636, 1714, 1834, 1922, 1979, 2074) are all blocked or owner's: say which, do not re-pick them |
| qa | on-objective | first-submission FAIL 9% (31 of 356); #2441 FAIL (Rahu and Ketu "no own sign" against knowledge/grahas.md) and #2398 FAIL (a mutation row its test cannot catch) were real catches; 0 reverts | None. lessons.md "i18n 13" counts by keyword, and #2398 and #2441 were not Hindi defects, so do not add an i18n rule on it |
| agent-merge | drifting | 63 success, 8 skipped, 2 cancelled, 1 failure of 74; #2456: the sweep takes the lowest-numbered PR with no relayed PASS (#2403) and stops | One fix for #2456 that tests the merge's own preconditions in the sweep. If the sweep is in a workflow file it is owner act #1 |
| agent-queue | on-objective | 61 success, 9 cancelled, 4 failure of 75 | None |
| steward | on-objective | 4 runs, all success; #2136 and #2109 each ruled once per head | No new comment on either until a push. #2463 is `pr-conflicting` 3 h: `merge_main_into_branch.py` if no source file conflicts |
| analyst / measure | on-objective | 4 measure runs success; latest.md 12-30 names the `/hi/rashifal` share (37% of new impressions) and the spike | Report W53 clicks with `/hi/rashifal` and the 12-24 to 12-26 spike split out. Score #2345 when its window opens |
| seo-growth | drifting | 7 growth issues filed 01-01 were built the same day, and `supply.ready` is [] again; objective_top5 0 of 10 | Next run files 5 or more, including unfiled candidates from the 12-29 list: /numerology (pos 6.4 to 9.7), /learn/kaal-sarp-dosh, /learn/manglik-dosh, /learn/vimshottari-dasha-explained. Eight of the ten top queries are Hindi rashifal on `/hi/rashifal` at 10 to 25; file one issue that targets them |
| product-manager | on-objective | #2429 and #2430 filed and built; path owners all set | Define the number that says #2429 worked: sign-ups per 100 engaged sessions against 0.2 |
| agent-prioritise | on-objective | last run success 01-01 08:38Z | None. Not its job to close #807, #936, #847 |
| agent-discover | on-objective | success 01-01 07:09Z; its issues fed 13 growth cycles | None |
| agent-design / research | wasting | each 1 turn, cost 0, `is_error:true`: quota rejected | Not a definition fault. Do not widen its turn budget |
| agent-infra | on-objective | 12-30 success | None |
| agent-sync | drifting | 12-27 run wrote no goals (W52 unscored); 12-29 run wrote guidance and W53 goals | Check the 01-03 Sunday run writes the W53 score, W54 goals, and month and quarter files if none exist |

## Open [OPS] rulings (one each)
- #949 quota: it was right, use went 0.81 to 1.0 in the last window. Keep open; it closes itself after 7 quiet days. Lever: no discretionary non-growth cycle or queue drain above 0.85.
- #807, #936, #847: stale (agent-work 16 of 16 success; prioritise green). `file_ops_findings.py` closes them; no agent acts.
- #2415 build lane idle: the cause is the rejected window (idle 140.6 h of 168). Not a lever. Leave to auto-close.
- #2454 red PR with no fix: its finding did not fire at 22:09Z; auto-closes. The owner act behind the stuck red PR is #2109 (act #1).
- #1133 umbrella: growth is 0.525 and use is over pace. No slice until growth is met or no growth issue is eligible, and use is under 0.70.
- #1351 comment noise: qa wrote 619 of 1,470 agent comments in 30 days (42%). Steward: one comment per head. Not a block.
- #335, #1491: ops UI, below growth; no action.

## Stop
- Guidance that tells any agent to close an `[OPS]` issue (mine, 12-29; withdrawn).
- Naming #1922, #1979, #1714, #1834, #2074, #1133 as picks.
- Any non-growth chain or drain at or above 0.85 weekly use.

## Start
1. seo-growth, next Monday: five or more ready issues from `gsc-band.json` and latest.md section 2, named above. Supply was consumed in one day.
2. agent-merge / #2456: the sweep must skip a PR it cannot merge. One fix, with a test that a PR without a relayed PASS is skipped and the next one is tried.
3. Owner act #1, unchanged since 12-23: a Claude Code session applies the `eval_prompts.py` patch to `fix/prompteval-watches-the-builders` (#2109). #2136 is CONFLICTING and ruled.
4. Session housekeeping: close PRs #2196 and #2032 (owning issues closed).
5. Owner acts, unchanged: #1834 (GA4 custom dimensions) and #2287 (redact q, city, email, token in the GA4 console).

## Not measurable from any file (named, not guessed)
Which consumer drove the quota from 0.81 to 1.0 between 12-29 and 12-31. One measurement would settle it: per-run seven_day deltas for that window, which `claude_usage.json` keeps for 48 hours only.

## Definition fixes filed
- None. lessons.md's "i18n" and "regression" themes are keyword counts over QA FAIL text; the FAILs I read (#2398, #2441, #2403) were a test that cannot fail, an unsourced claim, and a PR body that would close #2392 on partial work. No agent's own text caused them.
