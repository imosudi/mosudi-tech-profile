"""Centralised SEO metadata, sitemap configuration, and JSON-LD builders."""

from __future__ import annotations

SITE_URL = "https://mioemi.com"
SITE_AUTHOR = "Isiaka Mosudi"
SITE_TAGLINE = "Isiaka Mosudi: IoT, Edge & Infrastructure, Vienna"
DEFAULT_OG_IMAGE = f"{SITE_URL}/static/images/og-image.jpg"
DEFAULT_OG_IMAGE_ALT = "Isiaka Mosudi: IoT, Edge & Infrastructure, Vienna"

# ISO-8601 date used as default lastmod for static/template pages.
# Update when page content is materially revised.
DEFAULT_LASTMOD = "2026-12-26"


def format_title(page_label: str | None = None) -> str:
    """Return a consistent page <title> matching the site convention."""
    if not page_label:
        return SITE_TAGLINE
    return f"{page_label} | {SITE_TAGLINE}"


# Mapping of Flask endpoint name -> SEO metadata & sitemap flags.
# Routes listed with include_in_sitemap=True are emitted automatically by /sitemap.xml.
PAGE_META: dict[str, dict] = {
    "index": {
        "title": "Home",
        "description": (
            "Isiaka Mosudi (Mio) is an IoT, edge systems, and IT infrastructure engineer based in Vienna, Austria. "
            "Explore infrastructure projects, MSc research, and Vienna SME IT stability services."
        ),
        "path": "/",
        "priority": "1.0",
        "changefreq": "weekly",
        "lastmod": DEFAULT_LASTMOD,
        "include_in_sitemap": True,
    },
    "about": {
        "title": "About",
        "description": (
            "About Isiaka Olukayode Mosudi (Mio): LPIC-1 and CompTIA Linux+ certified infrastructure engineer, "
            "software developer, and MSc researcher in IoT and Smart Systems in Vienna, Austria."
        ),
        "path": "/about",
        "priority": "0.8",
        "changefreq": "monthly",
        "lastmod": DEFAULT_LASTMOD,
        "include_in_sitemap": True,
    },
    "services": {
        "title": "IT Stability Services (Vienna)",
        "description": (
            "Vienna SME IT support with transparent euro pricing: Wi-Fi stabilisation (€120–€220), "
            "internet dropout repair (€140 fixed), NAS access (€120), email reliability (€280–€520), "
            "automated backups (€420), Linux audits (€300–€900), and monthly care plans (€39–€240/month)."
        ),
        "path": "/services",
        "priority": "0.9",
        "changefreq": "monthly",
        "lastmod": DEFAULT_LASTMOD,
        "include_in_sitemap": True,
    },
    "projects": {
        "title": "Projects",
        "description": (
            "Technical projects by Isiaka Mosudi covering enterprise networking, KVM and GlusterFS virtualisation, "
            "Icinga2 monitoring, wireless links, IoT sensor networks, and edge systems."
        ),
        "path": "/projects",
        "priority": "0.9",
        "changefreq": "monthly",
        "lastmod": DEFAULT_LASTMOD,
        "include_in_sitemap": True,
    },
    "blog_index": {
        "title": "Blog & Notes",
        "description": (
            "Engineering notes and articles by Isiaka Mosudi on Linux infrastructure, networking, "
            "IoT, and edge systems."
        ),
        "path": "/blog",
        "priority": "0.8",
        "changefreq": "weekly",
        "lastmod": DEFAULT_LASTMOD,
        "include_in_sitemap": True,
    },
    "portfolio": {
        "title": "Portfolio & CV",
        "description": (
            "View and download the CV and technical portfolio summary of Isiaka Mosudi covering "
            "network infrastructure, Linux systems, backend APIs, and IoT/edge engineering in Vienna."
        ),
        "path": "/portfolio",
        "priority": "0.7",
        "changefreq": "monthly",
        "lastmod": DEFAULT_LASTMOD,
        "include_in_sitemap": True,
    },
    "gallery": {
        "title": "Gallery",
        "description": (
            "Visual highlights from Isiaka Mosudi's engineering career: network deployments, "
            "API stakeholder sessions, technical training workshops, and IEEE SMC 2025."
        ),
        "path": "/gallery",
        "priority": "0.6",
        "changefreq": "monthly",
        "lastmod": DEFAULT_LASTMOD,
        "include_in_sitemap": True,
    },
    "contact": {
        "title": "Contact",
        "description": (
            "Contact Isiaka Mosudi in Vienna for IT stability services, infrastructure engineering, "
            "research collaboration, or software and API projects via form, email, or WhatsApp."
        ),
        "path": "/contact",
        "priority": "0.8",
        "changefreq": "monthly",
        "lastmod": DEFAULT_LASTMOD,
        "include_in_sitemap": True,
    },
    "network_infra": {
        "title": "Enterprise Network Infrastructure",
        "description": (
            "Multi-VLAN enterprise network architecture with 8 network segments, NAT/PAT routing, "
            "SSH v2 hardening, SNMP monitoring, and NTP synchronisation documented with MermaidJS."
        ),
        "path": "/network-infrastructure",
        "priority": "0.7",
        "changefreq": "yearly",
        "lastmod": "2025-03-19",
        "include_in_sitemap": True,
    },
    "infra_monitoring": {
        "title": "Icinga2 Monitoring System",
        "description": (
            "Distributed infrastructure monitoring built with Icinga2 and Icinga Web 2 across AWS EC2 "
            "and Docker containers, monitoring HTTP and MySQL service availability."
        ),
        "path": "/icinga2-monitoring-system",
        "priority": "0.7",
        "changefreq": "yearly",
        "lastmod": DEFAULT_LASTMOD,
        "include_in_sitemap": True,
    },
    "kvm_gluster_infra": {
        "title": "KVM & GlusterFS Virtualisation",
        "description": (
            "Self-managed two-site KVM virtualisation on Ubuntu Server with GlusterFS replication, "
            "pfSense VPN, Vyatta routing, and centralised Icinga2 monitoring."
        ),
        "path": "/kvm-virtualisation",
        "priority": "0.7",
        "changefreq": "yearly",
        "lastmod": DEFAULT_LASTMOD,
        "include_in_sitemap": True,
    },
    "point_to_point": {
        "title": "LASRRA Point-to-Point Wireless Link",
        "description": (
            "Long-distance point-to-point wireless line-of-sight analysis covering 34.99 km between "
            "Alausa (Ikeja) and Sangotedo for LASRRA network expansion."
        ),
        "path": "/point-to-point",
        "priority": "0.7",
        "changefreq": "yearly",
        "lastmod": DEFAULT_LASTMOD,
        "include_in_sitemap": True,
    },
    "impressum": {
        "title": "Impressum",
        "description": (
            "Legal notice (Impressum) for mioemi.com, operated by Isiaka Mosudi in Vienna, Austria."
        ),
        "path": "/impressum",
        "priority": "0.2",
        "changefreq": "yearly",
        "lastmod": DEFAULT_LASTMOD,
        "include_in_sitemap": False,
    },
    "privacy": {
        "title": "Privacy Policy",
        "description": (
            "Privacy notice (Datenschutzerklärung) explaining how mioemi.com handles contact form submissions, "
            "email delivery via AWS SES, Google reCAPTCHA, and server logs."
        ),
        "path": "/privacy",
        "priority": "0.2",
        "changefreq": "yearly",
        "lastmod": DEFAULT_LASTMOD,
        "include_in_sitemap": True,
    },
    "message_sent": {
        "title": "Message Sent",
        "description": "Confirmation page after submitting the contact form on mioemi.com.",
        "path": "/message-sent",
        "robots": "noindex, follow",
        "include_in_sitemap": False,
    },
}


