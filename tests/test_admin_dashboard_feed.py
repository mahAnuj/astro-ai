"""#1896: the /admin "Recent activity" feed shows only the event types it can render.

`signin` (routes/account.py) and `natal_snapshot_verdict` (routes/kundli.py) are counters with no
feed row. Unfiltered, each fell through to the template's `•` branch as a raw `{}` bullet and
displaced real submissions from the 10 rows.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from astro_ai import events, llm_stats, profiling
from astro_ai.routes import admin

TEMPLATE = Path(admin.__file__).resolve().parent.parent / "templates" / "admin_dashboard.html"


@pytest.fixture(autouse=True)
def _env(monkeypatch, tmp_path):
    monkeypatch.setenv("ADMIN_PASSWORD", "bhagya-dev")
    monkeypatch.delenv("BHAGYA_STORAGE_BUCKET", raising=False)
    monkeypatch.setattr(llm_stats, "_LOCAL_FALLBACK_DIR", tmp_path / "stats")
    # A private local event store, as tests/test_signin_event.py does.
    monkeypatch.setattr(events, "_LOCAL_FALLBACK_DIR", tmp_path / "events")
    monkeypatch.setattr(events.storage, "get_json", lambda *a, **k: None)
    events.hot_cache.clear()
    monkeypatch.setattr(events, "_TODAY_TTL_S", 0)
    yield
    events.hot_cache.clear()


def _feed(client) -> str:
    r = client.get("/admin", auth=("admin", "bhagya-dev"))
    assert r.status_code == 200
    i = r.text.index("Recent activity</h2>")
    return r.text[i: r.text.index("</section>", i)]


def test_counters_do_not_displace_or_pollute_the_real_rows(client):
    events.record(type="form_kundli", data={"name": "Sentinel Kundli 1896", "birth_date": "1990-01-01"})
    events.record(type="form_ask", data={"question": "Sentinel question 1896?", "answer": "ok"})
    events.record(type="error", data={"where": "sentinel_where_1896", "message": "boom"})
    for _ in range(12):
        events.record(type="signin")
    for _ in range(2):
        events.record(type=profiling.NATAL_SNAPSHOT_EVENT, data={"q_1896": "x"})
    html = _feed(client)
    assert "Sentinel Kundli 1896" in html
    assert "Sentinel question 1896?" in html
    assert "sentinel_where_1896" in html
    assert '<span class="truncate block">{}</span>' not in html
    assert "natal_snapshot_verdict" not in html
    assert "q_1896" not in html


def test_the_feed_is_still_ten_real_rows_under_a_burst_of_counters(client):
    for n in range(11):
        events.record(type="form_ask", data={"question": f"Sentinel ask {n:02d} 1896?"})
    for _ in range(15):
        events.record(type="signin")
    html = _feed(client)
    assert len(re.findall(r"<li\b", html)) == 10
    assert "Sentinel ask 10 1896?" in html  # newest
    assert "Sentinel ask 00 1896?" not in html  # oldest fell off the limit, not to a counter


def test_every_feed_type_is_one_the_template_renders():
    src = TEMPLATE.read_text(encoding="utf-8")
    m = re.search(r"\{% set _type_map = \{(.*?)\} %\}", src)
    assert m, "the template's _type_map moved; update this guard"
    keys = set(re.findall(r"'(\w+)':\s*\(", m.group(1)))
    assert set(admin._FEED_TYPES) <= keys, set(admin._FEED_TYPES) - keys
