"""Enabling auto-merge must not be a single shot, and a failed enable must
never leave the report PR stranded (#554, 2026-10-27).

WHY THIS IS HERE, given the charter in conftest.py.

PR #554 was lost to one transient GitHub 500 on `gh pr merge --auto`:

    GraphQL: Something went wrong while executing your query (BC05:26EDFD:...)
    ::error::could not enable auto-merge on measurements/40420451019-1

It then sat open and green while the NEXT report merged past it. 31 of the 32
publisher PRs merged; nothing ever came back for that one. `agent-merge`'s
sweep cannot rescue it either -- these PRs are authored by the publisher App,
which is not in that workflow's AGENT_AUTHORS, so this script is the only
thing that will ever merge them, and its failure is terminal.

The second trap is subtler and is why a plain retry is not the fix. Once the
checks have gone green, GitHub REFUSES to queue an auto-merge at all:

    $ gh pr merge --auto --squash --delete-branch 554
    GraphQL: Pull request Pull request is in clean status

That is not transient and retrying can never clear it, so the fallback has to
be a direct merge -- and a direct merge is exactly where an unverified change
could reach a `main` that auto-deploys. "Clean status" is also true of a PR
carrying NO checks (#322, the failure the two dispatches exist to prevent), so
what is pinned hardest below is the REFUSALS: the script must read the gates
itself and decline to merge anything that is not actually green.

These tests drive the REAL script, with a fake `gh` that reproduces each of
GitHub's three answers verbatim.
"""
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "publish_measurements.sh"
REAL_GIT = shutil.which("git")


def _repo(tmp_path: Path) -> Path:
    remote = tmp_path / "remote.git"
    subprocess.run(["git", "init", "-q", "--bare", str(remote)], check=True)
    work = tmp_path / "work"
    subprocess.run(["git", "init", "-q", "-b", "main", str(work)], check=True)
    for k, v in (("user.email", "t@t.t"), ("user.name", "t")):
        subprocess.run(["git", "-C", str(work), "config", k, v], check=True)
    (work / "measurements").mkdir()
    (work / "measurements" / "loop.json").write_text('{"a": 1}\n')
    subprocess.run(["git", "-C", str(work), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(work), "commit", "-qm", "init"], check=True)
    subprocess.run(["git", "-C", str(work), "remote", "add", "origin", str(remote)],
                   check=True)
    return work


def _gh(tmp_path: Path, *, auto_reply: str, checks: str,
        auto_succeeds_on: int = 0) -> Path:
    """A `gh` reproducing GitHub's answers. `checks` is the check-runs output.

    `auto_succeeds_on` lets `pr merge --auto` fail transiently and then
    succeed on the Nth attempt, counted through a file because the script
    reads the call in a command substitution (a subshell, so a variable
    would not survive).
    """
    bindir = tmp_path / "bin"
    bindir.mkdir(exist_ok=True)
    # `sleep` is an external command, so shadowing it on PATH keeps the
    # backoff from making this test take 15 seconds.
    (bindir / "sleep").write_text("#!/usr/bin/env bash\nexit 0\n")
    (bindir / "sleep").chmod(0o755)
    # The script repoints `origin` at github.com so its push carries the token
    # (see THE TOKEN TRAPS in the script). That is correct in CI and fatal in a
    # test, so `push` and `remote` become no-ops and EVERY OTHER git command
    # runs for real -- the branch, the commit and the diff are all genuine.
    (bindir / "git").write_text(
        "#!/usr/bin/env bash\n"
        'for a in "$@"; do\n'
        '  case "$a" in push|remote) exit 0 ;; -C) ;; *) ;; esac\n'
        '  break\n'
        "done\n"
        f'exec {REAL_GIT} "$@"\n'
    )
    (bindir / "git").chmod(0o755)

    gh = bindir / "gh"
    gh.write_text(f"""#!/usr/bin/env bash
echo "gh $*" >> "{tmp_path}/gh.log"
line="$*"
case "$line" in
  *"pr merge"*--auto*)
      n=$(cat "{tmp_path}/tries" 2>/dev/null || echo 0); n=$((n+1))
      echo "$n" > "{tmp_path}/tries"
      if [ "{auto_succeeds_on}" -gt 0 ] && [ "$n" -ge "{auto_succeeds_on}" ]; then
        echo "auto-merge enabled"; exit 0
      fi
      echo "{auto_reply}"; exit 1 ;;
  *"pr view"*headRefOid*) echo "deadbeefcafe"; exit 0 ;;
  *check-runs*) printf '%s\\n' {checks or '""'}; exit 0 ;;
esac
exit 0
""")
    gh.chmod(0o755)
    return bindir


