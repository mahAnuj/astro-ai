"""#1898 — /learn <lastmod> comes from a line-1 template header, kept honest by a gate.

2026-12-15. Rows re-break each way it could regress: the sitemap going back to the month-granular
floor (the defect), the parser accepting junk after the header, the seed ignoring the registry
floor, the gate comparing with `>` where an equal date must pass, the gate comparing local dates
where UTC dates decide, JSON-LD dateModified reverting, the sync tool's header-only bump commit
being counted as an edit, a future date passing, and a shallow clone being answered instead of
refused."""

_SEO = "src/astro_ai/routes/seo.py"
_REG = "src/astro_ai/learn_registry.py"
_TPL = "src/astro_ai/templates/learn_article_base.html"
_SYNC = "scripts/sync_learn_lastmod.py"
_GATE = "scripts/verify_learn_lastmod.py"

MUTATIONS = [
    ("seo: the learn sitemap <lastmod> reverts to the month-granular last_updated + '-01'",
     _SEO,
     '"monthly", "0.7", a.modified))',
     '"monthly", "0.7", f"{a.last_updated}-01"))',
     "test_sitemap_lastmod_is_the_header_not_the_month_floor"),
    ("learn_registry: the header regex stops requiring the whole line (junk after the header accepted)",
     _REG,
     r'#\}\s*$")',
     r'#\}")',
     "test_parser_rejects_malformed_headers"),
    ("sync: the seed ignores the registry's last_updated floor",
     _SYNC,
     "    if git_d < floor_d:",
     "    if False and git_d < floor_d:",
     "test_sync_seed_is_floored_by_the_registry_month"),
    ("gate: header equal to the newest commit's date fails (>= became >)",
     _GATE,
     "        if date.fromisoformat(hdr) < need:",
     "        if date.fromisoformat(hdr) <= need:",
     "test_the_header_equal_to_the_commit_date_passes_but_one_day_short_fails"),
    ("sync: author dates compared in their local zone, not UTC",
     _SYNC,
     "    return datetime.fromisoformat(iso.strip()).astimezone(timezone.utc).date()",
     "    return datetime.fromisoformat(iso.strip()).date()",
     "test_the_comparison_is_in_utc_not_the_authors_local_date"),
    ("learn_article_base: JSON-LD dateModified reverts to last_updated + '-01'",
     _TPL,
     '"dateModified": "{{ article.modified or (article.last_updated ~ \'-01\') }}",',
     '"dateModified": "{{ article.last_updated }}-01",',
     "test_sitemap_pages_agree_with_jsonld_and_time_tag"),
    ("sync: a header-only bump commit counts as an edit (every bump demands another)",
     _SYNC,
     "        if before is not None and body_of(before) == body_of(after):\n            continue\n",
     "",
     "test_a_later_header_only_bump_commit_does_not_demand_a_later_header"),
    ("gate: a header dated after today + 1 day passes",
     _GATE,
     "        if d > ceiling:",
     "        if False and d > ceiling:",
     "test_a_future_dated_header_fails_statically"),
    ("sync: a shallow clone is answered instead of refused (seeds the clone's one commit date)",
     _SYNC,
     '.strip() == "true":',
     '.strip() == "never":',
     "test_a_shallow_clone_is_could_not_run_never_a_pass"),
    ("gate: a header may move backwards against the base",
     _GATE,
     "        if hdr and old_hdr and hdr < old_hdr:",
     "        if False and hdr and old_hdr and hdr < old_hdr:",
     "test_a_header_may_not_go_backwards"),
    # #1904 follow-ups
    ("learn_article_base: the header comment stops stripping its newline (pages start with a blank line pair)",
     _TPL,
     "-#}",
     "#}",
     "test_every_learn_page_starts_with_a_single_newline_then_the_doctype"),
    ("learn_article_base: the visible Updated month goes back to last_updated, not the header month",
     _TPL,
     "{{ (article.modified or article.last_updated)[:7] }}</time>",
     "{{ article.last_updated }}</time>",
     "test_every_learn_page_visible_updated_month_follows_the_time_datetime"),
    ("gate: the ceiling is off, so a header may rise on an unchanged body",
     _GATE,
     "            if hdr and old_hdr and hdr > old_hdr:",
     "            if False and hdr and old_hdr and hdr > old_hdr:",
     "test_header_only_change_is_not_counted_as_an_edit_and_fails_the_ceiling"),
    ("gate: the ceiling uses >= so an equal header on an unchanged body fails",
     _GATE,
     "            if hdr and old_hdr and hdr > old_hdr:",
     "            if hdr and old_hdr and hdr >= old_hdr:",
     "test_ceiling_an_equal_header_on_an_unchanged_body_passes"),
    ("gate: the ceiling compares against no base at HEAD==merge base (uncommitted bump slips past)",
     _GATE,
     'sync.blob_at(base or "HEAD",',
     "sync.blob_at(base,",
     "test_ceiling_catches_an_uncommitted_header_only_bump_at_the_merge_base"),
]
