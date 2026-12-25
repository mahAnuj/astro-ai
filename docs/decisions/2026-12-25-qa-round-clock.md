# A QA round has a 40-minute clock, enforced by the hook

- **Date:** 2026-12-25
- **PR / issue:** #2222; extends `2026-12-24-build-clock.md` (#821), which left QA rounds clockless

## Why, measured

The GitHub App token a round gets expires an hour after its agent starts. Until 2026-12-24, 0 of
41 QA and fix runs ran past 60 minutes, so they needed no clock. On 2026-12-25, agent-work run
`51814695193` ("QA round: PR #2200", 16:29Z to 17:56Z, 87 minutes) did: its `qa` agent ran
`prove_rows.py` over the 14 mutation files the PR touches for about 85 minutes, the token was dead
before the post, `qa_verdict.sh` and `gh` answered HTTP 401, the run ended `success` and the
`relay` job was skipped because `QA_VERDICT_LOG` was empty. PR #2200 stayed open, green and
unmergeable, since only an independent round's PASS merges and liveness asks once per commit.

**The decision:** a round is told apart by `QA_VERDICT_LOG`, which `agent-work.yml` exports for
`--qa-pr` only. `scripts/build_clock.py` starts its clock at the first hook call (a marker file,
created exclusively, beside the log). A Bash call is capped at ten minutes, so refusing every new
slow call from minute 40 bounds a round near minute 50. From minute 40 the hook refuses a `qa`
dispatch, a sweep, the whole suite, a wait and `prove_rows.py`; `qa_verdict.sh`, `gh`, `git` and a
narrow pytest still run. Before minute 40 nothing is refused. The round marks what did not finish
NOT RUN; the CI `mutants (0..7)` shards cover it. Any marker trouble fails open.

A command whose first word is `qa_verdict.sh`, `gh` or `git` (after an optional `cd <dir> &&`) is
never refused for being slow: QA's first round found the hook refusing a verdict whose NOT RUN note
named `uv run pytest`. Quotes are not stripped, so `bash -c '...prove_rows...'` is still refused.

**Rejected:**
- *Post the verdict first, run optional checks after.* A PASS can merge within about 30 minutes, so
  a MISSED row found afterwards would arrive after the merge.
- *A clock set in the workflow.* The App token cannot push `.github/workflows/` changes.
- *A liveness second round.* It needs a queue key that tells a retry from a duplicate, plus a
  marker, and #2152's retry already exists. It also costs another round for what a clock prevents.

**Not solved:** PR #2200 itself needs a new round once this lands. A round whose single required
check is longer than 40 minutes is told to post NOT RUN, not to wait.

**Measure:** QA rounds over 60 minutes (1 of 42 in the window above), and rounds ending green with
an empty verdict log, over the 14 days after this lands.

## Tokens

0 on the site. A round that stops optional work early spends fewer loop tokens.
