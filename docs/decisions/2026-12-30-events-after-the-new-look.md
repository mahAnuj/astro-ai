# After the new look: every event still fires, and the home page and a finished kundli count where a reader goes next

- **Date:** 2026-12-30
- **PR / issue:** this PR

## Why, measured

The owner, 2026-12-30: *"as we have updated the design of website but analytics were added before that, make sure the
events created are still valid or needs to be updated"*. The new look went live in eight steps between 2026-12-29 19:38
and 2026-12-30 02:45 UTC (PRs 2363 to 2384), then a layout fix at 05:03 (2386).

Checked on the live site on 2026-12-30, with analytics.js recording and nothing sent: every link of 20 pages clicked at 390
and 1280 pixels, English and Hindi; the nine tool forms submitted; the language menu; the email box opened by the visit
counter, by its button and at the end of a 2027 story, closed, refused, cut off and accepted; the sign-in box; feedback;
and moves between pages without a reload.

- **Nothing broke.** Each of the 22 events fired once and only once with the right values. Compared step by step, no
  template lost an attribute an event needs, so there is no stretch of 2026-12-29 or 30 in which an event was missing.
- **`cta_click` said something false about the home page.** The new home page (live 20:37 UTC on the 29th) marked its
  twelve coins and the 2027 campaign with `data-cta` and none of its other links, so they alone appeared to be used. What a
  reader opens after a kundli was in no figure.

## The decision

`cta_click` counts a link to any other page of ours from `/` and from `/kundli`, as it has from the rashifal pages since
2026-12-28. The same event and the same two parameters, so nothing has to be set up in GA4. The menu, tab bar and footer
still never count, a chart's address is never sent, and the kundli's snapshot link stays a `share`.

**Not added:** events for the sky, the houses of the kundli, turning a coin or the Moon's slider. Nobody has a decision that
waits on them, and each would cost a name in GA4 that has to be kept true.

## Reading the figures

| From (UTC) | What changed in `cta_click` |
|---|---|
| 2026-12-26 | the 2027 campaign's links on the home page start to count |
| 2026-12-28 | every link onward from a rashifal page |
| 2026-12-29 20:37 | the twelve coins on the home page |
| 2026-12-30, when this PR is live | every link onward from the home page and a finished kundli |

So compare it by `from_path`, never by its total. `scroll` is GA4's own (90% of the page's height), and every page's height
changed with the new look: do not compare it across 2026-12-29.

## So it cannot happen quietly

`tests/test_every_event_keeps_its_element.py` holds a closed list: each event names the test that fails when a page loses what
sends it, and an event without one fails.

## Tokens

0. No model call.

## A tool's Hindi address is the same tool

Kundli, matching, panchang and the home page are about to get addresses under `/hi`. The list of tools a Learn reader can move to, and the
email box's two lists (pages that show interest, forms it must not cover), knew only the English ones, so on that day the clicks would have
gone uncounted and the box would have opened over a form. All three now read `/hi/<tool>` as the tool. `to_path` keeps the address clicked.
