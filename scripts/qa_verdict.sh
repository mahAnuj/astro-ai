#!/usr/bin/env bash
# Record a QA verdict as labels, on the PR and on its issue, in ONE transition.
#
# WHY THIS IS A SCRIPT AND NOT THREE `gh` LINES IN A PROMPT
#
# `agent-merge` merges on labels, so the labels ARE the gate. agent-cycle.md
# Step 3.5 used to spell the writes out as loose `gh` calls, and that shape has
# two failure modes a gate cannot afford:
#
#   1. A PARTIAL TRANSITION. The PR gets the label and the issue does not, or
#      the add lands and the remove does not. Every `gh` line is a separate API
#      call that can fail on its own, and a cycle that runs out of turns
#      between two of them leaves the gate in a state no rule describes.
#   2. A STALE FAILURE THAT NOTHING COULD CLEAR. `qa-fail` wins in
#      `agent-merge` over everything, deliberately -- a PR QA failed must not
#      merge because something later added `qa-pass` beside it. But nothing
#      removed `qa-fail` when a later round actually passed, so the first
#      failed round was terminal and the loop could only ever hand the PR to a
#      human. #530 sat in exactly that state: `qa-fail` + draft, fix still to
#      come.
#
# Both are the same bug -- the verdict was written as independent facts rather
# than as a state change. So: ONE entry point, the only thing that writes these
# labels, moving PR and issue from whatever they hold to what the verdict means.
#
#   PASS  ->  +qa-pass  -qa-fail   (and `gh pr ready`)
#   FAIL  ->  +qa-fail  -qa-pass    (and the draft STAYS a draft)
#
# A PASS when the PR ALREADY holds `qa-pass` (a new head re-passed) removes and
# re-adds it on the PR (#1575). A label that is already present makes no
# `labeled` edge, so the comment alone started nothing and `agent-merge` waited
# for its throttled sweep (7-9h, measured on PR #1357). The re-add is the edge.
#
# That is the END STATE, not the write order. THE COMMENT IS WRITTEN FIRST, then
# the PR is readied (PASS only), then the labels last (#1285): the label is what
# starts `agent-merge`, so the comment it binds to must already exist.
#
# plus exactly one provenance label, `qa:independent` or `qa:in-cycle`, the
# other removed. Provenance is NOT a verdict and a pass must not clear it:
# qa.md calls it "a trust gradient, not bookkeeping" -- `qa:independent` means
# the reviewer had no hand in the work, `qa:in-cycle` means it reviewed its own
# cycle's. Each round restates it for itself, because the round that cleared a
# failure may be weaker or stronger than the one that set it.
#
# `qa-fail` keeps winning in `agent-merge`, and that is now a check against a
# stale failure rather than a fixed one, because a pass cannot leave `qa-fail`
# behind.
#
# WHY A PASS IS BOUND TO A SHA
#
# A label records that QA passed; it does not record WHAT QA passed. Push to the
# branch and the label survives, now asserting a verdict about code nobody ran
# -- and `agent-merge` re-checks the GATES on the new head but reads the label
# as-is. So `--sha` is compared against the PR's current head and a pass is
# refused if the branch moved underneath it. Pass the SHA QA actually examined,
# not `HEAD` read at the end.
#
# `--sha` may be abbreviated (7-40 hex characters), but the comment always names
# the FULL head when the --sha is a prefix of it: `agent-merge` matches the full
# sha, so an abbreviation written verbatim would never bind (#1285). A FAIL
# naming a commit that is not the head's prefix is written as given.
# --sha is case-insensitive and lowercased before the prefix test, so the comment
# always names lowercase hex, the only form detect_stalls.py's reader accepts (#1427).
#
# Usage:
#   qa_verdict.sh --pr <n> --verdict PASS|FAIL [--issue <n>] [--sha <sha>]
#                 [--provenance independent|in-cycle] [--note "<one line>"]
#                 [--dry-run]
#
# --provenance defaults to `in-cycle`, the WEAKER claim, because qa.md says so:
# "If you cannot tell which you are, you are qa:in-cycle." A default that
# overstated independence would be the same error as claiming an unsupported
# PASS.
#
# --issue is derived from the branch name (`issue/<n>-*`, `partial/<n>-*`,
# `fix/<n>-*`) when omitted. That is a convenience only: the branch name decides
# nothing here, and `--issue` always wins. `--issue none` records the verdict on
# the PR alone, for a PR with no owning issue.
#
# EXIT CODES, so a workflow step or a cycle can route on them:
#   0  the verdict is recorded (or already was -- this is idempotent)
#   2  bad usage
#   3  refused: --sha does not match the PR's current head (a pass would be
#      asserting a verdict about code QA never saw)
#   4  an API call failed and the transition is INCOMPLETE -- read the output,
#      because this is the partial state the script exists to prevent
#
# A `qa_verdict: mode=` line on STDOUT says whether this run looks like the
# loop or like a top-level session, and names the variables it read. It is
# printed as soon as the mode is known -- BEFORE the exits for a bad argument,
# an unreadable PR or a stale `--sha` -- so every run leaves the reading,
# including one that then fails. The summary line at the end repeats the mode
# beside the provenance, where a reader of the outcome wants it.
set -euo pipefail

