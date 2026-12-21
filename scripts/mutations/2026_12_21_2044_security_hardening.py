"""#2050, #2051, #2052 (security review #2044). tests/test_security_hardening.py."""

_M = "src/astro_ai/main.py"
_D = "src/astro_ai/routes/deps.py"
_N = "src/astro_ai/routes/numerology.py"
_B = "src/astro_ai/templates/base.html"

MUTATIONS = [
    ("#2050: production keeps serving the interactive docs",
     _M, '_PUBLIC_API_DOCS = not os.environ.get("K_REVISION")', "_PUBLIC_API_DOCS = True",
     "test_api_docs_are_off_on_cloud_run"),
    ("#2051: the security-headers middleware is not installed",
     _M, "app.add_middleware(_SecurityHeadersMiddleware)\n", "",
     "test_security_headers_on_a_page_a_redirect_and_a_404"),
    ("#2051: nosniff is dropped",
     _M, '    (b"x-content-type-options", b"nosniff"),\n', "",
     "test_security_headers_on_a_page_a_redirect_and_a_404"),
    ("#2051: htmx goes back to unpkg",
     _B, '<script src="/static/js/htmx-2.0.4.min.js?v={{ asset_v(\'js/htmx-2.0.4.min.js\') }}" defer></script>',
     '<script src="https://unpkg.com/htmx.org@2.0.4" defer></script>',
     "test_htmx_is_served_from_our_origin"),
    ("#2052: the name cap is lifted",
     _D, 'return (value or "")[:NAME_MAX]', 'return value or ""',
     "test_clip_helpers"),
    ("#2052: POST /numerology stops clipping the name",
     _N, 'name = clip_name((name or "").strip())', 'name = (name or "").strip()',
     "test_numerology_caps_an_over_long_name"),
]
