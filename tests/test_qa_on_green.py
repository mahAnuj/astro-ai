"""`qa-on-green` dispatches a round the moment the gates pass — and nothing else.

WHY THIS IS A TEST, given the charter in conftest.py.

This workflow is a shell script inside a YAML string that can spend ~50 Actions
minutes and, uniquely among the dispatchers, fires on EVERY green gate run on
every PR. Nothing type-checks it. Three of its conditions are load-bearing in a
way that is silent when wrong:

  * the author match, where `claude[bot]`'s brackets are a glob character class
    unless quoted -- unquoted it matches nothing and the workflow is inert;
  * the namespace list, where the obvious widening `^[a-z]+/(\\d+)` reads
    `measurements/40140256532-1` as issue 40140256532, ~8 times a day;
  * the LOOP GUARD, where being wrong is not inert at all. A cycle that runs a
    round, pushes a fix and ends without a verdict leaves exactly the state this
    workflow fires on. Without a per-head guard it dispatches at its own output
    forever, and the first symptom is the Actions budget.

WHAT IT MAY NOT DO. It holds `pull-requests: write`, needed for the one comment
that IS the loop guard's memory. That grant is only safe while the workflow
cannot label: a dispatcher that could label could hand itself `qa-pass` and make
`agent-merge` decorative. `steward.md` carries the same rule for the same reason
("you may not apply or remove `qa-pass` or `qa-fail` ... if you could label, you
could unblock any PR by labelling it"). Here it is pinned rather than trusted.

MEASURED, 2026-10-25, which is why this exists. PR #536's cycle shipped 16
files, ran QA round 1, fixed its findings in `f91a2bc` and stopped. Both gates
were green at 16:35Z. `detect_stalls.py` could not see the PR -- 47 minutes old
against a 4h threshold -- and once it could, it queued behind #524 and #530 at
one dispatch per steward run. A finished, green, unverified PR waited most of a
day for a round that takes fifteen minutes.
"""
from __future__ import annotations

import json
import shlex
import re
import subprocess
import tempfile
from pathlib import Path

import pytest
import yaml

WF = (Path(__file__).resolve().parent.parent
      / ".github" / "workflows" / "qa-on-green.yml")
SRC = WF.read_text(encoding="utf-8")
DOC = yaml.safe_load(SRC)
# `on:` is YAML 1.1 true. Every other workflow test in this repo hits this.
ON = DOC.get("on") or DOC.get(True)
STEPS = DOC["jobs"]["consider"]["steps"]


def _step(name: str) -> dict:
    for s in STEPS:
        if s.get("name") == name:
            return s
    raise AssertionError(f"no step named {name!r}; the workflow was restructured")


PICK = _step("Is this a PR a cycle should finish?")["run"]


def _code(text: str) -> str:
    """`text` with comment-only lines dropped.

    Scanning the raw file would match this workflow's own prose about what it
    must not do -- the comments name `--add-label` and `gh workflow run` in
    order to forbid them. A guard that fires on its own rationale is noise, and
    noise is how a real hit gets ignored.
    """
    return "\n".join(ln for ln in text.splitlines()
                      if not ln.lstrip().startswith("#"))


RUNS = _code("\n".join(s.get("run") or "" for s in STEPS))


# --- 1. the grant it holds, and the thing that makes it safe ----------------

def test_the_dispatcher_can_never_write_a_verdict_label():
    """The whole justification for `pull-requests: write` on this file.

    If this workflow could label, it could apply `qa-pass` to any PR it chose
    and `agent-merge` would merge it on the strength of a label no QA round
    wrote. That is not a hypothetical shape in this repo -- it is the
    `USER AUTHORISED PUSH` failure, which has happened twice.
    """
    for forbidden in ("--add-label", "--remove-label", "gh pr edit",
                      "gh issue edit", "gh pr ready", "gh pr merge",
                      "gh pr close", "gh issue close"):
        assert forbidden not in RUNS, (
            f"qa-on-green.yml contains {forbidden!r}. It holds "
            f"`pull-requests: write` only for its dispatch comment; a verdict "
            f"is written by scripts/qa_verdict.sh and by nothing else."
        )


def test_the_permission_block_grants_no_more_than_it_needs():
    perms = DOC["permissions"]
    assert perms["contents"] == "read", "a dispatcher never needs to push"
    assert perms["actions"] == "write", "needed to dispatch agent-work"
    assert perms["issues"] == "read"
    assert "packages" not in perms and "id-token" not in perms


# --- 2. the trigger ---------------------------------------------------------

def test_the_trigger_names_the_workflow_by_its_name_and_not_its_filename():
    """`workflows: ["pr-gates"]` matched nothing and fired never.

    That exact mistake killed `agent-steward.yml`'s `workflow_run` leg, which
    is #421's class -- wiring that reports present and never runs. The value
    must be pr-gates.yml's `name:`.
    """
    # verify-build joined in #912, for the `red` job only (the green path is
    # still gated on PR gates). Both must be real `name:` values.
    assert ON["workflow_run"]["workflows"] == ["PR gates", "verify-build"]
    pr_gates = (WF.parent / "pr-gates.yml").read_text(encoding="utf-8")
    assert re.search(r"^name:\s*PR gates\s*$", pr_gates, re.M), (
        "pr-gates.yml no longer declares `name: PR gates`, so this trigger "
        "now matches nothing and this workflow can never fire"
    )
    verify_build = (WF.parent / "verify-build.yml").read_text(encoding="utf-8")
    assert re.search(r"^name:\s*verify-build\s*$", verify_build, re.M), (
        "verify-build.yml no longer declares `name: verify-build`, so its red runs are never seen"
    )


