#!/usr/bin/env python3
r"""Gate: static checks over every `.github/workflows/*.yml`.

WHY THIS EXISTS

On 2026-10-09 the nightly produced a correct, QA'd PR that could not merge.
Tracing it surfaced four defects in the agent loop's own plumbing, each there
since the code was written, and not one produced a red run anybody read (#313):

    defect                                                    caught by
    --------------------------------------------------------  -------------
    1. agent-merge read `steps.pr.outputs.sha` inside the     check 1 (here)
       step whose id is `pr` -- always empty, HTTP 422
    2. close-on-evidence lacked `pull-requests: read`, so     check 2 (here)
       its close step got HTTP 403 -- and its `if` had never
       passed, so the step had never run to show it
    3. pr-gates omitted `ready_for_review` from `types`, so   check 3 (here)
       a draft PR got no checks (#303)
    4. agent-merge fetched `isDraft` and never read it        NOT CAUGHT

Nothing read those files. `verify-production.yml` asserts against the deployed
site and `pr-gates.yml` runs the gates over the tree; neither looked at the
automation that decides what reaches either.

WHAT IT CHECKS

 1. self-reference   A step with `id: X` whose own `run` / `with` / `env` /
                     `if` contains `steps.X.outputs.` -- always empty at that
                     point. Shell comments are stripped from `run` first
                     (YAML does NOT strip them from a block scalar), because
                     agent-merge.yml now DISCUSSES that exact expression in
                     prose beside the fix. The strip is quote-aware: a `#`
                     inside quotes is text, not a comment.
 2. permissions      Every `gh` call in a `run:` block, cross-checked against
                     the job's effective `permissions` (job-level if present,
                     else workflow-level; write implies read; an omitted scope
                     is `none`). A missing scope is a FAIL, never a warning.
                     Only calls whose token IS the workflow token are judged:
                     `GH_TOKEN` is resolved step env -> job env -> workflow
                     env. Any other secret is SKIPPED and printed. No token at
                     all is a FAIL -- `gh` cannot authenticate. A `gh api`
                     path or a `gh` subcommand it cannot classify is PRINTED
                     as unclassified, never guessed at, and does not fail.
                     Text inside a claude-code-action `prompt:` or
                     `claude_args` is not inspected: that action authenticates
                     with its own App token, not GITHUB_TOKEN.
 3. trigger types    `pull_request` / `pull_request_target` must carry an
                     explicit `types:` list including `ready_for_review`. The
                     default set is [opened, synchronize, reopened]. PyYAML
                     parses the `on:` key as boolean True; handled.
 6. last-command     (#317) A bash/sh step whose LAST command is
                     `[ test ] && action` with no `|| ...` after it: a false
                     test makes the step exit 1 with no message, and `set -e`
                     does not save it. Comments are stripped first, so a
                     trailing comment does not hide it.
 7. gnu-regex        (#317) `\+` or `\?` (an odd number of backslashes) in
                     the pattern of a `sed` / `grep` at command position that
                     carries no -E/-r(sed)/-P/-F flag. GNU-only, literal on
                     BSD/macOS, and a trap for anyone who thinks it is ERE.
                     Heredoc bodies are scanned; comments are not.

Exit codes: 0 pass, 1 fail, 2 COULD NOT VERIFY (PyYAML missing, or no workflow
files at all). 2 is not a pass.

A file that does not parse is a FAILURE, not a skip -- a checker that silently
narrows its own scope and reports success is the failure this gate is for.
`EXPECTED_WORKFLOWS` is pinned so a deleted or renamed workflow cannot vanish
silently; raise it when adding one, never lower it to get green.

WHAT IT DOES NOT CATCH, stated plainly

 * Defect 4 (a value fetched and never read). Detecting "unused" needs data
   flow through shell; this is pattern matching. It would have caught nothing
   about `isDraft`.
 * Anything about EFFECT. A workflow can satisfy all three checks and still
   do nothing: a trigger that never fires, an `if` that is never true, a step
   that is `continue-on-error` and quietly fails. #313 part 2, a weekly
   outcome report, is the answer to that class; this gate is not.
 * Whether a permission is *sufficient* beyond the scope name -- repository
   settings (e.g. "allow Actions to create PRs") are invisible from the tree.
 * `gh` calls it cannot see: inside a script file, behind an alias, or in a
   multi-line quoted string whose line happens not to start at a command
   position.
 * A `${{ }}` expression read through `steps['x']` index syntax.
 * Check 6: only the LAST logical line is read, then only its last `;`/`&`
   list (#2038). So a `[ ] && x` that is the last line of a final
   `if`/`for`/`{ }` / function body, or inside a multi-line `[ ] && {` group, or
   inside a multi-line quoted string, is invisible; so is a hazard behind
   `if`/`case`, or after an `&&` from a non-test first word (`a && [ x ] && y`).
   `[ x ] && cat <<EOF` is invisible too: the last line is the delimiter. Since
   #2038 a leading `!` is skipped, `[ x ] && y; echo done` and a backgrounded
   `[ x ] && y &` are NOT flagged, and `a; [ x ] && y` IS (it is a real hazard).
 * Check 7: `\+` inside a multi-line quoted script or shell held in an env
   value; `\+` inside a `[\+]` bracket expression or a sed REPLACEMENT (a false
   positive -- reword with `[+]`); `\|` alternation; a pattern in a variable.
   A here-string is dropped before the flags are read (#2038), as one word or
   one quoted span: `<<<$(a b)` splits on the space and is not covered. For sed,
   a cluster is cut at its first `i` (GNU: `-iE` is in-place with suffix `E`),
   so a `-e`-clustered script (`-ne 's/a\+/b/p'`) is not parsed, and a `sed`
   inside `$(...)` is only as good as command-position detection.
 * Heredocs: a delimiter built from a variable (`<<$X`), mid-word quoting
   (`<<E'O'F`), and a body line that ends in a backslash. An unterminated
   heredoc is read to the end of the block, as bash reads it.

stdlib + PyYAML only (PyYAML is present transitively via uvicorn[standard]; it
is not declared in pyproject.toml). No network.

    uv run python scripts/verify_workflows.py [--dir .github/workflows]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover - environmental
    print("COULD NOT VERIFY (exit 2) - PyYAML is not importable. This is NOT a pass.\n"
          "  It is a transitive dependency of uvicorn[standard]; `uv sync` provides it.")
    sys.exit(2)

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DIR = ROOT / ".github" / "workflows"

# Pinned so a workflow cannot be deleted or renamed out of the sweep silently.
# Raise it when adding one.
EXPECTED_WORKFLOWS = 19   # +agent-queue.yml, 2026-11-02 (+main-red-report.yml, 2026-10-28)

# Triggers whose default `types` omit `ready_for_review`.
PR_TRIGGERS = ("pull_request", "pull_request_target")

# Triggers that give a job a WRITE token while the head of the pull request is
# chosen by someone who may not have write access to this repository (#358):
#
#   pull_request_target  runs the BASE repo's definition against a fork head
#   workflow_run         fires in the BASE repo after a `pull_request` run,
#                        with the base definition and a write token
#   issue_comment        body and author are arbitrary
#
# In a workflow carrying one of these, no `${{ }}` may appear inside a `run:`
# block. See check 5 for why that rule is "none" rather than a list of unsafe
# expressions.
PRIVILEGED_TRIGGERS = ("pull_request_target", "workflow_run", "issue_comment")

# (file, trigger) -> why it need not listen for `ready_for_review`. An entry
# here is a hole in check 3; each one must justify itself beside it.
# The `types:` value is part of what the exemption means, so it is stored and
# asserted. See the check below for what QA demonstrated when it was not.
TRIGGER_EXEMPT: dict[tuple[str, str], tuple[str, list[str]]] = {
    # agent-merge's `pull_request_target` leg exists to react to the `qa-pass`
    # LABEL, and `types: [labeled]` is that intent stated explicitly. Draft
    # state is not what it waits on: it un-drafts the PR itself, in the
    # "Take it out of draft" step, once gates are green and qa-pass is set.
    ("agent-merge.yml", "pull_request_target"):
        ("reacts to the qa-pass label; un-drafts the PR itself before merging",
         ["labeled"]),
}

LEVELS = {"none": 0, "read": 1, "write": 2}

# gh subcommand -> (scope, level). Unknown subcommands are reported as
# unclassified rather than guessed at.
PR_READ = {"view", "list", "diff", "checks", "status"}
PR_WRITE = {"edit", "merge", "comment", "ready", "create", "close", "review"}
ISSUE_READ = {"view", "list"}
ISSUE_WRITE = {"close", "comment", "edit", "create", "reopen"}
RUN_READ = {"download", "view", "list"}
RUN_WRITE = {"rerun", "cancel", "delete"}
WORKFLOW_READ = {"list", "view"}
WORKFLOW_WRITE = {"run", "enable", "disable"}

# `gh api` flags that consume the next token, so it is not mistaken for the path.
API_VALUE_FLAGS = {"-X", "--method", "-H", "--header", "-f", "--raw-field",
                   "-F", "--field", "-q", "--jq", "--input", "--hostname",
                   "-t", "--template", "--cache", "-p", "--preview"}
API_FIELD_FLAGS = {"-f", "--raw-field", "-F", "--field", "--input"}
WRITE_METHODS = {"POST", "PATCH", "PUT", "DELETE"}


class Report:
    def __init__(self) -> None:
        self.failures: list[str] = []
        self.notes: list[str] = []

    def fail(self, file: str, line: int | None, where: str, rule: str, msg: str) -> None:
        loc = f"{file}:{line}" if line else file
        self.failures.append(f"FAIL  {loc}  {where}  [{rule}]  {msg}")

    def note(self, text: str) -> None:
        self.notes.append(text)


# --------------------------------------------------------------------------
# Shell text handling
# --------------------------------------------------------------------------

# `<<` / `<<-` then a delimiter: bare, 'quoted', "quoted" or \escaped. A
# `$` is left out of a bare delimiter on purpose: that is a delimiter built
# from a variable, which this scanner does not follow (stated in the docstring).
HEREDOC_OP = re.compile(r"""<<(-?)[ \t]*(?:'([^'\n]+)'|"([^"\n]+)"|\\?([^\s;&|<>()'"\\$]+))""")


