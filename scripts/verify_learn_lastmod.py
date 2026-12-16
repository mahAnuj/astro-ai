#!/usr/bin/env python3
"""Gate: every /learn template carries an honest `{# lastmod: YYYY-MM-DD #}` header (#1898).

The sitemap <lastmod> and the page's JSON-LD dateModified come from line 1 of
templates/learn/<slug>.html. A header nobody bumps is the old defect again (2026-06-01
on pages edited in November), so this gate has two halves.

STATIC (no git): every registry slug has a valid header; the date is no later than
today UTC + 1 day (a lastmod in the future asserts an edit that has not happened); and
it is not earlier than f"{last_updated}-01", the figure the page itself prints. On an
unchanged template the way out of that floor is a body edit or a lower last_updated: the
ceiling below refuses a header raised by hand.

DIFF (the PR's own diff, not history): for every template added or changed against
`merge-base HEAD origin/main` (committed, staged or working tree; a header-only change
does not count), the header must be at least the UTC date of the newest non-merge commit
in base..HEAD that changed the body, at least today UTC when the working tree holds an
uncommitted body change, and must not go backwards against the base. All in UTC: a commit
at 2026-12-14T23:30-05:00 is 2026-12-15 UTC, so a header of 2026-12-14 fails.

CEILING: a template whose body is unchanged against the merge base must not carry a header
later than the base's. The floor above stops a header lagging an edit; nothing else stops one
being pushed forward by hand or by a bulk run with no edit behind it, which inflates lastmod
the way BULK EDITS below warns of. A header rising together with a body edit is the normal
case and passes. The gate cannot catch a header that is already too low on main.

It checks the diff because the header cannot be compared with git history on `main`: a
squash merge rewrites every date to the merge day. Once merged, the PR's edit is the base.

BULK EDITS COUNT. A commit that touched many templates dates them all; no heuristic
excludes it. Residual risk: if a bulk edit changed no visible text, the dates inflate, and
Google may discount lastmod sitewide. docs/decisions/2026-12-15-1898-learn-lastmod.md.

Exit 0 pass, 1 fail, 2 could not run (shallow clone, origin/main unresolvable on a full
clone): never a silent pass, because a diff check against nothing passes everything.
"""
from __future__ import annotations

import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import sync_learn_lastmod as sync  # noqa: E402
from astro_ai import learn_registry  # noqa: E402

FIX = f"run `{sync.SYNC_COMMAND}` (it sets every header the gate needs), then commit the result"


def static_problems(today: date) -> list[str]:
    """Header checks that need no git."""
    out: list[str] = []
    ceiling = today + timedelta(days=1)
    for art in learn_registry.all_articles():
        path = sync.LEARN_DIR / f"{art.slug}.html"
        if not path.exists():
            out.append(f"{art.slug}: registered but {path.name} does not exist")
            continue
        text = sync.read(path)
        hdr = sync.header_of(text)
        if hdr is None:
            out.append(f"{art.slug}: line 1 is not a valid `{{# lastmod: YYYY-MM-DD #}}` header; {FIX}")
            continue
        d = date.fromisoformat(hdr)
        if d > ceiling:
            out.append(f"{art.slug}: lastmod {hdr} is after today UTC + 1 day ({ceiling}): "
                       "a future date claims an edit that has not happened")
        floor = f"{art.last_updated}-01"
        if hdr < floor:
            out.append(f"{art.slug}: lastmod {hdr} is earlier than last_updated {art.last_updated!r} "
                       f"({floor}), which the page itself prints. A header rises only with a body edit: "
                       f"edit the template body and run `{sync.SYNC_COMMAND}` (it changes nothing on an "
                       "unchanged body), or lower last_updated if the page was not edited.")
    return out


def diff_problems(today: date) -> tuple[list[str], int | None]:
    """(problems, changed-template count); count None when no diff check applied.

    Raises sync.CannotAnswer on a shallow clone or an unresolvable origin/main.
    """
    sync.require_full_history()
    base = sync.merge_base()
    out: list[str] = []
    changed = 0
    for path in sync.templates():
        slug = path.stem
        text = sync.read(path)
        hdr = sync.header_of(text)
        # base is None when HEAD is the merge base; HEAD then stands in, so an uncommitted
        # header-only bump is compared with what is committed instead of slipping past.
        old = sync.blob_at(base or "HEAD", f"{sync.LEARN_REL}/{path.name}")
        old_hdr = sync.header_of(old) if old is not None else None
        # A header must never move backwards, edit or not.
        if hdr and old_hdr and hdr < old_hdr:
            out.append(f"{slug}: lastmod went backwards, {old_hdr} at the base -> {hdr}")
        need = sync.required_minimum(path, base, today)
        if need is None:
            # Ceiling: an unchanged body may not carry a later header than the base's.
            if hdr and old_hdr and hdr > old_hdr:
                out.append(f"{slug}: lastmod moved {old_hdr} -> {hdr} but the body is unchanged; "
                           "a header may only rise with an edit to the page. "
                           f"Revert the header (git checkout {base or 'HEAD'} -- {sync.LEARN_REL}/{path.name}). "
                           "If this header was set to satisfy the registry floor, the page needs a real "
                           "body edit instead (or lower last_updated).")
            continue
        changed += 1
        if hdr is None:
            continue  # the static half already reports a missing header
        if date.fromisoformat(hdr) < need:
            out.append(f"{slug}: body changed but lastmod is {hdr}, need {need} or later "
                       f"(UTC date of the newest commit that edited it, or today for an uncommitted edit); {FIX}")
    if base is None and changed == 0:
        return out, None
    return out, changed


def main() -> int:
    today = sync.today_utc()
    problems = static_problems(today)
    note = ""
    try:
        diff_out, changed = diff_problems(today)
    except sync.CannotAnswer as exc:
        for p in problems:
            print(f"FAIL: {p}")
        print(f"COULD NOT RUN the diff check: {exc}", file=sys.stderr)
        return 2
    problems += diff_out
    if changed is None:
        note = "no template differs from HEAD (HEAD is the merge base); no per-edit floor applied"
    else:
        note = f"{changed} changed template(s) checked against the merge base"
    for p in problems:
        print(f"FAIL: {p}")
    n = len(learn_registry.all_articles())
    print(f"learn lastmod: {n} registered articles checked statically; {note}; {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
