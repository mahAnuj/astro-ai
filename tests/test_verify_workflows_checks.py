"""`scripts/verify_workflows.py`: the three #317 hardening changes, on constructed text.

The gate's end-to-end proof is `scripts/mutate_verify_workflows.py` (planted
defects in a copy of the real tree). These cases pin the pure functions on
inputs built here, so they do not move when a real workflow is edited.
Near-misses are asserted CLEAN as carefully as defects are asserted caught:
a check that reds on prose is quietly disabled within a week.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "verify_workflows_under_test", ROOT / "scripts" / "verify_workflows.py")
vw = importlib.util.module_from_spec(_spec)
sys.modules["verify_workflows_under_test"] = vw
_spec.loader.exec_module(vw)


def _last_line(text: str) -> str:
    return vw.strip_shell_comments(text).splitlines()[-1]


def test_heredoc_apostrophe_does_not_desync_comment_stripping():
    # The issue's reproduction: a bare apostrophe in a heredoc body used to open
    # a quote that never closed, so the later whole-line comment survived.
    text = "cat <<EOF\nit is fine, but don't do it\nEOF\necho ok\n# steps.live.outputs.ok here\n"
    assert _last_line(text) == ""


def test_heredoc_variants_and_here_string():
    for opener in ("<<-EOF", "<<'EOF'", '<<"EOF"', "<<\\EOF"):
        text = f"cat {opener}\n\tdon't\nEOF\n# trailing comment\n"
        assert _last_line(text) == "", opener
    # `<<<` is a here-string, not a heredoc: it must not swallow what follows.
    text = "read x <<< \"a\"\necho 'it'\n# comment\n"
    assert _last_line(text) == ""


def test_heredoc_body_is_kept_verbatim_and_lines_preserved():
    text = "cat <<EOF\n${{ steps.x.outputs.y }}\nEOF\necho done\n"
    out = vw.strip_shell_comments(text)
    assert "${{ steps.x.outputs.y }}" in out
    assert out.count("\n") == text.count("\n")


def test_last_command_hazard_flags_only_a_final_bare_test_and():
    assert vw.last_command_hazard('echo work\n[ -n "$x" ] && echo skip\n') == 1
    assert vw.last_command_hazard('[ -n "$x" ] && echo skip\necho after\n') is None
    assert vw.last_command_hazard('echo work\n[ -n "$x" ] && echo skip || true\n') is None
    # A trailing comment line must not hide the defect.
    stripped = vw.strip_shell_comments('echo w\n[ -z "$n" ] && exit 0\n# note\n')
    assert vw.last_command_hazard(stripped) == 1


def _gnu(text: str) -> list[str]:
    return [tok for _, _, tok in vw.gnu_regex_calls(vw.strip_shell_comments(text))]


def test_gnu_regex_flags_bre_escapes_and_spares_the_near_misses():
    assert _gnu("grep -o '^issue/[0-9]\\+' f\n")
    assert _gnu("sed 's/a\\?b/X/' f\n")
    # ERE / PCRE / fixed-string flags make `\+` a literal plus.
    assert not _gnu("sed -E 's/a\\+b/X/' f\n")
    assert not _gnu("grep -P '\\+' f\n")
    # An escaped backslash then a plus is not a GNU escape.
    assert not _gnu("sed 's/\\\\+/X/' f\n")
    # Prose: a whole-line comment, a trailing comment, an echoed string.
    assert not _gnu("# GNU sed needs \\+\necho hi\n")
    assert not _gnu("echo hi # not \\+ here\n")
    assert not _gnu('echo "GNU sed needs \\+"\n')


# ---- #2038: edge cases in the last-command and gnu-regex checks ------------


def _hazard(text: str):
    return vw.last_command_hazard(vw.strip_shell_comments(text + "\n"))


def test_last_command_ignores_a_list_that_does_not_end_the_step():
    # The last command is `echo`, or the list is backgrounded (status 0).
    assert _hazard("[ x ] && y; echo done") is None
    assert _hazard("[ x ] && y &") is None
    assert _hazard("[ x ] && y & z") is None
    assert _hazard("[ x ] && y || true") is None


def test_last_command_reads_quotes_not_text_for_the_or():
    # `||` inside a quoted string is not an OR list.
    assert _hazard('[ x ] && echo "a || b"') == 0
    assert _hazard("[ x ] && echo 'a || b'") == 0
    assert _hazard('[ x ] && echo "a; b"') == 0
    assert _hazard("! [ x ] && y") == 0
    assert _hazard("! ! [ x ] && y") == 0


def test_last_command_still_flags_every_shape_it_flagged_before():
    for text in ("[ x ] && y;", "[ x ] && { a; b; }", "[ x ] && (a; b)",
                 "[ x ] && y 2>&1", "[ x ] && y | tee f", "[ x ] && echo y >&2",
                 "[ x ] && y &>/dev/null", "[ x ] && echo $(a; b)", "[ x ] && y )",
                 "[[ -n \"$x\" ]] && echo y", 'test -n "$x" && echo y', "[ x ] && y; # c"):
        assert _hazard(text) == 0, text
    # Deliberately stricter than before: the last list is the test list.
    assert _hazard("a; [ x ] && y") == 0
    assert _hazard("[ x ] && { a || b; }") == 0
    assert _hazard("echo w\n[ x ] && y") == 1


def test_last_command_heredoc_body_is_not_a_last_command():
    # The last line is the delimiter, so a `[ x ] && y` body line stays invisible
    # (a stated limit, not a claim): pin that it does not become a false hit.
    assert _hazard("cat <<EOF\n[ x ] && y\nEOF") is None
    # A `<<<` here-string in a stripped block: the last command is still read.
    assert _hazard('read v <<<"a # b"\n[ x ] && y') == 1
    assert _hazard('[ x ] && y <<<"a; b"') == 0


def test_gnu_regex_here_string_is_data_not_the_pattern():
    assert not _gnu('grep -q a <<<"x\\+"\n')
    assert not _gnu("grep -q a <<< 'x y\\+'\n")
    assert not _gnu('grep -q a <<<"x y\\+"\n')
    assert _gnu("grep 'a\\+' <<<\"x\"\n")
    assert _gnu("grep <<<\"x\" 'a\\+'\n")


def test_gnu_regex_sed_cluster_stops_at_in_place_flag():
    assert _gnu("sed -iE 's/a\\+/b/' f\n")          # in-place, suffix `E`: still BRE
    assert _gnu("sed -i.bak 's/a\\+/b/' f\n")
    assert not _gnu("sed -Ei 's/a\\+/b/' f\n")      # E comes before i: ERE
    assert not _gnu("sed -i -E 's/a\\+/b/' f\n")
    assert not _gnu("sed -nE 's/a\\+/b/p' f\n")
    assert not _gnu("grep -iE 'a\\+' f\n")          # grep -i is ignore-case, not in-place
