# A merge does not close the issue, and a refused merge says so

- **Date:** 2026-12-24
- **PR / issue:** this PR; closes #975, #931, #391

## Why, measured

The owner asked for the workflow fixes the loop cannot push (2026-12-24: *"Do the workflow fixes"*).

- **#975, issues closed at merge, before production was checked.** Over the last 48 merged `issue/`
  PRs, the 10 whose squash commit carried a closing word closed their issue within seconds of the
  merge, with the commit on the closed event. The other 38 closed about 6 minutes later, on
  production evidence. The PR body said `closes #N` in both groups, so the body is not the cause:
  the repository squashes with `COMMIT_MESSAGES`, and GitHub acts on a closing word in a commit.
- **#931, a merge GitHub refuses.** When `main` has changed a workflow file the PR also edits, the
  token may not write the merged file. #899 sat about 6 hours behind one red run.
- **#391, `$(gh ... || echo "")`** keeps what a failing `gh` had printed.

**The decision:**
- `agent-merge` writes the squash message itself. Closing words become `refs`; the PR body keeps its
  claim, which is the only thing `close-on-evidence` reads.
- A refusal that names the `workflows` permission leaves one comment per head and ends green. The
  sweep then skips that head, because picking it again would stop the walk below every PR above it.
  Any other failed merge is still red.
- The walk trusts a `gh` answer only when `gh` exited 0.

**Rejected:**
- *Tell agents not to write the word in commits.* A sentence, where the message has one writer.
- *Turn off the repository setting that closes linked issues.* It does not cover commit messages,
  and it is the owner's setting.
- *Give the token the `workflows` permission.* That widens what an unattended job may write.

A merge made by a person in the GitHub UI still closes at merge. That is their choice to make.

## Tokens

0. Shell and `gh` only.
