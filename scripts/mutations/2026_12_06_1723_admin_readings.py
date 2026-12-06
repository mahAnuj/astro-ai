"""#1723 -- `/admin/readings`: one stored natal reading and its verdict, by birth data.

Each row re-breaks one property the route owes the owner, and names the test that must
go red. `old` occurs exactly once in its file (the two decorators differ by verb, and
the strings are anchored on the path).
"""

_ADMIN = "src/astro_ai/routes/admin.py"
_TEMPLATE = "src/astro_ai/templates/admin_readings.html"

MUTATIONS = [
    ("admin readings: the POST loses its auth dependency (birth data readable by anyone)",
     _ADMIN,
     '@router.post("/admin/readings", response_class=HTMLResponse, dependencies=[Depends(require_admin)])',
     '@router.post("/admin/readings", response_class=HTMLResponse)',
     "test_without_credentials_get_and_post_are_401"),
    ("admin readings: the name is dropped from the key (every name looks up the nameless blob)",
     _ADMIN,
     "details = BirthDetails(name=name.strip(), birth_date=birth_date,",
     'details = BirthDetails(name="", birth_date=birth_date,',
     "test_a_reading_written_by_the_public_path_is_found_by_the_admin_form"),
    ("admin readings: the name is dropped from the key (a different name finds the reading)",
     _ADMIN,
     "details = BirthDetails(name=name.strip(), birth_date=birth_date,",
     'details = BirthDetails(name="", birth_date=birth_date,',
     "test_the_name_is_part_of_the_key"),
    ("admin readings: the verdict counts the seeker's own name as a sign hit",
     _ADMIN,
     "check_natal_reading(text, n_sections=len(parts), name=details.name, lang=lang)",
     'check_natal_reading(text, n_sections=len(parts), name="", lang=lang)',
     "test_the_verdict_names_kinds_and_ignores_the_seekers_name"),
    ("admin readings: lang is not allow-listed (a raw component of the blob path)",
     _ADMIN,
     "    if (lang not in SUPPORTED_LANGS\n            or not (",
     "    if (False\n            or not (",
     "test_bad_input_degrades_never_422_or_5xx"),
    ("admin readings: the response is cacheable (a page of birth data and a reading)",
     _ADMIN,
     "    return _no_cdn_cache(templates.TemplateResponse(",
     "    return (lambda r: r)(templates.TemplateResponse(",
     "test_the_response_is_not_cacheable_or_indexable"),
    ("admin readings: the lookup goes through _durable_get (a probe poisons the miss memo)",
     _ADMIN,
     "    text = await asyncio.to_thread(storage.get, key)",
     '    text = await asyncio.to_thread(\n        __import__("astro_ai.routes.llm_support", fromlist=["_durable_get"])._durable_get, key)',
     "test_not_found_is_200_with_the_three_causes"),
    ("admin readings: the stored text is rendered unescaped (stored XSS via the seeker's name)",
     _TEMPLATE,
     "{{ body }}",
     "{{ body | safe }}",
     "test_stored_script_tag_is_escaped"),
    ("admin readings: a Hindi reading is given a pass/fail it cannot earn",
     _ADMIN,
     '"rated": lang == "en",',
     '"rated": True,',
     "test_hindi_is_not_rated"),
    ("admin readings: the form submits by GET (birth data into the access log and history)",
     _TEMPLATE,
     '<form method="post" action="/admin/readings"',
     '<form method="get" action="/admin/readings"',
     "test_no_birth_data_in_a_url"),
]
