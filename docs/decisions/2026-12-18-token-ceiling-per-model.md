# The token-ceiling finding compares one Groq model's day to the per-model limit

- **Date:** 2026-12-18
- **PR / issue:** #925

## Why, measured

Groq's 200,000 TPD is enforced per model (and `groq` and `groq120` resolve to the same model, so
they share one bucket). The `token-ceiling` finding in `scripts/detect_ops_regressions.py` compared
`peak_day_measured_tokens` to that limit. That figure (`llm_stats.usage_summary`, #868) sums every
route and every model for the day, openai included, so two models at 90,000 each read as 90% of a
budget neither was near, and paid openai tokens counted against a Groq limit.

**The rule.** `usage_summary` now also returns `peak_day_model_tokens`, `peak_day_model` and
`peak_day_model_date`: for each day, `measured_by_model` is grouped by the part after `|`, summed
across provider names starting `groq` (input + output), openai left out; the worst day's largest
single model is the peak. A day recorded before #475 has no `measured_by_model`; its whole measured
day stands as an unsplit candidate with model `None`, so an old spike is never silenced. All three
keys are `None`, never 0, when nothing was measured. `peak_day_measured_*` is unchanged.

The detector reads the per-model peak first, then `peak_day_measured_tokens` (labelled "all models
combined (no per-model figure recorded)"), then the legacy output-only `peak_day_tokens`. Thresholds
(80% amber, 100% red of 200,000) are unchanged; the title is now "Peak day used N% of one Groq
model's daily budget" and the detail names the model.

**Cost:** 0 LLM tokens, 0 storage operations, nothing on a request path (it reads day blobs
`usage_summary` already reads, in the weekly collector and `/admin`).

**Not done:** the `/admin/ops` page's own peak-day alert (`ops_data.PEAK_DAY_*`) is a separate code
path and was not touched.
