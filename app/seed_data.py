"""Idempotent initial database seeding from existing static site data."""

from __future__ import annotations

from .extensions import db
from .models import GalleryPhoto, PodcastEpisode, ProjectEntry, ServiceFaq, ServiceOffering
from .projects_data import DETAIL_PROJECTS, get_project_by_slug

GALLERY_SECTIONS: list[tuple[str, str, str, list[tuple[str, int, int]]]] = [
    (
        "data_centre_operations",
        "Data Centre Operations",
        "Data centre operations",
        [
            ("IMG_20260703_133205_441.jpg", 1400, 1050),
            ("IMG_20260703_133340_569.jpg", 1400, 1050),
            ("IMG_20260703_161534_302.jpg", 1400, 1050),
            ("IMG_20260703_161615_091.jpg", 1400, 1050),
            ("IMG_20260703_161621_793.jpg", 1400, 1050),
            ("IMG_20260703_161653_022.jpg", 1400, 1050),
            ("IMG_20260703_161701_158.jpg", 1400, 1050),
            ("IMG_20260703_161705_511.jpg", 1400, 1050),
            ("IMG_20260706_191808_680.jpg", 1050, 1400),
            ("IMG_20260706_191833_953.jpg", 1050, 1400),
            ("IMG_20260706_201240_203.jpg", 1050, 1400),
        ],
    ),
    (
        "api_project",
        "API Project Stakeholders Explainer",
        "API project stakeholder session",
        [
            ("IMG_20220301_153402_6.jpg", 700, 1400),
            ("IMG_20220301_153421_5.jpg", 1400, 700),
            ("IMG_20220301_153444_1.jpg", 1400, 700),
            ("IMG_20220301_153559_8.jpg", 1400, 700),
            ("IMG_20220302_114137_6.jpg", 1050, 1400),
            ("IMG_20220302_114145_4.jpg", 1050, 1400),
            ("IMG_20220302_125805_1.jpg", 1400, 700),
            ("IMG_20220302_125831_6.jpg", 700, 1400),
            ("IMG_20220302_125900_7.jpg", 700, 1400),
            ("IMG_20220302_130131_8.jpg", 700, 1400),
            ("IMG_20220302_130159_9.jpg", 700, 1400),
            ("IMG_20220302_130228_7.jpg", 1400, 700),
            ("IMG_20220302_130246_9.jpg", 700, 1400),
            ("IMG_20220303_095640_1.jpg", 700, 1400),
            ("IMG_20220303_095728_5.jpg", 700, 1400),
        ],
    ),
    (
        "training_session",
        "Technical Training Workshops",
        "Technical training workshop",
        [
            ("IMG_20170728_123227.jpg", 1400, 1050),
            ("img_20170801_171500_1024.jpg", 1024, 768),
            ("img_20170801_171506_1024.jpg", 1024, 768),
            ("img_20170801_171514_1024.jpg", 1024, 768),
            ("img_20170801_171523.jpg", 1400, 1050),
            ("img_20170801_171529_1024.jpg", 768, 1024),
            ("img_20170801_171529.jpg", 1050, 1400),
            ("IMG_20170801_180555.jpg", 1400, 1050),
            ("IMG_20170801_180650.jpg", 1400, 1050),
            ("IMG_20170801_180654.jpg", 1400, 1050),
        ],
    ),
    (
        "network_project",
        "Network Implementation",
        "Network infrastructure implementation",
        [
            ("IMG_20210122_183531_6.jpg", 1050, 1400),
            ("IMG_20210122_183542_5.jpg", 1050, 1400),
            ("IMG_20210123_102605_4.jpg", 700, 1400),
            ("IMG_20210123_102626_8.jpg", 700, 1400),
            ("IMG_20210123_102754_9.jpg", 1050, 1400),
            ("IMG_20210123_103002_2.jpg", 1050, 1400),
            ("IMG_20210123_103015_0.jpg", 1050, 1400),
            ("IMG_20210125_083711_4.jpg", 700, 1400),
            ("IMG_20210125_084046_9.jpg", 700, 1400),
            ("IMG_20210212_154832_7.jpg", 700, 1400),
            ("IMG_20210212_154853_4.jpg", 700, 1400),
            ("IMG_20210212_155011_5.jpg", 700, 1400),
            ("IMG_20210212_155030_1.jpg", 700, 1400),
            ("IMG_20250104_114219_4.jpg", 1050, 1400),
            ("IMG_20250223_182456_556.jpg", 1050, 1400),
            ("IMG_20250223_182507_034.jpg", 1050, 1400),
            ("IMG_20250223_182511_500.jpg", 1050, 1400),
            ("IMG_20250223_182610_263.jpg", 1050, 1400),
            ("IMG_20250225_192254_894.jpg", 1050, 1400),
            ("IMG_20250320_114944_483.jpg", 788, 1400),
            ("IMG_20250320_115123_753.jpg", 788, 1400),
            ("IMG_20250320_115155_960.jpg", 788, 1400),
            ("IMG_20250320_115220_721.jpg", 788, 1400),
            ("IMG_20250320_120100_559.jpg", 788, 1400),
            ("IMG_20250320_120138_924.jpg", 788, 1400),
        ],
    ),
    (
        "ieee_smc2025",
        "IEEE SMC 2025",
        "IEEE SMC 2025 conference",
        [
            ("2025-10-05_17_13_38.png", 1280, 960),
            ("IMG_20251005_134216_102.jpg", 1400, 1050),
            ("IMG_20251006_183527_858.jpg", 1050, 1400),
            ("IMG_20251006_185223_450.jpg", 1400, 1050),
            ("IMG_20251006_185500_844.jpg", 1400, 1050),
        ],
    ),
    (
        "personal",
        "Personal",
        "Isiaka Mosudi (Mio) portrait",
        [
            ("vienna_winter_portrait.jpg", 1050, 1400),
            ("full_length_winter_portrait.png", 1050, 1400),
        ],
    ),
]

