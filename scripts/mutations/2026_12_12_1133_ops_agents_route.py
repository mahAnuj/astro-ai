"""#1133 slice 5, route half: the Agents tab's reads and the `?grp=` parameter. Each row names the
test in tests/test_ops_agents_route.py that must go red."""

_R = "src/astro_ai/routes/admin.py"
_READ = ('        loop_doc = await asyncio.to_thread(ops_data._fetch, "loop.json")\n'
         '        lessons_doc = await asyncio.to_thread(ops_data._fetch, "lessons.json")\n')

MUTATIONS = [
    ("#1133 agents route: the scorecards are computed on every tab, not the Agents tab alone",
     _R, '    agents_tab = None\n    if tab == "agents":\n', "    agents_tab = None\n    if True:\n",
     "test_the_other_six_tabs_do_not_compute_or_read_the_new_file"),
    ("#1133 agents route: lessons.json is read on every tab, ahead of the tab guard",
     _R, '    agents_tab = None\n    if tab == "agents":\n' + _READ,
     '    agents_tab = None\n    lessons_doc = await asyncio.to_thread(ops_data._fetch, "lessons.json")\n'
     '    if tab == "agents":\n        loop_doc = await asyncio.to_thread(ops_data._fetch, "loop.json")\n',
     "test_the_other_six_tabs_do_not_compute_or_read_the_new_file"),
    ("#1133 agents route: the scorecards read the snapshot's stripped loop copy, not the raw file",
     _R, '        loop_doc = await asyncio.to_thread(ops_data._fetch, "loop.json")\n        lessons_doc',
     '        loop_doc = ops["loop"]\n        lessons_doc',
     "test_real_files_reach_the_template_as_the_agents_tab_key"),
    ("#1133 agents route: the raw ?grp= is not handed to the build, so the chip never filters",
     _R, "ops_agents.build(ops, agents_now, loop_doc, lessons_doc, grp=grp)",
     'ops_agents.build(ops, agents_now, loop_doc, lessons_doc, grp="all")',
     "test_the_group_is_picked_not_echoed"),
    ("#1133 agents route: ?grp= is an int, so a mistyped one 422s the control room",
     _R, 'wf: str = \"\", grp: str = \"\", sub: str = \"\") -> HTMLResponse:',
     'wf: str = \"\", grp: int = 0, sub: str = \"\") -> HTMLResponse:',
     "test_an_unknown_grp_or_window_is_200_never_a_422"),
    ("#1133 agents route: lessons.json is not among the files that locate measurements/",
     "src/astro_ai/ops_data.py",
     '"workflow-runs.json", "lessons.json", "gate_failures.json", "llm-usage.json")',
     '"workflow-runs.json", "gate_failures.json", "llm-usage.json")',
     "test_the_new_file_is_in_the_files_that_find_the_measurements_dir"),
]
