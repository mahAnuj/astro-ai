#!/usr/bin/env bash
#
# Publish files under measurements/ to `main` THROUGH A PULL REQUEST.
#
# WHY THIS EXISTS (#393)
# ----------------------
# Six scheduled loops wrote their reports with `git push origin HEAD:main`.
# On 2026-10-15 `main` acquired classic branch protection -- a pull request
# plus the `gates` and `build-gates` checks -- and every one of those pushes
# started coming back as:
#
#   remote: error: GH006: Protected branch update failed for refs/heads/main.
#   remote: - Changes must be made through a pull request.
#
# `agent-measure` runs eight times a day and failed all ~40 times between
# 2026-10-15 and 2026-10-21, while /admin/ops went on presenting 2026-10-14's
# numbers as today's. That shape is the reason this script is shared rather
# than pasted six times: a file that cannot be written does not announce
# itself, it just stops moving, and the loop whose job is to report what is
# broken was the thing that was broken.
#
# Only `agent-measure` and `agent-design` had run since protection went on.
# The other four are weekly, so four of the six breakages were still latent
# when this was written -- which is why all six move together.
#
# ONE SCRIPT, SIX CALLERS
# -----------------------
# The six `Commit the report` steps were already near-identical copies that
# had drifted in small ways. This repo's most reliable defect is a copied
# block diverging from its siblings (`id-token: write` missing from four loops
# each copied from a fifth; `scripts/dispatch_cycle.sh` exists for the same
# reason). A bug fixed here is fixed for all six.
#
# THE TOKEN TRAPS, BOTH PAID FOR ALREADY
# --------------------------------------
#   * `git push` needs the remote URL to carry GITHUB_TOKEN. Inside a job that
#     ran claude-code-action the remote still points at that action's GitHub
#     App installation token, which expires after exactly one hour -- run
#     37749887640 worked for 63 minutes and died with "Invalid username or
#     token". GITHUB_TOKEN is minted per job and lives as long as the job.
#   * A PR opened with GITHUB_TOKEN emits NO `pull_request` event, so it is
#     born with no checks and its required contexts never report -- it would
#     sit unmergeable forever (#322, PR #318). `workflow_dispatch` is the one
#     documented exception to that recursion guard, so this dispatches
#     `pr-gates` and `verify-build` explicitly. Their runs attach check runs to
#     the head SHA, which is what the branch protection reads.
#
# A dispatched run tests the BRANCH, not `refs/pull/N/merge`, so it cannot
# catch a conflict with a moved `main`. That is weaker than a real
# `pull_request` run and is stated here so nobody reads this green as the
# stronger one. For a diff confined to `measurements/**` there is nothing for
# the merge result to break that the branch does not already show.
#
# Auto-merge rather than waiting: the job exits in seconds and GitHub lands the
# PR when both checks go green. Waiting would hold a runner ~9 minutes per run,
# eight times a day, and turn every slow gate into a red loop.
#
# A QUEUED AUTO-MERGE THAT NEVER FIRES IS REAPED BY THE NEXT PUBLISH (#1719)
# --------------------------------------------------------------------------
# Auto-merge is a queue entry, not a guarantee. On 2026-12-05 #1713 and #1715
# stayed open with auto-merge queued while #1720 merged past them, and
# `measurements/` on `main` sat 13.6 hours stale. Once a later publish rewrites
# the same files the stranded PRs go `dirty`, and a queued auto-merge on a
# conflicted PR never fires, so they would have stayed open forever. The cause
# of the original stall was never established; this is a mitigation for the
# class, run at the start of every publish (including the `nothing to publish`
# exit) by `reap_stale_measurement_prs` below. Its contract:
#   * candidates: open, head `measurements/*` in THIS repository (not a fork),
#     authored by `shubhagya-publisher[bot]`, older than 60 minutes, not this
#     run's branch; at most 5 per run.
#   * the PR's diff must be `measurements/**` only (previous names included);
#     any other path, or a diff it could not read, leaves the PR untouched.
#   * `clean` and every check `success` (the same read auto_merge() makes) ->
#     squash-merged, pinned to the head SHA it read.
#   * `dirty` -> closed with a comment; its content was superseded by a later
#     publish and stays recoverable from refs/pull/N/head. Only this closes.
#   * anything else (blocked, unstable, behind, unknown, draft) is left alone.
# A PR opened with the `github.token` fallback is authored by
# `github-actions[bot]` and is ignored on purpose; every caller prefers the
# publisher App's token. The reaper is best-effort and never fails a publish.
#
# USAGE
#   publish_measurements.sh --path measurements/sync --title "sync report"
#   publish_measurements.sh --path measurements --title "measurement" --dry-run
#
#   --path     repeatable; what to stage. Must be under measurements/.
#   --title    the commit subject and PR title, stamped with the UTC date.
#   --dry-run  print every gh/git mutation instead of running it. This is what
#              makes the guards testable with no network and no Actions minutes.
#
# EXIT CODES -- the caller routes on these, so they mean different things:
#   0  published, or there was nothing to publish (both are success)
#   1  could not publish: the push, the PR or the merge enablement failed
#   2  wired wrong: a bad argument, a path outside measurements/, no GH_TOKEN
#
set -euo pipefail