INITIAL_SERVICES: list[dict] = [
    {
        "group_key": "fast_fix",
        "title": "Wi-Fi Stabilisation",
        "description": "Root-cause diagnosis and lasting stabilisation of unstable or slow wireless connectivity.",
        "price_label": "€120 – €220",
        "icon_class": "bi-wifi text-primary",
    },
    {
        "group_key": "fast_fix",
        "title": "Internet Dropout Repair",
        "description": "Diagnosis and correction of router, NAT, and DHCP conflicts.",
        "price_label": "€140 fixed",
        "icon_class": "bi-router text-primary",
    },
    {
        "group_key": "fast_fix",
        "title": "Shared Folder / NAS Access",
        "description": "Restore secure file access and permission structure.",
        "price_label": "€120",
        "icon_class": "bi-hdd-network text-primary",
    },
    {
        "group_key": "package",
        "title": "Office Network Resilience",
        "description": "Structured network design aimed at reducing outages and device conflicts.",
        "price_label": "€380 – €650",
        "icon_class": "bi-diagram-3 text-success",
    },
    {
        "group_key": "package",
        "title": "Email Reliability Setup",
        "description": "SPF, DKIM and delivery corrections for dependable communication.",
        "price_label": "€280 – €520",
        "icon_class": "bi-envelope-check text-success",
    },
    {
        "group_key": "package",
        "title": "Automatic Backup Protection",
        "description": "Encrypted daily backups with restore verification.",
        "price_label": "€420 setup",
        "icon_class": "bi-shield-lock text-success",
    },
    {
        "group_key": "package",
        "title": "Secure Remote Office",
        "description": "Controlled VPN access without exposing internal infrastructure.",
        "price_label": "€320 – €600",
        "icon_class": "bi-laptop text-success",
    },
    {
        "group_key": "care_plan",
        "title": "Monitoring Care",
        "description": "Uptime monitoring, disk alerts, and backup verification.",
        "price_label": "€39 – €79 / month",
        "icon_class": "bi-activity text-warning",
    },
    {
        "group_key": "care_plan",
        "title": "Full Stability Care",
        "description": "Priority support and structured preventative maintenance.",
        "price_label": "€120 – €240 / month",
        "icon_class": "bi-shield-check text-warning",
        "badge_text": "Most Selected",
    },
    {
        "group_key": "audit",
        "title": "Linux Server Health Audit",
        "description": (
            "Security hardening, container reliability, performance analysis, and backup integrity validation. "
            "Delivered by a Linux-certified engineer (LPIC-1, CompTIA Linux+)."
        ),
        "price_label": "€300 – €900",
        "icon_class": "bi-terminal text-dark",
    },
]

