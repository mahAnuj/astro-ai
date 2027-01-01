# Builds run at medium effort for two weeks; whoever checks them stays at high

- **Date:** 2027-01-01
- **PR / issue:** this PR

## Why, measured

The owner, 2027-01-01, on trying medium effort for the builds: *"let's switch now"*.

The weekly Claude allowance ran out on 2026-12-30 and builds were refused until 2027-01-01 06:00 UTC
(`measurements/claude_usage.json`). In 26 build transcripts from Dec 26 to Jan 1, what the agents write (thinking,
code, commands, notes) was about 30% of a build's list cost. Reading source code was about 10%, so a code-map tool
was looked at the same day and not added. Anthropic's effort guide says to start Sonnet 5.5 at medium for
well-specified coding work and use high for harder work. **Nobody has measured it on this repo; that is the trial.**

**What changes:** `agent-work.yml` passes `--effort medium` for a build and for a fix (`fix_pr=`).

**What does not:** a dispatched QA round (`pr=`) is the same step, and stays at `high`. A subagent takes its
session's effort unless its own file sets one, so `qa`, `astro-auditor` and `numerologist` now set `effort: high`.
Every other workflow stays at `high`.

## Baseline, 2026-12-18 06:00 to 2027-01-01 06:00 UTC

From `measurements/loop.json` and the QA verdict comments. Builds are the `ranked` and `issue` rows with a cost.

| | two weeks | first week | second week |
|---|---|---|---|
| builds | 211 | 119 | 92 |
| median list cost of a build | $1.92 | $2.12 | $1.79 |
| of a `ranked` build | $2.45 | $2.96 | $2.04 |
| of an `issue` build | $0.86 | $1.03 | $0.51 |
| PRs whose first QA verdict was PASS | 132 of 141 (94%) | 66 of 73 (90%) | 66 of 68 (97%) |
| PRs merged | 140 | 73 | 67 |

Cost was already falling before the switch, so compare with the second week too.

## How it ends

Two weeks after the merge. Keep medium only if the median cost is lower and first-time PASS is not clearly below
90%, the worse of the two weeks. To go back sooner, change `'medium'` to `'high'` in the `--effort` line.