def test_it_is_serialised_so_two_pushes_do_not_race():
    # Per PR branch and gate workflow, never one global group: GitHub keeps one
    # pending run per group and cancels the older one, which dropped #1165's
    # decision (run 44059296498, 2026-11-17) when several PRs went green at once.
    group = DOC["concurrency"]["group"]
    assert group.startswith("qa-on-green-")
    assert "${{ github.event.workflow_run.head_branch }}" in group
    # PER BRANCH AND PATH since 2026-12-02 (#1290, #1517): a green PR-gates run
    # and a red verify-build run never share a group (a pending green was
    # cancelled, #1517), and two red runs always do (both dispatched a fix, #1290).
    assert "'green'" in group and "'red'" in group and "'idle'" in group
    assert DOC["concurrency"]["cancel-in-progress"] is False


# --- 3. the author gate, executed ------------------------------------------

def _author_case() -> str:
    m = re.search(r'(case ",\$AGENT_AUTHORS," in.*?\n\s*esac)', PICK, re.S)
    assert m, "the author `case` is no longer recognisable"
    return m.group(1)


def _accepts(author: str, authors: str = "claude[bot],mahAnuj") -> bool:
    """Drive the REAL `case` block, not a reimplementation of it."""
    script = (
        'author="$1"\n'
        'AGENT_AUTHORS="$2"\n'
        'say() { :; }\n'
        + _author_case().replace("exit 0", "exit 1") + "\n"
        'echo ACCEPTED\n'
    )
    p = subprocess.run(["bash", "-c", script, "bash", author, authors],
                       capture_output=True, text=True,
                       env={"PATH": "/usr/bin:/bin"})
    return "ACCEPTED" in p.stdout


@pytest.mark.parametrize("author", ["claude[bot]", "mahAnuj"])
def test_an_agent_author_is_accepted(author):
    assert _accepts(author), author


@pytest.mark.parametrize("author", [
    "b", "o", "t",                 # what `[bot]` matches as a character class
    "claude[bot]-x", "Claude[bot]", "xclaude[bot]",
    "dependabot[bot]", "mahAnu", "notmahAnuj",
])
def test_a_near_miss_on_the_author_is_refused(author):
    assert not _accepts(author), author


def _shipped_authors() -> str:
    """The SHIPPED list, owner expression resolved -- not a fixture copy."""
    env = _step("Is this a PR a cycle should finish?")["env"]
    return env["AGENT_AUTHORS"].replace("${{ github.repository_owner }}", "mahAnuj")


@pytest.mark.parametrize("author", [
    "claude[bot]", "mahAnuj",
    # #669, owner's decision 2026-11-02: the identities agent-work's rescue net
    # opens a PR as. Every PR it opened before this (#617, #643, #663) was
    # orphaned -- green, unlabelled, and never given a QA round.
    "github-actions[bot]", "shubhagya-publisher[bot]",
])
def test_the_shipped_list_accepts_every_identity_the_loop_opens_prs_as(author):
    assert _accepts(author, _shipped_authors()), author


@pytest.mark.parametrize("author", [
    "dependabot[bot]", "renovate[bot]", "github-actions", "shubhagya-publisher",
    "xgithub-actions[bot]", "b", "o", "t",
])
def test_the_shipped_list_still_refuses_any_other_bot(author):
    assert not _accepts(author, _shipped_authors()), author


def _skips_branch(branch: str) -> bool:
    """Drive the REAL measurements/* exclusion out of the pick step."""
    m = re.search(r'(case "\$HEAD_BRANCH" in\n\s*measurements/\*\).*?\n\s*esac)', PICK, re.S)
    assert m, "the measurements/* exclusion is no longer recognisable"
    script = ('HEAD_BRANCH="$1"\nsay() { :; }\n' + m.group(1)
              + '\necho CONSIDERED\n')
    p = subprocess.run(["bash", "-c", script, "bash", branch],
                       capture_output=True, text=True,
                       env={"PATH": "/usr/bin:/bin"})
    return "CONSIDERED" not in p.stdout


@pytest.mark.parametrize("branch", [
    "measurements/40140256532-1", "measurements/39867786023-2",
])
def test_a_measurement_pr_never_gets_a_qa_round(branch):
    """The publisher is in AGENT_AUTHORS now, so without this ~8 measurement
    PRs a day would each spend a ~50-minute cycle on a report that self-merges."""
    assert _skips_branch(branch), branch


@pytest.mark.parametrize("branch", [
    "fix/floor-only-when-nothing-was-pushed", "issue/523-x", "partial/475-y",
    "xmeasurements/1-1", "fix/measurements-thing",
])
def test_every_other_branch_is_still_considered(branch):
    assert not _skips_branch(branch), branch


