"""The request-indexing list asks for a not-indexed next-year /learn page first (#1571)."""

_F = "scripts/fetch_index_status.py"
_T = "test_request_indexing_asks_for_a_not_indexed_next_year_learn_page_before_stale_pages"

_T2 = "test_request_indexing_keeps_asking_for_the_current_year_and_the_next_on_new_year_day"

MUTATIONS = [
    ("index status: the year-successor rule is off",
     _F,
     'years = (this_year, this_year + 1)',
     'years = (this_year, this_year - 1)',
     _T),
    ("index status: ask-first pages are not lifted above stale ones",
     _F,
     'for r, why, _ in lifted + rest]',
     'for r, why, _ in rest + lifted]',
     _T),
    ("index status: ask-first pages are not capped to half the list",
     _F,
     '[:limit // 2]',
     '[:limit]',
     _T),
    ("index status: a /panchang date page counts as a successor",
     _F,
     'parts[0] == "learn" and re.search(rf',
     're.search(rf',
     _T),
    ("index status: the year match has no digit boundary",
     _F,
     'parts[0] == "learn" and re.search(rf"(?<!\\d){year}(?!\\d)"',
     'parts[0] == "learn" and re.search(rf"{year}"',
     _T),
    ("index status: a stale-only page is asked for first",
     _F,
     '            named = [y for y in years if _names_year(r["url"], y)]\n'
     '            if named:\n'
     '                reasons.append(f"names {\' and \'.join(map(str, named))}: ask before it has impressions")\n'
     '                ask_first = True\n',
     '        named = [y for y in years if _names_year(r["url"], y)]\n'
     '        if named:\n'
     '            reasons.append(f"names {\' and \'.join(map(str, named))}: ask before it has impressions")\n'
     '            ask_first = True\n',
     _T),
    # #2472: the current year counts too, and a dual-year slug is one reason line
    ("index status: the current year no longer counts as ask-first (#2472)",
     _F,
     'years = (this_year, this_year + 1)',
     'years = (this_year + 1,)',
     _T2),
    ("index status: a slug naming both years gets one reason line per year (#2472)",
     _F,
     '            if named:\n'
     '                reasons.append(f"names {\' and \'.join(map(str, named))}: ask before it has impressions")\n',
     '            for y in named:\n'
     '                reasons.append(f"names {y}: ask before it has impressions")\n'
     '            if named:\n',
     _T2),
]
