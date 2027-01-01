#!/usr/bin/env python3
"""Gate: the published Hindi URLs (hindi_pages.HINDI_PUBLISHED: 18 since 2026-12-30) actually render Hindi — #124.

WHY NOTHING ELSE COVERS THIS

Eight QA rounds on #124 found English leaking onto Hindi pages five separate
times, and every one was found by a human reading a rendered page. Nothing in
the tree reads a rendered page:

  * `verify_english_surface.py` deliberately records NO body — it pins titles,
    canonicals and redirects on ENGLISH URLs. It structurally cannot see a
    Hindi leak.
  * `verify_lang_switch_browser.py` reads `<html lang>` and the root
    font-size. It says the document CLAIMS Hindi, not that it IS Hindi.
  * `tests/test_hindi_urls.py` asserts the `<title>` has >= 10 Devanagari
    characters. One element, on one page.
  * `test_i18n_symmetry.py` says a translation EXISTS and that no key is
    wholly unused. It cannot see a single lost call site for a key that is
    still used elsewhere — QA demonstrated exactly that: replacing one
    `t(lang, 'nav_rashifal_link')` with an English literal left all 194 tests
    green and put a live English string on 13 indexed Hindi URLs.

So: a count tells you a construct is still present; only a render tells you
the reader gets Hindi. This gate renders.

WHAT IT ENFORCES, per published Hindi URL

  1. No ENGLISH SENTINEL in <main>. The sentinels are the English strings this
     issue actually shipped by accident — "zodiac silhouette", "All 12 rashis",
     "Full birth chart", "Back to the form" — plus a generic sweep for runs of
     ASCII words long enough to be prose rather than a brand name or a
     technical term.
  2. A Devanagari FLOOR over <main>'s text, per page type — see FLOORS. The
     floor stops a page getting worse; it does not certify one as finished.
     A 503 is held to DEGRADED_FLOOR instead (#433).

ALLOWED English, deliberately: "Shubh Bhagya", the sign names in parentheses
(`मेष (Aries)` is the intended bilingual form), "WhatsApp", "Lahiri", and anything
inside <script>. What sits outside <main> is not read here: the footer and the bottom
tab bar (tests/test_hindi_shared_parts.py) and the sign-in and install pop-ups
(tests/test_last_english_parts_in_hindi.py), all Hindi since 2026-12-26.

LOCAL BLINDNESS, stated because it is the same trap verify_english_surface.py
fell into: the 12 rashi URLs 503 on a dev box, because the .env default model
is decommissioned, so their <main> is the degraded card and this gate cannot
see a reverted block in the real body. Bite-tested and confirmed — reverting
`rashifal_kundli_desc` to English still PASSES here.

So this gate's real coverage locally is the HUB plus the sentinel sweep on all
13. The rashi pages' rendered body is covered by
`tests/test_hindi_urls.py::test_hindi_rashi_page_body_has_no_english`, which
stubs the provider and therefore sees the 200 path. The two together are the
check; neither alone is.

TOKEN COST — measure it before wiring this into anything automated.

This gate requests every published URL, and the 12 rashi pages GENERATE on a cache
miss. Measured with tiktoken o200k_base by QA round 10, driving all 13 cold:

    13,667 prompt chars mean  ->  3,330 input tokens per call
    12 calls                  ->  39,959 input tokens  =  20.0% of the 200k TPD

An earlier version of this docstring said 4,405/call and ~53,000/run (26%).
That was wrong by 32%, and it contradicted ARCHITECTURE.md's row — which is
correct to within 0.3% — in the same commit. The error came from applying a
~3.1 chars-per-token rule to a character count, where this repo's own
constants are BYTES per token; the Hindi system prompt is Devanagari, so
16,077 bytes against 13,659 chars. Two numbers in the tree for one
measurement is the drift CLAUDE.md names, and this is the one that was wrong.

The cost is invisible on a dev box because the .env default model 404s and
every page degrades to 503, and the QA convention of a scratch cache dir
guarantees the cold path. So: run it warm, or against production. It is NOT in
pr-gates; verify-production.yml runs it against production once a week (#423).

Needs a running server: pass --url. Exits 2 when it cannot reach one, never 0,
because an unrunnable gate must not read as a green one.

AND IT DID READ AS A GREEN ONE. Measured 2026-10-19: pointed at a server that
answers 500 on every path -- a foreign process squatting the default port, which
is exactly what was on :8000 that day -- this gate printed

    /hi/rashifal  [500] devanagari=0% sentinels=0 prose=0 nav=0   (x13)
    PASS (13 Hindi URLs: no English sentinel in <main>, Devanagari above each
          page type's floor)

and exited 0. Every check is a search for something BAD in a region that a 500
does not contain: no <main>, so no sentinel, no prose, no nav label, and the
Devanagari floor -- the one check that looks for something GOOD -- was already
gated on `code == 200` and so skipped itself. The final line then asserted the
floor had been cleared on thirteen pages where it was never applied.

A gate whose every assertion is a negative passes hardest when it is given
nothing. So three guards now stand before any of them, and all three exit 2:

  1. /health must answer 200 with this app's JSON: `ok` true AND a `revision`
     key (routes/health.py returns both on every tier, `build_sha` null or
     not). A server answering is not this app answering, and the port is the
     only thing the URL proves. Each clause is pinned by its own fixture (#433):
     one stub violating both at once pins the conjunction and neither half, and
     `{"status":"ok","service":"grafana"}` passed the old `'"ok"' in body` test.
  2. A page's status must be 200 or 503. 503 is the documented degraded path
     (above); anything else means the response is not a page of ours.
  3. <main> must be present and carry visible text, on a 503 as on a 200. An
     empty region satisfies every negative check in this file and proves
     nothing about any of them.

A 503 must also BE HINDI (#433; defect F9 was never enforced): the visible-text
guard asks for text, not Hindi, and the Devanagari floor used to be 200-only, so
thirteen 503s whose whole <main> was `<p>Shubh Bhagya</p>` printed
`devanagari=0%` and exited 0. DEGRADED_FLOOR is applied to every 503.

EXIT CODES, when a page cannot be read. Guards 2 and 3 no longer `return 2` on
the first offending page, which threw away every defect already collected: an
English leak on /hi/rashifal plus a 404 on /hi/rashifal/leo reported "skipped"
and never printed the leak. Unreadable pages are now collected, both lists are
printed, and the exit is decided after the loop:

    a real problem found (with or without unreadable pages)   -> 1
    unreadable pages only, no problem found                   -> 2
    neither                                                   -> 0

1 outranks 2 because 2 means "the check did not run" (pr-gates: "SKIPPED"), and
a gate that found a defect did run. The unreadable pages are still printed, so a
FAIL is never read as covering pages it never saw.
"""
from __future__ import annotations

