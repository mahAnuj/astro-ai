# A hold the loop applied with no stated reason is a stall the detector reports

- **Date:** 2026-12-26
- **PR / issue:** #456

## Why, measured

`needs-human-review` means "`chief` decides" (CLAUDE.md, 2026-11-01), but a label alone
tells chief and the owner nothing about which hold it is. `agent-merge` writes its reason
before it labels ("Gates are green and QA passed, but this PR changes the trust
boundary...", `agent-merge.yml`), so a hold with no such comment came from some other
path and nobody can rule on it.

**Chosen:** `scripts/detect_stalls.py` reports `hold-without-reason` for a PR whose NEWEST
`labeled needs-human-review` timeline event was applied by `github-actions[bot]` or
`claude[bot]`, at least `--hours` ago, with no comment naming the label from a loop
identity or the repo owner dated at or after ten minutes before that event. It is an
additive finding beside the other arms, not an `elif`, and its detail lists
`boundary_paths`.

- **Newest event, not first:** a hold released and re-applied needs its own reason.
- **Loop-applied only:** a label a person applied is theirs to explain.
- **Could-not-ask is never no-reason:** a failed timeline or comments read prints a note
  and appends nothing (the asymmetry `_newest_verdict` and `boundary_paths` keep).
- **Not obliged:** it is in neither `OBLIGED_PUSH_KINDS` nor `OBLIGED_RULING_KINDS`, so it
  does not wake chief; there is no cause yet for chief to rule on.

**Rejected:** accepting a comment from anyone (any account can type the label's name);
treating a read error as "no reason" (an API blip would flag every held PR).

**Not done here:** the `steward.md` routing row for this kind, the `steward.md` pairing
rule and the `agent-cycle.md` outsider-PASS pairing need `.claude/`, which this build could
not write. #456 stays open for them.