def _heredoc_at(text: str, i: int):
    """(strip_tabs, delimiter, end offset) when `text[i:]` opens a heredoc, else None.

    `<<<` is a here-string and `((1 << 2))` is arithmetic; neither has a body.
    """
    if text[i + 1:i + 2] != "<" or text[i + 2:i + 3] == "<" or text[i - 1:i] == "<":
        return None
    seg = text[text.rfind("\n", 0, i) + 1:i]
    if seg.rfind("((") > seg.rfind("))"):
        return None
    m = HEREDOC_OP.match(text, i)
    if not m:
        return None
    return m.group(1) == "-", m.group(2) or m.group(3) or m.group(4), m.end()


def strip_shell_comments(text: str) -> str:
    """Blank out `# ...` comments, preserving newlines (so line numbers hold).

    A `#` starts a comment only when it is unquoted AND at the start of a word
    (line start or after whitespace) -- so `$#`, `${#x}` and `"a # b"` survive.
    Quote state carries across lines, as the shell's does.

    HEREDOC BODIES ARE SKIPPED (#317): inside one, `'` and `#` are plain text,
    so a bare apostrophe in the body ("don't") used to flip the quote tracker
    and leave every later comment unstripped -- the gate then reported a
    self-reference in prose it had been told to ignore. The body is kept
    VERBATIM, not blanked: GitHub interpolates `${{ }}` inside it exactly as
    anywhere else (check 1 must still see it), and a heredoc can be a script
    that runs later. Only comment stripping and quote tracking are suspended.
    """
    out: list[str] = []
    quote: str | None = None
    pending: list[tuple[bool, str]] = []   # heredocs opened on the current line
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if quote == "'":
            if c == "'":
                quote = None
            out.append(c)
        elif quote == '"':
            if c == "\\" and i + 1 < n:
                out.append(c)
                i += 1
                out.append(text[i])
            else:
                if c == '"':
                    quote = None
                out.append(c)
        else:
            if c == "\\" and i + 1 < n:
                out.append(c)
                i += 1
                out.append(text[i])
            elif c in "'\"":
                quote = c
                out.append(c)
            elif c == "#" and (i == 0 or text[i - 1] in " \t\n"):
                while i < n and text[i] != "\n":
                    i += 1
                continue  # the newline itself is appended by the next pass
            elif c == "<" and (hd := _heredoc_at(text, i)):
                strip_tabs, delim, end = hd
                pending.append((strip_tabs, delim))
                out.append(text[i:end])
                i = end
                continue
            elif c == "\n" and pending:
                out.append(c)
                i += 1
                for strip_tabs, delim in pending:
                    while i < n:   # an unterminated body runs to the end, as in bash
                        k = text.find("\n", i)
                        k = n if k < 0 else k
                        line = text[i:k]
                        out.append(text[i:k + 1])
                        i = k + 1
                        if (line.lstrip("\t") if strip_tabs else line) == delim:
                            break
                pending = []
                continue
            else:
                out.append(c)
        i += 1
    return "".join(out)


def logical_lines(text: str) -> list[tuple[int, str]]:
    """(0-based first physical line, text) with backslash continuations joined."""
    result: list[tuple[int, str]] = []
    buf, start = "", 0
    for idx, raw in enumerate(text.split("\n")):
        if not buf:
            start = idx
        if raw.rstrip().endswith("\\"):
            buf += raw.rstrip()[:-1] + " "
            continue
        result.append((start, buf + raw))
        buf = ""
    if buf:
        result.append((start, buf))
    return result


GH_WORD = re.compile(r"(?<![\w./$-])gh\s+(?=\S)")
CONTROL_PREFIX = ("&&", "||", ";", "|", "(", "`", "!", "{", "$(")
CONTROL_WORD = re.compile(r"(?:^|\s)(?:then|do|else|if|elif|while|until)$")
# `VAR=value gh ...` runs gh at command position with VAR in its environment.
# Strip any run of such assignments off the END of the prefix before testing
# it. Without this, `GH_TOKEN="$PR_TOKEN" gh pr create` (agent-work's rescue
# net, #669) was invisible to the permission check -- measured: the
# `pull-requests: write -> read` mutation in mutate_verify_workflows.py went
# MISSED the moment that prefix was added.
ENV_ASSIGNMENTS = re.compile(
    r"(?:(?<=\s)|^)(?:[A-Za-z_][A-Za-z0-9_]*=(?:\"[^\"]*\"|'[^']*'|[^\s\"']*)\s+)+$")


