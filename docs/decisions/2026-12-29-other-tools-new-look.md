# Muhurat, festivals, numerology, dasha, today, the dosha checks, saved charts and emails take the new look

- **Date:** 2026-12-29
- **PR / issue:** the PR that adds this file (step 7 of 8 of the new look). No issue: the owner asked in chat.

## Why, measured

These pages set most of their text in 12px and 14px, put every part in its own white box, and used small spaced capitals for headings.
On a 360x640 phone the buttons of `/muhurat`, `/manglik-check`, `/sade-sati-check`, `/kaal-sarp-check` and
`/numerology/compatibility` were below the first screen; the owner asked on 2026-12-29 for forms to stay above it.

- **Text is 16px at the least, reading text 17px or 18px.** Sections are parted by a line, not by a box.
- **Every form fits the first screen with its button** on the phones and computers `scripts/verify_form_fold.py` opens; the five pages
  above are now in its list. What is optional (both partners' charts, the child's birth details) comes after the button.
- **Every box has a visible label.** Dates and times on `/muhurat` and `/numerology/compatibility` were bare boxes.
- **Festivals open with the coming ones**; the month grids follow. They opened with seven calendars before the first festival.
- **Numerology shows each number large, what it says, and where the reading comes from beside it.** The note on methods moves below the
  numbers.
- **Planets have their pictures** on `/dasha`, `/today`, `/monthly` and `/yearly`.
- **Emails** use 14px at the least (they went down to 10px) and the new colours in full.

Two faults fixed on the way: the slow-planet table printed "1th from Lagna" and "2th from Moon", and the all-planets table said
"transiting your natal house" without saying which.

## Rejected

- Translating these pages into Hindi in this step. It is wanted, but it is a separate piece of work with its own checks.
- Colouring a hard transit red. It is amber, like the hours to avoid on the panchang page: a warning to read, not an alarm.
