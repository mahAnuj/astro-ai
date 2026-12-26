"""#1898 — the /learn sitemap <lastmod>, JSON-LD dateModified and <time datetime> come from a
day-granular `{# lastmod: YYYY-MM-DD #}` header on line 1 of each article template, and a
gate (scripts/verify_learn_lastmod.py) keeps that header from going stale.

Before: <lastmod> was f"{last_updated}-01", so /learn/sade-sati/ (edited in November) told
Google 2026-06-01 and 111 of 228 inspected pages changed after Google's last crawl.

The git scenarios build a throwaway repository in tmp_path with GIT_AUTHOR_DATE set, so they
depend neither on this repository's history nor on today's date.
"""
from __future__ import annotations

import importlib.util
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

from astro_ai import learn_registry  # noqa: E402


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


import sync_learn_lastmod as sync  # noqa: E402  (the module the gate imports)

gate = _load("verify_learn_lastmod")
assert gate.sync is sync

REAL_ROOT = sync.ROOT
REAL_LEARN_DIR = sync.LEARN_DIR


@pytest.fixture(autouse=True)
def _restore_sync_root():
    yield
    sync.ROOT = REAL_ROOT
    sync.LEARN_DIR = REAL_LEARN_DIR


# ---------------------------------------------------------------- the parser


@pytest.fixture
def tmpl_dir(tmp_path, monkeypatch):
    d = tmp_path / "learn"
    d.mkdir()
    monkeypatch.setattr(learn_registry, "_LEARN_TEMPLATES", d)
    learn_registry.lastmod.cache_clear()
    yield d
    learn_registry.lastmod.cache_clear()


def _write(d: Path, slug: str, text: str) -> None:
    (d / f"{slug}.html").write_text(text, encoding="utf-8")
    learn_registry.lastmod.cache_clear()


def test_parser_reads_a_valid_header(tmpl_dir):
    _write(tmpl_dir, "a", '{# lastmod: 2026-11-17 #}\n{% extends "x" %}\n')
    assert learn_registry.lastmod("a") == "2026-11-17"


@pytest.mark.parametrize("first_line", [
    "{# lastmod: 2026-11 #}",                   # month-granular is the defect, not a date
    "{# lastmod: 2026-11-17 #} trailing junk",  # whole line or nothing
    "x {# lastmod: 2026-11-17 #}",              # anchored at the start
    "{# lastmod: 17-11-2026 #}",
    "{#lastmod: 2026-11-17#}",
    "",
])
def test_parser_rejects_malformed_headers(tmpl_dir, first_line):
    _write(tmpl_dir, "a", first_line + '\n{% extends "x" %}\n')
    assert learn_registry.lastmod("a") is None


def test_parser_rejects_an_impossible_date(tmpl_dir):
    _write(tmpl_dir, "a", '{# lastmod: 2026-02-30 #}\n')
    assert learn_registry.lastmod("a") is None


def test_parser_reads_line_one_only(tmpl_dir):
    _write(tmpl_dir, "a", '{% extends "x" %}\n{# lastmod: 2026-11-17 #}\n')
    assert learn_registry.lastmod("a") is None


def test_parser_missing_file_is_none_not_an_error(tmpl_dir):
    assert learn_registry.lastmod("no-such-article") is None


def test_article_modified_property_is_not_a_field_and_leaves_last_updated_alone():
    a = learn_registry.get_article("sade-sati")
    assert a.modified == learn_registry.lastmod("sade-sati")
    assert "modified" not in a.__dataclass_fields__
    assert re.fullmatch(r"\d{4}-\d{2}", a.last_updated)


def test_every_registered_article_has_a_header_on_this_tree():
    missing = [a.slug for a in learn_registry.all_articles() if a.modified is None]
    assert missing == [], f"no valid line-1 lastmod header: {missing}; run {sync.SYNC_COMMAND}"


# ------------------------------------------------- what the site renders


