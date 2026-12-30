"""A page change may not quietly take away something Analytics counts (owner, 2026-12-30: "we have updated the design of
website but analytics were added before that, make sure the events created are still valid").

The redesign of 2026-12-29 rebuilt every page, and nothing said whether the 22 events still had their buttons, forms and
links; it took a click on every link of the live site to find out. Most events already had a test of their own. This file
closes the list: every event name we send must name the test that holds its element, so a new event cannot arrive without
one, and the parts that had none (the boxes' buttons, the language menu, the links of the home page and of a finished
kundli) are looked for on the rendered pages here.

Rows: scripts/mutations/2026_12_30_events_after_the_new_look.py. Not seen here: that GA4 receives them.
"""
from __future__ import annotations

import re
from html.parser import HTMLParser

import pytest

from test_analytics_share_login_lang import ANALYTICS_JS, ROOT, TEMPLATES, _node_present  # noqa: F401
from test_cta_click_event import _Anchors, _events, _run

#: event -> the test that fails when a page loses what sends it.
HELD_BY = {
    "page_view": "test_a_push_sends_exactly_one_page_view",
    "cta_click": "test_on_the_real_home_and_kundli_pages_every_link_onward_counts_once",
    "share": "test_every_share_control_in_the_templates_is_the_expected_one",
    "language_switched": "test_the_controls_of_every_page_are_on_it",
    "feedback_sent": "test_the_controls_of_every_page_are_on_it",
    "subscribe_shown": "test_the_controls_of_every_page_are_on_it",
    "subscribe_dismissed": "test_the_controls_of_every_page_are_on_it",
    "subscribe_failed": "test_a_failed_sign_up_says_which_way_it_failed",
    "subscribe_completed": "test_signing_up_then_closing_the_thank_you_is_not_a_dismissal",
    "signin_shown": "test_the_controls_of_every_page_are_on_it",
    "signin_failed": "test_the_sign_in_box_reports_opening_and_both_failures_and_never_blocks",
    "login": "test_login_fires_on_the_success_branch_before_the_reload_and_is_guarded",
    "tool_started": "test_every_field_of_a_tool_sits_inside_its_form",
    "tool_submitted": "test_the_tool_form_on_each_page_carries_its_tool",
    "tool_error": "test_a_refused_kundli_form_counts_as_a_kundli_error",
    "kundli_generated": "test_kundli_result_declares_kundli_generated",
    "ask_answered": "test_ask_answer_declares_ask_answered_with_a_fixed_category",
    "dasha_deep_dive_viewed": "test_deep_dive_declares_dasha_deep_dive_viewed",
    "matching_completed": "test_matching_success_carries_one_marker_with_a_band",
    "numerology_completed": "test_numerology_reading_and_compat_carry_distinct_kinds",
    "dosha_check_completed": "test_each_dosha_check_carries_its_own_marker",
    "muhurat_searched": "test_muhurat_search_with_candidates_carries_counts_and_mode",
}


def test_every_event_we_send_names_the_test_that_holds_its_element():
    js = ANALYTICS_JS.read_text(encoding="utf-8")
    sent = set(re.findall(r"\btrack\('([a-z_]+)'", js)) | set(re.findall(r"gtag\('event', '([a-z_]+)'", js))
    for path in TEMPLATES.rglob("*.html"):
        text = re.sub(r"\{#.*?#\}", "", path.read_text(encoding="utf-8"), flags=re.S)
        sent |= set(re.findall(r"analytics_event\('([a-z_]+)'", text))
    assert sent == set(HELD_BY), "an event was added or removed: give it a test that fails when a page loses its element"
    tests = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "tests").glob("test_*.py"))
    missing = [t for t in HELD_BY.values() if not re.search(rf"^def {t}\(", tests, re.M)]
    assert not missing, missing


