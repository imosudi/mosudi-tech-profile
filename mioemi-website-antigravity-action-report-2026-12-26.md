# mioemi.com — Extensive Review and Action Report for Google Antigravity AI Agent

Date: 26 December 2026
Site: https://mioemi.com
Owner: Isiaka Mosudi (Mio), Vienna, Austria
Repo (linked in site footer): https://github.com/imosudi/mosudi-tech-profile
Stack (observed): Flask (Python) behind Apache/2.4.58 (Ubuntu), Bootstrap 5.3.8,
Bootstrap Icons, AOS animations, Toastify, AWS SES for mail. British English.

## Instructions to the Antigravity agent

Work in the repo above. Make small, reviewable commits grouped by task below.
Do not change prices, claims or personal facts without owner approval; where a
task says "owner to confirm", implement the structure and leave a clearly
marked placeholder/TODO rather than inventing content. Do not commit secrets;
check for exposed credentials in history and report, do not rotate unilaterally.
Verify each change locally (run the Flask app, check routes return 200, check
rendered HTML) and report what was verified. Preserve British English.

## Verified live state (26 December 2026)

- 200 OK: `/`, `/services`, `/portfolio`, `/about`, `/contact`, `/projects`,
  `/gallery`, `/icinga2-monitoring-system`, `/kvm_virtualisation`,
  `/network-infrastructure`. Response times roughly 0.5–0.8 s, HTML 16–52 KB.
