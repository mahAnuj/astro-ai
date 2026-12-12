"""#464: Gate 9 of scripts/verify_natal_prompt.py -- a /learn page may not point at a
practice it has no heading for.

Gate 7 asks "does this string appear?". QA pasted "monthly service is sufficient" onto the
Ketu page and Gate 7 stayed green, because the defect is a relation: the text names a
service and the page has no service section. Gate 9 reads the page's <h2>-<h4> headings.

One test per fragment, so each row in scripts/mutations/2026_12_11_464_gate9_dangling_reference.py
names the one test that must go red when its fragment is reverted. The gate is fed tiny pages
through `pages=` / `faqs=`, the way scripts/mutate_natal_prompt_gate.py feeds Gate 7.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "verify_natal_prompt_464", ROOT / "scripts" / "verify_natal_prompt.py")
gate = importlib.util.module_from_spec(_spec)
sys.modules["verify_natal_prompt_464"] = gate
_spec.loader.exec_module(gate)

_SLUG = "demo"
_FAQ = (_SLUG, "learn_registry.py:900", "")


def _page(body: str, *headings: str):
    """A one-page tree: `body`, then each heading. Position does not matter to FAQ strings."""
    return _tree(body_before=body, after_headings=headings)


def _tree(body_before: str = "", headings=(), after_headings=()):
    """Text with headings placed before and after the sentence under test."""
    raw = ""
    for h in headings:
        raw += f"<h2>{h}</h2>\n"
    raw += body_before + "\n"
    for h in after_headings:
        raw += f"<h2>{h}</h2>\n"
    heads = [(m.start(), m.group(2).lower())
             for m in re.finditer(r"<h([234])\b[^>]*>(.*?)</h\1>", raw, re.S)]
    return (_SLUG, f"templates/learn/{_SLUG}.html:1", gate._blank_tags(raw), heads)


def _run(pages, faqs=None):
    faqs = faqs if faqs is not None else [_FAQ]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ok = gate.gate_9_no_dangling_page_references(pages=pages, faqs=faqs)
    return ok, buf.getvalue()


def _red(pages, phrase, faqs=None):
    ok, out = _run(pages, faqs)
    return (not ok) and phrase in out


def _green(pages, faqs=None):
    return _run(pages, faqs)[0]


def test_real_tree_is_green_and_checks_something():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ok = gate.gate_9_no_dangling_page_references()
    assert ok, buf.getvalue()
    checked = int(re.search(r"(\d+) referring phrases checked", buf.getvalue()).group(1))
    assert checked >= 1


def test_repro_monthly_service_is_sufficient_in_ketu_body_is_red_naming_file_line_and_phrase():
    slug, where, text, headings = next(
        p for p in gate.learn_pages() if p[0] == "ketu-in-vedic-astrology")
    lines = text.split("\n")
    lines[16] = lines[16] + " A monthly service is sufficient."
    pages = [(slug, where, "\n".join(lines), headings)]
    ok, out = _run(pages, [(slug, "learn_registry.py:1", "")])
    assert not ok
    assert "ketu-in-vedic-astrology.html:17" in out
    assert "monthly service is sufficient" in out


def test_faq_answer_monthly_service_with_no_service_heading_is_red_naming_learn_registry_line():
    page = _page("Plain text.", "Who is Ketu")
    faq = (_SLUG, "learn_registry.py:2910", "A monthly service is sufficient.")
    ok, out = _run([page], [faq])
    assert not ok
    assert "learn_registry.py:2910" in out and "monthly service is sufficient" in out
    assert _green([_page("Plain text.", "Monthly service")], [faq])


def test_faq_question_is_scanned_as_well_as_the_answer():
    faq = (_SLUG, "learn_registry.py:77", "Is a daily mantra enough?")
    assert _red([_page("Plain text.", "Who is Ketu")], "learn_registry.py:77", [faq])
    assert _green([_page("Plain text.", "Daily mantra practice")], [faq])


def test_pointer_above_needs_an_earlier_heading():
    body = "The puja described above is enough."
    assert _red([_tree(body_before=body, after_headings=("Puja",))], "puja described above")
    assert _green([_tree(body_before=body, headings=("Puja",))])


def test_pointer_below_needs_a_later_heading():
    body = "See the mantra below."
    assert _red([_tree(body_before=body, headings=("Mantra",))], "the mantra below")
    assert _green([_tree(body_before=body, after_headings=("Mantra",))])


def test_pointer_on_this_page_accepts_a_heading_on_either_side():
    body = "The mantra on this page is short."
    assert _green([_tree(body_before=body, headings=("Mantra",))])
    assert _green([_tree(body_before=body, after_headings=("Mantra",))])
    assert _red([_tree(body_before=body, headings=("Who is Ketu",))], "mantra on this page")


def test_pooja_in_text_is_satisfied_by_a_puja_heading():
    assert _green([_tree(body_before="The pooja below helps.", after_headings=("Puja steps",))])
    assert _green([_tree(body_before="The puja below helps.", after_headings=("Pooja steps",))])


def test_a_heading_naming_something_else_does_not_satisfy_the_stem():
    assert _red([_tree(body_before="The puja below helps.", after_headings=("Planetary gemstone",))],
                "puja below")


def test_a_body_word_is_not_a_referent():
    # The Ketu page says "worldly service" in its body and has no service heading (#464).
    page = _tree(body_before="Ketu favours worldly service. A monthly service is sufficient.",
                 headings=("Who is Ketu",))
    assert _red([page], "monthly service is sufficient")


def test_legal_text_stays_green():
    page = _tree(
        body_before=("The career path below. Government service is steady. See the remedies "
                     "below. Many people do a monthly puja. The mantras below are short."),
        after_headings=("Mantras",))
    assert _green([page])


def test_gate_fails_closed():
    good = _page("Plain text.", "Who is Ketu")
    ok, out = _run([], [_FAQ])
    assert not ok and "checking nothing" in out
    ok, out = _run([good], [])
    assert not ok and "checking nothing" in out
    ok, out = _run([good], [("no-such-page", "learn_registry.py:5", "x")])
    assert not ok and "no-such-page" in out


def test_jaap_and_yagya_are_satisfied_by_japa_and_yajna_headings():
    assert _green([_tree(body_before="The jaap below helps.", after_headings=("Japa rules",))])
    assert _green([_tree(body_before="The yagya below helps.", after_headings=("Yajna rules",))])


def test_learn_pages_reads_h2_h3_and_h4_with_offsets_that_survive_blanking(tmp_path):
    d = tmp_path / "templates" / "learn"
    d.mkdir(parents=True)
    (d / "demo.html").write_text(
        '<h2 id="a">Alpha</h2>\n<p>x</p>\n<h3>Beta <em>b</em></h3>\n<h4>Gamma</h4>\n<h5>No</h5>\n')
    [(slug, where, text, headings)] = gate.learn_pages(tmp_path)
    assert (slug, where) == ("demo", "templates/learn/demo.html:1")
    assert [h.strip().split()[0] for _, h in headings] == ["alpha", "beta", "gamma"]
    assert all(text[off:off + 4].isspace() for off, _ in headings)  # the tag is blanked
    assert len(text) == len((d / "demo.html").read_text())


def test_learn_faq_strings_reads_question_and_answer_with_the_slug_and_the_line(tmp_path):
    (tmp_path / "learn_registry.py").write_text(
        "Article(\n    slug='demo',\n    faqs=(\n"
        "        {'q': 'Why a puja?',\n         'a': 'Because.'},\n    ),\n)\n"
        "Article(slug='other', faqs=())\n")
    assert gate.learn_faq_strings(tmp_path) == [
        ("demo", "learn_registry.py:4", "Why a puja?"),
        ("demo", "learn_registry.py:5", "Because."),
    ]