def at_command_position(prefix: str) -> bool:
    """True when a word that follows `prefix` on its line starts a command."""
    prefix = ENV_ASSIGNMENTS.sub("", prefix).rstrip()
    return (prefix == "" or prefix.endswith(CONTROL_PREFIX)
            or bool(CONTROL_WORD.search(prefix)))


def command_args(rest: str) -> list[str]:
    """Argument tokens of one command: up to the first control operator."""
    toks: list[str] = []
    for t in re.findall(r"\"[^\"]*\"|'[^']*'|\S+", rest):
        if t.startswith(("&&", "||", ";", "|", ")")) or t in ("&", "2>&1"):
            break
        toks.append(t)
    return toks


def gh_calls(run_text: str) -> list[tuple[int, list[str]]]:
    """Every `gh` invoked at COMMAND position: (0-based line, argument tokens).

    Command position excludes prose mentions such as
    `echo "... by hand: gh workflow run ..."`, which is the shape agent-merge
    uses in its warning text.
    """
    calls: list[tuple[int, list[str]]] = []
    for lineno, line in logical_lines(strip_shell_comments(run_text)):
        for m in GH_WORD.finditer(line):
            if at_command_position(line[: m.start()]):
                calls.append((lineno, command_args(line[m.end():])))
    return calls


# GNU-only regex escapes. In a POSIX basic regex `\+` and `\?` mean "one or more"
# and "optional" on GNU userland (the runner) and are literal characters on
# BSD/macOS, and `+` / `?` alone are literal everywhere. #317. The pattern wants
# an ODD number of backslashes: `\\+` is an escaped backslash then a literal plus.
SED_GREP_WORD = re.compile(r"(?<![\w./$-])(sed|grep)\s+(?=\S)")
GNU_ESCAPE = re.compile(r"(?<!\\)(?:\\\\)*\\[+?]")
# Flags that switch the pattern to ERE/PCRE/fixed text, where `\+` is a literal
# plus (or, for -F, nothing special). `grep -r` is recursive, NOT a regex flag.
ERE_SHORT = {"sed": set("Er"), "grep": set("EPF")}
ERE_LONG = {"--regexp-extended", "--extended-regexp", "--perl-regexp", "--fixed-strings"}


# A here-string is DATA fed to stdin, never the pattern (#2038). The whole span
# goes, because `<<<"x y\+"` would otherwise split into two tokens. An
# unterminated quote falls through to `\S+`. Alternatives are disjoint: linear.
HERE_STRING = re.compile(r"""<<<\s*(?:"(?:[^"\\]|\\.)*"|'[^']*'|\S+)""")


def _flag_letters(cmd: str, tok: str) -> str:
    """Flag letters of a `-xyz` cluster that are flags in their own right.

    GNU sed reads the rest of a cluster after `-i` as the in-place SUFFIX, so
    `sed -iE` is `-i` with suffix `E` (BRE) while `sed -Ei` is ERE (#2038).
    grep has no such option: its `-i` is ignore-case and the cluster goes on.
    """
    letters = tok[1:]
    return letters.split("i", 1)[0] if cmd == "sed" else letters


def gnu_regex_calls(run_clean: str) -> list[tuple[int, str, str]]:
    """(0-based line, command, token) for each sed/grep BRE pattern using `\\+` / `\\?`.

    `egrep` is not matched (the word boundary excludes it) and is ERE anyway.
    """
    hits: list[tuple[int, str, str]] = []
    for lineno, line in logical_lines(run_clean):
        for m in SED_GREP_WORD.finditer(line):
            if not at_command_position(line[: m.start()]):
                continue
            cmd = m.group(1)
            toks = command_args(HERE_STRING.sub(" ", line[m.end():]))
            if any(t in ERE_LONG or (re.fullmatch(r"-[A-Za-z0-9]+", t)
                                     and ERE_SHORT[cmd] & set(_flag_letters(cmd, t))) for t in toks):
                continue
            bad = next((t for t in toks if not t.startswith("-") and GNU_ESCAPE.search(t)), None)
            if bad is not None:
                hits.append((lineno, cmd, bad))
    return hits


def unquote(tok: str) -> str:
    return tok[1:-1] if len(tok) >= 2 and tok[0] == tok[-1] and tok[0] in "'\"" else tok


# --------------------------------------------------------------------------
# gh -> required permission
# --------------------------------------------------------------------------

def classify(toks: list[str]) -> tuple[str, str, str] | None:
    """(scope, level, description) or None when it cannot be classified."""
    words = [unquote(t) for t in toks if not t.startswith("-")]
    if not words:
        return None
    group = words[0]
    if group == "api":
        return classify_api(toks)
    verb = words[1] if len(words) > 1 else ""
    desc = f"gh {group} {verb}".strip()
    table = {
        "pr": ("pull-requests", PR_READ, PR_WRITE),
        "issue": ("issues", ISSUE_READ, ISSUE_WRITE),
        "run": ("actions", RUN_READ, RUN_WRITE),
        "workflow": ("actions", WORKFLOW_READ, WORKFLOW_WRITE),
    }.get(group)
    if table is None:
        return None
    scope, reads, writes = table
    if verb in writes:
        return scope, "write", desc
    if verb in reads:
        return scope, "read", desc
    return None


def classify_api(toks: list[str]) -> tuple[str, str, str] | None:
    path, method, has_fields = None, "GET", False
    i = 0
    toks = list(toks)
    # drop the `api` word itself
    while i < len(toks) and toks[i].startswith("-"):
        i += 1
    i += 1
    while i < len(toks):
        t = toks[i]
        flag = t.split("=", 1)[0]
        if t.startswith("-"):
            if flag in ("-X", "--method"):
                method = (unquote(toks[i + 1]) if "=" not in t and i + 1 < len(toks)
                          else t.split("=", 1)[-1]).upper()
            if flag in API_FIELD_FLAGS:
                has_fields = True
            i += 1 if "=" in t else (2 if flag in API_VALUE_FLAGS else 1)
            continue
        if path is None:
            path = unquote(t)
        i += 1
    if path is None:
        return None
    # gh switches to POST when fields are supplied without an explicit method.
    write = method in WRITE_METHODS or (has_fields and method == "GET")
    level = "write" if write else "read"
    desc = f"gh api {path}"
    if re.search(r"/pulls(?:[/?]|$)", path):
        return "pull-requests", level, desc
    if "/actions/" in path:
        return "actions", level, desc
    if re.search(r"/check-(?:runs|suites)(?:[/?]|$)", path):
        return "checks", level, desc
    return None


# --------------------------------------------------------------------------
# YAML structure
# --------------------------------------------------------------------------

def yaml_get(mapping: dict, key: str):
    """PyYAML (YAML 1.1) parses the bare key `on` as boolean True."""
    if key in mapping:
        return mapping[key]
    if key == "on" and True in mapping:
        return mapping[True]
    return None


def step_lines(text: str) -> dict[tuple[str, int], tuple[int, int]]:
    """(job, step index) -> (1-based line of the step, 1-based line of run body).

    safe_load throws line numbers away; compose keeps them, so a failure can
    point at file:line instead of making the author search.
    """
    out: dict[tuple[str, int], tuple[int, int]] = {}
    root = yaml.compose(text)
    if not isinstance(root, yaml.MappingNode):
        return out
    jobs = next((v for k, v in root.value if k.value == "jobs"), None)
    if not isinstance(jobs, yaml.MappingNode):
        return out
    for jk, jv in jobs.value:
        if not isinstance(jv, yaml.MappingNode):
            continue
        steps = next((v for k, v in jv.value if k.value == "steps"), None)
        if not isinstance(steps, yaml.SequenceNode):
            continue
        for idx, sv in enumerate(steps.value):
            run_line = sv.start_mark.line + 1
            if isinstance(sv, yaml.MappingNode):
                for k, v in sv.value:
                    if k.value == "run":
                        run_line = v.start_mark.line + (2 if v.style in ("|", ">") else 1)
            out[(jk.value, idx)] = (sv.start_mark.line + 1, run_line)
    return out


