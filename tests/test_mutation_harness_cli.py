"""#1555: `mutate_behaviour_suite.py -h` prints usage and exits 0; an unknown flag exits 2.

Before this, argv was only ever scanned for the three flags the harness knows, so `-h` (or a
typo) fell straight through to the ~55-minute sweep. The script has no `__main__` guard, so these
drive it as a subprocess, like tests/test_mutation_preflight.py.

EVERY call carries `--preflight-only`: if a guard is ever broken, the run falls into the ~1s anchor
pre-flight and exits, instead of starting a nested sweep that would hang this test for an hour.
"""

import pathlib
import re
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts/mutate_behaviour_suite.py"


def _run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(SCRIPT), *args],
                          capture_output=True, text=True, timeout=60)


@pytest.mark.parametrize("flag", ["-h", "--help"])
def test_help_prints_usage_and_exits_zero_before_the_preflight(flag):
    r = _run(flag, "--preflight-only")
    assert r.returncode == 0, f"{flag} did not exit 0:\n{r.stdout[-800:]}\n{r.stderr[-800:]}"
    for f in ("--preflight-only", "--changed-since", "--shard"):
        assert f in r.stdout, f"usage does not name {f}:\n{r.stdout}"
    assert "pre-flight" not in r.stdout, "help ran the anchor pre-flight first"


@pytest.mark.parametrize("args", [
    ["--bogus", "--preflight-only"],
    ["--shard=0/4", "--preflight-only"],
    ["--preflight-only", "--shard"],
])
def test_an_unknown_or_incomplete_flag_exits_two_with_usage_on_stderr(args):
    r = _run(*args)
    assert r.returncode == 2, f"{args} exited {r.returncode}:\n{r.stdout[-800:]}\n{r.stderr[-800:]}"
    assert "--changed-since" in r.stderr, f"no usage on stderr:\n{r.stderr}"
    assert "pre-flight" not in r.stdout, "an unknown flag still reached the anchor pre-flight"


def test_every_flag_the_harness_reads_is_in_the_help():
    """Drift guard: a flag added to the sys.argv checks but not to `_FLAGS` would be refused as
    unknown (exit 2); one added to `_FLAGS` alone would be advertised and ignored."""
    read = set()
    for line in SCRIPT.read_text().splitlines():
        if "sys.argv" in line and not line.lstrip().startswith("#"):
            read.update(re.findall(r'"(--[a-z][a-z-]*)"', line))
    assert {"--preflight-only", "--changed-since", "--shard"} <= read, read
    out = _run("--help", "--preflight-only").stdout
    missing = sorted(f for f in read if f not in out)
    assert not missing, f"read from argv but absent from the help: {missing}"
