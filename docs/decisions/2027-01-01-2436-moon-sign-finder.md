# /moon-sign finds the Moon sign from a date alone, in India time, by POST

- **Date:** 2027-01-01
- **PR / issue:** #2436

## Decision

`GET/POST /moon-sign` (`routes/moon_sign.py`, compute in `moon_sign.py`). The Moon changes sign at most once a day, so a
date gives one sign (205 of 365 days of 2027) or two with the IST instant of the change (160), found by bisection on the
Lahiri sidereal longitude (`chart._sid_calc_ut`). A typed time picks the single sign at that instant. No nakshatra or
lagna (the nakshatra changes on 95.6% of days). Sade Sati is shown as running or not for each sign today, by the same
12th/1st/2nd-from-the-Moon rule as `compute_vedic_flags`; no phase names and no dates (link `/sade-sati-check`).

## Why, and what was rejected

- **Times are IST, no place field.** A place needs the geocoder (a network call, a rate limit) and a PII field for a
  date-only promise. A narrowing of the issue's "time and place optional"; a place field can be its own slice.
- **POST, not GET with `?birth_date=`**: the date would reach GA4 `page_location` (#2228, #2287).
- **Not `compute_sade_sati_details`**: it needs a full chart and walks dated lookaheads the page does not show.
- **Not grown into `dosha.py`**: it is not a dosha; one new module and router.
- Stateless: nothing saved, alerted or cached; 0 LLM tokens, 0 GCS operations (~0.17 s for 365 days computed).
- No Hindi twin, no precomputed table (a second source of truth that rots).
- corpus: knowledge/rashis.md (the Moon sign, Janma Rashi, is what daily rashifal is keyed to); knowledge/vedic_reference.md (Sade Sati is described positionally from the Moon sign). The page asserts no rule beyond these and the computed position; the linked articles only change a link target.