def _sitemap_lastmods(client) -> dict[str, str | None]:
    body = client.get("/sitemap.xml").text
    out = {}
    for m in re.finditer(r"<url>\s*<loc>[^<]*/learn/([^/<]+)/</loc>(.*?)</url>", body, re.S):
        lm = re.search(r"<lastmod>([^<]*)</lastmod>", m.group(2))
        out[m.group(1)] = lm.group(1) if lm else None
    return out


@pytest.mark.parametrize("slug", ["vimshottari-dasha-explained", "sade-sati"])
def test_sitemap_lastmod_is_the_header_not_the_month_floor(client, slug):
    got = _sitemap_lastmods(client)[slug]
    assert got == learn_registry.get_article(slug).modified
    assert got != "2026-06-01"


def test_sitemap_pages_agree_with_jsonld_and_time_tag(client):
    slug = "sade-sati"
    lm = _sitemap_lastmods(client)[slug]
    html = client.get(f"/learn/{slug}/").text
    modified = re.search(r'"dateModified": "([^"]*)"', html).group(1)
    published = re.search(r'"datePublished": "([^"]*)"', html).group(1)
    time_tag = re.search(r'<time datetime="([^"]*)"', html).group(1)
    assert lm == modified == time_tag
    assert modified >= published


def test_every_learn_page_starts_with_a_single_newline_then_the_doctype(client):
    # The header comment's `-#}` strips its own newline; one leading newline is the rendered form.
    bad = [a.slug for a in learn_registry.all_articles()
           if not client.get(f"/learn/{a.slug}/").text.startswith("\n<!doctype html")]
    assert bad == []


def test_every_learn_page_visible_updated_month_follows_the_time_datetime(client):
    # The Learn pages only: /rashifal/2027 has its own head, with no byline and no "Updated" month to keep in step.
    bad = []
    for a in learn_registry.learn_articles():
        html = client.get(f"/learn/{a.slug}/").text
        m = re.search(r'<time datetime="([^"]*)"[^>]*>([^<]*)</time>', html)
        if not m or m.group(2).strip() != m.group(1)[:7] or m.group(1) != a.modified:
            bad.append((a.slug, m.groups() if m else None))
    assert bad == []


def test_every_page_modified_is_not_before_published(client):
    # The floor f"{last_updated}-01" is datePublished; dateModified before it is nonsense.
    for a in learn_registry.all_articles():
        assert a.modified is not None and a.modified >= f"{a.last_updated}-01", a.slug


def test_no_valid_header_means_no_lastmod_not_a_guess(client, tmp_path, monkeypatch):
    # Absent beats false (#124): an unreadable header must not fall back to a made-up date.
    monkeypatch.setattr(learn_registry, "_LEARN_TEMPLATES", tmp_path)
    learn_registry.lastmod.cache_clear()
    try:
        got = _sitemap_lastmods(client)
    finally:
        learn_registry.lastmod.cache_clear()
    assert got and set(got.values()) == {None}


def test_a_rendered_page_does_not_leak_the_header_comment(client):
    html = client.get("/learn/sade-sati/").text
    assert "lastmod:" not in html


# ------------------------------------------------------ temp git scenarios

_ENV = {
    "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
    "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com",
}
REL = sync.LEARN_REL
TODAY = date(2026, 12, 20)


def _git(repo: Path, *args: str, when: str | None = None) -> str:
    env = {**os.environ, **_ENV}
    if when:
        env["GIT_AUTHOR_DATE"] = when
        env["GIT_COMMITTER_DATE"] = when
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, env=env)
    assert r.returncode == 0, f"git {args}: {r.stderr}"
    return r.stdout.strip()


def _tpl(repo: Path, slug: str = "alpha") -> Path:
    return repo / REL / f"{slug}.html"


def _commit(repo: Path, msg: str, when: str) -> str:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", msg, when=when)
    return _git(repo, "rev-parse", "HEAD")


