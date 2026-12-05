# The next publish reaps the measurement PRs that auto-merge stranded

- **Date:** 2026-12-05
- **PR / issue:** #1719

## Why, measured

`scripts/publish_measurements.sh` queues `gh pr merge --auto` and exits. On 2026-12-05 #1713
(open since 01:51Z) and #1715 (03:29Z) kept their queued auto-merge and never fired, while #1720
merged past them at 13:03Z: `measurements/` on `main` was frozen for about 13.6 hours. Once #1720
had rewritten the same files both PRs read `mergeable_state: dirty`, and a queued auto-merge on a
conflicted PR can never fire, so without a reaper they stay open forever. The cause of the
original stall was never established (the stale-base, Copilot-rule and lost-trigger candidates
were not verified, and the App token cannot read the ruleset), so this is a mitigation for the
class, not a fix for a proven cause.

**What changed.** `reap_stale_measurement_prs` runs at the start of every publish, before the
`nothing to publish` exit, because the stall happened exactly when publishes stopped producing
PRs. It considers open PRs whose head is `measurements/*` in this repository (not a fork),
authored by `shubhagya-publisher[bot]` (REST spelling; `gh pr list --json author` prints
`app/shubhagya-publisher`), older than 60 minutes, not the run's own branch, at most 5 per run.
A candidate is touched only if its whole diff, `previous_filename` included, is under
`measurements/` with no `..` component; a diff it cannot read, or an empty one, is left alone.
`clean` with every check `success` (the same read `auto_merge()` makes, now one shared
`gates_green`) is squash-merged pinned to the head SHA it read; `dirty` is closed with a comment
naming the head SHA and `refs/pull/N/head`. Every other state (blocked, unstable, behind,
unknown, draft) is left alone: only `dirty` closes anything.

**Rejected.**
- Disabling queued auto-merge on the PRs it leaves alone: no evidence it is needed, and it widens
  what the reaper does to a PR it did not prove safe.
- Closing `blocked` PRs: blocked can mean a failing required check or a missing review, neither
  of which a reaper may decide.
- A `.github/workflows/` change (a scheduled reaper): owner act #1, the App token cannot author
  it (#421). Running inside the publish needs none.
- An env knob for the 60-minute threshold: a young PR may still be merging, and a knob invites
  setting it to 0.

**Accepted loss.** A dated archive file that exists only on a PR the reaper closes is not
recreated on `main` (the issue accepts this); the closed PR's content stays recoverable from
`refs/pull/N/head`. A PR opened with the `github.token` fallback is authored `github-actions[bot]`
and is ignored; every caller passes the publisher App's token first
(`steps.app-token.outputs.token || github.token`).

**Failure mode.** Best-effort, like the branch tidy-up: it never calls `fail` or `exit`, and a
reaper that cannot reach GitHub warns and the publish continues (exit 1 means "could not publish").

0 runtime tokens: no LLM call. Tests: `tests/test_publish_measurements_automerge.py`; mutation
rows: `scripts/mutations/2026_12_05_1719_reap_measurement_prs.py`.
