"""#1912 -- every `<form>` in templates/ declares its method, and the two PII forms POST.

A `<form>` with no `method` is a GET: if the script that owns the submit has not bound
(failed, blocked, not yet loaded) the browser navigates to `/?email=...&city=...` and the
address lands in history, request logs, the Referer and GA4's `page_location`. The
subscribe modal and the feedback widget both shipped like that; their submit handler
`preventDefault()`s first, so only the no-script path was exposed, and only a static scan
of the markup can see it.

The rule is "every form DECLARES a method", not "every form POSTs": panchang's city form is
a deliberate GET (pinned by test_clarity_masking.py). The two PII forms are pinned harder:
POST to the same endpoint the script already uses, and `hx-boost="false"` because
`<body hx-boost="true">` would otherwise turn a script-handled submit into a second, real
POST (a double subscribe).

What this cannot see: that a real browser with no script lands on a POST, or that htmx
makes exactly one request. It reads markup only.

Mutation rows: scripts/mutations/2026_12_18_1912_form_method.py.
"""
from __future__ import annotations

import re
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent.parent / "src" / "astro_ai" / "templates"

# `[^>]*` spans newlines, so a tag broken across lines is still one match.
_FORM_TAG = re.compile(r"<form\b[^>]*>", re.S)
# `(?<![\w-])` so `data-method=` or `hx-method=` does not count as the attribute.
_METHOD = re.compile(r'(?<![\w-])method="(post|get)"')


def _template_forms():
    for path in sorted(TEMPLATES.rglob("*.html")):
        text = path.read_text(encoding="utf-8")
        for m in _FORM_TAG.finditer(text):
            yield path.relative_to(TEMPLATES).as_posix(), m.group(0)


def forms_without_method(forms) -> list[tuple[str, str]]:
    """(where, tag) for every form tag that does not declare method post|get."""
    return [(name, " ".join(tag.split())) for name, tag in forms
            if not _METHOD.search(tag)]


def test_every_template_form_declares_its_method():
    forms = list(_template_forms())
    assert len(forms) >= 20, f"expected to scan the template forms, found {len(forms)}"
    bad = forms_without_method(forms)
    assert not bad, (
        "a <form> with no method is a GET: if its script has not bound, every field "
        f"(an email, a city, free text) goes into the URL (#1912): {bad}")


def _tag_with_id(form_id: str) -> tuple[str, str]:
    found = [(n, t) for n, t in _template_forms() if f'id="{form_id}"' in t]
    assert len(found) == 1, f"expected exactly one <form id={form_id}>, found {len(found)}"
    return found[0]


def test_the_subscribe_modal_form_posts_to_subscribe_without_boost():
    _, tag = _tag_with_id("subscribe-modal-form")
    assert 'method="post"' in tag, tag
    assert 'action="/subscribe"' in tag, tag
    assert 'hx-boost="false"' in tag, tag


def test_the_feedback_form_posts_to_feedback_without_boost():
    _, tag = _tag_with_id("feedback-form")
    assert 'method="post"' in tag, tag
    assert 'action="/feedback"' in tag, tag
    assert 'hx-boost="false"' in tag, tag


def test_the_scan_can_fail():
    """Guard against the scan being a function that passes any HTML: a multi-line tag
    with no method, a tag whose only `method` is part of another attribute name, and a
    tag that does declare one."""
    html = ('<form\n  id="x"\n  class="a">'
            '<form data-method="post" action="/y">'
            '<form id="ok" method="get" action="/z">')
    forms = [("synthetic.html", m.group(0)) for m in _FORM_TAG.finditer(html)]
    assert len(forms) == 3, forms
    bad = forms_without_method(forms)
    assert [t for _, t in bad] == ['<form id="x" class="a">',
                                   '<form data-method="post" action="/y">'], bad
