#!/usr/bin/env python3
r"""Gate: the input-token size of every LLM prompt path stays inside a recorded budget.

WHY THIS EXISTS (#400)
----------------------
Two production incidents were request-size regressions that nothing measured
before merge:

  * #212  prompt input grew 18.5% per call on the path behind the 21-day
          outage. Every step was small; the trend was fatal.
  * #266  `/kundli` answered "high demand" for every chart: the natal request
          (18,095 B of `natal.txt` plus the chart payload) was bigger than
          Groq's whole 8,000 TPM bucket, so it 413'd and no retry could help.

The agent definitions tell engineers to "measure input tokens before and
after" and QA that "an unmeasured token claim is a FAIL". That was an honour
system. This gate is the mechanism.

WHAT IT MEASURES
----------------
The ELEVEN prompt paths, one per file in `src/astro_ai/prompts/*.txt`, composed
exactly as `llm._system_prompt` composes them:

  ask                      ask.txt alone
  ask+matching             ask.txt + ask_matching.txt            (overlay)
  ask+matching_third_party ask.txt + ask_matching_third_party.txt
  ask+numerology           ask.txt + ask_numerology.txt
  natal, daily, monthly, yearly, matching, rashifal_single, dasha_deep_dive

The three `ask_*` files are never sent alone: `ASK_OVERLAY_PATHS` appends each
to ask.txt. So each overlay is measured as ask.txt + overlay — the request that
actually goes out — and each of the eleven files has a ceiling by way of the
route that contains it. Path constants come from `routes/deps.py`, not from
hardcoded names, so a renamed constant is an import error rather than a quiet
drift. A TWELFTH `prompts/*.txt` that no route above covers FAILS the gate: a
new prompt cannot ship unbudgeted.

System prompt only, for every route except natal, rashifal_single and /ask.
Per-route payload fixtures were deliberately not built (YAGNI): the system
prompt is the part an engineer edits and the part that is sent on every call.
/ask gets three `ask+...+payload` rows (#402): its user message now carries a
transit block, and a change that trades prompt text for message text is only
visible against the SUM -- the system-only rows read -79 tokens while the
message grew. Natal additionally gets a
`natal+payload` row — its system prompt plus the user message for one golden
chart (`cancer-lagna-manglik-exempt`, the largest of the eight, unshed) — because
#266 was the SUM crossing the TPM line, not the prompt alone.

Each route is measured in `en` and in `hi`. `_LANG_SUFFIX["hi"]` is appended to
every system prompt and is not free (see the output); the ceiling is judged on
the larger of the two, the growth check on `en`.

THE TABLE, AND WHY THIS FILE NEVER WRITES TO IT
-----------------------------------------------
`BUDGET` below is committed: route -> (baseline_tokens, ceiling_tokens,
measured_on, reason). There is no `--update` flag and there never should be.
A gate that regenerates its own expectations passes on anything — that was the
rule PR #395's `--update` flag was right about. **Raising a number is an explicit
edit to this file, in a reviewed diff, with the reason beside it.** If this
gate is red because you grew a prompt on purpose, edit the row; do not look for
a flag.

Two independent failures, because they catch different things:

  ceiling  measured > ceiling                    the hard line (a 413 in waiting)
  growth   measured > baseline * (1 + pct/100)   #212: each step under any
                                                 ceiling, the trend fatal

`--max-growth-pct` defaults to 5. Shrinkage is reported, not failed, but a
stale-high baseline silently widens the growth allowance — lower it by hand.

NO LLM, NO API KEY, ZERO RUNTIME TOKENS
---------------------------------------
This tokenises text we already have. It makes no LLM call. Two honest
qualifications to "no network":

  * `tiktoken.get_encoding("o200k_base")` DOWNLOADS its 3.6 MB vocabulary on
    first use (openaipublic.blob.core.windows.net) and caches it under
    $TMPDIR/data-gym-cache. A CI runner is ephemeral, so every pr-gates run
    pays that download. If it cannot be fetched this gate exits 2 — not 0.
    Pre-seed `TIKTOKEN_CACHE_DIR` to run offline.
  * `compute_chart` geocodes through Nominatim. This gate does NOT: it
    replaces `chart.geocode_place` with a pinned coordinate (Chennai for the
    natal and ask charts, Mumbai for the rashifal chart), because a network
    call to a rate-limited third party has no business deciding whether a PR
    merges. The rashifal row was the one live call here until #1987.

`o200k_base` is a proxy for the o200k_harmony encoding gpt-oss-120b uses —
within a percent or two, not exact (see `measure_natal_request.py`). It is
used consistently, which is what a ratchet needs.

Exit 0 pass / 1 fail / 2 could not run (tiktoken or its vocabulary missing, or
no ephemeris). **Exit 2 is NOT a pass.**

OVERRIDES (for proving the gate, not for passing it)
----------------------------------------------------
    --prompt natal=/path/to/old_natal.txt     one file, by stem
    --prompts-dir /path/to/dir                every file, by name, from DIR

They exist so the #266 regression can be reproduced from the pre-fix prompt and
so tests can inflate a copy. The table is NOT loosened, the banner is printed
at the top and the verdict line says "(OVERRIDDEN ...)": an overridden pass is
never reported as plain PASS, and a missing or empty override file is a failure
rather than a silent fall-back to the shipped one.

    uv run python scripts/verify_token_budget.py
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "src"))

# route -> (baseline_tokens, ceiling_tokens, measured_on, reason)
#
# baseline  what this script printed on the date beside it, `en`, tiktoken
#           o200k_base. The growth check is made against it.
# ceiling   the hard line, judged on the LARGER of en and hi. For the eleven
#           prompt rows it is the measured `hi` figure + 10%, rounded up to the
#           next 50 — enough that a clarifying sentence does not force a table
#           edit, not enough that a section can arrive unremarked. It sits above
#           the 5% growth line on purpose: growth is the tripwire, the ceiling
#           is the backstop for a baseline someone has already raised.
#           `natal+payload` is the exception; see its reason.
#
# RE-MEASURED 2026-11-06 (#402, education entry): ask 1172 -> 1160,
# ask+matching 1946 -> 1934, third_party 2072 -> 2060, numerology 1743 -> 1731
# (en; hi is +132). The new category entry was paid for by trimming wording
# elsewhere in ask.txt, so the net is -12 against the 2026-11-04 figures.
# Ceilings did not move except the three payload rows, which went DOWN.
#
# RE-MEASURED 2026-11-04 (#402, the ask rows only): ask.txt shed 79 tok when the
# transit block arrived in the /ask user message (see the three ask+...+payload
# rows below), so ask 1251/1383 -> 1172/1304, ask+numerology 1822 -> 1743 (en;
# hi is +132 each). The two matching rows were already stale: their recorded
# 1964 and 2090 (2026-10-17) predate overlay edits and measured 2025 and 2151
# on 0d19cb7, so they go to 1946 and 2072, not 1885 and 2011. Each ceiling
# follows the rule below from the new hi figure and none rose (ask 1550 ->
# 1450, matching 2350 -> 2300, third_party 2450 -> 2450, numerology 2150 ->
# 2100). A lowered ceiling is not a relaxation; leaving the old one would have
# kept up to 100 tokens of slack the payload rows exist to take away.
#
# Re-measured 2026-10-17 on 16c6ea4 (the `hi` suffix adds 132 tok to every
# route): measured en/hi = ask 1251/1383, ask+matching 1964/2096,
# ask+matching_third_party 2090/2222, ask+numerology 1822/1954, natal 3111/3243,
# daily 743/875, monthly 732/864, yearly 819/951, matching 1265/1397,
# rashifal_single 2278/2410, dasha_deep_dive 944/1076, natal+payload 6798/6930.
#
# RAISING A NUMBER IS AN EXPLICIT EDIT TO THIS TABLE, IN A REVIEWED DIFF, WITH
# THE REASON BESIDE IT. The gate never rewrites it and has no flag that does
# (#400, and PR #395's `--update`: a gate that regenerates its own expectations
# passes on anything). Do not "fix" a red run by editing a number you did not
# mean to raise.
_D = "2026-10-17"
_D402_ED = "2026-11-06"  # #402 education entry, paid for inside ask.txt
BUDGET: dict[str, tuple[int, int, str, str]] = {
    "ask":                      (1160, 1450, _D402_ED, "hi 1292 + 10%"),
    "ask+matching":             (1934, 2300, _D402_ED, "hi 2066 + 10%"),
    "ask+matching_third_party": (2060, 2450, _D402_ED, "hi 2192 + 10%"),
    "ask+numerology":           (1731, 2100, _D402_ED, "hi 1863 + 10%"),
    # LOWERED 2026-11-04 (#399): 3,111 -> 3,001. The nine-planet remedy list
    # (189 tok) became a 107-tok rule line that fires on a REMEDY RULES block;
    # measured on main just before this edit, natal read 3,083 en. The ceiling
    # is the 2026-10-17 one, deliberately not lowered with it.
    "natal":                    (3001, 3600, "2026-11-04",
                                 "ceiling is hi 3243 (2026-10-17) + 10%; hi now 3,133. "
                                 "natal.txt was 4,332 tok before the "
                                 "#266 compression (18,095 B -> 13,135 B)"),
    "daily":                    (743, 1000, _D, "hi 875 + 10%"),
    "monthly":                  (732, 1000, _D, "hi 864 + 10%"),
    "yearly":                   (819, 1050, _D, "hi 951 + 10%"),
    "matching":                 (1265, 1550, _D, "hi 1397 + 10%"),
    # RAISED 2026-10-24, deliberately, by the owner's decision: "we are now not
    # worried about the token budget as we are using claude code now for it"
    # (#515 moves generation to a nightly Claude Code job where the free-tier
    # ceiling does not bind). 2,278 -> 2,874 en / 3,006 hi, +26.2%.
    #
    # What the growth bought, all of it measured rather than asserted (#513):
    #   * the fixed four-paragraph shape replaced by one that rotates per
    #     (date, rashi) -- 90.9% of 252 published readings had exactly four
    #     paragraphs and two consecutive days opened ALL FOUR with the same
    #     frames while sharing 5.2% of their 3-grams
    #   * the day's actual Gochara verdict, so the prose agrees with the sky
    #     instead of the model's mood
    #   * the tone section the owner asked for
    #
    # IT STILL FITS THE FALLBACK, which is the only reason this row still
    # matters: Groq generates the day whenever the nightly job publishes
    # nothing. The full-request figure against the 7,400 bucket (8,000 TPM less
    # the 600 margin) is PRINTED by this gate on every run ("Reserved against
    # the 7,400 TPM bucket on rashifal_single") -- read it there. A number
    # written here goes stale the day the next edit lands, and three of them
    # already disagreed.
    #
    # The ceiling is hi 3,006 + 10% rounded up to the next 50, per the rule
    # above. If this row grows again, re-measure the FULL REQUEST, not the
    # system prompt -- the bucket is what bites, and this number is only a
    # tripwire in front of it.
    # RE-MEASURED 2026-11-09, end of #815. The eight reader lines first raised
    # this row to 3,156 (en); the grounding change in the same PR then cut the
    # prompt to 2,837, and the row was left at 3,156 / 3,650 -- ~13% of slack the
    # gate did not measure, found by an independent QA round (QA appended ~360
    # tokens and the gate still passed). Baseline is now the measured en figure;
    # ceiling is hi 2,969 + 10% rounded up to the next 50. The full request
    # reserves hi 6,427 of the 7,400 bucket.
    "rashifal_single":          (2837, 3300, "2026-11-09",
                                 "hi 2969 + 10%; re-measured after #815's grounding "
                                 "change (was 2874 on 2026-10-24); sent on a cache miss of "
                                 "/rashifal/{rashi}, a free-tier TPD path, and "
                                 "on every Groq fallback day"),
    "dasha_deep_dive":          (944, 1200, _D, "hi 1076 + 10%"),
    # System prompt + the largest golden chart's user message, unshed. Not
    # derived from the prompt: derived from the BUCKET. Groq's TPM is 8,000 per
    # model; providers.REQUEST_TOKEN_CEILING (8,000) less REQUEST_TOKEN_MARGIN
    # (1,000, the unmeasurable chat-template and completion remainder) is the
    # budget the runtime guard sheds chart blocks down to, so this ceiling is
    # 7,000: crossing it means the biggest chart starts LOSING blocks, and the
    # 1,000-tok margin to the 8,000 bucket (12.5%) is what keeps #266 away.
    # Headroom at baseline is 202 tok en, 70 tok hi, deliberately thin: this is
    # the row that broke production, and an edit to natal.txt SHOULD come here.
    # ADDED 2026-10-24 (#523). This route was measured on its SYSTEM PROMPT
    # alone, so the row read "+0.0%" while a change added ~120 tok per rashi to
    # the USER message -- the gochara verdict, four per-area counts and the
    # remedy line. QA found the gate passing BECAUSE it could not see the
    # change: the same vacuous-pass shape as a SKIPPED run read as a pass.
    #
    # The ceiling is NOT the whole request: the Rashifal fans out twelve of
    # these and the binding number is the per-model bucket, 8,000 TPM less the
    # 600 margin = 7,400. That full-request figure (system + signals + transit
    # + gochara + areas + remedy + anchor + the bucket's scaffold and
    # completion reserve) is PRINTED by this gate on every run, for en and for
    # hi, each from its own language's message. This row is the tripwire in
    # front of it; if it grows again, read the printed figure rather than this
    # comment.
    "rashifal_single+payload":  (4211, 4700, "2026-11-09",
                                 "hi 4410 + 6%; RE-MEASURED at the end of #815 (the "
                                 "eight reader lines' evidence in, the grounded day "
                                 "signals shorter; was 4133 on 2026-10-25); the "
                                 "per-rashi user message, "
                                 "which carries the day's computed verdicts. "
                                 "RAISED from 3,997 (recorded 2026-10-24) "
                                 "because that figure came from a hand-written "
                                 "copy of the message that omitted its section "
                                 "headers and the closing instruction and "
                                 "undercounted by 4.8%; this is the real "
                                 "builder, pinned. The route did not grow. "
                                 "hi is built from the HI message (it was "
                                 "built from the en one and read 4265)"),
    # LOWERED 2026-11-04 (#399): 6,798 -> 6,748. Measured on main just before the
    # edit it read 6,751 en. That chart carries a REMEDY RULES block now, and the
    # net is only -3 here because it is the worst case: three flagged planets
    # with the heaviest rows cost ~79 tok in the message (78 for the block plus
    # its separator) against the 82 the rule line saved, while a chart with no
    # flagged planet saves the full 82 (tests/test_knowledge_lookup.py pins that
    # the heaviest block stays under the saving).
    "natal+payload":            (6748, 7000, "2026-11-04",
                                 "7,000 = 8,000 TPM less the runtime guard's 1,000 margin"),
    # ADDED 2026-11-04 (#402). /ask's user message gained a ~76-token transit
    # block while ask.txt was cut by 79, and the issue's AC4 is that net input
    # per /ask request does NOT rise. These rows ARE that criterion, so the
    # BASELINE is the figure measured on origin/main 0d19cb7 BEFORE the change,
    # never the post-change one, and the CEILING is that same request's hi
    # figure (baseline + the 132-tok Hindi suffix, which the transit block does
    # not touch) with NO slack: a reviewer who wants /ask to grow edits this row
    # and says why. Each is system + the largest golden-chart user message,
    # unshed, built by the real generate_ask_answer with the clock and the
    # transit moment pinned (see `ask_payloads`).
    #   plain      1,251 + 700         = 1,951   (cancer-lagna-manglik-exempt)
    #   numerology 1,822 + 823         = 2,645   (reading + overlay)
    #   matching   2,025 + 1,612       = 3,637   (kaal-sarp x strong-gajakesari,
    #                                             partner chart + Guna Milan)
    # LOWERED 2026-11-06 (#402, education entry): the ceilings follow the new
    # measured hi (1,936 / 2,630 / 3,622 en + 132) and the BASELINES stay the
    # pre-change 0d19cb7 figures, so AC4 keeps its reference. The `education`
    # CATEGORY GUIDANCE entry (+~40 tok) was paid for inside ask.txt by trimming
    # redundant prose (STRUCTURE-adjacent CLOSING/LANGUAGE/LENGTH wording); no
    # pinned rule was touched. Nothing rose.
    "ask+payload":              (1951, 2068, _D402_ED,
                                 "pre-change 0d19cb7, hi = en + 132; AC4: no growth"),
    "ask+numerology+payload":   (2645, 2762, _D402_ED,
                                 "pre-change 0d19cb7, hi = en + 132; AC4: no growth"),
    "ask+matching+payload":     (3637, 3754, _D402_ED,
                                 "pre-change 0d19cb7, hi = en + 132; AC4: no growth"),
}

GROWTH_PCT_DEFAULT = 5.0

# The one golden chart whose payload is measured. The largest of the eight
# (tests/test_natal_request_size.py::BIGGEST_CHART, measured 2026-09-05).
PAYLOAD_FIXTURE = "cancer-lagna-manglik-exempt"
FIXTURES = REPO_ROOT / "tests" / "kundali-qa-fixtures.json"

# Chennai, pinned. `compute_chart` otherwise geocodes over Nominatim, a rate-
# limited third party, and a PR gate must not depend on one. Same cut as
# tests/conftest.py::_offline_geocode: only the one outbound call is replaced,
# the ephemeris arithmetic is real.
_PINNED_PLACE = (13.0827, 80.2707, "Asia/Kolkata")
# Mumbai, pinned, for `rashifal_payload` (#1987): `chart.RASHIFAL_REFERENCE_PLACE`,
# same coordinates as tests/conftest.py::_stub_geocode_place. That row used to
# geocode "Mumbai, India" live, so a Nominatim block (status 629 on a shared
# runner IP) failed the PR gate. Mumbai and not Chennai so the row still measures
# the shipped request if a place-dependent line is ever added to that payload;
# the text is byte-identical to the live-geocoded one today.
_RASHIFAL_PINNED_PLACE = (19.0760, 72.8777, "Asia/Kolkata")
# Pinned so the payload is the same text on any date. life_chapters has no
# `when` parameter and still reads the clock; its drift is a few tokens and
# lives inside the ceiling's headroom.
_PINNED_WHEN = datetime(2026, 10, 17, 12, 0, tzinfo=timezone.utc)


class CouldNotRun(Exception):
    """The measurement cannot be made — distinct from a measurement that failed.

    Exit 2, never 0. `verify_css_build.py` shipped `lg:col-span-3` missing for
    eleven days (#229) because "could not verify" was read as "fine".
    """


def load_encoding():
    """tiktoken's o200k_base, or CouldNotRun.

    Separate and module-level so a test can substitute a tokenizer without
    reaching the network. First use DOWNLOADS the vocabulary (see the header).
    """
    try:
        import tiktoken

        return tiktoken.get_encoding("o200k_base")
    except Exception as exc:  # noqa: BLE001 — ImportError, URLError, ValueError(hash)...
        raise CouldNotRun(f"tiktoken o200k_base unavailable: {type(exc).__name__}: {exc}") from exc


def rashifal_payload(llm, chart_mod, lang: str = "en") -> str:
    """The per-rashi USER message for one rashi, as `chat()` would receive it.

    Added 2026-10-24 (#523). Until then this route was measured on its system
    prompt alone, so the row read "+0.0%" while a change added ~137 tokens per
    rashi to the USER message -- the gochara verdict, the four per-area counts
    and the remedy line. The gate passed BECAUSE it could not see the change,
    which is the same vacuous-pass shape as a SKIPPED run read as a pass.

    TWO THINGS QA THEN FOUND WRONG WITH THE FIRST VERSION OF THIS FUNCTION,
    both fixed here:

    1. It re-concatenated the message's parts BY HAND and so omitted the
       section headers ("TODAY'S SKY SIGNALS", "RASHI TO WRITE FOR:", "THE
       SHAPE FOR TODAY") and the closing instruction --
       undercounting the real request by 4.8% and leaving a later edit
       confined to those strings invisible, the same blind spot again. It now
       calls `llm._format_rashifal_message`, the function the serving path
       calls, following the `natal+payload` precedent below.
    2. It used `date.today()` with an unpinned transit, so the row drifted
       109 tokens (2.73% of the baseline) across 40 days with NO code change
       -- more than half a 5% growth allowance spent on the calendar. A real
       +3% would trip on a high-swing day and a real +2% would be masked on a
       low one. Now pinned to `_PINNED_WHEN`, exactly as `natal_payload` is.

    A THIRD THING, found by the next QA round: the `hi` figure was built from
    the ENGLISH message. `lang` reaches the user message through
    `_build_rashifal_day_signals` (Hindi weekday, tithi and nakshatra names),
    so the hi request is larger than the en one by more than the system
    prompt's 132-token suffix, and a gate that measures hi from the en message
    undercounts exactly the language whose ceiling it judges on. `lang` is
    therefore a parameter and the caller builds BOTH.
    """
    from astro_ai import festivals
    real_geocode = chart_mod.geocode_place
    chart_mod.geocode_place = lambda place: _RASHIFAL_PINNED_PLACE
    try:
        natal = chart_mod.compute_chart("2000-01-01", "12:00", "Mumbai, India")
    finally:
        chart_mod.geocode_place = real_geocode
    # PINNED, not today(): see note 2 above.
    transit = chart_mod.compute_transit_snapshot(natal, _PINNED_WHEN)
    panchang = chart_mod.compute_panchang(natal, when=_PINNED_WHEN)
    day = _PINNED_WHEN.date()
    signals = "\n".join(
        f"- {s}" for s in llm._build_rashifal_day_signals(
            transit, day.isoformat(), lang, panchang,
            festivals.festival_for_date(day)))
    # Rashi 0 every day: the block's size is dominated by the day signals and
    # the transit, which are shared, so one rashi is representative and the
    # measurement does not swing on which sign happens to be worst today.
    return llm._format_rashifal_message(
        llm._RASHI_ANCHORS[0], signals, llm.format_transit_for_prompt(transit),
        llm._gochara_block(0, transit), llm._RASHIFAL_SHAPES[0])


_ASK_QUESTION = "Will I clear my UPSC exam this year? I have been preparing for three years."


def ask_payloads(llm, count, routes) -> dict[str, tuple[list, list]]:
    """Row -> (en messages, hi messages) for the largest /ask request of each shape.

    Built by the REAL `generate_ask_answer` with `providers.chat` replaced by a
    capture, because the user message is assembled inline there and a copy of
    it would drift (#523 is what a hand-written copy cost the rashifal row).
    The golden charts are all eight fixtures; the row is the largest. `count`
    is the tokenizer, so the "largest" is picked in the unit the row is judged in.
    The prompt files come from `routes` (already passed through `--prompt` /
    `--prompts-dir`), so an override reaches these rows as it reaches the rest.

    Pinned: the clock `today_anchor` reads, the dasha and flag dates, and the
    transit moment, so the figure does not move with the weekday or the sky.
    Three shapes, each the biggest request that route can send:
      ask+payload             chart context
      ask+numerology+payload  chart + numerology reading, with its overlay
      ask+matching+payload    the larger of the two matching shapes over every
                              ordered pair of fixtures: groom/bride (partner
                              chart + Guna Milan) and third party (Guna Milan
                              only, no partner chart -- routes/ask.py).
    """
    import itertools
    from astro_ai import chart, numerology
    from astro_ai.matching import compute_guna_milan

    try:
        fixtures = json.loads(FIXTURES.read_text())
        fixtures.pop("_meta", None)
    except (OSError, ValueError) as exc:
        raise CouldNotRun(f"fixtures unreadable: {exc}") from exc

    class _Pinned(datetime):
        @classmethod
        def now(cls, tz=None):
            return _PINNED_WHEN.astimezone(tz)

    captured: dict = {}
    real_geocode, real_chat, real_dt = chart.geocode_place, llm.providers.chat, llm.datetime
    chart.geocode_place = lambda place: _PINNED_PLACE
    llm.providers.chat = lambda messages, route=None, **kw: captured.update(m=messages) or "x"
    llm.datetime = _Pinned
    try:
        moment = chart.rashifal_day_moment(_PINNED_WHEN.date())
        charts = {k: chart.compute_chart(f["birth_date"], f["birth_time"], f["birth_place"])
                  for k, f in fixtures.items()}

        def build(key, lang, overlay=None, **kw):
            c = charts[key]
            llm.generate_ask_answer(
                c, chart.compute_dasha_state(c, _PINNED_WHEN),
                chart.compute_vedic_flags(c, _PINNED_WHEN), _ASK_QUESTION, "career",
                routes["ask"][0], lang=lang, overlay_path=overlay,
                transit_moment=moment, **kw)
            return captured["m"]

        def size(msgs):
            return sum(count(m["content"]) for m in msgs)

        def largest(cases):
            """cases: (key, overlay, kwargs) -> (en, hi) messages of the biggest."""
            best = max(cases, key=lambda c: size(build(c[0], "en", c[1], **c[2])))
            return tuple(build(best[0], lang, best[1], **best[2]) for lang in ("en", "hi"))

        ov = {name: routes[f"ask+{name}"][1]
              for name in ("numerology", "matching", "matching_third_party")}
        rows = {"ask+payload": largest([(k, None, {}) for k in charts])}
        rows["ask+numerology+payload"] = largest([
            (k, ov["numerology"], {"numerology_reading": numerology.compute(
                fixtures[k]["name"], fixtures[k]["birth_date"],
                target_year=_PINNED_WHEN.year)}) for k in charts])
        matching = []
        for a, b in itertools.permutations(charts, 2):
            g = compute_guna_milan(charts[a], charts[b])
            matching.append((a, ov["matching"], {
                "partner_chart": charts[b], "guna_milan": g, "guna_pair_label": "A & B"}))
            matching.append((a, ov["matching_third_party"], {
                "guna_milan": g, "guna_pair_label": "A & B"}))
        rows["ask+matching+payload"] = largest(matching)
        return rows
    except Exception as exc:  # noqa: BLE001 - no ephemeris, bad fixture...
        raise CouldNotRun(f"ask payloads could not be computed: {type(exc).__name__}: {exc}") from exc
    finally:
        chart.geocode_place, llm.providers.chat, llm.datetime = real_geocode, real_chat, real_dt


def route_files(deps) -> dict[str, tuple[Path, Path | None]]:
    """route -> (base prompt, overlay or None), from routes/deps.py's constants."""
    ov = deps.ASK_OVERLAY_PATHS
    ask = deps.ASK_PROMPT_PATH
    return {
        "ask": (ask, None),
        "ask+matching": (ask, ov["matching"]),
        "ask+matching_third_party": (ask, ov["matching_third_party"]),
        "ask+numerology": (ask, ov["numerology"]),
        "natal": (deps.PROMPT_PATH, None),
        "daily": (deps.DAILY_PROMPT_PATH, None),
        "monthly": (deps.MONTHLY_PROMPT_PATH, None),
        "yearly": (deps.YEARLY_PROMPT_PATH, None),
        "matching": (deps.MATCHING_PROMPT_PATH, None),
        "rashifal_single": (deps.RASHIFAL_PROMPT_PATH, None),
        "dasha_deep_dive": (deps.DASHA_DEEP_DIVE_PROMPT_PATH, None),
    }


def resolve(path: Path, prompts_dir: Path, overrides: dict[str, Path]) -> Path:
    """Apply the override flags. An override is by file STEM, wherever it is used."""
    if path.stem in overrides:
        return overrides[path.stem]
    return prompts_dir / path.name


def uncovered_prompts(routes, prompts_dir: Path) -> list[str]:
    """Prompt files on disk that no route composes. Each is an unbudgeted prompt."""
    used = set()
    for base, overlay in routes.values():
        used.add(base.name)
        if overlay is not None:
            used.add(overlay.name)
    return sorted(p.name for p in prompts_dir.glob("*.txt") if p.name not in used)


def evaluate(measured: dict[str, tuple[int, int]], budget: dict, max_growth_pct: float) -> list[str]:
    """Pure comparison: measured {route: (en, hi)} against the table. Returns failures.

    No I/O, so a test can drive it with invented numbers. This is also where the
    gate's whole claim lives — a mutation that neuters either comparison below
    must turn tests/test_token_budget_gate.py red.
    """
    failures: list[str] = []
    for route, (en, hi) in measured.items():
        if route not in budget:
            failures.append(
                f"{route}: no recorded ceiling. A new prompt path ships with a "
                f"row in BUDGET (baseline, ceiling, date, reason) or not at all."
            )
            continue
        baseline, ceiling, on, _why = budget[route]
        worst = max(en, hi)
        if worst > ceiling:
            failures.append(
                f"{route}: {worst:,} tok ({'hi' if hi >= en else 'en'}) exceeds the ceiling {ceiling:,} "
                f"(+{worst - ceiling:,}; baseline {baseline:,} measured {on}). "
                f"A deliberate increase is an edit to BUDGET with a reason."
            )
        limit = baseline * (1 + max_growth_pct / 100)
        if en > limit:
            failures.append(
                f"{route}: {en:,} tok is +{(en / baseline - 1) * 100:.1f}% on the "
                f"baseline {baseline:,} (measured {on}), over the {max_growth_pct:g}% "
                f"growth allowance ({limit:,.0f}); ceiling {ceiling:,}. "
                f"#212 grew 18.5% per call with every step under a ceiling."
            )
    for route in budget:
        if route not in measured:
            failures.append(
                f"{route}: in BUDGET but not measured. A row for a path that no "
                f"longer exists is stale; a path that went missing is worse."
            )
    return failures


def natal_payload(llm) -> str:
    """The user message for PAYLOAD_FIXTURE, as generate_reading builds it, unshed."""
    from astro_ai import chart
    from astro_ai.chart import (
        compute_chart, compute_dasha_state, compute_life_chapters, compute_vedic_flags,
    )

    try:
        fx = json.loads(FIXTURES.read_text())[PAYLOAD_FIXTURE]
    except (OSError, KeyError, ValueError) as exc:
        raise CouldNotRun(f"fixture {PAYLOAD_FIXTURE!r} unreadable: {exc}") from exc
    real = chart.geocode_place
    chart.geocode_place = lambda place: _PINNED_PLACE
    try:
        c = compute_chart(fx["birth_date"], fx["birth_time"], fx["birth_place"])
        details = llm.BirthDetails(
            fx.get("name", ""), fx["birth_date"], fx["birth_time"], fx["birth_place"]
        )
        return llm._format_seeker_message(
            details, c,
            compute_vedic_flags(c, _PINNED_WHEN),
            compute_life_chapters(c),
            compute_dasha_state(c, _PINNED_WHEN),
        )
    except Exception as exc:  # noqa: BLE001 — no ephemeris, bad fixture...
        raise CouldNotRun(f"natal payload could not be computed: {type(exc).__name__}: {exc}") from exc
    finally:
        chart.geocode_place = real


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Per-route input-token budget gate (#400).")
    ap.add_argument("--max-growth-pct", type=float, default=GROWTH_PCT_DEFAULT,
                    help="fail a route that grew more than this %% over its recorded "
                    f"baseline (default {GROWTH_PCT_DEFAULT:g})")
    ap.add_argument("--prompt", action="append", default=[], metavar="STEM=PATH",
                    help="measure PATH in place of prompts/STEM.txt (e.g. natal=old.txt). "
                    "The table is not loosened and the verdict says it was overridden.")
    ap.add_argument("--prompts-dir", type=Path, default=None,
                    help="read every prompt, by file name, from this directory instead")
    args = ap.parse_args(argv)

    overrides: dict[str, Path] = {}
    for item in args.prompt:
        stem, sep, raw = item.partition("=")
        if not sep or not stem or not raw:
            ap.error(f"--prompt wants STEM=PATH, got {item!r}")
        overrides[stem] = Path(raw)

    print("Token budget gate (#400) — input tokens per prompt path, tiktoken o200k_base")
    try:
        enc = load_encoding()
        from astro_ai import llm
        from astro_ai.routes import deps

        prompts_dir = args.prompts_dir or deps.PROMPTS_DIR
        declared = route_files(deps)
        routes = {
            r: (resolve(b, prompts_dir, overrides),
                None if o is None else resolve(o, prompts_dir, overrides))
            for r, (b, o) in declared.items()
        }
        unknown = sorted(s for s in overrides if not any(
            s in (b.stem, o.stem if o else None) for b, o in declared.values()))
        if unknown:
            ap.error(f"--prompt names no prompt file: {', '.join(unknown)}")

        def count(text: str) -> int:
            return len(enc.encode(text))

        failures: list[str] = []
        for stem, path in overrides.items():
            if not path.is_file() or path.stat().st_size == 0:
                failures.append(f"override {stem}={path} is missing or empty — "
                                f"refusing to fall back to the shipped file")
        if overrides or args.prompts_dir:
            shown = [f"{s}={p}" for s, p in overrides.items()]
            if args.prompts_dir:
                shown.append(f"prompts-dir={args.prompts_dir}")
            print(f"  *** OVERRIDE ACTIVE: {', '.join(shown)}")
            print("  *** measuring files that are NOT what ships; a pass here proves nothing")
            print("  *** about the tree. The table is unchanged.")

        # Coverage is judged on the DECLARED names, not the resolved paths: an
        # override renames the file being measured (natal_prefix.txt), and
        # judging that would report natal.txt as uncovered for the wrong reason.
        extra = uncovered_prompts(declared, prompts_dir)
        for name in extra:
            failures.append(
                f"{name}: a prompt file with no route in this gate. Every prompts/*.txt "
                f"needs a BUDGET row and an entry in route_files() — a prompt cannot "
                f"ship unbudgeted."
            )

        measured: dict[str, tuple[int, int]] = {}
        # route -> (en messages, hi messages) for the two +payload rows, kept so
        # the footer can ask providers.estimate_request_tokens what the TPM
        # bucket would actually reserve, instead of a number written by hand.
        payload_messages: dict[str, tuple[list, list]] = {}
        for route, (base, overlay) in routes.items():
            try:
                measured[route] = (
                    count(llm._system_prompt(base, "en", overlay)),
                    count(llm._system_prompt(base, "hi", overlay)),
                )
            except OSError as exc:
                failures.append(f"{route}: prompt unreadable: {exc}")
        if "natal" in measured:
            payload = natal_payload(llm)
            user = count(payload)
            n_en, n_hi = measured["natal"]
            measured["natal+payload"] = (n_en + user, n_hi + user)
            base, overlay = routes["natal"]
            payload_messages["natal"] = tuple(
                [{"role": "system", "content": llm._system_prompt(base, lang, overlay)},
                 {"role": "user", "content": payload}] for lang in ("en", "hi"))
        if "rashifal_single" in measured:
            from astro_ai import chart as _chart
            # One payload PER LANGUAGE: the day signals are language-dependent,
            # so a single en payload undercounts hi (see rashifal_payload).
            payloads = {lang: rashifal_payload(llm, _chart, lang) for lang in ("en", "hi")}
            r_en, r_hi = measured["rashifal_single"]
            measured["rashifal_single+payload"] = (r_en + count(payloads["en"]),
                                                   r_hi + count(payloads["hi"]))
            base, overlay = routes["rashifal_single"]
            payload_messages["rashifal_single"] = tuple(
                [{"role": "system", "content": llm._system_prompt(base, lang, overlay)},
                 {"role": "user", "content": payloads[lang]}] for lang in ("en", "hi"))
        if "ask" in measured:
            for row, (m_en, m_hi) in ask_payloads(llm, count, routes).items():
                measured[row] = (sum(count(m["content"]) for m in m_en),
                                 sum(count(m["content"]) for m in m_hi))
                payload_messages[row] = (m_en, m_hi)
    except CouldNotRun as exc:
        print(f"  COULD NOT VERIFY: {exc}")
        print("  -> SKIPPED (exit 2). This is NOT a pass — the check did not run.")
        return 2

    failures += evaluate(measured, BUDGET, args.max_growth_pct)

    print(f"\n  {'route':<26}{'baseline':>9}{'en':>7}{'  d%':>7}{'hi':>7}{'ceiling':>9}{'headroom':>10}")
    print("  " + "-" * 75)
    for route, (en, hi) in measured.items():
        row = BUDGET.get(route)
        if row is None:
            print(f"  {route:<26}{'-':>9}{en:>7,}{'':>7}{hi:>7,}{'-':>9}{'-':>10}  NO ROW")
            continue
        baseline, ceiling, _on, _why = row
        delta = (en / baseline - 1) * 100
        print(f"  {route:<26}{baseline:>9,}{en:>7,}{delta:>+6.1f}%{hi:>7,}{ceiling:>9,}"
              f"{ceiling - max(en, hi):>+10,}")
    hi_costs = {hi - en for en, hi in measured.values()}
    print(f"\n  Hindi suffix adds {', '.join(f'{c:,}' for c in sorted(hi_costs))} tok per route "
          f"(ceiling is judged on the larger of en/hi; growth on en).")
    print("  Scope: system prompt only, except the +payload rows (system + the\n"
          "  largest golden payload, unshed). Zero LLM calls; zero runtime tokens.")
    # PRINTED, never recorded in prose. Three different "full request" figures
    # for this route reached a comment, a commit message and a PR comment on
    # the same day -- 355 tokens apart -- because each was measured by hand and
    # then frozen as text. A printed number cannot go stale.
    #
    # This asks providers.estimate_request_tokens, the function the TPM bucket
    # actually reserves against (#475), NOT the row above: the bucket adds a
    # scaffold and a per-route completion reserve on top of the message, so the
    # row and the reservation are different numbers and conflating them is how
    # the wrong figure got published in the first place.
    try:
        from astro_ai import providers as _prov
        for route, msgs in sorted(payload_messages.items()):
            n_en, n_hi = (_prov.estimate_request_tokens(m, route=route)
                          for m in msgs)
            print(f"  Reserved against the 7,400 TPM bucket on {route}: "
                  f"en {n_en:,} / hi {n_hi:,} "
                  f"(headroom {7400 - max(n_en, n_hi):,}) -- message + scaffold "
                  f"+ completion reserve, as providers.chat() reserves it.")
    except Exception as exc:  # noqa: BLE001 - a printed extra must not fail a gate
        print(f"  (bucket reservation not printed: {exc})")
    shrunk = [r for r, (en, _hi) in measured.items()
              if r in BUDGET and en < BUDGET[r][0] * (1 - args.max_growth_pct / 100)]
    if shrunk:
        print(f"  NOTE: {', '.join(shrunk)} shrank by more than {args.max_growth_pct:g}%. "
              f"Not a failure, but the stale-high baseline now widens the growth\n"
              f"  allowance. Lower it by hand in BUDGET.")

    if failures:
        print(f"\nFAIL — {len(failures)} problem(s):")
        for f in failures:
            print(f"  - {f}")
        return 1
    tail = " (OVERRIDDEN — not a statement about the tree)" if overrides or args.prompts_dir else ""
    print(f"\nPASS{tail} — {len(measured)} paths inside their recorded budget"
          f" (growth allowance {args.max_growth_pct:g}%)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
