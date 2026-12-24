"""2026-12-24: the deploy gate, a slice that never closes its issue, and two gates that ran nowhere (#341, #447, #423)."""

_VP = ".github/workflows/verify-production.yml"
_CE = ".github/workflows/close-on-evidence.yml"

MUTATIONS = [
    ("verify-production: a superseded commit waits 12 minutes and goes red again", _VP,
     'if .status == "behind" then "contains"', 'if .status == "never" then "contains"',
     "test_a_later_deploy_that_contains_this_commit_is_live_proof"),
    ("verify-production: an app change still deploying is waved through as measurements", _VP,
     'all(.files[]; (.filename | startswith("measurements/"))',
     'any(.files[]; (.filename | startswith("measurements/"))',
     "test_anything_else_keeps_waiting_and_fails_closed"),
    ("verify-production: a file list cut at the API's cap counts as complete", _VP,
     ' and (.files | length) < 300', "",
     "test_anything_else_keeps_waiting_and_fails_closed"),
    ("verify-production: an unreadable comparison passes the deploy gate", _VP,
     '2>/dev/null || echo unread', '2>/dev/null || echo contains',
     "test_an_unreadable_comparison_is_never_a_pass"),
    ("verify-production: a measurements-only HEAD is handed to close-on-evidence", _VP,
     '          if [ "${DEPLOY_GATE:-}" = "same-app" ]; then verified="$DEPLOY_SHA"; fi',
     "          true",
     "test_the_verdict_names_a_commit_that_is_serving"),
    ("verify-production: the Hindi gate runs nowhere again (#423)", _VP,
     '        run: uv run python scripts/verify_hindi_surface.py --url "$SITE"', "        run: true",
     "test_every_verify_gate_runs_in_some_workflow"),
    ("verify-production: the Hindi gate runs with nothing installed and dies on its import", _VP,
     "        run: uv run python scripts/verify_hindi_surface.py", "        run: python3 scripts/verify_hindi_surface.py",
     "test_the_hindi_gate_runs_with_the_project_installed"),
    ("close-on-evidence: a partial slice closes its issue on a mention (#405)", _CE,
     "              partial/*)\n", "              never/*)\n",
     "test_a_partial_slice_that_mentions_closes_leaves_its_issue_open"),
    ("close-on-evidence: an issue/ fix that also says refs stops closing", _CE,
     "              partial/*)\n", "              *)\n",
     "test_a_whole_fix_that_also_says_refs_still_closes"),
    ("english surface: any changed title on a 503 is accepted", "scripts/verify_english_surface.py",
     '            and {was.get("title"), now.get("title")} <= DEGRADED_TITLES)', "            and True)",
     "test_the_two_no_reading_titles_are_one_surface_only_on_a_503"),
]
