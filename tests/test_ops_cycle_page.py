"""The Cycle Detail page, template half (#1133 slice 3a, step 2: admin_ops_cycle.html).

`tests/test_ops_cycle.py` covers `ops_cycle.build`. These render the real template from
`build`'s own dict, through the app's Jinja environment (the route does not exist yet at this
step), and read what a visitor gets: the four evidence kinds each in their own words, the
Deployment row that is never inferred, the "no readable time" bucket, a status that is always
a word beside a dot, and every free-text field escaped.

Expected words are written out by hand, never read back from `ops_cycle`'s constants, so a
mutated word is red.

What these cannot see, and nothing else here does either: colours, spacing and whether the
page fits at 375px are browser-only. Checked by hand in headless Chromium at 375px and 1280px,
light and dark (`scrollWidth == clientWidth` on every state); not in a gate. The dark and
light AA arithmetic is Gate 6 of `scripts/verify_contrast.py`, which reads this file too.
"""
from __future__ import annotations

import importlib.util
import re
from datetime import datetime, timezone
from pathlib import Path

import pytest

from astro_ai import ops_cycle as C
from astro_ai.routes.deps import templates

ROOT = Path(__file__).resolve().parents[1]
TPL_PATH = ROOT / "src/astro_ai/templates/admin_ops_cycle.html"
OPS_PATH = ROOT / "src/astro_ai/templates/admin_ops.html"
TPL = TPL_PATH.read_text()
NOW = datetime(2026, 11, 28, 12, 0, 0, tzinfo=timezone.utc)

SHA_HEAD = "1234567890abcdef1234567890abcdef12345678"
SHA_MERGE = "fedcba0987654321fedcba0987654321fedcba09"
ABSENT = "missing: not collected for this cycle"
NULL = "missing: none on record"
UNREADABLE = "missing: unreadable value in the file"
EVIDENCE_ROWS = 13           # 4 QA binding + 6 merge + 3 verification
VALID = {
    "pr_head_sha": SHA_HEAD, "merge_sha": SHA_MERGE, "merged_at": "2026-11-28T10:25:00Z",
    "merged_by": "github-actions[bot]", "merge_via": "agent-merge", "chief_cleared": True,
    "qa_verdict_sha": SHA_HEAD, "qa_verdict_id": 4400112233, "qa_verdict_at": "2026-11-28T10:20:00Z",
    "qa_verdict_by": "claude[bot]", "verify_run": 46101563120, "verify_conclusion": "success",
    "verify_at": "2026-11-28T10:40:00Z",
}


def _row(run=1001, **kw):
    r = {"run": run, "workflow": "agent-work", "started": "2026-11-28T10:00:00Z",
         "trigger": "schedule", "conclusion": "success", "minutes": 30.0, "issue": 500, "pr": 600,
         "pr_merged": True, "outcome": "shipped", "attribution": "receipt", "kind": "ranked",
         "owner_helped": False}
    r.update(kw)
    return r


def _build(*rows, lessons=None, run=1001, doc=...):
    d = {"rows": list(rows)} if doc is ... else doc
    return C.build(run, d, lessons, NOW)


def _render(cycle) -> str:
    return templates.env.get_template("admin_ops_cycle.html").render(cycle=cycle)


def _text(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html))


def _section(html: str, ident: str) -> str:
    m = re.search(rf'<section[^>]*id="{ident}".*?</section>', html, re.S)
    assert m, f"no #{ident} section"
    return m.group(0)


def _worst_case_cycle() -> dict:
    """Every evidence field valid, five QA rounds and ten related cycles, every capped string
    at its cap, an analyst verdict with a 160-char headline: the page at its largest."""
    long = "x" * 200
    rows = [_row(1001, trigger=long, attribution=long, **VALID)]
    rows += [_row(2000 + i, kind="qa-round", started=f"2026-11-28T10:{i + 10:02d}:00Z") for i in range(8)]
    rows += [_row(3000 + i, kind="fix-pr", started=f"2026-11-28T11:{i:02d}:00Z") for i in range(14)]
    lessons = {"outcomes": [{"number": 500, "verdict": "HIT", "headline": long,
                             "url": "https://github.com/mahAnuj/astro-ai/issues/500#issuecomment-99",
                             "at": "2026-11-28T11:00:00Z"}]}
    return _build(*rows, lessons=lessons)


