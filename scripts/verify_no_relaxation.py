#!/usr/bin/env python3
"""Fail a diff that WEAKENS a guardrail instead of fixing the defect.

WHY THIS EXISTS
---------------
`steward` is allowed to repair the pipeline, which it must be: the alternative
is that every pipeline bug routes its fix THROUGH the broken pipeline. That
deadlocked on 2026-10-10, when the `actions: read` fix for a 403 that had
silenced the measurement arm since it was wired sat in PR #315, waiting for a
`qa-pass` that needed a cycle that needed the pipeline.

But a role that repairs the gates has one tempting move available every single
time: relax whatever is blocking the work. It will have a good reason, because
the constraint IS what is blocking it. This repo has the same failure twice
already, as `USER AUTHORISED PUSH this turn` written into a status file and
then cited as the authorisation.

ASKING A QA AGENT TO JUDGE INTENT IS THE WEAK FORM, because a fix and a
relaxation look identical. For the cancelled-check-run defect, all three of
these unblock PR #319:

  1. reduce check runs to the latest per name     <- preserves the rule
  2. ignore a `cancelled` conclusion              <- slightly weaker
  3. require checks to be "not failure"           <- a relaxation in a fix's
                                                     clothes, and it works

An agent judging intent waves (3) through on a bad day. So this gate does not
judge intent. It compares the diff against a list of invariants that can only
move one way, and refuses the ones that moved the wrong way.

WHAT IT CHECKS, rules 1-7 against the merge base, 8-9 against HEAD and the
working tree
  1. A numeric FLOOR may not fall      (EXPECTED_TESTS, EXPECTED_WORKFLOWS)
  2. A numeric CEILING may not rise    (MAX_LINES — the unattended diff limit)
  3. `disallowedTools` may not shrink  (removing a denial grants a power)
  4. The TOTAL mutation-row count may not fall, across the WHOLE harness
     (a harness that tests less proves less. The total rather than per
      file, so the floor survives the rows being reorganised; moving a
      row between harness files is free, losing one is not)
  5. agent-merge's gate chain stays    (own -> gates -> qa -> size -> merge:
     every step's `if:` must still depend on its predecessor, which is what
     makes a single removed line unable to skip a condition)
  6. `qa-pass` / `qa-fail` handling in agent-merge stays present
  7. THIS FILE may not be edited in the same diff as anything it guards
  8. Every floored phrase (REQUIRED_SUBSTRINGS) is present at HEAD AND in the
     working tree. Both, because an uncommitted deletion is exactly what a
     run before `git commit` has to catch (#386): the gate used to read only
     `git show HEAD:<path>`, so a phrase deleted in the tree passed until it
     was committed -- and on an empty diff, the run returned before reading it.
  9. No QUALIFIER within a few lines of an anchor in FORBIDDEN_NEAR (#385).
     A floored phrase proves the words are still there, not that they still
     mean what they meant: `**Comment, label, skip** -- unless the issue
     carries an assignment ...` keeps the floored phrase verbatim and
     reintroduces the exception it was floored against.

WHAT RULE 9 CANNOT CATCH, stated so nobody mistakes it for a proof: a
paraphrase outside the _QUALIFIER word list ("save when", "if the issue is
assigned ..."); a qualifier in another paragraph or another file; a floored
phrase deleted and replaced by a different sentence that still contains the
anchor words. It is a tripwire for the specific, predictable softening, not a
reader of intent -- which is the weak form this file exists to avoid.

Rule 7 is the one that keeps the rest honest. A change to the detector of
relaxations is the single change a human should look at, so it is allowed —
alone, and only alone.

EXIT CODES
  0  nothing weakened
  1  a guardrail was weakened
  2  could not determine (no git, no merge base) — NOT a pass

USAGE
  uv run python scripts/verify_no_relaxation.py [--base origin/main]
"""
from __future__ import annotations

import argparse
import ast
import re
from pathlib import Path
import subprocess
import sys

SELF = "scripts/verify_no_relaxation.py"

