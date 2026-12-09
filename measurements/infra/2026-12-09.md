# infra-reviewer report — 2026-12-09
Focus: free-tier headroom, deploy truth, latency. Read-only run; no GCP or workflow changes made.

## Chief guidance
`measurements/sync/chief-guidance.md` exists, but a grep for `infra`, `deploy` and `latency` found no row for this role. I had no instruction to follow or override.

## Deploy truth (measured this run)
- `/health` returned `ok:true`, revision `bhagya-00969-2wm`, `build_sha=02773f8c6aceb231d9282a21541132aacffcea68`. I fetched it twice and the values matched.
- The `exact` tier still holds: `build_sha` is non-null.
- That commit is "Vasant Panchami /festivals copy..." (#1763), committed 2026-12-08T23:11Z.
- `main` is 3 commits ahead of it, and none of the 3 touch `src/`, `pyproject.toml`, `uv.lock` or `README.md`. Those are the paths the Dockerfile copies, so production is current. The check was `gh api compare`; the local clone is shallow.
- I could not read the Cloud Build trigger (#568), so I verified the tier from `/health` and the verify-production runs only.

## verify-production runs (last 30)
- 28 workflow_dispatch successes, 1 workflow_dispatch failure and 1 schedule success.
- The failure, run 48153434043 on 2026-12-08, was `DEPLOY_GATE: timeout` ("No new revision appeared... inconclusive, not green"). A rerun at 20:25 and later runs passed. This is transient and needs no action.
- **Doc drift:** `infra-reviewer.md` says the workflow runs "daily at 06:17 UTC". The workflow has `cron: '17 6 * * 1'`, which is weekly on Mondays.
- The two scheduled runs I could see started 2026-11-30T19:17Z and 2026-12-07T19:39Z, about 13 hours after the cron time. That matches CLAUDE.md's note that GitHub's cron is not a clock. It means the weekly sweep can lag by half a day, so nobody should read it as a daily uptime signal.
- There are no `push`-event runs in the last 30. Runs appear to be dispatched rather than push-triggered. I did not investigate why.

## Latency (probe at /tmp/probe.txt, plus my own curls)
| route | status | probe | my curl |
|---|---|---|---|
| / | 200 | 0.53s | 0.53s |
| /kundli | 200 | 0.56s | 0.46s |
| /matching | 200 | 0.61s | not re-measured |
| /numerology | 200 | 0.74s | not re-measured |
| /learn | 308 | 0.28s | not re-measured |
| /learn/ | not in probe | not in probe | 200, 0.61s |
| /health | not in probe | not in probe | 200, 0.35s |

- These are GETs of the form page, so none of them exercises the natal LLM path. They say nothing about the 26s kundli latency in the role brief. That needs a POST, which would spend Groq tokens, and I did not run one.
- `/learn` returns a 308 redirect. It is expected, but a cold link to `/learn` costs an extra round trip.

## Free-tier headroom
I did not measure Groq TPM, TPD, Cloud Run or GCS usage this run. I had no quota or billing access and made no LLM calls. I am not stating ceilings or usage figures, because the brief says never to report a number I did not measure. The numbers in the CLAUDE.md token-budget section (8,000 TPM per model, 200,000 TPD) are its figures, not mine.

## Standing issues (state from `gh issue view`)
- #266 was CLOSED on 2026-10-21, though the brief lists it as standing. I did not re-test whether /kundli still returns 503 intermittently.
- #212 is OPEN. #232 and #253 are CLOSED. The brief lists all four as standing work, so it is stale on three of them.
- The only open one is the per-request token measurement gap.

## Recommendations
None that need an issue. Nothing measured this run is breached or trending toward a ceiling.
Two follow-ups for a run with the right access:
1. Fix the "daily" claim in `infra-reviewer.md` to weekly (Monday cron, observed lag ~13h). It is a `.claude/agents/` edit and needs normal gates.
2. Run an authenticated measurement of Groq headroom and POST /kundli latency, which is what the 26s concern needs. It should be one deliberate run, since it spends the free-tier tokens it is measuring.
Both stay inside the free tier. I filed no issues.