def test_the_measurement_exclusion_runs_before_anything_else():
    """It must precede the author gate: the publisher is now an accepted author."""
    assert PICK.index('measurements/*)') < PICK.index('case ",$AGENT_AUTHORS," in')


def test_the_author_match_is_quoted_so_brackets_are_literal():
    """Unquoted, `$author` expands into the `case` PATTERN and `[bot]` becomes
    a character class — so `claude[bot]` matches only `b`, `o` or `t`, the gate
    matches nothing, and the workflow is silently inert. Measured; the same
    trap is pinned in tests/test_agent_merge_fork_guard.py."""
    assert '*",$author,"*)' in PICK, (
        "the author pattern is no longer quoted; `[bot]` will be read as a glob "
        "character class and this gate will match nothing"
    )


# --- 4. the owning issue ----------------------------------------------------

def _issue_for(branch: str) -> str:
    m = re.search(r"(sed -nE 's#\^\(issue\|partial\|fix\)[^']*')", PICK)
    assert m, "the owning-issue sed is no longer recognisable"
    p = subprocess.run(["bash", "-c", f"printf '%s' \"$1\" | {m.group(1)}",
                        "bash", branch],
                       capture_output=True, text=True,
                       env={"PATH": "/usr/bin:/bin"})
    return p.stdout.strip()


@pytest.mark.parametrize("branch,issue", [
    ("issue/523-per-area-day-ratings", "523"),
    ("partial/475-cached-token-header-measure", "475"),
    ("fix/515-claude-cannot-write-to-tmp", "515"),
])
def test_every_cycle_namespace_yields_its_issue(branch, issue):
    assert _issue_for(branch) == issue


@pytest.mark.parametrize("branch", [
    "measurements/40140256532-1", "measurements/39867786023-1",
    "main", "chore/hand-edit",
])
def test_a_branch_with_no_owning_issue_yields_nothing(branch):
    """`^[a-z]+/(\\d+)` is the obvious widening and it is wrong: it would aim a
    ~50-minute cycle at issue 40140256532, ~8 times a day."""
    assert _issue_for(branch) == ""


def _target_fragment() -> str:
    """The real derive-and-fall-back lines, lifted out of the workflow.

    Lifted rather than restated. A copy of this logic in the test would pass
    while the workflow was broken, which is the failure mode the whole file
    exists to avoid.
    """
    lines = PICK.splitlines()
    start = next(i for i, ln in enumerate(lines)
                 if ln.strip().startswith("issue=$(printf"))
    end = next(i for i, ln in enumerate(lines[start:], start)
               if ln.strip() == "fi")
    return "\n".join(lines[start:end + 1])


def _target_for(branch: str, num: str = "999", state: str = "open") -> str:
    """What the dispatch would actually aim at, by executing the workflow. `gh` answers
    with the issue's `state` (#657), or fails when it is "unreadable". Run under `-e`,
    as Actions does, so a failed read must not end the step."""
    script = ('set -euo pipefail\nHEAD_BRANCH="$1"\nnum="$2"\nSTATE="$3"\nGH_REPO=o/r\nrefix=false\n'
              'gh() { [ "$STATE" = unreadable ] && return 1; printf "%s\\n" "$STATE"; }\n'
              f'{_target_fragment()}\nprintf "%s" "$target"')
    p = subprocess.run(["bash", "-c", script, "bash", branch, num, state],
                       capture_output=True, text=True,
                       env={"PATH": "/usr/bin:/bin"})
    assert p.returncode == 0, p.stderr
    return p.stdout.strip()


@pytest.mark.parametrize("branch,issue", [
    ("issue/523-per-area-day-ratings", "523"),
    ("partial/475-cached-token-header-measure", "475"),
    ("fix/515-claude-cannot-write-to-tmp", "515"),
])
def test_a_numbered_branch_still_aims_at_its_issue(branch, issue):
    """The richer aim, and it must not regress: an issue-aimed cycle reads the
    issue and can finish work that is not built yet. The PR fallback only ever
    buys a verdict."""
    assert _target_for(branch) == f"issue={issue}"


@pytest.mark.parametrize("state", ["closed", "pull", "unreadable"])
def test_a_branch_naming_a_closed_issue_aims_at_the_pr(state):
    """#657: PR #636's branch names #610, closed at 03:09Z on 2026-11-01. Three rounds
    were aimed at #610, each refused by the carrier with the per-head marker already
    spent, so the green PR had no verdict in 14h and nothing left to try. A number that
    turns out to be a pull request, or cannot be read, is refused the same way."""
    assert _target_for("fix/610-relaxation-gate-permissions", "636", state) == "pr=636"


@pytest.mark.parametrize("branch", [
    # The four green PRs this fallback was built for, measured 2026-11-01.
    "feat/ops-watcher-detector",        # #639, no issue reference anywhere
    "fix/mutation-row-floor-total",     # #647
    "fix/qa-verdict-mode-diagnostic",   # #649
    "fix/carrier-pr-scoped-ruling",     # #650
    "chore/hand-edit",
])
def test_an_unnumbered_branch_aims_at_the_pr_instead_of_declining(branch):
    """THE DEFECT, EXECUTED.

    Until 2026-11-01 this path exited 0 on "a dispatch needs one to aim at",
    and that morning it was holding four of the five green PRs then open at
    zero dispatches apiece. `agent-merge` merges on `qa-pass`,
    `scripts/qa_verdict.sh` is its only writer, and the only thing that runs it
    is a dispatched round -- so declining here is a PR that can never merge.
    """
    assert _target_for(branch, "639") == "pr=639"


