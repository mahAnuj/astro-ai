# The collector writes the Cycle Detail evidence per PR, 40 PRs per collection, and a cycle with no PR reads "not applicable"

- **Date:** 2026-12-02
- **PR / issue:** #1133, slice 3b (`Refs #1133`, not `closes`; the acceptance criteria that need real data close only once `agent-measure` has run enough times to backfill). Folds in #1652 (`Closes #1652`). Follows `2026-12-01-ops-cycle-detail.md` (3a), which built the page that reads these fields.

## Why, measured

3a's page shows 13 fields about the PR a cycle ended with, and every real row read "missing:
not collected for this cycle", because the collector wrote none of them. Measured on the
committed file before this change: 805 rows, 515 with a PR, 362 distinct PRs (350 merged), 290
rows with no PR; `loop.json` 506,333 B.

**Where each field comes from. Nothing is inferred; a value is written only when read AND
well-formed.**

| key | source | requests |
|---|---|---|
| `pr_head_sha`, `merge_sha`, `merged_at`, `merged_by` | `pulls/{n}` | 0 extra (the collector already reads it, memoised) |
| `qa_verdict_sha/_id/_at/_by` | `issues/{n}/comments`: the LAST comment by `claude[bot]` or the repo owner whose first line is ``QA: PASS — verified at `<sha>` `` with `<sha>` equal to the PR head | 1 (paginated) |
| `merge_via` | a `github-actions[bot]` comment starting `Merged automatically:`, on a merged PR; otherwise null | same request |
| `chief_cleared` | a `claude[bot]` or owner comment containing `chief-cleared at <head sha>` (True), else False once the comments were read | same request |
| `verify_run/_conclusion/_at` | `actions/workflows/verify-production.yml/runs?head_sha=<merge sha>`, runs whose `head_sha` is the merge commit and whose event is `push` or `workflow_dispatch`; a completed green run if any, else the newest completed; `_at` is the run's `updated_at` | 1, merged PRs only |

Shapes were probed read-only against PR #1650 and #1590 on 2026-12-02 and are saved as
fixtures (`tests/fixtures/loop_measurements/pulls_1650.json`, `issues_1650_comments.json`,
`issues_1590_comments.json`, `verify_runs_3017cfb5.json`). On #1650: head `e45cba86`, merge
`3017cfb5`, merged by `github-actions[bot]`, the QA PASS is comment 7336634559, the "Merged
automatically" comment by `github-actions[bot]`, verify run 46822058320 (`workflow_dispatch`,
completed `success` six minutes after the merge). **agent-merge merges with `GITHUB_TOKEN`,
which starts no push-triggered run, and dispatches verify-production itself**, so counting
only `push` runs would leave every agent merge without a verification
(`report_loop_outcomes.eligible_prs` has the same rule).

**Three readings, never merged into one.** `value` (read, well-formed), `null` (read, nothing
found: the page says "none on record") and ABSENT (could not be read, or not settled yet: the
row is retried next collection and the page says "not collected"). A read failure is never
written as null. A malformed field is omitted, not nulled and not repaired.

**The author filter.** `github-actions[bot]` is never QA or chief evidence. Verified on PR
#1590: that bot's own hold comment (7247766612) contains `chief-cleared at <full head sha>`
verbatim, while chief's ruling is 7247934942 by `claude[bot]`. A test builds both and asserts
the hold comment alone clears nothing. (agent-merge's own check, `contains("chief-cleared at
$PR_SHA")` with no author filter, can be satisfied by that hold comment; the label is still
required, so it is a weakened check, not an open door. It is a `.github/workflows/` edit and
owner-only to author, so it is filed, not fixed here.)

**`qa_verdict_*` is the PASS that bound the merge**, not the history of verdicts. A FAIL is
not recorded. **`verify_*` is the run on THIS merge commit.** `close-on-evidence` counts a
later live commit's verification; this page does not, because crediting it to a cycle is the
inference 3a forbids.

**One table of "well-formed".** `EVIDENCE_CHECKS` is used by the producer to decide emit or
omit, and by `validate_loop` to check the file, so the producer cannot write a value the
validator rejects. `validate_loop` strips the 13 keys before its field-set comparison (the
`USAGE_FIELDS` pattern), then checks: each key's well-formedness, evidence only on a row
that names a PR, the four `qa_verdict_*` all null or all set (and the three `verify_*`),
`merge_sha` set exactly when `merged_at` is, `verify_*` set only with a merge commit, and
`qa_verdict_sha == pr_head_sha`. A test fills a row with all 13 fields and asserts it
validates: without the strip every such row fails "extra fields", the collector exits 1, the old
file stands, and `loop.json` stops updating.

**Pending and terminal states.** An open PR writes nothing (its `merge_commit_sha` is a test
merge). A closed, unmerged PR is nulls at once with no verify request. A merged PR with a
verify run still going stays ABSENT; one with no run is ABSENT for `VERIFY_GRACE` = 24 h after
the merge (the run is dispatched in seconds and takes about 6 minutes) and null after.

