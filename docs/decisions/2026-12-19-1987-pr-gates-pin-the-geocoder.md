# A `scripts/verify_*.py` gate never calls Nominatim: it pins `chart.geocode_place` around the chart build

- **Date:** 2026-12-19
- **PR / issue:** #1987

## Why, measured

Run 50440354478 of `pr-gates` failed on `verify_panchang_angas.py` and `verify_token_budget.py`
with a Nominatim `status code 629` (the issue's quote; the log line itself was not retrievable
when this was written). Both gates geocoded a city over the network from a shared GitHub runner
IP. A PR gate that depends on a rate-limited third party fails PRs for reasons no PR caused.

Reproduction, with a dead proxy (`HTTPS_PROXY=http://127.0.0.1:9`, tiktoken vocabulary already
cached so the geocoder is isolated). Before the change:

- `verify_panchang_angas.py` exit 1, `FAIL - could not build a chart for New Delhi, India: ChartError: Geocoding failed ...`
- `verify_token_budget.py` exit 1, traceback (a `ChartError` from `rashifal_payload`, which sits outside the `CouldNotRun` wrapper)

After the change both exit 0 with output identical to the live-geocoder run.

The live calls were: `verify_panchang_angas.py` census chart in `main()`, Gate 5 (about 130
charts in a loop) and Gate 8; `verify_token_budget.py` `rashifal_payload` only (`natal_payload`
and `ask_payloads` already pinned Chennai). The 2026-10-17 row recorded "the gate pins Chennai so
it is offline" and was wrong for that one row for two months.

The pins move nothing:

| geocode result used for "Mumbai, India" | en tokens / sha256[:12] | hi tokens / sha256[:12] |
|---|---|---|
| real Nominatim (19.054999, 72.8692035) | 1,364 / 928fb449599e | 1,436 / 37c3e0bc0b0e |
| pin Mumbai (19.0760, 72.8777), the new constant | 1,364 / 928fb449599e | 1,436 / 37c3e0bc0b0e |
| pin New Delhi / pin Chennai | identical | identical |

No `BUDGET` ceiling moved; the pre-existing `+1` headrooms on the `ask+*+payload` rows are
untouched. For the almanac gate the real Nominatim answer for "New Delhi, India" is
(28.6138954, 77.2090057) and the pin is (28.6139, 77.2090), about 0.5 m apart; every printed
minute offset, census count and Drik delta is identical, so no almanac row, tolerance or
assertion changed.

The autouse `_offline_geocode` fixture is why pytest could not see this: it replaces the
geocoder for every test, so the live call fired only in the `scripts/verify_*` sweep. The new
tests install a recording raiser instead and assert it was never called (and that the gate
restored the geocoder, since `geocode_place` is `lru_cache`d).

Rule: a `scripts/verify_*.py` gate never calls Nominatim. Replace only `chart.geocode_place`
(never `compute_chart`), keep every ephemeris computation real, restore in `finally`.

Rejected:

1. One process-wide patch in `main()`. Smallest diff, but a gate function driven alone
   (`tests/test_gulika_kaal.py` calls `gate_8_gulika()`; `rashifal_payload` is called directly)
   would still be live.
2. Catch the geocode failure and exit 2, "could not verify". pr-gates treats exit 2 as a
   failure and the result would still depend on Nominatim.
3. Import `tests/conftest._stub_geocode_place` from the scripts. Scripts must not import test
   fixtures; the one 3-tuple is duplicated instead.
4. Add coordinates to `src/astro_ai/chart.py`. Runtime change for a CI concern.
5. Cache Nominatim results in the repo or CI. Stale-by-design coordinates behind a network-shaped fallback.
6. Fold `natal_payload`, `ask_payloads` and `rashifal_payload` into one `_pinned_geocode`
   context manager. Edits two working functions to dedupe a four-line idiom; revisit if a
   fourth site appears.
7. A fail-closed fake that raises for any place but the pinned one. The existing stubs ignore
   the argument; the tests' recording raiser gives fail-closed behaviour where it matters.

Not fixed here: `scripts/verify_gochar_table.py` `gate_3_lookup_is_keyed_from_the_moon` calls
`compute_chart` with four random Indian cities inside `try/except Exception: continue`. With
Nominatim blocked every iteration is swallowed, `checked` stays 0 and the only failure
condition is `if checked and differs == 0`, so it would pass having checked nothing. Read from
the code, not run dead-proxy. Needs its own issue.
