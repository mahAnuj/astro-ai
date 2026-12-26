"""Security hardening from the 2026-12-21 review (#2044): #2050, #2051, #2052.

Each test fails on the tree before the fix:
- #2050: production must not serve /docs, /redoc or /openapi.json.
- #2051: every response carries the security headers; htmx is same-origin.
- #2052: the birth name and place are capped server-side and in the inputs.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "src" / "astro_ai" / "templates"


# ─── #2050 ─────────────────────────────────────────────────────────────────


def _docs_urls(env_extra: dict[str, str]) -> list[str]:
    """Import the app in a fresh interpreter and read its three docs URLs."""
    env = {k: v for k, v in os.environ.items() if k != "K_REVISION"}
    env.update(env_extra)
    # The child must import THIS tree's astro_ai, not the editable install's, or a mutation sandbox's
    # edited main.py is invisible to it (#2173: the #2050 row read green there).
    env["PYTHONPATH"] = str(ROOT / "src") + os.pathsep + env.get("PYTHONPATH", "")
    out = subprocess.run(
        [sys.executable, "-c",
         "import astro_ai.main as m; a = m.app;"
         "print(a.docs_url, a.redoc_url, a.openapi_url)"],
        env=env, capture_output=True, text=True, timeout=120, check=True,
    )
    return out.stdout.strip().splitlines()[-1].split()


def test_api_docs_are_off_on_cloud_run():
    assert _docs_urls({"K_REVISION": "bhagya-00001-abc"}) == ["None", "None", "None"]


def test_api_docs_stay_on_locally():
    assert _docs_urls({}) == ["/docs", "/redoc", "/openapi.json"]


# ─── #2051 ─────────────────────────────────────────────────────────────────

_REQUIRED = {
    "x-content-type-options": "nosniff",
    "referrer-policy": "strict-origin-when-cross-origin",
    "x-frame-options": "SAMEORIGIN",
    "content-security-policy": "frame-ancestors 'self'",
}


def _assert_headers(resp):
    for name, value in _REQUIRED.items():
        assert resp.headers.get(name) == value, (resp.request.url, name, resp.headers.get(name))
    ro = resp.headers.get("content-security-policy-report-only", "")
    assert "default-src 'self'" in ro and "object-src 'none'" in ro


def test_security_headers_on_a_page_a_redirect_and_a_404(client):
    _assert_headers(client.get("/health"))
    _assert_headers(client.get("/learn/does-not-exist-2051/"))
    # The trailing-slash redirect is answered by middleware, before any handler.
    _assert_headers(client.get("/kundli/", follow_redirects=False))


def test_htmx_is_served_from_our_origin(client):
    base = (TEMPLATES / "base.html").read_text(encoding="utf-8")
    assert not re.search(r"<script[^>]+https?://unpkg\.com", base)
    m = re.search(r'<script src="(/static/js/htmx-[\d.]+\.min\.js)\?v=', base)
    assert m, "base.html must load htmx from /static"
    resp = client.get(m.group(1))
    assert resp.status_code == 200
    assert resp.text.startswith("var htmx=function()")


# ─── #2052 ─────────────────────────────────────────────────────────────────


def test_clip_helpers():
    from astro_ai.routes.deps import NAME_MAX, PLACE_MAX, clip_name, clip_place

    assert (NAME_MAX, PLACE_MAX) == (80, 120)
    assert clip_name("x" * 81) == "x" * 80
    assert clip_place("y" * 121) == "y" * 120
    assert clip_name("Priya") == "Priya"
    assert clip_name(None) == "" and clip_place("") == ""


def test_numerology_caps_an_over_long_name(client):
    resp = client.post("/numerology", data={"name": "A" * 81, "birth_date": "1990-05-17"})
    assert resp.status_code == 200
    assert "A" * 80 in resp.text
    assert "A" * 81 not in resp.text


def test_every_birth_form_input_carries_maxlength():
    names = {"name", "g_name", "b_name", "bride_name", "groom_name", "name_a", "name_b"}
    places = {"birth_place", "g_birth_place", "b_birth_place", "city",
              "bride_place", "groom_place", "child_place"}
    missing = []
    for path in sorted(TEMPLATES.rglob("*.html")):
        if path.name.startswith("admin_"):
            continue
        for tag in re.findall(r"<input\b[^>]*>", path.read_text(encoding="utf-8"), flags=re.S):
            m = re.search(r'\bname="(?:\{\{ prefix \}\})?([a-z_]+)"', tag)
            if not m or ('type="' in tag and 'type="text"' not in tag):
                continue
            field = m.group(1)
            if "{{ prefix }}" in tag:
                field = {"name": "g_name", "birth_place": "g_birth_place"}.get(field, field)
            want = 80 if field in names else 120 if field in places else None
            if want and f'maxlength="{want}"' not in tag:
                missing.append(f"{path.name}: {field}")
    assert not missing, missing
