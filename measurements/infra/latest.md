# infra-reviewer report, 2026-12-16
Focus: free-tier headroom, deploy truth, latency. Read-only; no GCP or workflow changes made. No trigger export needed.

Chief's row for infra-reviewer: the only item is "#925 Groq peak 83%: assign infra-reviewer to confirm the rashifal path stays under 200k TPD". It conflicts with no gate, so I followed it (finding 1).

## 1. Groq TPD is the binding ceiling (#925, escalated RED)
- Ceiling: ~200,000 TPD per model (CLAUDE.md "Token budget"). I did not re-measure the limit itself this run.
- Measured, from `measurements/llm-usage.json` (generated 2026-12-16T04:10Z): peak day 2026-12-15 = **172,741 tokens, 86%**. #925's latest bot comment says the same.
- The breach multiple is **about 1.16x traffic** (200,000 / 172,741). That is closer than any CPU, GCS or Cloud Run limit.
- The 7-day per-route table is under-reported. The "peak_day_tokens" field says 21,083 and the measured field says 172,741. Treat the measured one as authoritative. The 21k figure appears to be a different counter, and I did not determine why they differ.
- By route over 7d: rashifal 254k input tokens at 4,311 tokens/call (93% cache hit), natal 113k (76% hit, 6,648 tokens/call), ask 68k (0% hit, 1,993 tokens/call).
- I could not tell from the data whether rashifal or natal drove the 12-15 peak. The per-day, per-route breakdown is not in the artefact. The question in chief's row, whether the rashifal path stays under 200k, is therefore **not confirmed**. It is plausible, because rashifal is the largest input route.
- Proposed move: keep moving content that is the same for every visitor (rashifal blast) into the scheduled Claude Code job. `ask` has a 0% hit rate, so it is personal spend by design. Do not widen prompts (#212 is still open).
- Free-tier impact: the move stays inside the free tier and removes Groq spend. Adding a model is the owner's decision, so I do not propose one.
- Action: a per-day, per-route token series is needed to answer chief's question. I did not file an issue, since #925 and #212 already carry it. I am adding this to the existing item rather than opening a duplicate.

## 2. Deploy truth: the `exact` tier holds
- `/health` live: revision `bhagya-01020-scr`, build_sha `8b5a216d…`.
- `gh api commits`: 8b5a216 is the newest commit that touches non-measurement paths (2026-12-16T05:30Z, #1915).
- Newer commits are e9ad065 (sync report) and aa58e5b (measurement). The compare API reports 2 commits ahead of 8b5a216 and no files outside `measurements/`. Neither should build, which matches `ignoredFiles: measurements/**`.
- The latest verify-production runs (workflow_dispatch) all succeeded: 05:30Z, 03:55Z, 23:51Z, 18:39Z, 17:58Z.
- The Cloud Build trigger is unreadable to this account (#568), so I did not check it.
- The checkout is shallow, so `git log` cannot resolve 8b5a216 locally. This run used the GitHub API instead.

## 3. Latency (probe taken this run, plus my own curl)
- Probe: `/` 0.70s, `/kundli` 0.64s, `/matching` 0.60s, `/numerology` 0.62s, `/learn` 308 redirect in 0.37s (a redirect, not a failure).
- My curl: `/health` 0.36s, `/kundli` 0.62s, `/rashifal/mesha` 0.60s. All were 200.
- These are GET page loads. They say nothing about the kundli POST path with the LLM call, which was the 26 second case. I did not exercise it, because that would spend Groq quota while the site sits at 86% of its ceiling.
- 5xx over the 7-day window (2026-12-10 to 12-16): 0, with all 7 days recorded. Fallbacks: 0.

## 4. Standing items
- #266 (/kundli 503) is CLOSED. 7-day 5xx is 0. Natal is at 6,648 tokens/call, which is the largest per-call route, so keep watching it.
- #232 is CLOSED. #253 is CLOSED.
- #212 is OPEN. The 7-day rashifal average is 4,311 tokens/call. I have no earlier number from this run to show growth or shrinkage.

## 5. GitHub Actions
- agent-merge, pull_request_target leg: 4 of the last 40 runs ended in `startup_failure`, none succeeded. Other legs are healthy: workflow_run 23 success and 9 skipped, schedule 1 success, dispatch 3 success. This matches #1687 and chief's guidance. The fix is a `.github/workflows/` edit, which is owner act #1 (the App token cannot author workflow files). No new issue is needed.
- Across the last 60 runs of all workflows, none ended in failure or startup_failure apart from that leg. The `gh run list` limit applies across workflows, so older failures may fall outside this window.
- No trigger changes proposed. Nothing was exported, edited or deleted.

## Summary of asks
1. A per-day, per-route Groq token series, so #925 can say which route drives the peak. Add it to #925; I filed nothing new.
2. #1687 stays with the owner or a session (workflow authoring).