@pytest.fixture
def repo(tmp_path):
    """A base commit on 'origin/main' with one template, header 2026-12-01; HEAD at the base."""
    r = tmp_path / "r"
    (r / REL).mkdir(parents=True)
    _git(r, "init", "-q", "-b", "main")
    _tpl(r).write_text("{# lastmod: 2026-12-01 #}\nbody one\n")
    base = _commit(r, "base", "2026-12-01T10:00:00+00:00")
    _git(r, "update-ref", "refs/remotes/origin/main", base)
    _git(r, "checkout", "-q", "-b", "feat")
    sync.use_root(r)
    return r


def _problems(today: date = TODAY):
    return gate.diff_problems(today)


def test_edit_without_a_bump_fails_and_names_the_sync_command(repo):
    _tpl(repo).write_text("{# lastmod: 2026-12-01 #}\nbody two\n")
    _commit(repo, "edit", "2026-12-10T10:00:00+00:00")
    out, changed = _problems()
    assert changed == 1
    assert len(out) == 1 and "alpha" in out[0] and "2026-12-10" in out[0]
    assert sync.SYNC_COMMAND in out[0]


def test_edit_with_a_bump_passes(repo):
    _tpl(repo).write_text("{# lastmod: 2026-12-10 #}\nbody two\n")
    _commit(repo, "edit", "2026-12-10T10:00:00+00:00")
    assert _problems() == ([], 1)


def test_header_only_change_passes_and_is_not_counted_as_an_edit(repo):
    # A header-only change that does not RISE (here: same date, trailing space) is still not an edit
    # and raises no ceiling problem. The rising case is the next test (#1904).
    # What this exercises: the header line changes only by trailing whitespace, same date, so the
    # header does not rise and the body is unchanged -> no edit counted, no ceiling problem. The name
    # is kept because verify_test_floor reads a rename as a removed test.
    _tpl(repo).write_text("{# lastmod: 2026-12-01 #}  \nbody one\n")
    _commit(repo, "header only", "2026-12-18T10:00:00+00:00")
    assert _problems() == ([], 0)


def test_header_only_change_is_not_counted_as_an_edit_and_fails_the_ceiling(repo):
    # Before the ceiling (#1904) this passed, which let a header be pushed forward with no edit
    # behind it. It is still not an edit (count 0); it is now a problem of its own.
    _tpl(repo).write_text("{# lastmod: 2026-12-15 #}\nbody one\n")
    _commit(repo, "header only", "2026-12-18T10:00:00+00:00")
    out, changed = _problems()
    assert changed == 0
    assert len(out) == 1 and "alpha" in out[0] and "unchanged" in out[0]
    assert "2026-12-01 -> 2026-12-15" in out[0]
    assert sync.SYNC_COMMAND not in out[0]  # the sync tool would not fix this; reverting does


def test_ceiling_catches_an_uncommitted_header_only_bump_at_the_merge_base(repo):
    # HEAD is the merge base here, so the comparison has to fall back to HEAD's blob.
    _tpl(repo).write_text("{# lastmod: 2026-12-15 #}\nbody one\n")
    out, changed = _problems()
    assert len(out) == 1 and "unchanged" in out[0]
    assert changed == 0 or changed is None


def test_ceiling_message_names_the_body_edit_exit_for_a_registry_floor_bump(repo):
    # #1909: a hand-set header with no body change is refused; the message must say what does pass.
    _tpl(repo).write_text("{# lastmod: 2026-12-15 #}\nbody one\n")
    _commit(repo, "header only", "2026-12-18T10:00:00+00:00")
    (msg,) = _problems()[0]
    assert "Revert the header" in msg and "body edit" in msg
    assert sync.SYNC_COMMAND not in msg


