#!/usr/bin/env python3
"""Fail the weekly /discover run when its rival-gap step did not happen (#1921).

WHY THIS EXISTS: the 2026-12-15 run reported its rival step as "blocked, not done" (guessed
rival URLs all returned 404) and the run still ended green, so the gap was visible only to
someone who read the report. This reads the report's `## Rival gaps` section and exits
non-zero when it is missing, declares `Rival step: NOT RUN`, or covers fewer than MIN_RIVALS
rivals or MIN_PAGES distinct rival URLs. Counts come from the `Page (URL)` cell of the table
rows (never from `Blocked:` lines, prose or our own URLs, and with --rivals only from hosts
listed in rivals.json), never from a number the run declares about itself.

Not named verify_*: that prefix is the gate count in ARCHITECTURE section 1.

Exit codes: 0 pass, 1 check failed, 2 unreadable input (never a pass).
Usage: check_rival_report.py REPORT [--rivals measurements/rivals.json]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

MIN_RIVALS = 4
MIN_PAGES = 10
_URL = re.compile(r"https?://[^\s<>\"']+")


def _section(text: str) -> str | None:
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.strip() == "## Rival gaps":
            out = []
            for nxt in lines[i + 1:]:
                if nxt.startswith("## "):
                    break
                out.append(nxt)
            return "\n".join(out)
    return None


def _host(url: str) -> str:
    return re.sub(r"^www\.", "", url.split("/")[2].lower()) if url.count("/") >= 2 else ""


def _page_cells(sec: str) -> list[str]:
    """The `Page (URL)` cell of every data row of the table. `Blocked:` lines, prose and the
    `Do we have it?` column (which holds OUR urls) are never read: a page that was not fetched
    is not a page covered (QA 2026-12-18, 12 blocked URLs passed as `12 pages across 4 rivals`).
    The header is only the row directly above a `|---|` separator, so a data row whose Feature
    cell starts with "Page per city" cannot move the column."""
    rows = []
    for line in sec.splitlines():
        if line.lstrip().startswith("|"):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    is_sep = [bool(r) and all(re.fullmatch(r":?-{2,}:?", c) for c in r if c) and any(r) for r in rows]
    col, cells = 1, []
    for i, row in enumerate(rows):
        if is_sep[i] or not any(row):
            continue
        if i + 1 < len(rows) and is_sep[i + 1]:   # the header row of a table
            col = next((j for j, c in enumerate(row) if re.match(r"(page|url)", c.lower())), 1)
            continue
        if col < len(row):
            cells.append(row[col])
    return cells


def check_report(text: str, rivals: dict[str, str] | None = None) -> tuple[int, str]:
    """`rivals` maps a host (no www.) to its rival's name, from measurements/rivals.json. With it,
    only URLs on those hosts count and rivals are distinct names; without it every host counts
    except our own (shubhagya.com), which is the weaker check."""
    sec = _section(text)
    if sec is None:
        return 1, "no `## Rival gaps` section: silence is not success"
    for line in sec.splitlines():
        if line.startswith("Rival step: NOT RUN"):
            reason = line[len("Rival step: NOT RUN"):].strip(" \t—-:")
            if not reason:
                return 1, "Rival step: NOT RUN with no reason"
            return 1, line.strip()
    urls: set[str] = set()
    for cell in _page_cells(sec):
        m = _URL.search(cell)
        if m:
            urls.add(m.group(0).rstrip(")|,."))
    if rivals is not None:
        urls = {u for u in urls if _host(u) in rivals}
        names = {rivals[_host(u)] for u in urls}
    else:
        urls = {u for u in urls if _host(u) and not _host(u).endswith("shubhagya.com")}
        names = {_host(u) for u in urls}
    if len(names) < MIN_RIVALS or len(urls) < MIN_PAGES:
        return 1, (f"rival gaps too thin: {len(names)} rivals (need {MIN_RIVALS}), "
                   f"{len(urls)} distinct fetched rival pages in the table (need {MIN_PAGES})")
    return 0, f"ok: {len(urls)} rival pages across {len(names)} rivals"


def rival_hosts(path: Path) -> dict[str, str]:
    """host -> rival name, from a rivals.json already accepted by check_rivals()."""
    out: dict[str, str] = {}
    for r in json.loads(path.read_text(encoding="utf-8"))["rivals"]:
        for p in r["pages"]:
            if isinstance(p, dict) and str(p.get("url") or "").startswith("https://"):
                out[_host(p["url"])] = str(r["name"])
    return out


def check_rivals(path: Path) -> tuple[int, str]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return 1, f"{path}: not valid JSON ({e})"
    rivals = data.get("rivals") if isinstance(data, dict) else None
    if not isinstance(rivals, list) or len(rivals) < MIN_RIVALS:
        return 1, f"{path}: `rivals` must be a list of at least {MIN_RIVALS}"
    for r in rivals:
        if not isinstance(r, dict) or not str(r.get("name") or "").strip():
            return 1, f"{path}: a rival has no name"
        pages = r.get("pages")
        if not isinstance(pages, list) or not any(
                isinstance(p, dict) and str(p.get("url") or "").startswith("https://") for p in pages):
            return 1, f"{path}: {r.get('name')} has no https:// page"
    return 0, f"ok: {path} lists {len(rivals)} rivals"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("report")
    ap.add_argument("--rivals")
    args = ap.parse_args(argv)
    try:
        text = Path(args.report).read_text(encoding="utf-8")
    except OSError as e:
        print(f"cannot read {args.report}: {e}")
        return 2
    if not text.strip():
        print(f"{args.report} is empty")
        return 2
    rcode, hosts = 0, None
    if args.rivals:
        rcode, rmsg = check_rivals(Path(args.rivals))
        print(rmsg)
        if rcode == 0:
            hosts = rival_hosts(Path(args.rivals))
    code, msg = check_report(text, hosts)
    print(msg)
    return code or rcode


if __name__ == "__main__":
    sys.exit(main())
