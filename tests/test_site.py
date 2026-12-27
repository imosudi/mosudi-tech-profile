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
    "/privacy",
    "/blog",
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
    assert "https://mioemi.com/impressum" not in locs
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
    assert client.get("/impressum").status_code == 404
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


def test_podcast_admin_requires_auth(client):
    resp = client.get("/admin/podcast", follow_redirects=False)
    assert resp.status_code in (302, 401)


def test_podcast_admin_crud_flow(client):
    from datetime import datetime, timezone
    from flask_security import hash_password
    from app import db, user_datastore
    from app.models import PodcastEpisode

    app.config["WTF_CSRF_ENABLED"] = False
    with app.app_context():
        admin_role = user_datastore.find_or_create_role(name="admin")
        admin_user = user_datastore.find_user(email="pytest-admin@example.com")
        if not admin_user:
            admin_user = user_datastore.create_user(
                email="pytest-admin@example.com",
                password=hash_password("TestPass123!"),
                confirmed_at=datetime.now(timezone.utc),
            )
        user_datastore.add_role_to_user(admin_user, admin_role)
        db.session.commit()

    # Log in via Flask-Security login endpoint
    login_resp = client.post(
        "/login",
        data={"email": "pytest-admin@example.com", "password": "TestPass123!"},
        follow_redirects=False,
    )
    assert login_resp.status_code in (302, 200)

    # Admin list page loads
    list_resp = client.get("/admin/podcast")
    assert list_resp.status_code == 200
    assert b"Inside Digital Systems: Podcast Admin" in list_resp.data

    # Create a new episode
    create_resp = client.post(
        "/admin/podcast/new",
        data={
            "title": "Test Episode: Undersea Cables",
            "date_label": "30 December 2026",
            "format_label": "Podcast episode",
            "summary": "How submarine fibre-optic cables connect Lagos and Europe.",
            "video_file": "",
            "display_order": "5",
            "is_published": "y",
        },
        follow_redirects=True,
    )
    assert create_resp.status_code == 200
    assert b"Test Episode: Undersea Cables" in create_resp.data

    # Visible on public Inside Digital Systems page
    pub_resp = client.get("/projects/inside-digital-systems")
    assert b"Test Episode: Undersea Cables" in pub_resp.data

    with app.app_context():
        ep = PodcastEpisode.query.filter_by(title="Test Episode: Undersea Cables").first()
        assert ep is not None
        ep_id = ep.id

    # Toggle to draft -> hidden from public page
    toggle_resp = client.post(f"/admin/podcast/{ep_id}/toggle", follow_redirects=True)
    assert toggle_resp.status_code == 200
    assert b"Test Episode: Undersea Cables" not in client.get("/projects/inside-digital-systems").data

    # Clean up test episode & test user
    del_resp = client.post(f"/admin/podcast/{ep_id}/delete", follow_redirects=True)
    assert del_resp.status_code == 200
    with app.app_context():
        u = user_datastore.find_user(email="pytest-admin@example.com")
        if u:
            user_datastore.delete_user(u)
            db.session.commit()


def test_external_video_url_and_rss_parser(client):
    from app import db, user_datastore
    from app.models import PodcastEpisode
    from app.routes import _parse_rss_items
    from flask_security import hash_password

    sample_rss = b"""<?xml version="1.0" encoding="UTF-8"?>
    <rss version="2.0"><channel><title>Inside Digital Systems</title>
      <item>
        <title>RSS Test Episode</title>
        <pubDate>Wed, 23 Dec 2026 18:00:00 +0100</pubDate>
        <description>&lt;p&gt;First principles explanation.&lt;/p&gt;</description>
        <enclosure url="https://muse.ai/files/580222428518505/1860529832048993/yl1admq9zp7hp99df5mqhixy/ids-mqtt-today-1280x720-v2.mp4" type="video/mp4" />
      </item>
    </channel></rss>"""
    items = _parse_rss_items(sample_rss)
    assert len(items) == 1
    assert items[0]["title"] == "RSS Test Episode"
    assert items[0]["video_file"].startswith("https://muse.ai/files/")

    # Verify external URL renders directly (not /static/https://...) and CSP permits media-src https:
    with app.app_context():
        ep = PodcastEpisode(
            title="External URL Check",
            date_label="26 December 2026",
            format_label="Podcast episode",
            summary="Testing external video URL.",
            video_file="https://muse.ai/files/580222428518505/1118476047877524/eici3ojzvix0491w79yi5pf5/why-edge-ai-must-stay-cool-webcast-official.mp4",
            display_order=1,
            is_published=True,
        )
        db.session.add(ep)
        db.session.commit()
        ep_id = ep.id

    try:
        resp = client.get("/projects/inside-digital-systems")
        assert resp.status_code == 200
        html = resp.data.decode()
        assert "media-src 'self' https:;" in resp.headers.get("Content-Security-Policy", "")
        assert 'src="https://muse.ai/files/580222428518505/1118476047877524/eici3ojzvix0491w79yi5pf5/why-edge-ai-must-stay-cool-webcast-official.mp4"' in html
        assert "/static/https://" not in html
    finally:
        with app.app_context():
            row = db.session.get(PodcastEpisode, ep_id)
            if row:
                db.session.delete(row)
                db.session.commit()


