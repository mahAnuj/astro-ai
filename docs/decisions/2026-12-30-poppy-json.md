# The site serves poppy.json, and it lists ordinary browsing only

- **Date:** 2026-12-30
- **PR / issue:** the PR that adds this file. No issue: the owner asked in chat (*"Yes, add the file"*, 2026-12-30).

## Why, measured

`/.well-known/poppy.json` is where the Personal Agent Protocol 1.0 has a personal agent look first. Three requests for it reached the
owner's two sites in the 30 days to 2026-12-30, none from an agent. We found nothing that ties it to ranking or to AI answers. It costs
nothing to serve and says whose site this is.

It holds the version, the name and domain, and an empty `web`: agents browse as signed-out visitors, which they can already do.

## Rejected

- **Listing an API or an agent.** There is none. Build one when agents start asking for this file, then list it.
- **llms.txt.** Not asked for. No big assistant requested it in the same 30 days.