INITIAL_FAQS: list[tuple[str, str]] = [
    (
        "Which areas in Vienna do you cover?",
        "Services are focused on SMEs and offices in Vienna, Austria (on-site and remote). "
        "Exact districts and outer-radius travel terms are confirmed before booking.",
    ),
    (
        "Are prices fixed or hourly?",
        "Immediate problem fixes such as Internet Dropout Repair (€140) and Shared Folder / NAS Access (€120) "
        "are clearly priced up front; range-based packages (€120–€900) are quoted after a short assessment "
        "before any billable work starts.",
    ),
    (
        "What is excluded from the listed service prices?",
        "Replacement hardware, software licences, third-party SaaS/cloud subscriptions, cabling contractors, "
        "and out-of-hours emergency call-outs are excluded unless explicitly quoted in writing.",
    ),
    (
        "How quickly do you respond?",
        "Response-time commitments depend on the chosen engagement or care plan. Standard enquiry reply times "
        "will be confirmed in writing when we schedule your request.",
    ),
    (
        "Do you offer support in German as well as English?",
        "English is the primary working language; basic German communication is available for initial coordination.",
    ),
]


def seed_all_defaults() -> None:
    if PodcastEpisode.query.first() is None:
        ids_project = get_project_by_slug("inside-digital-systems")
        if ids_project:
            for idx, ep in enumerate(ids_project.get("episodes", []), start=1):
                db.session.add(
                    PodcastEpisode(
                        title=ep["title"],
                        date_label=ep["date"],
                        format_label=ep.get("format", "Podcast episode & webcast"),
                        summary=ep["summary"],
                        video_file=ep.get("video_file"),
                        display_order=idx * 10,
                        is_published=True,
                    )
                )

    if ProjectEntry.query.first() is None:
        for idx, p in enumerate(DETAIL_PROJECTS, start=1):
            db.session.add(
                ProjectEntry(
                    slug=p["slug"],
                    title=p["title"],
                    category=p["category"],
                    date_label=p.get("date", "2026"),
                    lastmod=p.get("lastmod", "2026-12-26"),
                    status=p.get("status", "Active"),
                    role=p.get("role", "Engineer"),
                    summary=p["summary"],
                    problem=p["problem"],
                    outcome=p["outcome"],
                    stack_csv=", ".join(p.get("stack", [])),
                    features_lines="\n".join(p.get("features", [])),
                    repo_url=p.get("repo_url"),
                    demo_url=p.get("demo_url"),
                    demo_label=p.get("demo_label"),
                    image=p.get("image"),
                    image_alt=p.get("image_alt"),
                    display_order=idx * 10,
                    is_published=True,
                )
            )

    if GalleryPhoto.query.first() is None:
        order = 10
        for sec_key, sec_title, alt_prefix, imgs in GALLERY_SECTIONS:
            for idx, (fname, w, h) in enumerate(imgs, start=1):
                db.session.add(
                    GalleryPhoto(
                        section_key=sec_key,
                        section_title=sec_title,
                        filename=fname,
                        width=w,
                        height=h,
                        alt_text=f"{alt_prefix} (photo {idx})",
                        display_order=order,
                        is_published=True,
                    )
                )
                order += 10

    if ServiceOffering.query.first() is None:
        for idx, svc in enumerate(INITIAL_SERVICES, start=1):
            db.session.add(
                ServiceOffering(
                    group_key=svc["group_key"],
                    title=svc["title"],
                    description=svc["description"],
                    price_label=svc["price_label"],
                    icon_class=svc["icon_class"],
                    badge_text=svc.get("badge_text"),
                    display_order=idx * 10,
                    is_published=True,
                )
            )

    if ServiceFaq.query.first() is None:
        for idx, (q, a) in enumerate(INITIAL_FAQS, start=1):
            db.session.add(
                ServiceFaq(
                    question=q,
                    answer=a,
                    display_order=idx * 10,
                    is_published=True,
                )
            )

    db.session.commit()
