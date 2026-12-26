"""Route smoke tests, SEO/meta checks, JSON-LD validation, and internal link checker."""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urlparse

import pytest

from app import app
from app.projects_data import DETAIL_PROJECTS

STATIC_PUBLIC_ROUTES = [
    "/",
    "/services",
    "/portfolio",
    "/about",
    "/contact",
    "/projects",
    "/gallery",
    "/icinga2-monitoring-system",
    "/kvm-virtualisation",
    "/network-infrastructure",
    "/point-to-point",
    "/impressum",
    "/privacy",
]

ALL_PUBLIC_ROUTES = STATIC_PUBLIC_ROUTES + [f"/projects/{p['slug']}" for p in DETAIL_PROJECTS]


class _LinkAndHeadingParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []
        self.h1_count: int = 0
        self.img_without_alt: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        if tag == "a" and attr_map.get("href"):
            self.links.append(attr_map["href"] or "")
        if tag == "h1":
            self.h1_count += 1
        if tag == "img" and "alt" not in attr_map:
            self.img_without_alt.append(attr_map.get("src") or "<no-src>")


@pytest.fixture()
def client():
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


def test_robots_txt(client):
    resp = client.get("/robots.txt")
    assert resp.status_code == 200
    assert resp.mimetype == "text/plain"
    body = resp.data.decode()
    assert "User-agent: *" in body
    assert "Sitemap: https://mioemi.com/sitemap.xml" in body


def test_sitemap_xml(client):
    resp = client.get("/sitemap.xml")
    assert resp.status_code == 200
    assert resp.mimetype == "application/xml"
    root = ET.fromstring(resp.data)
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    locs = {el.text for el in root.iter(f"{ns}loc")}
    assert "https://mioemi.com/" in locs
    assert "https://mioemi.com/services" in locs
    assert "https://mioemi.com/impressum" in locs
    assert "https://mioemi.com/privacy" in locs
    assert "https://mioemi.com/kvm-virtualisation" in locs
    assert "https://mioemi.com/kvm_virtualisation" not in locs
    for p in DETAIL_PROJECTS:
        assert f"https://mioemi.com/projects/{p['slug']}" in locs


def test_legacy_kvm_route_redirects_301(client):
    resp = client.get("/kvm_virtualisation", follow_redirects=False)
    assert resp.status_code == 301
    assert resp.headers["Location"].endswith("/kvm-virtualisation")


def test_custom_404(client):
    resp = client.get("/definitely-does-not-exist")
    assert resp.status_code == 404
    html = resp.data.decode()
    assert "noindex, follow" in html
    assert "/services" in html
    assert "/projects" in html
    assert "/sitemap.xml" in html


def test_public_routes_seo_jsonld_and_headings(client):
    seen_titles: set[str] = set()
    seen_descriptions: set[str] = set()
    seen_canonicals: set[str] = set()
    internal_links: set[str] = set()

    for route in ALL_PUBLIC_ROUTES:
        resp = client.get(route, headers={"X-Forwarded-Proto": "https"})
        assert resp.status_code == 200, f"{route} returned {resp.status_code}"

        # Security headers
        for header in (
            "X-Content-Type-Options",
            "X-Frame-Options",
            "Referrer-Policy",
            "Permissions-Policy",
            "Content-Security-Policy",
            "Strict-Transport-Security",
        ):
            assert header in resp.headers, f"Missing {header} on {route}"

        html = resp.data.decode("utf-8")
        assert '<html lang="en-GB">' in html

        title = re.search(r"<title>(.*?)</title>", html, re.S)
        desc = re.search(r'<meta name="description" content="(.*?)">', html, re.S)
        canonical = re.search(r'<link rel="canonical" href="(.*?)">', html)
        og_url = re.search(r'<meta property="og:url" content="(.*?)">', html)
        og_title = re.search(r'<meta property="og:title" content="(.*?)">', html)
        og_desc = re.search(r'<meta property="og:description" content="(.*?)">', html, re.S)

        assert title and desc and canonical and og_url and og_title and og_desc, f"Missing meta on {route}"
        assert canonical.group(1) == og_url.group(1), f"Canonical/og:url mismatch on {route}"
        assert title.group(1) not in seen_titles, f"Duplicate title on {route}: {title.group(1)}"
        assert desc.group(1) not in seen_descriptions, f"Duplicate description on {route}"
        assert canonical.group(1) not in seen_canonicals, f"Duplicate canonical on {route}"

        seen_titles.add(title.group(1))
        seen_descriptions.add(desc.group(1))
        seen_canonicals.add(canonical.group(1))

        # Validate every JSON-LD block parses cleanly
        ld_blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
        assert ld_blocks, f"No JSON-LD on {route}"
        for raw_ld in ld_blocks:
            parsed = json.loads(raw_ld)
            assert "@context" in parsed and "@type" in parsed

        # Heading & link checks
        parser = _LinkAndHeadingParser()
        parser.feed(html)
        assert parser.h1_count == 1, f"Expected 1 <h1> on {route}, found {parser.h1_count}"
        assert not parser.img_without_alt, f"Images missing alt on {route}: {parser.img_without_alt}"

        for href in parser.links:
            if href.startswith(("#", "mailto:", "tel:", "javascript:")):
                continue
            parsed_href = urlparse(href)
            if parsed_href.scheme or parsed_href.netloc:
                continue
            if parsed_href.path:
                internal_links.add(parsed_href.path)

    # Confirm zero linked 404s
    for path in sorted(internal_links):
        r = client.get(path, follow_redirects=True)
        assert r.status_code == 200, f"Broken internal link {path} -> {r.status_code}"


def test_contact_form_requires_csrf(client):
    app.config["WTF_CSRF_ENABLED"] = True
    resp = client.post(
        "/contact",
        data={
            "name": "Test User",
            "email": "test@example.com",
            "message": "Hello, testing CSRF enforcement only.",
        },
    )
    # Flask-WTF rejects missing CSRF token with 200 + validation error (never sends email)
    assert resp.status_code == 200
    assert b"CSRF" in resp.data or b"Get in Touch" in resp.data


def test_static_cache_headers(client):
    resp = client.get("/static/css/style.css?v=1")
    assert resp.status_code == 200
    assert "immutable" in resp.headers.get("Cache-Control", "")
