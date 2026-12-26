"""An independent QA round's PASS is re-posted as the publisher App (scripts/relay_qa_pass.py).

agent-merge stopped taking a PASS from `claude[bot]` on 2026-12-23, because every
agent step, the writer cycle included, acts as `claude[bot]`.
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("rqp", ROOT / "scripts" / "relay_qa_pass.py")
rqp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rqp)

REPO = "o/r"
HEAD = "a" * 40
OLD = "b" * 40
SINCE = "2026-12-23T08:00:00Z"
MINE = {"https://x/c/1"}   # the verdict URLs this runner's review wrote


def verdict(sha=HEAD, who="claude[bot]", at="2026-12-23T08:30:00Z", word="PASS", url="https://x/c/1"):
    return {"user": {"login": who}, "created_at": at, "html_url": url,
            "body": f"QA: {word} — verified at `{sha}`\nDetails."}


class Gh:
    def __init__(self, comments=(), labels=("qa-pass",), state="open", add_fails_as_app=False):
        self.pr = {"state": state, "head": {"sha": HEAD},
                   "labels": [{"name": l} for l in labels]}
        self.comments, self.calls, self.add_fails_as_app = list(comments), [], add_fails_as_app

    def __call__(self, args, token=None):
        self.calls.append((args, token))
        if self.add_fails_as_app and args[:2] == ["pr", "edit"] and args[-2] == "--add-label" and token is None:
            raise RuntimeError("HTTP 403")
        if args[0] == "api" and args[-1] == f"repos/{REPO}/pulls/7":
            return json.dumps(self.pr)
        if args[0] == "api" and "comments" in args[-1]:
            assert "--paginate" in args and "--slurp" in args
            return json.dumps([self.comments])
        if args[:2] in (["pr", "comment"], ["pr", "edit"]):
            return ""
        raise AssertionError(args)

    def writes(self):
        return [(a, t) for a, t in self.calls if a[:2] in (["pr", "comment"], ["pr", "edit"])]


def test_a_fresh_pass_on_the_head_is_relayed_with_its_first_line_verbatim():
    gh = Gh(comments=[verdict()])
    d = rqp.decide(gh, REPO, 7, SINCE, MINE)
    assert d["action"] == "relay"
    rqp.relay(gh, REPO, d, "https://run", "FB")
    comment = gh.writes()[0][0]
    body = comment[comment.index("--body") + 1]
    assert body.split("\n")[0] == f"QA: PASS — verified at `{HEAD}`"
    # agent-merge's own test: first line names the full head
    assert HEAD in body.split("\n")[0]


def test_the_label_is_reapplied_to_start_agent_merge():
    gh = Gh(comments=[verdict()])
    rqp.relay(gh, REPO, rqp.decide(gh, REPO, 7, SINCE, MINE), "", None)
    edits = [a for a, _ in gh.writes() if a[:2] == ["pr", "edit"]]
    assert edits[0][-2:] == ["--remove-label", "qa-pass"]
    assert edits[1][-2:] == ["--add-label", "qa-pass"]


def test_a_failed_add_restores_the_label_with_the_fallback_token():
    gh = Gh(comments=[verdict()], add_fails_as_app=True)
    notes = rqp.relay(gh, REPO, rqp.decide(gh, REPO, 7, SINCE, MINE), "", "FB")
    assert any("restored" in n for n in notes)
    assert (["pr", "edit", "7", "--repo", REPO, "--add-label", "qa-pass"], "FB") in gh.calls


@pytest.mark.parametrize("c, why", [
    (verdict(at="2026-12-23T07:59:59Z"), "since"),          # before this round began
    (verdict(sha=OLD), "since"),                             # an earlier head
    (verdict(who="someone"), "since"),                       # not the agent
    (verdict(who="mahAnuj"), "since"),                       # the owner's own verdict needs no relay
    (verdict(word="FAIL"), "since"),                         # a FAIL is never relayed
])
def test_nothing_else_is_relayed(c, why):
    d = rqp.decide(Gh(comments=[c]), REPO, 7, SINCE, MINE)
    assert d["action"] == "none" and why in d["why"]


def test_a_pr_that_is_not_open_is_never_relayed():
    d = rqp.decide(Gh(comments=[verdict()], state="closed"), REPO, 7, SINCE, MINE)
    assert d["action"] == "none" and "not open" in d["why"]


def test_it_never_relays_twice_for_one_head():
    d = rqp.decide(Gh(comments=[verdict(), verdict(who=rqp.RELAYER)]), REPO, 7, SINCE, MINE)
    assert d["action"] == "none" and "already" in d["why"]


def test_no_label_reapplied_when_qa_fail_is_present():
    gh = Gh(comments=[verdict()], labels=("qa-pass", "qa-fail"))
    rqp.relay(gh, REPO, rqp.decide(gh, REPO, 7, SINCE, MINE), "", None)
    assert all(a[:2] != ["pr", "edit"] for a, _ in gh.writes())


def test_a_pass_another_runner_wrote_is_never_relayed():
    """QA FAIL on #2113: a writer cycle on another runner can post a claude[bot]
    PASS on the same PR while this round runs. Only this runner's log counts."""
    d = rqp.decide(Gh(comments=[verdict(url="https://x/c/99")]), REPO, 7, SINCE, MINE)
    assert d["action"] == "none" and "not one this run's review wrote" in d["why"]