def leaves(obj) -> list[str]:
    if isinstance(obj, dict):
        return [s for v in obj.values() for s in leaves(v)]
    if isinstance(obj, list):
        return [s for v in obj for s in leaves(v)]
    return [] if obj is None else [str(obj)]


def effective_permissions(job: dict, doc: dict):
    """(perms dict or None when undeclared anywhere, where it came from)."""
    for src, container in (("job", job), ("workflow", doc)):
        if "permissions" in container:
            p = container["permissions"]
            if p is None:
                return {}, src
            if p == "read-all":
                return {"*": "read"}, src
            if p == "write-all":
                return {"*": "write"}, src
            if isinstance(p, dict):
                return p, src
            return {}, src
    return None, "nowhere"


def perm_level(perms: dict, scope: str) -> int:
    if scope in perms:
        return LEVELS.get(str(perms[scope]), 0)
    return LEVELS.get(str(perms.get("*", "none")), 0)


WORKFLOW_TOKEN = re.compile(r"\$\{\{\s*(?:github\.token|secrets\.GITHUB_TOKEN)\s*\}\}")


def resolve_token(step: dict, job: dict, doc: dict) -> str | None:
    for container in (step, job, doc):
        env = container.get("env")
        if isinstance(env, dict):
            for key in ("GH_TOKEN", "GITHUB_TOKEN"):
                if key in env:
                    return str(env[key])
    return None


# --------------------------------------------------------------------------
# The three checks
# --------------------------------------------------------------------------

def check_workflow_run_targets(name: str, doc: dict, known: set[str], rep: Report) -> None:
    """A `workflow_run` trigger must name a workflow some file declares.

    `workflows:` matches a workflow's `name:` FIELD, never its filename, and an
    unmatched entry is not an error GitHub reports — the trigger simply never
    fires. That is the most expensive failure shape in this repository: wiring
    that reads as present and does nothing.

    Measured 2026-10-20. `agent-steward.yml` was given

        workflow_run:
          workflows: ["agent-work"]

    while `agent-work.yml` declares `name: Agent work`. Nothing matched, so the
    trigger added to make the steward react to a finished cycle could never have
    fired — on top of the separate bot-actor defect #439 fixed in the same
    trigger. Two never-fires bugs stacked in six lines, both the same class as
    #421, and both inside the change written to end #421.

    A workflow with no `name:` is known by its path, which is what GitHub lists,
    so that spelling is accepted too.
    """
    on = yaml_get(doc, "on")
    if not isinstance(on, dict):
        return
    wr = on.get("workflow_run")
    if not isinstance(wr, dict):
        return
    targets = wr.get("workflows")
    if not isinstance(targets, list) or not targets:
        rep.fail(name, None, "(on: workflow_run)", "workflow-run-target",
                 "`workflow_run` with no `workflows:` list — it will fire for "
                 "every workflow in the repository, which is almost never meant")
        return
    for t in targets:
        if not isinstance(t, str) or t not in known:
            rep.fail(name, None, "(on: workflow_run)", "workflow-run-target",
                     f"`workflows: [{t!r}]` names no workflow in this repository. "
                     f"It matches a workflow's `name:` field, not its filename, so "
                     f"this trigger NEVER FIRES and says nothing about it. "
                     f"Declared names: {', '.join(sorted(known))}")


def check_triggers(name: str, doc: dict, rep: Report) -> None:
    on = yaml_get(doc, "on")
    if isinstance(on, str):
        on = {on: None}
    elif isinstance(on, list):
        on = {t: None for t in on}
    if not isinstance(on, dict):
        rep.fail(name, None, "(workflow)", "trigger-types", "no readable `on:` block")
        return
    for trig in PR_TRIGGERS:
        if trig not in on:
            continue
        cfg = on[trig]
        types = cfg.get("types") if isinstance(cfg, dict) else None
        if isinstance(types, str):
            types = [types]
        # Keyed on (file, trigger), the exemption used to survive ANY `types:`
        # value — including None. QA changed agent-merge's `types: [labeled]` to
        # `[opened]`, then deleted the line, and both stayed green while the gate
        # PRINTED the old justification as though still true:
        #     EXEMPT agent-merge.yml ... types=None -- reacts to the qa-pass label
        # The justification is specifically that `[labeled]` IS the intent; once
        # the value changes it no longer holds. An exemption that cannot notice
        # it has stopped applying is a place to hide the defect check 3 is for.
        if (name, trig) in TRIGGER_EXEMPT:
            why, exempt_types = TRIGGER_EXEMPT[(name, trig)]
            if sorted(types or []) != sorted(exempt_types):
                rep.fail(name, None, f"on.{trig}", "trigger-types",
                         f"`types: {types}` is exempt only as `types: {exempt_types}` "
                         f"({why}). The exemption was granted for that exact value; "
                         "with a different one it does not apply. Restore the value, "
                         "or remove the TRIGGER_EXEMPT entry and justify the new one.")
                continue
            rep.note(f"EXEMPT  {name}  `{trig}` types={types}  -- {why}")
            continue
        if not types:
            rep.fail(name, None, f"on.{trig}", "trigger-types",
                     "no explicit `types:` list. The default set is [opened, synchronize, "
                     "reopened] and omits `ready_for_review`, so a draft PR that is later "
                     "readied emits an event nothing listens to (#303). List the types, "
                     "including ready_for_review.")
        elif "ready_for_review" not in types:
            rep.fail(name, None, f"on.{trig}", "trigger-types",
                     f"`types: {types}` omits `ready_for_review` -- a draft PR that is "
                     "readied later gets no run (#303).")


#: `.claude/commands/` — a slash command's body is where its ONE action lives.
COMMANDS_DIR = ROOT / ".claude" / "commands"


#: A subagent runs inside the top-level session, so `--allowedTools` is its
#: ceiling too: a tool the subagent DECLARES but the workflow omits is denied at
#: the moment the subagent reaches for it.
#:
#: MEASURED 2026-10-25, run 40225736898. `agent-prioritise` granted
#: `Agent,Read,Write,Glob,Grep,TodoWrite,Bash` and dispatched `project-manager`,
#: whose own definition declares `Read, Grep, Glob, Bash, WebFetch`. The dispatch
#: succeeded -- `Agent` was allowed, so the check above passed -- and then the
#: subagent was denied `WebFetch`. Result: `num_turns: 2`,
#: `permission_denials_count: 1`, `is_error: true`, $1.30, no `/tmp/report.md`,
#: and "Publish the queue" failed with "No files were found". The loop had not
#: succeeded since 2026-10-18.
#:
#: `agent-work.yml` records the same failure shape for the top-level agent:
#: "enumerating verbs left the first nightly cycle with 4 denials and nothing to
#: show ... A half-blocked agent spends its turns discovering what it may not
#: do." The check above learned that lesson for `Agent` alone; this one carries
#: it to the tools the dispatch is FOR.
def _agent_declared_tools(agent: str, agents_dir: Path) -> set[str] | None:
    """The `tools:` front-matter of one agent definition, or None if unreadable."""
    f = agents_dir / f"{agent}.md"
    if not f.is_file():
        return None
    try:
        m = re.search(r"^tools:\s*(.+)$", f.read_text(encoding="utf-8"), re.M)
    except OSError:
        return None
    if not m:
        return None   # no declaration is not a denial; it inherits
    return {t.strip() for t in m.group(1).split(",") if t.strip()}


