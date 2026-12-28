"""An agent run that wrote nothing is red, and claude_args opens with a flag (2026-12-28).

docs/decisions/2026-12-28-reviews-that-write-nothing.md. tests/test_agent_left_nothing.py."""

_SYNC = ".github/workflows/agent-sync.yml"
_LEFT = "scripts/agent_left_nothing.py"
_EACH = "test_each_run_checks_its_own_agents_file"
_DUE = "test_a_midweek_run_sets_this_weeks_goals_only_when_it_has_none"

MUTATIONS = [
    ("silent run: a comment opens claude_args again, hiding every flag", ".github/workflows/agent-design.yml",
     "          claude_args: |\n            --permission-mode default\n",
     "          claude_args: |\n            # why\n            --permission-mode default\n",
     "test_every_claude_steps_arguments_open_with_a_flag"),
    ("silent run: a missing file passes", _LEFT,
     '{refused(a.log)})")\n    return 1', '{refused(a.log)})")\n    return 0',
     "test_a_written_file_passes_and_an_empty_or_missing_one_fails"),
    ("silent run: an empty file counts as written", _LEFT,
     '.read_text(errors="replace").strip())]', '.exists())]',
     "test_a_written_file_passes_and_an_empty_or_missing_one_fails"),
    ("silent run: the refused command is printed in a public log", _LEFT,
     'names[f"{name} ({words[0]})" if words and words[0] in PROGRAMS else name] += 1',
     'names[f"{name} {d.get(\'tool_input\')}"] += 1',
     "test_it_names_what_was_refused_and_never_prints_the_command"),
    ("silent run: any first word is printed, a secret included", _LEFT,
     "if words and words[0] in PROGRAMS else name]", "if words else name]",
     "test_it_names_what_was_refused_and_never_prints_the_command"),
    ("silent run: a log with no list of refusals reads as none refused", _LEFT,
     't["permission_denials"] or []', 't.get("permission_denials") or []',
     "test_a_log_it_cannot_read_still_fails_the_run"),
    ("silent run: chief's own rules forbid the goals the run asks for", ".claude/agents/chief.md",
     "so write `/tmp/weekly-goals.md` for it", "but write no goals files",
     "test_chiefs_own_rules_agree_with_the_run_on_a_week_with_no_goals"),
    ("silent run: the review is not checked", _SYNC,
     '          python3 scripts/agent_left_nothing.py --log "$LOG" "${files[@]}"\n', "          true\n", _EACH),
    ("silent run: a Sunday review may leave the goals out", _SYNC,
     '          [ "$GOALS_FOR" = none ] || files+=(/tmp/weekly-goals.md)\n', "",
     "test_a_review_that_sets_goals_must_write_them"),
    ("silent run: a week with no goals waits for Sunday", _SYNC,
     'goals_for=${ASKED:-$(python3 scripts/growth_split.py --repo "$GH_REPO" --goals-due || echo none)}',
     "goals_for=${ASKED:-none}", _DUE),
    ("silent run: goals that could not be read are set again", "scripts/growth_split.py",
     "            due = False\n", "            due = True\n", "test_goals_are_due_only_when_the_week_has_none"),
    ("silent run: every midweek run replaces the week's goals", "scripts/growth_split.py",
     '            due = not read_goals(gh, a.repo, now)["current"]\n', "            due = True\n",
     "test_goals_are_due_only_when_the_week_has_none"),
]
