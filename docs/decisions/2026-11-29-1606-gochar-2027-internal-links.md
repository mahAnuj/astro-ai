# Link the gochar-2027 page from the transit pages that already rank, and from the 2026 hero

- **Date:** 2026-11-29
- **PR / issue:** #1606

## Why, measured

`/learn/gochar-2027-planetary-transits/` had one inbound link on the site, a sentence deep in
the gochar-2026 body, while the pages that already rank for Saturn and Jupiter transit
queries linked to it zero times (0/0/0/1, counted by curl on production 2026-11-29).

Two mechanisms, both reusing what exists:

- **`{% block hero_extra %}` in `learn_article_base.html`**, empty by default, placed inside the
  hero above the `<h1>`. Only `gochar-2026-planetary-transits.html` fills it, with a one-line
  "2027 edition: Gochar 2027" pointer, so the successor page is on the first screen rather than
  under the fold at 375px. Every other article renders byte-identically (`/learn/sade-sati/`
  and `/learn/career-during-sade-sati/` were rendered through TestClient before and after and
  compared with `cmp`). The block sits on the same line as its comment so an empty block
  emits no whitespace.
- **`related=` in the registry** for four pages that already carry search impressions:
  `career-during-sade-sati` (1,390 impressions, position 5.3), `saturn-in-10th-house-career`
  (642), `rahu-in-vedic-astrology` (328), `guru-jupiter-in-vedic-astrology` (247). The slug is
  appended last; the anchor is the target's own title, so no new copy is written.

Deliberately NOT linked: `sade-sati`, `jupiter-in-10th-house-career`, `debilitated-sun-career`.
Each has an analyst window open (closing 2026-12-04, 12-14 and 12-17); a new inbound link would
confound the before/after read. `tests/test_gochar_2027_inbound_links.py` pins the exclusion
and says to delete that test once the windows close.

Rejected:

- **A `successor` field on the registry**: a second table with one caller.
- **A body-only callout on the 2026 page**: below the fold at 375px, which is where most
  readers are.
- **A per-slug conditional in the base template**: puts one article's content in shared
  markup; the block keeps the base generic.
- **In-prose links in the four pages**: more copy to review, and prose near a transit claim
  risks stating a rule the corpus does not source.
- **The dasha pages as link sources**: they are not transit pages.

Tokens: 0 (static markup and registry data).

Not determined: whether the pointer is above the fold in a real browser at 375px (the test
pins its DOM order, `<header` < link < `<h1`, which is a proxy), and whether Google weights
a Related-reading block like in-prose links.

corpus: n/a -- navigation links only; the anchor text is a page title and the pointer names only the page and year, so no astrological claim is added or changed