def _check_subagent_declared_tools(name: str, jid: str, allowed: set[str],
                                   with_: dict, rep: "Report",
                                   cmd_dir: Path) -> None:
    prompt = str(with_.get("prompt") or "")
    agents_dir = cmd_dir.parent / "agents"
    for slash in re.findall(r"(?m)^[ \t]*/([a-z][a-z0-9-]*)(?=[ \t]|$)", prompt):
        f = cmd_dir / f"{slash}.md"
        if not f.is_file():
            continue
        try:
            body = f.read_text(encoding="utf-8")
        except OSError:
            continue
        for sub in sorted(set(re.findall(
                r"""subagent_type\s*=\s*["']([a-z][a-z0-9-]*)""", body))):
            declared = _agent_declared_tools(sub, agents_dir)
            if not declared:
                continue
            missing = sorted(declared - allowed)
            if missing:
                rep.fail(name, None, f"jobs.{jid}", "subagent-tools",
                         f"runs `/{slash}`, which dispatches `{sub}`, whose definition "
                         f"declares {missing} -- denied by --allowedTools "
                         f"{sorted(allowed)}. `Agent` being allowed is not enough: the "
                         f"allow-list is the SUBAGENT's ceiling too, and it is denied the "
                         f"moment it reaches for one. Measured on run 40225736898: 2 turns, "
                         f"1 denial, no output, $1.30.")


def check_subagent_tools(name: str, doc: dict, rep: Report,
                         cmd_dir: Path = COMMANDS_DIR) -> None:
    """A loop whose command dispatches a subagent must allow the `Agent` tool.

    `--allowedTools` is an ALLOW-LIST: a tool absent from it is denied. Three of
    the commands in `.claude/commands/` state their action as a literal
    `Agent(subagent_type=...)` call -- `/prioritise`, `/discover` and
    `/agent-cycle`. Only `agent-work.yml` lists `Agent`.

    The failure is not a crash. The top-level agent cannot dispatch, so it does
    the work itself -- which silently discards the whole point of the dispatch:
    the subagent's own definition. `project-manager` is read-only BY DEFINITION
    ("you read BACKLOG.md but never write it"), ranks from `gh issue list`
    rather than titles, and carries the closure permission the delivery agents
    are denied. None of that constrains a top-level agent improvising the same
    job from the command file's prose.

    So this is a FAIL, not a note: a green run that produced the right artefact
    by the wrong actor is the harder kind of wrong to notice.
    """
    for jid, job in (doc.get("jobs") or {}).items():
        if not isinstance(job, dict):
            continue
        for step in (job.get("steps") or []):
            if not isinstance(step, dict):
                continue
            if "claude-code-action" not in str(step.get("uses") or ""):
                continue
            with_ = step.get("with") or {}
            if not isinstance(with_, dict):
                continue
            args = str(with_.get("claude_args") or "")
            m = re.search(r"--allowedTools\s+[\"']([^\"']*)[\"']", args)
            if not m:
                continue   # no allow-list at all: nothing is denied, nothing to check
            allowed = {t.strip() for t in m.group(1).split(",") if t.strip()}
            if "Agent" in allowed:
                _check_subagent_declared_tools(name, jid, allowed, with_, rep, cmd_dir)
                continue
            # Only a slash command at the START of a prompt line is an invocation;
            # `/tmp/report.md` and `/admin/ops` appear in prose all over these files.
            prompt = str(with_.get("prompt") or "")
            # `/name` then whitespace or end of line. The lookahead is what keeps
            # `/tmp/report.md` and `/admin/ops` out: a second `/` is not whitespace.
            # NOT anchored at end-of-line -- `/discover ${{ inputs.focus }}` takes an
            # argument, and an earlier version of this check missed it for that alone.
            for slash in re.findall(r"(?m)^[ \t]*/([a-z][a-z0-9-]*)(?=[ \t]|$)", prompt):
                f = cmd_dir / f"{slash}.md"
                if not f.is_file():
                    continue
                try:
                    body = f.read_text(encoding="utf-8")
                except OSError:
                    continue
                if not re.search(r"\bAgent\s*\(|subagent_type\s*=", body):
                    continue
                rep.fail(name, None, f"jobs.{jid}", "subagent-tools",
                         f"runs `/{slash}`, whose action in .claude/commands/{slash}.md is an "
                         f"`Agent(subagent_type=...)` dispatch, but --allowedTools denies it: "
                         f"{sorted(allowed)}. The dispatch cannot happen, so the top-level "
                         f"agent improvises the subagent's job without its definition or its "
                         f"permissions. Add `Agent`, as agent-work.yml does.")


def run_blocks(text: str) -> list[tuple[int, str]]:
    """(1-based line of each `run:` body line, that line) for every run: scalar.

    Hand-scanned rather than taken from `yaml.compose`, because the check below
    needs the RAW text: safe_load would already have resolved nothing (the
    expression is literal inside the scalar) but compose would hand back a
    single blob whose internal line numbers must then be recomputed anyway.
    A block ends at the first line indented no further than the `run:` key.
    """
    out: list[tuple[int, str]] = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        m = re.match(r"^(\s*)run:\s*[|>]", lines[i])
        if not m:
            i += 1
            continue
        ind = len(m.group(1))
        i += 1
        while i < len(lines):
            ln = lines[i]
            if ln.strip() and len(ln) - len(ln.lstrip()) <= ind:
                break
            out.append((i + 1, ln))
            i += 1
    return out