class _Tags(HTMLParser):
    """Every start tag, with the (tag, attrs) chain above it."""

    VOID = {"input", "img", "br", "hr", "meta", "link", "source", "path", "use", "circle", "line", "rect"}

    def __init__(self, html):
        super().__init__()
        self.stack, self.all = [], []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        self.all.append((tag, dict(attrs), list(self.stack)))
        if tag not in self.VOID:
            self.stack.append((tag, dict(attrs)))

    def handle_endtag(self, tag):
        tags = [t for t, _ in self.stack]
        if tag in tags:
            del self.stack[len(tags) - 1 - tags[::-1].index(tag):]

    def count(self, tag=None, inside=None, **want):
        """`inside` is (tag, attribute, value) of an element that must be above it."""
        want = {k.strip("_").replace("_", "-"): v for k, v in want.items()}
        return sum(1 for t, a, above in self.all
                   if tag in (None, t) and all(k in a and v in (None, a[k]) for k, v in want.items())
                   and (inside is None or any(x == inside[0] and y.get(inside[1]) == inside[2] for x, y in above)))


@pytest.mark.parametrize("path", ["/", "/?lang=hi", "/learn/sade-sati/", "/hi/rashifal", "/hi/rashifal/2027", "/panchang", "/matching"])
def test_the_controls_of_every_page_are_on_it(client, monkeypatch, path):
    """The boxes and the language menu are run by scripts that look these up by id or attribute and do nothing, silently,
    when one is gone. Every page carries them, so a page that stops extending the shared base fails here too."""
    from astro_ai.routes.deps import templates

    monkeypatch.setitem(templates.env.globals, "google_client_id", "test-client")
    r = client.get(path)
    assert r.status_code == 200, r.status_code
    page = _Tags(r.text)
    assert page.count("select", inside=("form", "action", "/lang"), name="lang", onchange="this.form.submit()") == 1
    assert page.count(data_subscribe_trigger=None) >= 1, "nothing on the page opens the email box"
    assert page.count(data_signin_trigger=None) >= 1, "nothing on the page opens the sign-in box"
    for box, parts in {"subscribe-modal": ("backdrop", "default", "success", "form", "close", "later", "error"),
                       "google-signin": ("backdrop", "close", "error", "controls", "loading"),
                       "feedback": ("fab", "form")}.items():
        for part in parts:
            assert page.count(id=f"{box}-{part}") == 1, f"{box}-{part}"


def test_every_field_of_a_tool_sits_inside_its_form():
    """`tool_started` reads the form around the field that was edited, so a field moved out of its form and tied back to
    it with `form="..."` still submits but is never counted as a start. (A button may sit outside: matching's does.)"""
    outside = [(p.name, m.group(0)[:120]) for p in sorted(TEMPLATES.rglob("*.html"))
               for m in re.finditer(r"<(?:input|select|textarea)\b[^>]*\sform=[^>]*>", p.read_text(encoding="utf-8"))]
    assert not outside, outside


def _fired(tmp_path, html, pathname):
    """(hrefs that sent a cta_click, every internal anchor), the page's own anchors clicked in the real analytics.js."""
    p = _Anchors()
    p.feed(html)
    share = {a.get("href") for t, a, _ in _Tags(html).all if t == "a" and "data-share-method" in a}
    links = [a for a in p.anchors if a["href"].startswith("/") and a["href"] not in share]
    out = _run(tmp_path, pathname=pathname, clicks=[{"href": a["href"], "ancestors": a["ancestors"]} for a in links])
    assert out["thrown"] == [] and set(out["perClick"]) <= {0, 1}
    assert {e[2] for e in _events(out)} == {"cta_click"}
    fired = [a for a, n in zip(links, out["perClick"]) if n]
    assert not [a["href"] for a in fired if {"nav", "footer"} & set(a["ancestors"])]
    return {a["href"].split("?")[0].split("#")[0] for a in fired}


def test_on_the_real_home_and_kundli_pages_every_link_onward_counts_once(client, saved_chart, monkeypatch, tmp_path):
    from astro_ai.routes import kundli as K

    signs = ["aries", "taurus", "gemini", "cancer", "leo", "virgo", "libra", "scorpio", "sagittarius", "capricorn",
             "aquarius", "pisces"]
    home = _fired(tmp_path, client.get("/").text, "/")
    assert {f"/rashifal/{s}" for s in signs} <= home, "the twelve coins"
    assert {"/matching", "/numerology", "/learn/"} <= home, sorted(home)

    monkeypatch.setattr(K, "generate_reading", lambda *a, **k: "## Personality\n" + "Body. " * 60)
    saved_chart()
    r = client.get("/kundli")
    assert r.status_code == 200
    after = _fired(tmp_path, r.text, "/kundli")
    assert {"/ask", "/matching", "/dasha"} <= after, sorted(after)