def test_no_verdict_log_relays_nothing(monkeypatch, tmp_path):
    monkeypatch.setenv("GH_REPO", REPO)
    gh = Gh(comments=[verdict()])
    assert rqp.main(["x", "--since", SINCE, "--verdict-log", str(tmp_path / "none"), "--pr", "7"], gh) == 0
    assert gh.writes() == []


def test_main_relays_a_logged_pass(monkeypatch, tmp_path):
    monkeypatch.setenv("GH_REPO", REPO)
    log = tmp_path / "qa-verdicts.log"
    log.write_text("https://x/c/1\n")
    gh = Gh(comments=[verdict()])
    assert rqp.main(["x", "--since", SINCE, "--verdict-log", str(log), "--pr", "7"], gh) == 0
    assert gh.writes()[0][0][:2] == ["pr", "comment"]


def test_bad_since_is_refused(monkeypatch, tmp_path):
    monkeypatch.setenv("GH_REPO", REPO)
    assert rqp.main(["x", "--since", "yesterday", "--verdict-log", str(tmp_path / "l"), "--pr", "7"], Gh()) == 2


# ------------------------------------------------------------------ wiring

def _steps(name):
    wf = yaml.safe_load((ROOT / ".github" / "workflows" / name).read_text())
    return [s for j in wf["jobs"].values() for s in j["steps"]]


def test_agent_merge_takes_a_pass_from_the_publisher_app_not_claude_bot():
    text = (ROOT / ".github/workflows/agent-merge.yml").read_text()
    assert 'select(.user.login == \\"shubhagya-publisher[bot]\\" or .user.login == \\"$REPO_OWNER\\")' in text
    assert 'select(.user.login == \\"claude[bot]\\" or .user.login == \\"$REPO_OWNER\\")' not in text


def test_qa_on_green_reads_passes_the_same_way():
    text = (ROOT / ".github/workflows/qa-on-green.yml").read_text()
    assert 'select(.user.login == \\"shubhagya-publisher[bot]\\" or .user.login == \\"$owner\\")' in text


def _jobs(name):
    return yaml.safe_load((ROOT / ".github" / "workflows" / name).read_text())["jobs"]


