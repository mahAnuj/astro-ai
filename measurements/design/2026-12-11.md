# Design audit — 2026-12-11 (live site, build_sha b5fe2bf)

**Chief guidance:** `measurements/sync/chief-guidance.md` (2026-12-09) has no Design row. Nothing to follow or override. Its growth-first guidance applies to build selection, not to this audit.

**Health first:** `/`, `/kundli`, `/matching`, `/numerology` return 200 in about 0.7s. `/learn` returns 308 to `/learn/`, which returns 200. `/health` is ok and `build_sha` equals HEAD. `app.css?v=47035029` is served with `max-age=300` and `last-modified` today, so there is no stale-stylesheet risk. No Engineering bugs found.

**Method:** headless Chromium at 375x667 against the live URLs. No Playwright, so these are viewport screenshots and a tall one for `/kundli`. I did not test desktop or contrast with a tool, and did not touch the tab-bar overlap beyond looking at it.

## /
- **Saw:** the panchang strip and the form with its CTA fit in the fold. The H1 is cut off below the form. The Name field is autofocused.
- **Filed:** nothing new. The autofocus problem is already #1269 (open).
- **Rejected:** moving the H1 above the form. `/` already ranks and has no CTR number to beat, and #242 (homepage redesign) is open.

## /kundli
- **Saw:** the H1 takes 3 lines and the card heading takes 2. Birth time is clipped by the tab bar, and the CTA is about 130px under the fold.
- **Filed:** #1810 (`ui`, `skill:ui-fixer`). It proposes mobile-only type and padding trims to bring the CTA into the fold. The metric is the mobile form-start to chart-generated rate.
- **Rejected:** restructuring the SEO copy below the form. It is outside the cheapest test.

## /matching
- **Saw:** the Person 1 card is long, and Name is autofocused with the cursor in the field.
- **Filed:** nothing. #1269 covers the autofocus.
- **Rejected:** collapsing Person 2 behind a step. That is a redesign with no funnel number to beat.

## /numerology
- **Saw:** the "modern Western tradition" banner pushes the form so that Birth date sits at the fold.
- **Filed:** nothing. #944 (closed) already addressed the fold.
- **Rejected:** removing or shrinking the banner. The honest-tradition note is a deliberate content decision, and shrinking it needs the owner's eye.

## /learn
- **Saw:** the hero, search box and category chips render cleanly. The hub says 86 explainers and there are 87 image tags on the page. The page is 305KB.
- **Filed:** nothing.
- **Rejected:** a page-weight proposal. I have no speed or CTR number showing it hurts.

## Rivals (WebFetch)
- https://www.astrosage.com/ puts a 5-field birth form (name, sex, date, time, place) before its services grid. This is the same form-first approach as `/`. Its extra fields sit behind "Advanced Settings".
- https://www.drikpanchang.com/ opens with today's panchang, a location selector and a slide-out nav. Our home panchang strip is comparable.
- https://www.astrosage.com/free/kundli.asp returned 404. I made no claim about it.