# ------------------------------------------------------------------ the states

def test_the_ok_page_renders_every_section_in_order():
    html = _render(_build(_row(**VALID)))
    ids = re.findall(r'<section class="panel" id="([a-z]+)"', html)
    assert ids == ["summary", "lifecycle", "handoffs", "evidence", "related"]
    assert "<h1>Ranked build cycle on issue #500 and PR #600</h1>" in html
    assert 'href="/admin/ops?tab=runs"' in html and "Runs &amp; Traces" in html


def test_the_unavailable_page_says_so_and_shows_no_row_data():
    html = _render(C.build(1001, None, None, NOW))
    t = _text(html)
    assert "unavailable: loop.json could not be read." in t
    assert "Cycle unavailable" in t
    assert "<section" not in html
    assert 'href="/admin/ops?tab=runs"' in html


def test_the_title_names_the_run_only_when_there_is_one():
    assert "<title>Cycle 1001 " in _render(_build(_row()))
    assert "<title>Cycle — Ops" in _render(C.build(1001, None, None, NOW))


def test_a_cycle_the_collector_never_enriched_reads_every_evidence_row_as_not_collected():
    html = _render(_build(_row()))
    assert html.count(ABSENT) == EVIDENCE_ROWS
    assert NULL not in html and UNREADABLE not in html
    assert not re.search(r"\b[0-9a-f]{12,}\b", _section(html, "evidence")), "a sha-looking string with no value"


def test_a_field_read_and_found_empty_says_none_on_record():
    html = _render(_build(_row(**{k: None for k in VALID})))
    assert html.count(NULL) == EVIDENCE_ROWS
    assert ABSENT not in html and UNREADABLE not in html


def test_a_value_the_file_holds_but_the_page_refuses_says_unreadable_and_is_never_shown():
    html = _render(_build(_row(**{k: "BADVAL<b>" for k in VALID})))
    assert html.count(UNREADABLE) >= 11
    assert "BADVAL" not in html


def test_the_three_missing_words_are_distinct_on_one_page():
    row = _row(pr_head_sha=None, merge_sha="short", merged_by="github-actions[bot]")
    ev = _section(_render(_build(row)), "evidence")
    assert NULL in ev and UNREADABLE in ev and ABSENT in ev


def test_a_well_formed_value_is_shown_and_linked_to_this_repo_only():
    html = _render(_build(_row(**VALID)))
    ev = _section(html, "evidence")
    assert ABSENT not in ev
    assert f'href="https://github.com/mahAnuj/astro-ai/commit/{SHA_HEAD}"' in ev
    assert f'href="https://github.com/mahAnuj/astro-ai/commit/{SHA_MERGE}"' in ev
    assert ">1234567890ab<" in ev and ">fedcba098765<" in ev
    assert "claude[bot]" in ev and "cleared, bound to the head commit" in ev
    assert 'href="https://github.com/mahAnuj/astro-ai/actions/runs/46101563120"' in ev
    hrefs = re.findall(r'href="([^"]+)"', html)
    assert all(h.startswith(("https://github.com/mahAnuj/astro-ai/", "/admin/ops")) for h in hrefs), hrefs


def test_deployment_is_its_own_row_and_is_never_recorded_even_with_a_full_set_of_evidence():
    for row in (_row(), _row(**VALID)):
        ev = _section(_render(_build(row)), "evidence")
        m = re.search(r'<li class="st-unavailable" data-kind="deployment">.*?</li>', ev, re.S)
        assert m and "Deployment: not recorded per cycle (slice 4)" in m.group(0)
        assert re.findall(r"<h3>([^<]*)</h3>", ev) == ["QA binding", "Merge", "Verification", "Deployment", "Outcome"]
        assert ev.index("<h3>Verification</h3>") < ev.index('data-kind="deployment"') < ev.index("<h3>Outcome</h3>")


