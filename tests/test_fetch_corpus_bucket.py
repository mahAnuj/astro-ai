"""scripts/fetch_corpus.py --from-bucket names its GCP project (#1994).

agent-research.yml authenticates with a keyless Workload Identity credential, under which
`storage.Client()` finds no project and raises OSError("Project was not passed ...") for every
book, so the corpus was never pulled. The Workload Identity path itself cannot run here; these
tests pin what can: the project handed to the client, and what each failure reports.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

from google.cloud import storage

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("fetch_corpus", ROOT / "scripts" / "fetch_corpus.py")
fc = importlib.util.module_from_spec(_spec)
sys.modules["fetch_corpus"] = fc
_spec.loader.exec_module(fc)

BOOK = fc.Book("x.pdf", "A", "T", 5, "owned")


class Forbidden(Exception):  # stand-in for google.api_core.exceptions.Forbidden
    pass


def _fake_client(monkeypatch, *, ctor_error=None, exists=True, exists_error=None):
    seen = {}

    class Blob:
        def exists(self):
            if exists_error:
                raise exists_error
            return exists

        def download_to_filename(self, name):
            Path(name).write_bytes(b"%PDF fake")

    class Client:
        def __init__(self, *a, **kw):
            if ctor_error:
                raise ctor_error
            seen.update(kw)

        def bucket(self, _name):
            return type("B", (), {"blob": lambda self, _n: Blob()})()

    monkeypatch.setattr(storage, "Client", Client)
    return seen


def test_the_default_project_is_passed_when_the_environment_names_none(monkeypatch, tmp_path):
    monkeypatch.delenv("GOOGLE_CLOUD_PROJECT", raising=False)
    seen = _fake_client(monkeypatch)
    ok, _ = fc.supply_from_bucket("b", BOOK, tmp_path / "x.pdf")
    assert ok and seen["project"] == "bhagya-500701"


def test_google_cloud_project_overrides_the_default(monkeypatch, tmp_path):
    monkeypatch.setenv("GOOGLE_CLOUD_PROJECT", "other-proj")
    seen = _fake_client(monkeypatch)
    fc.supply_from_bucket("b", BOOK, tmp_path / "x.pdf")
    assert seen["project"] == "other-proj"


def test_an_empty_google_cloud_project_falls_back_to_the_default(monkeypatch, tmp_path):
    monkeypatch.setenv("GOOGLE_CLOUD_PROJECT", "")
    seen = _fake_client(monkeypatch)
    fc.supply_from_bucket("b", BOOK, tmp_path / "x.pdf")
    assert seen["project"] == "bhagya-500701"


def test_a_client_that_cannot_be_built_reports_its_error_and_leaves_no_file(monkeypatch, tmp_path):
    _fake_client(monkeypatch, ctor_error=OSError("Project was not passed and could not be determined"))
    dest = tmp_path / "x.pdf"
    ok, why = fc.supply_from_bucket("b", BOOK, dest)
    assert not ok and why.startswith("OSError: Project was not passed") and not dest.exists()


def test_a_permission_error_is_not_reported_as_not_found(monkeypatch, tmp_path):
    _fake_client(monkeypatch, exists_error=Forbidden("403 no storage.objects.get"))
    ok, why = fc.supply_from_bucket("b", BOOK, tmp_path / "x.pdf")
    assert not ok and why.startswith("Forbidden:") and "not found" not in why


def test_main_prints_how_many_books_the_bucket_supplied(monkeypatch, tmp_path, capsys):
    _fake_client(monkeypatch)
    monkeypatch.setattr(fc, "BOOKS", [BOOK, fc.Book("y.pdf", "A", "T", 5, "owned")])
    monkeypatch.setattr(fc, "DATA_DIR", tmp_path)
    monkeypatch.setattr(fc, "count_lines", lambda p: 5)
    monkeypatch.setattr(sys, "argv", ["fetch_corpus.py", "--from-bucket", "b"])
    (tmp_path / "x.pdf").write_bytes(b"already here")  # not tried: only the missing book is
    assert fc.main() == 0
    assert "bucket: pulled 1 of 1" in capsys.readouterr().out
