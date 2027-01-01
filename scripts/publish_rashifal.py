#!/usr/bin/env python3
"""Validate a generated rashifal document and, only if it passes, publish it (#515).

This is the safety gate of the nightly Claude Code job, and the gate matters
more than the generation. A malformed blob is **worse than no blob**: the app
reads GCS first (`_shared_three_tier`), so a bad document is a cache HIT. It
suppresses the Groq fallback and ships broken text for a whole day, to the
page and to every subscriber, with nothing raising an error anywhere. This
route already has a 21-day silent outage in its history (2026-08-01..08-21).

So the contract is: **publish a complete, clean document or publish nothing.**
Writing nothing is a success condition, not a failure — `/admin/warm-rashifal`
runs 90 minutes later and generates via Groq exactly as it does today. There is
no flag to leave in the wrong position.

Checks, in order, all of them fatal:
  1. Exactly 12 sections parse, each attributable to exactly ONE distinct rashi.
  2. Every body is inside the prompt's own word range.
  3. No body names a planet the prompt forbids.
  4. No body names Rahu Kaal / Abhijit, or any clock time (#513).
  5. No markdown survived (the page renders raw under `whitespace-pre-line`).
  6. Every body is in one language, the one it is published for (2027-01-01).

Then one check that is REPORTED, not fatal (#513): English only, each rashi's
opening sentence against yesterday's published reading of the same rashi.
`opening_notes` says why it is not fatal yet.

Usage:
    uv run python scripts/publish_rashifal.py --lang en --file /tmp/rashifal-en.txt
    uv run python scripts/publish_rashifal.py --lang en --file ... --dry-run

Exit codes:
    0  published (or validated, with --dry-run)
    3  valid, but repeats earlier advice (only with --repeats rewrite): rewrite
       the readings named, nothing was written
    1  validation failed — nothing was written, let the Groq path run
    2  could not reach storage — nothing was written, same consequence
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from astro_ai import storage                                              # noqa: E402
from astro_ai.rashifal_quality import wrong_language                      # noqa: E402
from astro_ai.rashifal_quality import (NAKSHATRAS, check_reading, missing_reader_lines,
                                      opening_repeats, tone_conflicts)
from astro_ai.rashifal_derive import (combined_keys, load_history,  # noqa: E402
                                      parse_sectioned_reading, sections_by_rashi)
from astro_ai.rashifal_memory import (ADVICE, MAX_SIGNS_SHARING,          # noqa: E402
                                      advice_in, advice_repeats)

# The prompt asks for 120-160 words. The gate is deliberately wider than the
# instruction: a reading at 118 words is a style miss, not a reason to drop the
# whole day back to Groq. It is narrow enough to catch a truncated generation
# (the real failure, and what an interrupted job produces) and a runaway one.
# 2026-11-09: raised from 220 for the eight labelled lines (8 x <20 words) that
# now follow the 80-130 word reading.
_MIN_WORDS, _MAX_WORDS = 90, 330

# `Rahu` is matched only when NOT followed by `Kaal`, so the window ban below
# reports it once rather than twice.
_PLANETS = re.compile(
    r"\b(Sun|Moon|Jupiter|Saturn|Mercury|Mars|Venus|Ketu)\b|\bRahu\b(?!\s+Kaal)")
# Hard clock times AND the soft clocks the old prompt used to teach.
_CLOCK = re.compile(
    r"\b\d{1,2}\s*(?:[:.]\d{2})?\s*(?:am|pm|a\.m\.|p\.m\.)\b"
    r"|\b(?:mid[- ]morning|near midday|before noon|after noon|midday)\b",
    re.I)
_WINDOWS = re.compile(r"\bRahu\s+Kaal\b|\bAbhijit\b", re.I)
_MARKDOWN = re.compile(r"\*\*|__|`")


# --- Grounding and style: ONE definition, in src/astro_ai/rashifal_quality.py -
#
# The checks used to live here. They moved to `src/` so the SERVING path can
# run them too: scripts/ is not copied into the image (the Dockerfile takes
# pyproject.toml, uv.lock, README.md and src/), so anything only this file knew
# was a rule the Groq fallback could never be measured against. Two copies of a
# rule set is how one of them silently stops matching.
#
# Measured over 252 published readings / 21 days before any of this existed,
# so these are rates the gate holds, not fears:
#
#   predicts a specific event ....... 0.0%      names a planet .......... 31.0%
#   absolute / guaranteed claim ..... 0.0%      ("may feel", same prompt)  2.0%
#   health directive ................ 0.0%
#   money directive ................. 0.4%  one "invest in", 2026-10-20 Libra
#   fear framing .................... 0.0%
#   names a tithi not today's ....... 0.0%
#   names a nakshatra not today's ... 0.4%  2026-10-16 Scorpio said Jyeshtha,
#                                           the Moon was in Mula
#
# Here they BLOCK, because the nightly job publishes 24 readings or none and a
# refusal costs nothing -- Groq generates the day at 01:00 UTC instead. On the
# serving path they only measure; rashifal_quality's docstring says why.


def _todays_sky(day: str) -> tuple[str, str]:
    """(tithi name, Moon nakshatra) for an IST day, or ("", "") if unavailable.

    Computed, never taken from the document being checked -- the whole point is
    an independent answer to compare the prose against.
    """
    try:
        import swisseph as swe
        from astro_ai.chart import compute_chart, compute_panchang
        d = date.fromisoformat(day)
        natal = compute_chart("2000-01-01", "12:00", "Mumbai, India")
        tithi = compute_panchang(
            natal, when=datetime(d.year, d.month, d.day, 9, 0,
                                 tzinfo=ZoneInfo("Asia/Kolkata"))).tithi_name or ""
        lon = swe.calc_ut(swe.julday(d.year, d.month, d.day, 3.5), swe.MOON,
                          swe.FLG_SIDEREAL | swe.FLG_SWIEPH)[0][0]
        return tithi, NAKSHATRAS[int(lon // (360 / 27)) % 27]
    except Exception:  # noqa: BLE001 - absence disables the check, never the publish
        print("publish_rashifal: could not compute today's sky; the tithi and "
              "nakshatra checks are SKIPPED for this run.", file=sys.stderr)
        return "", ""


def _todays_evidence(day: str) -> dict[int, tuple[dict[str, tuple[int, int]], int]]:
    """{rashi index: ({group: (favourable, total)}, favourable grahas of 9)}.

    The SAME computation the brief hands the writer -- the neutral chart, the
    day's pinned moment, `area_ratings_for_rashi` + `reader_groups_for_rashi` --
    so the tone check judges the reading against exactly what it was told.
    {} when unavailable: absence disables the check, never the publish.
    """
    try:
        from astro_ai.chart import (area_ratings_for_rashi, compute_chart,
                                    compute_transit_snapshot, gochara_for_rashi,
                                    reader_groups_for_rashi, rashifal_day_moment)
        transit = compute_transit_snapshot(compute_chart("2000-01-01", "12:00", "Mumbai, India"),
                                           when=rashifal_day_moment(date.fromisoformat(day)))
        out = {}
        for i in range(12):
            groups = {g["area"]: (g["favourable"], g["total"]) for g in
                      area_ratings_for_rashi(i, transit) + reader_groups_for_rashi(i, transit)}
            fav = sum(1 for e in gochara_for_rashi(i, transit) if e["verdict"] == "favourable")
            out[i] = (groups, fav)
        return out
    except Exception:  # noqa: BLE001 - see docstring
        print("publish_rashifal: could not compute today's evidence; the tone check "
              "is SKIPPED for this run.", file=sys.stderr)
        return {}


def llm_name(idx: int) -> str:
    from astro_ai.llm import _RASHI_ANCHORS
    return _RASHI_ANCHORS[idx]["en"]


def grounding_fails(title: str, body: str, tithi: str, nakshatra: str) -> list[str]:
    """Every style and grounding problem in one reading, named by its rashi."""
    name = title.split("/")[0].strip() or title.strip()
    found = check_reading(body, tithi=tithi, nakshatra=nakshatra)
    return [f"{name}: {m}" for m in found["grounding"] + found["style"]]


def validate(text: str, day: str = "", lang: str = "") -> list[str]:
    """Every problem found, as human-readable lines. Empty list = publishable."""
    fails: list[str] = []
    sections = parse_sectioned_reading(text or "")
    attributed = sections_by_rashi(text or "")

    if len(sections) != 12:
        fails.append(f"{len(sections)} section(s) parsed, need exactly 12")
    if len(attributed) != 12:
        # The stricter of the two: `sections_by_rashi` drops a rashi that has
        # no section or two, so this catches a duplicated or misnamed heading
        # that a bare count would wave through.
        fails.append(f"{len(attributed)} rashi/rashis attributable to exactly one "
                     f"section, need 12 — a heading is missing, duplicated or misspelt")

    tithi, nakshatra = _todays_sky(day) if day else ("", "")
    evidence = _todays_evidence(day) if day else {}
    index_of = {i: body for i, body in attributed.items()}
    for idx, body in index_of.items():
        if idx in evidence:
            name = llm_name(idx)
            fails += [f"{name}: {c}" for c in tone_conflicts(body, *evidence[idx])]
    for title, body in sections:
        name = title.split("/")[0].strip() or title.strip()
        fails += grounding_fails(title, body, tithi, nakshatra)
        if foreign := wrong_language(body, lang):
            fails.append(f"{name}: not all in the page's language ({lang}): {foreign!r}")
        gone = missing_reader_lines(body)
        if gone:
            fails.append(f"{name}: missing the line(s) {', '.join(gone)} -- every reading ends "
                         f"with the eight labelled lines the prompt lists")
        words = len(body.split())
        if not _MIN_WORDS <= words <= _MAX_WORDS:
            fails.append(f"{name}: {words} words, outside {_MIN_WORDS}-{_MAX_WORDS}")
    return fails


def opening_notes(text: str, previous_text: str) -> list[str]:
    """One line per rashi whose opening sentence repeats yesterday's (#513).

    REPORTED, NOT FATAL, deliberately. Every check in `validate` can be answered
    by regenerating; this one has no measured base rate yet (the stored history
    was not readable when it was written), and a fatal check with an unknown
    firing rate would drop whole days to the Groq fallback. The job log carries
    the lines, so the rate becomes a number; make it fatal only once it is one.
    English only -- `opening_repeats` documents why. An empty `previous_text`
    (no blob for yesterday under today's prompt fingerprint) yields no notes.
    """
    before = {_rashi_of(t): b for t, b in parse_sectioned_reading(previous_text or "")}
    notes = []
    for title, body in parse_sectioned_reading(text or ""):
        shared = opening_repeats(before.get(_rashi_of(title), ""), body)
        if shared:
            notes.append(f"{_rashi_of(title)}: opening shares {', '.join(shared)} "
                         f"with yesterday's")
    return notes


def repeat_notes(text: str, history: list[dict[int, str]]) -> list[str]:
    """Every reading that repeats its sign's last seven days, named by rashi (#513).

    Both languages, and the ADVICE rather than the wording: `rashifal_memory` says
    why. NEVER a reason to refuse the day. A refusal hands it to the backup writer,
    which repeats more, so the writer is asked to rewrite (`--repeats rewrite`)
    and whatever is left afterwards is published and logged (`--repeats report`).
    """
    notes: list[str] = []
    sections = sections_by_rashi(text or "")
    for idx, body in sorted(sections.items()):
        previous = [day.get(idx, "") for day in history]
        notes += [f"{llm_name(idx)}: {r}" for r in advice_repeats(body, previous)]
    if len(sections) == 12:   # one regenerated sign cannot be compared with eleven others
        for key, (name, _en, _hi) in ADVICE.items():
            carrying = [llm_name(i) for i, b in sorted(sections.items()) if key in advice_in(b)]
            if len(carrying) > MAX_SIGNS_SHARING:
                notes.append(f"{len(carrying)} of 12 signs say \"{name}\" today (at most "
                             f"{MAX_SIGNS_SHARING}): {', '.join(carrying)}")
    return notes


# The rashifal day is the IST day, and this job runs when the two calendars
# DISAGREE. At 22:00 UTC the runner's own `date.today()` is still yesterday,
# while `compute_panchang(natal, when=None)` resolves the day through
# `datetime.now(ZoneInfo("Asia/Kolkata"))` and returns tomorrow's. Taking the
# runner's date would write tomorrow's panchang under yesterday's key -- a
# cache HIT on the wrong day, which is the one failure mode this whole job is
# built to avoid. So the default is computed in IST, never from the runner.
def _ist_today() -> str:
    return datetime.now(ZoneInfo("Asia/Kolkata")).date().isoformat()


RUNS_KEY = "rashifal_runs.json"
RUNS_KEEP_DAYS = 14
# 12 rashis x 2 languages. The unit the owner asked to see on /admin/ops is the
# READING, not the job: "24/24 successful" or "23/24".
READINGS_PER_DAY = 24


def _record_run(day: str, lang: str, sections: int) -> None:
    """Note a published language on the day's run record. Never raises.

    Written only on a successful publish, so the record says what Claude
    actually put in the bucket -- not what a job reported about itself. A day
    with no entry means Claude published nothing and Groq generated it, which
    is the designed fallback and is exactly how /admin/ops should read it.

    Failing to record must never fail the publish: the reading is already live
    and a missing dashboard row is not worth losing it over.
    """
    def mutate(doc):
        doc = doc if isinstance(doc, dict) else {}
        entry = doc.setdefault(day, {})
        entry[lang] = {"sections": sections, "source": "claude",
                       "at": datetime.now(timezone.utc)
                                 .replace(microsecond=0).isoformat()}
        for stale in sorted(doc)[:-RUNS_KEEP_DAYS]:
            doc.pop(stale, None)
        return doc

    # update_json RETURNS None on failure rather than raising (2026-11-08). This
    # printed "recorded ->" either way, so the job log claimed a record that
    # /admin/ops then could not find ("no run recorded" beside a green job).
    # The publish still never fails over it; the log and the step summary now
    # say the record is missing, as a ::warning:: the run page shows.
    try:
        written = storage.update_json(RUNS_KEY, mutate, default={})
    except Exception as exc:  # noqa: BLE001 - the reading is already published
        written, why = None, f"{exc.__class__.__name__}: {exc}"
    else:
        why = "storage.update_json returned None (no bucket, or the write was refused)"
    if written is None:
        print(f"::warning::publish_rashifal: the run record {RUNS_KEY} was NOT written ({why}). "
              f"The reading IS published and serving; /admin/ops will show no run for {day}.")
        return
    print(f"recorded -> {RUNS_KEY}[{day}][{lang}] = {sections} sections")


def _rashi_of(title: str) -> str:
    """The English slug a section heading belongs to ("aries"), or ""."""
    return (title or "").split("/")[0].strip().lower()


def merge_into_day(new_text: str, existing_text: str) -> str:
    """Splice regenerated sections into the day's existing twelve.

    Regenerating ONE rashi must never publish a one-section document: the app
    reads GCS first, so that blob would be a cache HIT and eleven readings
    would vanish for the day. So a partial file is merged into what is already
    published, in the existing order, and the RESULT is what gets validated --
    which means a merge still has to produce twelve clean sections or nothing
    is written.

    A section whose rashi is not already in the day is appended rather than
    dropped; validation then rejects the document if that made thirteen, which
    is the right outcome for a heading nobody can place.
    """
    replacements = {_rashi_of(title): (title, body)
                    for title, body in parse_sectioned_reading(new_text or "")}
    out, seen = [], set()
    for title, body in parse_sectioned_reading(existing_text or ""):
        slug = _rashi_of(title)
        out.append(replacements.get(slug, (title, body)))
        seen.add(slug)
    for slug, pair in replacements.items():
        if slug not in seen:
            out.append(pair)
    return "\n\n".join(f"## {title}\n\n{body.strip()}" for title, body in out) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--lang", default="en", choices=("en", "hi"))
    ap.add_argument("--file", required=True, type=Path)
    ap.add_argument("--date", default=_ist_today())
    ap.add_argument("--dry-run", action="store_true",
                    help="validate and report, write nothing")
    ap.add_argument("--merge", action="store_true",
                    help="splice these sections into the day's published document "
                         "instead of replacing it — for regenerating one rashi")
    ap.add_argument("--history", type=Path, default=None,
                    help="folder of earlier days' readings, from fetch_rashifal_history.py")
    ap.add_argument("--repeats", choices=("report", "rewrite"), default="report",
                    help="'rewrite' exits 3 when advice repeats, so the writer fixes it; "
                         "'report' prints the repeats and carries on")
    args = ap.parse_args()

    if not args.file.is_file():
        print(f"publish_rashifal: no such file: {args.file}", file=sys.stderr)
        return 1
    text = args.file.read_text(encoding="utf-8", errors="replace")
    _cache_key, storage_key = combined_keys(args.lang, args.date)

    if args.merge:
        existing = storage.get(storage_key) or ""
        if not existing.strip() and not args.dry_run:
            print(f"publish_rashifal: --merge, but nothing is published at "
                  f"{storage_key} yet. There is no day to splice into; run the "
                  f"full twelve first.", file=sys.stderr)
            return 1
        if not existing.strip():
            # DRY RUN WITH NOTHING PUBLISHED. Refusing here is right when we
            # are about to write -- a one-section blob would be a cache hit
            # that hides eleven rashis. But a dry run writes nothing, and the
            # reason to run one rashi by hand is to READ it. So check the
            # reading on its own and say plainly what was not checked.
            #
            # Found by the owner's second dispatch (40081709799): the agent
            # wrote the file correctly and this exited 1 before anything could
            # be inspected, which made a working run look like a broken one.
            print(f"--merge: nothing published at {storage_key} yet, so there "
                  f"is no day to splice into.\n"
                  f"This is a DRY RUN, so the reading below is checked ON ITS "
                  f"OWN instead. The 12-section requirement is NOT applied and "
                  f"NOT satisfied — publishing still needs a full day first.\n")
            args.merge = False
            fails = [f for f in validate(text, args.date, args.lang)
                     if "need exactly 12" not in f and "attributable" not in f]
            print(f"lang={args.lang} date={args.date}")
            print(f"key={storage_key}")
            print(f"sections in this file: {len(parse_sectioned_reading(text))}")
            if fails:
                print(f"\nPROBLEMS in the reading itself ({len(fails)}):")
                for f in fails:
                    print(f"  - {f}")
                return 1
            print("\nOK — the reading breaks none of the output rules. "
                  "Section count deliberately not judged; see above.")
            return 0
        before = len(parse_sectioned_reading(existing))
        incoming = [t for t, _ in parse_sectioned_reading(text)]
        text = merge_into_day(text, existing)
        print(f"merged {len(incoming)} section(s) into {before} already published: "
              f"{', '.join(_rashi_of(t) for t in incoming) or '(none)'}")

    fails = validate(text, args.date, args.lang)
    print(f"lang={args.lang} date={args.date}")
    print(f"key={storage_key}")
    print(f"bytes={len(text.encode('utf-8'))} sections={len(parse_sectioned_reading(text))}")

    if fails:
        print(f"\nREFUSED — {len(fails)} problem(s), nothing written:")
        for f in fails:
            print(f"  - {f}")
        print("\nThis is not an error to route around. /admin/warm-rashifal will "
              "generate today's reading via Groq at 01:00 UTC, which is the "
              "designed fallback. Writing a partial document here would be a "
              "cache HIT and would suppress it.")
        return 1

    print("\nOK — 12 sections, all attributable, none naming a planet, "
          "a window, a clock time or carrying markdown.")
    if args.lang == "en":
        try:
            yesterday = (date.fromisoformat(args.date) - timedelta(days=1)).isoformat()
            prior = storage.get(combined_keys(args.lang, yesterday)[1]) or ""
            notes = opening_notes(text, prior) if prior.strip() else []
            print(f"cross-day openings (not fatal): "
                  f"{len(notes) if prior.strip() else 'yesterday unreadable, not checked'}")
            for n in notes:
                print(f"  - {n}")
        except Exception as exc:  # noqa: BLE001 - a measurement never blocks the publish
            print(f"publish_rashifal: cross-day check skipped ({exc}).", file=sys.stderr)
    history = load_history(args.history, args.lang, args.date)
    known = sum(bool(d) for d in history)
    if not known:
        print("repeated advice: no earlier readings to compare with, not checked")
    else:
        repeats = repeat_notes(text, history)
        print(f"repeated advice against the last {known} day(s): {len(repeats)} to rewrite")
        for n in repeats:
            print(f"  - {n}")
        if repeats and args.repeats == "rewrite":
            print("\nREWRITE the readings named above so each says something it has not said "
                  "lately, then run this again. Nothing written.")
            return 3
    if args.dry_run:
        print("--dry-run: nothing written.")
        return 0

    print(f"store: {storage.describe_store()}")
    if not storage.put(storage_key, text):
        print("publish_rashifal: storage.put returned False — nothing is cached. "
              "The Groq path will run.", file=sys.stderr)
        return 2
    print(f"published -> {storage_key}")
    _record_run(args.date, args.lang, len(parse_sectioned_reading(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