# WHICH CONTEXT IS RECORDING THIS VERDICT, and why the script needs to know.
#
# `--provenance` defaults to the WEAKER claim, `in-cycle`, because qa.md says
# "If you cannot tell which you are, you are qa:in-cycle". That default is right
# for the loop and wrong for a top-level session: a session that simply omits
# the flag records `qa:in-cycle` on work it may well have written itself, and
# nothing anywhere notices. The owner ruled on 2026-11-01 that a top-level
# session may record a verdict ONLY with `--provenance independent`.
#
# THIS COMMIT ADDS THE DIAGNOSTIC AND NOT THE REFUSAL, deliberately. Whether
# these variables reach a script run by the agent inside `claude-code-action`
# is not established: no agent-invoked script in this repo reads a `GITHUB_*`
# variable, and `agent-work.yml` hands the action only two env vars of its own
# while this script already falls back to `gh repo view` rather than trusting
# `$GITHUB_REPOSITORY`. If the assumption is wrong, a refusal here would reject
# every in-cycle PASS the loop makes and stop it merging -- the one part of this
# system that currently works unattended. So the mode is PRINTED first, read
# from a real `agent-work` log, and only then enforced.
#
# TWO VARIABLES, BOTH REQUIRED. GitHub sets both in the environment of every
# step. Requiring the pair means a stray `export GITHUB_ACTIONS=true` in a shell
# profile is not on its own enough to claim to be the loop.
#
# `$CI` IS DELIBERATELY NOT CONSULTED. It is the one of the three that is not
# GitHub's: every local tool that fancies it sets it, and so do pre-commit and
# `act`. Reading it would widen "I am the loop" to any machine with a
# conventional environment variable.
#
# This is not, and cannot be, a security boundary: a caller holding Bash can
# write `GITHUB_ACTIONS=true GITHUB_RUN_ID=1 scripts/qa_verdict.sh ...` in one
# line. What it can do is make the weaker claim impossible to make BY ACCIDENT
# or BY DEFAULT. The real boundary is unchanged and lives elsewhere: this script
# is the only writer of these labels, and the permission system decides who may
# run it.
IN_LOOP=0
if [ "${GITHUB_ACTIONS:-}" = "true" ] && [ -n "${GITHUB_RUN_ID:-}" ]; then
  IN_LOOP=1
fi
MODE=top-level
[ "$IN_LOOP" = 1 ] && MODE=loop

# EMITTED HERE, BEFORE THE FIRST EXIT, and that placement is the whole point.
#
# Found by the QA round on PR #649 (2026-11-01): this line used to live beside
# the summary at the end, after the exits for a bad argument (2), an unreadable
# PR (1) and a stale `--sha` (3). So a run that died early left NO mode reading
# at all -- and the reason this diagnostic exists is to settle, from one real
# `agent-work` log, whether GITHUB_ACTIONS and GITHUB_RUN_ID reach a script run
# inside `claude-code-action`. A loop run that exits 2 on a typo is exactly the
# run whose mode we would still want to know.
#
# On stdout, where the rest of this script's reporting goes and where the
# tests read it; an Actions log merges both streams anyway, so stderr would buy
# nothing and split the output of one run across two places. `--dry-run`
# reaches it too, because it is printed before anything is read.
#
# The variables are NAMED, not just their conclusion: a line saying only
# `mode=top-level` inside a runner leaves the reader guessing which was missing.
# `GITHUB_RUN_ID` is reported set/unset rather than echoed -- a run id is not a
# secret, but the shape is what the rule reads and the value would be noise.
echo "qa_verdict: mode=$MODE" \
     "(GITHUB_ACTIONS=${GITHUB_ACTIONS:-unset}" \
     "GITHUB_RUN_ID=$([ -n "${GITHUB_RUN_ID:-}" ] && echo set || echo unset)" \
     "CI=${CI:-unset})"

