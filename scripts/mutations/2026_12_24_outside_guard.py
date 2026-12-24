"""2026-12-24: agent runs start only at the loop's own PRs, and read trusted accounts' comments."""

_OG = "scripts/outside_guard.py"

MUTATIONS = [
    ("outside guard: a PR from another repository starts a run", _OG,
     '.get("full_name") != repo:', '.get("full_name") == "":',
     "test_only_the_loops_own_prs_are_ours"),
    ("outside guard: any author's PR on a branch here starts a run", _OG,
     'if login not in LOOP_BOTS and login != repo.split("/", 1)[0]:', "if not login:",
     "test_only_the_loops_own_prs_are_ours"),
    ("outside guard: an unreadable PR counts as ours", _OG,
     'return UNREAD, f"PR #{number} could not be read"', 'return OURS, f"PR #{number} could not be read"',
     "test_an_unreadable_pr_is_not_ours"),
    ("outside guard: an account named like an App is trusted", _OG,
     'if kind == "Bot":', "if login in LOOP_BOTS:",
     "test_only_trusted_accounts_comments_are_printed_and_the_rest_are_counted"),
    ("outside guard: a person without write access is read", _OG,
     "self.seen[clean] = verdict == TRUSTED", "self.seen[clean] = True",
     "test_only_trusted_accounts_comments_are_printed_and_the_rest_are_counted"),
    ("outside guard: the hook lets every thread through", _OG,
     'if not all(who.trusted(c.get("user")) for c in found):', "if False:",
     "test_a_thread_an_outsider_wrote_on_is_not_read_raw"),
    ("outside guard: a thread the hook could not check is read raw", _OG,
     """        if found is None:
            return 2, f"Who wrote on""", """        if found is None:
            return 0, f"Who wrote on""",
     "test_a_target_it_cannot_name_or_check_is_not_read_raw"),
    ("dispatch carrier: an outside PR is queued or started", "scripts/dispatch_cycle.sh",
     'if [ "$kind" != issue ] && ! say=$(python3', 'if [ "$kind" = never ] && ! say=$(python3',
     "test_a_pr_from_outside_starts_nothing_whoever_ruled_it"),
    ("agent-work: the agent step runs before the origin check answers", ".github/workflows/agent-work.yml",
     '        run: python3 scripts/outside_guard.py pr "$PR"', '        run: python3 scripts/outside_guard.py pr "$PR" || true',
     "test_agent_work_asks_before_the_agent_step"),
    ("detect_stalls: the steward is handed an outside PR", "scripts/detect_stalls.py",
     'if pr.get("isCrossRepository") or (login', "if False and (login",
     "test_the_steward_is_never_handed_an_outside_pr"),
    ("outside guard: a branch without the script has every Bash call blocked", ".claude/settings.json",
     '[ ! -f \\"$f\\" ] || python3', "python3",
     "test_the_hook_acts_in_actions_only_and_is_wired"),
]
