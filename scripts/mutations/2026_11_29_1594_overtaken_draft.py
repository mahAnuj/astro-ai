"""#1594: a draft whose owning issue is CLOSED is a printed note, not a stall. Exercised by
tests/test_stall_overtaken_draft.py. One area file, a literal list (test_mutation_tables.py
requires it)."""

MUTATIONS = [
    ("overtaken-draft: any non-OPEN issue state counts as closed (a merged or odd state hides a stall)",
     "scripts/detect_stalls.py",
     '    return isinstance(doc, dict) and doc.get("state") == "CLOSED"\n',
     '    return isinstance(doc, dict) and doc.get("state") != "OPEN"\n',
     "test_merged_or_other_state_is_not_closed"),
    ("overtaken-draft: an unreadable issue lookup answers closed (fails closed to silence)",
     "scripts/detect_stalls.py",
     '    except Exception:  # noqa: BLE001 - RuntimeError from gh, bad JSON: "could not tell", report the stall\n        return False\n',
     '    except Exception:  # noqa: BLE001 - RuntimeError from gh, bad JSON: "could not tell", report the stall\n        return True\n',
     "test_unreadable_state_keeps_the_stall"),
    ("overtaken-draft: the draft arm never suppresses (the #1594 defect, restored)",
     "scripts/detect_stalls.py",
     '            if issue is not None and issue_is_closed(issue):\n',
     '            if False:\n',
     "test_closed_owner_draft_is_not_a_stall"),
    ("overtaken-draft: the guard drops `issue is not None` (a branch with no issue triggers a lookup)",
     "scripts/detect_stalls.py",
     '            if issue is not None and issue_is_closed(issue):\n',
     '            if issue_is_closed(issue):\n',
     "test_no_branch_issue_makes_no_lookup"),
]