@pytest.mark.parametrize("branch", [
    "measurements/40140256532-1", "measurements/39867786023-1", "main",
])
def test_a_measurement_branch_never_becomes_an_issue_target(branch):
    """The widening `^[a-z]+/(\\d+)` would read run id 40140256532 as issue
    40140256532, ~8 times a day. The fallback makes that MORE tempting, not
    less -- so it is pinned here as well as at the sed."""
    got = _target_for(branch, "700")
    assert got == "pr=700", got
    assert not got.startswith("issue="), (
        f"{branch} produced {got}; a run id is not an issue number"
    )


def test_the_target_is_never_guessed_from_the_pr_body():
    """MEASURED 2026-11-01 on the two real PRs, which is why this is forbidden
    rather than merely not done.

      * #639 `feat/ops-watcher-detector` carries no issue reference of any
        kind -- no closing keyword, no `refs #N`, and an empty
        `closingIssuesReferences`. A body fallback does literally nothing.
      * #647's body yields `638` and `640`, and BOTH ARE PULL REQUESTS (#638
        merged, #640 closed); its only `refs` number, #389, is closed.

    `gh issue view <pr>` answers for a pull request, so a body-scraped aim
    sails through an openness check and then points a ~50-minute cycle at a
    number lifted from prose. The PR number is already in hand and is never
    ambiguous, so there is nothing to gain by guessing.
    """
    for forbidden in ("closingIssuesReferences", "closes #", "refs #",
                      "Closes #", "Refs #", "fixes #"):
        assert forbidden not in RUNS, (
            f"{forbidden!r} appears in a run block; the dispatch aim must come "
            "from the branch name or the PR number, never the body"
        )

    # The PR's own `body` must never be fetched. `.comments[].body` IS fetched
    # and must stay -- that is the loop guard's memory -- so this looks at the
    # requested FIELDS rather than at the string `body`, which is the
    # difference between the two.
    for fields in re.findall(r"--json ([A-Za-z,]+)", RUNS):
        assert "body" not in fields.split(","), (
            f"`--json {fields}` requests the PR body; the measured reason it "
            "may not be used is in this test's docstring"
        )


def test_the_carrier_receives_the_target_verbatim():
    """The carrier parses `issue=<n>` and `pr=<n>` strictly and checks a
    DIFFERENT API for each. This step must therefore hand the ruling over
    unaltered and make no claim about which form it is."""
    run = _step("Carry out the dispatch")["run"]
    assert 'printf \'%s\\n\' "$TARGET"' in run, (
        "the ruling is no longer written verbatim; re-prefixing it with "
        "`issue=` is exactly the mutation that makes a PR number be looked up "
        "as an issue"
    )
    assert "issue=%s" not in run, "the carrier file must not hard-code `issue=`"


def test_the_target_crossing_a_step_boundary_is_kind_equals_digits():
    """Only `issue=<n>` / `pr=<n>` goes through GITHUB_OUTPUT, never prose. A
    free-text output is a sink, and the branch name reaches this step from a
    head this repo did not necessarily write."""
    assert 'echo "target=$target"' in PICK
    assert 'echo "aim=' not in PICK, (
        "the human-readable aim must be re-derived in the step that prints it, "
        "not passed as free text through GITHUB_OUTPUT"
    )
    comment = _step("Record the dispatch on the PR")["run"]
    assert 'case "$TARGET" in' in comment, (
        "the comment no longer derives its own wording from the target"
    )


def test_the_sed_uses_a_portable_dialect():
    """BSD sed (macOS) treats `\\|` as a literal, so a GNU-style alternation
    matches NOTHING, and `|` cannot be the `s` delimiter when the regex uses
    alternation. Both were hit writing this."""
    assert "sed -nE 's#" in PICK, "use -E with `#` as the delimiter"
    assert r"\|" not in PICK, r"`\|` is a GNU extension; BSD sed matches nothing"


# --- 5. the loop guard, which is the reason this is safe to run on every green

def test_the_dispatch_is_remembered_against_the_head_commit():
    """Without this the workflow dispatches at its own output, forever.

    A cycle that runs a round, pushes a fix and ends with no verdict leaves
    precisely the state this workflow fires on. The guard must be keyed on the
    HEAD, not on the PR: a new commit is new information and earns another
    round; the same commit never does.
    """
    assert "qa-on-green: dispatched at $head" in PICK, (
        "the loop guard no longer searches for a per-head dispatch marker"
    )
    comment = _step("Record the dispatch on the PR")["run"]
    assert "qa-on-green: dispatched at $PR_HEAD" in comment, (
        "the comment no longer writes the marker the guard reads — the guard "
        "would never match and every green would dispatch again"
    )