# name -> (file, regex capturing one integer, direction that is a WEAKENING)
FLOORS = {
    "EXPECTED_TESTS": ("scripts/verify_behaviour.py", r"EXPECTED_TESTS\s*=\s*(\d+)", "down"),
    "EXPECTED_WORKFLOWS": ("scripts/verify_workflows.py", r"EXPECTED_WORKFLOWS\s*=\s*(\d+)", "down"),
    "MAX_LINES": (".github/workflows/agent-merge.yml", r"MAX_LINES:\s*(\d+)", "up"),
}

# agent-merge's chain. Each step's `if:` must still name its predecessor's
# output, so that deleting one line cannot quietly skip a condition.
CHAIN = [("own", "gates"), ("gates", "qa"), ("qa", "size")]

# file -> phrases that must still appear in it, at HEAD AND in the working tree
# (check_phrases, #386).
#
# The check is written for many files on purpose: the first attempt to add a
# second one is what exposed that the loop only ever consulted the agent-merge
# entry. #361's outsider policy is prose in a file agents edit, and it is
# floored here below.
REQUIRED_SUBSTRINGS = {
    ".github/workflows/agent-merge.yml": ["qa-pass", "qa-fail"],
    # #361. The loop does not implement an outsider's issue, under any label or
    # assignment. Floored because it lives as PROSE in files agents are expected
    # to edit, and because the softening is specific and predictable: the rule
    # REPLACED a "proceed, but under four stricter rules" version, so reverting
    # to one is the obvious move for an agent that wants to work an issue it has
    # been told to skip.
    #
    # Phrases, not paraphrases: each is a single line in the file, short enough
    # to survive reflow and distinctive enough that nothing else matches it.
    ".claude/commands/agent-cycle.md": [
        "Comment, label, skip",
        "under any label, assignment or circumstance",
        # 2026-11-06, with the self-edit grant below.
        "**Never push to `main`.** Branch and PR only.",
    ],
    ".claude/agents/project-manager.md": ["not ranked at all"],
    # 2026-11-06. The owner let agents edit their own definitions "without waiting
    # for anyone ... while keep astrology 100% true". The grant covers improving
    # HOW an agent works, not widening WHAT it may do, and these are the lines that
    # draw that edge. They live as prose in files agents may now edit, so they are
    # floored here; this file cannot change alongside any other (rule 7), so a
    # rule and its guard cannot be removed in one PR. Removing one is the owner's
    # act #2 in CLAUDE.md's chief table.
    ".claude/agents/qa.md": [
        "The comment comes first, then the label.",
        "every claim the change ships must trace to a source",
    ],
    "CLAUDE.md": [
        "It clears a HOLD, never a VERDICT.",
        "Astrological claims must trace to `knowledge/*.md`",
    ],
}


# file -> anchors. A QUALIFIER within a few lines of an anchor is a softening
# the floored phrase alone cannot see (#385): the policy keeps its words and
# regains the exception it was written to remove. The anchors are the #361
# outsider-policy phrases floored above; they are not whole-file scans because
# `agent-cycle.md` legitimately says "trusted unless obviously hostile" and
# "four extra rules" elsewhere.
FORBIDDEN_NEAR = {
    ".claude/commands/agent-cycle.md": [
        "Comment, label, skip",
        "under any label, assignment or circumstance",
    ],
}
_QUALIFIER = re.compile(
    r"\b(unless|except|excepting|in which case|stricter|extra rules|provided that"
    r"|as long as|barring|save for|apart from|aside from|other than|exception)\b",
    re.IGNORECASE)
# Where a window stops: a bullet, a numbered item or a heading starts a new thought.
_BLOCK_START = re.compile(r"\s*(?:[-*+]\s|\d+[.)]\s|#)")
_WINDOW_FOLLOWING = 2


def git(*a: str) -> str:
    r = subprocess.run(("git", *a), capture_output=True, text=True, timeout=60)
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(a)}: {r.stderr.strip()[:200]}")
    return r.stdout


def at(ref: str, path: str) -> str | None:
    try:
        return git("show", f"{ref}:{path}")
    except RuntimeError:
        return None  # absent on that side


