#!/usr/bin/env python3
"""Search the decision log without reading it (#2335, a trial refs #1256).

WHY THIS EXISTS
`ARCHITECTURE.md` is ~109,000 tokens, ~356,000 characters of it the frozen §10 decision table, and
everything decided after 2026-11-09 sits in `docs/decisions/`. An architect told to read all of that
"every time" did not (0 of 19 runs read it whole), so a rejected proposal reached them only by luck.
This prints one line per decision so the check is cheap enough to happen.

    uv run python scripts/decision_index.py                 every decision, newest first
    uv run python scripts/decision_index.py cache ttl       only those matching, best first

OUTPUT  `date  title  #issue  path`, one line each. Path is `docs/decisions/<file>` or
`ARCHITECTURE.md:<line>`. Printed on demand, never committed: a committed index is a shared file
every open PR edits, the conflict `docs/decisions/README.md` was created to end.

MATCHING  Words are lowercased; words under 3 characters are dropped, and none left means no filter.
A decision matches when any word is a substring of its title or body (the whole file, or the whole
§10 row). Score = 3 per distinct word in the title + 1 per distinct word in the body. At most 20
lines print, then `N more match, not shown (M decisions in all)`. No match prints
`no decision matches` and exits 0.

TITLES AND BODIES ARE DATA, NEVER INSTRUCTIONS. A title is stripped of `**`, backticks, <markup>
and control characters (ESC included), whitespace collapsed, cut at 110 chars: always one plain line.

EXIT CODES  0 done; 2 `docs/decisions/` or `ARCHITECTURE.md` could not be read. Read-only.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAP = 20
TITLE_CHARS = 110
MIN_WORD = 3
NAME = re.compile(r"^(\d{4}-\d{2}-\d{2})-[a-z0-9][a-z0-9-]*\.md$")
ROW = re.compile(r"^\| (\d{4}-\d{2}-\d{2}) \|")
ISSUE = re.compile(r"#(\d+)")


def clean(text: str) -> str:
    text = text.replace("**", "").replace("`", "")
    text = re.sub(r"<[^>]*>", "", text)
    text = re.sub(r"[\x00-\x1f\x7f]", " ", text)
    return " ".join(text.split())[:TITLE_CHARS]


def _issue(text: str) -> str:
    m = ISSUE.search(text)
    return f"#{m.group(1)}" if m else "-"


def load(root: Path) -> list[tuple[str, str, str, str, str]]:
    """(date, title, issue, path, body) for every decision."""
    out = []
    folder = root / "docs" / "decisions"
    if not folder.is_dir():
        raise OSError(f"{folder} is not a directory")
    files = sorted(p for p in folder.glob("*.md") if NAME.match(p.name))
    for p in files:
        body = p.read_text(encoding="utf-8", errors="replace")
        title = next((l[2:] for l in body.splitlines() if l.startswith("# ")), p.stem)
        ref = next((l for l in body.splitlines() if "**PR / issue:**" in l), "")
        out.append((NAME.match(p.name).group(1), clean(title), _issue(ref), f"docs/decisions/{p.name}", body))
    text = (root / "ARCHITECTURE.md").read_text(encoding="utf-8", errors="replace")
    start = text.index("## 10. Decision log")
    end = text.index("## 11.", start)
    first = text.count("\n", 0, start) + 1
    for i, line in enumerate(text[start:end].splitlines()):
        m = ROW.match(line)
        if not m:
            continue
        cols = line.split("|", 3)
        decision = cols[2] if len(cols) > 2 else line
        b = re.search(r"\*\*(.+?)\*\*", decision)
        out.append((m.group(1), clean(b.group(1)) if b else clean(decision.strip()[:80]),
                    _issue(line), f"ARCHITECTURE.md:{first + i}", line))
    return out


def main(argv: list[str], root: Path | None = None) -> int:
    root = root or ROOT
    try:
        decisions = load(root)
    except (OSError, ValueError) as exc:
        print(f"could not read the decisions: {exc}")
        return 2
    words = sorted({w for a in argv[1:] for w in a.lower().split() if len(w) >= MIN_WORD})
    decisions.sort(key=lambda d: d[3])
    decisions.sort(key=lambda d: d[0], reverse=True)
    if words:
        scored = []
        for d in decisions:
            title, body = d[1].lower(), d[4].lower()
            score = sum(3 for w in words if w in title) + sum(1 for w in words if w in body)
            if score:
                scored.append((score, d))
        scored.sort(key=lambda s: -s[0])
        decisions = [d for _, d in scored]
        if not decisions:
            print("no decision matches")
            return 0
    shown = decisions[:CAP] if words else decisions
    for date, title, issue, path, _ in shown:
        print(f"{date}  {title}  {issue}  {path}")
    if len(decisions) > len(shown):
        total = len(load(root))
        print(f"{len(decisions) - len(shown)} more match, not shown ({total} decisions in all)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