def test_the_human_line_is_its_own_row_and_never_says_autonomous():
    html = _render(_build(_row(owner_helped=True)))
    assert "a person helped" in html and "a person merged or committed" in html
    assert "autonomous" not in html.lower()
    assert "<dt>Human involvement</dt>" in html


def test_events_with_no_readable_time_are_in_their_own_bucket():
    html = _render(_build(_row(started="not a time")))
    life = _section(html, "lifecycle")
    assert "1 event: no readable time" in _text(life)
    assert "No event has a readable time." in _text(life)
    assert life.index("No event has a readable time.") < life.index("1 event: no readable time")


def test_dated_events_are_chronological_with_actor_and_timestamp():
    html = _render(_build(_row(**VALID), _row(2001, kind="qa-round", started="2026-11-28T10:10:00Z")))
    life = _text(_section(html, "lifecycle"))
    order = ["Run started", "QA round, run 2001", "QA verdict bound to a commit", "PR merged",
             "verify-production finished"]
    pos = [life.index(w) for w in order]
    assert pos == sorted(pos), pos
    assert "by schedule" in life and "by claude[bot]" in life and "by github-actions[bot]" in life
    assert "28 Nov 15:30 IST" in life


def test_handoffs_name_producer_and_consumer_and_link_the_artefact():
    html = _render(_build(_row(), _row(2001, kind="qa-round")))
    h = _section(html, "handoffs")
    assert re.search(r"<b>issue #500</b>.*<b>run 1001</b>", h, re.S)
    assert re.search(r"<b>run 1001</b>.*<b>PR #600</b>", h, re.S)
    assert re.search(r"<b>PR #600</b>.*<b>QA round, run 2001</b>", h, re.S)
    assert 'href="https://github.com/mahAnuj/astro-ai/issues/500"' in h
    assert 'href="https://github.com/mahAnuj/astro-ai/pull/600"' in h
    assert 'href="/admin/ops/cycle/2001"' in h
    words = re.findall(r'<span class="lw">([^<]*)</span>', h)
    assert words == ["handed over", "merged", "shipped"], words


def test_a_handoff_with_nothing_to_link_says_missing_and_has_no_anchor():
    h = _section(_render(_build(_row(issue=None, pr=None))), "handoffs")
    assert "missing: no issue recorded" in h and "missing: no PR recorded" in h
    assert "<a " not in h


def test_related_cycles_link_to_their_own_pages_and_say_why():
    html = _render(_build(_row(), _row(1002, kind="fix-pr", started="2026-11-28T11:00:00Z")))
    rel = _section(html, "related")
    assert 'href="/admin/ops/cycle/1002"' in rel and "same PR" in rel and "Fix cycle" in rel
    assert "No other cycle names the same PR or issue." in _section(_render(_build(_row())), "related")


def test_related_overflow_is_counted_not_listed():
    rows = [_row()] + [_row(5000 + i, kind="fix-pr") for i in range(13)]
    rel = _section(_render(_build(*rows)), "related")
    assert rel.count('href="/admin/ops/cycle/') == 10
    assert "3 more not shown." in rel


def test_the_outcome_is_per_issue_and_says_so():
    lessons = {"outcomes": [{"number": 500, "verdict": "MISS", "headline": "It did not move",
                             "url": "https://github.com/mahAnuj/astro-ai/issues/500#issuecomment-7",
                             "at": "2026-11-28T11:00:00Z"}]}
    ev = _section(_render(_build(_row(), lessons=lessons)), "evidence")
    assert "analyst verdict for #500: miss" in ev and "It did not move" in ev
    assert 'href="https://github.com/mahAnuj/astro-ai/issues/500#issuecomment-7"' in ev
    assert "an analyst verdict is per issue, not per cycle" in ev
    assert "outcome measurement: not read" in _section(_render(_build(_row())), "evidence")


