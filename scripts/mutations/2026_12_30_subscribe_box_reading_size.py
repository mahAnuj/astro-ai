"""2026-12-30: the daily-email box is set at the size of the rest of the site."""

_M = "src/astro_ai/templates/_subscribe_modal.html"

MUTATIONS = [
    ("email box: the line under the heading goes back to 14px",
     _M,
     'text-[17px] leading-[24px] text-bhagya-muted mb-3', 'text-sm text-bhagya-muted mb-3',
     "test_the_email_box_has_no_small_text"),
    ("email box: a short phone cuts off the button at the end of the box",
     _M,
     'w-full max-h-full overflow-y-auto p-5', 'w-full p-5',
     "test_the_email_box_scrolls_when_the_screen_is_short"),
]
