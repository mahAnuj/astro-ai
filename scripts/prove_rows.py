#!/usr/bin/env python3
"""Prove the mutation rows a change adds, in seconds instead of the sweep's hour (#821).

WHY
---
`mutate_behaviour_suite.py --changed-since` runs every row that touches a changed file, plus a
control run of the whole suite. On an Actions runner that is an hour or more: on 2026-12-25 the
build for #2179 finished its code in 24 minutes, then waited 67 more for a local sweep of 412 rows.
Its token expired, and only the rescue step saved the work. GitHub runs that same sweep on every
PR, on eight machines. All a build needs first is that the rows it wrote are caught.

    uv run python scripts/prove_rows.py scripts/mutations/<area>.py [<label prefix>]

For each row: the test it names passes on the code as it is, and fails with the row's edit made in
a copy. The repository is not touched. Exit 0 all caught, 1 a row is not, 2 could not run.
"""
from __future__ import annotations

import concurrent.futures
import importlib.util
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP = shutil.ignore_patterns(".git", ".venv", "node_modules", "__pycache__", "worktrees", ".pytest_cache")
TIMEOUT_S = 300


def load(path: Path) -> list[tuple]:
    spec = importlib.util.spec_from_file_location("rows_to_prove", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return list(module.MUTATIONS)


def test_id(root: Path, test: str) -> str | None:
    """`tests/test_x.py::test_name` for a row's test. None: no such test, or more than one."""
    name = test.split("[", 1)[0]
    files = [p for p in sorted((root / "tests").rglob("test_*.py"))
             if re.search(rf"^\s*(?:async )?def {re.escape(name)}\(", p.read_text(errors="replace"), re.M)]
    return f"{files[0].relative_to(root)}::{name}" if len(files) == 1 else None


def passes(root: Path, node: str) -> bool | None:
    """True or False, or None when pytest did not run the test at all."""
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", node],
                       cwd=root, capture_output=True, text=True, timeout=TIMEOUT_S)
    return {0: True, 1: False}.get(r.returncode)


def prove(root: Path, row: tuple) -> str:
    _label, rel, old, new, test = row
    node = test_id(root, test)
    if node is None:
        return f"NOT RUN: {test} is not one test in tests/"
    if passes(root, node) is not True:
        return f"NOT RUN: {test} does not pass on the code as it is"
    with tempfile.TemporaryDirectory(prefix="prove-rows-") as tmp:
        copy = Path(tmp) / "repo"
        shutil.copytree(root, copy, ignore=SKIP, symlinks=True)
        target = copy / rel
        source = target.read_text()
        if source.count(old) != 1:
            return f"NOT RUN: its anchor is in {rel} {source.count(old)} times"
        target.write_text(source.replace(old, new))
        after = passes(copy, node)
    return {False: "CAUGHT", True: "MISSED"}.get(after, "NOT RUN: pytest could not run the edited copy")


def main(argv: list[str], root: Path = ROOT) -> int:
    if len(argv) not in (2, 3) or argv[1].startswith("-"):
        print("usage: prove_rows.py scripts/mutations/<area>.py [<label prefix>]")
        return 2
    try:
        rows = [r for r in load(root / argv[1]) if r[0].startswith(argv[2] if len(argv) == 3 else "")]
    except (OSError, SyntaxError, AttributeError) as exc:
        print(f"could not read the rows in {argv[1]}: {exc}")
        return 2
    if not rows:
        print("no row matches")
        return 2
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        said = list(pool.map(lambda r: prove(root, r), rows))
    for row, verdict in zip(rows, said):
        print(f"  {row[0]:<72} {verdict}")
    caught = said.count("CAUGHT")
    print(f"{caught}/{len(rows)} caught. GitHub runs the full sweep on the PR.")
    return 0 if caught == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
