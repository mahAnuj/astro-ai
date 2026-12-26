#!/usr/bin/env python3
"""Close the open issues whose work already shipped, one short list a day.

WHY THIS EXISTS
---------------
Measured 2026-12-24 on 160 open issues: about 15 were finished on `main` and still open.
`close-on-evidence.yml` works (103 of 104 `issue/<n>-` branches merged since 11-28 closed
theirs), but it reads only a claim: a `partial/` slice, a `refs #<n>` PR, or a fix that landed
inside another issue's PR closes nothing, by design. The one sweep that could close them is the
weekly ranking, and on 12-14 and 12-20 it listed them and closed none, because `prioritise.md`
told it a person closes. #2049 corrected that sentence; the sweep still runs once a week, inside a
run whose main job is ranking. Build cycles meanwhile re-read the same finished issues (#1843 and
#1490 were each found "already fixed, proposing close" twice).

TWO HALVES, SO NO AGENT HOLDS THE CLOSE
---------------------------------------
  list    deterministic: which open issues MAY be finished (below). No model, no writes.
  (agent) project-manager reads each one against `main` and writes a verdict file. It closes nothing.
  apply   deterministic, a `run:` step after the agent on the committed copy of this file: re-checks
          every close against the API and only then posts the evidence and closes. The agent's word
          alone never closes an issue.

It reads only what `issues: read` and `contents: read` allow -- a PR is an item of the issues
endpoint, and its merge commit is its `merged` event -- because agent-prioritise's job holds no
pull-requests scope and `verify_workflow_permissions.py` rightly refuses to add one.

A CANDIDATE is an open issue by a trusted author that no open PR is working, and either a merged PR
is linked to it (its title or body says refs/closes/fixes #<n>), or the loop itself
wrote that it is already done. Not candidates: `[OPS]` and `[main-red]` alarms (their own carriers
close them), the weekly-goals issue, outsiders' issues, an issue whose last slice merged under
FRESH ago (work is moving), and one already checked with nothing new since.

APPLY CLOSES ONLY WHEN ALL OF THIS IS TRUE, read from the API and not from the verdict:
  * the issue is still a candidate
  * the PR the verdict names is merged, and is linked to the issue: it names #<n>, or a trusted
    comment on the issue older than this run names the PR
  * the commit `/health` says is serving contains that PR's merge commit, so it is on `main` and live
  * nobody reopened the issue after that PR merged
  * the verdict carries the command that was run, its output and the SHA it ran at
Anything else is refused and said. A `keep` verdict leaves one comment saying what remains, and the
issue is not looked at again until another PR merges for it, the loop proposes closing it again, or
RECHECK passes. At most MAX_ISSUES a day.

Stdlib plus the `gh` CLI. No LLM call in this file.

EXIT CODES: 0 done, nothing to do included   1 a read or write failed, or no verdict file
            2 bad arguments
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable

sys.path.insert(0, str(Path(__file__).resolve().parent))
import outbox  # noqa: E402  -- the one posting path (#1188)

Runner = Callable[[list[str]], str]

HEALTH = "https://shubhagya.com/health"
#: One run's list. The agent reads each issue, its comments and the tree.
MAX_ISSUES = 15
#: A slice merged this recently is work in motion, not a leftover.
FRESH = timedelta(hours=24)
#: A kept issue is looked at again after this long even with nothing new.
RECHECK = timedelta(days=30)
#: A bound on a runaway listing: 2,143 issues and PRs existed on 2026-12-24 (22 pages).
MAX_PAGES = 300

KIND = "finished-check"
MARK = "<!-- finished-check -->"
#: scripts/issue_flow.py reads this opening to name the closer.
CLOSED_HEAD = "Closed on a finished-work check"
SKIP_LABELS = frozenset({"weekly-goals", "provenance:outsider"})
SKIP_TITLE = re.compile(r"^\s*\[(?:OPS|main-red)\]", re.I)

_LINK = re.compile(r"\b(?:refs?|clos(?:e|es|ed)|fix(?:es|ed)?|resolv(?:e|es|ed))\s+#(\d+)\b", re.I)
#: What the loop writes when a cycle finds the work already done.
_PROPOSES = re.compile(
    r"propos\w*[^.\n]{0,60}\bclos|already (?:fixed|delivered|on main)|already on `?main"
    r"|nothing left that a cycle can build|nothing on this issue is buildable", re.I)
_SHA = re.compile(r"^[0-9a-f]{7,40}$")


def run_gh(args: list[str]) -> str:
    p = subprocess.run(["gh", *args], capture_output=True, text=True, timeout=180)
    if p.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args[:3])}: {(p.stderr or p.stdout).strip()[:200]}")
    return p.stdout


def live_sha(url: str = HEALTH) -> str:
    """The commit production says it serves. No answer is an error: it proves nothing."""
    with urllib.request.urlopen(url, timeout=30) as r:  # noqa: S310 -- fixed https URL
        sha = json.loads(r.read()).get("build_sha") or ""
    if not _SHA.match(sha):
        raise RuntimeError("/health reports no build_sha, so nothing can be proven live")
    return sha


def _ts(s: str | None) -> datetime | None:
    try:
        return datetime.strptime(s or "", "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def _pages(gh: Runner, path: str) -> list[dict]:
    out: list[dict] = []
    for page in range(1, MAX_PAGES + 1):
        batch = json.loads(gh(["api", f"{path}{'&' if '?' in path else '?'}per_page=100&page={page}"]))
        out += batch
        if len(batch) < 100:
            return out
    raise RuntimeError(f"{path}: more than {MAX_PAGES} pages; the list would be incomplete")


def linked(pr: dict) -> set[int]:
    """The issues a PR is about, by an explicit word. A bare mention is not a link."""
    return {int(n) for n in _LINK.findall(f"{pr.get('title') or ''}\n{pr.get('body') or ''}")}


def mentions(pr: dict, number: int) -> bool:
    text = f"{pr.get('title') or ''}\n{pr.get('body') or ''}"
    return number in linked(pr) or re.search(rf"#{number}\b", text) is not None


class Repo:
    """One run's reads. `trusted` is the loop's identities plus the owner: the repo is public, so a
    stranger's "already fixed, close it" must neither list an issue nor close one."""

    def __init__(self, gh: Runner, name: str, now: datetime):
        self.gh, self.name, self.now = gh, name, now
        self.trusted = outbox.LOOP_IDENTITIES | {name.split("/")[0]}
        items = _pages(gh, f"repos/{name}/issues?state=open")
        self.issues = {i["number"]: i for i in items if "pull_request" not in i}
        # From /pulls, never from the issues list: for a token without a pull-requests scope, like
        # this job's, GitHub leaves every PR out of that list and says nothing. The first real run
        # (2026-12-26) saw no PR at all and turned down its three closes as "not merged".
        self.prs = {p["number"]: p for p in _pages(gh, f"repos/{name}/pulls?state=all")}
        if not self.prs:
            raise RuntimeError("no pull request could be read, so no merge can be proven")
        self.merged: dict[int, list[dict]] = {}
        self.busy: set[int] = set()
        for pr in self.prs.values():
            for n in linked(pr):
                if pr["merged_at"]:
                    self.merged.setdefault(n, []).append(pr)
                elif pr.get("state") == "open":
                    self.busy.add(n)
        self._comments: dict[int, list[dict]] = {}

    def comments(self, number: int) -> list[dict]:
        if number not in self._comments:
            self._comments[number] = (
                [c for c in _pages(self.gh, f"repos/{self.name}/issues/{number}/comments")
                 if (c.get("user") or {}).get("login") in self.trusted]
                if self.issues[number].get("comments") else [])
        return self._comments[number]

    def why_not(self, number: int) -> str | None:
        """Why this issue is not a candidate, or None when it is one."""
        i = self.issues.get(number)
        if i is None:
            return "it is not an open issue"
        labels = {l["name"] for l in i.get("labels") or []}
        if SKIP_LABELS & labels or SKIP_TITLE.match(i.get("title") or ""):
            return "its own carrier closes it, or nothing does"
        if (i.get("user") or {}).get("login") not in self.trusted:
            return "an outsider filed it"
        if number in self.busy:
            return "an open PR is working it"
        merges = [t for pr in self.merged.get(number, []) if (t := _ts(pr["merged_at"]))]
        said = [t for c in self.comments(number)
                if MARK not in (c.get("body") or "") and _PROPOSES.search(c.get("body") or "")
                and (t := _ts(c.get("created_at")))]
        if not merges and not said:
            return "no merged PR and no word from the loop that it is done"
        if merges and self.now - max(merges) < FRESH and not (said and max(said) > max(merges)):
            return "its last slice merged within a day"
        checked = [t for c in self.comments(number) if MARK in (c.get("body") or "")
                   and (t := _ts(c.get("created_at")))]
        if checked and self.now - max(checked) < RECHECK and max(merges + said) <= max(checked):
            return "already checked, and nothing new since"
        return None

    def candidates(self) -> list[dict]:
        out = []
        for n, i in self.issues.items():
            if self.why_not(n):
                continue
            said = any(_PROPOSES.search(c.get("body") or "") for c in self.comments(n))
            prs = sorted(p["number"] for p in self.merged.get(n, []))
            out.append({"issue": n, "title": i["title"], "loop_says_done": said, "merged_prs": prs})
        # What the loop already found finished first, then the oldest.
        return sorted(out, key=lambda c: (not c["loop_says_done"], c["issue"]))


