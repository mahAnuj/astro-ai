"""#1636 slice 2: Sharad Purnima, Karva Chauth and Chhath Puja 2027 keep the inbound related cards on the indexed
Diwali 2027 and Dussehra 2027 pages. Each row removes one appended slug from the host's `related=` tuple and must turn
the rendered-page test red. Navigation links only: no astrological claim is involved."""

_R = "src/astro_ai/learn_registry.py"
_EDGE = "test_host_page_lists_the_target_once_under_related_reading"
_DIWALI = '        related=("ganesh-chaturthi-2027", "raksha-bandhan-2027", "vivah-muhurat-2027", "sharad-purnima-2027", "karva-chauth-2027", "chhath-puja-2027"),'
_DUSSEHRA = '        related=("navratri-2027", "diwali-2027", "vivah-muhurat-2027", "onam-2027", "sharad-purnima-2027", "karva-chauth-2027"),'

MUTATIONS = [
    ("#1636: diwali-2027 stops listing sharad-purnima-2027",
     _R, _DIWALI,
     '        related=("ganesh-chaturthi-2027", "raksha-bandhan-2027", "vivah-muhurat-2027", "karva-chauth-2027", "chhath-puja-2027"),',
     _EDGE),
    ("#1636: diwali-2027 stops listing karva-chauth-2027",
     _R, _DIWALI,
     '        related=("ganesh-chaturthi-2027", "raksha-bandhan-2027", "vivah-muhurat-2027", "sharad-purnima-2027", "chhath-puja-2027"),',
     _EDGE),
    ("#1636: diwali-2027 stops listing chhath-puja-2027 (chhath falls to its non-indexed hosts only)",
     _R, _DIWALI,
     '        related=("ganesh-chaturthi-2027", "raksha-bandhan-2027", "vivah-muhurat-2027", "sharad-purnima-2027", "karva-chauth-2027"),',
     _EDGE),
    ("#1636: dussehra-2027 stops listing sharad-purnima-2027",
     _R, _DUSSEHRA,
     '        related=("navratri-2027", "diwali-2027", "vivah-muhurat-2027", "onam-2027", "karva-chauth-2027"),',
     _EDGE),
    ("#1636: dussehra-2027 stops listing karva-chauth-2027",
     _R, _DUSSEHRA,
     '        related=("navratri-2027", "diwali-2027", "vivah-muhurat-2027", "onam-2027", "sharad-purnima-2027"),',
     _EDGE),
    ("#1636: a typo slug replaces chhath-puja-2027 in diwali's tuple (related_articles() skips it silently)",
     _R, _DIWALI,
     '        related=("ganesh-chaturthi-2027", "raksha-bandhan-2027", "vivah-muhurat-2027", "sharad-purnima-2027", "karva-chauth-2027", "chhath-puja-207"),',
     _EDGE),
]
