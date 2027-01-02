#!/usr/bin/env python3
"""Keep the night's figures, whether or not the analyst wrote a report (2027-01-02).

`agent-measure` fetches GA4 and Search Console first and runs the analyst after. Its commit job
copied the figures only when a report existed, so three nights running (the Claude limit on
12-31 and 01-01, the turn limit on 01-02) good data was thrown away and nothing said so.

    save_figures.py --src /tmp/measure --out measurements

Copies every JSON file of the run that parses to a non-empty object; a cut-off file is refused and
the previous one stays. Writes `figures.json`: when each nightly file, and the report, was last
saved. detect_ops_regressions.py raises `figures-stale` from it. A refresh with no analyst job has
no `generated-at.txt` and changes nothing. A retired export needs its line removed there.
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

#: Written by the weekly /ask audit, so their age says nothing about the night.
WEEKLY = {"ask-audit.json", "ask-sample-meta.json"}
REPORT = "latest.md"


def _object(path: Path) -> dict | None:
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return doc if isinstance(doc, dict) and doc else None


def save(src: Path, out: Path) -> tuple[list[str], list[str]] | None:
    """(saved, refused), or None when this refresh holds no analyst run."""
    try:
        stamp = (src / "generated-at.txt").read_text().strip()
        datetime.fromisoformat(stamp.replace("Z", "+00:00"))
    except (OSError, ValueError):
        return None
    files = dict((_object(out / "figures.json") or {}).get("files") or {})
    saved, refused = [], []
    for p in sorted(src.glob("*.json")):
        if _object(p) is None:
            refused.append(p.name)
            continue
        shutil.copyfile(p, out / p.name)
        saved.append(p.name)
        if p.name not in WEEKLY:
            files[p.name] = stamp
    report = src / "report.md"
    if report.is_file() and report.stat().st_size:
        files[REPORT] = stamp              # the workflow copies the report itself
    (out / "figures.json").write_text(json.dumps(
        {"generated_at": stamp, "files": dict(sorted(files.items()))}, indent=2) + "\n")
    return saved, refused


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--src", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv[1:])
    r = save(a.src, a.out)
    if r is None:
        print("no analyst run in this refresh: the figures stand as they are")
        return 0
    print(f"{len(r[0])} figure file(s) saved")
    for name in r[1]:
        print(f"::warning::{name} is empty or cut off; measurements/{name} is the previous one")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
