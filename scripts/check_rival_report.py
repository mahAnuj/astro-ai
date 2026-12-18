#!/usr/bin/env python3
"""Fail the weekly /discover run when its rival-gap step did not happen (#1921).

WHY THIS EXISTS: the 2026-12-15 run reported its rival step as "blocked, not done" (guessed
rival URLs all returned 404) and the run still ended green, so the gap was visible only to
someone who read the report. This reads the report's `## Rival gaps` section and exits
non-zero when it is missing, declares `Rival step: NOT RUN`, or covers fewer than MIN_RIVALS
rivals or MIN_PAGES distinct rival URLs. Counts come from URLs in the table, never from a
number the run declares about itself.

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


def check_report(text: str) -> tuple[int, str]:
    sec = _section(text)
    if sec is None:
        return 1, "no `## Rival gaps` section: silence is not success"
    for line in sec.splitlines():
        if line.startswith("Rival step: NOT RUN"):
            reason = line[len("Rival step: NOT RUN"):].strip(" \t—-:")
            if not reason:
                return 1, "Rival step: NOT RUN with no reason"
            return 1, line.strip()
    urls = {u.rstrip(")|,.") for u in _URL.findall(sec)}
    hosts = {re.sub(r"^www\.", "", u.split("/")[2].lower()) for u in urls}
    if len(hosts) < MIN_RIVALS or len(urls) < MIN_PAGES:
        return 1, (f"rival gaps too thin: {len(hosts)} rivals (need {MIN_RIVALS}), "
                   f"{len(urls)} distinct pages (need {MIN_PAGES})")
    return 0, f"ok: {len(urls)} rival pages across {len(hosts)} rivals"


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
    code, msg = check_report(text)
    print(msg)
    if args.rivals:
        rcode, rmsg = check_rivals(Path(args.rivals))
        print(rmsg)
        code = code or rcode
    return code


if __name__ == "__main__":
    sys.exit(main())
