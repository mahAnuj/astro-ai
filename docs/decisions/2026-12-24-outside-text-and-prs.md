# Agent runs start only at the loop's own PRs, and read trusted accounts' comments

- **Date:** 2026-12-24
- **PR / issue:** this PR; puts in code what `steward.md` and `agent-cycle.md` Step 0c already say (it replaces neither)

## Why

The owner, 2026-12-24: *"Do the workflow fixes"*. The repo is public. `agent-merge` and
`qa-on-green` already check in code who opened a PR; the dispatch path relied on the prompts of the
agents it starts. Comments had no filter at all: a build reads an issue's whole thread.

**The decision:**
- `scripts/outside_guard.py pr <n>` answers from the PR's own API record: its branch is in this
  repository and its author is in `AGENT_AUTHORS`. `dispatch_cycle.sh` asks it for every `pr=` and
  `fix_pr=` ruling, in queue and drain mode, and `agent-work.yml` asks again before its agent step.
  Outside and unreadable are both refused.
- `detect_stalls.py` leaves such a PR out and says so, so the steward is never handed one.
- `outside_guard.py comments <n>` prints a thread's trusted comments and counts the rest. Trusted
  is `resolve_provenance.py`'s test: this repo's own Apps, or a person with write access.
- A `PreToolUse` hook in `.claude/settings.json` sends an agent to that command when somebody else
  has written on the thread it is about to read. It acts in Actions only, and it knows the common
  forms of such a command, not every one.

An outside contributor's PR still gets the full gates, and a maintainer reviews and merges it, as before.

**Measured 2026-12-24:** no PR, issue or comment here was written by anyone but the owner and the
loop's own Apps (last 7,227 comments), so nothing the loop does today changes.

**Rejected:**
- *Refuse every raw read of a thread.* Agents read threads in a dozen shapes, and each refusal
  costs a turn for nothing while every author is trusted.
- *Hide or delete outside comments.* People may comment; agents just don't take them as input.

## Tokens

0 on the site and no model call. One or two REST reads the first time a run reads a thread.

**Amended 2026-12-25 (#2170):** a heredoc body is hidden from the hook only when it is fed to a known printer (`cat`, `tee`, `--body-file -`, `-F -`) with no runner on the line and nothing piped on after it; the default is now to keep it, so an interpreter the list has never heard of (`node`, `perl`, `jq`) is read, not skipped. Not covered: a command that writes a script with a heredoc and runs it in a separate statement (`cat > s.sh <<EOF ... EOF; bash s.sh`) still hides the body.