def test_main_at_the_merge_base_does_not_claim_the_diff_check_was_skipped(repo, monkeypatch, capsys):
    # #1910: "0 changed templates, diff check not applicable; 1 problem(s)" read as contradictory.
    monkeypatch.setattr(gate, "static_problems", lambda today: [])
    _tpl(repo).write_text("{# lastmod: 2026-12-15 #}\nbody one\n")
    assert gate.main() == 1
    out = capsys.readouterr().out
    assert "not applicable" not in out and "1 problem(s)" in out


def test_ceiling_is_not_too_strict_a_header_may_rise_with_a_body_edit(repo):
    _tpl(repo).write_text("{# lastmod: 2026-12-10 #}\nbody two\n")
    _commit(repo, "edit", "2026-12-10T10:00:00+00:00")
    assert _problems() == ([], 1)


def test_ceiling_an_equal_header_on_an_unchanged_body_passes(repo):
    # A body-unchanged template whose header equals the base's is the normal untouched file.
    _tpl(repo, "beta").write_text("{# lastmod: 2026-12-02 #}\nnew\n")
    _commit(repo, "add other", "2026-12-02T10:00:00+00:00")
    out, _ = _problems()
    assert out == []
    assert sync.header_of(_tpl(repo).read_text()) == "2026-12-01"


def test_the_header_equal_to_the_commit_date_passes_but_one_day_short_fails(repo):
    _tpl(repo).write_text("{# lastmod: 2026-12-09 #}\nbody two\n")
    _commit(repo, "edit", "2026-12-10T10:00:00+00:00")
    assert len(_problems()[0]) == 1
    _tpl(repo).write_text("{# lastmod: 2026-12-10 #}\nbody two\n")
    _commit(repo, "bump", "2026-12-10T11:00:00+00:00")
    assert _problems()[0] == []


def test_the_comparison_is_in_utc_not_the_authors_local_date(repo):
    # 23:30 at UTC-5 on the 14th is 04:30 UTC on the 15th.
    _tpl(repo).write_text("{# lastmod: 2026-12-14 #}\nbody two\n")
    _commit(repo, "late edit", "2026-12-14T23:30:00-05:00")
    out, _ = _problems()
    assert len(out) == 1 and "2026-12-15" in out[0]
    _tpl(repo).write_text("{# lastmod: 2026-12-15 #}\nbody two\n")
    _commit(repo, "bump", "2026-12-14T23:45:00-05:00")
    assert _problems()[0] == []


def test_a_later_header_only_bump_commit_does_not_demand_a_later_header(repo):
    # The sync tool's own bump commit is authored after the header it writes; counting it
    # would make every bump demand another one.
    _tpl(repo).write_text("{# lastmod: 2026-12-10 #}\nbody two\n")
    _commit(repo, "edit", "2026-12-10T10:00:00+00:00")
    _tpl(repo).write_text("{# lastmod: 2026-12-11 #}\nbody two\n")
    _commit(repo, "header only", "2026-12-18T10:00:00+00:00")
    assert _problems() == ([], 1)


def test_an_uncommitted_edit_needs_today(repo):
    _tpl(repo).write_text("{# lastmod: 2026-12-10 #}\nbody dirty\n")
    out, changed = _problems()
    assert changed == 1 and len(out) == 1 and "2026-12-20" in out[0]
    _tpl(repo).write_text("{# lastmod: 2026-12-20 #}\nbody dirty\n")
    assert _problems()[0] == []


def test_a_header_may_not_go_backwards(repo):
    _tpl(repo).write_text("{# lastmod: 2026-11-01 #}\nbody one\n")
    _commit(repo, "regress", "2026-12-02T10:00:00+00:00")
    out, _ = _problems()
    assert len(out) == 1 and "backwards" in out[0]


def test_a_new_template_is_a_changed_template(repo):
    _tpl(repo, "beta").write_text("{# lastmod: 2026-12-02 #}\nnew\n")
    _commit(repo, "add", "2026-12-08T10:00:00+00:00")
    out, changed = _problems()
    assert changed == 1 and "beta" in out[0]