def check_interpolation(name: str, text: str, doc: dict, rep: Report) -> None:
    """Check 5: no `${{ }}` inside a `run:` block of a privileged workflow (#358).

    WHY THE RULE IS "NONE", NOT "NO UNSAFE ONES"
    --------------------------------------------
    `${{ }}` is textual substitution performed BEFORE bash parses the script.
    An interpolated value is not a shell string, it is shell source. So the
    question is never "is this quoted properly" -- there is no quoting that
    survives, because the quotes are part of the text being replaced.

    A gate that allowed "safe" expressions would have to decide which values an
    outsider can influence, and that judgment is exactly what went wrong:
    `agent-merge` interpolated a pull-request HEAD BRANCH NAME into
    `case "${{ steps.pr.outputs.branch }}" in` -- the agent-branch filter
    itself -- in a job holding contents+actions write, with no fork guard.
    `git check-ref-format` accepts `$ ( ) " ` ; & |` in a branch name and
    `${IFS}` stands in for the forbidden space, so the filter was the injection
    point and ran before it could reject anything.

    Values reach these jobs through `env:` instead, where bash never re-parses
    them, and are expanded quoted. That is mechanical, so this gate is too.

    SHELL COMMENTS ARE NOT STRIPPED, AND USED TO BE. The reasoning that stripped
    them was "a gate that cannot tell a warning from an occurrence would punish
    explaining itself" -- which reads well and is wrong about the only thing that
    matters: GitHub substitutes into the WHOLE run: string and has no concept of
    a shell comment. A `${{ ... }}` on a commented line is interpolated exactly
    like any other, so a multi-line untrusted value breaks out of the comment on
    its second line; and an EMPTY one is a syntax error that makes GitHub refuse
    the entire file.

    That is not hypothetical. `agent-steward.yml` carried an empty expression
    inside a run: block comment -- in the comment explaining this very rule --
    from #438 until 2026-10-20. Every push produced a zero-job failed run of a
    workflow listed by PATH instead of name, with no annotation through any API
    endpoint, and this gate printed `ok ... no `${{ }}` in any run: block` on it
    the whole time. Measured by bisection on a probe branch, which is the only
    instrument that can see this.

    Across all 15 workflows the strict rule costs exactly one reworded comment,
    so "punish explaining itself" was never the trade it looked like.
    """
    on = yaml_get(doc, "on")
    if isinstance(on, str):
        on = {on: None}
    elif isinstance(on, list):
        on = {trig: None for trig in on}
    if not isinstance(on, dict):
        return  # check_triggers already failed this file
    privileged = [trig for trig in PRIVILEGED_TRIGGERS if trig in on]
    if not privileged:
        return

    hits = 0
    for lineno, raw in run_blocks(text):
        if "${{" not in raw:
            continue
        # DETECTION IS THE PRESENCE OF `${{`, NOT A MATCH ON THE WHOLE
        # EXPRESSION. The first draft of this check reported
        # `re.findall(r"\$\{\{[^}]*\}\}")` and exited 0 on
        # `${{ format('{0}', steps.pr.outputs.branch) }}` -- `[^}]*` stops at
        # the `}` inside `{0}`, so a real defect read as clean and the gate
        # even printed "ok". mutate_verify_workflows.py caught it, and check 1
        # above carries a comment about the identical trap, which is how a
        # second instance of one mistake ends up in one file.
        #
        # So: every `${{` is a failure, and the expression text is only ever
        # used to make the message readable.
        for idx in (m.start() for m in re.finditer(r"\$\{\{", raw)):
            end = raw.rfind("}}")
            expr = raw[idx:end + 2] if end > idx else raw[idx:]
            if len(expr) > 90:
                expr = expr[:87] + "..."
            hits += 1
            rep.fail(name, lineno, "(run:)", "interpolation",
                     f"`{expr.strip()}` is substituted into shell before bash parses it; "
                     f"this workflow is triggered by {'/'.join(privileged)}, so pass it "
                     "through `env:` and expand it quoted instead (#358). A SHELL COMMENT "
                     "IS NOT AN EXEMPTION -- GitHub substitutes into the whole run: string "
                     "and does not know bash would skip the line; reword the comment so it "
                     "does not spell the construct.")
    if not hits:
        rep.note(f"ok    {name}  [interpolation]  privileged trigger "
                 f"({'/'.join(privileged)}); no `${{{{ }}}}` in any run: block")


TEST_WORDS = ("[", "[[", "test")


def _top_level_lists(line: str) -> list[tuple[int, int, str]]:
    """(start, end, op) for each UNQUOTED operator at nesting depth 0 in one logical line.

    ops are `;`, a lone `&`, `&&` and `||`. Quotes, backslashes and (/{ nesting
    are tracked, so `"a || b"`, `{ a; b; }` and `$(a; b)` hide theirs; depth is
    floored at 0 so a stray `)` or `}` cannot turn the scan off. A `&` that is
    part of a redirect (`2>&1`, `>&2`, `<&3`, `&>f`, `|&`) is not an operator.
    Backticks are read as a quote: a `;` inside one is not at the top level.
    """
    ops: list[tuple[int, int, str]] = []
    quote: str | None = None
    depth, i, n = 0, 0, len(line)
    while i < n:
        c = line[i]
        if quote == "'":
            if c == "'":
                quote = None
        elif quote in ('"', "`"):
            if c == "\\" and i + 1 < n:
                i += 1
            elif c == quote:
                quote = None
        elif c == "\\" and i + 1 < n:
            i += 1
        elif c in "'\"`":
            quote = c
        elif c in "({":
            depth += 1
        elif c in ")}":
            depth = max(0, depth - 1)
        elif depth == 0:
            if c == ";":
                ops.append((i, i + 1, ";"))
            elif line.startswith("&&", i) or line.startswith("||", i):
                ops.append((i, i + 2, line[i:i + 2]))
                i += 1
            elif c == "&" and not (line[i + 1:i + 2] == ">" or line[i - 1:i] in ("<", ">", "|") and i > 0):
                ops.append((i, i + 1, "&"))
        i += 1
    return ops


def last_command_hazard(run_clean: str) -> int | None:
    """0-based line of a final `[ test ] && action` with nothing after it, else None.

    A step's exit status is its LAST command's. When the test is false,
    `[ x ] && y` exits 1 and the step fails with no error message, and `set -e`
    does not save it (`bash -c 'set -e; [ 1 = 2 ] && echo y'` exits 1, because
    a failure inside an `&&` list is exempt from errexit and is then the
    script's own status). #317. Comments are already stripped, so a trailing
    comment line does not hide it. Not caught: see the docstring.

    "Last command" is the last `;`/`&`-separated list on the last line, read at
    nesting depth 0 and outside quotes (#2038): `[ x ] && y; echo done` ends on
    `echo`, and `[ x ] && y &` is backgrounded (status 0), so neither is flagged;
    `[ x ] && echo "a || b"` has no real `||`, and `! [ x ] && y` still fails.
    A trailing `;` is dropped, as the shell does, so `[ x ] && y;` is flagged.
    """
    last = None
    for start, line in logical_lines(run_clean):
        if line.strip():
            last = (start, line.strip())
    if last is None:
        return None
    start, line = last
    ops = _top_level_lists(line)
    seps = [o for o in ops if o[2] in (";", "&")]
    end = len(line)
    while seps and not line[seps[-1][1]:end].strip():
        if seps[-1][2] == "&":
            return None   # backgrounded: the step's status is not this list's
        end = seps.pop()[0]
    begin = seps[-1][1] if seps else 0
    words = line[begin:end].split()
    while words and words[0] == "!":
        words.pop(0)
    if not words or words[0] not in TEST_WORDS:
        return None
    ands = [o for o in ops if o[2] == "&&" and begin <= o[0] < end]
    if not ands:
        return None
    if any(o[2] == "||" and ands[-1][0] < o[0] < end for o in ops):
        return None
    return start


