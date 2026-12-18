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


def _table(hosts, pages_per_host):
    rows = [f"| R{h} | https://www.rival{h}.com/page{n} | f | no | x | y | z |"
            for h in range(hosts) for n in range(pages_per_host)]
    return "## Rival gaps\n\n" + "\n".join(rows) + "\n\n## Next\n"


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
    assert crr.main([_report(tmp_path, "## Rival gaps\n\n" + "\n".join(
        f"https://www.rival{h}.com/p{n}" for h in range(4) for n in range(2)) + "\nhttps://www.rival0.com/p0\n"
        )]) == 1   # 4 hosts, 8 distinct urls
    nine = "## Rival gaps\n\n" + "\n".join(
        f"https://www.rival{n % 4}.com/p{n}" for n in range(9)) + "\n"
    assert crr.main([_report(tmp_path, nine)]) == 1   # 4 hosts, 9 urls


def test_the_bar_passes(tmp_path, capsys):
    ten = "## Rival gaps\n\n" + "\n".join(f"| https://www.rival{n % 4}.com/p{n}) |" for n in range(10)) + "\n"
    assert crr.main([_report(tmp_path, ten)]) == 0
    assert "10 rival pages across 4 rivals" in capsys.readouterr().out
    same = "## Rival gaps\n\n" + "\n".join(f"https://www.rival{n % 4}.com/same" for n in range(12)) + "\n"
    assert crr.main([_report(tmp_path, same)]) == 1   # distinct count, not rows


def test_a_missing_or_empty_report_is_exit_2_not_a_pass(tmp_path):
    assert crr.main([str(tmp_path / "nope.md")]) == 2
    assert crr.main([_report(tmp_path, "  \n")]) == 2


def test_the_rivals_file_is_validated(tmp_path):
    report = _report(tmp_path, _table(4, 3))
    good = {"rivals": [{"name": f"R{i}", "pages": [{"url": f"https://r{i}.com/"}]} for i in range(4)]}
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