def test_head_at_the_merge_base_reports_not_applicable_and_passes(repo):
    assert _problems() == ([], None)


def test_squash_merged_work_is_not_re_demanded_after_the_dates_are_rewritten(repo):
    # The squash commit is authored on the merge day, long after the header. Once it is the
    # base the PR's edit is the base, so nothing is a diff and the old header is fine.
    _tpl(repo).write_text("{# lastmod: 2026-12-10 #}\nbody two\n")
    squash = _commit(repo, "squash", "2026-12-19T10:00:00+00:00")
    _git(repo, "update-ref", "refs/remotes/origin/main", squash)
    assert _problems() == ([], None)
    _tpl(repo, "beta").write_text("{# lastmod: 2026-12-20 #}\nnew\n")
    _commit(repo, "next", "2026-12-20T10:00:00+00:00")
    assert _problems() == ([], 1)


def _shallow_clone(repo: Path, tmp_path: Path, name: str = "shallow") -> Path:
    """A depth-1 clone that DOES resolve origin/main, with HEAD at it.

    That is the dangerous shape: merge-base succeeds and equals HEAD, so a gate that did not
    refuse a shallow clone would answer "0 changed templates" and pass. A clone with no
    origin/main would fail for the other reason and prove nothing about the shallow check.
    """
    dest = tmp_path / name
    subprocess.run(["git", "clone", "-q", "--depth", "1", "--no-single-branch", f"file://{repo}", str(dest)],
                   check=True, capture_output=True)
    _git(dest, "checkout", "-q", "-b", "work")
    assert _git(dest, "rev-parse", "--is-shallow-repository") == "true"
    assert _git(dest, "rev-parse", "origin/main") == _git(dest, "rev-parse", "HEAD")
    return dest


def test_a_shallow_clone_is_could_not_run_never_a_pass(repo, tmp_path):
    sync.use_root(_shallow_clone(repo, tmp_path))
    with pytest.raises(sync.CannotAnswer, match="shallow"):
        _problems()
    assert sync.main(["--check"]) == 2


def test_the_gate_main_exits_two_on_a_shallow_clone(repo, tmp_path, monkeypatch):
    sync.use_root(_shallow_clone(repo, tmp_path))
    monkeypatch.setattr(gate, "static_problems", lambda today: [])
    assert gate.main() == 2


def test_an_unresolvable_origin_main_on_a_full_clone_is_could_not_run(tmp_path):
    r = tmp_path / "solo"
    (r / REL).mkdir(parents=True)
    _git(r, "init", "-q", "-b", "main")
    _tpl(r).write_text("{# lastmod: 2026-12-01 #}\nx\n")
    _commit(r, "only", "2026-12-01T10:00:00+00:00")
    sync.use_root(r)
    with pytest.raises(sync.CannotAnswer):
        _problems()


def test_the_real_tree_passes_the_gate_statically():
    # The gate's own clock, not a pinned date: a pinned "today" fails the real tree on the first
    # honest lastmod bump after it (#1934 bumped makar-sankranti-2027 to 2026-12-18).
    assert gate.static_problems(sync.today_utc()) == []


def test_a_future_dated_header_fails_statically(tmp_path, monkeypatch):
    real = sync.read(REAL_LEARN_DIR / "sade-sati.html")
    d = tmp_path / "learn"
    d.mkdir()
    for a in learn_registry.all_articles():
        (d / f"{a.slug}.html").write_text(f"{{# lastmod: {a.last_updated}-01 #}}\n")
    (d / "sade-sati.html").write_text(sync.with_header(real, "2026-12-17"))
    monkeypatch.setattr(sync, "LEARN_DIR", d)
    out = gate.static_problems(date(2026, 12, 15))
    assert len(out) == 1 and "sade-sati" in out[0] and "future" in out[0]
    assert gate.static_problems(date(2026, 12, 16)) == []