die_wiring() { echo "::error::$*" >&2; exit 2; }
fail()       { echo "::error::$*" >&2; exit 1; }

PATHS=()
TITLE=""
DRY_RUN=0

while [ $# -gt 0 ]; do
  case "$1" in
    --path)    [ $# -ge 2 ] || die_wiring "--path needs a value"; PATHS+=("$2"); shift 2 ;;
    --title)   [ $# -ge 2 ] || die_wiring "--title needs a value"; TITLE="$2"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    *)         die_wiring "unknown argument: $1" ;;
  esac
done

[ ${#PATHS[@]} -gt 0 ] || die_wiring "at least one --path is required"
[ -n "$TITLE" ]        || die_wiring "--title is required"

# EVERY PATH MUST BE UNDER measurements/, and this is not bookkeeping.
# `measurements/**` is on the Cloud Build trigger's ignoredFiles and on
# verify-production's paths-ignore, and the `gates` fast path in pr-gates.yml
# exits green early for a diff confined to it. A caller that passed
# `src/astro_ai` here would be publishing application code to `main` with the
# gates skipped. Refuse at the boundary rather than trust six call sites.
#
# `case "$p" in measurements/*)` is NOT sufficient and the test that proves it
# is in tests/test_publish_measurements.py: `measurements/../src` matches that
# glob and escapes the tree. Reject any `..` component and anything absolute
# first, then require the prefix.
for p in "${PATHS[@]}"; do
  case "$p" in
    /*)                   die_wiring "refusing '$p': an absolute path is never a repository path" ;;
    ..|../*|*/..|*/../*)  die_wiring "refusing '$p': '..' can leave measurements/ entirely" ;;
  esac
  case "$p" in
    measurements|measurements/*) ;;
    *) die_wiring "refusing to publish '$p': only paths under measurements/ may go this way" ;;
  esac
done

# NOT `${GH_TOKEN:?...}`. That exits 1, which this header documents as "could
# not publish" -- a credential or a protected branch, a different repair from
# "the step was wired wrong". `scripts/dispatch_cycle.sh` shipped with exactly
# this mismatch and ARCHITECTURE.md records the correction; the shorthand is
# the trap, not the author.
[ -n "${GH_TOKEN:-}" ] || die_wiring "GH_TOKEN is required (use \${{ github.token }})"
[ -n "${GH_REPO:-}" ]  || die_wiring "GH_REPO is required (use \${{ github.repository }})"

run() {   # every mutation goes through here so --dry-run covers all of them
  if [ "$DRY_RUN" = "1" ]; then printf 'DRY-RUN:'; printf ' %q' "$@"; printf '\n'; return 0; fi
  "$@"
}

stamp=$(date -u +%Y-%m-%d)
git config user.name  "shubhagya-agent"
git config user.email "agent@users.noreply.github.com"

# The branch name carries the run id, so two loops publishing in the same
# minute cannot collide and a stranded branch names the run that made it.
# NOT `feat/**` and NOT `issue/*`: `pr-gates` fires on a push to `feat/**`
# (a second, redundant run) and `agent-merge` sweeps open `issue/*` PRs
# looking for a `qa-pass` label it will never find on one of these.
branch="measurements/${GITHUB_RUN_ID:-local}-${GITHUB_RUN_ATTEMPT:-1}"

# Same read auto_merge()'s direct-merge branch makes, and shared with the reaper
# so the two cannot drift: name=status:conclusion per check run, EVERY one must
# have concluded success, and none at all means refuse (#322 -- "clean" is also
# what GitHub calls a PR that carries no checks). Not a command substitution:
# it sets GATE_STATES and GATE_NOTGREEN for the caller's message.
#   0 every check is success   1 no check reported (or the read failed)
#   2 at least one check is not success
# `per_page=100` because the default 30 would let a green first page hide a
# failing check on the second.
gates_green() {
  GATE_STATES=$(gh api "repos/$GH_REPO/commits/$1/check-runs?per_page=100" \
                  --jq '.check_runs[] | "\(.name)=\(.status):\(.conclusion // "pending")"' || true)
  GATE_NOTGREEN=""
  if [ -z "$GATE_STATES" ]; then return 1; fi
  GATE_NOTGREEN=$(printf '%s\n' "$GATE_STATES" | grep -v ":success$" || true)
  if [ -n "$GATE_NOTGREEN" ]; then return 2; fi
  return 0
}

REAP_MIN_AGE_MIN=60                           # not an env knob: a young PR may still be merging
REAP_MAX_PER_RUN=5
REAP_AUTHOR="shubhagya-publisher[bot]"        # REST form; `gh pr list --json author` says app/shubhagya-publisher

# Merge or close the measurement PRs that auto-merge stranded (#1719). See the
# header for the contract. BEST-EFFORT, like the tidy-up at the end of the
# script: it never calls `fail` or `exit`, because exit 1 means "could not
# publish" and a reaper that cannot reach GitHub must not turn a good publish
# red. It is called with `||` below, which suspends `set -e` inside it -- so
# every `gh` call is tested explicitly here and a failure is `continue` or
# `return 0`, never left to abort.
reap_stale_measurement_prs() {
  local cutoff cands n view pstate draft mstate sha files f bad rc state done_n=0
  cutoff=$(date -u -d "-${REAP_MIN_AGE_MIN} minutes" +%Y-%m-%dT%H:%M:%SZ) || return 0

  # created_at is ISO-8601 UTC, so a string compare orders it correctly.
  if ! cands=$(gh api --paginate "repos/$GH_REPO/pulls?state=open&per_page=100" --jq \
      ".[] | select((.head.ref | startswith(\"measurements/\")) and .head.repo.full_name == \"$GH_REPO\" and .user.login == \"$REAP_AUTHOR\" and .head.ref != \"$branch\" and .created_at < \"$cutoff\") | .number" 2>/dev/null); then
    echo "::warning::reaper: could not list open PRs; skipped"
    return 0
  fi

  for n in $cands; do
    case "$n" in *[!0-9]*|"") continue ;; esac
    if [ "$done_n" -ge "$REAP_MAX_PER_RUN" ]; then break; fi
    done_n=$((done_n + 1))

    if ! view=$(gh api "repos/$GH_REPO/pulls/$n" --jq \
        '"\(.state) \(.draft) \(.mergeable_state // "null") \(.head.sha)"' 2>/dev/null); then
      echo "::warning::reaper: could not read #$n; left alone"; continue
    fi
    read -r pstate draft mstate sha <<< "$view"
    if [ "$pstate" != "open" ] || [ "$draft" = "true" ] || [ -z "$sha" ]; then continue; fi

    # Fail closed: a diff it cannot read, or one that is empty, is not provably
    # measurements-only. `previous_filename` is read too, because a rename OUT of
    # src/ reports only its new name under `filename`.
    if ! files=$(gh api --paginate "repos/$GH_REPO/pulls/$n/files?per_page=100" --jq \
        '.[] | .filename, (.previous_filename // empty)' 2>/dev/null) || [ -z "$files" ]; then
      echo "::warning::reaper: could not read the file list of #$n; left alone"; continue
    fi
    bad=""
    while IFS= read -r f; do
      case "$f" in
        ..|../*|*/..|*/../*|/*) bad="$f"; break ;;
        measurements/*)         ;;
        *)                      bad="$f"; break ;;
      esac
    done <<< "$files"
    if [ -n "$bad" ]; then
      echo "::notice::reaper: #$n touches '$bad' outside measurements/; left alone"; continue
    fi

    case "$mstate" in
      clean)
        rc=0; gates_green "$sha" || rc=$?
        if [ "$rc" -ne 0 ]; then
          echo "::notice::reaper: #$n is clean but its checks are not all green (rc=$rc); left alone"; continue
        fi
        # --match-head-commit: the SHA whose checks were just read is the one merged.
        if run gh pr merge "$n" --repo "$GH_REPO" --squash --delete-branch --match-head-commit "$sha"; then
          echo "::notice::reaper: merged stale #$n (every gate on $sha was green)"
        else
          # auto-merge may have landed it between the read and the merge
          state=$(gh pr view "$n" --repo "$GH_REPO" --json state --jq .state 2>/dev/null || true)
          if [ "$state" = "MERGED" ]; then
            echo "::notice::reaper: #$n had already merged"
          else
            echo "::warning::reaper: merge of #$n was refused (state '${state:-unknown}'); left open"
          fi
        fi
        ;;
      dirty)
        if run gh pr close "$n" --repo "$GH_REPO" --delete-branch --comment \
"Closed by scripts/publish_measurements.sh (#1719): this measurement PR conflicts with main, so its queued auto-merge can never fire, and a later publish has already superseded its content. Head was $sha; it stays recoverable from refs/pull/$n/head."; then
          echo "::notice::reaper: closed conflicted #$n (head $sha)"
        else
          echo "::warning::reaper: could not close #$n; left open"
        fi
        ;;
      *)
        echo "::notice::reaper: #$n is '$mstate'; left alone"
        ;;
    esac
  done
  return 0
}

reap_stale_measurement_prs || echo "::warning::reaper failed; the publish continues"

git add -- "${PATHS[@]}"
if git diff --cached --quiet; then
  echo "nothing to publish: ${PATHS[*]} unchanged since the last run"
  exit 0
fi

run git checkout -b "$branch"
run git commit -q -m "$TITLE $stamp

measurements/** is on the Cloud Build trigger's ignoredFiles and on
verify-production's paths-ignore, so landing this deploys nothing and
verifies nothing against production. Opened and merged by
scripts/publish_measurements.sh; see #393."

# See the header: the remote may still carry claude-code-action's expiring App
# token, which cannot push once it is an hour old.
run git remote set-url origin "https://x-access-token:${GH_TOKEN}@github.com/${GH_REPO}.git"
run git push -u origin "$branch" || fail "could not push $branch"

run gh pr create --repo "$GH_REPO" --base main --head "$branch" \
  --title "$TITLE $stamp" \
  --body "Automated measurement publish from \`${GITHUB_WORKFLOW:-local}\`, run \`${GITHUB_RUN_ID:-local}\`.

Touches \`${PATHS[*]}\` only. \`measurements/**\` is outside the Docker image, outside the Cloud Build trigger, and outside verify-production's paths, so this changes nothing that runs. See #393 for why this goes through a pull request at all." \
  || fail "could not open a PR for $branch"

# #322: born without checks, because GITHUB_TOKEN emits no `pull_request`
# event. These two dispatches are what make the required contexts report.
# A dispatch that fails is NOT fatal -- the PR is open and a human or the
# steward can dispatch it -- but it is a warning, because an undispatched PR
# never merges and the only symptom is a dashboard that stops moving, which is
# the exact failure this whole change exists to end.
for wf in pr-gates.yml verify-build.yml; do
  if run gh workflow run "$wf" --repo "$GH_REPO" --ref "$branch"; then
    echo "::notice::dispatched $wf on $branch (#322: a GITHUB_TOKEN PR carries no checks)"
  else
    echo "::warning::could not dispatch $wf on $branch. The PR is open and may carry no $wf check, so it will never auto-merge. Dispatch by hand: gh workflow run $wf --ref $branch"
  fi
done

# ENABLING AUTO-MERGE IS NOT A SINGLE SHOT, AND FAILING IT STRANDS THE PR
# FOREVER (#554, 2026-10-27).
#
# The old form was one `gh pr merge --auto` and `fail` on any error. PR #554
# hit a transient GitHub 500 on exactly that call:
#
#   GraphQL: Something went wrong while executing your query  (BC05:26EDFD:...)
#   ::error::could not enable auto-merge on measurements/40420451019-1
#
# and then sat open and green while the NEXT report (#555) merged past it 44
# minutes later. 31 of the 32 publisher PRs merged; that one did not, and
# nothing ever came back for it. `agent-merge`'s sweep is not a backstop here
# either -- the publisher App joined that workflow's AGENT_AUTHORS on
# 2026-11-02 (#669), but the sweep also requires `qa-pass`, which a
# measurement PR never carries, so it is still never a sweep candidate.
#
# TWO DIFFERENT FAILURES, AND ONLY ONE IS RETRYABLE
#
#   1. A transient 5xx. Retrying is the whole fix. Three attempts, backing off.
#
#   2. "Pull request is in clean status". NOT transient, and retrying it can
#      never work: GitHub refuses to QUEUE an auto-merge on a PR it could
#      merge right now, so this is what you get once the checks have already
#      gone green -- which is the normal outcome when the dispatched runs above
#      finish quickly. Verified by hand on #554 after its checks were green:
#          $ gh pr merge --auto --squash --delete-branch 554
#          GraphQL: Pull request Pull request is in clean status
#      So the retry loop alone would have left #554 exactly where it was.
#      The answer to "I cannot queue it because it is ready" is to merge it.
#
# WHY THE DIRECT MERGE RE-CHECKS THE GATES ITSELF
#
# "Clean status" is GitHub's word, and it means "no required check is failing"
# -- which is also true of a PR carrying NO checks at all. That is #322, the
# exact failure the two dispatches above exist to prevent, and if a dispatch
# warned, this is where it would turn into an unverified merge to a `main` that
# auto-deploys. So the gates are read explicitly and every one must be
# `success`; anything queued, running, failed or absent leaves the PR open for
# a human. This adds no authority the branch protection does not already have
# -- it refuses in cases protection would allow.
auto_merge() {
  local out attempt sha rc

  for attempt in 1 2 3; do
    if [ "$DRY_RUN" = "1" ]; then
      printf 'DRY-RUN: gh pr merge --auto --squash --delete-branch %q\n' "$branch"
      return 0
    fi

    # CAUGHT IN THE `if` ITSELF, NOT AFTERWARDS. `set -euo pipefail` is on
    # (line 72), and a plain `out=$(gh ...)` assignment carries the command's
    # exit status -- so when the call failed, the SCRIPT exited right there and
    # nothing below this line ever ran. The first version of this function did
    # exactly that: every retry, every fallback and the final `fail` were
    # unreachable, and the step died silently with no diagnostic at all.
    # `set -e` is suspended inside an `if` condition, which is why the status
    # has to be consumed there.
    if out=$(gh pr merge --repo "$GH_REPO" --auto --squash --delete-branch "$branch" 2>&1); then
      echo "::notice::auto-merge enabled on $branch; it lands when both checks are green"
      return 0
    fi
    echo "$out"

    case "$out" in
      *"clean status"*)
        echo "::notice::GitHub will not queue auto-merge on $branch because it is already mergeable — reading the gates and merging directly"

        sha=$(gh pr view "$branch" --repo "$GH_REPO" --json headRefOid --jq .headRefOid || true)
        [ -n "$sha" ] || fail "could not read the head SHA of $branch; the PR is open and needs a hand"

        # Same shape as agent-merge.yml's `Gates green?`; see gates_green().
        rc=0; gates_green "$sha" || rc=$?
        printf '  %s\n' "$GATE_STATES"
        if [ "$rc" = 1 ]; then
          fail "no checks reported for $sha on $branch (#322). NOT merging unverified; dispatch the gates by hand: gh workflow run pr-gates.yml --ref $branch"
        fi
        if [ "$rc" = 2 ]; then
          fail "not every check on $branch is green, so it was not merged — the PR is open and needs a hand. blocking: $(printf '%s ' "$GATE_NOTGREEN")"
        fi

        run gh pr merge --repo "$GH_REPO" --squash --delete-branch "$branch" \
          || fail "every gate on $branch is green but the merge was refused; the PR is open and needs a hand"
        echo "::notice::merged $branch directly — every gate on $sha was green"
        return 0
        ;;
    esac

    # Not `[ ... ] && sleep`: that list returns 1 on the last attempt, and as
    # the final command in the loop body `set -e` would exit on it -- skipping
    # the `fail` below and losing the diagnostic.
    if [ "$attempt" -lt 3 ]; then sleep $(( attempt * 5 )); fi
  done

  fail "could not enable auto-merge on $branch after 3 attempts; the PR is open and needs a hand"
}

auto_merge

echo "published ${PATHS[*]} on $branch; it is either queued for auto-merge or already merged — see the notice above"

# ---------------------------------------------------------------------------
# TIDY UP THE PREVIOUS RUNS' BRANCHES.
#
# GitHub did not delete the head branch after either of the first two
# auto-merges -- PR #477 and #478, both left `measurements/<run>-1` behind --
# although `delete_branch_on_merge` is true on the repo, the `deletion` rule in
# `main-history-integrity` is conditioned on `refs/heads/main` alone, and
# `--delete-branch` is passed above. A plain `git push origin --delete` then
# removed both with no complaint, so nothing was blocking it. `--auto` enables
# auto-merge through `enablePullRequestAutoMerge`, which carries no
# delete-branch option, so the flag above is most likely being ignored.
#
# This run CANNOT delete its own branch however it is written: auto-merge lands
# the PR minutes after this script has exited, and waiting for it is the very
# thing the comment at the top refuses to do. So it collects the PREVIOUS runs'
# instead. That is self-healing in the way that matters -- a publish that dies
# before its merge leaves a branch for the next publish to collect, and a
# cleanup that fails is retried every publish rather than never.
#
# ONLY a ref whose PR actually merged. An open PR's branch would take its own
# pull request down with it, and the branch this run just created has a PR that
# has not merged yet BY CONSTRUCTION -- `$branch` is skipped explicitly rather
# than relying on the MERGED test to cover it, because the two guards fail
# differently and this one must not depend on timing.
#
# `--state all` is not optional: `gh pr list --head` defaults to `--state open`
# and would report NO pr for every merged branch here, which reads as "not
# merged" and deletes nothing. That default is the same one that produced the
# phantom PRs in #458 and #470.
#
# Cleanup never fails the publish. The measurement is already pushed, the PR is
# already open and auto-merge is already set by the time this runs; a leaked
# branch is untidy, and failing the step over one would turn a tidy-up into the
# red loop this script exists to end.
# ---------------------------------------------------------------------------
gh api "repos/$GH_REPO/git/matching-refs/heads/measurements/" \
     --jq '.[].ref | sub("^refs/heads/"; "")' 2>/dev/null \
| while read -r ref; do
    [ -n "$ref" ] || continue
    # NOT `[ "$ref" = "$branch" ] && continue`. Under `set -e` that AND-list
    # returns non-zero whenever the test is FALSE -- which is the ordinary
    # case, every ref that is not this run's -- and killed the loop on its
    # first iteration, silently, with the sweep still reading as wired up.
    if [ "$ref" = "$branch" ]; then continue; fi
    state=$(gh pr list --repo "$GH_REPO" --state all --head "$ref" \
              --json state --jq '.[0].state' 2>/dev/null) || continue
    [ "$state" = "MERGED" ] || continue
    if run gh api -X DELETE "repos/$GH_REPO/git/refs/heads/$ref"; then
      echo "::notice::deleted $ref, whose PR merged (GitHub left it behind)"
    else
      echo "::warning::could not delete merged branch $ref; harmless, retried next publish"
    fi
  done || true
# ^ `|| true` is load-bearing, not defensive noise. `set -o pipefail` is on, so
# a `gh api` that cannot reach GitHub makes the whole pipeline non-zero, and
# `set -e` would then fail the step -- turning a cosmetic tidy-up into a red
# publish, on a loop whose entire defect was that a failure nobody saw stopped
# the dashboard moving. Nothing below this line may fail the publish.
