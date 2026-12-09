"""#1771: GA4's history-change page_view fires on history.pushState, before htmx raises
htmx:pushedIntoHistory, so the page_location must be `set` for the TARGET url before the
original pushState/replaceState runs.

Rows target static/analytics.js, which tests/test_analytics_ask_location.py runs under
Node against a GA4 mimic that reads the URL inside its own history hook. One area file,
a literal list (test_mutation_tables.py requires it)."""

MUTATIONS = [
    ("#1771: pushState is no longer wrapped, so GA4's history hit reads /ask?q=<question>",
     "src/astro_ai/static/analytics.js",
     "    ['pushState', 'replaceState'].forEach(function (name) {\n",
     "    ['replaceState'].forEach(function (name) {\n",
     "test_boosted_ask_push_never_shows_the_question_to_ga4_history_hit"),
    ("#1771: replaceState is no longer wrapped, so a dirty replace reaches GA4",
     "src/astro_ai/static/analytics.js",
     "    ['pushState', 'replaceState'].forEach(function (name) {\n",
     "    ['pushState'].forEach(function (name) {\n",
     "test_replace_state_with_a_dirty_url_is_clean"),
    ("#1771: the wrapper syncs the CURRENT url (location.href) instead of the target",
     "src/astro_ai/static/analytics.js",
     "if (target.origin === location.origin) syncLocation(target.href);",
     "if (target.origin === location.origin) syncLocation();",
     "test_leaving_a_dirty_page_resets_for_the_target_not_the_old_url"),
    ("#1771: the popstate listener is gone, so back/forward onto /ask?q=... is read raw",
     "src/astro_ai/static/analytics.js",
     "    window.addEventListener('popstate', function () {\n",
     "    window.addEventListener('bhagya-no-popstate', function () {\n",
     "test_popstate_restore_of_an_ask_answer_is_clean"),
    ("#1771: the wrapper swallows the page's own pushState (original never called)",
     "src/astro_ai/static/analytics.js",
     "          return orig.apply(this, arguments);\n        };\n        wrapped.bhagyaGa4Wrapped",
     "          return undefined;\n        };\n        wrapped.bhagyaGa4Wrapped",
     "test_the_pages_own_history_call_is_passed_through_untouched"),
    ("#1771: an analytics failure aborts the navigation (the sync is outside try/catch)",
     "src/astro_ai/static/analytics.js",
     "          } catch (err) { /* analytics must never break navigation */ }\n",
     "          } finally { /* analytics must never break navigation */ }\n",
     "test_a_gtag_that_throws_never_breaks_navigation"),
    ("#1771: the wrapper is installed even when GA4 is not configured",
     "src/astro_ai/static/analytics.js",
     "  // ── Microsoft Clarity bootstrap",
     "  if (!cfg.ga4) { var h0 = window.history, o0 = h0 && h0.pushState; if (o0) h0.pushState = function () { return o0.apply(this, arguments); }; }\n  // ── Microsoft Clarity bootstrap",
     "test_analytics_off_leaves_history_unwrapped"),
]
