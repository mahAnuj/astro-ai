"""/.well-known/poppy.json, the file a personal agent reads. tests/test_poppy_json.py."""

_S = "src/astro_ai/routes/seo.py"

MUTATIONS = [
    ("poppy.json: the file moves off the address the protocol reads",
     _S, '@router.get("/.well-known/poppy.json"', '@router.get("/poppy.json"',
     "test_the_file_is_json_at_the_address_the_protocol_reads"),
    ("poppy.json: it promises a browser session the site does not have",
     _S, '        "web": {},', '        "web": {"browser_session_endpoint": f"{_site_url()}/agent"},',
     "test_it_names_the_site_and_lists_only_ordinary_browsing"),
]
