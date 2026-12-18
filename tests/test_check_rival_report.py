"""The weekly rival-gap check (#1921). Fixtures live in tmp_path; no test reads the real
measurements/rivals.json, because a measurements-only PR skips the suite and would turn main red."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("check_rival_report", ROOT / "scripts" / "check_rival_report.py")
crr = importlib.util.module_from_spec(_spec)
sys.modules["check_rival_report"] = crr
_spec.loader.exec_module(crr)


def _report(tmp_path, body):
    p = tmp_path / "report.md"
    p.write_text(body, encoding="utf-8")
    return str(p)


HEADER = ("| Rival | Page (URL) | Feature | Do we have it? | Buildable? | Demand | Disposition |\n"
          "|---|---|---|---|---|---|---|\n")


def _table(hosts, pages_per_host, tail=""):
    rows = [f"| R{h} | https://www.rival{h}.com/page{n} | f | no | x | y | z |"
            for h in range(hosts) for n in range(pages_per_host)]
    return "## Rival gaps\n\n" + HEADER + "\n".join(rows) + "\n" + tail + "\n## Next\n"


def _rivals_file(tmp_path, n=4):
    p = tmp_path / "rivals.json"
    p.write_text(json.dumps({"rivals": [
        {"name": f"R{i}", "pages": [{"url": f"https://www.rival{i}.com/page0"}]} for i in range(n)]}))
    return str(p)


def test_a_report_without_the_section_fails(tmp_path):
    assert crr.main([_report(tmp_path, "# Report\n\nNothing about rivals.\n")]) == 1


def test_a_declared_not_run_fails_and_prints_the_reason(tmp_path, capsys):
    body = "## Rival gaps\n\nRival step: NOT RUN — all four hosts returned HTTP 403\n"
    assert crr.main([_report(tmp_path, body)]) == 1
    assert "all four hosts returned HTTP 403" in capsys.readouterr().out
    assert crr.main([_report(tmp_path, "## Rival gaps\n\nRival step: NOT RUN\n")]) == 1
    assert "no reason" in capsys.readouterr().out


def test_below_the_bar_fails(tmp_path):
    assert crr.main([_report(tmp_path, _table(3, 4))]) == 1   # 3 hosts, 12 urls
    assert crr.main([_report(tmp_path, _table(4, 2))]) == 1   # 4 hosts, 8 urls
    assert crr.main([_report(tmp_path, _table(4, 2, "| R0 | https://www.rival0.com/page0 | f | no | x | y | z |"))]) == 1


def test_the_bar_passes(tmp_path, capsys):
    assert crr.main([_report(tmp_path, _table(4, 3))]) == 0   # 12 pages
    assert "12 rival pages across 4 rivals" in capsys.readouterr().out
    same = HEADER + "\n".join(f"| R{n % 4} | https://www.rival{n % 4}.com/same | f | no | x | y | z |"
                              for n in range(12))
    assert crr.main([_report(tmp_path, "## Rival gaps\n\n" + same + "\n")]) == 1   # distinct, not rows


def test_blocked_pages_do_not_count(tmp_path, capsys):
    """QA 2026-12-18: a run where every fetch failed passed with 12 `Blocked:` lines."""
    blocked = "\n".join(f"Blocked: https://www.rival{h}.com/p{n} HTTP 404" for h in range(4) for n in range(3))
    body = "## Rival gaps\n\n" + HEADER + "\n" + blocked + "\n"
    assert crr.main([_report(tmp_path, body), "--rivals", _rivals_file(tmp_path)]) == 1
    assert crr.main([_report(tmp_path, body)]) == 1
    assert "0 rivals" in capsys.readouterr().out
    assert crr.main([_report(tmp_path, _table(4, 3, blocked)), "--rivals", _rivals_file(tmp_path)]) == 0  # 12 table rows pass; the Blocked lines add nothing


def test_our_own_urls_in_the_have_it_column_do_not_count(tmp_path):
    rows = "\n".join(f"| R{n % 3} | https://www.rival{n % 3}.com/p{n} | f | https://shubhagya.com/learn/a{n} | x | y | z |"
                     for n in range(12))
    assert crr.main([_report(tmp_path, "## Rival gaps\n\n" + HEADER + rows + "\n")]) == 1   # 3 rivals
    ours = "\n".join(f"| Us | https://shubhagya.com/learn/a{n} | f | no | x | y | z |" for n in range(12))
    assert crr.main([_report(tmp_path, _table(3, 4, ours))]) == 1   # our host is not a 4th rival


def test_hosts_outside_rivals_json_do_not_count(tmp_path):
    """The prompt says never guess a rival URL; with --rivals the check enforces it."""
    report = _report(tmp_path, _table(4, 3))                         # rival0..3.com, 12 pages
    assert crr.main([report, "--rivals", _rivals_file(tmp_path)]) == 0
    assert crr.main([report, "--rivals", _rivals_file(tmp_path, 4)]) == 0
    p = tmp_path / "other.json"
    p.write_text(json.dumps({"rivals": [
        {"name": f"X{i}", "pages": [{"url": f"https://www.other{i}.com/"}]} for i in range(4)]}))
    assert crr.main([report, "--rivals", str(p)]) == 1               # none of the 12 are on listed hosts
    p.write_text(json.dumps({"rivals": [
        {"name": "A", "pages": [{"url": "https://www.rival0.com/"}, {"url": "https://www.rival1.com/"}]},
        {"name": "B", "pages": [{"url": "https://www.rival2.com/"}]},
        {"name": "C", "pages": [{"url": "https://www.rival3.com/"}]},
        {"name": "D", "pages": [{"url": "https://www.rival4.com/"}]}]}))
    assert crr.main([report, "--rivals", str(p)]) == 1               # rival0 and rival1 are one rival


def test_a_missing_or_empty_report_is_exit_2_not_a_pass(tmp_path):
    assert crr.main([str(tmp_path / "nope.md")]) == 2
    assert crr.main([_report(tmp_path, "  \n")]) == 2


def test_the_rivals_file_is_validated(tmp_path):
    report = _report(tmp_path, _table(4, 3))
    good = {"rivals": [{"name": f"R{i}", "pages": [{"url": f"https://www.rival{i}.com/"}]} for i in range(4)]}
    p = tmp_path / "rivals.json"
    p.write_text(json.dumps(good))
    assert crr.main([report, "--rivals", str(p)]) == 0
    p.write_text("{not json")
    assert crr.main([report, "--rivals", str(p)]) == 1
    p.write_text(json.dumps({"rivals": good["rivals"][:3]}))
    assert crr.main([report, "--rivals", str(p)]) == 1
    bad = {"rivals": [{"name": f"R{i}", "pages": [{"url": f"http://r{i}.com/"}]} for i in range(4)]}
    p.write_text(json.dumps(bad))
    assert crr.main([report, "--rivals", str(p)]) == 1


def test_only_the_page_column_is_read(tmp_path):
    """A rival URL quoted in another column (a row whose page was never fetched) is not a page covered."""
    ok = [f"| R{n % 3} | https://www.rival{n % 3}.com/p{n} | f | no | x | y | z |" for n in range(12)]
    quoted = [f"| R3 | not fetched | f | see https://www.rival3.com/q{n} | x | y | z |" for n in range(3)]
    body = "## Rival gaps\n\n" + HEADER + "\n".join(ok + quoted) + "\n"
    assert crr.main([_report(tmp_path, body), "--rivals", _rivals_file(tmp_path)]) == 1   # R3 never fetched


def test_a_data_row_starting_with_page_is_not_a_header(tmp_path):
    """QA round 2: a Feature cell 'Page per city ...' moved the column and failed a good report."""
    rows = [f"| R{n % 4} | https://www.rival{n % 4}.com/p{n} | f | no | x | y | z |" for n in range(12)]
    rows[3] = "| R3 | https://www.rival3.com/p3 | Page per city with sunrise times | no | x | y | Page already covered |"
    body = "## Rival gaps\n\n" + HEADER + "\n".join(rows) + "\n"
    assert crr.main([_report(tmp_path, body), "--rivals", _rivals_file(tmp_path)]) == 0
    assert crr.main([_report(tmp_path, body)]) == 0
