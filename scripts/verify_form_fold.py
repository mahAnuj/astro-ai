#!/usr/bin/env python
"""Gate: on every page whose job is a form, the form and its button are on the first screen.

The owner's rule, 2026-12-29: "Make sure form remains above the fold". A visitor on a small phone or a laptop must see the
whole form, down to its button, without scrolling, in both languages. This opens each page in a real browser and measures.

What counts as "on the first screen"
------------------------------------
The bottom of the form's submit button, measured from the top of the page, against the height of the window LESS the fixed
bottom bar where that bar is showing. The top of the page includes everything that really stands above the form: the header,
the panchang band and, while it runs, the line that points to the year's rashifal. Nothing may have scrolled or taken the
focus by the time the page settles: a field with autofocus opens the keyboard on a phone and hides half the page.

The app is started here, on a free port, with place lookup replaced by a fixed answer, so the check needs no key and no
network except the web fonts. If the fonts did not arrive the text is a different size and nothing can be concluded: exit 2.

Exit 0 pass, 1 a form is below the first screen, 2 could not verify (which is not a pass).
"""

from __future__ import annotations

import socket
import sys
import threading
import time
import urllib.request

# (path, the form's selector, sign in with a saved chart first?)
PAGES = (
    ("/", "#kundli-form", False),
    ("/kundli", "#kundli-form", False),
    ("/matching", "#matching-form", False),
    ("/numerology", 'form[data-tool="numerology"]', False),
    ("/ask", 'form[data-tool="ask"]', True),
    ("/panchang", 'form[action$="/panchang"]', False),   # the city box; it posts to /hi/panchang on the Hindi page
    ("/muhurat", 'form[data-tool="muhurat"]', False),
    ("/manglik-check", 'form[data-tool="manglik"]', False),
    ("/sade-sati-check", 'form[data-tool="sade_sati"]', False),
    ("/moon-sign", 'form[data-tool="moon_sign"]', False),
    ("/kaal-sarp-check", 'form[data-tool="kaal_sarp"]', False),
    ("/numerology/compatibility", 'form[action="/numerology/compatibility"]', False),
)
# Small and common phones as the page sees them, then the two laptops with the least height left once a browser's own bars
# are taken off, then an ordinary computer.
SCREENS = ((360, 640), (375, 667), (390, 844), (1280, 640), (1366, 641), (1440, 800))
LANGS = ("en", "hi")
CHART = "name=Asha&birth_date=1990-05-14&birth_time=06%3A20&birth_place=Mumbai"

MEASURE = """(selector) => {
  const form = document.querySelector(selector);
  if (!form) return {error: 'no form ' + selector};
  const seen = el => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const button = [...form.querySelectorAll('button[type=submit]')].filter(seen)[0];
  if (!button) return {error: 'no visible submit button in ' + selector};
  const bar = document.getElementById('mobile-tab-bar');
  const barTop = bar && seen(bar) ? bar.getBoundingClientRect().top : innerHeight;
  const small = [...form.querySelectorAll('input, textarea, button')].filter(seen)
    .filter(el => !['radio', 'checkbox', 'hidden'].includes(el.type) && el.getBoundingClientRect().height < 43.5).map(el => el.name || el.type);
  return {
    top: Math.round(form.getBoundingClientRect().top + scrollY), bottom: Math.round(button.getBoundingClientRect().bottom + scrollY),
    fold: Math.round(Math.min(barTop, innerHeight)), focus: document.activeElement && document.activeElement !== document.body
      ? document.activeElement.name || document.activeElement.tagName : '', scrolled: Math.round(scrollY),
    wide: document.documentElement.scrollWidth > innerWidth + 1, small,
    fonts: ['Hind', 'Eczar'].every(n => [...document.fonts].some(f => f.family.includes(n) && f.status === 'loaded')),
  };
}"""


def judge(m: dict) -> list[str]:
    """What is wrong with one measurement. Empty means the form is on the first screen."""
    if m.get("error"):
        return [m["error"]]
    out = []
    if m["bottom"] > m["fold"]:
        out.append(f"the button ends at {m['bottom']}px and the first screen at {m['fold']}px: {m['bottom'] - m['fold']}px too low")
    if m["focus"]:
        out.append(f"the page took the focus by itself ({m['focus']}): that opens the keyboard on a phone")
    if m["scrolled"]:
        out.append(f"the page scrolled itself by {m['scrolled']}px")
    if m["wide"]:
        out.append("the page is wider than the screen")
    if m["small"]:
        out.append(f"fields or buttons under 44px tall: {', '.join(m['small'])}")
    return out


def serve() -> str:
    """Start the app on a free port in this process and return its address."""
    import os

    os.environ.setdefault("OPENAI_API_KEY", "not-used")
    import uvicorn

    from astro_ai import chart

    chart.geocode_place = lambda place: (19.076, 72.8777, "Asia/Kolkata")
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    server = uvicorn.Server(uvicorn.Config("astro_ai.main:app", host="127.0.0.1", port=port, log_level="error"))
    threading.Thread(target=server.run, daemon=True).start()
    url = f"http://127.0.0.1:{port}"
    for _ in range(120):
        try:
            with urllib.request.urlopen(url + "/health", timeout=2):
                return url
        except OSError:
            time.sleep(0.5)
    raise RuntimeError("the app did not start")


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

    failures, no_fonts = [], 0
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for lang in LANGS:
            for width, height in SCREENS:
                phone = width < 768
                ctx = browser.new_context(viewport={"width": width, "height": height}, is_mobile=phone, has_touch=phone)
                page = ctx.new_page()
                page.goto(f"{url}/?lang={lang}", wait_until="domcontentloaded")
                for path, selector, with_chart in PAGES:
                    if with_chart:
                        ctx.request.post(url + "/reading", data=CHART, max_redirects=0,
                                         headers={"content-type": "application/x-www-form-urlencoded"})
                    page.goto(f"{url}{path}?lang={lang}", wait_until="load")
                    page.evaluate("document.fonts.ready")
                    m = page.evaluate(MEASURE, selector)
                    no_fonts += not m.get("fonts", True)
                    wrong = judge(m)
                    room = "" if m.get("error") else f"button ends {m['bottom']}, first screen {m['fold']}"
                    print(f"  {'FAIL' if wrong else 'ok  '} {lang} {width}x{height} {path:12} {room}")
                    failures += [f"{lang} {width}x{height} {path}: {w}" for w in wrong]
                ctx.close()
        browser.close()

    if no_fonts and not failures:
        print("COULD NOT VERIFY: the pages were measured without their web fonts.")
        return 2
    if failures:
        print("\nFAIL")
        for f in failures:
            print(f"  - {f}")
        return 1
    print(f"\nPASS: {len(PAGES)} forms on the first screen of {len(SCREENS)} screens in {len(LANGS)} languages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
