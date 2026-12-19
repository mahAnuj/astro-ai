# The gochar gate builds its charts at pinned coordinates and fails on zero lines checked

- **Date:** 2026-12-19
- **PR / issue:** #1991

## Why, measured

`scripts/verify_gochar_table.py` Gate 3 geocoded four cities over Nominatim inside
`except Exception: continue`. With the network blocked, `HTTPS_PROXY=http://127.0.0.1:9 uv run
python scripts/verify_gochar_table.py` printed `0 live gochar lines checked` and `PASS`: the
only failure test was `if checked and differs == 0`, which is False when `checked == 0`.

With network, the gate checked 160 lines, 52 of which would differ if keyed from the Lagna.
Pinned to coordinates the sample is unchanged (same seed, same draw order, same cities):
160 lines, 52 differ, with the network blocked.

The fix has two halves, because either alone leaves a hole. `_pinned_chart` stubs
`chart.geocode_place` (restoring it afterwards; it is lru_cached) so no sample can fail on a
third party. And a sample that still raises is now a FAIL line, and `checked == 0` is a FAIL,
so a future vacuous pass is loud.

Same pattern as #1987 (`verify_panchang_angas.py`). Rejected: retrying Nominatim (the failure
mode is a rate limit on a shared runner IP); leaving the swallow and only adding the
`checked == 0` fail (the gate would then go red on every blocked network instead of passing
its real work). Other gates that still call `compute_chart` with a live city are tracked
separately.
