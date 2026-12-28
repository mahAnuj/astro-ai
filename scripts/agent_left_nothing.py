#!/usr/bin/env python3
"""Fail an agent step that ended green and wrote none of the files it was asked for.

    agent_left_nothing.py --log <execution file> FILE [FILE ...]

WHY (2026-12-28): agent-design on Dec 24 and agent-sync on Dec 25 and 27 had every tool call they
needed refused, wrote nothing, and ended `success`. No alert fired, the planners went on reading
chief's guidance of Dec 22, and the week of Dec 28 began with no growth goals. The workflows only
printed "treat this run as having produced nothing".

It also says WHAT was refused: the tool's name and, for Bash, the program, when it is one of
PROGRAMS, with counts. Nothing else is printed. The logs are public, and a command can carry text
from anywhere, a secret as its first word included (#2325).

Exit 0 every FILE is there and not empty, 1 one is missing.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

PROGRAMS = frozenset("awk bash cat cd cp curl date echo export find for gcloud gh git grep head jq ls mkdir "
                     "mv node npm printf python python3 rg sed sh sort tail tee test uv wc".split())


def refused(log: str) -> str:
    """`Bash (gh) x3, Write x1` from claude-code-action's execution file, or why it cannot say."""
    try:
        turns = json.loads(Path(log).read_text(encoding="utf-8"))
        # A result with no list is a log whose shape changed, not a run that was refused nothing.
        calls = [d for t in turns if t.get("type") == "result" for d in t["permission_denials"] or []]
        names = Counter()
        for d in calls:
            d = d if isinstance(d, dict) else {}
            name = re.sub(r"[^\w-]", "", str(d.get("tool_name") or "?"))[:40]
            given = d.get("tool_input")
            words = str(given.get("command") or "").split() if isinstance(given, dict) else []
            names[f"{name} ({words[0]})" if words and words[0] in PROGRAMS else name] += 1
    except (OSError, ValueError, AttributeError, KeyError, TypeError):
        return "the run's own log could not be read, so what was refused is unknown"
    if not names:
        return "no tool call was refused"
    return "refused: " + ", ".join(f"{n} x{c}" for n, c in names.most_common())


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--log", default="", help="the step's `execution_file` output")
    ap.add_argument("files", nargs="+")
    a = ap.parse_args(argv[1:])
    missing = [f for f in a.files if not (Path(f).is_file() and Path(f).read_text(errors="replace").strip())]
    if not missing:
        print("written: " + ", ".join(a.files))
        return 0
    print(f"::error::the agent ended without writing {', '.join(missing)} ({refused(a.log)})")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