import argparse
import re
import sys
import urllib.error
import urllib.request

DEFAULT_BASE = "http://127.0.0.1:8000"
# Per-page floors, because the pages differ in what they legitimately contain.
#
# The 12 rashi pages are generated Hindi prose and measure 96%+; a 0.60 floor
# there means a reverted block fails immediately.
#
# The /hi/rashifal HUB measures 53% at HEAD, and 35% with the English
# explainer restored. The floor is 0.20 — 33 points of slack, NOT "just
# under its measured value", which an earlier version of this comment
# claimed while the suppression added in the same branch had already
# falsified it (QA round 10).
#
# The slack is deliberate and not load-bearing: the hub legitimately carries
# bilingual sign names and brand terms, and what actually catches an
# explainer regression is the PROSE SWEEP — verified, restoring it produces
# 13 prose hits — not the floor. The floor is a coarse backstop for a page
# losing most of its Hindi at once.
# "tool" (2026-12-30): home, Kundli, Matching and today's Panchang, which hold no English word but names. "hub" was
# measured when the hub's cards were still half English; the four pages are held to more.
FLOORS = {"hub": 0.20, "rashi": 0.60, "tool": 0.80}
TOOL_PAGES = ("/hi", "/hi/kundli", "/hi/matching", "/hi/panchang")

# The floor for a 503 -- the degraded error card, whatever the page type (#433).
#
# MEASURED 2026-11-13, on the real route (TestClient, key set, provider stubbed
# to fail), Devanagari share of <main> through this file's own _visible() and
# _devanagari_share(): /hi/rashifal/aries on AllProvidersExhausted = 0.959
# ("अभी बहुत माँग है ... फ़ॉर्म पर वापस जाएँ"; the residue is the `&larr;`
# entity, 4 Latin letters); on the regeneration cooldown card = 0.930. Those
# are the two 503s a Hindi URL can serve with a Hindi body. 0.60 sits 33 points
# under the lower of them and equals the rashi floor: a card that is mostly
# English fails, and so does `<p>Shubh Bhagya</p>` at 0%, which is the case it
# exists for. The same reasoning as the hub floor above, not "just under the
# measurement". The keyless dev box serves an English 503 on purpose (operator
# message, lang="en") and fails the sentinel sweep before it reaches this.
DEGRADED_FLOOR = 0.60


