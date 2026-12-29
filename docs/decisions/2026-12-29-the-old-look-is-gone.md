# The old look's names, pictures and small print are taken out

- **Date:** 2026-12-29
- **PR / issue:** the PR that adds this file (step 8 of 8 of the new look; refs #2366). No issue: the owner asked in chat.

## Why, measured

Step 1 kept the old names so that every page could take the new colours at once: `sindoor` meant indigo, `saffron` meant turmeric
and `cream` meant white, in 110 files. A name that says the wrong colour is how the wrong colour comes back.

- **Colours are called what they are:** `bhagya-indigo`, `bhagya-turmeric`, `bhagya-white`, `bhagya-wash`. Titles are `font-title`.
- **An old name now fails a check.** Tailwind emits no rule for a name it does not know, so the element would lose its colour with no
  error anywhere. Gate 3 of `scripts/verify_css_build.py` used to guard the purple `astro` shades, which no page uses any more; it now
  checks that every brand colour and face in use is defined.
- **The purple ramp, the unused `cream` colour and the contrast rows that measured them are removed.** They described
  `templates/rashifal.html`, deleted in #262. Every pair a page uses is still measured.
- **The black rashi silhouettes are deleted** (24 files, about 580 KB). The Rashifal 2027 pages were their last use and carry the coins.
- **The last 12px and 14px text** outside the admin pages is raised: the footer, the sign-in and feedback boxes, the 2027 tables, the
  shared-kundli notice, and the notes under each 2027 story. The "LIVE" labels on the kundli page go: every tool they marked is live.

## Rejected

- Renaming in step 1. The change would have hidden the colour change in a 110-file diff nobody could read.
- Leaving the old names as aliases. Two names for one colour is what this step removes.
