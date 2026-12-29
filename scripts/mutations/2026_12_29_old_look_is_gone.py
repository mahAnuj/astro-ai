"""Redesign, step 8: the old look is gone (tests/test_old_look_is_gone.py)."""

MUTATIONS = [
    ("old look: a title goes back to the retired face name", "src/astro_ai/templates/panchang.html",
     '<h2 class="font-title text-[24px] text-bhagya-ink">', '<h2 class="font-marcellus text-[24px] text-bhagya-ink">',
     "test_every_brand_colour_and_face_in_use_is_defined"),
    ("old look: the gate stops reading the class names", "scripts/verify_css_build.py",
     "for name, paths in sorted(used.items()) if name not in names]", "for name, paths in sorted(used.items()) if not name]",
     "test_a_retired_name_turns_the_gate_red"),
    ("old look: the footer sets its headings in small capitals", "src/astro_ai/templates/base.html",
     'text-center text-[15px] text-bhagya-white/[.78] leading-relaxed', 'text-center uppercase text-[15px] text-bhagya-white/[.78] leading-relaxed',
     "test_no_page_draws_from_the_old_look"),
]