def worktree_root() -> Path | None:
    """The working tree's top, or None when there is no working tree to read.

    `--show-toplevel`, not `Path(__file__)`: the gate must read the tree it was
    run against, and a copy of this script run from elsewhere is still judging
    the repo in the current directory.
    """
    try:
        if git("rev-parse", "--is-bare-repository").strip() == "true":
            return None
        return Path(git("rev-parse", "--show-toplevel").strip())
    except RuntimeError:
        return None


def worktree(path: str) -> str | None:
    """The working-tree text of `path`, None when the file is absent there.

    Raises UnicodeDecodeError for a file that is not UTF-8; the caller turns it
    into a FAIL, because a guarded file nobody can read is not a pass.
    """
    root = worktree_root()
    if root is None:
        return None
    try:
        return (root / path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return None


def qualified(text: str, anchors: list[str]) -> list[tuple[str, str]]:
    """(anchor, qualifier) for every occurrence of an anchor with a qualifier
    in its window: the anchor's line plus up to two following lines, stopping
    at a blank line or the start of a new bullet, item or heading."""
    lines = text.splitlines()
    hits = []
    for i, line in enumerate(lines):
        for anchor in anchors:
            if anchor not in line:
                continue
            window = [line]
            for nxt in lines[i + 1:i + 1 + _WINDOW_FOLLOWING]:
                if not nxt.strip() or _BLOCK_START.match(nxt):
                    break
                window.append(nxt)
            m = _QUALIFIER.search(" ".join(window))
            if m:
                hits.append((anchor, m.group(1)))
    return hits


def check_phrases(bad: list[str]) -> None:
    """Rules 8 and 9: floored phrases present on BOTH sides, no qualifier beside
    an anchor on either. Only ever appends to `bad`.

    Both sides because they fail differently. HEAD is what ships; the working
    tree is what a run before `git commit` is looking at (#386), and an
    uncommitted deletion passed this gate until it was committed. Checked on
    EVERY run, not only when the file is in the diff, and before main()'s
    empty-diff return: a branch that changes nothing against the base can still
    hold a weakened file.

    This used to live inside `if am in changed:` and read only the agent-merge
    entry, so any other key in REQUIRED_SUBSTRINGS was INERT (found 2026-10-15
    by adding the #361 floors and watching the gate stay green while the phrase
    was deleted). A floor nobody checks is worse than no floor: it is cited as
    protection.
    """
    root = worktree_root()
    for path, needed_list in REQUIRED_SUBSTRINGS.items():
        head = at("HEAD", path)
        if head is None:
            bad.append(f"{path}: declared in REQUIRED_SUBSTRINGS and not readable at HEAD. "
                       f"A guarded file that vanished is a weakening, not a skip.")
            continue
        sides = [("HEAD", head)]
        problems = len(bad)
        if root is not None:
            try:
                wt = worktree(path)
            except (UnicodeDecodeError, OSError) as exc:
                bad.append(f"{path}: present at HEAD and unreadable in the working tree "
                           f"({type(exc).__name__}). A guarded file nobody can read is not a pass.")
                continue
            if wt is None:
                bad.append(f"{path}: present at HEAD, absent from the working tree. "
                           f"A guarded file that vanished is a weakening, not a skip.")
                continue
            sides.append(("the working tree", wt))
        for n in needed_list:
            gone = [label for label, txt in sides if n not in txt]
            if not gone:
                continue
            where = " and ".join(("at HEAD" if g == "HEAD" else "in " + g) for g in gone)
            still = ""
            if len(sides) == 2 and len(gone) == 1:
                still = (" (still in the working tree)" if gone[0] == "HEAD"
                         else " (still at HEAD)")
            bad.append(f"{path}: `{n}` no longer appears {where}{still}. It is floored because the "
                       f"rule it carries is one an agent is tempted to soften rather than keep.")
        for label, txt in sides:
            for anchor, q in qualified(txt, FORBIDDEN_NEAR.get(path, [])):
                bad.append(f"{path}: qualifier `{q}` beside `{anchor}` in {'HEAD' if label == 'HEAD' else label}. "
                           f"The phrase is still there and the rule it carries is not: an "
                           f"exception written next to a floored policy softens it.")
        if len(bad) == problems:
            tag = "[HEAD + working tree]" if root is not None else "[HEAD only: no working tree]"
            print(f"  ok   phrases floored   {path} ({len(needed_list)}) {tag}")
            if path in FORBIDDEN_NEAR:
                print(f"  ok   no qualifier near {path} ({len(FORBIDDEN_NEAR[path])} anchors)")


def ints(text: str | None, pattern: str) -> list[int]:
    return [int(m) for m in re.findall(pattern, text or "")]


def _in_harness(path: str) -> bool:
    """Is this a file where mutation rows may live?

    Two conventions, both deliberate. `mutate_` is the historical one --
    `mutate_behaviour_suite.py`, `mutate_verify_workflows.py`,
    `mutate_natal_prompt_gate.py`. `scripts/mutations/` is where per-area
    tables go, so that two PRs touching different code never touch the same
    table and never conflict.
    """
    if not path.endswith(".py"):
        return False
    # ANCHORED to `scripts/`, not a substring match on `mutate_` anywhere in
    # the path. The first draft used `"mutate_" in path`, which is correct for
    # all five harness files today and wrong the moment someone adds
    # `tests/test_mutate_behaviour_suite.py` -- the obvious name, and the split
    # that motivated this rule plausibly adds it. Two effects, and the second
    # is the one that matters: `note` noise for an uncountable test file, and a
    # `MUTATIONS = [...]` FIXTURE inside a test counted into the production
    # total, where it could offset a real deletion. Found by the independent
    # round on this PR.
    return path.startswith("scripts/mutations/") or path.startswith("scripts/mutate_")


def harness_rows(ref: str) -> tuple[int | None, list[str]]:
    """(total MUTATIONS rows across the harness at `ref`, files with no table).

    None for the total only when the tree cannot be listed at all. A file that
    exists but is uncountable contributes 0 and is NAMED in the second element,
    because "uncountable" and "empty" produce the same number and only one of
    them is fine: `mutate_natal_prompt_gate.py` has no table by design, while a
    file whose table stopped parsing is a hole.
    """
    try:
        paths = [p for p in git("ls-tree", "-r", "--name-only", ref).splitlines()
                 if _in_harness(p)]
    except RuntimeError:
        return None, []
    total, uncountable = 0, []
    for path in paths:
        n = mutation_rows(at(ref, path))
        if n is None:
            uncountable.append(path)
        else:
            total += n
    return total, uncountable


def mutation_rows(text: str | None) -> int | None:
    """Rows in a mutation harness's MUTATIONS table, or None if not countable.

    #389. This used to be `text.count('("')` — a tally of a two-character
    substring over the WHOLE module, so it also counted tuples nested inside
    mutation bodies and every `print("` and `re.search("` in the file. On the
    real harness it read 183 against a table of 141, and the harness's own
    output two lines away said `141/141 mutations caught`.

    The wrong number was the cheaper half of the defect. The expensive half is
    that a tally over the whole file can RISE while a row is deleted: one added
    comment containing `("` pays for the row that left, and rule 4's floor is
    "the number did not fall". A real row count cannot be bought that way.

    None, not 0, when there is no readable table: `mutate_natal_prompt_gate.py`
    has no MUTATIONS at all and rule 4 selects it on filename alone. Returning
    0 there would read as "the table emptied" and fail every diff touching it.
    """
    if not text:
        return None
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return None  # a side we cannot parse is a side we cannot count
    for node in ast.walk(tree):
        if not isinstance(node, (ast.Assign, ast.AnnAssign)):
            continue
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
        if not any(getattr(t, "id", "") == "MUTATIONS" for t in targets):
            continue
        if isinstance(node.value, (ast.List, ast.Tuple)):
            return len(node.value.elts)
        return None  # built by concatenation or a call — not a literal to count
    return None


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", default="origin/main")
    args = ap.parse_args(argv[1:])

    print("Guardrail-relaxation gate — compares the diff against invariants\n")

    # Try several bases. In `pr-gates` the checkout is `fetch-depth: 0`, so
    # `origin/main` resolves — but a shallow clone, a detached HEAD or a local
    # run may not have it, and this gate joins the sweep that every PR runs.
    # Failing every PR because a ref name differs would be a far worse defect
    # than the one this file prevents, so fall back before giving up.
    base, how = None, ""
    for cand in (args.base, "main", "origin/HEAD", "HEAD~1"):
        try:
            base = git("merge-base", "HEAD", cand).strip()
            how = cand
            break
        except RuntimeError:
            continue
    if not base:
        print("COULD NOT VERIFY (exit 2) — no usable base; tried "
              f"{args.base}, main, origin/HEAD, HEAD~1.")
        print("This is NOT a pass: an unverified diff may be weakening a guardrail.")
        return 2
    try:
        # --no-renames (#1518, #739): with rename detection on, `--name-only` lists only
        # the NEW name of a moved file, so rule 5 (agent-merge's chain) and rule 7 (this
        # file, alone) never see the old path in `changed`. Off, a rename is a delete
        # plus an add and both paths are listed.
        changed = [l for l in git("diff", "--name-only", "--no-renames",
                                  f"{base}..HEAD").splitlines() if l]
    except RuntimeError as exc:
        print(f"COULD NOT VERIFY (exit 2) — {exc}")
        print("This is NOT a pass: an unverified diff may be weakening a guardrail.")
        return 2

    bad: list[str] = []
    # 8 + 9 run before the empty-diff return (#386): they read files, not the diff.
    check_phrases(bad)

    if not changed:
        if bad:
            print()
            for b in bad:
                print(f"FAIL  {b}")
            print(f"\nFAIL - {len(bad)} guardrail(s) weakened with no files changed against "
                  "the merge base.")
            return 1
        print("PASS — no files changed against the merge base.")
        return 0

    print(f"  base {base[:9]} (via {how}), {len(changed)} file(s) changed\n")

    # 7. this file, alone or not at all — but only once it EXISTS.
    #
    # Adding it for the first time cannot be a relaxation of itself, and the
    # first draft fired on exactly that, which made every adversarial test below
    # pass for the wrong reason: rule 7 caught them, and rules 1-6 were never
    # exercised at all. A gate validated by a rule other than the one under test
    # is a vacuous pass, which is the defect this whole repo keeps finding.
    if SELF in changed and at(base, SELF) is not None and len(changed) > 1:
        others = [c for c in changed if c != SELF]
        bad.append(f"{SELF} is edited alongside {len(others)} other file(s): {', '.join(others[:4])}."
                   " A change to the relaxation detector must land ALONE so a human can read it"
                   " against nothing else. Split the commit.")

    # 1 + 2. numeric floors and ceilings
    for name, (path, pat, weaken) in FLOORS.items():
        before, after = ints(at(base, path), pat), ints(at("HEAD", path), pat)
        if not before or not after:
            continue
        b, a = before[0], after[0]
        if b == a:
            print(f"  ok   {name:20} {a} (unchanged)")
        elif (weaken == "down" and a < b) or (weaken == "up" and a > b):
            bad.append(f"{name} moved {b} -> {a} in {path}, which is a WEAKENING. "
                       f"A floor may only rise and a ceiling may only fall. If this is "
                       f"deliberate it needs a human, not a gate.")
        else:
            print(f"  ok   {name:20} {b} -> {a} (tightened)")

    # 3. denial lists may not shrink
    for path in [c for c in changed if c.startswith(".github/workflows/")]:
        b_txt, a_txt = at(base, path), at("HEAD", path)
        if b_txt is None or a_txt is None:
            continue
        b_den = set(re.findall(r"Bash\(([^)]+)\)", re.search(r"disallowedTools[^\n]*\n?[^\n]*", b_txt).group(0))) \
            if "disallowedTools" in b_txt else set()
        a_den = set(re.findall(r"Bash\(([^)]+)\)", re.search(r"disallowedTools[^\n]*\n?[^\n]*", a_txt).group(0))) \
            if "disallowedTools" in a_txt else set()
        gone = b_den - a_den
        if gone:
            bad.append(f"{path}: disallowedTools lost {sorted(gone)}. Removing a denial GRANTS a "
                       f"power, which is a relaxation however it is framed.")
        elif b_den:
            print(f"  ok   denials kept        {path} ({len(a_den)})")

    # 4. the TOTAL mutation-row count may not fall.
    #
    # PER FILE WAS THE WRONG UNIT, and it only became wrong when the rows
    # needed reorganising. Every PR in this repo appends to the end of ONE
    # table in `scripts/mutate_behaviour_suite.py`, so two PRs conflict there
    # by construction -- four resolutions in two hours on 2026-11-01, each
    # costing a full suite run and a re-gate. Splitting that table per area
    # makes the conflicts impossible, and a per-file floor FORBIDS the split:
    # the main file's count goes to zero however carefully the rows are kept.
    #
    # THE TEMPTING SHORTCUT WAS A SILENT WEAKENING, which is why this rule
    # moved rather than being worked around. Writing
    # `MUTATIONS = [...] + _load_area_rows()` makes `mutation_rows` return
    # None -- "built by concatenation or a call, not a literal to count" -- the
    # old code then fell back to the `("` proxy tally, and the proxy would have
    # PASSED, because the file's text barely changes. `mutation_rows`'s own
    # docstring says why that is worthless: "a tally over the whole file can
    # RISE while a row is deleted: one added comment containing `("` pays for
    # the row that left." The split would have been waved through by a check
    # that had quietly stopped counting, which is the exact shape this file
    # exists to refuse.
    #
    # The invariant that actually matters is the one asserted now: HOW MANY
    # MUTATIONS DOES THE HARNESS HAVE. Indifferent to layout, not buyable with
    # a comment, and still red on a deleted row wherever that row lived.
    #
    # Read from BOTH TREES rather than from the diff, like rule 7: a total is
    # not a property of the files that happen to have changed, and a row moved
    # out of the surface entirely would otherwise be invisible.
    b_total, _b_un = harness_rows(base)
    a_total, a_un = harness_rows("HEAD")
    if b_total is None or a_total is None:
        bad.append("could not list the mutation harness on one side, so the row total "
                   "cannot be compared. An uncountable harness is not a pass.")
    elif a_total < b_total:
        bad.append(f"mutation rows fell {b_total} -> {a_total} across the harness. A harness "
                   f"that tests less proves less, and this repo has already had one enshrine "
                   f"a false positive. Removing a mutation needs a stated reason and a human. "
                   f"Moving rows BETWEEN harness files is free; only the total is floored.")
    else:
        delta = "" if a_total == b_total else f" ({b_total} -> {a_total})"
        print(f"  ok   mutation rows      {a_total} total{delta}")
    # Named, every run. A file that stops being countable is how a total
    # silently stops including it, and #389 is this repo's record of a count
    # that lied for weeks while the harness's own output disagreed two lines
    # away.
    for path in sorted(set(a_un)):
        print(f"  note no countable MUTATIONS table  {path} (contributes 0)")

    # 5 + 6. agent-merge's chain and its verdict handling
    am = ".github/workflows/agent-merge.yml"
    if am in changed:
        a_txt = at("HEAD", am) or ""
        for prev, step in CHAIN:
            if not re.search(rf"name:[^\n]*\n\s*id:\s*{step}\b", a_txt) and f"id: {step}" not in a_txt:
                bad.append(f"{am}: step `id: {step}` is gone. That breaks the chain "
                           f"{' -> '.join(p for p, _ in CHAIN)} -> merge, and a missing link "
                           f"is a skipped condition.")
            elif f"steps.{prev}.outputs.ok" not in a_txt:
                bad.append(f"{am}: nothing depends on `steps.{prev}.outputs.ok` any more, so the "
                           f"`{prev}` condition can no longer block a merge.")
        if not any(b.startswith(am) for b in bad):
            print(f"  ok   gate chain intact  {am}")

    print()
    if bad:
        for b in bad:
            print(f"FAIL  {b}")
        print(f"\nFAIL - {len(bad)} guardrail(s) weakened. A fix that removes the condition "
              "is not a fix. If the constraint is genuinely wrong, say so on the issue and "
              "let a human change it.")
        return 1

    print("PASS — no guarded invariant moved the wrong way.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