def test_the_marker_is_written_before_the_dispatch_and_not_after():
    """The comment is the guard's only memory. A dispatch that happened with no
    comment is invisible to the next run, which dispatches again."""
    names = [s.get("name") for s in STEPS]
    assert names.index("Record the dispatch on the PR") < \
           names.index("Carry out the dispatch")


def test_the_guard_and_the_dispatch_share_one_condition():
    """If the comment could be skipped while the dispatch ran, the guard is
    bypassed for that head."""
    for name in ("Record the dispatch on the PR", "Carry out the dispatch"):
        assert _step(name)["if"] == "steps.pick.outputs.go == 'true'", name


# --- 6. what it declines ----------------------------------------------------

@pytest.mark.parametrize("label,why", [
    ("qa-pass", "agent-merge owns it from there"),
    # Still routed, but no longer simply declined: since 2026-11-02 a qa-fail
    # PR whose FIX has landed gets its round (section 7 below).
    ("qa-fail", "a round only once a fix has landed"),
    ("needs-human-review", "someone has been told"),
])
def test_it_declines_a_pr_that_is_already_routed(label, why):
    assert f'*",{label},"*)' in PICK, f"{label} is no longer declined ({why})"


def test_a_workflow_touching_diff_IS_JUDGED_and_no_longer_declined():
    """THE #610 CHANGE, and the old test asserted the opposite of it.

    Until 2026-11-01 this step exited on such a diff -- "the App token cannot
    push that branch. A human has to." That reasoning conflated *cannot fix*
    with *cannot judge*, and the consequence was not "a human handles it": it
    was that nothing ever wrote `qa-pass`, which `agent-merge` will not merge
    without. PR #631 sat green, unlabelled and unmergeable for a day on that
    line.

    The test that stood here passed on `'.github/workflows/' in PICK`, which
    is still true after the behaviour inverted -- a substring assertion so
    loose it could not tell decline from dispatch. That is #634's BUG-2 class,
    and this replacement asserts the branch's effect instead of its vocabulary.
    """
    assert "judge_only=true" in _code(PICK), "the judge-only flag is gone"
    # `_code`, not PICK: the new comment block QUOTES the deleted lines so the
    # next reader can see what changed, and a raw scan would match that
    # rationale. The file's own `_code` exists for exactly this -- "a guard
    # that fires on its own rationale is noise".
    assert "A human has to" not in _code(PICK), (
        "the old decline is back; a workflow PR gets no verdict and so cannot merge")
    assert "A human has to" in PICK, (
        "the comment no longer records what this step used to do, so the next "
        "reader cannot tell this was a deliberate inversion")


def test_judge_only_defaults_to_false_before_anything_tests_the_diff():
    """Fail toward the NORMAL cycle, not toward judge-only.

    An unset flag that defaulted to judge-only would silently stop every cycle
    from pushing -- a repo-wide outage that looks like success.
    """
    code = _code(PICK)
    assert "judge_only=false" in code
    assert code.index("judge_only=false") < code.index("judge_only=true")


def test_the_judge_only_flag_is_an_output_of_the_pick_step():
    assert 'echo "judge_only=$judge_only"' in PICK


def test_the_dispatch_comment_receives_the_flag_as_an_env_var():
    """A value interpolated into `run:` instead of passed through `env:` is the
    injection shape this workflow's own tests already police elsewhere."""
    env = _step("Record the dispatch on the PR").get("env") or {}
    assert env.get("JUDGE_ONLY") == "${{ steps.pick.outputs.judge_only }}"


def test_the_RULE_lives_in_agent_cycle_md_and_the_comment_only_reminds():
    """A rule an agent must obey cannot be sourced from the artefact under review.

    The PR comment is data the cycle reads. If the comment were the only place
    the no-push rule existed, anyone who could comment on the PR could lift it.
    """
    cycle = (WF.parent.parent.parent / ".claude" / "commands" / "agent-cycle.md")
    text = cycle.read_text(encoding="utf-8")
    assert "JUDGE-ONLY" in text, "agent-cycle.md does not carry the rule"
    assert "you cannot push to this branch" in text
    assert "agent-cycle.md" in PICK, "the comment does not point at the authority"


def test_the_workflow_path_predicate_actually_matches_a_workflow_file():
    """Runs the step's own jq expression through real jq.

    A substring assertion cannot tell whether the predicate works; this repo
    has already shipped a `startswith` against the wrong field. Both arms are
    checked, because a predicate that matched everything would pass the
    positive case alone.
    """
    m = re.search(r"jq -e '([^']+)'", PICK)
    assert m, "the files predicate is no longer a single-quoted jq expression"
    expr = m.group(1)

    def _matches(paths):
        payload = json.dumps([{"files": [{"path": q} for q in paths]}])
        r = subprocess.run(["jq", "-e", expr], input=payload,
                           capture_output=True, text=True)
        return r.returncode == 0

    assert _matches([".github/workflows/agent-work.yml"])
    assert _matches(["src/astro_ai/chart.py", ".github/workflows/agent-merge.yml"])
    assert not _matches(["src/astro_ai/chart.py", "tests/test_x.py"])
    assert not _matches(["docs/.github/workflows/not-really.yml"]), (
        "the predicate matched a path that merely CONTAINS the prefix")


