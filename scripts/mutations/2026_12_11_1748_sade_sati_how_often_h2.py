"""#1748: /learn/sade-sati/ answers "how often" under its own H2.

The paragraph that says Sade Sati comes only 2-3 times in a lifetime used to sit unheaded under
"What is Sade Sati?". It now sits under `<h2>How often does Sade Sati come?</h2>`, after the
classical callout. Each row breaks one part of that and names the test in
tests/test_learn_sade_sati_claims.py that must go red: the H2 deleted, the H2 moved below its
paragraph, the H2 renamed, the callout moved back below the paragraph (so the H2 no longer
follows it)."""

_T = "src/astro_ai/templates/learn/sade-sati.html"
_TEST = "test_how_often_h2_heads_the_2_3_times_paragraph"

_H2 = '<h2>How often does Sade Sati come?</h2>'
_PARA = '<p>Saturn moves slowly enough that Sade Sati comes only 2-3 times in a lifetime. The first one begins somewhere between birth and about age 23, depending on how far Saturn sits from your Moon sign when you are born, and for some people it is already under way at birth. Saturn needs at most about 23 years to reach the sign before your Moon, so a first Sade Sati cannot start later than that. Each later one begins roughly 29-30 years after the previous, one Saturn orbit on. The first is often the most defining.</p>'
_CALLOUT = '<div class="callout callout-classic">\n  <div class="callout-label">What the classical texts say</div>\n  <p>The classical reasoning is short: the Moon is the significator of the mind, so Saturn\'s placement in the sign behind the Moon, in the Moon\'s own sign and in the sign ahead of it can cause much trouble to the mind. Each of the three signs takes about 2.5 years, 7.5 years in all. Reading that period as a structured test rather than a punishment is this site\'s own approach, not a classical claim. Sade Sati is not a sentence; it\'s a curriculum.</p>\n</div>'

MUTATIONS = [
    ("#1748 sade-sati: the 'How often' H2 is deleted",
     _T,
     _H2 + "\n\n" + _PARA,
     _PARA,
     _TEST),
    ("#1748 sade-sati: the H2 is moved below the 2-3-times paragraph",
     _T,
     _H2 + "\n\n" + _PARA,
     _PARA + "\n\n" + _H2,
     _TEST),
    ("#1748 sade-sati: the H2 is renamed so it no longer asks how often",
     _T,
     _H2,
     "<h2>How often does Saturn come?</h2>",
     _TEST),
    ("#1748 sade-sati: the classical callout is moved back below the H2 and its paragraph",
     _T,
     _CALLOUT + "\n\n" + _H2 + "\n\n" + _PARA,
     _H2 + "\n\n" + _PARA + "\n\n" + _CALLOUT,
     _TEST),
]
