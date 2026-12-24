"""2026-12-24: a merge closes no issue by its commit message, a refused merge says so (#975, #931, #391)."""

_WF = ".github/workflows/agent-merge.yml"

MUTATIONS = [
    ("agent-merge: a closing word in a commit message closes the issue at merge again", _WF,
     '          printf \'%s\' "$messages" | jq -Rrs ".[0:60000] | $keep_open" > /tmp/merge-body.txt',
     '          printf \'%s\' "$messages" | jq -Rrs ".[0:60000]" > /tmp/merge-body.txt',
     "test_no_closing_word_reaches_the_squash_commit"),
    ("agent-merge: a closing word in the title closes the issue at merge again", _WF,
     '"(.title | $keep_open) + ', '"(.title) + ',
     "test_no_closing_word_reaches_the_squash_commit"),
    ("agent-merge: an unreadable title merges under GitHub's default message", _WF,
     "          [ -s /tmp/merge-subject.txt ] || {", "          true || {",
     "test_an_unreadable_title_stops_before_the_merge"),
    ("agent-merge: any failed merge is waved through as a workflows refusal", _WF,
     "            if ! grep -qi 'without .workflows. permission' /tmp/merge.err; then exit 1; fi",
     "            true",
     "test_any_other_merge_failure_stays_red"),
    ("agent-merge: a refused merge says so again on every run", _WF,
     '            if [ "${told:-0}" -eq 0 ]; then', "            if true; then",
     "test_the_refusal_is_said_once_per_head"),
    ("agent-merge: a refused merge is followed by a production check as if it had landed", _WF,
     "      - name: Verify production after the merge\n"
     "        if: steps.boundary.outputs.ok == 'true' && steps.merge.outputs.merged == 'true'",
     "      - name: Verify production after the merge\n"
     "        if: steps.boundary.outputs.ok == 'true'",
     "test_a_merge_is_recorded_and_the_follow_ups_need_it"),
    ("agent-merge: a head GitHub refused is picked on every sweep and starves the PRs above it", _WF,
     '                if [ "${refused:-0}" -gt 0 ]; then', "                if false; then",
     "test_a_head_github_refused_is_skipped_for_the_next_one"),
    ("agent-merge: a gh that prints MERGEABLE and then fails is picked (#391)", _WF,
     '--json mergeable --jq .mergeable 2>/dev/null); then m=""; fi',
     "--json mergeable --jq .mergeable 2>/dev/null); then :; fi",
     "test_a_gh_that_prints_and_then_fails_is_unreadable"),
    ("agent-merge: a head SHA from a failing gh is checked as if it were read", _WF,
     '--json headRefOid --jq .headRefOid 2>/dev/null); then csha=""; fi',
     "--json headRefOid --jq .headRefOid 2>/dev/null); then :; fi",
     "test_a_head_that_prints_and_then_fails_is_not_checked"),
    ("agent-merge: a refused merge is announced as a merge again (#2151)", _WF,
     'did="merged"; [ "$MERGED" = true ] || did="GitHub refused"', 'did="merged"',
     "test_the_next_sweep_does_not_call_a_refusal_a_merge"),
    ("agent-merge: anyone's comment silences the refusal (#2151)", _WF,
     """            told=$(gh api --paginate "repos/$GH_REPO/issues/$PR_NUMBER/comments?per_page=100" \\
                     --jq ".[] | select(.user.login == \\"github-actions[bot]\\")""",
     """            told=$(gh api --paginate "repos/$GH_REPO/issues/$PR_NUMBER/comments?per_page=100" \\
                     --jq ".[]""",
     "test_an_outsiders_or_an_older_heads_comment_does_not_silence_the_refusal"),
]
