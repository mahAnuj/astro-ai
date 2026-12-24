# A started issue gets one slice a day once growth is met

- **Date:** 2026-12-24
- **PR / issue:** this PR; refines `2026-11-19-growth-goals-and-split.md` and the 2026-11-06 "started work ranks first" rule (it replaces neither)

## Why, measured

The owner, 2026-12-24: *"astro ai issues have reached 160, very big backlog. why are they not
getting solved"*, then *"don't wait for me, keep merging the PRs yourself to speedup things"*.

From `measurements/loop.json` and the issues API, 2026-12-21 to 12-24:
- #2048 (19 festival pages for 2027, shipped as `partial/2048-` slices) took **22 of 41** build
  runs (kinds `ranked` and `issue`), 1,418 of 2,321 minutes, and 24% of the list cost since the
  weekly reset. Four of its runs hit the 120-minute limit. Each slice costs a build run and a QA run.
- The week stood at **81% growth** against the 60% target, and `must_pick_growth` was false for the
  12-23 pick. It was still ranked first because it had merged slices and no open PR.
- From 12-22 to 12-24, 32 issues opened and 8 closed. A `partial/` slice closes no issue by design.
- The pages left are for 2027-09 to 2027-12.

"Started work ranks first" was written for the opposite failure: slices merged and nobody came
back. It has no limit, so one long list can hold the only build lane for days.

**The decision:**
- `growth_split.py` prints `slices_merged_today`, `growth_met` and `held_until_tomorrow`. An issue
  that merged a `partial/<n>-` slice since midnight IST is held once growth is met: today's share
  leaves room for an other pick, or the week is at 60% on at least 5 counted cycles.
- `project-manager` starts no new slice of a held issue. Its open PR is still finished, because a
  half-done PR is the waste the 2026-11-06 rule exists to stop.
- An EXEMPT issue (production broken) is never held.
- Below the target nothing is held, so the growth floor still decides.

**Rejected:**
- *Drop "started work ranks first".* That brings back 38 open-ended slices (2026-11-06).
- *A fixed cap on slices per issue.* It would strand a list one page short.
- *Count from `loop.json`.* It lags by up to an hour, and the next pick comes minutes after a merge.

## Tokens

0 on the site. One extra REST read per ranking.