def _run(work: Path, bindir: Path) -> subprocess.CompletedProcess:
    env = {
        "PATH": f"{bindir}:/usr/bin:/bin:/usr/local/bin",
        "GH_TOKEN": "t0ken",
        "GH_REPO": "mahAnuj/astro-ai",
        "GITHUB_RUN_ID": "777",
        "HOME": str(work.parent),
    }
    return subprocess.run(
        ["bash", str(SCRIPT), "--path", "measurements", "--title", "m"],
        cwd=work, env=env, capture_output=True, text=True)


def _publish(work: Path):
    (work / "measurements" / "loop.json").write_text('{"a": 2}\n')


CLEAN = "GraphQL: Pull request Pull request is in clean status (enablePullRequestAutoMerge)"
FIVEHUNDRED = "GraphQL: Something went wrong while executing your query"


def _log(tmp_path: Path) -> str:
    return (tmp_path / "gh.log").read_text()


def _direct_merges(tmp_path: Path) -> list[str]:
    """`pr merge` calls that are NOT `--auto` -- i.e. a real merge."""
    return [l for l in _log(tmp_path).splitlines()
            if "pr merge" in l and "--auto" not in l]


def test_a_clean_status_refusal_falls_back_to_merging_the_green_pr(tmp_path):
    """GitHub will not QUEUE a merge it could do now, so do it now."""
    work = _repo(tmp_path)
    _publish(work)
    bindir = _gh(tmp_path, auto_reply=CLEAN,
                 checks='"gates=completed:success" "build-gates=completed:success"')
    r = _run(work, bindir)
    assert r.returncode == 0, r.stdout + r.stderr
    assert _direct_merges(tmp_path), (
        "the PR was green and auto-merge was refused as redundant, but nothing "
        f"merged it -- this is #554 recurring.\n{_log(tmp_path)}")


def test_it_refuses_to_merge_when_a_check_is_still_running(tmp_path):
    """The fallback must not become "merge whatever GitHub calls clean"."""
    work = _repo(tmp_path)
    _publish(work)
    bindir = _gh(tmp_path, auto_reply=CLEAN,
                 checks='"gates=completed:success" "build-gates=in_progress:pending"')
    r = _run(work, bindir)
    assert r.returncode == 1, r.stdout + r.stderr
    assert not _direct_merges(tmp_path), (
        "merged with build-gates still running -- `main` auto-deploys.\n"
        f"{_log(tmp_path)}")


def test_it_refuses_to_merge_a_pr_that_carries_no_checks_at_all(tmp_path):
    """#322: a GITHUB_TOKEN PR is born with no checks, which also reads CLEAN."""
    work = _repo(tmp_path)
    _publish(work)
    bindir = _gh(tmp_path, auto_reply=CLEAN, checks="")
    r = _run(work, bindir)
    assert r.returncode == 1, r.stdout + r.stderr
    assert not _direct_merges(tmp_path), (
        f"merged a PR with no checks at all.\n{_log(tmp_path)}")


def test_it_refuses_to_merge_when_a_check_failed(tmp_path):
    work = _repo(tmp_path)
    _publish(work)
    bindir = _gh(tmp_path, auto_reply=CLEAN,
                 checks='"gates=completed:success" "build-gates=completed:failure"')
    r = _run(work, bindir)
    assert r.returncode == 1, r.stdout + r.stderr
    assert not _direct_merges(tmp_path), (
        f"merged over a failing gate.\n{_log(tmp_path)}")


def test_a_transient_error_is_retried_rather_than_stranding_the_pr(tmp_path):
    """#554's actual failure: one 500, and the PR was abandoned."""
    work = _repo(tmp_path)
    _publish(work)
    bindir = _gh(tmp_path, auto_reply=FIVEHUNDRED, checks="", auto_succeeds_on=3)
    r = _run(work, bindir)
    assert r.returncode == 0, (
        "a transient 500 still strands the PR -- #554 unfixed.\n"
        + r.stdout + r.stderr)
    assert int((tmp_path / "tries").read_text()) == 3
    assert not _direct_merges(tmp_path), (
        "auto-merge was enabled, so nothing should have been merged outright.\n"
        f"{_log(tmp_path)}")