# English strings that actually leaked onto a Hindi page during #124.
# Nav labels that ARE localised. Their Hindi forms must be PRESENT; absence
# means a t() call site reverted to an English literal. Filled from i18n at
# run time so the gate cannot drift from the table.
# nav_rashifal_link only: the key QA's mutation targeted.
#
# It renders in the top nav on every 200 page. NOT on the degraded 503 — that
# page has no <nav aria-label="Main"> at all, so the check is VACUOUS there,
# which is measurable: mutating the top nav locally produces 1 problem (the
# hub), not 13. An earlier version of this comment claimed "every page
# including the degraded 503", which is false; in production, where the rashi
# pages serve 200, it covers 13/13.
#
# nav_home was tried and dropped: it is a breadcrumb label the error page does
# not render, so it produced a false positive on all 12 rashi URLs.
NAV_KEYS = ("nav_rashifal_link",)
# English labels that must NOT appear inside <nav aria-label="Main"> on a
# Hindi page.
NAV_ENGLISH = ("Rashifal", "Panchang", "Matching", "Kundli", "Muhurat")

SENTINELS = [
    "zodiac silhouette", "All 12 rashis", "Full birth chart",
    "Back to the form", "Open full page", "Try again",
    "Reading not ready yet", "High demand right now", "Unknown rashi",
    "daily Vedic horoscope", "Want a deeper reading",
    "Tithi, nakshatra", "Share on WhatsApp", "Today's Panchang",
    "Free Janma Kundli",
    # the aria-label that shipped on 12 tiles of the indexed Hindi hub
    "Reveal today's reading",
]

# Bilingual-by-design or brand/technical, so not a leak.
ALLOWED = re.compile(
    r"Shubh Bhagya|WhatsApp|Lahiri|Aries|Taurus|Gemini|Cancer|Leo|Virgo|Libra"
    r"|Scorpio|Sagittarius|Capricorn|Aquarius|Pisces|Mesha|Vrishabha|Mithuna"
    r"|Karka|Simha|Kanya|Tula|Vrishchika|Dhanu|Makara|Kumbha|Meena|Rashifal"
    r"|Panchang|Kundli|Choghadiya|Abhijit|Rahu"
)


def _region_attr(html: str, tag: str, attr: str) -> str:
    """The region for the element carrying `attr` — `<nav aria-label="Main">`.

    Needed because a plain tag search finds the first `<nav` in the document,
    which is a CSS rule inside a <style> block.
    """
    m = re.search(rf"<{tag}\b[^>]*{re.escape(attr)}[^>]*>(.*?)</{tag}>", html, re.S | re.I)
    return m.group(1) if m else ""


def _region(html: str, tag: str) -> str:
    m = re.search(rf"<{tag}\b[^>]*>(.*?)</{tag}>", html, re.S | re.I)
    return m.group(1) if m else ""


def _visible(fragment: str) -> str:
    """Text PLUS the attribute values a reader or screen reader is given.

    Stripping tags to get the text drops `alt`, `title`, `aria-label` and
    `placeholder` entirely — and those are exactly where leaks hid. The first
    version of this gate did only the strip, so twelve English `alt`s sat
    inside <main> on the Hindi hub while it reported PASS, with
    "zodiac silhouette" as entry #1 of its own SENTINELS list. The same
    blindness was found and fixed in the pytest test one commit earlier and
    left here; QA round 9 caught it as the third instance of the pattern.
    """
    body = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", fragment, flags=re.S | re.I)
    attrs = " ".join(
        re.findall(r'(?:alt|title|aria-label|placeholder)="([^"]*)"', body)
    )
    text = re.sub(r"<[^>]+>", " ", body)
    return re.sub(r"\s+", " ", text + " " + attrs).strip()


