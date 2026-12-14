"""The ops-page fixtures follow the clock, not the import (#1850).

`test_ops_trends_page`, `test_ops_overview_kpis_page` and `test_ops_loop_row_tolerance`
date their fixture rows from `datetime.now(IST)`, and the app computes its "last 7
complete IST days" window at REQUEST time. Built once at import, the rows went a day stale
for any process that crossed IST midnight (18:30Z) between collection and the test, and 11
tests failed. Each module now has `_build_fixtures()`, re-run per test by an autouse
fixture. The per-module wiring tests prove the fixture is applied; this proves the builder
really reads the clock, by building at 23:50 IST and again at 00:10 IST the next day.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pytest

import test_ops_loop_row_tolerance
import test_ops_overview_kpis_page
import test_ops_trends_page

BEFORE = datetime(2026, 12, 12, 18, 20, tzinfo=timezone.utc)  # 23:50 IST, Sat 12 Dec
AFTER = datetime(2026, 12, 12, 18, 40, tzinfo=timezone.utc)   # 00:10 IST, Sun 13 Dec

_now = {"at": BEFORE}


class _FrozenDatetime(datetime):
    @classmethod
    def now(cls, tz=None):
        return _now["at"].astimezone(tz) if tz else _now["at"].replace(tzinfo=None)


def _dates(value) -> set[str]:
    """Every readable string `date` in the fixtures: non-dict rows and int dates are skipped."""
    if isinstance(value, dict):
        out = {value["date"]} if isinstance(value.get("date"), str) else set()
        return out.union(*(_dates(v) for v in value.values()))
    if isinstance(value, list):
        return set().union(*(_dates(v) for v in value))
    return set()


@pytest.mark.parametrize("module", [
    test_ops_trends_page,
    test_ops_overview_kpis_page,
    test_ops_loop_row_tolerance,
])
def test_fixture_dates_move_with_the_clock(module, monkeypatch):
    monkeypatch.setattr(module, "datetime", _FrozenDatetime)
    _now["at"] = BEFORE
    first = _dates(module._build_fixtures())
    _now["at"] = AFTER
    second = _dates(module._build_fixtures())
    assert first and first != second, "the builder does not read the clock"
    shifted = {(datetime.strptime(d, "%Y-%m-%d") + timedelta(days=1)).strftime("%Y-%m-%d")
               for d in first}
    assert second == shifted
