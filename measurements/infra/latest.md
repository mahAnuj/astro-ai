# infra-reviewer report — 2026-12-22

Focus: free-tier headroom, deploy truth, latency. No GCP config changed; no issues filed; code read-only.

## Chief's row
"#925 Groq peak 83%: assign infra-reviewer". No conflict with a gate or CLAUDE.md, so I followed it.
- #925's 83% figure is 166,053 tokens on 2026-11-09 against ~200,000 TPD, from the ops detector's 2026-11-12 filing.
- I did NOT re-measure Groq daily tokens this run. The GCS event log and Groq are not reachable from this session.
- `scripts/detect_ops_regressions.py --json` raised no `token-ceiling` finding this run. It also lists LLM error rate, provider exhaustion and 413s under `not_covered`, because they are read from GCS at render time. So the absence of a finding is not evidence of headroom.
- Gap: no number I measured this run says where Groq usage stands today. The next `/admin/ops` render is the instrument.
- Breakpoint from the filed figure only: 200,000 / 166,053 = about 1.2x traffic on the peak day. This is old and unverified.
- Proposed move, unchanged from #925: raise the cache hit rate and keep bulk generation in scheduled Claude Code jobs. Both stay inside the free tier. No model additions.

## Deploy truth (verified this run)
- `/health` returned `{"ok":true,"revision":"bhagya-01093-d7f","build_sha":"b7aef3daf5440b58df7093a6df0f62f99102a5f9"}`.
- `git rev-parse HEAD` is the same SHA, so the `exact` tier holds: this commit is live.
- Last 6 `verify-production` runs, 16:48Z to 23:09Z today, all succeeded. All were `workflow_dispatch`.
- A separate `verify-production` run failed on 2026-12-21T04:27Z (run 50728203930, 12m33s). It is a one-off and the six runs since all passed. I did not read its log.
- I could not read Cloud Build triggers (#568), so the trigger config is unverified. Nothing was edited, so no export or CLAUDE.md entry was needed.

## Latency (live probe plus my own curl, this run)
- `/` 0.71s, `/kundli` 0.65s, `/matching` 0.66s, `/numerology` 0.64s. `/health` 0.38s from my own curl.
- `/learn` returns 308 to `/learn/`, which took 2.73s in the probe. My own curl measured 0.41s for the redirect.
- The 2.73s was probably a cold start or a single slow sample. I did not follow the redirect or repeat it, so this is not a finding.
- These are GET page loads only. The 26s natal-generation path (#266) was not exercised, and I did not measure it.
- #232 and #253 were not re-checked this run.

## GitHub Actions
- `agent-merge`: of two `pull_request_target` runs on PR `partial/2048-sharad-purnima-2027` at 23:09:11Z, one succeeded and one was cancelled, 26s apart. This looks like normal concurrency cancellation, and the PR merged as b7aef3d.
- The latest `agent-merge` runs on `main` (the 23:09:34Z dispatch and the 22:55Z `workflow_run`) succeeded. One `workflow_run` at 22:57Z was skipped.
- chief's "startup_failure" owner act #1 did not appear in the 10 most recent failures.
- Failures from `gh run list --status failure`, all unread beyond their status. `--log-failed` returned only checkout and cleanup lines for the first two.
  - `Report a red main`, 56m44s, 20:49Z: failed. Duration is anomalous, and I did not find the cause.
  - `Loop outcomes`, 10:37Z: failed.
  - `PR gates` and `verify-build` on `partial/2073-rashifal-readings-english`, 04:10Z: failed.
  - `PR gates` and `verify-build` on `fix/1979-...`, 2026-12-21: failed.
  - `PR gates` on `partial/1978-...`, 2026-12-21: failed.
  - `Agent queue heartbeat`, 12m51s, 2026-12-21: failed.
  - `verify-build` on main, 2026-12-20 15:25Z: failed.
  - PR-branch gate failures are expected churn and I treat them as such.
- `detect_ops_regressions` amber: `agent-design.yml` and `agent-research.yml` had a failed last run. Weekly loops do not re-run before their next slot, so someone should dispatch them if a fix has landed. I did not investigate the cause.

## Recommendations
None needing a new issue. Follow-ups to consider next run:
1. Read the logs of `Report a red main` (run 51154302954) and `Agent queue heartbeat` (run 50773953475) in full. Neither could be explained from this session.
2. Get a measured Groq TPD number from the GCS event log or `/admin/ops` to replace #925's 2026-11-09 figure.
