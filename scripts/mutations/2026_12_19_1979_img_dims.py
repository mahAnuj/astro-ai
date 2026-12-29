"""#1979 slice 3: width/height on the /learn hero thumbnails and the PWA install icon.
Exercised by tests/test_img_dimensions_1979.py."""

MUTATIONS = [
    ("#1979: the /learn index hero thumbnails lose their width/height pair (CLS returns)",
     "src/astro_ai/templates/learn_index.html",
     '<img src="{{ a.hero_image }}" width="320" height="320" alt=',
     '<img src="{{ a.hero_image }}" alt=',
     "test_learn_index_hero_thumbnails_carry_the_svg_viewbox_size"),

    ("#1979: the PWA install-banner icon loses its width/height pair",
     "src/astro_ai/templates/base.html",
     '<img src="/static/icons/icon-192.png" width="192" height="192" alt=',
     '<img src="/static/icons/icon-192.png" alt=',
     "test_install_banner_icon_carries_the_png_size"),

    ("#1979: the rashifal coins lose their width/height pair",
     "src/astro_ai/templates/rashifal_grid.html",
     '<img src="/static/coins/{{ slug }}-184.webp" width="184" height="184"',
     '<img src="/static/coins/{{ slug }}-184.webp"',
     "test_every_picture_says_its_real_shape_and_exists"),
]
