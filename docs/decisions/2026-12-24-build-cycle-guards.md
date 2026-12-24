# A build cycle cannot route around a hold, and says when it stopped early

- **Date:** 2026-12-24
- **PR / issue:** this PR; closes #633, #698, #413

## Why, measured

The owner asked for the workflow fixes the loop cannot push (2026-12-24: *"Do the workflow fixes"*).

- **#633.** `chief` and the steward are denied `gh pr merge`, `review`, `edit` and `close`. The build
  cycle, the one agent that writes the code, was not. It could merge a held PR or strip the label.
- **#698.** The commands use `"$GH_REPO"` and the agent step never set it, so cycles asked
  `gh repo view`, which the deny list refuses. Three runs died on that first call in 24 hours.
- **#413.** A cycle that stops after the engineer exits 0. Its PR has no verdict and nothing says so.

**The decision:**
- The four `gh pr` write verbs join the cycle's deny list. Labels still go on through
  `scripts/qa_verdict.sh`, and `agent-merge` still decides what lands.
- `gh issue close` stays allowed: step 0 closes an issue five live probes could not reproduce (owner's
  grant, 2026-10-08). `gh pr ready` stays allowed too.
- `GH_REPO` is set on the agent step, the value its sibling steps already carry.
- A writer cycle that leaves an open PR with no verdict prints a warning and a summary heading.

**Rejected:**
- *Fail that run, as #413 proposed.* `chain_cycle.py` starts the next cycle only after a success, so a
  red run would stop the lane over a PR that already has its way on: since 2026-11-01 `qa-on-green`
  gives any green head without a verdict a round.
- *Narrow the `gh repo` denial.* With `GH_REPO` set nothing needs it.

**The limit:** a deny list matches command names. `gh api` on the merge endpoint is not on it, and the
job's token could reach it. Branch protection still requires both gates.

## Tokens

0 on the site.