def test_a_persistent_transient_error_fails_loudly(tmp_path):
    """Retries must end. Silence is what made #554 invisible for a day."""
    work = _repo(tmp_path)
    _publish(work)
    bindir = _gh(tmp_path, auto_reply=FIVEHUNDRED, checks="")
    r = _run(work, bindir)
    assert r.returncode == 1
    assert "needs a hand" in (r.stdout + r.stderr)


# --------------------------------------------------------------------------- #
# the reaper (#1719)
# --------------------------------------------------------------------------- #
#
# A queued auto-merge is not a guarantee. On 2026-12-05 #1713 and #1715 stayed
# open with auto-merge queued while #1720 merged past them, `measurements/` on
# `main` sat 13.6 hours stale, and once a later publish rewrote the same files
# the two went `dirty` -- where a queued auto-merge can never fire. The next
# publish now merges the ones that are clean and green and closes the ones that
# are conflicted. What is pinned hardest is what it must NOT touch: it runs
# with the publisher's token against a `main` that auto-deploys, so every
# refusal below has a twin that IS reaped, or the refusal proves nothing.

import json
import time

GREEN = ("gates=completed:success", "build-gates=completed:success")
PUBLISHER = "shubhagya-publisher[bot]"


def _iso(minutes_ago: int) -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ",
                         time.gmtime(time.time() - minutes_ago * 60))


def _pr(n: int, *, age=180, author=PUBLISHER, ref=None, repo="mahAnuj/astro-ai",
        mstate="clean", files=("measurements/a.json",), checks=GREEN,
        draft=False, files_readable=True) -> dict:
    return dict(n=n, age=age, author=author, ref=ref or f"measurements/{n}-1",
                repo=repo, mstate=mstate, files=list(files), checks=list(checks),
                draft=draft, files_readable=files_readable, sha=f"sha{n:03d}")


def _gh_reaper(tmp_path: Path, prs: list[dict], *, merge_fail=False,
               state_after_refusal: str | None = None, close_fail=False,
               api_fail=False) -> Path:
    """A `gh` that serves the REST shapes the reaper reads, from fixtures.

    The `--jq` expression the script passes is run through the real `jq`, so
    the candidate filter is exercised and not merely assumed -- a fake that
    ignored `--jq` would pass whatever the script asked for. Fixtures use the
    REST form of the author (`user.login`), which is what `gh api` returns and
    NOT what `gh pr list --json author` prints (`app/shubhagya-publisher`).
    """
    bindir = _gh(tmp_path, auto_reply="", checks="")        # sleep + git shims
    fx = tmp_path / "fx"
    fx.mkdir(exist_ok=True)
    listing = []
    for p in prs:
        listing.append({
            "number": p["n"], "created_at": _iso(p["age"]),
            "user": {"login": p["author"]},
            "head": {"ref": p["ref"], "sha": p["sha"],
                     "repo": {"full_name": p["repo"]}},
        })
        (fx / f"pr_{p['n']}.json").write_text(json.dumps({
            "state": "open", "draft": p["draft"], "mergeable_state": p["mstate"],
            "head": {"sha": p["sha"]}}))
        if p["files_readable"]:
            (fx / f"files_{p['n']}.json").write_text(json.dumps([
                f if isinstance(f, dict) else {"filename": f} for f in p["files"]]))
        runs = []
        for c in p["checks"]:
            name, rest = c.split("=")
            status, concl = rest.split(":")
            runs.append({"name": name, "status": status,
                         "conclusion": None if concl == "pending" else concl})
        (fx / f"checks_{p['sha']}.json").write_text(json.dumps({"check_runs": runs}))
        if state_after_refusal:
            (fx / f"state_{p['n']}").write_text(state_after_refusal + "\n")
    (fx / "list.json").write_text(json.dumps(listing))
    for flag, on in (("merge_fail", merge_fail), ("close_fail", close_fail),
                     ("fail_api", api_fail)):
        if on:
            (fx / flag).write_text("1")

    (bindir / "gh").write_text(f"""#!/usr/bin/env bash
echo "gh $*" >> "{tmp_path}/gh.log"
FX="{fx}"
args=("$@"); jq_expr=""; ep=""
for ((i=0; i<${{#args[@]}}; i++)); do
  case "${{args[i]}}" in --jq) jq_expr="${{args[i+1]}}" ;; repos/*) ep="${{args[i]}}" ;; esac
done
serve() {{
  [ -f "$1" ] || exit 1
  if [ -n "$jq_expr" ]; then jq -r "$jq_expr" "$1" || exit 1; else cat "$1"; fi
  exit 0
}}
if [ "$1" = api ]; then
  [ -f "$FX/fail_api" ] && exit 1
  case "$ep" in
    */pulls/*/files*)       n=${{ep#*/pulls/}}; serve "$FX/files_${{n%%/*}}.json" ;;
    */pulls/*)              serve "$FX/pr_${{ep##*/pulls/}}.json" ;;
    */pulls\\?*)             serve "$FX/list.json" ;;
    */commits/*/check-runs*) s=${{ep#*/commits/}}; serve "$FX/checks_${{s%%/*}}.json" ;;
  esac
  exit 0
fi
case "$1 $2" in
  "pr merge") case "$*" in *--auto*) exit 0 ;; esac
              [ -f "$FX/merge_fail" ] && exit 1; exit 0 ;;
  "pr view")  case "$*" in *headRefOid*) echo deadbeefcafe; exit 0 ;; esac
              [ -f "$FX/state_$3" ] && cat "$FX/state_$3" && exit 0; exit 1 ;;
  "pr close") [ -f "$FX/close_fail" ] && exit 1; exit 0 ;;
esac
exit 0
""")
    return bindir


