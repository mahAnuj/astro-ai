# /panchang says until when, on five lines that run from sunrise to sunrise

- **Date:** 2026-12-29
- **PR / issue:** the PR that adds this file (step 4 of 8 of the new look). No issue: the owner asked in chat.

## Why, measured

The page named the day's tithi, yoga and karana and gave no time for any of them. "Until when" is the first thing a reader opens a
panchang for, and every big almanac prints it. The owner approved the drawing with the five lines on 2026-12-29 (*"Looks good,
implement it"*).

- `src/astro_ai/day_lines.py` finds each change of tithi, nakshatra, yoga and karana between one sunrise and the next, to the second. It
  asks `chart.py`'s own functions which limb holds, so there is one copy of the rule. About 4 ms for a new day and city here and 10 ms on the reviewer's machine, then cached.
- **Checked against a published almanac**: 31 end times that drikpanchang.com prints for New Delhi on nine days of 2026 (the days
  `verify_panchang_angas.py` already records with their addresses) all agree to within two minutes.
- The first line of the page is the tithi and its end time. On today's page it is the tithi that holds now; a dated page names the one at
  sunrise, which is the page's stated convention.
- Each limb keeps its words above its bar, with its meaning beside it. The bars repeat the words, so a screen reader skips them.
- Bhadra's hours come from the karana line, so the two cannot differ.
- The Moon is drawn at the true Sun-Moon angle, for the day and for each day of the month.

## Two things that were wrong and are now right

- The good hours of the Choghadiya table were grey. The template compared the rating with "auspicious"; the code says "good" and "best".
- The English text called Udveg neutral while the table beside it, and the Hindi text, said avoid. The text now follows the table.

## Rejected

- A 12-hour clock. The rest of the site prints 24-hour times and two styles would disagree. It is a separate, site-wide choice.
- A line for each planet or a longer list of muhurtas: the texts we hold do not state rules for the ones we leave out, and the page says so.
