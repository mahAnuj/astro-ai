# The site gets one new look, "Mool and Tika": big text with its meaning beside it, in indigo, white and turmeric

- **Date:** 2026-12-29
- **PR / issue:** the PR that adds this file (step 1 of 8). No issue: the owner asked in chat.

## The owner's words

On the look before this one and the first attempts to replace it: *"why are you using dark red color??"* and *"design a new
astrology website that is unique in it's own way yet traditional in the concepts. It captures all the details as shown by famous
astro websites yet gives a modern look which helps in easy understanding of the concepts, text etc."*

On the finished design, 2026-12-29 16:31 UTC: *"Looks good, implement it"*. One minute later: *"Make sure form remains above the
fold"*.

## The idea

Printed Indian manuscripts set the main text (mool) large and its explanation (tika) right beside it. Every page here does the
same: the answer is large, and what a term means stands next to it (in the margin on a computer, under it on a phone), behind a
double indigo rule. Seven large astrology sites were read first; none of them explained a term beside the reader's own result.

## What it is made of

- **Colour:** indigo for anything that can be pressed, white pages, a navy sky for heroes and the chart, turmeric for "now" and for
  the main button on navy. No dark red, no warm cream. The lowest text pairing on a light surface is 6.15:1.
- **Type:** Eczar 600 for titles and Sanskrit, Hind 400 and 600 for reading. Both were drawn for Devanagari and Latin together, so a
  Hindi page is not an English design with a fallback face. Measured in Chromium at the
  step 1 head: 250,964 B over 7 files on `/`, in English and in Hindi alike, against 285,000 B allowed. The Devanagari files load on
  English pages too, because the header offers "हिन्दी" and menu titles carry it. Against the look before: `/` +18 KB, `/learn/` +35 KB,
  `/hi/rashifal` +85 KB (244,080 B over 6 files).
- **Navigation:** five words in the reader's language (Today, My chart, Marriage, Ask, Learn), the same five in the header and in
  the phone's bottom bar, and one Menu panel in four groups that holds every page. Panchang gives up its own tab and sits under
  Today.
- **Status colours** (green, amber, rose) are unchanged. They are not brand colours.

## How it goes live

Eight steps, each through the normal gates and an independent QA round, each live before the next starts:

1. Letters, colours, buttons and menu on every page (this PR)
2. Rashifal and home
3. Learn articles, with their hero pictures
4. Panchang
5. Kundli result
6. Matching and Ask
7. Muhurat, festivals, numerology, names, account and emails
8. Remove what is left of the old look

If visits or kundlis fall after a step, that step is undone rather than built on.

## What step 1 does and does not do

- The token VALUES change and their NAMES stay (`bhagya.sindoor` is now indigo, `bhagya.saffron` is turmeric), so 45 templates took
  the new colours in one step. The names go in step 8.
- The form rule: on the home page the birth form and its button stay on the first screen, on a phone and on a computer. Step 1
  leaves the form where it was. Step 2 rebuilds the page round it and adds the test, there and on the kundli, matching, Ask and
  numerology pages.
- The `/learn` hero pictures keep their old colours until step 3, because each one's test checks them.
- The 2027 campaign (banner and top line, until Jan 31) and the link from the Hindi daily page to the 2027 page are kept as they
  are: both are being measured.

## Rejected

- Three looks built on other companies' design guides. The owner wanted one design of the site's own.
- Keeping two Latin faces with Noto Sans Devanagari under them: four families, and Hindi titles in a face that does not match the
  English ones.
- Renaming the tokens now: it would touch every template and many mutation rows for no visible change.