**Budget.** `GITHUB_TOKEN` allows 1,000 requests an hour per repository. 362 PRs x up to 3
requests is ~1,090, so a backfill in one run is out. `EVIDENCE_BUDGET = 40` PRs a collection,
unread first, then newest first, is at most 120 extra requests. Measured twice on the committed file with the
runner's GitHub App token, not the job's `GITHUB_TOKEN` (`gh api`, `GhSource._run` counted): run 1, 119 requests in 64 s
(40 `pulls`, 39 `comments`, 39 `runs`, 1 run listing), 65 rows across 39 PRs gained evidence,
323 PRs outstanding; run 2, 119 requests in 63 s, 126 rows with evidence, 284 outstanding.
Run 2 changed no row that run 1 had filled, and no field outside the 13 keys. The backfill
completes in about ten collections. Steady state is at most 3 requests per newly settled PR.
0 LLM tokens, no paid service, no new storage.

**Read order, amended by #1662.** Newest-first alone starves the backfill: a PR merged inside
`VERIFY_GRACE` with no verify run yet keeps its rows incomplete, so it stays "wanted" and
sorts to the front every collection, and 40 of them re-read forever while older PRs wait
(measured by `test_unsettled_prs_do_not_starve_the_backfill`: three collections leave 60,
60, 60 rows untouched under the old order and 60, 20, 0 under the new). The sort key is now
`(not touched, newest, pr)`: PRs with no evidence key on any row first, PRs read at least
once after, each tier newest first. No new persisted field. **Residual:** a PR whose
`pulls/{n}` read fails every time (a deleted PR, a persistent 404) is never touched, so it
stays in the unread tier at one request per collection; 40 or more of those would starve the
backfill again. An open PR is in the unread tier too (`evidence_pr` returns None and nothing
is written), so it used to sort first on every collection; it now sorts behind every closed
PR (#1666, `order.sort(key=is_open)`), and is demoted rather than excluded, so a stale
"pr open" row is still read once nothing else waits. The deferred count includes open PRs
by design. `evidence_deferred` in the collection stats is the visible signal. A
non-JSON body from GitHub is now a failed read like any other (`read_evidence` catches
`ValueError` beside `ApiError`) instead of aborting the collection, and `validate_loop`
refuses `merged_by`/`merge_via` beside an explicit null `merge_sha`/`merged_at` (absent
groups stay legal).

**Size.** With the 13 fields at realistic lengths on all 515 PR rows, `loop.json` goes from
506,333 B to 804,518 B (+298,185 B, +59%; re-measured by filling the 515 PR rows of the committed file and re-dumping with `indent=2`): the worst case, reached only when every PR row is
filled. It costs a cold `_fetch("loop.json")` (300 s cache) some parse time. The tabs are
insulated by `EVIDENCE_KEYS` in `_loop_view`: `tests/test_collect_loop_evidence.py` renders
all seven `/admin/ops?tab=` pages with the committed file and with every PR row filled and
asserts they match to within 64 B (measured: identical on every tab; overview 246,284 B,
agents 94,186, workflows 98,972, runs 567,402, backlog 170,086, analytics 130,211,
monitoring 90,895). If the cold parse ever matters, the cure is a separate
`measurements/cycle-evidence.json`.

**#1652, a cycle with no PR.** Its 13 rows read "missing: not collected for this cycle",
which says the collector still owes it a reading. Evidence belongs to a PR, so a fifth kind,
`na`, reads "not applicable: this cycle has no PR" (state `info`) for every field including
`verify_*`, and a value found on such a row is not shown. A PR cycle whose PR is open or whose
evidence is not collected yet stays ABSENT. 3a's decision file says "four kinds"; 3b added
the fifth and that file is left as it was. The run-id digit rule (`parse_run_id`, the links
and the `cyc()` regex in `admin_ops.html`) is now `ops_activity.RUN_ID_DIGITS = 18`, so
`_run_url` no longer links a 19-digit run id the route answers 404 for; a 19-digit run
falls back to its GitHub Actions link. A test ties the template's `{0,17}` to the constant.

## Rollback

Reverting this PR alone stalls the collector: the old `validate_loop` rejects any row that
carries the evidence keys ("fields differ ... extra"), exits 1 and leaves the old file in
place forever. **A revert must also strip the 13 keys from `measurements/loop.json` in the
same revert.** The pages are unaffected either way (`EVIDENCE_KEYS` is stripped by
`_loop_view`, and an absent key reads "not collected").

## Not done, deliberately

- A FAIL verdict record, and a later commit's verification, as evidence.
- A per-PR cache blob, a config knob for the budget, a carry-over of evidence across the refresh
  path (`reopen` builds a fresh row, so a PR that re-opens is re-read, which is correct).
- Inferring `merge_via` from `merged_by == github-actions[bot]` (any `github.token` workflow
  looks the same), using `chief-cleared` label events (another request per PR, and the stale
  label shape agent-merge distrusts), a `validate_loop` that drops bad evidence instead of
  refusing it (a second sanitising layer), and writing null when a read fails.
- Slice 4 (deployed, from verify-production), and any `.github/workflows/` edit: the `commit`
  job already holds `issues: read` (or `pull-requests`) and `actions`, which cover every
  endpoint read here.
- Not verified: whether `issues/{n}/comments` is covered by `pull-requests: read` alone for
  `GITHUB_TOKEN`. The job holds both; the first collection's `evidence_deferred` is the signal,
  and it degrades to "not collected", never to a wrong value.
