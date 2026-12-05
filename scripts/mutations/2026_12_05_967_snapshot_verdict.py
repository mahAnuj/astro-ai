"""#967 item 4: a natal reading born in POST /kundli/snapshot is checked once and filed under its own event type.

Each row removes one rule or one guard and names a DISTINCT test that must go red."""

MUTATIONS = [
    ("#967: the snapshot route checks a reading that came from cache",
     "src/astro_ai/routes/kundli.py",
     '        if _gen["fired"]:\n',
     "        if True:\n",
     "test_a_cached_snapshot_or_a_later_view_is_not_checked_again"),
    ("#967: the snapshot generation is filed as form_kundli",
     "src/astro_ai/routes/kundli.py",
     "                    type=NATAL_SNAPSHOT_EVENT,\n",
     '                    type="form_kundli",\n',
     "test_a_snapshot_generation_is_checked_and_recorded_as_its_own_event_type"),
    ("#967: the snapshot event carries the seeker's name",
     "src/astro_ai/routes/kundli.py",
     '                    data={"lang": lang, "model": llm_providers.last_used_model(), **q},\n',
     '                    data={"lang": lang, "model": llm_providers.last_used_model(), **q,\n'
     '                          "name": details.name},\n',
     "test_the_snapshot_event_is_counts_only"),
    ("#967: a raising checker is no longer swallowed on the snapshot route",
     "src/astro_ai/routes/kundli.py",
     "    except Exception as err:  # noqa: BLE001 — a measurement never breaks the page",
     "    except KeyboardInterrupt as err:  # noqa: BLE001 — a measurement never breaks the page",
     "test_a_raising_checker_still_returns_the_share_link_and_writes_no_event"),
    ("#967: the rate ignores snapshot verdicts",
     "src/astro_ai/profiling.py",
     "natal_quality(kundlis + snap_verdicts)",
     "natal_quality(kundlis)",
     "test_audience_summary_rates_snapshot_verdicts_with_the_form_kundli_ones"),
]
