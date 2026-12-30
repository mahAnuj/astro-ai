"""/learn — the SEO article hub and the per-article renderer (issue #154).

Owns:
    GET /learn/         hub page listing every registered article
    GET /learn/{slug}/  one hand-written article template plus its related links
    GET /learn/<slug>[/]  301 to the page's own address, for a registry entry that
                        sets `path` (today: rashifal-2027 -> /rashifal/2027)

The TRAILING SLASH on both paths is load-bearing: the canonical URLs indexed by
Search Console end in a slash, and dropping it would turn every hit into a 308 (a 307 before #1176).

Moved verbatim; only the decorator prefix changed (``@app.`` → ``@router.``).
Absolute imports only.
"""

from __future__ import annotations

from urllib.parse import urlencode

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse

from astro_ai import hindi_pages, learn_registry
from astro_ai.routes.deps import _lang, templates

router = APIRouter()


@router.get("/learn/", response_class=HTMLResponse)
async def learn_index(request: Request) -> HTMLResponse:
    """Hub page listing every learning article. Public, indexable, no auth."""
    return templates.TemplateResponse(
        request,
        "learn_index.html",
        {
            "lang": _lang(request),
            "articles": learn_registry.learn_articles(),
        },
    )


def _moved_to(target: str):
    """A 301 to `target`, in ONE hop from every form of the old address.

    `?lang=hi` was a way to reach the Hindi page on the old address, so it goes to the
    Hindi address directly instead of through the English one. Other query parameters
    (utm tags) are carried over: a redirect that drops them is worse than none.
    """
    async def moved(request: Request) -> RedirectResponse:
        params = list(request.query_params.multi_items())
        to = target
        if ("lang", "hi") in params and hindi_pages.hindi_url(target):
            to = hindi_pages.hindi_url(target)
            params = [(k, v) for k, v in params if k != "lang"]
        return RedirectResponse(f"{to}?{urlencode(params)}" if params else to, status_code=301)

    return moved


# A page with its own address keeps its old Learn one as a permanent redirect. Both forms are
# registered, and before /learn/{slug}/: without the slash-less one Starlette adds the slash
# first and the visitor pays two hops.
for _article in learn_registry.all_articles():
    if _article.path:
        for _old in (f"/learn/{_article.slug}", f"/learn/{_article.slug}/"):
            router.add_api_route(_old, _moved_to(_article.path), methods=["GET"], include_in_schema=False)
for _alias, _slug in learn_registry.ALSO_KNOWN_AS.items():
    for _old in (f"/learn/{_alias}", f"/learn/{_alias}/"):
        router.add_api_route(_old, _moved_to(f"/learn/{_slug}/"), methods=["GET"], include_in_schema=False)


@router.get("/learn/{slug}/", response_class=HTMLResponse)
async def learn_article(request: Request, slug: str) -> HTMLResponse:
    """Render one learning article. Each article is a hand-written Jinja
    template at templates/learn/<slug>.html that extends learn_article_base.
    Registry holds metadata (title, summary, FAQs, related links)."""
    article = learn_registry.get_article(slug)
    if article is None:
        raise HTTPException(status_code=404)
    return templates.TemplateResponse(
        request,
        f"learn/{slug}.html",
        {
            "lang": _lang(request),
            "article": article,
            "related": learn_registry.related_articles(slug),
        },
    )