def refuse(repo: Repo, v: dict, live: str, before: datetime) -> str | None:
    """Why this close must not happen, or None. Every fact is read here, none from the verdict."""
    n, m = v["issue"], v.get("pr")
    why = repo.why_not(n)
    if why:
        return why
    if not isinstance(m, int) or isinstance(m, bool):
        return "the verdict names no merged PR"
    for field in ("command", "output"):
        if not str(v.get(field) or "").strip():
            return f"the verdict has no {field}, so nobody can check it"
    if not _SHA.match(str(v.get("sha") or "")):
        return "the verdict names no commit it was checked at"
    pr = repo.prs.get(m)
    if pr is None or not pr["merged_at"]:
        return f"PR #{m} is not merged"
    cited = any(re.search(rf"#{m}\b", c.get("body") or "")
                and (t := _ts(c.get("created_at"))) and t < before for c in repo.comments(n))
    if not mentions(pr, n) and not cited:
        return f"nothing links PR #{m} to this issue"
    merge = str(pr.get("merge_commit_sha") or "")
    if not _SHA.match(merge):
        return f"PR #{m}'s merge commit could not be read"
    status = json.loads(repo.gh(["api", f"repos/{repo.name}/compare/{merge}...{live}"]))["status"]
    if status not in ("ahead", "identical"):
        return f"the live commit does not contain PR #{m}"
    for e in _pages(repo.gh, f"repos/{repo.name}/issues/{n}/events"):
        if e.get("event") == "reopened" and (e.get("created_at") or "") > pr["merged_at"]:
            return f"it was reopened after PR #{m} merged"
    return None


