"""#2228 -- does GA4's own history `page_view` still carry a visitor's question or place?

MANUAL. Needs network (it loads the real gtag.js), Playwright and a Chromium. Not a gate and
not wired into pr-gates: GA4 is Google's code, a Node stub cannot show what it does, and a
gate that needs the network is a gate that flakes. tests/test_analytics_ask_location.py pins
what OUR file does; this script shows what the real gtag.js then SENDS.

    uv run --no-project --with playwright python scripts/repro_ga4_history_pageview.py
    CHROMIUM=/usr/bin/chromium  (default) selects the browser binary.

It serves static/analytics.js and htmx from a localhost server, with a sentinel as the
question and the place, and drives: a full load of /ask?q=SENTINEL; a boosted POST /ask
-> /ask?q=SENTINEL; a boosted click to /panchang?city=SENTINEL; and click, back, forward.
For each it prints every GA4 hit the page tried to send (en, whether the sentinel is in
dl/dr, dl, dr, dt). Nothing is delivered: every collect request is ABORTED in the browser
before it leaves, and the script REFUSES TO RUN (exit 2) if a request to anything other
than localhost or the gtag/js script is let through, and exits 1 if a boosted
navigation's hit was SENT=True. It uses the production stream id only because gtag.js
needs a real one to enable its enhanced measurement; no event reaches the property.

RESIDUAL, expected and printed: on back/forward GA4's own native popstate page_view still
fires despite `send_page_view: false` and carries the real URL, so `click+back+fwd` shows
SENT=True rows with a dirty dl. No code lever removes it; the guaranteed fix is GA4's
Redact data -> URL query parameter keys (q, city, email, token), an owner step in the GA4
console (ARCHITECTURE.md, #2228).
"""
import asyncio, http.server, os, sys, threading, urllib.parse
from pathlib import Path

from playwright.async_api import async_playwright

STATIC = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "static"
GID = "G-YFBCN0PP8C"
S = "ZZSENTINEL"
CHROMIUM = os.environ.get("CHROMIUM", "/usr/bin/chromium")


def page(title, body):
    return f"""<!doctype html><html><head><title>{title}</title>
<script>window.BHAGYA_ANALYTICS_CONFIG={{ga4:"{GID}"}};</script>
<script src="/static/js/htmx-2.0.4.min.js" defer></script>
<script src="/static/analytics.js" defer></script></head>
<body hx-boost="true"><a id=pan href="/panchang?city={S}">p</a><a id=home href="/panchang">h</a>{body}</body></html>"""


class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        if u.path.startswith("/static/"):
            f = (STATIC / u.path[len("/static/"):]).resolve()
            if STATIC not in f.parents or not f.is_file():
                self.send_response(404); self.end_headers(); return
            self.send_response(200); self.send_header("content-type", "application/javascript")
            self.end_headers(); self.wfile.write(f.read_bytes()); return
        form = ('<form id=f method=post action=/ask><input name=q value=%s>'
                '<button id=go>go</button></form>' % S)
        self.send_response(200); self.send_header("content-type", "text/html"); self.end_headers()
        self.wfile.write(page(u.path, form + "<div>" + u.path + "</div>").encode())

    def do_POST(self):
        n = int(self.headers.get("content-length", 0))
        q = urllib.parse.parse_qs(self.rfile.read(n).decode()).get("q", [""])[0]
        self.send_response(303); self.send_header("Location", "/ask?q=" + urllib.parse.quote(q))
        self.end_headers()


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
BASE = f"http://127.0.0.1:{srv.server_address[1]}"
threading.Thread(target=srv.serve_forever, daemon=True).start()
LEAKED = []     # requests that reached the network and were neither local nor gtag/js


async def run(name, drive):
    hits = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROMIUM, args=["--no-sandbox"])
        ctx = await b.new_context(service_workers="block")

        async def route(r):
            u = r.request.url
            if u.startswith(BASE) or u.startswith("https://www.googletagmanager.com/gtag/js"):
                await r.continue_(); return
            if "/collect" in u:
                qs = urllib.parse.parse_qs(urllib.parse.urlparse(u).query)
                lines = [l for l in (r.request.post_data or "").split("\n") if l.strip()]
                for rec in ([{**qs, **urllib.parse.parse_qs(l)} for l in lines] or [qs]):
                    g = lambda k: rec.get(k, [""])[0]
                    hits.append((g("en"), g("dl"), g("dr"), g("dt")))
            await r.abort()           # default-deny: collect AND anything unexpected

        await ctx.route("**/*", route)
        pg = await ctx.new_page()
        pg.on("requestfinished", lambda rq: None if rq.url.startswith(
            (BASE, "https://www.googletagmanager.com/gtag/js")) else LEAKED.append(rq.url))
        await drive(pg)
        await pg.wait_for_timeout(3500)
        await b.close()
    print("==", name)
    bad = False
    for en, dl, dr, dt in hits:
        sent = S in dl + dr
        bad = bad or sent
        print("  en=%-14s SENT=%-5s dl=%s dr=%s dt=%s" % (en, sent, dl, dr, dt))
    return bad


async def d_full(pg):
    await pg.goto(BASE + "/ask?q=" + S); await pg.wait_for_timeout(2500)


async def d_post(pg):
    await pg.goto(BASE + "/ask"); await pg.wait_for_timeout(2500)
    await pg.click("#go"); await pg.wait_for_timeout(2000)


async def d_click(pg):
    await pg.goto(BASE + "/ask"); await pg.wait_for_timeout(2500)
    await pg.click("#pan"); await pg.wait_for_timeout(2000)


async def d_back(pg):
    await pg.goto(BASE + "/ask"); await pg.wait_for_timeout(2000)
    await pg.click("#pan"); await pg.wait_for_timeout(1500)
    await pg.go_back(); await pg.wait_for_timeout(1500)
    await pg.go_forward(); await pg.wait_for_timeout(1500)


async def main():
    must_be_clean = [("full load /ask?q", d_full), ("boosted POST /ask", d_post),
                     ("boosted click /panchang?city", d_click)]
    dirty = [n for n, d in must_be_clean if await run(n, d)]
    print("== (residual, expected) click+back+fwd: native popstate page_view may be SENT=True")
    await run("click+back+fwd", d_back)
    if LEAKED:
        print("REFUSED: a request left the sandbox:", LEAKED); return 2
    if dirty:
        print("FAIL: sentinel reached a hit in:", dirty); return 1
    return 0


sys.exit(asyncio.run(main()))
