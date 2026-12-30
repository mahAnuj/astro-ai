# infra-reviewer report — 2026-12-30

Focus: free-tier headroom, deploy truth, latency. No GCP configuration changed, so no trigger export and no CLAUDE.md entry were needed. No new issue filed. One comment added to #568 (below). Code read-only.

## Chief's row
Chief's 2026-12-29 guidance gives `agent-discover / design / infra` the verdict "on-objective" and the instruction "None". It conflicts with no gate, CLAUDE.md, QA verdict or `knowledge/*.md`, so I followed it. The standing work and the focus line were what I worked from.

## Deploy truth: the `exact` tier still holds (measured this run)
- `/health` at about 00:20Z returned `{"ok":true,"revision":"bhagya-01228-d29","build_sha":"5aa9c0bc8c74ada7261f2fb85c47269f3d135765"}`. `git rev-parse HEAD` is the same SHA, `5aa9c0b` (#2374).
- verify-production run 52640418145 (headSha `5aa9c0b`) logged `DEPLOY GATE: exact — build_sha 5aa9c0b matches this commit (revision bhagya-01228-d29), after 23 tries`. Tries 1–22 at 15 s intervals showed the previous commit `7965deb` on revision `bhagya-01227-927`. The flip landed between 23:57:01Z and 23:57:16Z, and the run began 23:51:27Z. **Merge to live is about 6 minutes.**
- 100 most recent runs (12-25T12:23Z to 12-29T23:51Z): 98 `workflow_dispatch` success, 1 `schedule` success, 1 `workflow_dispatch` failure. No run in that window has event `push`.
- **The failure:** run 52049560718, 12-27T03:17Z, revision `bhagya-01184-44r`. The smoke sweep was `0-bad-of-230`. The step that failed was named "#216/#218 rule sources cite a book the repo holds", with the error `could not reach the natal reading (HTTP 400) and it is not the over-quota page`. A 400 is the app rejecting the probe's input, not capacity. It has not recurred in the roughly 98 runs since. I did not find its cause, and I have no evidence it is an infra fault. If a natal 400 shows up again, it belongs to Engineering.
- **The scheduled run is not daily.** The window holds 4.5 days and one scheduled run, at 12-28T16:43Z. The cron is `06:17`, so that run was about 10.4 hours late, and the other days' runs did not occur. CLAUDE.md already says GitHub's cron is not a clock. The per-deploy dispatch runs are what provide the check, so no action is needed. Do not read "daily" in the workflow header as a measured cadence.
- The trigger itself is unverified, still #568. The tier is verified from `/health` and the run logs, as the brief says.

## Free-tier headroom

### Groq (measured from `measurements/llm-usage.json`, generated 2026-12-29T03:27Z, 7 days)
- Totals: 227 calls, 162 cache hits (71%), 239,550 input plus 50,196 output = 289,746 tokens. Fallbacks 0. HTTP 5xx 0 over 12-23 to 12-29 (7 days recorded).
- Per route: natal 158 calls, 134 hits, 24 misses. Natal input 159,593 and output 31,159 over those 24 measured calls is about 7,948 tokens per natal miss. The file's own `tokens_per_call` of 6,649 counts input only. Ask runs 1,983 tokens per call (30 calls, no cache hits). Matching runs 1,898 (8 calls). Rashifal has `input_tokens: null`; its 28 calls are all cache hits and the generation happens in the scheduled job, so rashifal tokens are **unmeasured here**.
- **Per-minute ceiling: 8,000 TPM per model** (CLAUDE.md; not re-verified against Groq this run). A single natal miss averages about 7,950 tokens, which is 99% of one model's minute. That is the #266 shape. Two natal misses in the same minute on one model cannot both fit, and the chain has two models (`groq120,groq20`). The pacing bucket from #475 turns the second call into a wait, and over the last 7 days it produced 0 fallbacks and 0 5xx. This is an average over 24 calls, not a distribution, so some natal calls will be bigger.
- **Per-day ceiling: about 200,000 TPD per model** (CLAUDE.md, observed on the rashifal path; not re-verified). Measured peak on one model: 54,768 tokens on `openai/gpt-oss-20b` on 2026-12-28, which is **27% of the ceiling, or 3.65x traffic before it is reached**. The all-model peak that day was 85,475. Natal misses average 3.4 a day (24 in 7 days) and use about 25 tokens-per-minute-of-ceiling-days of it at 7,948 each. At that average, natal alone would reach 200,000 per model at about 25 misses a day. That is 7.4x the current 3.4 a day, per model, before ask and matching are added.
- **The proposed move is unchanged from #925:** raise the natal hit rate and keep bulk generation in scheduled Claude Code jobs. Both stay inside the free tier, and no model is added.
- Caveats: this is a 7-day window that includes the 12-25 to 12-26 traffic spike (101 and 121 sessions). `llm-usage.json` is a day old. I did not read Groq's own counters.

### Cloud Run and GCS: not measurable this run
- As `agent-analytics@bhagya-500701`: `gcloud run services list` returned PERMISSION_DENIED, `gcloud logging read` returned PERMISSION_DENIED, and the Cloud Monitoring `timeSeries` REST call for `run.googleapis.com/request_count` returned HTTP 403. #568 is the blocker. I left that evidence on #568 (issuecomment-8204587295), plus the smallest grant that restores the read (`roles/monitoring.viewer` and `roles/run.viewer`). It is an owner act under CLAUDE.md act #3, and I did not attempt it.
- The only Cloud Run figure in the repo is dated and not mine: #351 reads **59,184 requests in 30 days on 2026-10-15, 3.0% of the 2,000,000 allowance, so 2M is reached at 33.8x that traffic**. Today's traffic against that reading is unknown.
- The traffic I did measure: GA4, 28 days to 12-26, 1,504 sessions, mean 53.7 a day, peak 121 on 12-26 (`ga4-daily.json`, which excludes the last 3 days). I cannot convert sessions to Cloud Run requests without the request count, so I give no breakpoint multiple for Cloud Run.
- Configuration, from `deploy.sh` (the tree, not the live service): 512Mi, 1 CPU, concurrency 80, `--min-instances 0`, `--max-instances 5`, timeout 60 s. The live `maxScale` is unread (#1304). The 60 s timeout is also the budget for a natal miss waiting in the Groq bucket.

## Latency (my own curl from the runner, 3 samples each, this run)
| route | total time | note |
|---|---|---|
| `/` | 0.54 to 0.83 s | 181,898 bytes raw |
| `/kundli` | 0.49 to 0.56 s | 146,910 raw; **39,489 gzipped** |
| `/matching` | 0.48 to 0.74 s | |
| `/numerology` | 0.50 to 0.53 s | |
| `/learn/` | 0.67 to 0.89 s | 366,581 raw |
| `/rashifal/mesha` | 0.48 to 0.77 s | |
| `/panchang` | 0.52 to 0.56 s | |
| `/health` | 0.30 to 0.32 s | closest thing to the network floor from here |

- `/tmp/probe.txt` agrees (0.30 to 0.80 s). `/learn` is a 308 to `/learn/` and took 0.309 s today. The 2.73 s sample in the 12-22 report did not reproduce, and it still has no explanation.
- I saw no cold start. With `--min-instances 0`, the first request after idle is where one would show, and these samples came after the probe had already warmed an instance.
- **The 26 s natal generation (#266 era) was not exercised.** One natal call would spend about 99% of a model's minute of the free tier on production, so I did not make one. I have no number for the current natal latency.
- `/static/css/app.css` is `cache-control: public, max-age=300` (92,565 bytes, etag present). `sw.js` is `no-cache`, which is what the #253 class of defect wants. The stylesheet being the unhashed path at 300 s means a stale stylesheet can live five minutes at most. I did not re-test the old #253 repro (a returning visitor with an old service worker).

## One structural observation, not an issue yet
Every HTML route answers `cache-control: private` and `x-cache: MISS`. That is Cloud Run's default (`main.py:480` and `deps.py:841` comment on it, and no `s-maxage` exists in `src/`). So Firebase Hosting absorbs no page views, and every visit is a Cloud Run request. At pages-per-session of 1.3 to 1.6 and 54 sessions a day this costs nothing measurable. I am not filing it, because I cannot show the allowance is near. Once the Cloud Run request count is readable (#568), if it passes 50% of 2M a month, then public `s-maxage` on anonymous `/learn/*` is the cheap move: it stays inside the free tier and is an Engineering change. The risk is the `Vary: cookie` and language/sign-in state on those pages, which needs its own look first.

## GitHub Actions
- verify-production: see above (one transient failure, scheduled run late).
- `gh run list` for other workflows was not swept this run; chief's guidance records agent-merge 71 success, 6 skipped, 5 cancelled of 83 and agent-queue 48 success, 4 cancelled, 1 failure of 54, which I did not re-measure.

## Standing items, status as measured
- **#266** closed 2026-10-21. 0 fallbacks and 0 5xx in the 7-day window. The shape (single call at 99% of a minute) still exists in the arithmetic, held in check by the #475 bucket. Not re-exercised.
- **#232** closed 2026-10-31. Not re-measured.
- **#253** closed 2026-10-20. Headers above are consistent with the fix. The repro was not rerun.
- **#212** open. `llm-usage.json` now reports per-route tokens per call, so "nothing measures per-request tokens" is no longer true for the measured routes. Rashifal still reports null, and that route is the one #212 is about. I would not close it on that.

## Recommendations
None needing a new issue. The gap that matters most is in the open #568: no agent can read Cloud Run usage, so that ceiling is unmeasured. Next run, first thing, check whether #568's grant landed (`gcloud run services list`), then read request count against 2,000,000 and set `--max-instances` per #1304.
