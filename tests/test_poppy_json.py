"""/.well-known/poppy.json tells a personal agent whose site this is, and promises nothing that does not work.

The rules checked are the Personal Agent Protocol 1.0's: the fixed address, answered without a redirect; the version; the
organization's name and domain, the domain being the host that serves the file; and at least one of `web`, `agent` and `apis`.
"""
from __future__ import annotations

PATH = "/.well-known/poppy.json"


def test_the_file_is_json_at_the_address_the_protocol_reads(client):
    r = client.get(PATH, follow_redirects=False)
    assert r.status_code == 200
    assert r.headers["content-type"].split(";")[0] == "application/json"


def test_it_names_the_site_and_lists_only_ordinary_browsing(client):
    """No sign-in, agent, API or browser session: the site offers agents none of them, so the file may not say it does."""
    assert client.get(PATH).json() == {
        "protocol_version": "1.0",
        "organization": {"name": "Shubh Bhagya", "domain": "shubhagya.com"},
        "web": {},
    }


def test_robots_leaves_it_open(client):
    closed = [line.split(": ", 1)[1] for line in client.get("/robots.txt").text.splitlines() if line.startswith("Disallow: ")]
    assert closed and not any(PATH.startswith(p) for p in closed)