def _english_prose(text: str) -> list[str]:
    """Runs of ASCII words long enough to be prose rather than a name.

    This is the generic sweep the docstring has always promised and the code
    did not have — `ALLOWED` was defined and never referenced, the fossil of
    it. Measured consequence while it was missing: a 19-word English paragraph
    injected into the hub's <main> moved the Devanagari share 24% -> 22%,
    stayed above the floor, and the gate reported `leaks=0`.

    Four or more consecutive ASCII words, after removing the bilingual and
    brand/technical vocabulary that is English on a Hindi page BY DESIGN.
    """
    stripped = ALLOWED.sub(" ", text)
    runs = re.findall(r"(?:\b[A-Za-z][A-Za-z'’-]{1,}\b[ ,;:]{1,3}){3,}\b[A-Za-z][A-Za-z'’-]{1,}\b",
                      stripped)
    return [r.strip() for r in runs if len(r.split()) >= 4]


def _devanagari_share(text: str) -> float:
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return 0.0
    return sum(1 for c in letters if "ऀ" <= c <= "ॿ") / len(letters)


def _is_this_app(probe: str) -> bool:
    """/health's own JSON: `ok` true and a `revision` key.

    Parsed, not substring-matched: `"ok"` is the commonest token in existence
    and `{"status":"ok","service":"grafana"}` contains it. `revision` is on
    both tiers (routes/health.py: K_REVISION or "local"), so requiring it
    rejects no legitimate response.
    """
    import json
    try:
        d = json.loads(probe)
    except ValueError:
        return False
    return isinstance(d, dict) and d.get("ok") is True and "revision" in d


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--url", default=DEFAULT_BASE)
    args = ap.parse_args()

    sys.path.insert(0, "src")
    try:
        from astro_ai import hindi_pages
    except ImportError as e:
        print(f"COULD NOT VERIFY: {e}")
        return 2

    from astro_ai.i18n import translate as _t

    NAV_EXPECTED = {k: _t("hi", k) for k in NAV_KEYS}

    # WHOSE SERVER IS THIS. `--url` names a port, and a port is not an
    # identity: on 2026-10-19 a foreign uvicorn held the default one and
    # answered 500 to everything, which this gate reported as a clean PASS.
    # /health is this app's own route and returns {"ok", "revision",
    # "build_sha"}; anything else on the port fails to look like it.
    try:
        with urllib.request.urlopen(args.url + "/health", timeout=15) as r:
            probe, probe_code = r.read(4096).decode("utf-8", "replace"), r.status
    except urllib.error.HTTPError as e:
        probe, probe_code = e.read(4096).decode("utf-8", "replace"), e.code
    except Exception as e:
        print(f"COULD NOT VERIFY: {args.url}/health unreachable ({e})")
        return 2
    if probe_code != 200 or not _is_this_app(probe):
        print(f"COULD NOT VERIFY: {args.url}/health answered {probe_code} and does "
              f"not look like this app: {probe[:120]!r}\n"
              f"Something else is on that port. Start the app, or pass --url.")
        return 2

    paths = sorted(hindi_pages.HINDI_PUBLISHED)
    hindi_urls = [hindi_pages.hindi_url(p) for p in paths]

    print(f"Hindi surface (#124) — {len(hindi_urls)} published URLs, reading <main>\n")
    problems: list[str] = []
    checked = 0
    floored = 0        # 200s the per-page-type Devanagari floor was applied to
    degraded = 0       # 503s DEGRADED_FLOOR was applied to
    unreadable: list[str] = []   # pages the gate could not read: see EXIT CODES

    for url in hindi_urls:
        full = args.url + url
        try:
            with urllib.request.urlopen(full, timeout=60) as r:
                html = r.read().decode("utf-8", "replace")
                code = r.status
        except urllib.error.HTTPError as e:
            html = e.read().decode("utf-8", "replace")
            code = e.code
        except Exception as e:
            unreadable.append(f"{full} unreachable ({e})")
            continue

        # 200 is a rendered page and 503 is the documented degraded card. Any
        # other status is not a page of ours, and every check below is a search
        # for something BAD -- all of which a non-page passes.
        if code not in (200, 503):
            unreadable.append(f"{full} answered {code}; this gate reads "
                              f"rendered Hindi and a {code} has none to read.")
            continue

        main = _region(html, "main")
        text = _visible(main)
        if not text.strip():
            unreadable.append(f"{full} [{code}] has no visible text in <main>. "
                              f"An empty region satisfies every negative check "
                              f"in this file; it is not evidence that any of "
                              f"them held.")
            continue
        share = _devanagari_share(text)
        hits = [s for s in SENTINELS if s in text]
        prose = _english_prose(text)

        # The localised nav labels, asserted POSITIVELY by presence.
        #
        # A negative sweep over <nav> was tried and was wrong twice: the regex
        # matched a <style> block containing `nav.sticky {`, and the only real
        # <nav> element is the bottom tab bar, which WAS deliberately English then
        # along with the footer. The top nav is not inside a <nav> at all.
        #
        # So instead: the Hindi forms of the nav labels must appear in the
        # document. That is what catches QA's nav_rashifal_link mutation —
        # replacing one t() call with an English literal put live English on
        # all 13 URLs while 196 tests stayed green, and a presence check sees
        # it where a region sweep could not.
        # The TOP NAV, read as its own region.
        #
        # Three wrong versions before this one, each caught by a bite test:
        #   1. sweep <nav> — the regex matched a <style> block containing
        #      `nav.sticky {`, and the first real <nav> is the bottom tab bar,
        #      which was deliberately English then, along with the footer.
        #   2. assert the Hindi label is present in the document — passes,
        #      because राशिफल appears in the <title> and the breadcrumbs of
        #      every rashifal page, so it cannot isolate the nav.
        #   3. read the expectation out of i18n — self-defeating: a mutated
        #      TABLE value is "found" in an English page.
        #
        # `<nav aria-label="Main">` is the top nav specifically. On a 200 its
        # Hindi label must be IN that element (#433: the check used to read only
        # the i18n table, so deleting the nav element entirely left it green);
        # an English label inside it is a lost call site; the Devanagari check
        # on the expected value additionally catches the table reverting.
        #
        # NOT required on a 503: error.html renders no nav at all, measured
        # 2026-11-13 on both Hindi degraded cards (nav region empty), so
        # requiring it there would fail every legitimate degraded page.
        nav_main = _visible(_region_attr(html, "nav", 'aria-label="Main"'))
        missing_nav = [k for k, want in NAV_EXPECTED.items()
                       if not any("\u0900" <= c <= "\u097f" for c in want)]
        missing_nav += [e for e in NAV_ENGLISH if e in nav_main]
        if code == 200:
            missing_nav += [w for w in NAV_EXPECTED.values() if w not in nav_main]

        # A degraded page is still required to be Hindi -- that was defect F9
        # -- and DEGRADED_FLOOR is what enforces it (#433).
        if hits:
            problems.append(f"{url} [{code}]: English in <main>: {hits}")
        if prose:
            problems.append(
                f"{url} [{code}]: English prose in <main>: {prose[:2]}"
            )
        if missing_nav:
            problems.append(
                f"{url} [{code}]: localised nav label(s) absent from the page: "
                f"{missing_nav} — a t() call site has been replaced with an "
                f"English literal"
            )
        kind = ("rashi" if re.match(r"^/hi/rashifal/[a-z]+$", url) else
                "tool" if url in TOOL_PAGES else "hub")
        if code == 200:
            floored += 1
            floor = FLOORS[kind]
        else:
            degraded += 1
            floor = DEGRADED_FLOOR
        if share < floor:
            problems.append(
                f"{url} [{code}]: Devanagari share {share:.0%} is below the "
                f"{floor:.0%} {kind if code == 200 else 'degraded'} floor — "
                f"a block has reverted to English"
            )
        checked += 1
        print(f"  {url:<28} [{code}] devanagari={share:5.0%} "
              f"sentinels={len(hits)} prose={len(prose)} nav={len(missing_nav)}")

    # Both lists are printed before the exit is chosen: see EXIT CODES.
    if problems:
        print(f"\nFAIL — {len(problems)} problem(s):")
        for p in problems:
            print(f"  - {p}")
        print("\nAn English string inside <main> on an indexed Hindi URL is the defect\n"
              "this gate exists for. Route it through t(lang, …).")
    if unreadable:
        print(f"\nCOULD NOT VERIFY — {len(unreadable)} page(s) could not be read:")
        for u in unreadable:
            print(f"  - {u}")
    if problems:
        return 1
    if unreadable:
        return 2

    # Says which floor each page met. `floored` counts 200s only and `degraded`
    # 503s only, so thirteen 503s read "on the 0 that rendered 200".
    print(f"\nPASS ({checked} Hindi URLs: no English sentinel in <main>; "
          f"Devanagari above each page type's floor on the {floored} that "
          f"rendered 200, and above the {DEGRADED_FLOOR:.0%} degraded floor on "
          f"the {degraded} that served 503)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
