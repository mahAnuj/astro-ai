# Every form stays on the first screen, and the home page gets tonight's sky

- **Date:** 2026-12-29
- **PR / issue:** the PR that adds this file (step 2 of 8). No issue: the owner asked in chat.

Owner, 2026-12-29: *"Looks good, implement it"* and, a minute later, *"Make sure form remains above the fold"*.

## The rule and how it is kept

On `/`, `/kundli`, `/matching`, `/numerology` and `/ask`, the whole form down to its button is on the first screen, above the phone's
bottom bar, in both languages. `scripts/verify_form_fold.py` opens each page in a real browser at 360x640, 375x667, 390x844, 1280x640,
1366x641 and 1440x800 and measures it; it also fails a field that takes the focus by itself, a field under 44px and a page wider than
the screen. It starts its own copy of the app, so it needs no key and no change to the workflow.

## Why, measured

What moved to make room:

- The panchang band shows only Rahu Kaal and its link on the home page of a phone (`strip_brief`). It had grown to four rows, 105px. The
  rest of the day is further down the page, with the meaning of each time beside it (`_home_today.html`). Other pages keep the full band.
- Birth date and time share a row on `/kundli`; on `/matching` each person is two rows of two fields. From 1024px `/kundli` has its form
  beside its title.
- The lines under the titles of `/matching`, `/numerology` and `/ask` are read out but not painted on a phone. The note that numerology is
  not classical Jyotish stays between the title and the form.
- `autofocus` is gone from the three pages that had it. On a phone it opened the keyboard over half the page.

## The sky

`home_sky.py` works out nine sidereal positions for this moment and the next 90 evenings with the same call the kundli uses;
`static/js/sky.js` draws them on a plain canvas (no library, 13 KB) and the slider walks through them without asking the server again.
Three choices worth keeping:

- **The still picture under the canvas has no planets in it.** It is what a visitor without the script sees, and planets in a still
  would be wrong the next day.
- **Longitudes are rounded down, never to the nearest.** 29.96 written as 30.0 names the wrong sign.
- **The band's Moon is this moment's on the home page.** The band's own copy is solved once a day, and on the first evening it said Virgo
  while the sky said Leo.

Every name takes the place that covers least. `tests/test_home_sky_and_forms.py` checks that none covers another name or planet on any
evening of 273 days, at 328px and 650px, in both languages.

Cost: no language model, no storage, no per-visitor network. Eight ephemeris calls per home page view and 720 once a day.

## Rejected

- three.js or any WebGL library: hundreds of kilobytes for one scene, on a page whose readers are mostly on phones.
- Putting the sky above the form on a phone: it pushes the button off the first screen.
- Keeping the sample chart beside the form: the sky says what the site does better, and the two together do not fit.
