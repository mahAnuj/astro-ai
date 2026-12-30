"""#1606: the gochar-2027 page keeps its inbound links.

Each row removes (or wrongly adds) one link and must turn its named test red."""

MUTATIONS = [
    ("#1606: the gochar-2026 hero pointer to the 2027 edition is removed (hero_extra block gone)",
     "src/astro_ai/templates/learn/gochar-2026-planetary-transits.html",
     '{% block hero_extra %}<p class="mb-3 text-base text-bhagya-white/[.66]"><a href="/learn/gochar-2027-planetary-transits/" class="text-bhagya-gold hover:underline">Also read: Gochar 2027</a></p>{% endblock %}',
     "",
     "test_the_2026_hero_points_at_the_2027_edition_above_the_title"),
    ("#1606: career-during-sade-sati stops listing the 2027 edition under Related reading",
     "src/astro_ai/learn_registry.py",
     '        related=("sade-sati", "saturn-remedies", "career-not-progressing", "gochar-2027-planetary-transits"),',
     '        related=("sade-sati", "saturn-remedies", "career-not-progressing"),',
     "test_the_four_ranking_pages_link_the_2027_edition_under_related_reading"),
    ("#1606: sade-sati gains the 2027 link while its analyst window is open",
     "src/astro_ai/learn_registry.py",
     '        related=("rashifal-2027", "shani-saturn", "rahu-mahadasha-ketu-antardasha"),',
     '        related=("rashifal-2027", "shani-saturn", "rahu-mahadasha-ketu-antardasha", "gochar-2027-planetary-transits"),',
     "test_pages_with_an_open_analyst_window_do_not_link_the_2027_edition"),
]
