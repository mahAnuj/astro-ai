"""2026-12-23: only an independent QA round's PASS, relayed by the publisher App, merges."""

MUTATIONS = [
    ("agent-merge: a claude[bot] PASS merges again (a writer approves itself)",
     ".github/workflows/agent-merge.yml",
     '                         --jq ".[] | select(.user.login == \\"shubhagya-publisher[bot]\\" or .user.login == \\"$REPO_OWNER\\")',
     '                         --jq ".[] | select(.user.login == \\"claude[bot]\\" or .user.login == \\"$REPO_OWNER\\")',
     "test_a_pass_from_anyone_but_the_publisher_app_or_owner_does_not_merge"),
    ("relay: a PASS written before this round began is re-stamped",
     "scripts/relay_qa_pass.py",
     '             if _names_head(c, head) and (c.get("created_at") or "") >= since]',
     '             if _names_head(c, head)]',
     "test_nothing_else_is_relayed"),
    ("relay: the same head is relayed twice",
     "scripts/relay_qa_pass.py",
     "    if any(_names_head(c, head) for c in by(RELAYER)):",
     "    if False:",
     "test_it_never_relays_twice_for_one_head"),
    ("relay: a lost label is not restored",
     "scripts/relay_qa_pass.py",
     '            gh(["pr", "edit", pr, "--repo", repo, "--add-label", "qa-pass"], fallback)',
     "            pass",
     "test_a_failed_add_restores_the_label_with_the_fallback_token"),
]
