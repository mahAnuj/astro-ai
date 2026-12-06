# `/admin/readings` finds a stored natal reading by typed birth data, by POST, and stores nothing

- **Date:** 2026-12-06
- **PR / issue:** #1723

## Why, measured

The owner wants to open one stored natal reading and see its quality verdict (#967's
`q_*` keys say a reading failed, not which words). The route is `POST /admin/readings`:
the admin types name, date, time, place and language, the server rebuilds the blob path
with `kundli._natal_cache_keys` (the helper `/kundli` writes it with), does one
`storage.get`, re-runs `reading_quality.check_natal_reading` on the stored text and shows
the sections and the verdict. 0 tokens, no LLM call, no write, no cache, nothing logged.

**Rejected: look it up by identity through an index.** No such index exists. Every
`storage.put` / `put_json` / `update_json` site was listed and none maps identity to
`chart_fp`, and it cannot be built in that direction: `identity_key` is a keyed HMAC
(#255), so an identity cannot be turned back into the `chart_fp` and `name_fp` the path
needs. Building the index means a new blob written on every fresh generation holding
`chart_fp` beside identity, which is what #255 refused, and it cannot be backfilled
because `storage.py` cannot list by prefix.

**Rejected: a salted fingerprint on the event.** The blob path is built from the UNSALTED
`fingerprint_chart` / `fingerprint_name`; a salted value cannot be read back as a path
component. Only the raw unsalted fingerprint on the event would work, and that is the
field #255 rejected. Re-keying the path to a salted value orphans every blob and costs a
~7,800-token regeneration each against an 8,000 TPM bucket.

**The limit.** The owner cannot open "the reading behind this Telegram alert" for a
stranger's chart: the alert's 8 hex and the event's `identity[:32]` cannot be reversed to
birth data, by design. The page answers "show me the reading for a chart whose birth data
I hold" and prints `short_key(identity_key(...))` for the typed data, the same 8 hex the
alert prints, so the owner can confirm which alert a chart belongs to. Linking an alert
to a stranger's reading would mean storing a linkable key: a privacy decision for the
owner (#255), not taken here.

**POST, not GET.** uvicorn runs with its default access log and Cloud Run's request log
records `requestUrl` with the query string, so a GET would write name, date, time and
place into Cloud Logging, browser history and Referer. `GET /admin/readings` renders the
empty form and ignores any query string.

**Reads `storage.get` directly, not `_durable_get`**: its 30 s miss memo would make the
live instance skip the bucket for a key an admin probe had just asked about. A miss is
200 with a fixed notice naming the three causes `storage.get` cannot tell apart (typed
differently, an earlier prompt version, bucket unreachable).

**The verdict is the current rules on the stored text**, not the one recorded at
generation (`reading_quality.py` is not part of the blob key); the page says so. The
stored text is LLM output and the model is told to use the visitor's name, so it is
rendered autoescaped only (no `|safe`), and the response is private, no-store, noindex.

Auth is per route (401 with the Basic challenge), never the router. No `kundli.py`,
`events.py`, `storage.py` or `notify.py` change, so no `TRUST_BOUNDARY` hold.
