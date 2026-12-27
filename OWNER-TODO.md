# Owner Decisions & Pending Confirmations (`mioemi.com`)

Recorded under the Prompting Rule (27 December 2026).

## Recorded Decisions

- **2026-12-27 — `/impressum` & `/privacy` (Option B):** Keep the current general wording for now until exact Austrian legal/registration details, hosting provider/country, and retention periods are ready to add.
- **2026-12-27 — `/contact` AWS SES test & reply time (Option B):** Skip live AWS SES test email for now; keep `"Usually within 1–2 business days"`.
- **2026-12-27 — `/blog` & Analytics (Options B & C):** Build `/blog` + RSS (`/blog/feed.xml` + `/admin/blog`) and add privacy-respecting cookieless aggregate analytics (`/admin/analytics`, disclosed in `/privacy`).
- **2026-12-27 — `/services` German summary (Option A + Admin Toggle):** Publish cleaned Austrian-German summary (removing draft warning) and add `/admin/settings` toggle to show/hide it.
- **2026-12-27 — `/impressum` hidden:** Removed `/impressum` from footer and `/sitemap.xml` and gated `/impressum` behind `show_impressum` (default `False` → `404`) per owner instruction.
- **2026-12-27 — Data Recovery Partner (Datenphoenix, Option A):** Added `#data-recovery` partner card with referral link and `./qrcode.png` on `/services`, plus link from `/contact`.
- **2026-12-27 — `/projects/inside-digital-systems` tags (Option A):** Simplified Technology Stack tags to `Public RSS Podcast Feed`, `Systems & Network Architecture`, `Webcast Videos`.
- **2026-12-27 — `/projects/inside-digital-systems` Repository & Demo Links card hidden:** Hidden from public view on `/projects/inside-digital-systems` per owner instruction.
- **2026-12-27 — Inside Digital Systems in `/blog`:** Seeded the three Inside Digital Systems summaries as editable blog posts in `/blog` and `/blog/feed.xml` (without publishing verbatim transcripts).

## Pending Owner Decisions

- **Project dates, metrics, and GitHub links:** Optional updates in `app/projects_data.py` and `app/templates/projects/` (e.g. reconciling Ubuntu `14.04.4 LTS` vs `18.04 LTS` on `/icinga2-monitoring-system`).
- **Server / Production items:** Apply `deploy/apache-security-headers.conf`, fix `instance/` permissions on `adhocserver`, add `GOOGLE_SITE_VERIFICATION` token to `app/.env`, and decide whether to keep `app/static/Lassra images-20251022T083715Z-1-001.zip` public.
