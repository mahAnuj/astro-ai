"""#1714 item 2: the in-body route from a /muhurat/<event> landing to the Muhurat Finder hub.
One literal list; the row names the test (tests/test_inbody_tool_links.py) that must go red."""

MUTATIONS = [
    ("#1714: the landing's in-body Muhurat Finder sentence is removed, leaving only the link in the page's own <header>",
     "src/astro_ai/templates/muhurat_landing.html",
     '<p class="text-sm text-bhagya-ink-soft">Planning a different occasion? Browse every event in the free <a href="/muhurat" class="text-bhagya-sindoor hover:text-bhagya-ink underline underline-offset-2">Muhurat Finder</a>.</p>',
     "",
     "test_page_links_its_tool_outside_the_chrome"),
]