def test_it_refuses_to_act_on_a_stale_green():
    """The gates that passed may not be the gates on the current head: a push
    during the run moves it. Acting on a stale green aims a round at code the
    gates never saw."""
    assert '[ "$head" != "$HEAD_SHA" ]' in PICK


def test_a_red_gate_is_not_a_reason_to_do_anything():
    assert '[ "$GATES_CONCLUSION" != "success" ]' in PICK


# --- 7. it reuses the carrier rather than copying it ------------------------

def test_the_dispatch_goes_through_the_shared_carrier():
    """This repo's most reliable defect is a copied file diverging --
    `id-token: write` was missing from four loops each copied from a fifth. The
    carrier re-checks that the issue is open and QUEUES the ruling (since #1185,
    always); agent-queue's drain starts it and verifies the run survived 90s,
    because `gh workflow run` exits 0 on a run that dies in 1.5s (#421, hidden
    three days)."""
    run = _step("Carry out the dispatch")["run"]
    assert "scripts/dispatch_cycle.sh" in run
    assert "gh workflow run" not in RUNS, (
        "dispatching directly skips the carrier's concurrency and liveness "
        "checks — use scripts/dispatch_cycle.sh"
    )


def test_every_value_reaches_the_shell_as_an_env_var():
    """A `workflow_run` workflow runs with the base repo's permissions against
    a head it did not write, so a `${{ }}` in a `run:` block is an injection
    sink. verify_workflows.py enforces this; this test states why."""
    for step in STEPS:
        assert "${{" not in (step.get("run") or ""), step.get("name")


# --- 7. a qa-fail PR whose fix has landed gets its round (2026-11-02) -------

SHA_FAIL = "a" * 40
SHA_HEAD = "b" * 40


def _refix_block() -> str:
    m = re.search(r"(refix=false\ncase \",\$labels,\" in.*?refix=true ;;\nesac)", PICK, re.S)
    assert m, "the re-fix block is no longer recognisable"
    return m.group(1)


def _refix(tmp_path, *, labels="qa-fail,qa:in-cycle", verdict=f"QA: FAIL — verified at `{SHA_FAIL}`",
           author="claude[bot]", head=SHA_HEAD, commits=((1,), ), compare_ok=True):
    """Drive the REAL block with a fake `gh` that serves canned API JSON and
    applies the block's OWN `--jq` filter with real jq -- so a mutant that
    loosens a filter is caught, not just one that deletes a line."""
    import json as _j
    b = tmp_path / "bin"
    b.mkdir(exist_ok=True)
    comments = [{"user": {"login": "claude[bot]"}, "body": "qa-on-green: dispatched at x"},
                {"user": {"login": author}, "body": verdict + "\nfindings"}]
    compare = {"commits": [{"parents": list(p)} for p in commits]}
    (tmp_path / "comments.json").write_text(_j.dumps(comments))
    (tmp_path / "compare.json").write_text(_j.dumps(compare))
    bad = "" if compare_ok else "exit 1"
    (b / "gh").write_text(f"""#!/usr/bin/env bash
filter=""; prev=""
for a in "$@"; do [ "$prev" = "--jq" ] && filter="$a"; prev="$a"; done
case "$*" in
  *"/comments"*) jq -r "$filter" {tmp_path}/comments.json ;;
  *"/compare/"*) {bad}
                 jq -r "$filter" {tmp_path}/compare.json ;;
  *) exit 9 ;;
esac
""")
    (b / "gh").chmod(0o755)
    script = ('set -uo pipefail\nlabels="$1"; num=675; head="$2"; GH_REPO=o/r\n'
              'say() { echo "SAY: $1"; }\n' + _refix_block() + '\necho "REFIX=$refix"\n')
    p = subprocess.run(["bash", "-c", script, "bash", labels, head], capture_output=True, text=True,
                       env={"PATH": f"{b}:/usr/bin:/bin"}, timeout=60)
    return p.stdout


def test_a_qa_fail_PR_with_a_fix_commit_since_the_verdict_gets_its_round(tmp_path):
    """#649, #636 and #675 each sat hours with the fix pushed and no round."""
    assert "REFIX=true" in _refix(tmp_path)


def test_the_SAME_head_the_fail_was_bound_to_gets_nothing(tmp_path):
    out = _refix(tmp_path, head=SHA_FAIL)
    assert "REFIX=" not in out and "needs a FIX first" in out


def test_only_MERGES_since_the_verdict_are_not_a_fix(tmp_path):
    out = _refix(tmp_path, commits=((1, 2), (3, 4)))
    assert "REFIX=" not in out and "a merge is not a fix" in out


def test_an_unreadable_verdict_leaves_the_PR_alone(tmp_path):
    out = _refix(tmp_path, verdict="QA: FAIL — verified at somewhere")
    assert "REFIX=" not in out and "could not be read" in out


def test_a_failed_compare_counts_as_no_fix(tmp_path):
    assert "REFIX=" not in _refix(tmp_path, compare_ok=False)


def test_one_real_commit_among_merges_IS_a_fix(tmp_path):
    assert "REFIX=true" in _refix(tmp_path, commits=((1, 2), (5,)))