def _reaped_merges(tmp_path: Path) -> list[str]:
    """Merge calls the reaper made: pinned to a head SHA, never `--auto`."""
    return [l for l in _log(tmp_path).splitlines()
            if "pr merge" in l and "--match-head-commit" in l]


def _closes(tmp_path: Path) -> list[str]:
    return [l for l in _log(tmp_path).splitlines() if "pr close" in l]


def _touched(tmp_path: Path, n: int) -> bool:
    """Any merge or close aimed at PR `n`."""
    return any(f" {n} " in l + " " for l in _log(tmp_path).splitlines()
               if ("pr merge" in l and "--auto" not in l) or "pr close" in l)


def _publish_and_reap(tmp_path, prs, **kw):
    work = _repo(tmp_path)
    _publish(work)
    bindir = _gh_reaper(tmp_path, prs, **kw)
    return _run(work, bindir)


def test_an_old_clean_green_measurements_only_pr_is_merged_pinned_to_its_head(tmp_path):
    """The #1713 shape that was still mergeable: auto-merge was queued and never fired."""
    r = _publish_and_reap(tmp_path, [_pr(11)])
    assert r.returncode == 0, r.stdout + r.stderr
    merges = _reaped_merges(tmp_path)
    assert len(merges) == 1 and " 11 " in merges[0] + " ", (
        f"a stranded clean+green PR was left open, so `measurements/` lags.\n{_log(tmp_path)}")
    assert "--squash" in merges[0] and "--delete-branch" in merges[0]
    assert "--match-head-commit sha011" in merges[0], (
        "the merge is not pinned to the SHA whose checks were read: a push between "
        f"the read and the merge would land unverified content.\n{merges[0]}")


@pytest.mark.parametrize("checks", [
    ("gates=completed:success", "build-gates=in_progress:pending"),
    ("gates=completed:success", "build-gates=completed:failure"),
    (),
], ids=["a-check-pending", "a-check-failed", "no-checks-at-all-322"])
def test_a_clean_pr_whose_checks_are_not_all_green_is_not_merged(tmp_path, checks):
    """'clean' is also GitHub's word for a PR with NO checks (#322) -- on a `main` that deploys."""
    # the green twin proves the same run merges a green PR, so the refusal is not vacuous
    r = _publish_and_reap(tmp_path, [_pr(12, checks=checks), _pr(13)])
    assert r.returncode == 0, r.stdout + r.stderr
    merges = _reaped_merges(tmp_path)
    assert len(merges) == 1 and " 13 " in merges[0] + " ", (
        f"merged PR 12 without every check green, or failed to merge its green twin.\n{_log(tmp_path)}")


