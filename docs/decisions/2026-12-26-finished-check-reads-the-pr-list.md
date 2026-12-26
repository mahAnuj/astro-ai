# The daily cleanup reads PRs from the PR list, not from the issues list

- **Date:** 2026-12-26
- **PR / issue:** this PR; fixes the daily close from #2144

## Decision

`scripts/finished_issues.py` reads pull requests from `/pulls?state=all` and takes the merge commit
from that same record. A run that can read no pull request at all fails, instead of judging.

## Why

The first daily close that ran to its end (run 51915210762) judged three issues finished (#211,
#327, #1490) and closed none: "PR #516 is not merged", and the same for #1724 and #1552. All three
had merged weeks earlier. The job's token has no `pull-requests` scope, and GitHub then leaves every
PR out of `/issues?state=all` without an error. So the script knew of no merge and no open PR, and
the run ended green.

`/pulls` needs no scope on a public repository, so no permission changes. A close still needs every
fact it needed before: a merge time on the PR, a link to the issue made before the run started, a
merge commit that production's commit contains, and no reopening since.

## Watch for

A private copy of this repository: there `/pulls` needs `pull-requests: read`, and the run will fail
rather than close nothing quietly.

## Measurement

The next `Close finished issues` run closes #211, #327 and #1490, or says for each which fact is
missing. No line of its log says "is not merged" about a PR that is.
