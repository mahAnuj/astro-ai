# A natal reading born in POST /kundli/snapshot is checked there and filed as `natal_snapshot_verdict`

- **Date:** 2026-12-05
- **PR / issue:** #967 (item 4; `Refs`, never `closes` -- items 1 and 2 remain)

## Why, measured

GET /kundli checks only the reading its own `call_fn` generated. A seeker who shares first makes
POST /kundli/snapshot generate it; a later GET /kundli is then `was_cached=True` and writes no
`form_kundli`, so that reading reached the weekly pass rate never, not even as `unchecked`. The
rate therefore over-stated quality by exactly the readings nobody checked.

**Decided:** the snapshot route sets a fired-flag in its own `call_fn` (copied from GET /kundli,
the only construct that answers "did a model run for THIS request" across SQLite, GCS and a
self-healing re-generate) and, when it fired, runs the same verdict through one shared helper
`routes/kundli.py::_natal_verdict_keys`. The result is a distinct event type,
`profiling.NATAL_SNAPSHOT_EVENT = "natal_snapshot_verdict"`, whose data is the closed set
`{lang, model, q_ok, q_sections, q_banned, q_words, q_manglik}`: no identity, email, birth field
or name (#255). `audience_summary` hands it to `natal_quality` only, never to the activity lists.
A checker that raises writes no event (an event without a verdict is noise the rate cannot use).

**Rejected:**
- A `form_kundli`-typed event: it would inflate totals, funnel, age, city, `trust_bar` and the GA4
  reconciliation, and pairs with a `kundli_generated` owner alert this route does not fire.
- A check inside `llm.generate_reading`: a signature change for four callers, and a measurement
  inside the provider chain; it would also double-check the GET path.
- Reading the durable blob on the next GET /kundli: a per-request GCS read on a hot path (#144).
- Log-only: leaves the rate overstated, the thing #967 exists to fix.
- Naming the type in `events.py`'s docstring: TRUST_BOUNDARY, and that list is already non-exhaustive.

Cost: 0 tokens (no LLM call, no prompt touched). +1 `update_json` per FRESH snapshot generation;
0 added storage ops on any cached snapshot or GET.
