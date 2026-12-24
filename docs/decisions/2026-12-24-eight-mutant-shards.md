# The full mutation sweep runs in eight shards

- **Date:** 2026-12-24
- **PR / issue:** this PR; clears the cause behind #2160 and lets #2165 pass

## Decision

`pr-gates` splits the mutation sweep into eight jobs instead of four. The 45-minute limit per job,
the rows and the `gates` check that waits for every shard are unchanged. The test now ties the
matrix to the `/N` in both commands, so the next change of the number cannot drop rows.

## Why

A full sweep runs on `main` after each merge and on any PR that edits
`scripts/mutate_behaviour_suite.py`. The table has grown to 9,250 rows. Measured on Dec 24, a
full shard took 34 to 45 minutes, and five of the six sweeps of `main` that ran to the end lost a shard to
the limit. `gates` then fails, so `main` reads red and #2165, whose other checks all pass,
cannot merge.

Raising the limit was the alternative. It would keep the wait and bring the same failure back
within weeks, because each PR adds rows.

## Cost

Runner minutes are free on a public repo. Four more installs of about two minutes each run per
code PR, side by side.

## Measurement

Full shards on `main` finish in under 30 minutes, and #2160 closes on the next push whose gates pass.