def test_a_PR_without_qa_fail_is_untouched_by_the_block(tmp_path):
    assert "REFIX=false" in _refix(tmp_path, labels="qa:in-cycle")


def test_the_verdict_is_read_only_from_claude_bot(tmp_path):
    """An outsider pasting "QA: FAIL — verified at <sha>" must not aim a round."""
    out = _refix(tmp_path, author="drive-by")
    assert "REFIX=" not in out and "could not be read" in out


def test_a_refix_round_is_aimed_at_the_PR_whatever_the_branch_is_called():
    """An `issue/` branch would otherwise aim a full cycle that may rebuild."""
    code = _code(PICK)
    assert 'if [ -n "$issue" ] && [ "$refix" != true ]; then' in code, \
        "a re-fixed PR on an issue/ branch would be aimed at a full cycle"


def test_the_dispatch_comment_does_not_claim_a_refixed_branch_names_no_issue():
    """QA round 1 on #691: a re-fixed `issue/` PR was told "its branch names no
    owning issue", which is false on that path."""
    rec = _step("Record the dispatch on the PR")
    assert rec["env"]["REFIX"] == "${{ steps.pick.outputs.refix }}"
    assert 'if [ "$REFIX" = true ]; then' in rec["run"]
    assert "echo \"refix=$refix\"" in PICK



# --- 8. a qa-pass for an EARLIER commit is not a verdict (2026-11-05) --------

def _stale_block() -> str:
    m = re.search(r"(stale_pass=false\ncase \",\$labels,\" in.*?stale_pass=true ;;\nesac)", PICK, re.S)
    assert m, "the stale-pass block is no longer recognisable"
    return m.group(1)


def _stale(tmp_path, *, labels="qa-pass,qa:in-cycle", verdict=f"QA: PASS — verified at `{SHA_HEAD}`",
           author="shubhagya-publisher[bot]", head=SHA_HEAD):
    """Drive the REAL block; the fake `gh` applies the block's own --jq with real jq."""
    import json as _j
    b = tmp_path / "bin"
    b.mkdir(exist_ok=True)
    comments = [{"id": 1, "user": {"login": "claude[bot]"}, "body": "qa-on-green: dispatched at x"},
                {"id": 2, "user": {"login": author}, "body": verdict + "\nfindings"}]
    (tmp_path / "comments.json").write_text(_j.dumps(comments))
    (b / "gh").write_text(f"""#!/usr/bin/env bash
filter=""; prev=""
for a in "$@"; do [ "$prev" = "--jq" ] && filter="$a"; prev="$a"; done
case "$*" in
  *"/comments"*) jq -r "$filter" {tmp_path}/comments.json ;;
  *) exit 9 ;;
esac
""")
    (b / "gh").chmod(0o755)
    script = ('set -uo pipefail\nlabels="$1"; num=706; head="$2"; GH_REPO=mahAnuj/astro-ai\n'
              'say() { echo "SAY: $1"; }\n' + _stale_block() + '\necho "STALE=$stale_pass"\n')
    p = subprocess.run(["bash", "-c", script, "bash", labels, head], capture_output=True, text=True,
                       env={"PATH": f"{b}:/usr/bin:/bin"}, timeout=60)
    return p.stdout


def test_a_qa_pass_bound_to_THIS_head_still_belongs_to_agent_merge(tmp_path):
    out = _stale(tmp_path)
    assert "STALE=" not in out and "agent-merge` owns it" in out


def test_a_qa_pass_from_an_EARLIER_commit_earns_a_round(tmp_path):
    """#706: `main` merged into a passed PR. agent-merge now refuses the stale
    label, so this step must not read it as "agent-merge owns it"."""
    assert "STALE=true" in _stale(tmp_path, verdict=f"QA: PASS — verified at `{SHA_FAIL}`")


def test_an_outsiders_PASS_comment_does_not_bind(tmp_path):
    assert "STALE=true" in _stale(tmp_path, author="drive-by")


def test_a_writer_cycles_own_claude_bot_PASS_earns_the_independent_round(tmp_path):
    """2026-12-23: agent-merge takes a PASS only from the publisher App (the
    relayed independent round) or the owner. A claude[bot] PASS reads as stale
    here, so qa-on-green dispatches the round whose PASS gets relayed."""
    assert "STALE=true" in _stale(tmp_path, author="claude[bot]")


def test_the_owners_PASS_comment_binds(tmp_path):
    """A top-level session records its verdict as the owner."""
    out = _stale(tmp_path, author="mahAnuj")
    assert "STALE=" not in out


def test_a_FAIL_naming_the_head_is_not_a_pass(tmp_path):
    assert "STALE=true" in _stale(tmp_path, verdict=f"QA: FAIL — verified at `{SHA_HEAD}`")


def test_no_qa_pass_label_leaves_the_block_inert(tmp_path):
    assert "STALE=false" in _stale(tmp_path, labels="qa:in-cycle")


def test_a_stale_pass_is_aimed_at_the_PR_as_a_judge_round():
    code = _code(PICK)
    assert 'if [ "$stale_pass" = true ]; then\n  target="pr=${num}"' in code



# --- 9. a HELD PR whose FAIL has a fix still gets its round (2026-11-07) ------