- 404: `/blog`, `/sitemap.xml`, `/robots.txt`, `/impressum`, `/privacy`.
- Every page shares the same meta description and the same Open Graph title,
  description and `og:url` (https://mioemi.com) regardless of page.
- Titles exist per page but are inconsistent in pattern ("Home | ...",
  "Contact - ...", "About | Mosudi Isiaka - ...").
- Contact page has a working-looking POST form with CSRF token, name/email/
  subject/message fields, plus mailto and WhatsApp links.
- Footer links: GitHub profile, site repo, LinkedIn, mailto.
- No security headers observed (no HSTS, X-Content-Type-Options,
  Referrer-Policy, CSP). Server header exposes Apache version.
- Static CSS served without cache headers (ETag/Last-Modified only).

## Priority 1 — Discoverability and legal (do first)

1. Add `/robots.txt` route or static file allowing all, pointing to sitemap.
2. Add `/sitemap.xml` listing all public routes above with lastmod; generate
   from the route list so it stays current. Submit-ready for Google Search
   Console (owner submits).
3. Per-page meta: unique title (pattern "Page | Isiaka Mosudi — IoT, Edge &
   Infrastructure, Vienna"), unique meta description per page (services page
   must describe Vienna SME IT services and prices, not the generic portfolio
   text), canonical URL per page, og:url/og:title/og:description per page.
4. Add JSON-LD structured data: Person (Isiaka Mosudi, Vienna, sameAs GitHub/
   LinkedIn), WebSite, and LocalBusiness/ProfessionalService for services
   with areaServed Vienna. Use only facts already on the site; owner confirms
   business details.
5. Add `/impressum` and `/privacy` pages (Austrian requirement for commercial
   sites): owner to supply legal name/address/business details and data
   processing facts (contact form, cookies, analytics if any). Implement
   routes, templates and footer links with marked placeholders.
6. Custom 404 page with navigation and search-friendly copy (current 404 is
   a generic 11 KB page).

## Priority 2 — Positioning and audience routing

7. Homepage hero: state name, Vienna base, and route three audiences
   explicitly with three clear paths: (a) employers/research — infrastructure,
   IoT/edge, MSc research; (b) Vienna SMEs — 247 Tech Support services with
   prices; (c) engineers/readers — projects and Inside Digital Systems.
   Current hero mixes audiences without routing.
8. Add current proof: Inside Digital Systems (podcast feed link, episode
   titles), edgenergy (GitHub link, one-paragraph summary), recent Vienna
   data-centre work described generically as "data centre services provider,
   Vienna" (never name the client or internal project details), named
   certifications LPIC-1 and CompTIA Linux+ wherever "Certified" is claimed.
9. Name consistency: choose one order everywhere (site mixes "Mosudi Isiaka"
   and "Isiaka Mosudi"); owner prefers Isiaka Mosudi, known as Mio. Fix
   "Datacentre" vs "data centre" to one form (British: "data centre").
   Confirm official MSc programme title with owner and use it consistently.
10. Evidence or soften strong claims: "Permanent resolution", "Office Never
    Stops", sub-3 ms wireless latency, "Certified" without naming certs.
    Add metric, date and conditions, or reword to defensible claims.
    Owner approves final wording.

## Priority 3 — Projects and content depth

11. Each project gets its own page (some project links currently share
    targets): problem, role, dates, stack, outcome/metric, repo/demo link,
    diagram or screenshot with alt text. Existing detail pages
    (icinga2-monitoring-system, kvm_virtualisation, network-infrastructure)
    are the template pattern; note kvm_virtualisation uses underscore —
    add hyphenated route with redirect, keep old URL working.
12. Add edgenergy and Inside Digital Systems as project entries.
13. Services page: keep named problems, euro prices and care plans (strongest
    page); add service area (Vienna districts/radius), response-time
    commitment, what is excluded, German summary section (owner's German is
    beginner; have text reviewed before publishing), FAQ with schema.
14. Contact page: visible email, phone/WhatsApp, expected reply time,
    privacy note under form, spam protection check, end-to-end test that a
    submission reaches the owner inbox (AWS SES) and the sender gets a
    confirmation. Do not send test mail without owner approval.
15. Blog/notes: either implement `/blog` properly (owner writes; agent builds
    listing + post template + RSS) or remove any links to it. Do not leave a
    linked 404.

## Priority 4 — Performance, accessibility, security headers

16. Images: compress, modern formats (WebP/AVIF with fallback), width/height
    attributes, lazy loading below fold, meaningful alt text on every image.
17. Cache headers for static assets (long max-age with fingerprinted names or
    version query), gzip/brotli check, defer non-critical JS, audit AOS/
    Toastify weight; target Lighthouse performance/accessibility/SEO 90+.
18. Accessibility: heading order, focus states, colour contrast, form labels
    (placeholders are not labels), skip link, keyboard navigation.
19. Security headers via Apache or Flask: HSTS, X-Content-Type-Options,
    Referrer-Policy, frame protection, a CSP compatible with the CDNs used;
    hide Apache version (ServerTokens Prod). Test contact form CSRF and
    rate limiting. Report, do not silently change mail/DNS settings.
20. Analytics: owner decision. If added, privacy page must disclose it;
    prefer privacy-respecting option. Add Search Console verification hook.

## Priority 5 — Ongoing

21. Add a simple health-check/CI: link checker, route smoke tests, HTML
    validation on push.
22. Changelog of site updates; date-stamp project pages.
23. Quarterly: refresh proof (episodes, projects, certifications), re-check
    claims and prices with owner.

## Owner-confirmation list (do not invent)

- Legal Impressum details and business registration facts.
- Official MSc programme title; German level wording.
- Any price changes, response-time promises, testimonials.
- Client names: never publish client/site/internal identifiers; Vienna
  project stays "data centre services provider, Vienna".
- Analytics choice; blog go/no-go; German page scope.

## Acceptance criteria

- /robots.txt and /sitemap.xml return 200 with correct content types.
- Every public page: unique title/description/canonical/OG, valid JSON-LD.
- /impressum and /privacy live (placeholders clearly marked until owner data).
- No linked 404s; custom 404 works.
- Homepage routes three audiences; current proof present.
- Lighthouse mobile 90+ performance/accessibility/SEO/best-practices, or a
  written list of remaining blockers.
- Contact form verified end-to-end with owner-approved test.
- All changes in reviewable commits with verification notes.
