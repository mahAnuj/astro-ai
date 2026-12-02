"""#1518 slice 2: every `git diff --name-only` that a gate reads must pass --no-renames.

With rename detection on, `--name-only` lists only the NEW name of a moved file, so a gate
keyed on the old path never fires (#739 fixed this for the workflow-permission gate). Each
test builds a real throwaway repo, moves the file, and asks the script under test what it
saw -- they reimplement none of the script's logic.
"""

from __future__ import annotations

import ast
import importlib.util
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-c", "user.email=t@t", "-c", "user.name=t", "-c", "commit.gpgsign=false", *args],
        cwd=repo, check=True, capture_output=True, text=True).stdout


def _repo(tmp_path: Path, files: dict[str, str]) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    for rel, text in files.items():
        (repo / rel).parent.mkdir(parents=True, exist_ok=True)
        (repo / rel).write_text(text)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "base")
    _git(repo, "branch", "base")
    return repo


def _load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_mutation_harness_scoper_sees_both_sides_of_a_rename(tmp_path):
    # The harness cannot be imported (importing it starts the sweep), so lift the two
    # names out of its source and run them against a real repo.
    src = (ROOT / "scripts" / "mutate_behaviour_suite.py").read_text()
    wanted = {"_ALWAYS_FULL", "_changed_files"}
    nodes = [n for n in ast.parse(src).body
             if (isinstance(n, ast.FunctionDef) and n.name in wanted)
             or (isinstance(n, ast.Assign) and any(getattr(t, "id", "") in wanted for t in n.targets))]
    assert {getattr(n, "name", None) or n.targets[0].id for n in nodes} == wanted
    repo = _repo(tmp_path, {"scripts/mutate_behaviour_suite.py": "x = 1\n" * 50})
    _git(repo, "mv", "scripts/mutate_behaviour_suite.py", "scripts/mutate_moved.py")
    _git(repo, "commit", "-q", "-m", "rename")
    ns = {"subprocess": subprocess, "ROOT": repo}
    exec(compile(ast.Module(nodes, []), "harness", "exec"), ns)  # noqa: S102
    result = ns["_changed_files"]("base")
    # None means the helper swallowed an error; that would pass a bare `in` check on nothing
    assert isinstance(result, list)
    assert "scripts/mutate_behaviour_suite.py" in result
    assert set(result) & set(ns["_ALWAYS_FULL"])


def test_eval_prompts_sees_the_old_name_of_a_renamed_prompt(tmp_path, monkeypatch):
    ep = _load("ep_norenames", "scripts/eval_prompts.py")
    repo = _repo(tmp_path, {"src/astro_ai/prompts/ask.txt": "ask rules\n" * 20})
    _git(repo, "mv", "src/astro_ai/prompts/ask.txt", "src/astro_ai/prompts/ask_renamed.txt")
    _git(repo, "commit", "-q", "-m", "rename")
    monkeypatch.setattr(ep, "ROOT", repo)
    assert ep.changed_prompts("base") == sorted({"ask", "ask_renamed", *ep.OVERLAYS})


def test_the_relaxation_gate_sees_both_sides_of_a_rename(tmp_path, monkeypatch, capsys):
    vnr = _load("vnr_norenames", "scripts/verify_no_relaxation.py")
    body = "# stand-in detector\n" * 30
    repo = _repo(tmp_path, {"scripts/verify_no_relaxation.py": body, "a.txt": "one\n"})
    _git(repo, "mv", "scripts/verify_no_relaxation.py", "scripts/vnr_moved.py")
    (repo / "a.txt").write_text("two\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "rename the detector and edit another file")
    monkeypatch.chdir(repo)  # the gate's git() has no cwd
    vnr.main(["x", "--base", "base"])  # rc is not asserted: REQUIRED_SUBSTRINGS is red in any temp repo
    out = capsys.readouterr().out
    # rule 7 only fires if the OLD path is listed as changed, i.e. the rename was split
    assert "is edited alongside" in out
