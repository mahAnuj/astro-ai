# Finished issues close daily, on evidence that code re-checks

- **Date:** 2026-12-24
- **PR / issue:** this PR; extends the two-stage close in CLAUDE.md ("Close the issue when it ships")

## Why, measured

The owner, 2026-12-24: *"astro ai issues have reached 160, very big backlog. why are they not
getting solved"*, then *"don't wait for me, keep merging the PRs yourself to speedup things"*.

Of the 160, about 25 needed nothing but a close:
- **About 15 finished issues.** `close-on-evidence` works (103 of 104 `issue/` branches merged since
  11-28 closed theirs) but reads only a claim. A `partial/` slice, a `refs #<n>` PR and a fix that
  landed inside another issue's PR close nothing.
- **10 `[OPS]` alarms whose condition had cleared.** Nothing closed one, ever: `file_ops_findings.py`
  left it to "the mechanisms CLAUDE.md names", and none of those reads alarms.

The weekly `/prioritise` run could have closed both kinds. On 12-14 and 12-20 it listed them and
closed none: `prioritise.md` said "the human closes them", which overrode the workflow prompt's grant.
#2049 corrected that on 12-21. The next weekly run is 12-27, and closing stays the last step of a
45-minute ranking run.

**The decision:**
- `scripts/finished_issues.py`, daily at 01:23 UTC in `agent-prioritise.yml`: code lists up to 15
  candidates, `project-manager` checks each against `main` and writes a verdict, and a `run:` step
  re-reads the facts with the committed script and closes.
- A close needs a merged PR linked to the issue, whose merge commit the live commit contains, no
  reopen since, and the command, output and SHA of the check. The agent cannot close, comment or label.
- A kept issue gets one comment saying what remains, and is not looked at again until another PR
  merges for it, the loop proposes closing it again, or 30 days pass.
- An `[OPS]` alarm closes after 7 quiet days, with the dates. A week, because the weekly Claude quota
  and the weekly loops each go quiet for days inside one cycle. A run with an unreadable source closes
  nothing. A reopened alarm is left alone.

**Rejected:**
- *Close on the merge of the last slice.* Nothing marks a slice as the last one; that is why #2048's
  own body has to say which PR closes it.
- *Let the agent close.* The grant in the weekly run allows it, but a daily unattended close should not
  rest on one agent's word.
- *A bulk close by hand.* It clears today's list and leaves the cause.

- *A separate job for the close.* Cleaner, but a new job's grants are refused by
  `verify_workflow_permissions.py`, and this job already holds `issues: write`. The agent and the
  close share a runner; the weekly run already lets that agent close by itself, so this is narrower.

## Residual (QA of PR #2144, #2145)

- **The close is a prompt-level fence plus the code re-check, not a hard boundary.** The
  `--disallowedTools` list on the "Check each one against main" step denies `gh issue close`,
  `gh issue edit`, `gh issue comment` and the rest, but not `gh api` or `curl`, and the job holds
  `issues: write`, so `gh api -X PATCH repos/<repo>/issues/<n>` is an open door. Adding
  `Bash(gh api:*)` to that list is a follow-up: it is a workflow edit, and it could deny the
  script's own `gh api` use.
- **`mentions()` accepts a bare `#<n>`**, so a PR saying "see #<n>" can satisfy the link check.
  This is deliberate, because the loop's own PRs link with `refs #<n>`; it is necessary, not
  sufficient. `refuse()` still wants a merged PR, a merge commit the live commit contains, the
  command, output and SHA in the verdict, and a candidate per `why_not`. The agent's verdict is the
  judge of whether that PR finished the issue.

## Not covered

Duplicates, overtaken issues and ideas nobody wants stay with the weekly sweep: no merged PR stands
behind them. Tokens: 0 on the site; one agent run a day, none when the list is empty.
