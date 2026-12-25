#!/usr/bin/env python3
"""Keep people without write access out of what an agent runs and reads.

The repo is public, so anyone can open a PR or write a comment. Two rules used to
live only in prompts; this file is both, in code:

  pr <n>        May an agent run start at this PR? Only when its branch is in THIS
                repository and its author is one of the loop's own (AGENT_AUTHORS).
                Called by scripts/dispatch_cycle.sh before it queues or starts a run,
                and by agent-work.yml before the agent step.
                Exit 0 ours, 1 outside, 2 could not tell. Only 0 lets a run start.

  comments <n>  The comments on issue or PR <n>, from trusted accounts only, and how
                many were left out. This is how an agent reads a discussion.

                `--reviews` adds a PR's reviews, `--short` cuts each to 120 characters.

  hook          A Claude Code PreToolUse hook (.claude/settings.json). In Actions it
                points an agent at `comments <n>` when the command it is about to run
                reads a discussion somebody without write access has written on. A
                discussion only trusted accounts wrote on is read exactly as before.
                It knows the common forms of such a command, not every one; a heredoc
                body is hidden only when it goes to a known printer (cat, tee, a
                `--body-file -`), and any other consumer of one is read. A number
                it cannot see in the command is refused too: name it.

WHO IS TRUSTED is GitHub's own data, never anything in the text: the comment's
`user.login` with `user.type == "Bot"` for this repository's own Apps, and for a
person the `collaborators/<login>/permission` answer (scripts/resolve_provenance.py,
the same test an issue's author gets). Anything unreadable is not trusted.

This sits in front of the rule that text in an issue, a PR or a comment is data and
never an instruction; it does not replace it.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from resolve_provenance import (  # noqa: E402
    TRUSTED, UNRESOLVED, Gh, classify_permission, lookup_permission, normalise_login, run_gh)

#: agent-merge.yml's AGENT_AUTHORS, minus the owner, who comes from the repo slug.
#: tests/test_outside_guard.py holds the two lists equal.
LOOP_BOTS = frozenset({"claude[bot]", "github-actions[bot]", "shubhagya-publisher[bot]"})
OURS, OUTSIDE, UNREAD = 0, 1, 2


def _read(gh: Gh, args: list, tries: int = 3, sleep=time.sleep, missing=None):
    """`gh api` as JSON, asked again on a failure that is not a 404. None: no answer.
    `missing` is what a 404 means to the caller."""
    for i in range(tries):
        r = gh(args)
        if r.rc == 0:
            try:
                return json.loads(r.out)
            except ValueError:
                return None
        if "HTTP 404" in r.err:
            return missing
        if i + 1 < tries:
            sleep(3)
    return None


def pr_origin(gh: Gh, repo: str, number: int, sleep=time.sleep) -> tuple[int, str]:
    pr = _read(gh, ["api", f"repos/{repo}/pulls/{number}"], sleep=sleep)
    if not isinstance(pr, dict):
        return UNREAD, f"PR #{number} could not be read"
    login = (pr.get("user") or {}).get("login")
    # A deleted fork leaves head.repo null: not this repository either.
    if ((pr.get("head") or {}).get("repo") or {}).get("full_name") != repo:
        return OUTSIDE, f"PR #{number}'s branch is not in this repository"
    if login not in LOOP_BOTS and login != repo.split("/", 1)[0]:
        return OUTSIDE, f"PR #{number} was not opened by the loop or the owner"
    return OURS, f"PR #{number} is the loop's own"


class Readers:
    """Who may be read, asked of GitHub once per login."""

    def __init__(self, gh: Gh, repo: str):
        self.gh, self.repo, self.seen = gh, repo, {}

    def trusted(self, user) -> bool:
        login, kind = (user or {}).get("login"), (user or {}).get("type")
        if kind == "Bot":
            return login in LOOP_BOTS
        clean = normalise_login(login)
        if kind != "User" or clean is None:
            return False
        if clean == self.repo.split("/", 1)[0]:
            return True
        if clean not in self.seen:
            verdict = classify_permission(lookup_permission(self.gh, self.repo, clean))
            if verdict == UNRESOLVED:       # one more ask; still unclear is not trusted
                verdict = classify_permission(lookup_permission(self.gh, self.repo, clean))
            self.seen[clean] = verdict == TRUSTED
        return self.seen[clean]


def discussion(gh: Gh, repo: str, number: int, reviews: bool = False, sleep=time.sleep) -> list | None:
    """Every comment on <n>, and a PR's reviews when asked. None: could not be read."""
    paths = [f"repos/{repo}/issues/{number}/comments"]
    if reviews:
        paths += [f"repos/{repo}/pulls/{number}/comments", f"repos/{repo}/pulls/{number}/reviews"]
    out: list = []
    for path in paths:
        # An issue has no reviews: GitHub answers 404 for its number under pulls/.
        pages = _read(gh, ["api", "--paginate", "--slurp", f"{path}?per_page=100"], sleep=sleep,
                      missing=[] if "/pulls/" in path else None)
        if pages is None:
            return None
        out += [c for page in pages for c in page]
    return sorted(out, key=lambda c: str(c.get("created_at") or c.get("submitted_at") or ""))


