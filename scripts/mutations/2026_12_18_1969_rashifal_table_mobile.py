"""#1969: the 2027 rashifal table fits the phone, on /learn/rashifal-2027/ and /hi/learn/rashifal-2027/.

Each row undoes one part of the fix on one of the two pages and names the test that must go red:
the swipe cue, the sticky first column, its opaque background, the sticky Moon-sign header, and
the 40rem min-width that overflowed the desktop article column. The z-10 and border-r rows insert
after `bg-bhagya-white`, so the sticky-and-opaque substring still matches and only the z-index/border test can catch them."""

_EN = "src/astro_ai/templates/rashifal_2027_planets.html"
_HI = "src/astro_ai/templates/hi/rashifal-2027-planets.html"

_CUE = "test_the_swipe_cue_sits_directly_above_the_scroller_and_is_phone_only"
_STICKY = "test_the_moon_sign_header_and_all_twelve_row_headers_are_sticky_and_opaque"
_WIDTH = "test_the_table_min_width_is_38rem_not_40rem"
_ZINDEX = "test_the_sticky_cells_carry_no_z_index_and_no_border_that_would_hide_or_double_the_rule"

_EN_CUE = ('<p class="md:hidden text-[15px] text-bhagya-muted" style="margin-bottom: 0.5rem">Swipe the table sideways to see '
           "Jupiter, Rahu and Ketu. Your Moon sign stays in view.</p>\n\n")
_HI_CUE = ('<p class="md:hidden text-[15px] text-bhagya-muted" style="margin-bottom: 0.5rem">तालिका को बगल में खिसकाकर '
           "गुरु, राहु और केतु देखें। आपकी चंद्र राशि दिखती रहती है।</p>\n\n")
_EN_ROW = '<th scope="row" class="sticky left-0 bg-bhagya-white py-2 pr-3 text-left font-semibold text-bhagya-ink whitespace-nowrap">Aries<br>'
_HI_ROW = '<th scope="row" class="sticky left-0 bg-bhagya-white py-2 pr-3 text-left font-semibold text-bhagya-ink whitespace-nowrap">मेष<br>'
_EN_HEAD = '<th scope="col" class="sticky left-0 bg-bhagya-white py-2 pr-3 text-left font-semibold text-bhagya-ink">Moon sign</th>'
_HI_HEAD = '<th scope="col" class="sticky left-0 bg-bhagya-white py-2 pr-3 text-left font-semibold text-bhagya-ink">चंद्र राशि</th>'

MUTATIONS = [
    # ---- the swipe cue -------------------------------------------------------------------------
    ("#1969: the English hub drops the phone-only swipe cue above the table", _EN, _EN_CUE, "", _CUE),
    ("#1969: the Hindi hub drops the phone-only swipe cue above the table", _HI, _HI_CUE, "", _CUE),
    # ---- the sticky first column ---------------------------------------------------------------
    ("#1969: the English Aries row header stops being sticky", _EN,
     _EN_ROW, _EN_ROW.replace("sticky left-0 ", ""), _STICKY),
    ("#1969: the Hindi Mesha row header stops being sticky", _HI,
     _HI_ROW, _HI_ROW.replace("sticky left-0 ", ""), _STICKY),
    ("#1969: the English Moon-sign column header stops being sticky", _EN,
     _EN_HEAD, _EN_HEAD.replace("sticky left-0 bg-bhagya-white ", ""), _STICKY),
    ("#1969: the Hindi Moon-sign column header stops being sticky", _HI,
     _HI_HEAD, _HI_HEAD.replace("sticky left-0 bg-bhagya-white ", ""), _STICKY),
    # ---- the opaque surface: a see-through sticky cell lets the scrolled columns show through --
    ("#1969: the English Aries row header goes see-through, so scrolled cells show through it", _EN,
     _EN_ROW, _EN_ROW.replace("bg-bhagya-white", "bg-transparent"), _STICKY),
    ("#1969: the Hindi Mesha row header goes see-through, so scrolled cells show through it", _HI,
     _HI_ROW, _HI_ROW.replace("bg-bhagya-white", "bg-transparent"), _STICKY),
    # ---- stacking and borders on the sticky cells ----------------------------------------------
    ("#1969: the English Aries row header gains z-10 (the #1969 design leaves the sticky cells without a z-index)", _EN,
     _EN_ROW, _EN_ROW.replace("bg-bhagya-white ", "bg-bhagya-white z-10 "), _ZINDEX),
    ("#1969: the Hindi Mesha row header gains a border-r (the #1969 design leaves the sticky cells without a cell border)", _HI,
     _HI_ROW, _HI_ROW.replace("bg-bhagya-white ", "bg-bhagya-white border-r "), _ZINDEX),
    # ---- the min-width -------------------------------------------------------------------------
    ("#1969: the English table goes back to a 40rem min-width, wider than the desktop article column", _EN,
     'style="min-width: 38rem"', 'style="min-width: 40rem"', _WIDTH),
    ("#1969: the Hindi table goes back to a 40rem min-width, wider than the desktop article column", _HI,
     'style="min-width: 38rem"', 'style="min-width: 40rem"', _WIDTH),
]
