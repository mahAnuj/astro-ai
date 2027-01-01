#!/usr/bin/env python
"""Gate: on a page laid out in two columns, no column stands empty while the one beside it goes on.

Owner, 2026-12-30, with a picture of the home page: "also check how is hero section having this empty space, so the layout has
some issue". The left half of the hero ended 700px above the right half, but only for a visitor with saved charts, and every
check had looked at the page as a new visitor sees it. So this opens the pages in a real browser as each kind of visitor.

What is measured
----------------
Every grid on the page that stands at least 420px tall with two or three columns, each 240px wide or more, and at most four
blocks in it. (More blocks than that is a list of cards, whose last row may be short, or an article with its meanings in the
margin: there a gap is not a fault.) For each column: the longest stretch, from the top of the grid to its end, with nothing a
reader sees in it (text, picture, field or button). A box's background is not something to read, so a tall empty card counts as
empty. More than LIMIT px is a fault.

The app is started by verify_form_fold.serve(), with a fixed text in place of the language model, so no key is needed.
Exit 0 pass, 1 a column stands empty, 2 could not verify (which is not a pass).
"""

from __future__ import annotations

import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_form_fold import serve  # noqa: E402

# The reported hole was about 700px. Below this, two texts of different length simply end at different places.
LIMIT = 280
# From the width where a page first has two columns, to a wide computer.
SCREENS = ((768, 1024), (1024, 768), (1280, 720), (1440, 900), (1920, 1080))
LANGS = ("en", "hi")
CAMPAIGN_OVER = "the 2027 campaign over"
# (what it is, saved charts, path)
VIEWS = (
    ("home, no chart", 0, "/"),
    ("home, 1 chart", 1, "/"),
    ("home, 3 charts", 3, "/"),
    ("home, 9 charts", 9, "/"),      # the tallest box: the longest list and still the form to add one more
    ("home, 10 charts", 10, "/"),    # the most a visitor can save: the form gives way to one line
    ("kundli form", 0, "/kundli"),
    ("kundli", 1, "/kundli"),
    ("dasha", 1, "/dasha"),
    ("ask", 1, "/ask"),
    ("matching form", 0, "/matching"),
    ("numerology form", 0, "/numerology"),
    ("panchang", 0, "/panchang"),
    ("one sign's rashifal", 0, "/rashifal/leo"),
    ("rashifal 2027", 0, "/rashifal/2027"),
    ("festivals", 0, "/festivals"),
    ("learn", 0, "/learn/"),
    ("an article", 0, "/learn/sade-sati/"),
)
AFTER_CAMPAIGN = (("home, no chart", 0, "/"), ("home, 1 chart", 1, "/"), ("home, 9 charts", 9, "/"))
READING = "\n\n".join(f"## {h}\n" + "A steady day for measured work and a calm word at home. " * 24
                      for h in ("Personality", "Work", "Money", "Home"))
# In the language asked for: a rashifal in the other one is refused and its page is an error (2027-01-01).
READING_HI = "\n\n".join(f"## {h}\n" + "आज का दिन काम के लिए अच्छा है और घर में शांति रहेगी। " * 28
                         for h in ("स्वभाव", "काम", "पैसा", "घर"))

# What is judged is the page once it stands still. The four tiles on a kundli fade in from opacity 0 in their first 600ms, and a
# busy runner measured one in that moment as an empty column (2026-12-30, #2396). Endless animations have no end to jump to.
STAND_STILL = """() => document.getAnimations().forEach(a => {
  if (Number.isFinite(a.effect.getComputedTiming().endTime)) a.finish();
})"""