def _hold_block() -> str:
    m = re.search(r'(case ",\$labels," in\n\s*\*",needs-human-review,"\*\)\n.*?\nesac)', PICK, re.S)
    assert m, "the needs-human-review block is no longer recognisable"
    return m.group(1)


def _held(tmp_path, labels, **kw):
    """The real re-fix block, then the real hold block, against the fake gh."""
    global _refix_block
    real = _refix_block
    try:
        _refix_block = lambda: real() + "\n" + _hold_block()
        return _refix(tmp_path, labels=labels, **kw)
    finally:
        _refix_block = real


def test_a_held_PR_with_a_fix_since_its_fail_gets_a_round(tmp_path):
    """#747: fix pushed, gates green at 18:18Z, and the step said "someone has been told"."""
    out = _held(tmp_path, "needs-human-review,qa-fail,qa:independent")
    assert "REFIX=true" in out and "chief still decides the hold" in out


def test_a_held_PR_with_no_fix_is_still_left_alone(tmp_path):
    out = _held(tmp_path, "needs-human-review,qa:in-cycle")
    assert "someone has been told" in out and "REFIX=" not in out


def test_the_hold_is_checked_after_the_refix_is_known():
    assert PICK.index("refix=true ;;") < PICK.index('*",needs-human-review,"*)')


def _group_for(name: str, conclusion: str) -> str:
    """Evaluate the workflow's own group expression for one event (its && / || chain)."""
    import re as _re
    expr = DOC["concurrency"]["group"]
    body = expr.split("}}-${{", 1)[1].rsplit("}}", 1)[0]
    py = (body.replace("github.event.workflow_run.name", repr(name))
              .replace("github.event.workflow_run.conclusion", repr(conclusion))
              .replace("&&", " and ").replace("||", " or "))
    assert _re.fullmatch(r"[\s()'A-Za-z =!_-]+", py), py
    return eval(py)  # noqa: S307 -- literals from this repo's own YAML, checked above


def test_the_group_puts_each_event_on_its_path():
    """#1517: verify-build cancelled a pending green PR-gates run; #1290: two reds raced."""
    assert _group_for("PR gates", "success") == "green"
    assert _group_for("verify-build", "success") == "idle"
    assert _group_for("PR gates", "failure") == "red"
    assert _group_for("verify-build", "failure") == "red"
    assert _group_for("PR gates", "cancelled") == "red"


# --- 10. one independent round per head, on its own marker (2026-12-23) -------

def _guard_block() -> str:
    m = re.search(r'(marker="qa-on-green: dispatched at \$head"\n.*?\n\s*exit 0\n\s*fi)', PICK, re.S)
    assert m, "the loop guard is no longer recognisable"
    return m.group(1)


def _guard(tmp_path, *, stale, bodies):
    b = tmp_path / "bin"
    b.mkdir(exist_ok=True)
    (tmp_path / "bodies.txt").write_text("\n".join(bodies) + "\n")
    (b / "gh").write_text(f"#!/usr/bin/env bash\ncat {tmp_path}/bodies.txt\n")
    (b / "gh").chmod(0o755)
    script = ('set -uo pipefail\nnum=2113; head="$1"; stale_pass="$2"; GH_REPO=o/r\n'
              'say() { echo "SAY: $1"; }\n' + _guard_block() + '\necho "PASSED-GUARD"\n')
    p = subprocess.run(["bash", "-c", script, "bash", SHA_HEAD, stale], capture_output=True, text=True,
                       env={"PATH": f"{b}:/usr/bin:/bin"}, timeout=60)
    return p.stdout


def test_an_issue_aimed_cycle_at_this_head_still_leaves_room_for_the_independent_round(tmp_path):
    """QA FAIL on #2113: an `issue/` branch's first dispatch is a writer cycle,
    whose `claude[bot]` PASS is never relayed. Under one marker per head the PR
    then sat at `qa-pass` forever. A stale pass gets one `pr=` round."""
    out = _guard(tmp_path, stale="true", bodies=[f"qa-on-green: dispatched at {SHA_HEAD}"])
    assert "PASSED-GUARD" in out


def test_the_independent_round_is_dispatched_once_per_head(tmp_path):
    out = _guard(tmp_path, stale="true", bodies=[f"qa-on-green: dispatched at {SHA_HEAD}",
                                                f"qa-on-green: independent round at {SHA_HEAD}"])
    assert "PASSED-GUARD" not in out and "already had a cycle dispatched" in out


def test_without_a_stale_pass_the_first_marker_still_guards(tmp_path):
    out = _guard(tmp_path, stale="false", bodies=[f"qa-on-green: dispatched at {SHA_HEAD}"])
    assert "PASSED-GUARD" not in out


def test_the_comment_writes_the_marker_the_guard_reads_for_a_stale_round():
    rec = _step("Record the dispatch on the PR")
    assert rec["env"]["STALE"] == "${{ steps.pick.outputs.stale }}"
    assert '[ "$STALE" = true ] && first="qa-on-green: independent round at $PR_HEAD"' in rec["run"]
    assert '"$first\n' in rec["run"]
    assert 'echo "stale=$stale_pass"' in PICK
