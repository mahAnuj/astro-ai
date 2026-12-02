"""#1662: the collector's evidence pass, hardened. One area file, a literal list. Every row
names the test (tests/test_collect_loop_evidence.py) that must go red when the guard is
removed. Findings: a non-JSON body (`json.JSONDecodeError` is a ValueError, not an ApiError)
aborted the whole collection; unsettled PRs starved the backfill under a newest-first order;
the validator let a merger stand beside a null merge commit."""

C = "scripts/collect_loop_measurements.py"

MUTATIONS = [
    ("#1662: a non-JSON pulls/{n} body is no longer a failed read, so one bad PR aborts the collection",
     C,
     "    except (ApiError, ValueError):      # a non-JSON body is a failed read, not a crash (#1662)",
     "    except ApiError:      # a non-JSON body is a failed read, not a crash (#1662)",
     "test_a_non_json_pulls_read_returns_nothing_not_a_crash"),
    ("#1662: a non-JSON comments or verify body is no longer a failed read, so the group read aborts the collection",
     C,
     "    except (ApiError, ValueError):      # JSONDecodeError is a ValueError (#1662)",
     "    except ApiError:      # JSONDecodeError is a ValueError (#1662)",
     "test_a_non_json_comments_read_leaves_the_comment_group_absent_never_null"),
    ("#1662: PRs already read once are no longer sorted behind unread ones, so unsettled PRs starve the backfill",
     C,
     "key=lambda pr: (not touched(pr), newest(pr), pr), reverse=True)",
     "key=lambda pr: (newest(pr), pr), reverse=True)",
     "test_unsettled_prs_do_not_starve_the_backfill"),
    ("#1662: the validator no longer refuses a merger beside an explicit null merge commit",
     C,
     '        errs.append(f"{where} merged_by/merge_via is set without a merge commit")',
     "        pass",
     "test_merged_by_or_via_without_a_merge_commit_is_refused"),
]
