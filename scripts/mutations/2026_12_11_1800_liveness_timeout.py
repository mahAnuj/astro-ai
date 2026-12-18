"""#1800 (2026-12-11): cycle_queue.run_gh has a 120s timeout that raises subprocess.TimeoutExpired,
which is not a RuntimeError or ValueError. Each row narrows one of dispatch_merge_sweep's two
`gh` catches back to those two, so a timed-out call escapes as a traceback instead of a warning.
tests/test_liveness.py."""

MUTATIONS = [
    ("liveness: a timed-out agent-merge runs read escapes instead of dispatching anyway",
     "scripts/liveness.py",
     '    except _GH_ERRORS as exc:\n        # Unreadable is not "a sweep is waiting"',
     '    except (RuntimeError, ValueError) as exc:\n        # Unreadable is not "a sweep is waiting"',
     "test_a_timed_out_runs_read_still_dispatches"),
    ("liveness: a timed-out dispatch escapes, losing the finding it was dispatched for",
     "scripts/liveness.py",
     '    except _GH_ERRORS as exc:\n        print(f"::warning::could not dispatch',
     '    except (RuntimeError, ValueError) as exc:\n        print(f"::warning::could not dispatch',
     "test_a_timed_out_dispatch_warns_and_still_reports_the_finding"),
]