def resolve_seo(endpoint: str | None, override: dict | None = None, fallback_path: str = "/") -> dict:
    """Build resolved SEO dict for templates from endpoint defaults + optional override."""
    base = PAGE_META.get(endpoint or "", {}).copy()
    if override:
        base.update(override)

    path = base.get("path", fallback_path)
    if not path.startswith("/"):
        path = f"/{path}"
    canonical = f"{SITE_URL}{path}" if path != "/" else SITE_URL

    raw_title = base.get("title")
    full_title = base.get("full_title") or format_title(raw_title)
    description = base.get(
        "description",
        (
            "Portfolio and IT services site of Isiaka Mosudi (Mio), an IoT, edge systems, "
            "and infrastructure engineer based in Vienna, Austria."
        ),
    )

    return {
        "title": full_title,
        "description": description,
        "canonical": canonical,
        "og_type": base.get("og_type", "website"),
        "og_image": base.get("og_image", DEFAULT_OG_IMAGE),
        "og_image_alt": base.get("og_image_alt", DEFAULT_OG_IMAGE_ALT),
        "robots": base.get("robots", "index, follow"),
    }


def person_jsonld() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": "Isiaka Mosudi",
        "alternateName": ["Isiaka Olukayode Mosudi", "Mio"],
        "url": SITE_URL,
        "jobTitle": "IT Infrastructure, IoT & Edge Systems Engineer",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Vienna",
            "addressCountry": "AT",
        },
        "sameAs": [
            "https://github.com/imosudi",
            "https://www.linkedin.com/in/isiaka-mosudi/",
        ],
    }


