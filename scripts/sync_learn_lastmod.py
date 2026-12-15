#!/usr/bin/env python3
"""Keep the `{# lastmod: YYYY-MM-DD #}` header on every /learn template honest (#1898).

WHY THIS EXISTS

The sitemap's <lastmod> for a /learn page used to be `Article.last_updated + "-01"`,
a month-granular figure. 111 of 228 inspected pages had changed after Google's last
crawl (index-status 2026-12-14) and the sitemap told Google nothing: /learn/sade-sati/
was edited in November and carried 2026-06-01. The date now lives on line 1 of the
article's own template, so the edit that changes the page carries the date with it.
`verify_learn_lastmod.py` is the gate; this is the tool that satisfies it.

WHAT IT DOES, per templates/learn/*.html

  * Template differs from the merge base with origin/main (committed, staged or in
    the working tree; a header-only difference does not count, nor does a body that
    is identical): the header must be at least the UTC date of the newest non-merge
    commit that changed the BODY in base..HEAD, and at least today (UTC) while the
    working tree holds an uncommitted body change. A header already at or past that
    minimum is left alone, so a re-run changes nothing. Below it, the header becomes
    max(today UTC, newest such commit, UTC).
  * No valid header and not changed on this branch: seeded from git, the newest
    author date (UTC) of any commit touching the file, floored by f"{last_updated}-01"
    (the old sitemap value; never report a page as older than the registry already
    claimed). Only the one-off seed uses this; it needs full history, so a shallow
    clone is refused (exit 2) rather than seeded with the clone's single commit date.

Prints a table of slug, date, source for every file it changed. Exit 0 on success,
2 when it cannot answer (shallow clone, no origin/main on a non-shallow repo).

    uv run python scripts/sync_learn_lastmod.py            # write
    uv run python scripts/sync_learn_lastmod.py --check    # report only, write nothing
"""
from __future__ import annotations

import re
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from astro_ai import learn_registry  # noqa: E402

LEARN_REL = "src/astro_ai/templates/learn"
LEARN_DIR = ROOT / LEARN_REL
SYNC_COMMAND = "uv run python scripts/sync_learn_lastmod.py"

#: Any line-1 header, valid or not. Used to separate "the header" from "the body" so
#: a header-only difference never counts as an edit.
_ANY_HEADER = re.compile(r"^\{# lastmod:.*#\}[ \t]*\r?\n?")


def use_root(root: Path) -> None:
    """Point every git and file call at another checkout (the tests' temp repos)."""
    global ROOT, LEARN_DIR
    ROOT = Path(root)
    LEARN_DIR = ROOT / LEARN_REL


class CannotAnswer(RuntimeError):
    """The environment cannot give a trustworthy answer (exit 2), as opposed to a defect."""


def git(*args: str, check: bool = True) -> str:
    out = subprocess.run(("git", "-C", str(ROOT), *args), capture_output=True, text=True, timeout=120)
    if check and out.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} -> {out.stderr.strip()[:300]}")
    return out.stdout


def today_utc() -> date:
    return datetime.now(timezone.utc).date()


def utc_date(iso: str) -> date:
    """The UTC calendar date of an ISO-8601 author date.

    A commit at 2026-12-14T23:30-05:00 is 2026-12-15 UTC. Comparing the local date
    would let a header one day behind pass, so every comparison goes through here.
    """
    return datetime.fromisoformat(iso.strip()).astimezone(timezone.utc).date()


def body_of(text: str) -> str:
    """The template without its line-1 lastmod header."""
    return _ANY_HEADER.sub("", text, count=1)


def header_of(text: str) -> str | None:
    """The valid header date on line 1, or None (same rule the renderer applies)."""
    first = text.split("\n", 1)[0]
    m = learn_registry.LASTMOD_RE.match(first)
    if not m:
        return None
    try:
        date.fromisoformat(m.group(1))
    except ValueError:
        return None
    return m.group(1)


def with_header(text: str, day: str) -> str:
    """`text` with line 1 set to the header for `day` (replacing any existing header)."""
    return f"{{# lastmod: {day} #}}\n" + body_of(text)


def read(path: Path) -> str:
    with open(path, encoding="utf-8", newline="") as fh:
        return fh.read()


def require_full_history() -> None:
    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        raise CannotAnswer(
            "shallow clone: commit dates are the clone's, not the file's. "
            "Fetch full history (`git fetch --unshallow`, or checkout with fetch-depth: 0)."
        )