MEASURE = """() => {
  const root = document.querySelector('main') || document.body, found = [];
  const seen = el => el.checkVisibility({opacityProperty: true, visibilityProperty: true});
  const decoration = el => el.closest('[aria-hidden=true]') && getComputedStyle(el.closest('[aria-hidden=true]')).position === 'absolute';
  const clip = (el, r) => { const box = el.closest('.overflow-y-auto'); if (!box) return r;
    const b = box.getBoundingClientRect(); return {left: r.left, right: r.right, top: Math.max(r.top, b.top), bottom: Math.min(r.bottom, b.bottom)}; };
  for (const grid of root.querySelectorAll('*')) {
    const style = getComputedStyle(grid);
    if (style.display !== 'grid' || !seen(grid)) continue;
    const widths = style.gridTemplateColumns.split(' ').map(parseFloat);
    if (widths.length < 2 || widths.length > 3 || widths.some(w => !(w >= 240))) continue;
    if ([...grid.children].filter(seen).length > 4) continue;
    const box = grid.getBoundingClientRect(), top = box.top + parseFloat(style.paddingTop), end = box.bottom - parseFloat(style.paddingBottom);
    if (end - top < 420) continue;
    const rects = [];
    const walk = document.createTreeWalker(grid, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT);
    // The sky counts by its box ([data-sky], [role=img]): its canvas arrives later and is hidden from screen readers.
    for (let n = walk.nextNode(); n; n = walk.nextNode()) {
      const el = n.nodeType === 3 ? n.parentElement : n;
      if (n.nodeType === 3 ? !n.data.trim() : !el.matches('img, svg, [data-sky], [role=img], input:not([type=hidden]), select, textarea, button')) continue;
      if (!seen(el) || decoration(el)) continue;
      const range = document.createRange(); range.selectNode(n);
      for (const r of n.nodeType === 3 ? range.getClientRects() : [el.getBoundingClientRect()])
        if (r.width > 1 && r.height > 1) { const c = clip(el, r); if (c.bottom > c.top) rects.push(c); }
    }
    let left = box.left + parseFloat(style.paddingLeft);
    widths.forEach((w, i) => {
      const mine = rects.filter(r => r.left < left + w && r.right > left).sort((a, b) => a.top - b.top);
      let at = top, worst = 0, from = top;
      for (const r of [...mine, {top: end, bottom: end}]) { if (r.top - at > worst) { worst = r.top - at; from = at; } at = Math.max(at, r.bottom); }
      found.push({column: i + 1, columns: widths.length, empty: Math.round(worst), from: Math.round(from + scrollY), tall: Math.round(end - top),
                  grid: (grid.id ? '#' + grid.id : grid.className.toString().slice(0, 60))});
      left += w + (parseFloat(style.columnGap) || 0);
    });
  }
  return found;
}"""


def judge(found: list[dict]) -> list[str]:
    """What is wrong with the columns of one page. Empty means every column is filled to its end."""
    return [f"column {f['column']} of {f['columns']} has nothing in it for {f['empty']}px from {f['from']}px down ({f['grid']}, {f['tall']}px tall)"
            for f in found if f["empty"] > LIMIT]


def main() -> int:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("COULD NOT VERIFY: playwright is not installed.")
        return 2
    try:
        url = serve()
    except Exception as exc:
        print(f"COULD NOT VERIFY: {exc}")
        return 2
    from astro_ai import llm
    from astro_ai.routes import home

    llm.providers.chat = lambda messages, **k: (
        READING_HI if "entirely in Hindi" in messages[0]["content"] else READING)
    last_day = home.RASHIFAL_2027_CAMPAIGN_LAST_DAY
    failures, worst, unread = [], {}, []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for lang in LANGS:
            for width, height in SCREENS:
                for note, views in (("", VIEWS), (CAMPAIGN_OVER, AFTER_CAMPAIGN)):
                    home.RASHIFAL_2027_CAMPAIGN_LAST_DAY = datetime.date(2000, 1, 1) if note else last_day
                    for charts in sorted({v[1] for v in views}):
                        ctx = browser.new_context(viewport={"width": width, "height": height})
                        page = ctx.new_page()
                        page.goto(f"{url}/?lang={lang}", wait_until="domcontentloaded")
                        for n in range(charts):
                            ctx.request.post(url + "/reading", max_redirects=0, data=f"name=Asha+{n}&birth_date=1990-05-{n + 1:02d}&birth_time=06%3A20&birth_place=Mumbai",
                                             headers={"content-type": "application/x-www-form-urlencoded"})
                        for what, count, path in views:
                            if count != charts:
                                continue
                            where = f"{lang} {width}px {what}{', ' + note if note else ''}"
                            answer = page.goto(f"{url}{path}?lang={lang}", wait_until="load")
                            if answer.status != 200:
                                unread.append(f"{where}: {answer.status}")
                                continue
                            page.evaluate("document.fonts.ready")
                            page.evaluate(STAND_STILL)
                            found = page.evaluate(MEASURE)
                            failures += [f"{where}: {w}" for w in judge(found)]
                            for f in found:
                                key = (what + (", " + note if note else ""), f["column"], f["grid"])
                                worst[key] = max(worst.get(key, (0, "")), (f["empty"], f"{lang} {width}px"))
                        ctx.close()
        browser.close()

    for f in failures:
        print(f"  - {f}")
    print("The longest empty stretch of each column, worst first:")
    for (what, column, grid), (empty, where) in sorted(worst.items(), key=lambda kv: -kv[1][0])[:20]:
        print(f"  {empty}px  {what}, column {column}, at {where} ({grid.split(' max-w')[0][:44]})")
    if failures:
        print(f"FAIL: {len(failures)} columns stand empty for more than {LIMIT}px")
        return 1
    if unread:
        print("COULD NOT VERIFY: " + "; ".join(unread[:6]))
        return 2
    print(f"\nPASS: no column empty for more than {LIMIT}px on {len(VIEWS) + len(AFTER_CAMPAIGN)} views, {len(SCREENS)} widths, {len(LANGS)} languages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