def website_jsonld() -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": SITE_TAGLINE,
        "url": SITE_URL,
        "inLanguage": "en-GB",
        "author": {
            "@type": "Person",
            "name": "Isiaka Mosudi",
            "url": SITE_URL,
        },
    }


def professional_service_jsonld() -> dict:
    """LocalBusiness / ProfessionalService schema using only verified site facts."""
    return {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "name": "Isiaka Mosudi: IT Stability Services",
        "url": f"{SITE_URL}/services",
        "description": (
            "IT stability services, network troubleshooting, email reliability, encrypted backups, "
            "Linux server health audits, and API automation for SMEs in Vienna, Austria."
        ),
        "email": "imosudi@outlook.com",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Vienna",
            "addressCountry": "AT",
        },
        "areaServed": {
            "@type": "City",
            "name": "Vienna",
        },
        "priceRange": "€39 - €900",
        "provider": {
            "@type": "Person",
            "name": "Isiaka Mosudi",
            "url": SITE_URL,
        },
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "IT Stability & Infrastructure Services",
            "itemListElement": [
                {
                    "@type": "Offer",
                    "itemOffered": {
                        "@type": "Service",
                        "name": "Wi-Fi Stabilisation",
                        "description": "Diagnosis and lasting stabilisation of unstable or slow wireless connectivity.",
                    },
                    "priceCurrency": "EUR",
                    "priceSpecification": {
                        "@type": "PriceSpecification",
                        "priceCurrency": "EUR",
                        "minPrice": 120,
                        "maxPrice": 220,
                    },
                },
                {
                    "@type": "Offer",
                    "itemOffered": {
                        "@type": "Service",
                        "name": "Internet Dropout Repair",
                        "description": "Diagnosis and correction of router, NAT, and DHCP conflicts.",
                    },
                    "price": "140",
                    "priceCurrency": "EUR",
                },
                {
                    "@type": "Offer",
                    "itemOffered": {
                        "@type": "Service",
                        "name": "Shared Folder / NAS Access",
                        "description": "Restore secure file access and permission structure.",
                    },
                    "price": "120",
                    "priceCurrency": "EUR",
                },
                {
                    "@type": "Offer",
                    "itemOffered": {
                        "@type": "Service",
                        "name": "Email Reliability Setup",
                        "description": "SPF, DKIM and delivery corrections for dependable communication.",
                    },
                    "priceCurrency": "EUR",
                    "priceSpecification": {
                        "@type": "PriceSpecification",
                        "priceCurrency": "EUR",
                        "minPrice": 280,
                        "maxPrice": 520,
                    },
                },
                {
                    "@type": "Offer",
                    "itemOffered": {
                        "@type": "Service",
                        "name": "Automatic Backup Protection",
                        "description": "Encrypted daily backups with restore verification.",
                    },
                    "price": "420",
                    "priceCurrency": "EUR",
                },
                {
                    "@type": "Offer",
                    "itemOffered": {
                        "@type": "Service",
                        "name": "Linux Server Health Audit",
                        "description": "Security hardening, container reliability, performance analysis, and backup integrity validation.",
                    },
                    "priceCurrency": "EUR",
                    "priceSpecification": {
                        "@type": "PriceSpecification",
                        "priceCurrency": "EUR",
                        "minPrice": 300,
                        "maxPrice": 900,
                    },
                },
            ],
        },
    }


def faq_jsonld(items: list[tuple[str, str]]) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": a,
                },
            }
            for q, a in items
        ],
    }


def get_sitemap_entries(extra_entries: list[dict] | None = None) -> list[dict]:
    """Return ordered list of URL dicts for /sitemap.xml."""
    entries: list[dict] = []
    for meta in PAGE_META.values():
        if not meta.get("include_in_sitemap"):
            continue
        path = meta["path"]
        loc = f"{SITE_URL}{path}" if path != "/" else f"{SITE_URL}/"
        entries.append(
            {
                "loc": loc,
                "lastmod": meta.get("lastmod", DEFAULT_LASTMOD),
                "changefreq": meta.get("changefreq", "monthly"),
                "priority": meta.get("priority", "0.5"),
            }
        )
    if extra_entries:
        entries.extend(extra_entries)
    return entries