def check_job(name: str, text_lines: dict, jid: str, job: dict, doc: dict, rep: Report) -> None:
    steps = job.get("steps")
    if not isinstance(steps, list):
        return
    perms, perms_src = effective_permissions(job, doc)
    for idx, step in enumerate(steps):
        if not isinstance(step, dict):
            continue
        sline, rline = text_lines.get((jid, idx), (None, None))
        label = step.get("name") or step.get("id") or f"#{idx + 1}"
        where = f"job={jid} step={label!r}"
        run = step.get("run")
        run_clean = strip_shell_comments(run) if isinstance(run, str) else ""

        # 1. self-referencing step output ---------------------------------
        sid = step.get("id")
        if sid:
            # Must sit inside a `${{ ... }}` span. GitHub interpolates ONLY
            # there, so a bare `steps.<id>.outputs.x` in a shell string is inert
            # text and reporting it is a false positive — QA found it with
            #     echo "see steps.live.outputs.ok in the next step"   -> FAIL
            # which is exactly the kind of prose this repo writes beside a fix.
            #
            # The harness ENSHRINED that false positive: its mutation
            # "self-reference inside a QUOTED string is not a comment" planted an
            # uninterpolated mention and REQUIRED exit 1, so it would have passed
            # forever holding the wrong answer, and fixing the gate would have
            # read as a harness regression. That mutation now uses `${{ ... }}`,
            # which is a real defect, and a control pins the other side.
            #
            # EXTRACT the span, then search inside it. The first version of this
            # used a single pattern with `[^}]*` between `${{` and the
            # reference, reasoning that a character class could not run past its
            # own closing braces into a later expression. True, and it also
            # could not run past a `}` INSIDE the same expression — so any
            # `format()` placeholder hid the reference completely:
            #
            #   ${{ format('v{0}-{1}', github.run_number, steps.tag.outputs.sha) }}
            #
            # is defect 1 of #313 verbatim, and the `[^}]*` version exited 0 on
            # it while the version before THAT exited 1. A narrowed check that
            # misses a real defect is worse than the false positive it fixed.
            # Found by QA; reproduced here with old and new side by side before
            # changing anything. `MUTATIONS` now pins it.
            #
            # `.*?` is safe once the match is confined to one span: finditer
            # yields each `${{ ... }}` separately, so a reference cannot be
            # attributed to a span it does not sit in.
            span = re.compile(r"\$\{\{(.*?)\}\}", re.S)
            ref = re.compile(r"steps\." + re.escape(str(sid)) + r"\.outputs\b")
            sources = {"run": run_clean, "if": str(step.get("if", "")),
                       "with": "\n".join(leaves(step.get("with"))),
                       "env": "\n".join(leaves(step.get("env")))}
            for field, body in sources.items():
                hit = None
                for sp in span.finditer(body):
                    inner = ref.search(sp.group(1))
                    if inner:
                        # offset of the reference within `body`, so the reported
                        # line is the reference's own and not the span's start.
                        hit = sp.start(1) + inner.start()
                        break
                if hit is not None:
                    ln = sline
                    if field == "run" and rline:
                        ln = rline + body[:hit].count("\n")
                    rep.fail(name, ln, where, "self-reference",
                             f"step id `{sid}` reads its own `steps.{sid}.outputs.*` in `{field}`"
                             " -- empty at that point (defect 1 in #313: HTTP 422). Use the event "
                             "payload, or read it in a LATER step.")

        # 6. a step that ends on `[ test ] && action` ----------------------
        shell = step.get("shell") or ((job.get("defaults") or {}).get("run") or {}).get("shell") \
            or ((doc.get("defaults") or {}).get("run") or {}).get("shell")
        if run_clean and (shell is None or (str(shell).split() or ["bash"])[0] in ("bash", "sh")):
            bad = last_command_hazard(run_clean)
            if bad is not None:
                rep.fail(name, (rline + bad) if rline else sline, where, "last-command",
                         "the step's LAST command is `[ test ] && action`: when the test is "
                         "false it exits 1 and the step fails with no message, and `set -e` "
                         "does not help (#317). End it with `|| true`, or write "
                         "`if ...; then ...; fi`.")

        # 7. GNU-only `\+` / `\?` in a sed/grep basic regex ---------------
        for gl, gcmd, gtok in gnu_regex_calls(run_clean):
            rep.fail(name, (rline + gl) if rline else sline, where, "gnu-regex",
                     f"`{gcmd} ... {gtok[:40]}` uses `\\+` or `\\?` in a basic regex: GNU-only "
                     "(literal on BSD/macOS) and easy to mistake for ERE (#317). Use "
                     "`grep -oE '...[0-9]+'` / `sed -E`, or `[+]` for a literal plus.")

        # 2. gh calls vs permissions --------------------------------------
        if not run_clean:
            continue
        calls = gh_calls(run)
        # SHELL HELD IN AN ENV VALUE COUNTS TOO (2026-11-23). agent-merge keeps
        # one function in job env `HEAD_CHECKS_FN` and two steps `eval` it; its
        # `gh api .../check-runs` lives there, not in `run:`, so this check
        # stopped seeing it and the `checks: read removed` mutation went
        # MISSED. Every `eval "$NAME"` pulls NAME's text in from step, job or
        # workflow env; its calls report the step's line.
        nrun = len(run.splitlines())
        for var in dict.fromkeys(re.findall(r'\beval\s+"?\$\{?([A-Za-z_][A-Za-z0-9_]*)\}?"?', run_clean)):
            body = next((e[var] for e in (step.get("env"), job.get("env"), yaml_get(doc, "env"))
                         if isinstance(e, dict) and isinstance(e.get(var), str)), None)
            if body is not None:
                calls += [(-1 - nrun, toks) for _ln, toks in gh_calls(body)]
        if not calls:
            continue
        token = resolve_token(step, job, doc)
        if token is None:
            rep.fail(name, sline, where, "permissions",
                     "calls `gh` but no GH_TOKEN/GITHUB_TOKEN is set in step, job or workflow "
                     "env -- gh cannot authenticate. Add `GH_TOKEN: ${{ github.token }}`.")
            continue
        if not WORKFLOW_TOKEN.search(token):
            rep.note(f"SKIPPED  {name}  {where}  {len(calls)} gh call(s) use a non-workflow "
                     f"token ({token.strip()[:40]}); permissions block does not apply")
            continue
        seen: set[tuple[str, str]] = set()
        for lineno, toks in calls:
            ln = (rline + lineno) if (rline and lineno >= 0) else sline
            cls = classify(toks)
            if cls is None:
                rep.note(f"UNCLASSIFIED  {name}:{ln}  {where}  `gh {' '.join(toks)[:70]}`"
                         " -- not in the rule table; not judged")
                continue
            scope, need, desc = cls
            if (scope, need) in seen:
                continue
            seen.add((scope, need))
            if perms is None:
                rep.fail(name, ln, where, "permissions",
                         f"`{desc}` needs `{scope}: {need}` but no `permissions:` block exists "
                         "at job or workflow level. Declare one -- an undeclared block inherits "
                         "whatever the repository default is, which is invisible from the tree.")
                continue
            have = perm_level(perms, scope)
            if have < LEVELS[need]:
                got = next((k for k, v in LEVELS.items() if v == have), "none")
                rep.fail(name, ln, where, "permissions",
                         f"`{desc}` needs `{scope}: {need}`; the {perms_src}-level block "
                         f"grants `{scope}: {got}` (an omitted scope is `none`) -- "
                         f"expect HTTP 403 at run time.")


class _NoDupes(yaml.SafeLoader):
    """A loader that REFUSES a duplicate mapping key, as GitHub's parser does.

    `yaml.safe_load` silently keeps the last of a duplicated key, so a workflow
    with two `name:` keys parses here and is rejected by GitHub — which reports
    it as a zero-job failed run on EVERY PUSH, names the workflow by its path
    rather than its name, and exposes no annotation through the API.

    MEASURED, because the first version of this docstring asserted it. A minimal
    otherwise-valid workflow carrying a duplicated `name:` was pushed to a probe
    branch on 2026-10-20 and produced exactly that run; the same file with one
    `name:` produced none.

    It is NOT, however, what broke `agent-steward.yml`. #440 introduced a
    duplicate `name:` into a file that was already out of service for an
    unrelated reason (see `check_empty_expression`), so the duplicate was masked
    from the moment it landed and removing it changed nothing visible. Two
    defects of the same signature, stacked — which is precisely why each needs
    its own gate rather than one diagnosis standing in for both.
    """


