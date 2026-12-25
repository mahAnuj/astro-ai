"""#2069: four top /learn pages carry their tool tip straight after "In short".
tests/test_learn_cta_2069.py."""

_P = "src/astro_ai/templates/learn/planets-in-7th-house-marriage.html"
_L = "src/astro_ai/templates/learn/7th-lord-placement-marriage-guide.html"
_J = "src/astro_ai/templates/learn/jupiter-in-10th-house-career.html"
_R = "src/astro_ai/templates/learn/rahu-mahadasha-ketu-antardasha.html"

_PUSH = '<div class="callout callout-classic">\n  <div class="callout-label">Filler</div>\n  <p>Filler.</p>\n</div>\n\n'

MUTATIONS = [
    ("#2069: another callout sits between 'In short' and the planets-in-7th tip again",
     _P, '<div class="callout callout-tip">\n  <div class="callout-label">Which planet sits in YOUR 7th house?</div>',
     _PUSH + '<div class="callout callout-tip">\n  <div class="callout-label">Which planet sits in YOUR 7th house?</div>',
     "test_the_rendered_tip_is_a_sibling_straight_after_in_short"),
    ("#2069: the 7th-lord tip is pushed back behind another callout",
     _L, '<div class="callout callout-tip">\n  <div class="callout-label">Where is your 7th lord?</div>',
     _PUSH + '<div class="callout callout-tip">\n  <div class="callout-label">Where is your 7th lord?</div>',
     "test_the_rendered_tip_is_a_sibling_straight_after_in_short"),
    ("#2069: the Jupiter-in-10th tip stops linking the Kundli tool",
     _J, '<a href="/kundli">Generate your free Kundli</a>: the Planetary positions panel',
     '<a href="/">Generate your free Kundli</a>: the Planetary positions panel',
     "test_exactly_one_tip_precedes_the_first_h2_and_leads_with_the_tool"),
    ("#2069: the Rahu tip loses its /kundli sentence",
     _R, ' Or <a href="/kundli">see where Rahu and Ketu sit in your own chart</a>.</p>', '</p>',
     "test_exactly_one_tip_precedes_the_first_h2_and_leads_with_the_tool"),
]
