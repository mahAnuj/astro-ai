# The kundli page shows where the chart comes from, and any house can be pressed

- **Date:** 2026-12-29
- **PR / issue:** the PR that adds this file (step 5 of 8 of the new look). No issue: the owner asked in chat.

## Why, measured

The owner asked for *"cool images of rashis, planets, etc. , cool 3d animations etc."* and a page that *"helps in easy understanding of
the concepts"*, and approved the drawing on 2026-12-29. None of the seven rival sites read for the design shows how the square chart
comes from the sky, or says what a house stands for beside the chart itself.

- **The sky that folds.** One canvas draws the birth sky, turns it so the rising sign is on top, and folds the ring into the square
  chart. The positions are the chart's own (`chart_view.sky`), and a test holds each planet to the sign the chart prints. Nothing moves until
  a button is pressed, and a visitor who asked for less motion gets the end picture at once. It uses the file and the two pictures the
  home page already loads. No library.
- **Press any house**, on the chart or on the numbers under it: what the house stands for, its sign, its ruler and where the ruler
  stands, and the planets in it. The short lists are the "Governs" lines of `knowledge/houses.md` and the karaka table of
  `knowledge/grahas.md` section 3. They restate; they join nothing into a judgement and promise nothing.
- Hard words were left out of the short lists on purpose (longevity, enemies, illness): the eighth house reads "sudden turns, hidden
  things, inheritance and your partner's family".
- **The nine planets are rows**, with every value the folded table had. The table was closed by default and few would have opened it.
- A yoga's source is always on the page. It used to appear only under a mouse pointer, so nobody on a phone ever saw it.

## Rejected

- Our own sentence for each planet in each house ("your mind settles when..."), as the sample picture had. That is 108 readings with no
  source for each. The written reading below already does this work under its own checks.
- Making the fold play by itself: it would move beside text a reader is reading.
