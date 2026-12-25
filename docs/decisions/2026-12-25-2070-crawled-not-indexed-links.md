# Five "Crawled - currently not indexed" /learn pages get in-body links from indexed pages, and nothing else

- **Date:** 2026-12-25
- **PR / issue:** #2070
- **corpus:** n/a -- the change wraps words already in eight learn articles in links and adds three signposting sentences that name a guide; it asserts no astrological rule, so nothing needs a `knowledge/*.md` source.

## Why, measured

`measurements/index-status.json` (generated 2026-12-25T01:28:44Z, GSC URL Inspection) lists five
/learn pages as "Crawled - currently not indexed": `venus-remedies` (last crawl 2026-10-25,
48 impressions), `second-marriage-yoga-kundli` (2026-10-23, 23), `love-vs-arranged-marriage-kundli`
(2026-12-18, 14), `dhana-yoga-wealth-combinations` (2026-10-11, 0) and `ashwini-nakshatra`
(2026-09-18, 0). Google last crawled four of them two to three months ago, so a page edit made
now has not been seen by it.

Three of the five (`dhana-yoga-wealth-combinations`, `second-marriage-yoga-kundli`,
`love-vs-arranged-marriage-kundli`) already had in-body links, but from pages that are
themselves not indexed (`2nd-lord-placement-wealth-guide`, `11th-lord-placement-gains-guide`,
`7th-lord-placement-marriage-guide`, `planets-in-7th-house-marriage`). `venus-remedies` and
`ashwini-nakshatra` had no template link at all. The change adds a link from two or three
indexed, ranking pages to each target (11 links in 8 templates), by wrapping a phrase already in
the text, or adding one pointer sentence that names a guide and states no rule. No new
astrological claim, no new class, no CSS rebuild.

**Not changed:** titles, H1s and meta descriptions. Title and meta rewrites on ranking /learn
pages have repeatedly missed their metric in `measurements/` (for example #311, scored
INCONCLUSIVE on 2026-10-21). The architect's count of eight misses was taken from `lessons.md`; I
did not re-count it.

**Links alone may not be the lever.** The lever most likely to move a "crawled, not indexed"
page is a re-crawl, and that is the owner's Search Console "Request indexing". The
`request_indexing` list in `index-status.json` names only `ashwini-nakshatra` and
`dhana-yoga-wealth-combinations`; the other three are not on it and the owner should add them by
hand after this ships.

## Falsifier

If all five pages are still "Crawled - currently not indexed" 28 days after this ships and after
a request for indexing on each, the links did not help and this is not a linking problem; the
next step is the pages' content, not more links. If any has moved to "Submitted and indexed",
note whether it was requested, since the two causes cannot be separated.

## What pins it

`tests/test_learn_indexing_links_2070.py` renders each pinned source through the app and asserts
the target is among its body links (nav, header and footer excluded), that every target has at
least two, and that none of the sources is one of the three not-indexed pages.