PR=""; ISSUE=""; VERDICT=""; SHA=""; NOTE=""; PROV="in-cycle"; DRY=0
while [ $# -gt 0 ]; do
  case "$1" in
    --pr)      PR="${2:-}"; shift 2 ;;
    --issue)   ISSUE="${2:-}"; shift 2 ;;
    --verdict) VERDICT="${2:-}"; shift 2 ;;
    --sha)     SHA="${2:-}"; shift 2 ;;
    --note)    NOTE="${2:-}"; shift 2 ;;
    --provenance) PROV="${2:-}"; shift 2 ;;
    --dry-run) DRY=1; shift ;;
    *) echo "qa_verdict.sh: unknown argument '$1'" >&2; exit 2 ;;
  esac
done

: "${GH_REPO:=}"
if [ -z "$GH_REPO" ]; then
  GH_REPO=$(gh repo view --json nameWithOwner --jq .nameWithOwner 2>/dev/null || true)
fi
[ -n "$GH_REPO" ] || { echo "qa_verdict.sh: set GH_REPO (owner/name)" >&2; exit 2; }

case "$VERDICT" in
  PASS|FAIL) ;;
  *) echo "qa_verdict.sh: --verdict must be PASS or FAIL, got '${VERDICT:-}'" >&2; exit 2 ;;
esac
case "$PR" in
  ''|*[!0-9]*) echo "qa_verdict.sh: --pr must be a number, got '${PR:-}'" >&2; exit 2 ;;
esac
case "$PROV" in
  independent|in-cycle) ;;
  *) echo "qa_verdict.sh: --provenance must be independent or in-cycle, got '$PROV'" >&2; exit 2 ;;
esac

# --sha is a commit id QA examined: 7-40 hex characters (7 is the shortest form
# detect_stalls.py's verdict-line reader accepts). Anything shorter is a prefix of
# nearly every head, so the prefix test below would pass and the comment would
# then name a sha that binds nothing. The value also goes into a comment body.
# Uppercase is accepted and lowercased AFTER the check: the case pattern below
# still sees the raw value, so a newline injected into --sha is still rejected.
case "$SHA" in
  '') ;;
  *[!0-9a-fA-F]*) echo "qa_verdict.sh: --sha must be 7-40 hex characters, got '$SHA'" >&2; exit 2 ;;
  *) if [ "${#SHA}" -lt 7 ] || [ "${#SHA}" -gt 40 ]; then
       echo "qa_verdict.sh: --sha must be 7-40 hex characters, got '$SHA'" >&2; exit 2
     fi ;;
esac
# The prefix test against the (lowercase) head is case-sensitive; an uppercase sha
# would miss it and a FAIL would be written uppercase, unreadable by detect_stalls.
[ -z "$SHA" ] || SHA=$(printf '%s' "$SHA" | tr A-F a-f)

BRANCH=$(gh pr view "$PR" --repo "$GH_REPO" --json headRefName --jq .headRefName)
HEAD=$(gh pr view "$PR" --repo "$GH_REPO" --json headRefOid --jq .headRefOid)

# THE SHA THE VERDICT COMMENT NAMES. `agent-merge` binds a PASS to the comment by
# matching the FULL head sha, so an abbreviated `--sha` written verbatim (#1285)
# left a passed PR that never merged. Expand it to the head when it is a prefix of
# the head, and an omitted --sha is the head. One prefix test serves both this and
# the PASS refusal below.
#
# A FAIL whose --sha is NOT a prefix of the head (QA examined an older commit and
# the branch has since moved) keeps the sha it was given: that is what was
# examined, and resolving it to the head would assert QA saw code it did not.
FULL=${SHA:-$HEAD}
if [ -n "$SHA" ]; then
  case "$HEAD" in "$SHA"*) FULL=$HEAD ;; esac
fi

# A PASS about a head that no longer exists is the stale-label bug. Refuse it.
# A FAIL is not checked: "this branch had defects" stays true after a push, and
# a cycle that pushes a fix then re-runs QA passes a fresh --sha anyway.
if [ -n "$SHA" ] && [ "$VERDICT" = PASS ] && [ "$FULL" != "$HEAD" ]; then
  echo "qa_verdict.sh: REFUSED — QA examined $SHA but PR #$PR is now at $HEAD." >&2
  echo "  The branch moved after QA ran, so a qa-pass here would assert a" >&2
  echo "  verdict about code nobody verified. Re-run QA on $HEAD." >&2
  exit 3
