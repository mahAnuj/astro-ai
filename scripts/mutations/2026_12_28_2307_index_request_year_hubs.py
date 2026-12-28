"""The request-indexing list names the yearly hubs outside /learn beside the /learn pages (#2307)."""

_F = "scripts/fetch_index_status.py"
_T = "test_request_indexing_lists_the_year_hubs_beside_19_learn_pages"
_YEAR = 're.search(rf"(?<!\\d){year}(?!\\d)", parts[1]) is not None)\n\n\ndef _is_hub'

MUTATIONS = [
    ("index status: the hub allowlist matches nothing",
     _F,
     'parts[0] in YEAR_HUBS and',
     'False and',
     _T),
    ("index status: the hub year match has no digit boundary",
     _F,
     _YEAR,
     're.search(rf"{year}", parts[1]) is not None)\n\n\ndef _is_hub',
     _T),
    ("index status: any two-segment path counts as a year hub",
     _F,
     'parts[0] in YEAR_HUBS and',
     'True and',
     _T),
    ("index status: a hub gets no tie-break over dated /learn pages",
     _F,
     '0 if (p[2] and _is_hub(p[0]["url"])) else 1',
     '1',
     _T),
    ("index status: the hub tie-break is inverted",
     _F,
     '0 if (p[2] and _is_hub(p[0]["url"])) else 1',
     '1 if (p[2] and _is_hub(p[0]["url"])) else 0',
     _T),
]