def _clean(text, limit: int) -> str:
    """Agent text in a public comment: no hidden marker, no mention, no fence break, bounded."""
    t = str(text or "").replace("<!--", "").replace("-->", "").replace("```", "'''").strip()
    t = re.sub(r"(?<![\w`])@(?=[A-Za-z0-9])", "@\u200b", t)
    return t if len(t) <= limit else t[:limit].rstrip() + " (cut)"


def closing_comment(v: dict, live: str) -> str:
    return (f"{CLOSED_HEAD}.\n\n{_clean(v.get('why'), 900)}\n\n"
            f"- PR #{v['pr']} is merged to `main`, and `/health` serves `{live}`, which contains it.\n"
            f"- Checked at `{v['sha']}`:\n\n```\n$ {_clean(v['command'], 600)}\n{_clean(v['output'], 1200)}\n```\n\n"
            f"`project-manager` checked the work and `scripts/finished_issues.py` re-checked the PR, the live "
            f"commit and the issue before closing. Reopen it if something is missing: a reopened issue is not "
            f"closed again on the same PR.\n{MARK}")


def keep_comment(v: dict) -> str:
    return (f"Checked for closing, and it stays open.\n\n{_clean(v.get('why'), 900)}\n\n"
            f"It is not checked again until another PR merges for it or {RECHECK.days} days pass.\n{MARK}")


