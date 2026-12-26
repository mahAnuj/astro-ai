#!/usr/bin/env python3
"""Write each Moon sign's story for one year as template files the page includes (`astro_ai/rashi_story.py`).

    uv run python scripts/build_rashi_story.py 2027            # write the 24 files (12 signs, English and Hindi)
    uv run python scripts/build_rashi_story.py 2027 --check    # write nothing; exit 1 if a file is not what the code says

Never edit an output file by hand: change `rashi_story_text.py` (the words) or `rashi_story.py` (the rules) and run this
again. `tests/test_rashi_story.py` compares the files with a fresh run, so a hand edit or a forgotten re-run is red.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from astro_ai.rashi_story import LANGS, SLUGS, sky, story, to_html, year  # noqa: E402

OUT = ROOT / "src" / "astro_ai" / "templates" / "rashi_story"


def files(y: int, positions=None) -> dict[Path, str]:
    """Path -> content for every sign and language. `positions` is computed from the ephemeris unless given."""
    period = year(y)
    positions = positions or sky(period)
    stories = {slug: story(i, positions, period) for i, slug in enumerate(SLUGS)}
    return {OUT / str(y) / f"{slug}.{lang}.html": to_html(blocks, lang, f"{slug}-{y}")
            for slug, blocks in stories.items() for lang in LANGS}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("year", type=int)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    stale = [(p, text) for p, text in files(args.year).items()
             if not p.exists() or p.read_text(encoding="utf-8") != text]
    for path, text in stale:
        print(("stale  " if args.check else "wrote  ") + str(path.relative_to(ROOT)))
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
    print(f"{len(stale)} of {12 * len(LANGS)} files {'differ' if args.check else 'written'}")
    return 1 if args.check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