def test_security_auth_pages_and_email_templates(client):
    from flask import render_template

    for path, heading in [
        ("/login", "Sign In"),
        ("/reset", "Reset Password"),
        ("/confirm", "Confirm Your Account"),
    ]:
        resp = client.get(path)
        assert resp.status_code == 200, (path, resp.status_code)
        html = resp.data.decode()
        assert heading in html
        assert "noindex, nofollow" in html
        assert "card border-0 shadow-sm" in html
        assert "—" not in html and "&mdash;" not in html

    # /change requires authentication
    assert client.get("/change", follow_redirects=False).status_code in (302, 401)

    # Render themed security email templates directly
    with app.test_request_context("/"):
        dummy_user = type("U", (), {"email": "reader@example.com"})()
        for tpl, ctx in [
            ("security/email/confirmation_instructions.html", {"confirmation_link": "https://mioemi.com/confirm/tok"}),
            ("security/email/reset_instructions.html", {"reset_link": "https://mioemi.com/reset/tok"}),
            ("security/email/reset_notice.html", {}),
            ("security/email/change_notice.html", {}),
            ("security/email/welcome.html", {"user": dummy_user, "confirmation_link": "https://mioemi.com/confirm/tok"}),
            ("security/email/login_instructions.html", {"login_link": "https://mioemi.com/login/tok"}),
        ]:
            rendered = render_template(tpl, **ctx)
            assert "Isiaka Mosudi" in rendered and "mioemi.com" in rendered, tpl


def test_google_site_verification_meta_hook(client):
    prev = app.config.get("GOOGLE_SITE_VERIFICATION", "")
    try:
        app.config["GOOGLE_SITE_VERIFICATION"] = ""
        assert 'name="google-site-verification"' not in client.get("/").data.decode()

        app.config["GOOGLE_SITE_VERIFICATION"] = "gsc-demo-token-123"
        html = client.get("/").data.decode()
        assert '<meta name="google-site-verification" content="gsc-demo-token-123">' in html
    finally:
        app.config["GOOGLE_SITE_VERIFICATION"] = prev


def test_blog_rss_and_cookieless_analytics(client):
    from datetime import datetime, timezone
    from flask_security import hash_password
    from app import db, user_datastore
    from app.models import BlogPost, PageViewStat

    # /blog and /blog/feed.xml work even with zero posts
    assert client.get("/blog").status_code == 200
    rss_resp = client.get("/blog/feed.xml")
    assert rss_resp.status_code == 200
    assert "application/rss+xml" in rss_resp.content_type
    ET.fromstring(rss_resp.data)

    # Cookieless analytics recorded a view for /blog without setting cookies
    assert not rss_resp.headers.getlist("Set-Cookie")
    with app.app_context():
        stat = PageViewStat.query.filter_by(path="/blog").first()
        assert stat is not None and stat.hits >= 1

        # Create admin + published blog post and verify /blog/<slug>, RSS, sitemap, and /admin/analytics
        admin_role = user_datastore.find_or_create_role(name="admin")
        u = user_datastore.find_user(email="pytest-blog@example.com")
        if not u:
            u = user_datastore.create_user(
                email="pytest-blog@example.com",
                password=hash_password("TestPass123!"),
                confirmed_at=datetime.now(timezone.utc),
            )
        user_datastore.add_role_to_user(u, admin_role)
        post = BlogPost(
            title="Test Note: Linux Hardening",
            slug="test-note-linux-hardening",
            summary="Short test summary for blog post.",
            body="First paragraph.\n\nSecond paragraph.",
            is_published=True,
            published_at=datetime.now(timezone.utc),
        )
        db.session.add(post)
        db.session.commit()
        post_id = post.id

    try:
        p_resp = client.get("/blog/test-note-linux-hardening")
        assert p_resp.status_code == 200 and b"Second paragraph." in p_resp.data
        assert b"test-note-linux-hardening" in client.get("/blog/feed.xml").data
        assert b"/blog/test-note-linux-hardening" in client.get("/sitemap.xml").data

        app.config["WTF_CSRF_ENABLED"] = False
        client.post("/login", data={"email": "pytest-blog@example.com", "password": "TestPass123!"})
        assert client.get("/admin/blog").status_code == 200
        an_resp = client.get("/admin/analytics")
        assert an_resp.status_code == 200 and b"/blog" in an_resp.data

        # Verify cleaned German summary & admin toggle on /services
        svc_on = client.get("/services").data.decode()
        assert "Kurzübersicht auf Deutsch" in svc_on
        assert "Entwurf:" not in svc_on
        assert "140 € pauschal" in svc_on

        assert client.get("/admin/settings").status_code == 200
        client.post("/admin/settings/toggle-german", follow_redirects=True)
        svc_off = client.get("/services").data.decode()
        assert "Kurzübersicht auf Deutsch" not in svc_off
        assert "#german-summary" not in svc_off
        client.post("/admin/settings/toggle-german", follow_redirects=True)
        assert "Kurzübersicht auf Deutsch" in client.get("/services").data.decode()
    finally:
        with app.app_context():
            row = db.session.get(BlogPost, post_id)
            if row:
                db.session.delete(row)
            usr = user_datastore.find_user(email="pytest-blog@example.com")
            if usr:
                user_datastore.delete_user(usr)
            db.session.commit()


