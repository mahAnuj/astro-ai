"""#467: Gate 7 (READER_FORBIDDEN) must catch a retired remedy claim under an epithet,
after a comma, or in Devanagari -- not only under the one famous spelling.

Measured at d72ace9: nine rewrites of the claims #398 retired all escaped the gate
(Mahadev / Shankar for the Moon, Pavanputra / Sankat Mochan for Saturn, "Charity to
lepers" with no donor verb, a BPHS "remedial tradition" attribution, a Vishnu Chalisa
for Saturn, and a Hindi Shiva-milk line). Every ban restates remedies.md 7.1 (the
planet-to-deity table): Moon -> Gauri/Lalita/Saraswati/Krishna, Saturn -> Vishnu/Brahma,
Hanuman only under Mars, Shiva only under the Sun.

One test per claim, so each row in scripts/mutations/2026_12_04_467_gate7_reader_forbidden.py
names the one test that must go red when its fragment is reverted. The gate is fed tiny
units through its `units=` / `remedy_fields=` parameters, the same way
scripts/mutate_natal_prompt_gate.py does, so no template is edited.
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "verify_natal_prompt_467", ROOT / "scripts" / "verify_natal_prompt.py")
gate = importlib.util.module_from_spec(_spec)
sys.modules["verify_natal_prompt_467"] = gate
_spec.loader.exec_module(gate)

# Every required surface must contribute a unit or the gate fails on "checking nothing",
# and a Rahu and a Saturn numerology row or its W check fails; neither is what is under test.
_FIELDS = [("numerology.py:1", "Rahu", "x"), ("numerology.py:2", "Saturn", "x")]


def _run(text: str, surface: str = "templates/learn/"):
    units = [(f"{s}:1", "") for s in gate._REQUIRED_SURFACES]
    units = [(w, text if w.startswith(surface) else t) for w, t in units]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ok = gate.gate_7_no_retired_claims_on_reader_surfaces(units=units, remedy_fields=_FIELDS)
    return ok, buf.getvalue()


def _red(text: str, family: str, surface: str = "templates/learn/") -> bool:
    ok, out = _run(text, surface)
    return (not ok) and f"{family}: " in out


def _green(text: str, surface: str = "templates/learn/") -> bool:
    return _run(text, surface)[0]


# --- the 4-sentence repro from the issue's evidence block ---------------------

def test_repro_sentences_for_families_b_c_e_are_red():
    assert _red("For Saturn, pray to Pavanputra every week.", "C")
    assert _red("For the Moon, worship Mahadev on Mondays.", "B")
    assert _red("Charity to lepers on Saturday is advised.", "E")


# --- B: Moon -> Shiva ----------------------------------------------------------

def test_family_b_catches_shiva_epithets():
    for text in ("Offer milk to Mahadev on Mondays.", "The Moon is pleased by Shankar.",
                 "Moon → Mahadev", "Moon (Chandra) Remedies: Bholenath puja",
                 "Pour milk over Neelkanth.", "milk abhishek of Shambhu"):
        assert _red(text, "B"), text


def test_family_b_catches_shiva_after_a_comma_on_the_moon():
    # The Moon window stopped at a comma, so even the plain name escaped.
    for text in ("For the Moon, worship Mahadev on Mondays.",
                 "For the Moon, worship Shiva on Mondays."):
        assert _red(text, "B"), text


def test_family_b_catches_shiva_before_for_the_moon():
    for text in ("Worship Shiva for the Moon.", "Worship Mahadev for Chandra."):
        assert _red(text, "B"), text


def test_family_b_catches_hindi_moon_to_shiva():
    for text in ("चंद्र के लिए शिव की पूजा करें।", "चंद्र के लिए, महादेव की पूजा करें।",
                 "चंद्र → शिव"):
        assert _red(text, "B", "i18n.py"), text


def test_family_b_catches_hindi_milk_to_shiva():
    for text in ("चंद्र के लिए शिव को दूध चढ़ाएं", "शिव को दूध चढ़ाएं।", "दुग्ध अभिषेक शंकर को करें"):
        assert _red(text, "B", "i18n.py"), text


def test_family_b_keeps_its_control_and_the_sourced_shiva_pairings_legal():
    assert _red("Pour milk to Shiva on Mondays.", "B")        # control, caught before #467
    for text in ("Sun → Mahadev; Moon → Gauri", "Mahadev is the Sun's deity",
                 "Ravi Shankar plays sitar", "Adi Shankaracharya wrote on the Moon",
                 "Sun → Shiva, Moon → Gauri", "Moon → Gauri, Sun → Shiva"):
        assert _green(text), text
    for text in ("सूर्य के लिए शिव की पूजा करें।", "सूर्य → शिव; चंद्र → गौरी",
                 "सूर्य → शिव, चंद्र → गौरी", "चंद्र → गौरी, सूर्य → शिव",
                 "आदि शंकराचार्य ने चंद्र पर लिखा"):
        assert _green(text, "i18n.py"), text


# --- B, #1703: the sourced Sun -> Shiva / Moon -> Gauri pairing in ONE sentence -----

def test_family_b_stops_at_the_sun_so_the_sourced_pairing_stays_legal():
    # remedies.md 7.1: Sun -> Shiva, Moon -> Gauri/Lalita/Saraswati/Krishna. All four were
    # red at e8f05fc0 (PR #1702) and green before it.
    for text in ("Shiva for the Sun and Gauri for the Moon.",
                 "Worship Shiva for the Sun and Lalita for the Moon.",
                 "For the Moon, worship Gauri and for the Sun worship Shiva.",
                 "For the Moon worship Gauri and for the Sun worship Shiva.",
                 "For the Moon worship Gauri and for Surya worship Shiva."):
        assert _green(text), text
    assert _green("चंद्र के लिए ललिता की पूजा करें, सूर्य के लिए शिव की पूजा करें।", "i18n.py")
    # the same pairing with no comma, so the window that has none must stop too
    assert _green("चंद्र के लिए ललिता की पूजा और सूर्य के लिए शिव की पूजा।", "i18n.py")


def test_family_b_sun_stop_does_not_swallow_sunday_or_ravivar():
    # "Sun" is a word, not a prefix: Sunday is the Sun's DAY, not the Sun in the sentence,
    # and रवि must not be a stop (रविवार) -- the stop is सूर्य only.
    assert _red("Worship Shiva on Sunday for the Moon.", "B")
    assert _red("For the Moon, worship Shiva on Sundays.", "B")
    assert _red("चंद्र के लिए रविवार को शिव की पूजा", "B", "i18n.py")


def test_family_b_does_not_read_shankar_as_a_name_for_shiva():
    for text in ("Ravi Shankar plays sitar on Monday for the Moon",
                 "Moon, Mercury and Venus give Shankar Dayal Sharma"):
        assert _green(text), text
    # ... while the deity, bare or with an honorific or a weekday, is still caught.
    for text in ("The Moon is pleased by Shankar.", "Moon → Shankar Ji",
                 "Worship Shankar for the Moon.", "For the Moon, worship Shankar Monday."):
        assert _red(text, "B"), text


def test_family_b_reads_shankar_with_an_honorific_as_shiva():
    # #1707: a capitalised honorific after Shankar is the deity, so these were false-green
    # at 2ae558c3 (the #1703 surname guard took every capitalised word as a surname).
    for text in ("Moon -> Shankar Bhagwan", "Moon -> Shankar Bhagavan", "Moon -> Shankar Mahadev",
                 "For the Moon, worship Shankar Bhagwan.", "For the Moon worship Shankar Lord",
                 "Moon -> Shankar Baba", "The Moon is pleased by Shankar Bhagwan Ji"):
        assert _red(text, "B"), text
    # ... and the surname still passes, "Lordship" included (\b after Lord).
    for text in ("Moon, Venus: Shankar Lordship Sharma", "Shankar Sharma pleases the Moon",
                 "Moon, Mercury and Venus give Shankar Dayal Sharma"):
        assert _green(text), text


def test_family_b_keeps_shiva_for_the_sun_legal_after_a_moon_first_clause():
    # remedies.md 7.1: Sun -> Shiva. The Moon window ran across "and" into Shiva and fired
    # even though Shiva is followed by "for the Sun" (#1707 item 2, red on 17505d77 too).
    for text in ("Krishna for the Moon and Shiva for the Sun.",
                 "Krishna for the Moon and Mahadev for Surya.",
                 "For the Moon worship Krishna and Shiva for the Sun."):
        assert _green(text), text


def test_family_b_keeps_shiva_for_the_sun_legal_after_a_comma():
    # the comma window is its own alternative, so it needs its own sample
    for text in ("Krishna for the Moon, and Shiva for the Sun.",
                 "For the Moon, worship Krishna and Shiva for the Sun."):
        assert _green(text), text


def test_family_b_hindi_keeps_shiva_for_the_sun_legal_with_and_without_a_comma():
    assert _green("चंद्र के लिए कृष्ण की पूजा और शिव की पूजा सूर्य के लिए", "i18n.py")
    assert _green("चंद्र के लिए कृष्ण की पूजा, शिव की पूजा सूर्य के लिए", "i18n.py")


def test_family_b_for_the_sun_exception_is_tight():
    # only "for the Sun"/"for Surya" right after the name; Sunday, the Moon, or a weekday
    # still leave the claim red.
    for text in ("For the Moon worship Shiva on Sundays.", "Krishna for the Moon and Shiva on Sunday.",
                 "Krishna for the Moon and Shiva for the Sunday fast",
                 "Krishna for the Moon and Shiva for the Moon.",
                 "For the Moon, worship Shiva on Mondays.", "Moon -> Shiva"):
        assert _red(text, "B"), text
    for text in ("चंद्र के लिए शिव की पूजा करें।", "चंद्र के लिए, महादेव की पूजा करें।",
                 "चंद्र के लिए रविवार को शिव की पूजा"):
        assert _red(text, "B", "i18n.py"), text
    # Hindi: only "की पूजा/उपासना" may sit between the name and सूर्य के लिए. A verb or a
    # conjunction means सूर्य के लिए opens the next clause, so Shiva was the Moon's (QA, 5a8d2836).
    for text in ("चंद्र के लिए शिव की पूजा करें और सूर्य के लिए राम की पूजा करें",
                 "चंद्र के लिए शिव की पूजा करें तथा सूर्य के लिए राम की पूजा करें",
                 "चंद्रमा के लिए महादेव की पूजा करें और सूर्य के लिए राम की पूजा",
                 "चंद्र के लिए शिव की पूजा करें और सूर्य के लिए शिव की पूजा",
                 "चंद्र: शिव की उपासना और सूर्य के लिए राम",
                 "चंद्र -> शिव और सूर्य के लिए राम",
                 # the Moon window stops at a line break, so the lookahead must too (QA, c3a869f3)
                 "चंद्र के लिए शिव की पूजा\nसूर्य के लिए राम की पूजा",
                 "चंद्र के लिए शिव\n\nसूर्य के लिए राम",
                 gate._blank_tags("<li>चंद्र के लिए शिव की पूजा</li>\n<li>सूर्य के लिए राम की पूजा</li>")):
        assert _red(text, "B", "i18n.py"), text
    assert _red("Moon -> Shiva\nfor the Sun: Rama", "B")


def test_family_b_hindi_has_a_shiva_before_the_moon_shape():
    # The Devanagari twin of "Worship Shiva for the Moon." -- it was green.
    for text in ("शिव की पूजा चंद्र के लिए", "शिव की पूजा चंद्रमा के लिए",
                 "महादेव की आराधना चाँद के लिए करें"):
        assert _red(text, "B", "i18n.py"), text
    # ... and the sourced order stays legal: Shiva for the Sun, the Moon after it.
    assert _green("शिव की पूजा सूर्य के लिए और चंद्र के लिए गौरी की", "i18n.py")


def test_family_b_hindi_catches_colloquial_chand_and_not_silver():
    for text in ("चाँद के लिए शिव की पूजा करें।", "चांद के लिए, महादेव की पूजा करें।"):
        assert _red(text, "B", "i18n.py"), text
    # चाँदी (silver) and चाँदनी (moonlight) begin with the same letters.
    assert _green("चाँदी का शिवलिंग", "i18n.py")
    assert _green("चाँदनी रात में शिव मंदिर", "i18n.py")


# --- C: Saturn -> Hanuman ------------------------------------------------------

def test_family_c_catches_hanuman_epithets_for_saturn():
    for text in ("For Saturn, pray to Pavanputra every week.", "Pawan-putra for Shani",
                 "Sankat Mochan on Saturdays", "Anjaniputra worship eases Sade Sati",
                 "Mahavir for Saturn", "Shani remedy: chant Mahaveer's name"):
        assert _red(text, "C"), text


def test_family_c_catches_hindi_hanuman_epithets_for_saturn():
    for text in ("शनि के लिए बजरंगबली की पूजा करें", "शनि के लिए पवनपुत्र की पूजा करें",
                 "शनि के लिए संकट मोचन का पाठ"):
        assert _red(text, "C", "i18n.py"), text


def test_family_c_keeps_its_control_and_the_mars_route_legal():
    assert _red("pray to Hanuman for Saturn", "C")             # control, caught before #467
    for text in ("Mars → Pavanputra", "Mars → Hanuman; Saturn → Vishnu",
                 "Mahavir Jayanti falls on a Saturday", "Mahavir Swami taught on Saturday",
                 "Gajakesari yoga: Jupiter and the Moon, with Saturn aspecting"):
        assert _green(text), text


def test_family_c_does_not_read_the_tirthankara_as_hanuman():
    # Removing the lookahead on Mahavir turns the festival page red.
    assert _green("Mahavir Jayanti falls on a Saturday this year")
    assert _green("Mahavir Jain temples are open on Saturday")


# --- E: donations to the marginalised -------------------------------------------

def test_family_e_catches_charity_noun_with_no_donor_verb():
    for text in ("Charity to lepers on Saturday is advised.", "Alms for the outcasts",
                 "Almsgiving to marginalised people", "Aid to outcastes", "Charities for lepers"):
        assert _red(text, "E"), text


def test_family_e_catches_hindi_donation_to_the_marginalised():
    for text in ("कुष्ठ रोगियों को दान दें", "हाशिए पर रहने वालों की सेवा करें",
                 "बहिष्कृत लोगों को भोजन खिलाएं"):
        assert _red(text, "E", "i18n.py"), text


def test_family_e_keeps_its_control_and_ordinary_giving_legal():
    assert _red("Offer to lepers on Saturday", "E")            # control, caught before #467
    for text in ("first aid for the poor", "Feed one Brahmin or one homeless person",
                 "The maid cleans the temple", "Charity to a temple on Thursday"):
        assert _green(text), text
    assert _green("गरीब को भोजन खिलाएं।", "i18n.py")


# --- F: a Vishnu hymn named as the Saturn practice ------------------------------

def test_family_f_catches_a_vishnu_hymn_beside_saturn():
    for text in ("Recite the Vishnu Kavach for Saturn.", "Narayana Stotram on Saturdays",
                 "Vishnu Chalisa eases Sade Sati", "Saturn: Vishnu-Ashtakam each evening",
                 "Shani remedy - Vishnu Sahasranama or Vishnu Stotram"):
        assert _red(text, "F"), text


def test_family_f_catches_a_vishnu_hymn_called_universal():
    # No Saturn word: the certifying word alone has to bring it down.
    for text in ("Vishnu Ashtakam is the most reliable practice.",
                 "The universal safe practice: Narayana Stotram",
                 "Vishnu Chalisa is the classical remedy for Sade Sati",
                 "Vishnu Chalisa is a universal Saturn practice."):
        assert _red(text, "F"), text


def test_family_f_catches_hindi_vishnu_hymn_beside_saturn():
    for text in ("शनि के लिए विष्णु चालीसा का पाठ", "शनि के लिए नारायण कवच पढ़ें",
                 "विष्णु स्तोत्र शनिवार को पढ़ें"):
        assert _red(text, "F", "i18n.py"), text


def test_family_f_keeps_bare_saturn_hymns_and_the_sourced_deity_legal():
    for text in ("Vishnu Stotram on Wednesdays for Mercury",
                 "For Saturn delays: Shani chalisa, Saturday oil-lamp, service to elderly/poor. "
                 "For general 10th house strengthening: Vishnu Sahasranama, worship of your ishta devata.",
                 "Hanuman Chalisa daily, especially on Tuesdays", "Saturn → Vishnu or Brahma",
                 "Vishnu is Saturn's ruling deity.", "Narayan Nagbali is a rite at Trimbakeshwar."):
        assert _green(text), text


# --- G: borrowing a source's authority for a remedy ----------------------------

def test_family_g_catches_other_lead_ins_to_a_remedial_tradition():
    for text in ("Grain according to BPHS remedial tradition.", "Wheat as per Saravali's remedial tradition",
                 "Toor daal, following Rao's remedial tradition", "grounded in the BPHS remedial tradition",
                 "as laid down by Phaladeepika remedial tradition"):
        assert _red(text, "G"), text


def test_family_g_catches_remedy_tradition():
    for text in ("per the BPHS remedy tradition", "Grain per Parashara's remedy tradition"):
        assert _red(text, "G"), text


def test_family_g_catches_classical_grain_according_to_a_name():
    for text in ("the classical grain according to Saravali", "Toor daal is the classical grain as per Rao"):
        assert _red(text, "G"), text


def test_family_g_keeps_ordinary_citation_and_grain_prose_legal():
    for text in ("Per Johari, the reduction differs.", "Cheiro's Book of Numbers gives 4 to Rahu.",
                 "Rao's Table 78 maps Saturn to Vishnu and Brahma.",
                 "Wheat is the classical grain in most households", "following the remedial tradition of your family",
                 "according to the remedy tradition your family keeps"):
        assert _green(text), text
