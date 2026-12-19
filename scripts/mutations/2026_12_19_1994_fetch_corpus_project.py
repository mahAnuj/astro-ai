"""#1994: scripts/fetch_corpus.py --from-bucket passes a GCP project to storage.Client, so the
keyless Workload Identity run in agent-research.yml stops failing with "Project was not passed".
One area file, a literal list; every row names the test (tests/test_fetch_corpus_bucket.py)
that must go red."""

F = "scripts/fetch_corpus.py"

MUTATIONS = [
    ("#1994 fetch_corpus: the client is built with no project again (OSError under Workload Identity)",
     F,
     'client = storage.Client(project=os.environ.get("GOOGLE_CLOUD_PROJECT") or _GCP_PROJECT)',
     "client = storage.Client()",
     "test_the_default_project_is_passed_when_the_environment_names_none"),
    ("#1994 fetch_corpus: GOOGLE_CLOUD_PROJECT is ignored, so a run against another project is pinned to the default",
     F,
     'project=os.environ.get("GOOGLE_CLOUD_PROJECT") or _GCP_PROJECT)',
     "project=_GCP_PROJECT)",
     "test_google_cloud_project_overrides_the_default"),
    ("#1994 fetch_corpus: an empty GOOGLE_CLOUD_PROJECT is passed through instead of falling back",
     F,
     'project=os.environ.get("GOOGLE_CLOUD_PROJECT") or _GCP_PROJECT)',
     'project=os.environ.get("GOOGLE_CLOUD_PROJECT", _GCP_PROJECT))',
     "test_an_empty_google_cloud_project_falls_back_to_the_default"),
    ("#1994 fetch_corpus: a supplied book is not counted, so the workflow log reads 'pulled 0 of N'",
     F,
     "                pulled += ok\n",
     "                pulled += 0\n",
     "test_main_prints_how_many_books_the_bucket_supplied"),
]