def merge_base() -> str | None:
    """`merge-base HEAD origin/main`, the way verify_test_floor.base_ref() does it.

    `origin/main` only, never local `main` (pre-rewrite history in this repo). None when
    HEAD IS the merge base (nothing committed on this branch yet); CannotAnswer when
    origin/main cannot be resolved on a full clone, because answering "nothing changed"
    then would pass a gate that compared against nothing.
    """
    try:
        base = git("merge-base", "HEAD", "origin/main").strip()
    except RuntimeError as exc:
        raise CannotAnswer(f"cannot resolve origin/main: {exc}") from exc
    if not base or base == git("rev-parse", "HEAD").strip():
        return None
    return base


def blob_at(rev: str, rel: str) -> str | None:
    out = subprocess.run(("git", "-C", str(ROOT), "show", f"{rev}:{rel}"),
                         capture_output=True, text=True, timeout=120)
    return out.stdout if out.returncode == 0 else None


def templates() -> list[Path]:
    return sorted(LEARN_DIR.glob("*.html"))


def changed_vs_base(path: Path, base: str) -> bool:
    """Body differs from the merge base (new file, or any committed/staged/working edit)."""
    old = blob_at(base, f"{LEARN_REL}/{path.name}")
    return old is None or body_of(old) != body_of(read(path))


def dirty(path: Path) -> bool:
    """Body differs from HEAD: an edit not yet committed (or a file HEAD does not have)."""
    old = blob_at("HEAD", f"{LEARN_REL}/{path.name}")
    return old is None or body_of(old) != body_of(read(path))


def newest_body_commit(path: Path, base: str) -> date | None:
    """UTC date of the newest non-merge commit in base..HEAD that changed the BODY.

    A commit that only moved the header (the sync tool's own bump commit) is skipped:
    it would otherwise be authored after the header it just wrote and demand a later one.
    """
    rel = f"{LEARN_REL}/{path.name}"
    newest: date | None = None
    for line in git("log", f"{base}..HEAD", "--no-merges", "--format=%H %aI", "--", rel).splitlines():
        sha, iso = line.split(" ", 1)
        before = blob_at(f"{sha}^", rel)
        after = blob_at(sha, rel)
        if after is None:
            continue
        if before is not None and body_of(before) == body_of(after):
            continue
        d = utc_date(iso)
        if newest is None or d > newest:
            newest = d
    return newest


def required_minimum(path: Path, base: str | None, today: date) -> date | None:
    """The earliest header date the gate will accept for a changed template; None if unchanged."""
    if base is None:
        # HEAD is the merge base: only an uncommitted body edit can differ.
        old = blob_at("HEAD", f"{LEARN_REL}/{path.name}")
        if old is not None and body_of(old) == body_of(read(path)):
            return None
        return today
    if not changed_vs_base(path, base):
        return None
    need = newest_body_commit(path, base)
    if dirty(path):
        need = max(need, today) if need else today
    return need or today


def seed_date(path: Path, floor: str) -> tuple[date, str]:
    """(date, source) for a template with no header: newest git author date, floored."""
    rel = f"{LEARN_REL}/{path.name}"
    iso = git("log", "-1", "--format=%aI", "--", rel).strip()
    floor_d = date.fromisoformat(floor)
    if not iso:
        return floor_d, "seed-floor (no git history)"
    git_d = utc_date(iso)
    if git_d < floor_d:
        return floor_d, "seed-floor (git older than last_updated)"
    return git_d, "seed-git"


def sync(today: date | None = None, write: bool = True) -> list[tuple[str, str, str]]:
    """Bring every header up to date. Returns (slug, date, source) for each file changed."""
    today = today or today_utc()
    require_full_history()
    base = merge_base()
    rows: list[tuple[str, str, str]] = []
    for path in templates():
        slug = path.stem
        text = read(path)
        current = header_of(text)
        need = required_minimum(path, base, today)
        target: str | None = None
        source = ""
        if need is not None:
            # Changed on this branch. Leave a header already at or past the minimum.
            if current is None or date.fromisoformat(current) < need:
                newest = newest_body_commit(path, base) if base else None
                target = max(today, newest or today).isoformat()
                source = "changed"
        elif current is None:
            art = learn_registry.get_article(slug)
            floor = f"{art.last_updated}-01" if art else "1970-01-01"
            d, source = seed_date(path, floor)
            target = d.isoformat()
        if target is None:
            continue
        if write:
            with open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write(with_header(text, target))
        rows.append((slug, target, source))
    return rows


def main(argv: list[str]) -> int:
    write = "--check" not in argv
    try:
        rows = sync(write=write)
    except CannotAnswer as exc:
        print(f"COULD NOT RUN: {exc}", file=sys.stderr)
        return 2
    verb = "wrote" if write else "would write"
    print(f"{verb} {len(rows)} header(s)")
    for slug, day, source in rows:
        print(f"  {slug:<48} {day}  {source}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
