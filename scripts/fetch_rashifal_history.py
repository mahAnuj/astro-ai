#!/usr/bin/env python3
"""Copy the last seven days' published readings into a folder, for the writer to see.

The nightly job tells the writer to differ from earlier days and, until
2026-12-30, never showed it one. This runs in the workflow's `prepare` job, which
has storage credentials and no agent; the job that runs the agent gets the files
and no credentials.

A day that cannot be read is skipped and named. Nothing here can fail the night:
exit 0 even with no file at all, because a brief with no history still makes
twelve readings.

Usage:
    uv run python scripts/fetch_rashifal_history.py --date 2027-01-10 --out .rashifal-history
"""
from __future__ import annotations

import argparse
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from astro_ai import storage                                              # noqa: E402
from astro_ai.rashifal_derive import HISTORY_DAYS, combined_keys          # noqa: E402

#: The storage key carries a fingerprint of the prompt file, so readings written
#: before a prompt change sit under the old one. Without this the first week after
#: any change would start with no memory. Add the old value when the prompt changes.
OLDER_FINGERPRINTS = ("v4093f8a21",)


def keys_for(lang: str, day: str) -> list[str]:
    """The names a day's readings may be stored under, newest prompt first."""
    current = combined_keys(lang, day)[1]
    return [current] + [k for fp in OLDER_FINGERPRINTS
                        if (k := f"rashifal/{day}-{lang}-{fp}.txt") != current]


def fetch(today_iso: str, out: Path, langs=("en", "hi")) -> int:
    out.mkdir(parents=True, exist_ok=True)
    found = 0
    for lang in langs:
        for back in range(1, HISTORY_DAYS + 1):
            day = (date.fromisoformat(today_iso) - timedelta(days=back)).isoformat()
            try:
                text = next((t for k in keys_for(lang, day) if (t := storage.get(k))), None)
            except Exception as exc:  # noqa: BLE001 - see docstring
                print(f"{day} {lang}: could not read ({exc.__class__.__name__})")
                continue
            if not text or not text.strip():
                print(f"{day} {lang}: nothing stored")
                continue
            (out / f"{day}-{lang}.txt").write_text(text, encoding="utf-8")
            found += 1
    return found


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--date", required=True, help="the IST day being written, YYYY-MM-DD")
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    found = fetch(args.date, args.out)
    print(f"earlier readings copied: {found} of {2 * HISTORY_DAYS}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
