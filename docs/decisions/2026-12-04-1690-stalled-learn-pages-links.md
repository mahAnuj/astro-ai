# Keep the four stalled /learn pages and link each from indexed articles that already discuss its topic

- **Date:** 2026-12-04
- **PR / issue:** #1690

## Why, measured

Search Console reports four pages as "crawled, currently not indexed":
`pushya-nakshatra`, `santan-prapti-children-in-kundli`, `chandra-moon-in-vedic-astrology` and
`jupiter-remedies`. This change delivers criterion 2 (a verdict per page) and criterion 3 (no new
claim). **Criterion 1 (the owner's "Request indexing" click in Search Console) is not done by this
change** and is the other lever; see "Not determined".

**Thin content is not supported.** Words per `templates/learn/<slug>.html` (tags and Jinja stripped),
measured 2026-12-04: pushya 1203, jupiter-remedies 2228, santan-prapti 3182, chandra 1933, each with
5-6 FAQs and `qa_status` qa-passed. Across 78 articles the 50 indexed pages have a median of 1850
words and the 26 crawled-not-indexed pages 1774; an indexed page goes as low as 585 words
(`11th-lord`) and santan-prapti is the second-longest page that is not indexed. Word count and FAQ
count do not separate indexed from not. The nakshatra family has 8 of 15 pages not indexed
(hasta, swati, uttara-phalguni, punarvasu, pushya, rohini, mrigashira, ashwini) and 7 indexed, all in
the same 1150-1640 word band. "Family near-duplicate template" is a hypothesis that cannot be tested
offline.

**Inbound article links before this change** (registry `related` plus template hrefs, own page
excluded; counted by the same function the new test uses): pushya 2 (punarvasu, which is itself not
indexed, and ashlesha), santan-prapti 0 (only `templates/kundli_landing.html` links it, which is why
the #1175 graph test passed), chandra 9 distinct, jupiter-remedies already 6 template plus 5 related.

| page | verdict | reason |
|---|---|---|
| pushya-nakshatra | KEEP + LINK | 183 impressions, position 7.3, a distinct query; inbound only from siblings, one not indexed |
| santan-prapti-children-in-kundli | KEEP + LINK | 3182 words, no article linked it; distinct query intent, no sibling to merge into |
| chandra-moon-in-vedic-astrology | KEEP + light LINK | already well linked, so links are not the cause; two high-impression indexed sources added |
| jupiter-remedies | KEEP, NO CHANGE | already linked from 6 templates and 5 registry entries; a change here is noise |
| merge any of the four | NONE | each answers a distinct query that held position near 7; a 301 forfeits it |

## What changed

Seven slugs appended last to the `related=` tuple of existing articles (rendered as "Related
reading" by `learn_article_base.html`), in `src/astro_ai/learn_registry.py` only. Each source's
body was grepped first and already discusses the target topic; no prose was added.

| source | adds | source state |
|---|---|---|
| krittika-nakshatra | pushya-nakshatra | indexed; body names Pushya in the yoni/gana pairings |
| chitra-nakshatra | pushya-nakshatra | indexed; body names Pushya in nadi matching |
| guru-jupiter-in-vedic-astrology | santan-prapti-children-in-kundli | indexed; body treats the 5th house and children |
| pitru-dosh | santan-prapti-children-in-kundli | not indexed; body names the 5th house (children) |
| jupiter-remedies | santan-prapti-children-in-kundli | not indexed; body names Jupiter as karaka of children |
| vimshottari-dasha-explained | chandra-moon-in-vedic-astrology | indexed; body starts the dasha from the Moon |
| kundali-matching-ashtakoot-guna-milan | chandra-moon-in-vedic-astrology | indexed; body scores Moon signs |

Distinct article sources after the change (same function): pushya 2 to 4, santan-prapti 0 to 3,
chandra 9 to 11. `last_updated`, `qa_status`, FAQs and every template are untouched: a links-only
change must not stamp a false freshness signal. `tests/test_learn_stalled_four_inbound_links_1690.py`
pins each link on the rendered page, because `related_articles()` silently skips an unknown slug.

Not linked on purpose, because an analyst window is open and a new link would confound the read:
`sade-sati`, `jupiter-in-10th-house-career`, `debilitated-sun-career`,
`7th-lord-placement-marriage-guide`, `planets-in-7th-house-marriage` (#1634), the mangal, shukra and
rahu pages (#1637) and the gochar pages (#1606). `guru-jupiter-in-vedic-astrology` is a #1606 source;
this edit does not touch the gochar-2027 link that issue measures.

Rejected:

- **Merging any of the four into a sibling**: distinct queries at position near 7, and no evidence
  of near-duplication.
- **Lengthening or rewriting the pages**: word count does not separate indexed from not, and new
  copy near astrology needs a `knowledge/*.md` source.
- **In-prose anchors in source bodies**: more copy to review, adjacent to claims (rejected the same
  way in #1606).
- **A `successor` or `hub` registry field, or a base-template block**: one caller.
- **Bumping `last_updated`**: false freshness.
- **noindex or canonical consolidation**: the cause is unknown, and it shrinks a site already losing
  /learn pages.

Tokens: 0 (static registry data).

## Not determined

Why Google declined the four (a quality threshold, family near-duplication or crawl demand) is NOT
established, and this change does not claim that links restore indexing. Whether the pages were ever
indexed, whether a Related-reading block is weighted like in-prose links, and whether the pages
simply await a re-crawl after their recent edits are also unknown; if the last, links change nothing
and the owner's Search Console "Request indexing" click is the lever. That click is invisible in
`/admin/ops` today: `measurements/index-status.json` `request_indexing` (cap 10, ranked by
current-window impressions) does not list the four pages, all of which have zero impressions in the
current window. Ranking a not-indexed row by the larger of current and previous impressions in
`fetch_index_status.py` is a separate change in a different area.

Post-ship metric, not a PR criterion: the four rows read "Submitted and indexed" on a capture on or
after 2026-12-18, and summed impressions for 2027-01-01..28 reach 150 (under 50 is a miss). The
owner's request and these links land in the same window, so a pass is not attributable to links
alone.

corpus: n/a -- navigation links only; each anchor is a page title already in the registry, so no astrological claim is added or changed
