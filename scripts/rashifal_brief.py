#!/usr/bin/env python3
"""Emit the EXACT prompt the runtime would send, as a brief for a writer (#515).

The nightly Claude Code job generates the day's twelve readings instead of
Groq. The one thing it must not do is carry its own copy of the prompt: a
second copy drifts, and then the job is writing to a cache key whose content
no longer matches what `rashifal_single.txt` says it is. So nothing here
composes a prompt. It calls `llm._system_prompt` and the same day-signal and
transit builders `_generate_rashifal_single` calls, and prints what they
produce.

`combined_keys` is called for the same reason, and its own docstring already
states it: "Two copies of these f-strings is a derive path that silently reads
a key nobody writes." The key printed here is the key the app reads.

Usage:
    uv run python scripts/rashifal_brief.py --lang en > /tmp/brief-en.md
    uv run python scripts/rashifal_brief.py --lang en --key-only

Exit codes:
    0  brief written
    2  the chart/panchang/transit could not be computed — the caller must NOT
       fall back to inventing a brief; it must write nothing and let the Groq
       path run.
"""
from __future__ import annotations

import argparse
import sys
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from astro_ai import festivals, llm                      # noqa: E402
from astro_ai.chart import (compute_chart, compute_panchang,              # noqa: E402
                            compute_transit_snapshot, rashifal_day_moment)
from astro_ai.rashifal_derive import combined_keys, load_history          # noqa: E402
from astro_ai.rashifal_memory import told_block                           # noqa: E402
from astro_ai.routes.deps import RASHIFAL_PROMPT_PATH                     # noqa: E402

# The same neutral reference chart `send_daily_rashifal` uses. The rashifal is
# generic across users, so it is computed once against a fixed location; the
# panchang and transit it feeds are resolved for TODAY, not for 2000-01-01
# (`compute_panchang(natal, when=None)` reads `datetime.now`).
_NEUTRAL = ("2000-01-01", "12:00", "Mumbai, India")


# The rashifal day is the IST day, and this job runs when the two calendars
# DISAGREE. At 22:00 UTC the runner's own `date.today()` is still yesterday,
# while `compute_panchang(natal, when=None)` resolves the day through
# `datetime.now(ZoneInfo("Asia/Kolkata"))` and returns tomorrow's. Taking the
# runner's date would write tomorrow's panchang under yesterday's key -- a
# cache HIT on the wrong day, which is the one failure mode this whole job is
# built to avoid. So the default is computed in IST, never from the runner.
def _ist_today() -> str:
    return datetime.now(ZoneInfo("Asia/Kolkata")).date().isoformat()


