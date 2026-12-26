# Changelog

All notable updates to **mioemi.com** (`mosudi-tech-profile`) are documented in this file.

## [2026-12-26] — Review & Action Report Remediation

### Added
- `/robots.txt` and dynamic `/sitemap.xml` generated from the route and project registry.
- Per-page SEO metadata helper (`app/seo.py`) with unique `<title>`, meta description, canonical URL, Open Graph, and Twitter Card tags following `"Page | Isiaka Mosudi — IoT, Edge & Infrastructure, Vienna"`.
- JSON-LD structured data: `Person`, `WebSite`, `ProfessionalService` (with Vienna `areaServed` and service catalogue), and `FAQPage` on `/services`.
- Optional `GOOGLE_SITE_VERIFICATION` env hook for Search Console verification.
- `/impressum` and `/privacy` routes/templates with clearly marked `[TODO: Owner to confirm]` legal and GDPR placeholders, linked in the footer.
- Structured project catalogue (`app/projects_data.py`) and reusable detail template (`/projects/<slug>`) so every project has its own URL, including **edgenergy** and **Inside Digital Systems**.
- Hyphenated `/kvm-virtualisation` canonical route with HTTP 301 redirect from `/kvm_virtualisation`.
- Services page additions: Vienna service area, response-time commitment placeholder, exclusions, draft German summary (`Kurzübersicht auf Deutsch`), and FAQ accordion.
- Contact page privacy notice, visible phone/WhatsApp link, expected reply-time placeholder, honeypot field, basic IP rate limiting, and `SEND_CONTACT_CONFIRMATION` config flag (default `False`).
- Optimised WebP variants for `infographic.png`, `personal_smiles.jpg`, and `logo.png` served via `<picture>` with fallbacks.
- Security and static cache headers via Flask `@app.after_request`, plus reference snippet `deploy/apache-security-headers.conf`.
- Automated smoke tests (`tests/test_site.py`) and GitHub Actions workflow (`.github/workflows/ci.yml`).

### Changed
- Homepage hero now explicitly routes three audiences: Employers & Research, Vienna SMEs, and Engineers & Readers, plus a Current Work & Proof section.
- Standardised name to **Isiaka Mosudi (Mio)** and British spelling **data centre** across templates.
- Named certifications **LPIC-1** and **CompTIA Linux+** wherever certified status is referenced.
- Softened absolute claims (`Permanent resolution`, `Office Never Stops`) pending final owner wording approval.
- Enhanced custom `404` (and `401`, `403`, `500`) error pages with helpful navigation, `noindex, follow`, and fixed Jinja `globals()` error on `401`.
- Fixed `/kvm_virtualisation` page title copy-paste bug (previously read `Icinga2 Monitoring System`).
- Deferred non-critical JS, fixed `script.js` console errors on inner pages, removed 30-minute auto-reload timer, and fixed `manifest.json` icon paths.
- Accessibility improvements: skip link, `#main-content` landmark, accessible flash alerts, `:focus-visible` outlines, higher-contrast navbar/footer colours, `prefers-reduced-motion` support, single `<h1>` per page, and keyboard-accessible lazy-loaded gallery cards.
- Gated default demo admin seeding in `app/__init__.py` behind `SEED_DEMO_ADMIN=true` (default `False`).