def test_unified_admin_modules(client):
    from datetime import datetime, timezone
    from flask_security import hash_password
    from app import db, user_datastore
    from app.models import ContactEnquiry, SiteSetting

    admin_routes = [
        "/admin",
        "/admin/podcast",
        "/admin/blog",
        "/admin/projects",
        "/admin/gallery",
        "/admin/enquiries",
        "/admin/services",
        "/admin/portfolio",
        "/admin/settings",
        "/admin/analytics",
    ]
    for r in admin_routes:
        assert client.get(r, follow_redirects=False).status_code in (302, 401), f"Unauth allowed on {r}"

    app.config["WTF_CSRF_ENABLED"] = False
    with app.app_context():
        admin_role = user_datastore.find_or_create_role(name="admin")
        u = user_datastore.find_user(email="pytest-suite@example.com")
        if not u:
            u = user_datastore.create_user(
                email="pytest-suite@example.com",
                password=hash_password("TestPass123!"),
                confirmed_at=datetime.now(timezone.utc),
            )
        user_datastore.add_role_to_user(u, admin_role)
        eq = ContactEnquiry(
            name="Test Client",
            email="client@example.com",
            subject="Wi-Fi Help",
            message="Testing enquiries inbox.",
            status="New",
        )
        db.session.add(eq)
        db.session.commit()
        eq_id = eq.id

    try:
        login = client.post(
            "/login",
            data={"email": "pytest-suite@example.com", "password": "TestPass123!"},
            follow_redirects=False,
        )
        assert login.status_code == 302 and login.headers["Location"].endswith("/admin")

        for r in admin_routes:
            resp = client.get(r)
            assert resp.status_code == 200, f"{r} returned {resp.status_code}"

        # Mark enquiry replied
        assert b"Mark Archived" in client.post(f"/admin/enquiries/{eq_id}/status/Replied", follow_redirects=True).data

        # Update site settings and verify /contact reflects them
        client.post(
            "/admin/settings",
            data={
                "contact_email": "info@mioemi.com",
                "contact_phone": "+43 681 20662665",
                "contact_reply_time": "Within 24 hours.",
                "google_site_verification": "",
                "show_services_german_summary": "y",
                "show_current_proof": "y",
            },
            follow_redirects=True,
        )
        assert b"Within 24 hours." in client.get("/contact").data
        svc_html = client.get("/services").data.decode()
        assert "datenphoenix.de/?account=ZW8xaTM0ZGpsTWNWelZtRVE1dEJHRlVRajVGY1hOdWZJZ1NOVlptZGk1bz0%3D" in svc_html
        assert "datenphoenix_qr.png" in svc_html
        assert client.get("/static/images/datenphoenix_qr.png").status_code == 200
        assert "#data-recovery" in client.get("/contact").data.decode()
    finally:
        with app.app_context():
            row = db.session.get(ContactEnquiry, eq_id)
            if row:
                db.session.delete(row)
            for k in ("contact_email", "contact_phone", "contact_reply_time", "google_site_verification", "show_current_proof"):
                s = db.session.get(SiteSetting, k)
                if s:
                    db.session.delete(s)
            usr = user_datastore.find_user(email="pytest-suite@example.com")
            if usr:
                user_datastore.delete_user(usr)
            db.session.commit()
