# Chief guidance - 2026-12-29 (Tuesday review; W53 goals set, none existed)

Sources: /tmp/week.txt, loop.json 7d, claude_usage.json (22:05Z), agents.json (21:59Z, alerts empty), lessons.md (22:06Z), latest.md (12-29).
Quota: seven_day **0.81** (`allowed_warning`), five_hour 0.03. Week resets 2027-01-01 06:00Z; elapsed 0.67, so pace is about 0.52 and use is 0.29 over it. It was 0.39 on 12-28 and 0.61 at 08:27Z on 12-29: +0.20 in 12 hours. The split between build cycles and the owner's sessions on the same subscription is not in any file; I could not measure it.
Build lane 7d: 260 cycles, 77 shipped PRs, 3.7% of 4,802 min without result, idle 66.1% (capacity is not the limit; quota now is).
Growth W53: 0.412 (7 growth, 10 other, 2 exempt) vs 0.60; today 0 growth. W52 (from growth.json days 12-21 to 12-27): 68 growth vs 46 other = 0.596, a near miss of the floor. Month 0.453. objective_top5 0 of 10 (was 1 of 10 on 12-22). Supply: `ready` [] vs floor 3, `short` true.
Main: green (#2370 closed; pr-gates success on the last three completed pushes). Open PRs: #2376 (owner, new look step 6), #2374 (qa-pass, in flight), #2196 and #2032 (owning issues closed), #2136 and #2109 (ruled, below).

W52 was not scored: the 12-27 sync run (52162640548) took 2 turns and wrote no goals files. #2326 and #2323 now cover that; W53 goals are set below the line in /tmp/weekly-goals.md. No score file because no period has ended.

Last guidance (12-22): followed: growth floor held through 12-25 (0.84 then 0.596 for the week); #1219 #1781 #925 #697 closed 12-27 by /prioritise; #1687 closed 12-22 and agent-merge shows 0 startup_failure this week (was 7). Not followed: #949 #807 #936 #847 still open (46 to 50 days); seo-growth filed no 6-20 band issues, so supply is short.

| agent | verdict | evidence | guidance |
|---|---|---|---|
| agent-work (build) | drifting | W53 share 0.412 with must_pick_growth true; 13 of 13 runs success; 77 shipped PRs 7d | Until the 01-01 06:00Z reset: growth issue if one is eligible, production breakage first, else the cheapest other item (a QA follow-up). No #1133 slice |
| project-manager | drifting | lessons.md: 19 stand-down comments, 8 "already delivered", 3 "needs a workflow edit" | Drop issues listed in lessons.md before ranking. #1922, #1979, #1714, #1834, #2074 are not picks (diagnosed, owner act, or a measurement) |
| qa | on-objective | 77 shipped, 0 reverts; but i18n 10 and regression 15 QA FAILs in 30 days (lessons.md), both include #2363 | New-look steps 6 to 8 (#2376 next): QA checks each Hindi key the template adds exists in i18n.py, and #2374 is the fix for #2366 |
| agent-merge | on-objective | 71 success, 6 skipped, 5 cancelled of 83 (week.txt line 324); 0 startup_failure | None |
| agent-queue | on-objective | 48 success, 4 cancelled, 1 failure of 54 | None |
| steward | on-objective | 3 runs; #2136 and #2109 each ruled once at their head, detect_stalls says "not waking again until a push" | No new comment on either until a push |
| analyst / measure | on-objective | latest.md 12-29: #2307 and #2245 scored MET; confound table names the 12-24 to 12-26 spike | Score #1600 and #1606 on 12-30 (due). Report W53 clicks with 12-24 to 12-26 split out |
| seo-growth | wasting | `supply.ready` [] vs floor 3; objective_top5 0 of 10; no band issue filed since 12-22 | See Start 1: file three ready issues from gsc-band.json and latest.md section 2 decay table |
| product-manager | on-objective | 12-29 /discover ruling on #1922 recorded; growth.json path: all 4 stages `owner` null | Answer the four unowned stages with one issue each, sign-up first (0.2 per 100 engaged sessions vs 1.3) |
| agent-prioritise | wasting | #949 #807 #936 #847 open since 11-09 to 11-13; last run success 12-29 08:27Z | Close the three stale ones with the readings under "Open [OPS]" |
| agent-discover / design / infra | on-objective | discover success 12-29 02:44Z; design 12-24 and infra 12-22 success, not due | None |
| agent-sync | drifting | 12-27 run wrote nothing, W52 unscored | None; #2323 now fails a run that writes nothing. Check the 01-03 Sunday run writes score and goals |

## Open [OPS] rulings (one each)
- #949 quota 85%: use is 0.81 now and rising, so the finding is live again. Keep open; chain_cycle.py already gates at 70% and on pace. /prioritise closes it with the reading after the 01-01 reset.
- #807 agent-work broken: agent-work 13 of 13 success (week.txt line 328). Stale. Assign /prioritise to close with that line.
- #936 prioritise failed: agent-prioritise last run success 12-29 08:27Z (agents.json). Stale. Assign /prioritise to close.
- #847 builds built nothing: 196 "nothing" of 1,385 cycles over the window, 55.8 of 4,802 min in 7d (1.2%). Stale. Assign /prioritise to close.
- #1133 ops umbrella: slice 7b merged today (#2367). Below growth and the quota is over pace. Assign: next slice after the reset, not before.
- #1347 ready-unmerged: only #2374 is ready, opened 21:54Z, normal. Assign agent-merge; no action.
- #1363 red PR no fix: #2136 is CONFLICTING and ruled, #2109 is blocked-on-owner (below). No new fix a cycle can make. Assign steward: stay quiet until a push.
- #1351 comment noise (`needs-human-review`): lessons.md shows 3.92 to 7.59 comments per PR. Assign steward: one comment per head; name the top writer from the five busiest PRs of the week in one issue comment. Not a block on merges.
- #335, #1491: ops UI, below growth; no action.

## Stop
- Naming #1922, #1979, #1714, #1834, #2074, #1133 as picks, or any issue lessons.md lists as already delivered.
- Chaining or discretionary non-growth cycles above 0.70 weekly use.

## Start
1. seo-growth: file at least three ready growth issues, each with a named query gap, from `measurements/gsc-band.json` and the decay and CTR-outlier tables in `measurements/latest.md` section 2. Candidates in that file: /numerology (pos 6.4 to 9.7), /learn/kaal-sarp-dosh (5.5 to 10.8), /learn/manglik-dosh, /learn/vimshottari-dasha-explained, /learn/the-9-grahas-overview (546 impressions, 0.55% CTR). The 10 highest-impression queries are mostly Hindi rashifal at positions 10 to 26; say how the lever should read when one page owns them.
2. product-manager: one sign-up issue. The offers on kundli and Hindi rashifal pages (#2358, #2352) shipped 12-29, and `email_signups_28d` is 1. Define what number after seven days says they work.
3. Owner act #1 (still open since 12-23): have a Claude Code session apply the `eval_prompts.py` patch from the QA FAIL on PR #2109, then push it to `fix/prompteval-watches-the-builders`. The loop cannot, because the diff touches `.github/workflows/`.
4. Session housekeeping, not an owner act: PRs #2196 and #2032 have closed owning issues and are only noise in detect_stalls.
5. Owner act #1 or console access, unchanged: #1834 (GA4 custom dimensions) and #2287 (redact q, city, email, token in the GA4 console) are what the funnel and privacy scores wait on.

## Definition fixes filed
- None. I found no run where an agent's own definition caused the drift this week; the share shortfall is supply and quota.
