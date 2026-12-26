#!/usr/bin/env python3
"""Relay an independent QA round's PASS as the publisher App, so agent-merge can take it.

WHY (2026-12-23). agent-merge used to merge on a `QA: PASS` comment from
`claude[bot]`. Every Claude step in this repo acts as `claude[bot]`, the writer
cycle included, and every one has Bash and `gh`. So the agent that wrote a
change could also post the verdict that merged it, and a prompt-injected cycle
could approve its own work. The `qa:independent` rule lived only in prompts.

Now agent-merge counts a PASS only from `shubhagya-publisher[bot]` (or the
owner). No Claude step ever holds the publisher token: it is minted in plain
`run:` steps AFTER the agent has finished. This script is the one place that
writes such a PASS, and only the workflows that run an INDEPENDENT review call
it:

  * agent-work, for a dispatched QA round (`pr=<n>`) -- a fresh session that
    reviews a PR it did not write. Never for a writer cycle.
  * agent-steward, after chief's step, for the cold `qa` review chief runs on a
    boundary hold (Shape C).

The loop stays fully autonomous: nothing here waits on a person. A writer
cycle's own in-cycle PASS still labels the PR, but it no longer merges it on
its own; qa-on-green sees no PASS agent-merge accepts and dispatches the
independent round, whose PASS this script relays.

WHAT IT RELAYS, AND WHAT IT REFUSES
  * only a `claude[bot]` comment whose first line starts `QA: PASS` and names
    the PR's CURRENT full head SHA (qa_verdict.sh always writes the full SHA);
  * only one created at or after `--since`, the moment this run's review began,
    so a verdict some other session left earlier is never re-stamped;
  * only one whose URL qa_verdict.sh wrote to `--verdict-log`, a file on THIS
    runner (QA_VERDICT_LOG). A writer cycle on another runner posting a PASS on
    the same PR in the same minutes cannot add to it, so its PASS is never
    laundered into the independent one (QA FAIL on #2113);
  * never twice for the same head (idempotent);
  * never a FAIL -- a FAIL blocks, and every reader already accepts it from
    `claude[bot]`.

After posting, it re-applies `qa-pass` (remove, then add) with the publisher
token: agent-merge starts on a `labeled` edge, and an edge made with
github.token starts no workflow. If the add fails and FALLBACK_GH_TOKEN is set,
the label is restored with it so the PR never loses it; when it is unset (the
relay jobs) no second token is tried. Either way agent-merge's sweep and
detect_stalls.py's `mergeable-but-open` arm then pick the PR up later.

Usage:
  relay_qa_pass.py --since <ISO-8601 UTC> --verdict-log <file> (--pr <n> | --all-open)

Env: GH_REPO; GH_TOKEN (the publisher App token, required); RUN_URL (optional,
cited); FALLBACK_GH_TOKEN (optional, and unset in the relay jobs: they hold
`permissions: {}` and no github.token, so a failed label add is not retried with
a second token -- agent-merge's sweep and detect_stalls.py's `mergeable-but-open`
arm pick the PR up instead).

Exit 0 whenever the run itself is sound, relayed or not; 2 on bad usage. The
calling steps are continue-on-error: a failed relay leaves the PR exactly as
the round left it, and qa-on-green dispatches another round.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from typing import Callable

SOURCE = "claude[bot]"
RELAYER = "shubhagya-publisher[bot]"
PASS_LINE = re.compile(r"^QA: PASS\b.*`([0-9a-f]{40})`")

#: gh runner: (args, token or None for the default GH_TOKEN) -> stdout
Runner = Callable[[list[str], "str | None"], str]


def run_gh(args: list[str], token: str | None = None) -> str:
    env = dict(os.environ)
    if token:
        env["GH_TOKEN"] = token
    p = subprocess.run(["gh", *args], capture_output=True, text=True, env=env)
    if p.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args[:3])}: {p.stderr.strip()[:200]}")
    return p.stdout


def _first_line(body: str | None) -> str:
    return (body or "").split("\n", 1)[0].strip()


def _names_head(comment: dict, head: str) -> bool:
    m = PASS_LINE.match(_first_line(comment.get("body")))
    return bool(m) and m.group(1) == head


def decide(gh: Runner, repo: str, pr: int, since: str, mine: set[str]) -> dict:
    """What to do for one PR. Pure apart from the reads, so tests drive it."""
    data = json.loads(gh(["api", f"repos/{repo}/pulls/{pr}"], None))
    if data.get("state") != "open":
        return {"action": "none", "why": f"#{pr} is not open"}
    head = ((data.get("head") or {}).get("sha") or "").lower()
    if not re.fullmatch(r"[0-9a-f]{40}", head):
        return {"action": "none", "why": f"#{pr} has no readable head SHA"}
    labels = {l.get("name") for l in (data.get("labels") or []) if isinstance(l, dict)}
    comments = json.loads(gh(["api", "--paginate", "--slurp",
                              f"repos/{repo}/issues/{pr}/comments?per_page=100"], None))
    # --slurp wraps each page in a list; flatten.
    flat = [c for page in comments for c in (page if isinstance(page, list) else [page])]

    def by(login: str) -> list[dict]:
        return [c for c in flat if (c.get("user") or {}).get("login") == login]

    if any(_names_head(c, head) for c in by(RELAYER)):
        return {"action": "none", "why": f"#{pr}: a relayed PASS already names {head[:7]}"}
    fresh = [c for c in by(SOURCE)
             if _names_head(c, head) and (c.get("created_at") or "") >= since]
    if not fresh:
        return {"action": "none",
                "why": f"#{pr}: no {SOURCE} PASS naming {head[:7]} since {since}"}
    fresh = [c for c in fresh if (c.get("html_url") or "") in mine]
    if not fresh:
        return {"action": "none",
                "why": f"#{pr}: a {SOURCE} PASS names {head[:7]}, but not one this run's review wrote"}
    src = fresh[-1]
    return {"action": "relay", "pr": pr, "head": head, "line": _first_line(src.get("body")),
            "source_url": src.get("html_url") or "",
            "reapply": "qa-pass" in labels and "qa-fail" not in labels}


def relay(gh: Runner, repo: str, d: dict, run_url: str, fallback: str | None) -> list[str]:
    pr = str(d["pr"])
    body = (f"{d['line']}\n\n"
            f"Relayed by the publisher App from the independent QA round's own verdict"
            f"{': ' + d['source_url'] if d['source_url'] else ''}"
            f"{' (run ' + run_url + ')' if run_url else ''}. "
            "agent-merge counts a PASS only from this App or the owner, so a cycle "
            "that wrote the change cannot approve it (scripts/relay_qa_pass.py).")
    gh(["pr", "comment", pr, "--repo", repo, "--body", body], None)
    notes = [f"relayed PASS for #{pr} at {d['head'][:7]}"]
    if not d["reapply"]:
        return notes
    try:
        gh(["pr", "edit", pr, "--repo", repo, "--remove-label", "qa-pass"], None)
        gh(["pr", "edit", pr, "--repo", repo, "--add-label", "qa-pass"], None)
        notes.append("re-applied qa-pass, which starts agent-merge")
    except RuntimeError as err:
        notes.append(f"::warning::could not re-apply qa-pass as the publisher App ({err})")
        try:
            gh(["pr", "edit", pr, "--repo", repo, "--add-label", "qa-pass"], fallback)
            notes.append("qa-pass restored with the fallback token; agent-merge's sweep will merge it")
        except RuntimeError as err2:
            notes.append(f"::error::qa-pass could not be restored on #{pr} ({err2})")
    return notes


def main(argv: list[str], gh: Runner = run_gh) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--since", required=True)
    ap.add_argument("--verdict-log", required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--pr", type=int)
    g.add_argument("--all-open", action="store_true")
    a = ap.parse_args(argv[1:])
    repo = os.environ.get("GH_REPO", "")
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo):
        print("::error::GH_REPO is not owner/name")
        return 2
    if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", a.since):
        print("::error::--since must be YYYY-MM-DDTHH:MM:SSZ (UTC)")
        return 2
    if a.all_open:
        prs = [int(n) for n in gh(["pr", "list", "--repo", repo, "--state", "open",
                                    "--limit", "100", "--json", "number",
                                    "--jq", ".[].number"], None).split()]
    else:
        prs = [a.pr]
    try:
        with open(a.verdict_log, encoding="utf-8") as fh:
            mine = {ln.strip() for ln in fh if ln.strip().startswith("https://")}
    except OSError:
        mine = set()
    if not mine:
        print("this run's review recorded no verdict comment; nothing to relay")
        return 0
    fallback = os.environ.get("FALLBACK_GH_TOKEN") or None
    run_url = os.environ.get("RUN_URL", "")
    for pr in prs:
        try:
            d = decide(gh, repo, pr, a.since, mine)
            if d["action"] == "relay":
                for n in relay(gh, repo, d, run_url, fallback):
                    print(n)
            else:
                print(d["why"])
        except (RuntimeError, ValueError) as err:
            print(f"::warning::#{pr}: relay skipped ({err}); the PR is as the round left it")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
