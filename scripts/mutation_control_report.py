"""#1668: name the failing tests when the mutation harness CONTROL row is not MISSED.

The control row applies a no-op edit and runs the FULL suite in the sandbox; it passes only when
that suite is green. `_probe` used to discard the pytest output, so a red control said "the suite
is red" and nothing about which test -- two pr-gates failures on 2026-12-02 (main 6d7b67e, PR
#1667) could not be diagnosed from their logs. This only REPORTS; it never retries or relaxes
the control.
"""
from __future__ import annotations

import re

_FAILED_LINE = re.compile(r"^(FAILED|ERROR) ")
_MAX_FAILED = 40
_STDOUT_TAIL = 25
_STDERR_TAIL = 10


def control_failure_report(stdout: str, stderr: str) -> str:
    """The failing test ids, then the tails of stdout and stderr. Never raises."""
    try:
        out = stdout if isinstance(stdout, str) else ""
        err = stderr if isinstance(stderr, str) else ""
        if not out.strip():
            return "(no pytest output captured)"
        out_lines = out.splitlines()
        failed = [ln for ln in out_lines if _FAILED_LINE.match(ln)]
        parts: list[str] = []
        if failed:
            parts.extend(failed[:_MAX_FAILED])
            if len(failed) > _MAX_FAILED:
                parts.append(f"... {len(failed) - _MAX_FAILED} more FAILED/ERROR line(s) not shown")
        parts.append("--- last pytest stdout lines ---")
        parts.extend(out_lines[-_STDOUT_TAIL:])
        err_lines = err.splitlines()
        if err_lines:
            parts.append("--- last pytest stderr lines ---")
            parts.extend(err_lines[-_STDERR_TAIL:])
        return "\n".join(parts)
    except Exception as exc:  # noqa: BLE001 -- a diagnostic must never mask the verdict
        return f"(control report failed: {type(exc).__name__})"