def test_an_old_dirty_pr_is_closed_with_a_comment_that_says_where_it_went(tmp_path):
    """#1713 and #1715 after #1720 rewrote their files: a queued auto-merge never fires on a conflict."""
    r = _publish_and_reap(tmp_path, [_pr(14, mstate="dirty")])
    assert r.returncode == 0, r.stdout + r.stderr
    closes = _closes(tmp_path)
    assert len(closes) == 1 and " 14 " in closes[0] + " ", (
        f"a conflicted measurement PR stays open forever.\n{_log(tmp_path)}")
    assert "--comment" in closes[0] and "refs/pull/14/head" in closes[0], (
        "closing without saying why or where the content is recoverable erases history")
    assert not _reaped_merges(tmp_path), "a dirty PR was sent to merge"


def test_a_pr_younger_than_the_threshold_is_left_to_its_own_auto_merge(tmp_path):
    """Control: the same PR, only younger. A fresh PR is still waiting for its checks."""
    r = _publish_and_reap(tmp_path, [_pr(15, age=10), _pr(16, age=10, mstate="dirty"),
                                     _pr(17, age=90)])
    assert r.returncode == 0, r.stdout + r.stderr
    assert [m for m in _reaped_merges(tmp_path) if " 15 " in m + " "] == [], (
        "merged a PR younger than 60 minutes, racing its own auto-merge")
    assert not [c for c in _closes(tmp_path) if " 16 " in c + " "], (
        "closed a young PR that may simply not have been mergeable yet")
    assert len(_reaped_merges(tmp_path)) == 1 and " 17 " in _reaped_merges(tmp_path)[0] + " ", (
        "the 90-minute-old twin was not reaped, so the age refusals above prove nothing")


@pytest.mark.parametrize("files", [
    ("measurements/a.json", "src/astro_ai/x.py"),
    ("measurements/../src/x.py",),
    ("measurements/a.json", {"filename": "measurements/b.json",
                             "previous_filename": "src/astro_ai/x.py"}),
    ("README.md",),
], ids=["a-src-file", "dotdot-escape", "rename-out-of-src", "outside-prefix"])
def test_a_pr_that_touches_anything_outside_measurements_is_never_reaped(tmp_path, files):
    """`measurements/**` skips the suite and every gate; a diff beyond it was never gated.

    Neither merge nor close: a PR that is not provably measurements-only is not
    this script's to dispose of. The `dirty` copy covers the close path too.
    """
    prs = [_pr(20, files=files), _pr(21, files=files, mstate="dirty"), _pr(22)]
    r = _publish_and_reap(tmp_path, prs)
    assert r.returncode == 0, r.stdout + r.stderr
    assert not _touched(tmp_path, 20) and not _touched(tmp_path, 21), (
        f"reaped a PR whose diff leaves measurements/ ({files}).\n{_log(tmp_path)}")
    assert len(_reaped_merges(tmp_path)) == 1 and " 22 " in _reaped_merges(tmp_path)[0] + " ", (
        "the measurements-only twin was not reaped, so the refusal proves nothing")


@pytest.mark.parametrize("flaw", ["unreadable", "empty"])
def test_a_diff_it_cannot_read_is_left_alone(tmp_path, flaw):
    """Fail closed: not being able to prove 'measurements only' is not a pass."""
    pr = (_pr(23, files_readable=False) if flaw == "unreadable" else _pr(23, files=()))
    r = _publish_and_reap(tmp_path, [pr, _pr(24)])
    assert r.returncode == 0, r.stdout + r.stderr
    assert not _touched(tmp_path, 23), f"reaped a PR whose file list was {flaw}"
    assert len(_reaped_merges(tmp_path)) == 1 and " 24 " in _reaped_merges(tmp_path)[0] + " "


@pytest.mark.parametrize("kw", [
    dict(author="github-actions[bot]"),
    dict(author="app/shubhagya-publisher"),     # the `gh pr list` spelling, NOT the REST one
    dict(author="some-human"),
    dict(repo="evil/astro-ai"),
    dict(ref="issue/1719-x"),
    dict(ref="measurements/777-1"),             # this run's own branch
], ids=["actions-bot", "cli-author-spelling", "human", "fork", "not-a-measurement-branch",
        "this-runs-own-branch"])
