"""#2133: the sentence "the waxing fortnight carries the same month name under both counts" is this site's own
derivation (knowledge/vedic_reference.md, "Addendum to section 29.6"), not a quoted rule, so every page and FAQ answer
that states it must say so. A new #2048 festival slice that copies the old unhedged wording fails here.

This is a source-text check, not a page render: the template files and the registry are read as written, so a page
cannot pass by being absent from the app's route table."""
import re
from pathlib import Path

_SRC = Path(__file__).resolve().parent.parent / "src" / "astro_ai"
_LEARN = _SRC / "templates" / "learn"
_HEDGE_HTML = "this site&rsquo;s reading of the two month-end conventions"
_HEDGE_REG = "this site's reading of the two month-end conventions"
# The sentence's shape on a page: the Shukla (waxing) claim. The Krishna paragraph ("does not carry") and the
# pages that deliberately omit it ("is deliberately omitted") are not this claim. The second branch is the Holi
# page's phrasing (#2227), which must start at "counted" so the hedge check below reads the text just before it.
_CLAIM = re.compile(
    r"the\s+waxing\s+fortnight\s+carries\s+the\s+same\s+month\s+name"
    r"|counted\s+amanta,\s+it\s+is\s+the\s+same\s+full\s+moon\s+and\s+carries\s+the\s+same\s+name", re.I)
# Any wording of the claim, to catch a paraphrase _CLAIM does not match. "carries", not "carr(y|ies)": the Krishna
# paragraph says "does not carry the same month name" and is not the claim.
_ANY_WORDING = re.compile(r"carries\s+the\s+same\s+(?:month\s+)?name", re.I)


def _flat(text):
    return " ".join(text.split())


def test_every_learn_page_that_states_the_waxing_fortnight_month_name_rule_hedges_it():
    stating = []
    for p in sorted(_LEARN.glob("*.html")):
        text = p.read_text(encoding="utf-8")
        # Template comments ({# ... #}) discuss the sentence; only the rendered body is the claim.
        body = re.sub(r"\{#.*?#\}", "", text, flags=re.S)
        flat = _flat(body)
        # A paraphrase that _CLAIM misses would pass unhedged, so every wording on the page must be a _CLAIM hit.
        assert len(_ANY_WORDING.findall(flat)) == len(_CLAIM.findall(flat)), p.name
        for m in _CLAIM.finditer(flat):
            stating.append(p.name)
            lead = _flat(body)[max(0, m.start() - len(_HEDGE_HTML) - 4):m.start()].lower()
            assert lead.rstrip(", ").endswith(_HEDGE_HTML), (p.name, lead)
    # The 14 pages that state it as of #2133, plus Holi (#2227); a page may drop the sentence, but the count must not
    # silently fall to 0.
    assert len(stating) >= 15, stating


def test_every_registry_faq_answer_that_states_the_rule_hedges_it():
    text = _flat((_SRC / "learn_registry.py").read_text(encoding="utf-8"))
    found = 0
    for m in _CLAIM.finditer(text):
        found += 1
        assert text[max(0, m.start() - len(_HEDGE_REG) - 4):m.start()].lower().rstrip(", ").endswith(_HEDGE_REG), \
            text[max(0, m.start() - 160):m.end() + 40]
    assert found >= 8, found


def test_the_derivation_the_pages_point_to_is_in_the_knowledge_file_and_says_it_is_derived():
    ref = (_SRC / "knowledge" / "vedic_reference.md").read_text(encoding="utf-8")
    i = ref.index("### Addendum to section 29.6")
    section = ref[i:]
    assert "derived, not quoted; #2133" in section.splitlines()[0]
    assert "not a quoted classical rule, and no held book states it" in section
    assert "this site's and not the book's" in section
