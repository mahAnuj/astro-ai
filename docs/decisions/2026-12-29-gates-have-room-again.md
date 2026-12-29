# The two gate jobs near their time limit get room

- **Date:** 2026-12-29
- **PR / issue:** this PR; updates `2026-12-24-eight-mutant-shards.md`

## Why, measured

- `build-gates` (`verify-build.yml`) took 8.5 to 13.7 minutes on the 20 full runs that finished that day, against a limit of 15, and was
  cancelled at 15 on #2362. The behaviour suite is 491 to 771 of those seconds: 12,838 tests in one process. `suite`
  in `pr-gates.yml` runs the same tests with a limit of 30.
- The slowest `mutants` shard of the last 11 full sweeps took 33 to 41 minutes against a limit of 45. The file's own rule
  is to add shards near 35. A PR that touches the harness runs the full sweep too (#2363).

**The decision:** `build-gates` gets 30 minutes, as `suite` has, and the sweep runs in twelve shards. No check is dropped
or shortened: every test still runs in both jobs and every mutation row still runs once.

**Rejected:**
- *Dropping the suite from `build-gates`, which repeats `suite`.* It also refuses skipped tests and counts what ran.
- *Running the suite on several cores.* It needs a new package or a home-made splitter, and tests that share state would
  need checking first. Worth it if the suite nears 25 minutes.
- *A longer limit for `mutants`.* It would make every merge wait longer.

**Cost:** four more short jobs per code PR. The repo is public, so its minutes are free; GitHub runs 20 jobs at once, so two
code PRs at the same time wait a little for each other.

## Tokens

0.