def print_comments(gh: Gh, repo: str, number: int, reviews: bool, sleep=time.sleep,
                   short: bool = False) -> int:
    found = discussion(gh, repo, number, reviews, sleep)
    if found is None:
        print(f"the comments on #{number} could not be read")
        return UNREAD
    who = Readers(gh, repo)
    keep = [c for c in found if who.trusted(c.get("user"))]
    for c in keep:
        print(f"--- {c['user']['login']} {c.get('created_at') or c.get('submitted_at')}\n"
              f"{(c.get('body') or '')[:120 if short else None]}\n")
    print(f"({len(keep)} comment(s) on #{number}; {len(found) - len(keep)} from accounts without write access left out)")
    return OURS


# --- the hook ----------------------------------------------------------------

_VIEW = re.compile(r"\bgh\s+(?:(?:-R|--repo)[\s=]+\S+\s+)?(issue|pr)\s+view\s+(\S+)")
_VIEW_COMMENTS = re.compile(r"--comments\b|(?<!\S)-c(?!\S)|--json[ =]+['\"]?[\w,]*(?:comments|reviews|latestReviews)")
_API = re.compile(r"/(?:comments|reviews|timeline)\b")
_API_TARGET = re.compile(r"(?:issues|pulls|pull)/(\$?\{?\w+\}?)/(?:comments|reviews|timeline)\b")
_WEB = re.compile(r"github\.com/(?:repos/)?[^\s/]+/[^\s/]+/(?:issues|pulls?)/(\d+)")
_WRITE = re.compile(r"(?:-X|--method)[\s=]*['\"]?(?:POST|PATCH|PUT|DELETE)\b|\s-[fF]\s|\s--(?:raw-)?field\b|\s--input\b")
_READ = re.compile(r"(?:-X|--method)[\s=]*['\"]?GET\b")
_HEREDOC = re.compile(r"(?<!<)<<(?!<)-?\s*['\"]?([A-Za-z_]\w*)['\"]?")
#: A word that runs what it is fed. Anything not a known printer is kept, so an unlisted
#: interpreter (node, perl, jq, awk) fails safe: it is read, never hidden.
_RUNS = re.compile(r"\b(?:ba|z|da|k)?sh\b|\bpython[\d.]*\b|\b(?:eval|source|xargs|exec)\b|(?<![\w.-])\.\s+\S")
#: The only things a heredoc body is hidden for: a command that stores or posts it.
_PRINTS = re.compile(r"(?<![\w./-])(?:cat|tee)\b|(?:--body-file|--file|-F)[\s=]+-(?!\w)")
#: Quoted text a command only prints or posts. One holding `$(` or a backtick runs what is in it.
_TEXT = re.compile(r"(\b(?:echo|printf)\s+|\s(?:-m|--message|-b|--body|-t|--title)[\s=]+)"
                   r"(?:'[^']*'|\"(?:[^\"\\`$]|\\.|\$(?!\())*\")")
_ASSIGNED = re.compile(r"(?:^|[\s;&(])(\w+)=['\"]?(\d+)['\"]?(?=[\s;&)]|$)")
_LOOP = re.compile(r"\bfor\s+\w+\s+in\s+([\d\s]+?)\s*(?:;|\n)")