def apply(repo: Repo, verdicts: list[dict], live: str, before: datetime,
          box: "outbox.Outbox | None" = None) -> dict:
    box = box or outbox.Outbox(repo.gh, repo.name)
    stats: dict[str, list[int]] = {"closed": [], "kept": [], "refused": []}
    seen: set[int] = set()
    for v in verdicts[:MAX_ISSUES]:
        n = v.get("issue") if isinstance(v, dict) else None
        if not isinstance(n, int) or isinstance(n, bool) or n in seen:
            continue
        seen.add(n)
        if v.get("verdict") == "close":
            why = refuse(repo, v, live, before)
            if why:
                print(f"#{n}: NOT closed -- {why}")
                stats["refused"].append(n)
                continue
            if not _posted(box.post(n, KIND, closing_comment(v, live))):
                print(f"#{n}: NOT closed -- its evidence was not posted (daily cap)")
                stats["refused"].append(n)
                continue
            repo.gh(["api", "-X", "PATCH", f"repos/{repo.name}/issues/{n}",
                     "-f", "state=closed", "-f", "state_reason=completed"])
            print(f"#{n}: closed on PR #{v['pr']}")
            stats["closed"].append(n)
        elif v.get("verdict") == "keep" and str(v.get("why") or "").strip() and not repo.why_not(n):
            _posted(box.post(n, KIND, keep_comment(v)))
            print(f"#{n}: stays open")
            stats["kept"].append(n)
        else:
            print(f"#{n}: verdict ignored (not close or keep, no reason, or not a candidate)")
            stats["refused"].append(n)
    return stats


def _posted(o: "outbox.Outcome") -> bool:
    """Is the text on the issue? A deduped one already is: an earlier run posted it and its
    close failed. A capped one is not."""
    if o.outcome == "failed":
        raise RuntimeError(f"comment on {o.target} failed: {o.error}")
    return o.outcome != "capped"


def main(argv: list[str] | None = None, gh: Runner = run_gh, now: datetime | None = None,
         live: Callable[[], str] = live_sha) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", default=os.environ.get("GH_REPO", ""))
    sub = ap.add_subparsers(dest="cmd", required=True)
    ls = sub.add_parser("list", help="write the candidates")
    ls.add_argument("--out", required=True)
    do = sub.add_parser("apply", help="re-check the verdicts, then close or keep")
    do.add_argument("--verdicts", required=True)
    do.add_argument("--before", required=True, help="when the list was made: later comments link nothing")
    a = ap.parse_args(argv)
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", a.repo):
        print("::error::finished_issues.py needs --repo owner/name")
        return 2
    now = now or datetime.now(timezone.utc)
    try:
        if a.cmd == "list":
            found = Repo(gh, a.repo, now).candidates()
            Path(a.out).write_text(json.dumps(found[:MAX_ISSUES], indent=1) + "\n")
            print(f"{len(found)} candidate(s), {len(found[:MAX_ISSUES])} listed: "
                  + ", ".join(f"#{c['issue']}" for c in found[:MAX_ISSUES]))
            if os.environ.get("GITHUB_OUTPUT"):
                with open(os.environ["GITHUB_OUTPUT"], "a") as f:
                    f.write(f"count={len(found[:MAX_ISSUES])}\nat={now:%Y-%m-%dT%H:%M:%SZ}\n")
            return 0
        before = _ts(a.before)
        if before is None:
            print("::error::--before must be YYYY-MM-DDTHH:MM:SSZ")
            return 2
        doc = json.loads(Path(a.verdicts).read_text())
        verdicts = doc.get("verdicts") if isinstance(doc, dict) else None
        if not isinstance(verdicts, list) or not verdicts:
            print("::error::the verdict file holds no verdicts -- the check produced nothing")
            return 1
        stats = apply(Repo(gh, a.repo, now), verdicts, live(), before)
    except (RuntimeError, OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired) as exc:
        print(f"::error::finished_issues.py: {exc.__class__.__name__}: {str(exc)[:200]}")
        return 1
    print(f"finished check: {', '.join(f'{len(v)} {k}' for k, v in stats.items())}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
