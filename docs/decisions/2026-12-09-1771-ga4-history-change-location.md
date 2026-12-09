# GA4 page_location is set for the TARGET url before history.pushState/replaceState runs

- **Date:** 2026-12-09
- **PR / issue:** #1771 (follows #528, #1066, #1093)

## Why, measured

The GA4 export of page locations still holds `/ask?q=<question>&c=<category>` (42 events
over 29 locations, parameters `[c, q]` only, about 1.4 events per question) and one
`/muhurat?city=` after #528 and #1066 shipped their `set page_location` fixes. Those
fixes protect `page_location` in exactly three places: the `config` call at full load,
`syncLocation()` on `htmx:pushedIntoHistory`, and `syncLocation()` at the start of
`track()`. Each runs after `location.href` already holds the dirty URL.

Every site `<body>` is `hx-boost`, so the `/ask` form and the Panchang place box navigate
by htmx, which calls `history.pushState` and only afterwards raises
`htmx:pushedIntoHistory`. GA4's enhanced-measurement history-change `page_view` is hooked
on `history.pushState`. Back/forward restores a dirty URL through `popstate` with no
`pushState` call and no htmx event at all, so none of our code ran.

The existing tests could not see this: the driver set `location.href` by hand and then
called our listener, a world in which the `set` always precedes any GA4 read.

### What changed

`static/analytics.js`, inside `if (cfg.ga4)`: `gaLocation(url)` and `syncLocation(url)`
take the URL to protect (default `location.href`; the one sanitiser, no second one), and
`history.pushState` / `history.replaceState` are wrapped to call `syncLocation(target)`
for a same-origin target BEFORE the original, always calling the original with its own
`this`, arguments and return value. A `popstate` listener calls `syncLocation()`. The
`pushedIntoHistory` listener and the `track()` sync stay. No wrapper exists when GA4 is
not configured. `PII_PARAMS` is unchanged (`c` is a chart selector, not free text).

Tests (`tests/test_analytics_ask_location.py`) run a GA4 mimic that reads the URL
synchronously inside its own history and popstate hooks, in both install orders. Seven
of the new tests fail on the unchanged file; all pass after.

### Not verified, and cannot be from code

- Whether GA4 reads `location.href` synchronously in its pushState hook or later. If
  later, the old `pushedIntoHistory` `set` already won and the leak came from `popstate`
  or elsewhere.
- Whether GA4's automatic history-change `page_view` honours `gtag('set',
  {page_location})` at all. #528 proves it for the `config` hit only.
- What that automatic hit sends as `page_referrer`. Leaving `/ask?q=...` could put the
  question in the referrer. Left out of this change (it would add a second sticky `set`
  parameter needing its own reset); a follow-up if the export shows it.

The Node tests prove ordering only. Post-deploy check: `uv run python
scripts/fetch_ga4.py --page-locations --days 7` over a window that starts after the
deploy's `build_sha` is live; done means `q` and `city` both zero. A residual means the
premise is wrong and the next step is GA4's data-redaction console setting, not a bigger
wrapper. This fixes GA4 `page_location` only.

### Rejected

- Only an `htmx:beforeHistoryUpdate` listener: misses `popstate` and any other
  pushState caller.
- A manual `page_view` with `send_page_view: false`: that flag disables only the `config`
  hit, the enhanced-measurement history hit would still fire (double count, same leak).
- Dropping `q` from the URL (a server-held question id): removes GA4, Clarity and the
  access log in one move but the shareable URL is deliberate (#528, `routes/ask.py`); a
  product decision, not an agent's.
- A proxy or server-side rewrite of GA hits: a paid or new service.
- Widening `PII_PARAMS` to `c`: out of scope.
- Clarity records the same URLs and is not fixed here; it needs its own issue.