def test_the_duplicate_run_note_is_shown():
    html = _render(_build(_row(), _row()))
    assert 'class="note" role="status">2 rows share this run id; the first is shown.' in html


# ---------------------------------------------------- a status is never colour alone

def test_every_dot_is_decoration_and_every_status_row_carries_a_word():
    html = _render(_worst_case_cycle())
    dots = re.findall(r'<span class="ld"[^>]*>', html)
    assert dots and all(d == '<span class="ld" aria-hidden="true">' for d in dots)
    for li in re.findall(r"<li class=\"st-[a-z]+\".*?</li>", html, re.S):
        assert len(_text(li).strip()) > 4, li
    badges = re.findall(r'<span class="b st-[a-z]+"><span class="ld" aria-hidden="true"></span>([^<]*)</span>', html)
    assert len(badges) == html.count('class="b st-') and badges
    assert all(b.strip() for b in badges)


def test_a_state_the_data_does_not_recognise_is_drawn_unavailable_not_green():
    html = _render(_build(_row(outcome="exploded", kind="mystery")))
    head = html[html.index("<header"):html.index("</header>")]
    assert 'class="b st-unavailable"' in head and "outcome not recognised" in head
    assert "st-ok" not in head


# --------------------------------------------------------------------- escaping

def _hostile(v):
    if isinstance(v, dict):
        return {k: _hostile(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_hostile(x) for x in v]
    if isinstance(v, str):
        return f'<script>alert("{v[:6]}")</script>"\'><img src=x onerror=1>'
    return v


def _hostile_cycle(kind: str) -> dict:
    """Every string hostile EXCEPT the two the template branches on (`state`, and each evidence
    row's `kind`), which must hold a real value or the page takes the 'unavailable' branch and
    this proves nothing about the rest."""
    d = _hostile(_worst_case_cycle())
    d["state"] = "ok"
    for sec in d["evidence"]["sections"]:
        for f in sec["rows"]:
            f["kind"] = kind
    return d


@pytest.mark.parametrize("kind", ["value", "absent"])
def test_a_script_in_any_string_field_is_escaped_by_the_template_itself(kind):
    # Bypass ops_cycle's own sanitising: every string in the dict, hrefs and states included,
    # is hostile, so only the template's autoescape stands between it and the page.
    html = _render(_hostile_cycle(kind))
    for ident in ("summary", "lifecycle", "handoffs", "evidence", "related"):
        _section(html, ident)            # the full page rendered, not the short unavailable one
    assert "<script" not in html.lower()
    assert "<img" not in html.lower()
    assert "&lt;script&gt;" in html
    for attr in re.findall(r'(?:href|datetime|title|class|data-kind)="([^"]*)"', html):
        assert "<" not in attr and '"' not in attr


def test_a_script_in_a_row_string_never_reaches_the_page_through_build():
    row = _row(trigger="<script>alert(1)</script>", attribution="<script>x</script>")
    lessons = {"outcomes": [{"number": 500, "verdict": "HIT", "headline": "<script>y</script>",
                             "url": "https://github.com/mahAnuj/astro-ai/issues/500#issuecomment-9",
                             "at": "2026-11-28T11:00:00Z"}]}
    html = _render(_build(row, lessons=lessons))
    assert "<script" not in html.lower() and "&lt;script&gt;" in html


# ------------------------------------------------------------- the template file

def test_the_template_has_no_safe_script_external_url_or_font():
    body = re.sub(r"\{#.*?#\}", "", TPL, flags=re.S)
    assert "|safe" not in body and "| safe" not in body and "autoescape false" not in body
    assert "<script" not in body.lower()
    assert "<link" not in body.lower() and "@import" not in body
    assert not re.search(r"""(?:src|href|action)\s*=\s*["']?(?:https?:)?//""", body), "an external src/href"
    assert not re.search(r"url\(\s*[\"']?(?:https?:)?//", body)
    assert "http://" not in body and "https://" not in body.replace("https://github.com", "")
    assert "fonts.googleapis" not in body


def test_the_template_is_standalone_noindex_and_uses_no_tailwind_or_inline_style():
    body = re.sub(r"\{#.*?#\}", "", TPL, flags=re.S)
    assert "{% extends" not in body and "{% include" not in body
    assert '<meta name="robots" content="noindex, nofollow">' in body
    assert "style=" not in body, "an inline style is a rule no token gate reads"
    assert "app.css" not in body and "/static/" not in body
    html = _render(_build(_row()))
    classes = {c for m in re.findall(r'class="([^"]*)"', html) for c in m.split()}
    assert not any(re.match(r"(?:p|m|px|py|mx|my|text|bg|flex|grid|w|h|gap)-\S+", c) for c in classes), classes


def test_the_template_does_no_arithmetic():
    body = re.sub(r"\{#.*?#\}", "", TPL, flags=re.S)
    for expr in re.findall(r"\{\{(.*?)\}\}", body) + re.findall(r"\{%(.*?)%\}", body):
        assert not re.search(r"[0-9]", expr.replace("'ok'", "")), expr
        assert not re.search(r"[+*/]|\bsum\b|\blength\b|\bcount\b", expr), expr


# ------------------------------------------------------------------ token parity

def _gate6():
    spec = importlib.util.spec_from_file_location("verify_contrast_cycle", ROOT / "scripts" / "verify_contrast.py")
    vc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(vc)
    return vc


def _blocks(path: Path):
    vc = _gate6()
    style = path.read_text()
    style = style[style.index("<style>"): style.index("</style>")]
    light, dark, _ = vc._ops_blocks(style)
    return light, dark


def test_the_token_blocks_equal_admin_ops_finals():
    light, dark = _blocks(TPL_PATH)
    want_light, want_dark = _blocks(OPS_PATH)
    assert light and dark and want_light and want_dark, "a block was not found"
    assert light == want_light, {k: (light.get(k), want_light.get(k)) for k in set(light) | set(want_light)
                                 if light.get(k) != want_light.get(k)}
    assert dark == want_dark, {k: (dark.get(k), want_dark.get(k)) for k in set(dark) | set(want_dark)
                               if dark.get(k) != want_dark.get(k)}
    assert len(light) > 40 and len(dark) > 30


# ------------------------------------------------------------------------ Gate 6

def _gate6_on_cycle(monkeypatch, tmp_path, edit) -> list[str]:
    vc = _gate6()
    p = tmp_path / "admin_ops_cycle.html"
    edited = edit(TPL)
    assert edited != TPL, "the edit changed nothing, so this test proves nothing"
    p.write_text(edited)
    monkeypatch.setattr(vc, "OPS_CYCLE_HTML", p)
    return vc.gate_6_ops_tokens()


def _last(t: str, old: str, new: str) -> str:
    i = t.rindex(old)
    return t[:i] + new + t[i + len(old):]


def test_gate_6_passes_on_both_real_pages():
    assert _gate6().gate_6_ops_tokens() == []


def test_gate_6_goes_red_on_a_text_token_lowered_in_the_new_template(monkeypatch, tmp_path):
    f = _gate6_on_cycle(monkeypatch, tmp_path, lambda t: t.replace("--ink-dim:#475569", "--ink-dim:#aab4c3", 1))
    assert any(x.startswith("[admin_ops_cycle.html]") and "--ink-dim" in x and "4.5" in x for x in f), f


def test_gate_6_goes_red_on_a_dark_token_lowered_in_the_new_template(monkeypatch, tmp_path):
    f = _gate6_on_cycle(monkeypatch, tmp_path, lambda t: _last(t, "--ink:#f1f3f7", "--ink:#2a3140"))
    assert any("[admin_ops_cycle.html] dark:" in x and "--ink" in x for x in f), f


def test_gate_6_goes_red_on_a_literal_colour_in_a_new_template_rule(monkeypatch, tmp_path):
    f = _gate6_on_cycle(monkeypatch, tmp_path, lambda t: t.replace(
        "a{color:var(--link);", "a{color:#123456;", 1))
    assert any("literal colour" in x for x in f), f


def test_gate_6_goes_red_when_the_new_template_loses_its_dark_block(monkeypatch, tmp_path):
    f = _gate6_on_cycle(monkeypatch, tmp_path, lambda t: t.replace(
        "@media (prefers-color-scheme:dark){\n  :root{", "@media (prefers-color-scheme:light){\n  :root{", 1))
    assert f and "admin_ops_cycle.html has no" in f[0], f


def test_a_page_that_is_clean_does_not_hide_a_red_one_and_the_reverse(monkeypatch, tmp_path):
    vc = _gate6()
    bad = tmp_path / "admin_ops.html"
    bad.write_text(_last(OPS_PATH.read_text(), "--ink:#f1f3f7", "--ink:#2a3140"))
    monkeypatch.setattr(vc, "OPS_HTML", bad)
    f = vc.gate_6_ops_tokens()
    assert f and not any(x.startswith("[admin_ops_cycle.html]") for x in f), f


def test_main_exits_2_not_a_pass_when_the_new_template_is_missing(capsys, monkeypatch, tmp_path):
    vc = _gate6()
    monkeypatch.setattr(vc, "OPS_CYCLE_HTML", tmp_path / "nope.html")
    assert vc.main() == 2
    assert "COULD NOT VERIFY" in capsys.readouterr().out


# --------------------------------------------------------------------- byte cap

#: Measured 2026-12-01 on `_worst_case_cycle()` (5 QA rounds, 10 related cycles, every
#: evidence field valid, every capped string at its cap): 22,486 B. A cycle with no evidence
#: is 14,375 B, of which about 10 KB is the token block and CSS. The cap is 2x the worst case.
WORST_CASE_MEASURED = 22_486
BYTE_CAP = 45_000


def test_the_worst_case_page_stays_under_its_cap():
    n = len(_render(_worst_case_cycle()).encode())
    assert n <= BYTE_CAP, f"{n} bytes, cap {BYTE_CAP}"
    assert n >= WORST_CASE_MEASURED * 0.5, f"{n} bytes: the fixture no longer reaches the worst case"


def test_the_page_is_bounded_by_constants_not_by_data():
    small = len(_render(_build(_row())).encode())
    huge = len(_render(_worst_case_cycle()).encode())
    more = _build(_row(**VALID), *[_row(7000 + i, kind="fix-pr") for i in range(200)],
                  *[_row(8000 + i, kind="qa-round") for i in range(200)])
    assert len(_render(more).encode()) <= huge * 1.2
    assert small < huge


# ------------------------------------------------- links INTO the page, from admin_ops.html
# QA round 1 on #1650 (verified at da176460): `render()` was untouched, so no Runs row or
# drill-sheet row led to the cycle page. The JS renderer is not executed by a TestClient, so
# these read the template source for the three call sites and the one place the href is built.

OPS_SRC = OPS_PATH.read_text()


def test_render_builds_the_cycle_href_in_one_place_from_a_checked_number():
    assert OPS_SRC.count('"/admin/ops/cycle/"') == 1, "the in-app href must be built in one function"
    fn = re.search(r"function cyc\(n\) \{.*?\n  \}", OPS_SRC, re.S)
    assert fn, "no cyc() helper"
    assert r"/^[1-9][0-9]{0,17}$/" in fn.group(0), "the route's own run-id rule must gate the link"


def test_cycle_rows_link_by_their_own_run_and_pr_and_run_rows_by_the_annotated_cycle():
    body = re.search(r"function render\(rows, kind\) \{.*?\n  \}\n", OPS_SRC, re.S).group(0)
    assert "if (cyc(r.run)) ls.push(cyc(r.run));" in body, "a cycle row links by its own run"
    assert body.count("cyc(r.cycle)") == 2, "the pr and run kinds link by ops_cycle.annotate()'s `cycle`"
    assert "cyc(r.pr)" not in body and "cyc(r.issue)" not in body, (
        "a PR or an issue number is not a run id: only `run` and the annotated `cycle` are")