fi

# The owning issue. The branch name is a HINT and nothing more -- --issue wins,
# and `none` means the PR carries the verdict by itself.
if [ -z "$ISSUE" ]; then
  # Only the three namespaces that carry an issue number by construction
  # (agent-cycle.md Step 4). A bare `[a-z]*` would read
  # `measurements/40140256532-1` as issue 40140256532 and label a stranger.
  # `sed -E`, NOT a BRE with `\|`: alternation and `+` in a basic regex are GNU
  # extensions that match NOTHING on BSD sed, which is what runs on the
  # maintainer's macOS. detect_stalls.py carries the same warning, measured.
  # Caught here by this script returning `issue=none` on a `partial/` branch.
  # `#` as the delimiter, not `|`: `|` is both the s-command delimiter and the
  # alternation operator, and BSD sed reads the first alternation `|` as the
  # closing delimiter -- "RE error: parentheses not balanced".
  ISSUE=$(printf '%s' "$BRANCH" | sed -nE 's#^(issue|partial|fix)/([0-9]+).*#\2#p')
  [ -n "$ISSUE" ] || ISSUE=none
fi

if [ "$VERDICT" = PASS ]; then
  ADD="qa-pass"; DROP="qa-fail"
else
  ADD="qa-fail"; DROP="qa-pass"
fi
# This round's provenance replaces the previous round's, whichever way it goes.
if [ "$PROV" = independent ]; then
  ADD="$ADD qa:independent"; DROP="$DROP qa:in-cycle"
else
  ADD="$ADD qa:in-cycle";    DROP="$DROP qa:independent"
fi

# Only touch what is actually there. `--remove-label` on an absent label is an
# API 404 and, under `set -e`, would abort the transition half-done -- turning
# the idempotent re-run this script promises into failure mode 1 above.
plan_flags() {
  local have="$1" flags="" l
  for l in $ADD; do
    case ",$have," in *",$l,"*) ;; *) flags="$flags --add-label $l" ;; esac
  done
  for l in $DROP; do
    case ",$have," in *",$l,"*) flags="$flags --remove-label $l" ;; esac
  done
  printf '%s' "$flags"
}

pr_have=$(gh pr view "$PR" --repo "$GH_REPO" --json labels --jq '[.labels[].name]|join(",")')
pr_flags=$(plan_flags "$pr_have")

# A PASS at a NEW head when `qa-pass` is already on the PR (#1575): plan_flags adds
# only what is absent, so the label write is empty and no `pull_request_target:
# labeled` edge fires -- agent-merge then waits for its throttled sweep (7-9h on
# PR #1357). Remove it here and re-add it in a second call below, which IS an edge.
# agent-merge listens to `labeled` only (no `unlabeled`), its concurrency group does
# not cancel in progress, and a window with qa-pass absent fails closed, so the
# bounce can start a merge only through the re-add. PR side only: the issue's label
# starts nothing. A FAIL never bounces -- it removes qa-pass for good.
REAPPLY=0
if [ "$VERDICT" = PASS ]; then
  case ",$pr_have," in
    *",qa-pass,"*) pr_flags="$pr_flags --remove-label qa-pass"; REAPPLY=1 ;;
  esac
fi

issue_flags=""
if [ "$ISSUE" != none ]; then
  issue_have=$(gh issue view "$ISSUE" --repo "$GH_REPO" --json labels \
                 --jq '[.labels[].name]|join(",")' 2>/dev/null || echo "__missing__")
  if [ "$issue_have" = "__missing__" ]; then
    echo "::warning::issue #$ISSUE not readable — recording the verdict on PR #$PR only"
    ISSUE=none
  else
    issue_flags=$(plan_flags "$issue_have")
  fi
fi

echo "qa_verdict: PR #$PR ($BRANCH @ ${HEAD:0:7}) verdict=$VERDICT issue=$ISSUE"
# The mode is REPEATED here beside the provenance, which is the pairing a
# reader of the outcome wants: "a top-level session recorded an in-cycle PASS"
# is one fact, not two. The authoritative early reading is the one above,
# printed before any exit could suppress it.
echo "qa_verdict: mode=$MODE provenance=$PROV"
echo "  PR labels now: ${pr_have:-none}"
echo "  PR change:     ${pr_flags:-none needed}"
[ "$REAPPLY" = 0 ] || echo "  PR re-apply:   qa-pass (fires agent-merge)"
[ "$ISSUE" = none ] || echo "  issue change:  ${issue_flags:-none needed}"