def test_a_header_below_the_months_floor_fails_statically(tmp_path, monkeypatch):
    d = tmp_path / "learn"
    d.mkdir()
    for a in learn_registry.all_articles():
        (d / f"{a.slug}.html").write_text(f"{{# lastmod: {a.last_updated}-01 #}}\n")
    art = learn_registry.get_article("sade-sati")
    (d / "sade-sati.html").write_text("{# lastmod: 2020-01-01 #}\n")
    monkeypatch.setattr(sync, "LEARN_DIR", d)
    out = gate.static_problems(date(2026, 12, 15))
    assert len(out) == 1 and art.last_updated in out[0] and sync.SYNC_COMMAND in out[0]


def test_the_floor_failure_names_the_body_edit_exit_not_just_the_sync_command(tmp_path, monkeypatch):
    # #1909: the sync tool writes nothing on an unchanged body, so a message that only said "run it"
    # left a registry-only last_updated bump with no passing state.
    d = tmp_path / "learn"
    d.mkdir()
    for a in learn_registry.all_articles():
        (d / f"{a.slug}.html").write_text(f"{{# lastmod: {a.last_updated}-01 #}}\n")
    (d / "sade-sati.html").write_text("{# lastmod: 2020-01-01 #}\n")
    monkeypatch.setattr(sync, "LEARN_DIR", d)
    (msg,) = gate.static_problems(date(2026, 12, 15))
    assert sync.SYNC_COMMAND in msg and "body edit" in msg and "lower last_updated" in msg


# --------------------------------------------------------------- the sync tool


def test_sync_seeds_from_the_newest_git_author_date_in_utc(tmp_path):
    r = tmp_path / "s"
    (r / REL).mkdir(parents=True)
    _git(r, "init", "-q", "-b", "main")
    _tpl(r).write_text("body\n")
    _commit(r, "one", "2026-11-03T10:00:00+00:00")
    _tpl(r).write_text("body 2\n")
    _commit(r, "two", "2026-11-09T23:30:00-05:00")  # 2026-11-10 UTC
    _git(r, "update-ref", "refs/remotes/origin/main", "HEAD")
    sync.use_root(r)
    rows = sync.sync(today=TODAY)
    assert rows == [("alpha", "2026-11-10", "seed-git")]


def test_sync_seed_is_floored_by_the_registry_month(tmp_path, monkeypatch):
    r = tmp_path / "s"
    (r / REL).mkdir(parents=True)
    _git(r, "init", "-q", "-b", "main")
    _tpl(r, "sade-sati").write_text("body\n")
    _commit(r, "old", "2026-02-01T10:00:00+00:00")
    _git(r, "update-ref", "refs/remotes/origin/main", "HEAD")
    sync.use_root(r)
    art = learn_registry.get_article("sade-sati")
    rows = sync.sync(today=TODAY)
    assert rows[0][1] == f"{art.last_updated}-01" and rows[0][2].startswith("seed-floor")


def test_sync_bumps_a_changed_template_and_is_idempotent(repo):
    _tpl(repo).write_text("{# lastmod: 2026-12-01 #}\nbody two\n")
    _commit(repo, "edit", "2026-12-10T10:00:00+00:00")
    rows = sync.sync(today=TODAY)
    assert rows == [("alpha", "2026-12-20", "changed")]
    assert _tpl(repo).read_text() == "{# lastmod: 2026-12-20 #}\nbody two\n"
    assert sync.sync(today=TODAY) == []
    assert gate.diff_problems(TODAY)[0] == []


def test_sync_leaves_unchanged_templates_alone(repo):
    before = _tpl(repo).read_text()
    assert sync.sync(today=TODAY) == []
    assert _tpl(repo).read_text() == before


def test_sync_refuses_a_shallow_clone(repo, tmp_path):
    sync.use_root(_shallow_clone(repo, tmp_path))
    with pytest.raises(sync.CannotAnswer, match="shallow"):
        sync.sync(today=TODAY, write=False)