def build(lang: str, today_iso: str, rashi: str = "all",
          history_dir: Path | None = None) -> tuple[str, str]:
    """(storage key, brief markdown) for one language, all twelve or one rashi.

    `rashi` is an English slug ("aries") or "all". A single-rashi brief exists
    for regenerating one bad reading without redoing the day; the publisher
    then runs with --merge, which splices it into the published twelve and
    validates the RESULT, so a one-section document can never reach the bucket
    on its own.
    """
    natal = compute_chart(*_NEUTRAL)
    today = date.fromisoformat(today_iso)
    # PINNED to `today`, never now(): this job runs at 22:00 UTC for the IST
    # day that is just starting, and the page serves the result for the next
    # 24 hours. Under now() the published prose and the page's own panel are
    # computed from different skies by design -- the defect QA measured on the
    # serving path (9 of 90 days) in its guaranteed form. rashifal_day_moment
    # is the one definition every Rashifal artefact shares.
    transit = compute_transit_snapshot(natal, when=rashifal_day_moment(today))
    panchang = compute_panchang(natal, when=rashifal_day_moment(today))

    signals = llm._build_rashifal_day_signals(
        transit, today_iso, lang, panchang, festivals.festival_for_date(today))
    day_signals_block = "\n".join(f"- {s}" for s in signals)
    transit_block = llm.format_transit_for_prompt(transit)
    _cache_key, storage_key = combined_keys(lang, today_iso)

    parts = [
        f"# Rashifal brief — {today_iso}, lang={lang}",
        "",
        "Everything below is generated from the running code. Do not edit it, "
        "do not summarise it, and do not substitute your own wording for any "
        "of it — it is the same text the live path sends.",
        "",
        f"**Storage key the app will read:** `{storage_key}`",
        "",
        "## SYSTEM PROMPT — follow it exactly, including every DO NOT",
        "",
        "```",
        llm._system_prompt(RASHIFAL_PROMPT_PATH, lang),
        "```",
        "",
        "## The twelve user messages",
        "",
        "Write one reading per message, in this order. Each must begin with its "
        "own `## ` heading exactly as the message states.",
        "",
    ]
    wanted = [a for a in llm._RASHI_ANCHORS
              if rashi == "all" or a["en"].lower() == rashi.lower()]
    if not wanted:
        raise ValueError(f"no such rashi: {rashi!r}")
    if rashi != "all":
        parts += [f"**Regenerating ONE rashi ({wanted[0]['en']}).** The other eleven "
                  f"stay as published; your text is spliced into them and the whole "
                  f"day is re-validated. Write only this one.", ""]
    history = load_history(history_dir, lang, today_iso)
    print("rashifal_brief: earlier readings found for "
          f"{sum(bool(d) for d in history)} of {len(history)} days", file=sys.stderr)
    for anchor in wanted:
        idx = llm._RASHI_ANCHORS.index(anchor)
        told = told_block([d.get(idx, "") for d in history])
        parts += [f"### {anchor['en']} / {anchor['sa']}", "", "```",
                  user_message(anchor, day_signals_block, transit_block, transit, today_iso, told),
                  "```", ""]
    # TRIAL ONLY (2027-01-01): the same words the workflow's own prompt will carry.
    parts += ["## Two changes to your instructions, for this brief", "",
              "Rule 5 reads: Make the twelve differ from EACH OTHER and from the last seven days, "
              "which each message shows you under ALREADY READ. Differ in the ADVICE, not just the "
              "words: the readings of December 2026 were newly worded daily and told people to rest, "
              "speak softly and finish old work in most of them.", "",
              "The check you run on your own work also lists advice this sign's readers have been "
              "given lately, and things about the day they were told yesterday (leave those out). Rewrite each one so it says something else that is true of today's "
              "evidence; do not reword the same advice. Stop after four rounds: a repeat that is "
              "left is published and logged, never a reason to leave the file out.", ""]
    return storage_key, "\n".join(parts)


def user_message(anchor: dict, day_signals_block: str, transit_block: str,
                 transit, today_iso: str, told: str = "") -> str:
    """The per-rashi user message, built by the SAME function and with the SAME
    per-rashi arguments `llm.generate_rashifal` gives each of its twelve calls:
    `_format_rashifal_message` with this rashi's gochara block and today's
    rotated shape.

    It used to call `llm._rashifal_user_message`, a helper that never existed,
    and fall back to a hand-written copy of the message that predated #513 and
    #523. Measured 2026-11-09: every nightly brief therefore carried no
    TODAY'S GOCHARA block, no SHAPE FOR TODAY and no gochara-agreement rule, so
    the Claude job wrote prose that could not agree with the counts and Chandra
    Bala printed beside it -- the owner's "doesn't make any sense". The docstring
    of that copy cited `tests/test_rashifal_brief.py` as pinning the two
    together; that file did not exist. It does now.
    """
    idx = llm._RASHI_ANCHORS.index(anchor)
    return llm._format_rashifal_message(
        anchor, day_signals_block, transit_block, llm._gochara_block(idx, transit),
        llm._RASHIFAL_SHAPES[llm._rotation_index(today_iso, idx, len(llm._RASHIFAL_SHAPES))],
        told)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--lang", default="en", choices=("en", "hi"))
    ap.add_argument("--date", default=_ist_today())
    ap.add_argument("--rashi", default="all",
                    help="English slug (aries, taurus, ...) or 'all'")
    ap.add_argument("--key-only", action="store_true",
                    help="print just the GCS storage key and exit")
    ap.add_argument("--history", type=Path, default=Path("trial-history"),  # TRIAL ONLY
                    help="folder of earlier days' readings, from fetch_rashifal_history.py")
    args = ap.parse_args()
    try:
        key, brief = build(args.lang, args.date, args.rashi, args.history)
    except Exception as exc:  # noqa: BLE001 — the caller must write nothing
        print(f"rashifal_brief: could not build the brief: {exc}", file=sys.stderr)
        return 2
    print(key if args.key_only else brief)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
