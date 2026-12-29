"""The look before "Mool and Tika" is gone: its names, its pictures and its small capitals.

A class built from a retired name (`bg-bhagya-sindoor`, `font-marcellus`) emits no rule, so the element loses its colour with
nothing in the browser to say so. An agent copying an older branch or an older decision is the likely way back.
"""
from __future__ import annotations

import importlib.util
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "src/astro_ai/templates"


def _gate():
    spec = importlib.util.spec_from_file_location("verify_css_build", ROOT / "scripts/verify_css_build.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_every_brand_colour_and_face_in_use_is_defined():
    assert _gate().gate_3_palette_complete() == []


@pytest.mark.parametrize("line", ['<p class="bg-bhagya-sindoor">x</p>', '<h1 class="font-marcellus">x</h1>', '<p class="text-bhagya-cream-2">x</p>'])
def test_a_retired_name_turns_the_gate_red(tmp_path, monkeypatch, line):
    mod = _gate()
    (tmp_path / "page.html").write_text(line, encoding="utf-8")
    real = mod._token_uses()
    monkeypatch.setattr(mod, "TEMPLATES", tmp_path)
    monkeypatch.setattr(mod, "REPO_ROOT", tmp_path)
    found = mod._token_uses()
    assert len(found) == 1 and not set(found) & set(real), found
    monkeypatch.setattr(mod, "_token_uses", lambda: {**real, **found})
    assert len(mod.gate_3_palette_complete()) == 1


@pytest.mark.parametrize("path", ["/", "/?lang=hi", "/rashifal", "/hi/rashifal", "/panchang", "/matching", "/muhurat", "/numerology", "/learn/"])
def test_no_page_draws_from_the_old_look(client, path):
    html = client.get(path).text
    body = re.sub(r"<(script|style)\b.*?</\1>", "", html, flags=re.S)
    for gone in ("#8B2F2F", "#FAF6EF", "Marcellus", "Manrope", "/static/rashi/"):
        assert gone.lower() not in body.lower(), gone
    assert not re.search(r'class="[^"]*(?<![\w-])uppercase(?![\w-])', body), "small capitals are not part of this look"
