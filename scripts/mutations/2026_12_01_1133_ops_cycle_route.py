"""#1133 slice 3a, step 3: the Cycle Detail route, `_run_url` repointed, the today-tile
annotation. One area file, a literal list. Every row names the test
(tests/test_ops_cycle_route.py unless it says otherwise) that must go red. The data rows are
in 2026_12_01_1133_ops_cycle.py and the template rows in 2026_12_01_1133_ops_cycle_page.py.

Not here, and why: the 401-before-404 order is the `dependencies=[Depends(require_admin)]`
argument; removing it makes `test_without_credentials_it_is_401_...` red, but that is the same
dependency every admin route carries and `tests/test_admin_auth*.py` own its mutation."""

A = "src/astro_ai/routes/admin.py"
ACT = "src/astro_ai/ops_activity.py"
CYC = "src/astro_ai/ops_cycle.py"

MUTATIONS = [
    ("#1133 cycle route: run_id is typed int, so FastAPI answers /abc with a 422 instead of the 404",
     A,
     "async def admin_ops_cycle(request: Request, run_id: str) -> HTMLResponse:",
     "async def admin_ops_cycle(request: Request, run_id: int) -> HTMLResponse:",
     "test_the_route_is_typed_str_so_a_bad_id_can_never_be_a_422"),
    ("#1133 cycle route: an id the file does not hold answers 200 instead of 404",
     A,
     '    if cycle["state"] == "notfound":\n        raise HTTPException(status_code=404)\n',
     '    if cycle["state"] == "notfound":\n        pass\n',
     "test_an_unused_valid_id_is_404"),
    ("#1133 cycle route: an unreadable loop.json answers 503, which http_errors books against the route",
     A,
     '    if cycle["state"] == "notfound":\n        raise HTTPException(status_code=404)\n',
     '    if cycle["state"] == "unavailable":\n        raise HTTPException(status_code=503)\n'
     '    if cycle["state"] == "notfound":\n        raise HTTPException(status_code=404)\n',
     "test_a_missing_loop_json_is_200_unavailable_never_a_5xx"),
    ("#1133 cycle route: the page builds a snapshot, which can make three live GitHub reads",
     A,
     "    cycle = ops_cycle.build(run, doc, lessons)\n",
     "    await asyncio.to_thread(ops_data.snapshot)\n    cycle = ops_cycle.build(run, doc, lessons)\n",
     "test_the_page_makes_no_network_call_and_never_builds_a_snapshot"),
    ("#1133 cycle route: the today tiles are handed the shared live rows unannotated",
     A,
     '    full["today_shipped"] = ops_cycle.annotate(full["today_shipped"], L["rows"], "shipped")\n',
     "",
     "test_today_rows_are_annotated_as_copies_and_the_shared_rows_are_never_touched"),
    ("#1133 activity: a Recent-activity Agent row goes back to its PR instead of its cycle page",
     ACT,
     '    if _cycle_id(run) and workflow == "agent-work":\n        return f"/admin/ops/cycle/{run}"\n',
     "",
     "test_an_agent_work_cycle_links_its_own_page_else_its_pr_else_its_run_else_nothing"),
    ("#1133 activity: a row of another workflow is linked to a cycle page that would 404",
     ACT,
     '    if _cycle_id(run) and workflow == "agent-work":',
     "    if _cycle_id(run):",
     "test_a_cycle_links_its_pr_before_its_run_and_neither_gives_no_link"),
    ("#1133 annotate: a failed run that is not an agent-work row (an agent-measure run) is pointed at a cycle",
     CYC,
     'known = {r["run"] for r in loop_rows if _is_cycle(r)} if kind == "failed"',
     'known = {r["run"] for r in loop_rows if isinstance(r, dict) and _pos_int(r.get("run"))} if kind == "failed"',
     "test_today_rows_are_annotated_as_copies_and_the_shared_rows_are_never_touched"),
]
