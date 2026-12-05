"""#967 item 1: the kundli_generated owner alert carries one QUALITY line.

Each row removes one rule or one guard and names a DISTINCT test that must go red."""

MUTATIONS = [
    ("#967: a Hindi reading is rated in the alert (the not-rated guard is gone)",
     "src/astro_ai/notify.py",
     '        if str(lang or "en") != "en":\n',
     "        if False:\n",
     "test_a_hindi_alert_is_not_rated_and_agrees_with_the_weekly_rate"),
    ("#967: the render path stops passing the verdict to the alert",
     "src/astro_ai/routes/kundli.py",
     "                quality=_q,\n",
     "",
     "test_the_alert_carries_the_verdict_of_the_fresh_reading"),
    ("#967: a kind name is printed with its underscore",
     "src/astro_ai/notify.py",
     'kinds = {str(k).replace("_", " "): n\n',
     "kinds = {str(k): n\n",
     "test_every_rule_kind_renders_as_a_name_and_a_count"),
    ("#967: a zero, negative or boolean count is printed as a kind",
     "src/astro_ai/notify.py",
     "if isinstance(n, int) and not isinstance(n, bool) and n > 0}",
     "if isinstance(n, int)}",
     "test_a_zero_or_boolean_count_is_not_printed"),
    ("#967: a malformed verdict raises out of the formatter into the request",
     "src/astro_ai/notify.py",
     "    except Exception as err:  # noqa: BLE001 — a diagnostic never breaks the page",
     "    except KeyboardInterrupt as err:  # noqa: BLE001 — a diagnostic never breaks the page",
     "test_a_malformed_verdict_renders_unchecked_and_never_raises"),
    ("#967: a checker that raised prints nothing instead of `unchecked`",
     "src/astro_ai/notify.py",
     '        if not quality or not isinstance(quality.get("q_ok"), bool):\n'
     '            return "🧪 QUALITY unchecked"\n',
     '        if not quality or not isinstance(quality.get("q_ok"), bool):\n'
     '            return ""\n',
     "test_a_raising_checker_still_alerts_and_the_page_still_renders"),
]
