# At 768px and below the /admin/ops rail is one sticky top bar with a `<details>` menu button, not a static strip of icons

- **Date:** 2026-12-19
- **PR / issue:** #1484 (refs #1133 slice 1). Supersedes, for the 375px layout only, the icon strip described in `2026-12-12-ops-agents-scorecard.md` (the "#1484: deferred" bullet) and in the CSS comment `#1133 slice 1` wrote.
- corpus: n/a -- documentation, no astrological rule

## Decision

- Owner checklist, #1133, 2026-11-17: *"At <= 768px it collapses to icons; at 375px it becomes a top drawer with a menu button. The header and the range picker stay sticky."* Until now the rail at 375px was a static strip of seven 44px icon links that scrolled away with the page. Spec section 183 allows "a disclosure menu or a horizontally scrollable strip"; the owner's words ask for the first, so that is built.
- `src/astro_ai/templates/admin_ops.html`: the rail (`.rail`) is `position:sticky;top:0;z-index:30` at 768px and below. It holds a `<details class="rail-menu">` (summary: three-line icon, the word Menu, the current tab's name) and the health block, now a dot and one word (the detail line is hidden at that width; the state is still a dot AND a word, never colour alone). Opening the menu drops a drawer of the seven tabs over the content, each with its visible label, `min-height:44px`.
- **The menu is a second `<nav aria-label="Ops sections menu">`, not the desktop `<nav>` made collapsible.** Both loop the same `tab_links`. The desktop nav is `display:none` at 768px and below; the menu is `display:none` above it, so each is out of the accessibility tree at the other's width (no duplicated landmark in either). The desktop markup is byte-identical, and measured identical at 1280px.
- No script. `<details>` is native, keyboard-operable (Enter and Space on the summary) and works with JS off, like the page's other disclosures (`q-fold`, `dtable`).
- z-index 30 stays under the drill-down scrim (40) and sheet (41), and over `.dtip` (5), so the sheet still covers the bar.
- 0 LLM tokens. No new colour token, no `app.css` change (this page is not a Tailwind file).

## Two readings the checklist needed

- **"The header" is read as the menu bar**, not `header.top`. `header.top` (brand, next-cycle line, "admin" link) is about 146px tall at 375px wide, measured. Making it and the bar sticky would pin 207px, a quarter of an 812px viewport, to show something the visitor has already read. `header.top` stays where it was.
- **"The range picker" is out of scope.** There is no global range picker in the header. The window chips and day picker (`.winsel`, `.daypick`) are per-panel controls inside the panels that use them. Making them sticky is a different change with a different owner decision.

## Rejected

- **A sticky strip only (the spec's other option).** Smaller, but the owner asked for a menu button, and seven icons with no visible label is the weaker target at 375px.
- **One `<nav>` forced open on desktop with `::details-content`.** The CSS needed to keep a `<details>` open and visible at a breakpoint is not supported in older browsers; where it fails the desktop rail would vanish.
- **A JS or checkbox-hack hamburger.** The page already ships a script, but a disclosure needs none, and the checkbox hack puts a hidden input in the tab order.
- **A sticky `header.top`.** See the first reading above.
- **The health block inside the drawer.** It would hide the one signal that says something is wrong until the visitor opens a menu.
- **A shared Jinja macro for the two link loops.** Two uses, 5 lines each; a macro would add an indirection to a file with 3,500 lines of it.

## Measured

Headless Chromium (`/usr/bin/chromium`, Playwright), 375x812 and 1280x800, light and dark, `?tab=overview` and `?tab=agents`:

- `document.documentElement.scrollWidth` 375 at 375px and 1280 at 1280px, with the menu open and closed.
- Scrolled 1500px at 375px: `.rail` top 0, and `elementFromPoint(20,20)` is inside it. The rail is 61px tall.
- Menu open: seven links, each 44px high, visible labels, the drawer top equal to the rail bottom (61px), overlaying the content (no reflow).
- At 1280px: `.rail-menu` is `display:none`; the rail's, its items', the health block's and the content's bounding boxes, the nav's computed styles and the nav's `outerHTML` are all equal to the same page rendered from `main`.

## Known limits

- **Escape does not close the drawer.** `<details>` has no such behaviour and adding it needs script. The summary toggles it, and choosing a tab reloads the page with the menu closed.
- **Not verified on iOS Safari or a real touch device.** Only Chromium. `position:sticky` and `<details>` are both long supported there, but it was not looked at.
- Gates that cannot see this: `scripts/verify_contrast.py` Gate 6 reads the tokens, not the layout; the sticky bar, the overlay and the 44px targets are visible only in a browser. `tests/test_ops_tab_shell.py` pins the markup and the CSS text, not the rendering.