def _assert_fresh_relay_job(jobs, writer, flag):
    relay = jobs["relay"]
    assert relay["needs"] == writer
    # no GITHUB_TOKEN power: a new job may widen nothing (verify_workflow_permissions)
    assert relay["permissions"] == {}
    assert "github.token" not in json.dumps(relay)
    assert "always()" in relay["if"] and f"needs.{writer}.outputs.qa_verdicts != ''" in relay["if"]
    steps = relay["steps"]
    co = steps[0]
    assert co["uses"].startswith("actions/checkout@")
    # the workflow's own commit, never the PR the review ran
    assert co["with"]["ref"] == "${{ github.sha }}"
    assert co["with"]["persist-credentials"] is False
    run = next(st for st in steps if "relay_qa_pass.py" in st.get("run", ""))
    assert "python3 -I scripts/relay_qa_pass.py" in run["run"] and flag in run["run"]
    # the log the relay reads is the one the printf wrote: a /dev/null in either place
    # leaves `mine` empty and every PASS silently unrelayed (#2118)
    LOG = '"$RUNNER_TEMP/qa-verdicts.log"'
    assert f"> {LOG}" in run["run"]
    assert f"--verdict-log {LOG}" in run["run"]
    assert "relay-token" in run["env"]["GH_TOKEN"]
    # only strings cross the job line: the verdict URLs and the start time
    assert run["env"]["VERDICTS"] == f"${{{{ needs.{writer}.outputs.qa_verdicts }}}}"
    assert run["env"]["SINCE"] == f"${{{{ needs.{writer}.outputs.qa_since }}}}"
    assert "QA_VERDICT_LOG" not in run["run"]
    # no publisher token in the job that ran the review
    assert "relay_qa_pass.py" not in json.dumps(jobs[writer])
    for st in jobs[writer]["steps"]:
        if "claude-code-action" in str(st.get("uses")):
            assert "PUBLISHER" not in json.dumps(st) and "relay-token" not in json.dumps(st)
    hand = next(st for st in jobs[writer]["steps"] if st.get("id") == "qa-handoff")
    assert "issuecomment-[0-9]+$" in hand["run"] and "grep -E" in hand["run"]
    agents = [i for i, st in enumerate(jobs[writer]["steps"]) if "claude-code-action" in str(st.get("uses"))]
    assert jobs[writer]["steps"].index(hand) > agents[-1]
    assert jobs[writer]["outputs"]["qa_verdicts"] == "${{ steps.qa-handoff.outputs.verdicts }}"


def test_agent_work_relays_only_for_a_dispatched_qa_round_after_the_agent():
    jobs = _jobs("agent-work.yml")
    _assert_fresh_relay_job(jobs, "cycle", '--pr "$PR"')
    assert "github.event.inputs.pr != ''" in jobs["relay"]["if"]
    hand = next(st for st in jobs["cycle"]["steps"] if st.get("id") == "qa-handoff")
    assert "github.event.inputs.pr != ''" in hand["if"]
    # this PR's comments only
    assert "pull/${PR}#issuecomment" in hand["run"]


def test_steward_relays_after_chief_and_before_the_clearance_is_carried():
    # The relay now runs after the steward job ends, so after the clearance:
    # chief_clear.qa_authors still takes chief's own claude[bot] PASS, and
    # agent-merge needs the relayed one. The handoff still precedes it.
    jobs = _jobs("agent-steward.yml")
    _assert_fresh_relay_job(jobs, "steward", "--all-open")
    names = [st.get("name") for st in jobs["steward"]["steps"]]
    assert names.index("Hand chief's cold review verdicts to the relay job") < names.index("Carry out chief's clearance ruling")


def test_the_verdict_log_is_set_only_where_an_independent_review_runs():
    for wf, step in (("agent-work.yml", "Note when the QA round began"),
                     ("agent-steward.yml", "Note when chief's step began")):
        s = next(x for x in _steps(wf) if x.get("name") == step)
        assert 'QA_VERDICT_LOG=$RUNNER_TEMP/qa-verdicts.log' in s["run"] and "GITHUB_ENV" in s["run"]
    work = next(x for x in _steps("agent-work.yml") if x.get("name") == "Note when the QA round began")
    assert "github.event.inputs.pr != ''" in work["if"]   # never for a writer cycle