def test_only_the_publishers_own_same_repo_measurement_prs_are_candidates(tmp_path, kw):
    """The publisher token must not be spent merging or closing someone else's PR."""
    r = _publish_and_reap(tmp_path, [_pr(30, **kw), _pr(31, **kw, mstate="dirty"), _pr(32)])
    assert r.returncode == 0, r.stdout + r.stderr
    assert not _touched(tmp_path, 30) and not _touched(tmp_path, 31), (
        f"reaped a PR that is not the publisher's own ({kw}).\n{_log(tmp_path)}")
    assert len(_reaped_merges(tmp_path)) == 1 and " 32 " in _reaped_merges(tmp_path)[0] + " "


@pytest.mark.parametrize("mstate", ["blocked", "unknown", "unstable", "behind", "has_hooks"])
def test_only_clean_merges_and_only_dirty_closes(tmp_path, mstate):
    """Blocked may mean a required check is failing or a review is missing: not ours to close."""
    r = _publish_and_reap(tmp_path, [_pr(40, mstate=mstate), _pr(41)])
    assert r.returncode == 0, r.stdout + r.stderr
    assert not _touched(tmp_path, 40), f"acted on a PR in mergeable_state '{mstate}'"
    assert not _closes(tmp_path), f"closed something that was not `dirty` ({mstate})"
    assert len(_reaped_merges(tmp_path)) == 1 and " 41 " in _reaped_merges(tmp_path)[0] + " "


def test_a_draft_is_left_alone(tmp_path):
    r = _publish_and_reap(tmp_path, [_pr(42, draft=True), _pr(43, draft=True, mstate="dirty")])
    assert r.returncode == 0, r.stdout + r.stderr
    assert not _touched(tmp_path, 42) and not _touched(tmp_path, 43)


def test_it_reaps_at_most_five_per_run(tmp_path):
    """A backlog must not turn one publish into a long run of merges."""
    r = _publish_and_reap(tmp_path, [_pr(50 + i) for i in range(7)])
    assert r.returncode == 0, r.stdout + r.stderr
    assert len(_reaped_merges(tmp_path)) == 5


def test_the_reaper_also_runs_when_there_is_nothing_to_publish(tmp_path):
    """The stall happened exactly when publishes stopped producing PRs: no early exit may skip it."""
    work = _repo(tmp_path)                       # no change staged
    bindir = _gh_reaper(tmp_path, [_pr(60)])
    r = _run(work, bindir)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "nothing to publish" in r.stdout
    assert len(_reaped_merges(tmp_path)) == 1, (
        "the `nothing to publish` exit skips the reaper, so a stranded PR waits for a "
        "publish that has something to say")


def test_a_refused_merge_that_actually_landed_is_not_a_failure(tmp_path):
    """auto-merge can land the PR between the reaper's read and its merge."""
    r = _publish_and_reap(tmp_path, [_pr(70)], merge_fail=True, state_after_refusal="MERGED")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "had already merged" in r.stdout and "::warning::reaper: merge of #70" not in r.stdout


def test_a_refused_merge_that_is_still_open_warns_and_the_publish_goes_on(tmp_path):
    work = _repo(tmp_path)
    _publish(work)
    bindir = _gh_reaper(tmp_path, [_pr(71)], merge_fail=True, state_after_refusal="OPEN")
    r = _run(work, bindir)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "::warning::reaper: merge of #71 was refused" in r.stdout
    assert "gh pr create" in _log(tmp_path), "the refusal stopped the publish itself"


def test_a_close_that_fails_warns_and_the_publish_goes_on(tmp_path):
    r = _publish_and_reap(tmp_path, [_pr(72, mstate="dirty")], close_fail=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "could not close #72" in r.stdout
    assert "gh pr create" in _log(tmp_path)


def test_a_reaper_that_cannot_reach_github_never_fails_the_publish(tmp_path):
    """Exit 1 means "could not publish". A reaper outage must not become a red loop."""
    work = _repo(tmp_path)
    _publish(work)
    bindir = _gh_reaper(tmp_path, [_pr(80)], api_fail=True)
    r = _run(work, bindir)
    assert r.returncode == 0, (
        f"a reaper failure turned a good publish red:\n{r.stdout}\n{r.stderr}")
    assert "gh pr create" in _log(tmp_path), "the reaper's failure cost the publish its PR"
    assert not _reaped_merges(tmp_path) and not _closes(tmp_path)
    assert "reaper: could not list open PRs" in r.stdout