def _no_dupes(loader, node, deep=False):
    """Refuse a duplicated key, comparing the KEY NODES rather than their values.

    Constructing the key first is the obvious shape and it is wrong twice over.
    With `deep=False` PyYAML defers nested construction, so every complex key
    (`? [a, b]`) comes back as an empty list — two different ones compare equal
    and the gate invents a duplicate. And an unhashable key then dies with
    `TypeError` before any of this is reached. Both were measured against
    hand-written files; the false positive is the dangerous one, because a gate
    that cries wolf gets relaxed.

    Workflow keys are always scalars, so scalars are what this compares. A
    non-scalar key is left to PyYAML, which raises `found unhashable key` and is
    reported by `check_file` as a parse failure — which is what it is.
    """
    seen: set[str] = set()
    for k, _v in node.value:
        if not isinstance(k, yaml.ScalarNode):
            continue
        if k.value in seen:
            raise yaml.constructor.ConstructorError(
                None, None, f"duplicate key {k.value!r}", k.start_mark)
        seen.add(k.value)
    return yaml.SafeLoader.construct_mapping(loader, node, deep)


_NoDupes.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _no_dupes)


def check_no_duplicate_keys(path: Path, rep: Report) -> None:
    """GitHub rejects a duplicated key; PyYAML does not. Reject it here."""
    try:
        yaml.load(path.read_text(encoding="utf-8"), _NoDupes)
    except yaml.constructor.ConstructorError as exc:
        if not (exc.problem or "").startswith("duplicate key"):
            return  # PyYAML's own construction error; check_file reports it as [parse]
        line = exc.problem_mark.line + 1 if exc.problem_mark else None
        rep.fail(path.name, line, "(file)", "duplicate-key",
                 f"{exc.problem} — GitHub refuses the whole file and reports it as a "
                 f"zero-job failed run on every push, with no annotation anywhere. "
                 f"`yaml.safe_load` keeps the last one silently, which is why this "
                 f"needs its own check.")
    except (yaml.YAMLError, UnicodeDecodeError):
        pass  # the ordinary parse check in check_file reports this


_EMPTY_EXPR = re.compile(r"\$\{\{\s*\}\}")


def walk_strings(node, path=()):
    """Every string value in the parsed document, with its key path.

    PARSED, deliberately, not the raw text: GitHub evaluates expressions in
    values, and the YAML parser has already removed YAML comments by the time it
    sees them. Measured on a probe branch 2026-10-20 -- an empty expression in a
    YAML comment is harmless, the same characters inside a `run:` block scalar
    make GitHub refuse the file. Walking the parse is what tells those apart.
    """
    if isinstance(node, str):
        yield path, node
    elif isinstance(node, dict):
        for k, v in node.items():
            yield from walk_strings(v, path + (str(k),))
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from walk_strings(v, path + (str(i),))


def check_empty_expression(name: str, text: str, doc: dict, rep: Report) -> None:
    """An empty `${{ }}` is a SYNTAX ERROR and GitHub refuses the whole file.

    Separate from check 5 because it is not about injection and not about
    privileged triggers: `${{ }}` in any value of any workflow takes the file
    out of service entirely. The failure is also uniquely hard to see -- a
    zero-job failed run on every push, the workflow listed by path rather than
    name, and no annotation on any API endpoint, so `gh run view --log` says
    only "log not found". It cost six failed runs and two wrong diagnoses on
    2026-10-20 before a bisection on a probe branch found it.
    """
    hits = 0
    for path, value in walk_strings(doc):
        if not _EMPTY_EXPR.search(value):
            continue
        frag = next(l for l in value.splitlines() if _EMPTY_EXPR.search(l))
        lineno = next((i + 1 for i, l in enumerate(text.splitlines())
                       if frag.strip() and frag.strip() in l), None)
        hits += 1
        rep.fail(name, lineno, f"({'.'.join(path[-2:]) or 'file'}:)", "empty-expression",
                 "an EMPTY `${{ }}` is a syntax error, so GitHub refuses this whole file "
                 "and every push produces a zero-job failed run with no annotation "
                 f"anywhere -- found in {'.'.join(path)}: {frag.strip()[:70]!r}")
    if not hits:
        rep.note(f"ok    {name}  [empty-expression]  no empty `${{{{ }}}}` in any value")


def declared_names(files: list[Path]) -> set[str]:
    """Every name GitHub knows a workflow in this repo by.

    Its `name:` when it has one, and otherwise the repo-relative path, which is
    what the API lists (`agent-steward.yml` had no `name:` and appeared as
    `.github/workflows/agent-steward.yml` until 2026-10-20).
    """
    out: set[str] = set()
    for f in files:
        try:
            doc = yaml.safe_load(f.read_text(encoding="utf-8"))
        except (yaml.YAMLError, UnicodeDecodeError):
            continue
        nm = doc.get("name") if isinstance(doc, dict) else None
        out.add(nm if isinstance(nm, str) and nm.strip() else f".github/workflows/{f.name}")
    return out


def check_file(path: Path, rep: Report, known: set[str] | None = None) -> None:
    name = path.name
    try:
        text = path.read_text(encoding="utf-8")
        doc = yaml.safe_load(text)
        lines = step_lines(text)
    except (yaml.YAMLError, UnicodeDecodeError) as exc:
        first = str(exc).strip().splitlines()[0] if str(exc).strip() else type(exc).__name__
        rep.fail(name, None, "(file)", "parse",
                 f"cannot parse -- a file this gate cannot read is a failure, not a skip: {first}")
        return
    if not isinstance(doc, dict) or not isinstance(doc.get("jobs"), dict):
        rep.fail(name, None, "(file)", "parse", "no top-level `jobs:` mapping")
        return
    check_triggers(name, doc, rep)
    check_subagent_tools(name, doc, rep)
    if known is not None:
        check_workflow_run_targets(name, doc, known, rep)
    check_empty_expression(name, text, doc, rep)
    check_interpolation(name, text, doc, rep)
    for jid, job in doc["jobs"].items():
        if isinstance(job, dict):
            check_job(name, lines, str(jid), job, doc, rep)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dir", default=str(DEFAULT_DIR),
                    help="workflows directory (default .github/workflows)")
    args = ap.parse_args()
    wdir = Path(args.dir)

    files = sorted(list(wdir.glob("*.yml")) + list(wdir.glob("*.yaml")))
    if not files:
        print(f"COULD NOT VERIFY (exit 2) - no workflow files in {wdir}. This is NOT a pass.")
        return 2

    known = declared_names(files)
    rep = Report()
    if len(files) < EXPECTED_WORKFLOWS:
        rep.failures.append(
            f"FAIL  {wdir}  [count]  found {len(files)} workflow files, expected at least "
            f"{EXPECTED_WORKFLOWS} (EXPECTED_WORKFLOWS) -- one was deleted or renamed out of "
            "the sweep. If that was deliberate, lower the pin in the same commit and say why.")
    for f in files:
        check_no_duplicate_keys(f, rep)
        check_file(f, rep, known)

    for n in rep.notes:
        print(n)
    for f in rep.failures:
        print(f)
    if rep.failures:
        print(f"\nFAIL - {len(rep.failures)} problem(s) across {len(files)} workflow files")
        return 1
    print(f"PASS - {len(files)} workflow files; duplicate keys, empty expressions, "
          f"workflow_run targets, self-reference, subagent tools, "
          f"gh-vs-permissions, "
          "pull_request types, run:-interpolation, last-command and gnu-regex checks clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