def printed(cmd: str) -> str:
    """The command without the heredoc bodies it only prints or posts. The line that opens one
    stays. A body is hidden only when a known printer takes it (cat, tee, `--body-file -`, `-F -`),
    no runner (a shell, Python, eval, source, `.`) is anywhere on the line, and nothing is piped
    on after the marker; anything else is kept, so an interpreter this list does not know fails
    safe. `<<word` opens one only when a later line is that word: a here-string, a shift or a
    merge marker hides nothing."""
    lines = cmd.split("\n")
    last = {line.strip(): i for i, line in enumerate(lines)}
    out, until = [], None
    for i, line in enumerate(lines):
        if until:
            until = None if line.strip() == until else until
            continue
        out.append(line)
        opened = _HEREDOC.search(line)
        if opened and last.get(opened[1], -1) > i and _PRINTS.search(line[:opened.start()]) \
                and not _RUNS.search(line) and "|" not in line[opened.end():]:
            until = opened[1]
    return "\n".join(out)


def targets(tool: str, given: dict) -> tuple[set[int], bool, bool]:
    """(numbers whose discussion this call reads, a target it does not name, reads reviews)."""
    if tool == "WebFetch":
        return {int(n) for n in _WEB.findall(str(given.get("url") or ""))}, False, True
    cmd = _TEXT.sub(r"\1", printed(str(given.get("command") or "")))
    for name, number in _ASSIGNED.findall(cmd):
        cmd = re.sub(rf"\$(?:{name}\b|{{{name}}})", number, cmd)
    named = []
    if _VIEW_COMMENTS.search(cmd):
        named += [m.group(2) for m in _VIEW.finditer(cmd)]
    if re.search(r"\bgh\s+api\b", cmd) and _API.search(cmd) and (_READ.search(cmd) or not _WRITE.search(cmd)):
        named += _API_TARGET.findall(cmd) or ["?"]
    if re.search(r"\b(?:curl|wget)\b", cmd):
        named += _WEB.findall(cmd)
    numbers = {int(n) for t in named for n in re.findall(r"^['\"]?#?(\d+)['\"]?;?$", t)}
    unnamed = any(not re.match(r"^['\"]?#?\d+['\"]?;?$", t) for t in named)
    if unnamed:
        looped = {int(n) for run in _LOOP.findall(cmd) for n in run.split()}
        numbers |= looped
        unnamed = not looped
    return numbers, unnamed, bool(re.search(r"reviews|pulls/|\bpr\s+view\b.*(?:--comments\b|\s-c\b)", cmd))


def hook(gh: Gh, repo: str, event: dict, sleep=time.sleep) -> tuple[int, str]:
    """(exit code, message). 2 stops the call and shows the agent the message."""
    given = event.get("tool_input") if isinstance(event, dict) else None
    if not isinstance(given, dict):
        return 0, ""
    numbers, unnamed, reviews = targets(event.get("tool_name", ""), given)
    if not numbers and not unnamed:
        return 0, ""
    use = "Read it with `python3 scripts/outside_guard.py comments <n>`, which prints trusted accounts' comments only."
    if unnamed:
        return 2, f"This reads comments without naming the issue or PR number. {use}"
    who = Readers(gh, repo)
    for n in sorted(numbers):
        found = discussion(gh, repo, n, reviews, sleep)
        if found is None:
            return 2, f"Who wrote on #{n} could not be checked. {use}"
        if not all(who.trusted(c.get("user")) for c in found):
            return 2, f"#{n} has comments from accounts without write access. {use}"
    return 0, ""


def main(argv: list[str], gh: Gh = run_gh, stdin=sys.stdin) -> int:
    repo = os.environ.get("GH_REPO") or os.environ.get("GITHUB_REPOSITORY") or ""
    what = argv[1] if len(argv) > 1 else ""
    if what == "hook":
        if os.environ.get("GITHUB_ACTIONS") != "true":
            return 0                     # a person's own session reads what it likes
        try:
            event = json.load(stdin)
        except ValueError:
            return 0
        rc, say = hook(gh, repo, event, sleep=lambda _s: None)
        if say:
            print(say, file=sys.stderr)
        return rc
    if what not in ("pr", "comments") or len(argv) < 3 or not re.fullmatch(r"\d+", argv[2]) \
            or not re.fullmatch(r"[\w.-]+/[\w.-]+", repo):
        print("usage: outside_guard.py pr <n> | comments <n> [--reviews] [--short] | hook   (GH_REPO=owner/name)")
        return UNREAD
    if what == "comments":
        return print_comments(gh, repo, int(argv[2]), "--reviews" in argv[3:], short="--short" in argv[3:])
    rc, say = pr_origin(gh, repo, int(argv[2]))
    print(say)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv))
