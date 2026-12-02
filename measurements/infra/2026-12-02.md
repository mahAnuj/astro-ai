# infra-reviewer report, 2026-12-02

Focus: free-tier headroom, deploy truth, latency. Every number below was measured this run, except where marked.

## Chief's instruction for this role
The infra row reads "design / discover / infra: on-objective, not due, None". There is no instruction to follow. I changed nothing on the GCP side, so there is no trigger export and no CLAUDE.md edit.

## Deploy truth: the `exact` tier still holds
- `/health` returned `{"ok":true,"revision":"bhagya-00944-f7z","build_sha":"18b97be5…"}`. I fetched it twice, once from the probe and once with curl.
- `build_sha` is non-null. I resolved it through the GitHub API to #1660, "collector: write the 13 Cycle Detail evidence fields…".
- `main` is exactly 1 commit ahead of that SHA: #1663, "sync report 2026-12-02". The compare API lists no file outside `measurements/`. By the `ignoredFiles: measurements/**` rule it should build nothing, so a live SHA one behind `main` is the expected state.
- The last 8 `verify-production` runs (2026-12-01 16:45 to 2026-12-02 14:38) all succeeded.
- The one failure in the recent list is the 2026-11-30 05:01 run, which failed with `DEPLOY_GATE: exact`, `DEPLOY_REV: bhagya-00931-dts`, `SMOKE_STATUS: 0-bad-of-190`. The smoke sweep found 0 bad pages, and the log carries no error text beyond the group headers. I did not establish the cause. I am not filing it, because the following runs are green and the log shows no failure message to act on.
- Not checked: the Cloud Build trigger itself. The service account cannot read triggers (#568), so I verified the tier from `/health` and the verify-production runs, as instructed.

## GitHub Actions
- Red `verify-build` on `main` push, run 46763058332, 2026-12-01 22:45 UTC. Four tests in `tests/test_panchang_dated_snippet.py` failed (4 failed, 8112 passed). They failed because `/panchang/2026-12-02` stopped being a future date when the day rolled over, so the page correctly said "Today's".
- That was a test with a time bomb, not a product defect. `FUTURE` is now fixed at 2030 (the test comment records this). The last 5 `verify-build` runs on `main` are green. No issue needed.
- The other failures in the last 15 are PR-branch runs for `partial/1133-ops-cycle-detail` and the `qa-followups` PR. They are gate failures on unmerged branches, which is the gates doing their job.
- Two scheduled workflows each have one recent failure, and I did not diagnose either:
  - `Loop outcomes`, 2026-12-01 21:46.
  - `Agent prioritise`, 2026-11-29 22:56.
- Not filed: a single failure with no recurrence is not yet actionable.

## Latency (live probe plus my own curls)
| route | status | time |
|---|---|---|
| `/` | 200 | 0.65s (probe) |
| `/kundli` | 200 | 0.64s (probe), 0.60s (mine) |
| `/matching` | 200 | 0.59s (probe) |
| `/numerology` | 200 | 0.58s (probe) |
| `/learn` | 308 | 0.32s (probe) |
| `/learn/` | 200 | 0.89s (mine) |
| `/health` | 200 | 0.35s (mine) |
| `/rashifal/mesha` | 200 | 2.23s (mine) |

- The 2.23s on `/rashifal/mesha` is a single sample. It is probably a cold cache or a GCS read (#232), but I did not isolate the cause.
- All of these are GET page loads. None of them exercises the natal LLM path behind #266, whose 26s success I did not re-measure. The pages being fast says nothing about #266.

## Standing items, no new measurement this run
- **#266 (Groq TPM ceiling vs natal request), #212 (per-request token growth), #232 (concurrent GCS reads), #253 (stale service-worker stylesheet):** I made no token or GCS-call measurements and no concurrency test this run, so I have no current usage figures or breakage multiples to report. Stating any would break "never report a number you did not measure". The issues stay open as filed.
- Next run should measure tokens per natal request against the 8,000 TPM per-model ceiling. It should also time `/rashifal/{rashi}` cold and warm, for #232.

## Issues filed
None. No finding this run needs action.
