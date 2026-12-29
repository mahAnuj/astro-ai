"""Redesign, step 3: the meaning of a word stands beside the line that uses it (meanings.py), and nothing the article says changes."""
from __future__ import annotations

import re
from html import unescape
from pathlib import Path

import pytest

from astro_ai import learn_registry, meanings

ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE = ROOT / "src/astro_ai/knowledge"
NOTE = re.compile(r'<aside class="tika">.*?</aside>', re.S)


def _word(note: str) -> str:
    return unescape(re.search(r"<b>(.*?)</b>", note).group(1))


def _articles():
    return [a for a in learn_registry.all_articles() if not a.path]


def test_no_article_loses_or_changes_a_single_letter(client):
    """The notes come out of every one of the site's articles and leave the author's text exactly as it was."""
    from astro_ai.routes.deps import templates

    def body(slug):
        page = client.get(f"/learn/{slug}/").text
        text = page[page.index('<article class="learn-text'):]
        return text[text.index(">") + 1:text.index("</article>")].strip()

    arts = [a for a in _articles() if not a.slug[-4:].isdigit()]
    with pytest.MonkeyPatch.context() as mp:
        mp.setitem(templates.env.globals, "beside", lambda html, *_: html)
        own = {a.slug: body(a.slug) for a in arts}
    seen = 0
    for a in arts:
        body_now, plain = body(a.slug), own[a.slug]
        assert NOTE.sub("", body_now) == plain, a.slug
        notes = NOTE.findall(body_now)
        seen += len(notes)
        words = [_word(n) for n in notes]
        assert len(words) == len(set(words)) <= meanings.MOST, (a.slug, words)
    assert seen > 250


def test_a_note_comes_right_after_the_block_that_first_uses_the_word():
    html = "<p>Venus is a karaka here.</p>\n<p>Another line.</p>"
    assert meanings.beside(html) == html.replace("here.</p>", 'here.</p><aside class="tika"><p><b>Karaka</b> <span lang="hi">कारक</span></p>'
                                                 "<p>the planet that stands for a subject, as Venus does for marriage.</p></aside>")


@pytest.mark.parametrize("html", [
    "<h2>Karaka and Lagna</h2>",                                           # a heading never carries a note
    '<div class="shlok"><p>Tithi Lagna</p></div>',                         # nor does a verse
    "<p>A karaka (significator) is the planet for a subject.</p>",         # the article says it itself
    "<p>Lagna is the rising sign.</p>",
    "<p>Every aspect of marriage matters.</p>",                            # plain English
    '<p><a href="/learn/lagna-guide/">Read this</a></p>',                  # an address is not a word
])
def test_where_a_note_would_be_noise_there_is_none(html):
    assert meanings.beside(html) == html


def test_a_page_about_a_word_does_not_explain_it_in_the_margin():
    html = "<p>Sade Sati and the karaka of duty.</p>"
    assert "Sade Sati</b>" not in meanings.beside(html, "sade-sati Sade Sati explained")
    assert "Karaka</b>" in meanings.beside(html, "sade-sati Sade Sati explained")


def test_two_notes_are_never_crowded():
    html = "".join(f"<p>{w} here.</p>" for w in ("Lagna", "Tithi", "Kendra", "Nadi", "Paksha", "Yoni"))
    blocks = re.split(r"(?<=</p>)(?=<p>|<aside)", str(meanings.beside(html)))
    at = [i for i, b in enumerate(b for b in blocks if b) if b.startswith("<aside")]
    assert len(at) >= 2 and all(b - a > meanings.APART for a, b in zip(at, at[1:]))


def test_every_meaning_is_short_plain_and_used_that_way_in_a_book_note():
    for m in meanings.MEANINGS.values():
        text = (KNOWLEDGE / m.source).read_text(encoding="utf-8").lower()
        assert any(w in text for w in (m.word.lower(), *m.also)), (m.word, m.source)
        assert len(m.en) <= 110 and m.en.endswith(".") and m.meaning_hi.endswith("।"), m.word
        assert re.search(r"[ऀ-ॿ]", m.hi) and not re.search(r"\b(will|must|always|never|curse is|guarantee)\b", m.en), m.word


def test_a_reader_who_chose_hindi_gets_the_meaning_in_hindi(client):
    """The articles are in English; the note beside one follows the reader's own choice of language."""
    lagna = meanings.MEANINGS["lagna"]
    en, hi = (meanings.beside("<p>The lagna here.</p>", "", lang) for lang in ("en", "hi"))
    assert lagna.en in en and lagna.meaning_hi not in en
    assert f'<p lang="hi">{lagna.meaning_hi}</p>' in hi and lagna.en not in hi
    en, hi = (client.get(f"/learn/diwali-2027/?lang={lang}").text for lang in ("en", "hi"))
    assert "Words on this page" in en and "इस पृष्ठ के शब्द" in hi and "Words on this page" not in hi


def test_the_year_page_keeps_its_own_layout(client):
    page = client.get("/rashifal/2027").text
    assert 'class="tika"' not in page


def test_a_dated_festival_page_keeps_to_its_own_sentences_and_explains_its_words_after_them(client):
    for slug in ("diwali-2027", "chhath-puja-2027", "ganesh-chaturthi-2027"):
        page = client.get(f"/learn/{slug}/").text
        text, after = page[:page.index("</article>")], page[page.index("</article>"):]
        assert 'class="tika"' not in page and "Words on this page" not in text
        words = re.findall(r'<dt class="inline font-semibold text-bhagya-ink">(\w[\w ]*) <span', after)
        assert "Tithi" in words and len(words) == len(set(words)) <= 6, (slug, words)


def test_on_a_computer_the_notes_stand_in_a_margin_and_the_text_keeps_its_column():
    css = (ROOT / "src/astro_ai/templates/learn_article_base.html").read_text(encoding="utf-8")
    wide = css[css.index("@media (min-width: 1024px)"):]
    assert ".learn-text > * { grid-column: 1;" in wide and ".learn-text > .tika { grid-column: 2; grid-row-end: span 2;" in wide


def test_no_article_picture_keeps_the_old_colours():
    """Dark red, brown and warm cream went with the old look (owner, 2026-12-29)."""
    old = re.compile(r"#(9E2B25|78350F|7C2D12|7F1D1D|FAF6EF|FEFBF3|140F1C|B03A22)\b", re.I)
    bad = [p.parent.name for p in (ROOT / "src/astro_ai/static/learn").glob("*/hero.svg") if old.search(p.read_text(encoding="utf-8"))]
    assert bad == []