if [ "$DRY" = 1 ]; then
  echo "qa_verdict: --dry-run, nothing written"
  exit 0
fi

fail() { echo "qa_verdict: $1 FAILED — transition is INCOMPLETE" >&2; exit 4; }

# WRITE ORDER, and why: the comment, then the un-drafting, then the labels LAST
# (#1285). The `labeled` edge is what starts `agent-merge`, so a label written
# before the comment let it fire with no verdict comment to bind to -- and when
# the comment post then failed, left a label nothing bound ("the comment comes
# first, then the label", qa.md). Nothing is written before the comment; a failure
# at any step leaves no label, so a merge cannot start on a half-recorded verdict,
# and a re-run is safe (labels are planned from the live state, the comment is
# simply posted again).
#
# The bounce (#1575) sits INSIDE the label phase: when the PR already had `qa-pass`
# the first PR edit removes it and a second call re-adds it, immediately after and
# before the issue edit. The re-add is the `labeled` edge that starts
# `agent-merge`; a label that stays put makes none. If the re-add fails, qa-pass
# is absent and agent-merge fails closed; a re-run restores it.
#
# The comment is the audit trail the label cannot carry: which head, and why.
body="QA: $VERDICT — verified at \`$FULL\`"
[ -z "$NOTE" ] || body="$body
$NOTE"
if [ "$VERDICT" = PASS ]; then
  case ",$pr_have," in
    *",qa-fail,"*)
      # Written BEFORE the removal, so it states what this PASS does and not that
      # it has been done: the label write below can still fail.
      clears="the PR"
      [ "$ISSUE" = none ] || clears="the PR and on issue #$ISSUE"
      body="$body

\`qa-fail\` from an earlier round is being cleared by this PASS on $clears: this round passed on \`$FULL\`. Recorded by \`scripts/qa_verdict.sh\`." ;;
  esac
fi
comment_url=$(gh pr comment "$PR" --repo "$GH_REPO" --body "$body") || fail "pr comment"
[ -z "$comment_url" ] || printf '%s\n' "$comment_url"
# THIS RUNNER'S OWN VERDICTS (2026-12-23). A workflow that relays an independent
# round's PASS (scripts/relay_qa_pass.py) sets QA_VERDICT_LOG to a file on its
# own runner, and relays only the comments listed there: a writer cycle on
# another runner, posting a PASS on the same PR at the same time, cannot add to
# it, so its PASS is never re-stamped as the independent one.
if [ -n "${QA_VERDICT_LOG:-}" ] && [ -n "$comment_url" ]; then
  printf '%s\n' "$comment_url" >> "$QA_VERDICT_LOG" || true
fi

# A draft cannot merge, and only a PASS earns the un-drafting. agent-cycle.md:
# "A DRAFT CARRYING qa-fail STAYS A DRAFT" -- the draft is a gate somebody shut
# because a round found defects. Before the labels, so everything `agent-merge`
# reads is in place by the time the label starts it.
if [ "$VERDICT" = PASS ]; then
  if [ "$(gh pr view "$PR" --repo "$GH_REPO" --json isDraft --jq .isDraft)" = true ]; then
    gh pr ready "$PR" --repo "$GH_REPO" || fail "pr ready"
  fi
fi

# shellcheck disable=SC2086  # word splitting is the point: these are flag pairs
[ -z "$pr_flags" ]    || gh pr edit    "$PR"    --repo "$GH_REPO" $pr_flags    || fail "pr edit"
# The re-add half of the bounce (#1575). Nothing may sit between the two PR calls.
# A failure here leaves qa-pass OFF the PR (fails closed in agent-merge); re-running
# this script restores it, because the plan is derived from the live labels.
[ "$REAPPLY" = 0 ] || gh pr edit "$PR" --repo "$GH_REPO" --add-label qa-pass \
  || { echo "qa_verdict: qa-pass was removed and NOT re-added; re-run this script to restore it" >&2
       fail "pr relabel"; }
# shellcheck disable=SC2086
[ -z "$issue_flags" ] || gh issue edit "$ISSUE" --repo "$GH_REPO" $issue_flags || fail "issue edit"

echo "qa_verdict: recorded"
