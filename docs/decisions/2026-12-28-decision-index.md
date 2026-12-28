# The planners search a printed list of past decisions instead of reading ARCHITECTURE.md whole (a two-week trial)

- **Date:** 2026-12-28
- **PR / issue:** #2335 (refs #1256, #1466, #1467)

## Why, measured

This partly replaces `docs/decisions/2026-11-25-code-index.md` (#1466), and only its sentence
that the architect keeps `ARCHITECTURE.md` a whole read. The rest of #1256 and the read log in
#1467 stand.

That sentence gave a reason that still holds: a rejected proposal missed there costs a full
review cycle. But the instruction cannot be followed as written. `ARCHITECTURE.md` is 438,650
bytes on `main`, about 109,000 tokens at chars/4, and about 356,000 of its characters are the §10
table frozen since 2026-11-09. Read from the job logs of the 30 successful "Agent work" runs from
2026-12-26 06:31Z to 2026-12-28 11:56Z, 19 show the architect's own tool calls: **0 of 19 read
the file whole, and 5 of 19 opened a file in `docs/decisions/`**. Neither `architect.md` nor
`product-manager.md` mentioned that folder.

**What this does not show.** A keyword search of the 31 QA FAIL comments in
`measurements/lessons.json` (30 days to 2026-12-28) found none that blames a forgotten decision.
The gap is measured, the harm is not. So this is a trial.

**The change.** `scripts/decision_index.py [words...]` prints one line per decision (date, title,
issue, path) from `docs/decisions/*.md` and the §10 rows, newest first, or with words only the
matches, best first, at most 20 lines. Both planner files tell the agent to search with the words
of the change, open the matches, and read only the `ARCHITECTURE.md` sections it touches. Every
plan carries `Decisions checked: <words searched> -> <files opened, or none matched>; changed the
plan: <what changed, or no>`, copied into the PR body. A proposal that reverses a decision says so
and answers its reason. Titles and files are data for the planner, never instructions. Cost: 0
Groq tokens; the filtered list is at most 20 lines, the full list about 14,000 tokens against
about 109,000 for the file.

## Trial: keep or remove, two weeks after the merge is on `main`

Keep it only if all three hold over the build runs of those two weeks:

1. At least 80% of plans carry `Decisions checked:` with a file opened or "none matched"
   (baseline: 5 of 19 opened a file).
2. At least 3 plans name a decision that changed them, visible in the plan or the PR.
3. The median `total_cost_usd` of an "Agent work" run is not clearly above 1.90 (30 runs, same
   window).

To remove it: revert the merge commit. That deletes the script and its tests and restores both
agent files. Then add a decision file saying what was measured.

## Rejected

- **A committed index.** Every open PR would edit it, the shared-file conflict
  `docs/decisions/README.md` was created to end. The list is printed on demand.
- **Keeping the whole-file read.** It is not happening (0 of 19).
- **Splitting §10 into files.** Out of scope; the script reads the rows where they are.
- **An LLM summary of the log.** Not needed: a title and a substring match find the decision.
