"""#2173: a mutation row whose test name is defined in several files runs only those files.

`scripts/mutate_behaviour_suite.py` cannot be imported (importing it starts the sweep), so this
lifts `_test_nodeid` out of its source and runs it against a throwaway tests tree.

Why it matters: 312 of 9,310 rows name a test defined in 2-7 files or as a class method (the per-festival
`test_the_row_carries_the_exact_new_english_copy` family). Those rows used to collect the whole
~500-file `tests/` directory, 18.6-19.2s a row against 2.4s for a row narrowed to its file, and the
slowest CI shard (37 of its 45 minutes) carried 39 of them.
"""
from __future__ import annotations

import ast
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
HARNESS = ROOT / "scripts" / "mutate_behaviour_suite.py"


def _nodeid_for(tree_root: pathlib.Path, sandbox: pathlib.Path):
    """`_test_nodeid` from the harness source, bound to `tree_root` as ROOT."""
    src = HARNESS.read_text()
    mod = ast.parse(src)
    keep = []
    for node in mod.body:
        if isinstance(node, ast.FunctionDef) and node.name == "_test_nodeid":
            keep.append(node)
        elif isinstance(node, ast.AnnAssign) and getattr(node.target, "id", "") == "_TEST_FILE_CACHE":
            keep.append(node)
    assert len(keep) == 2, "_test_nodeid and its cache must stay top-level in the harness"
    ns: dict = {"ROOT": tree_root, "re": re, "pathlib": pathlib}
    exec(compile(ast.Module(body=keep, type_ignores=[]), str(HARNESS), "exec"), ns)  # noqa: S102
    return lambda test: ns["_test_nodeid"](sandbox, test)


def _tree(base: pathlib.Path, files: dict[str, str]) -> pathlib.Path:
    for rel, body in files.items():
        p = base / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body)
    return base


def test_a_unique_name_is_narrowed_to_its_one_file(tmp_path):
    root = _tree(tmp_path / "repo", {
        "tests/test_a.py": "def test_only_here():\n    pass\n",
        "tests/test_b.py": "def test_elsewhere():\n    pass\n",
    })
    sb = _tree(tmp_path / "sb", {"tests/test_a.py": "", "tests/test_b.py": ""})
    args = _nodeid_for(root, sb)("test_only_here[param id]")
    assert args == [str(sb / "tests/test_a.py"), "-k", "test_only_here"]


def test_a_name_defined_in_several_files_is_narrowed_to_exactly_those_files(tmp_path):
    root = _tree(tmp_path / "repo", {
        "tests/test_a.py": "def test_row_copy():\n    pass\n",
        "tests/test_b.py": "def test_row_copy():\n    pass\n",
        "tests/test_c.py": "def test_unrelated():\n    pass\n",
        "tests/sub/test_d.py": "def test_row_copy():\n    pass\n",
    })
    sb = _tree(tmp_path / "sb", {"tests/test_a.py": "", "tests/test_b.py": "",
                                 "tests/test_c.py": "", "tests/sub/test_d.py": ""})
    args = _nodeid_for(root, sb)("test_row_copy")
    assert args[-2:] == ["-k", "test_row_copy"]
    assert sorted(args[:-2]) == sorted(str(sb / f) for f in
                                       ("tests/test_a.py", "tests/test_b.py", "tests/sub/test_d.py"))
    assert str(sb / "tests/test_c.py") not in args, "an unrelated file must not be collected"
    assert str(sb / "tests") not in args, "the whole directory is what this change removes"


def test_a_test_method_inside_a_class_is_narrowed_to_its_file(tmp_path):
    root = _tree(tmp_path / "repo", {
        "tests/test_a.py": "class TestX:\n    def test_method_only(self):\n        pass\n",
        "tests/test_b.py": "def test_other():\n    pass\n"})
    sb = _tree(tmp_path / "sb", {"tests/test_a.py": "", "tests/test_b.py": ""})
    assert _nodeid_for(root, sb)("test_method_only") == [str(sb / "tests/test_a.py"), "-k", "test_method_only"]


def test_a_name_defined_twice_in_one_file_is_listed_once(tmp_path):
    root = _tree(tmp_path / "repo", {
        "tests/test_a.py": "def test_dup():\n    pass\n\ndef test_dup():\n    pass\n"})
    sb = _tree(tmp_path / "sb", {"tests/test_a.py": ""})
    assert _nodeid_for(root, sb)("test_dup") == [str(sb / "tests/test_a.py"), "-k", "test_dup"]


def test_a_missing_name_or_missing_sandbox_file_falls_back_to_the_whole_directory(tmp_path):
    root = _tree(tmp_path / "repo", {"tests/test_a.py": "def test_x():\n    pass\n"})
    sb = _tree(tmp_path / "sb", {"tests/test_other.py": ""})
    nodeid = _nodeid_for(root, sb)
    assert nodeid("test_nobody_defines_this") == [str(sb / "tests"), "-k", "test_nobody_defines_this"]
    # defined in the tree, but the sandbox copy lacks the file: never a path that does not exist
    assert nodeid("test_x") == [str(sb / "tests"), "-k", "test_x"]


def test_the_committed_table_has_no_name_that_still_collects_the_whole_directory():
    """Every name a row names resolves to files; the whole-directory fallback is for a typo only.

    Reads the real tests/ tree, so the day a row names a test nobody defines this says so
    (the harness's own GUARD GONE check reports it at run time, but only inside a sweep).
    """
    defined = set()
    for f in (ROOT / "tests").rglob("test_*.py"):
        defined.update(re.findall(r"^\s*(?:async\s+)?def (test_\w+)\(", f.read_text(errors="replace"), re.M))
    names = set()
    areas = sorted((ROOT / "scripts" / "mutations").glob("*.py"))
    for f in areas:
        if f.name.startswith("_"):
            continue
        ns: dict = {}
        exec(compile(f.read_text(), str(f), "exec"), ns)  # noqa: S102 - a data-only table in this repo
        names.update(r[4].split("[", 1)[0] for r in ns["MUTATIONS"] if r[4] and r[4] != "_control")
    assert names, "no area tables read"
    missing = sorted(n for n in names if n not in defined)
    assert not missing, f"rows name tests nobody defines (they would collect the whole tests/ directory): {missing[:5]}"
