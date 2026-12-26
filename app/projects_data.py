"""Structured catalogue of projects so every entry has its own canonical page."""

from __future__ import annotations

# Projects that have bespoke hand-crafted routes/templates.
CUSTOM_PROJECTS: list[dict] = [
    {
        "slug": "network-infrastructure",
        "url_endpoint": "network_infra",
        "title": "Enterprise Network Infrastructure",
        "category": "Networking",
        "date": "2025-03-19",
        "status": "Documented",
        "summary": (
            "A comprehensive configuration and documentation of a multi-VLAN enterprise network "
            "architecture integrating routing, NAT, and security controls for a mid-sized organisation."
        ),
        "features": [
            "Enterprise-class VLAN and IP schema with NAT/PAT routing",
            "Mermaid-based topology visualisation and structured Markdown documentation",
            "SSH, SNMP, and NTP configuration for secure management and monitoring",
        ],
        "icons": ["diagram-3", "shield-lock", "hdd-network"],
    },
    {
        "slug": "kvm-virtualisation",
        "url_endpoint": "kvm_gluster_infra",
        "title": "Own Virtualisation Infrastructure",
        "category": "Infrastructure",
        "date": "2024",
        "status": "Production / Case Study",
        "summary": (
            "Implementation of a self-managed KVM-based virtualisation environment spanning "
            "MTN Nigeria Data Centre and a remote UK colocation facility, achieving replication "
            "through GlusterFS across a pfSense site-to-site VPN."
        ),
        "features": [
            "Dual-site virtualisation with KVM and libvirt on Ubuntu Server",
            "GlusterFS replicated storage for redundancy and fault tolerance",
            "Vyatta Router OS and pfSense integration for routing, VPN, and firewalling",
        ],
        "icons": ["hdd-network", "router", "shield-lock"],
    },
    {
        "slug": "icinga2-monitoring-system",
        "url_endpoint": "infra_monitoring",
        "title": "Infrastructure Monitoring & Alerting System",
        "category": "Monitoring",
        "date": "2023",
        "status": "Documented",
        "summary": (
            "A scalable network and server monitoring solution built on Icinga2, providing "
            "distributed monitoring, flexible alerting, and infrastructure visibility."
        ),
        "features": [
            "Icinga2 core with distributed monitoring across AWS EC2 and Docker",
            "HTTP and MySQL service health checks via Nagios plugins",
            "Icinga Web 2 interface backed by MySQL IDO",
        ],
        "icons": ["bar-chart", "bell", "server"],
    },
    {
        "slug": "point-to-point",
        "url_endpoint": "point_to_point",
        "title": "Point-to-Point Wireless Link Deployment",
        "category": "Wireless",
        "date": "Field survey",
        "status": "Completed",
        "summary": (
            "Design and field line-of-sight analysis of a 34.99 km point-to-point wireless "
            "link interconnecting two geographically separated sites."
        ),
        "features": [
            "34.99 km line-of-sight survey between Alausa (Ikeja) and Sangotedo",
            "GNSS coordinate verification with multiple reference landmarks",
            "Point-to-point wireless bridge architecture with dynamic routing and failover",
        ],
        "icons": ["wifi", "router", "arrow-left-right"],
    },
]

# Projects rendered using the shared projects/project_detail.html template at /projects/<slug>.
DETAIL_PROJECTS: list[dict] = [
    {
        "slug": "edgenergy",
        "title": "EdgeNergy",
        "category": "Edge & Energy",
        "date": "November 2025 – December 2026 (active)",
        "lastmod": "2026-12-26",
        "status": "Active (BSD 3-Clause)",
        "role": "Creator / Engineer",
        "summary": (
            "An open, reproducible device-to-edge-to-cloud architecture for real-time smart home "
            "energy monitoring, appliance disaggregation (NILM), and intelligent power analytics. "
            "EdgeNergy combines IoT telemetry, Eclipse Mosquitto MQTT messaging, and lightweight "
            "TensorFlow Lite (TinyML) inference running directly at the edge, enabling low-latency, "
            "local-first, privacy-preserving energy intelligence in a Dockerised stack."
        ),
        "problem": (
            "Cloud-only smart home energy monitors introduce latency, bandwidth overhead, and "
            "privacy exposure for raw voltage, current, and appliance-usage telemetry."
        ),
        "outcome": (
            "Open-source BSD 3-Clause repository providing Docker Compose orchestration for "
            "Eclipse Mosquitto, the Python edge preprocessing and TFLite NILM inference service, "
            "an Nginx MQTT WebSockets dashboard, a mock telemetry publisher, and unit test suites "
            "for benchmarking latency, accuracy, privacy, and bandwidth efficiency."
        ),
        "stack": [
            "Python 3.10+",
            "Docker & Docker Compose",
            "MQTT (Eclipse Mosquitto)",
            "TensorFlow Lite (TinyML / NILM)",
            "ESP32 / Raspberry Pi / Orange Pi",
            "Nginx Web Dashboard",
        ],
        "features": [
            "Real-time telemetry ingestion (voltage, current, active power, optional CT waveform samples) via MQTT",
            "Local-first TinyML appliance disaggregation (NILM), anomaly detection, and transient event logging",
            "One-command Docker Compose deployment with broker, edge inference app, web dashboard, and test tools",
        ],
        "icons": ["lightning-charge", "cpu", "box-seam"],
        "repo_url": "https://github.com/imosudi/EdgeNergy",
        "demo_url": None,
        "image": None,
        "image_alt": None,
        "owner_todo": None,
    },
    {
        "slug": "inside-digital-systems",
        "title": "Inside Digital Systems",
        "category": "Podcast & Educational Media",
        "date": "December 2026 (weekly Wednesdays, Vienna time)",
        "lastmod": "2026-12-26",
        "status": "Active",
        "role": "Creator, Host & Educator",
        "summary": (
            "A weekly podcast and video series unpacking how networks, cloud platforms, "
            "AI, and connected edge devices actually work under the hood. Built for engineers, "
            "founders, and learners who want clear mental models without the buzzwords."
        ),
        "problem": (
            "Most explanations of networking, distributed systems, and edge computing either "
            "hide behind dense jargon or skip how real-world constraints shape system behaviour."
        ),
        "outcome": (
            "Public podcast feed publishing weekly episodes alongside webcast videos and "
            "short explainers that connect underlying architecture to practical trade-offs."
        ),
        "stack": [
            "Public RSS Podcast Feed",
            "Systems & Network Architecture",
            "Webcast Videos (1280×720)",
            "Short-Form Video (9:16)",
        ],
        "features": [
            "Weekly episodes covering networking protocols, edge AI, and distributed systems",
            "Everyday examples linking architecture choices to latency, power, and reliability",
            "Companion webcast videos and systems-thinking breakdowns",
        ],
        "icons": ["broadcast", "mic", "rss"],
        "episodes": [
            {
                "title": "Why Edge AI Must Stay Cool",
                "date": "23 December 2026",
                "format": "Podcast episode & webcast",
                "summary": (
                    "Explores when intelligence belongs beside the sensor instead of in the cloud: "
                    "round-trip latency, offline resilience, video bandwidth filtering, privacy by "
                    "data minimisation, thermal throttling in sealed enclosures, explicit failure, "
                    "and why resilient systems combine edge and cloud."
                ),
                "video_file": "videos/why-edge-ai-must-stay-cool-webcast-official.mp4",
            },
            {
                "title": "MQTT: How Small Devices Talk Without Shouting",
                "date": "26 December 2026",
                "format": "Podcast episode & webcast",
                "summary": (
                    "Covers why Andy Stanford-Clark and Arlen Nipper created MQTT in 1999 for "
                    "unreliable satellite links, publish/subscribe topics and the post-office broker "
                    "analogy, keep-alive and last-will messages, QoS 0/1/2 trade-offs, retained "
                    "messages, and why authentication, authorisation, and encryption still matter."
                ),
                "video_file": "videos/ids-mqtt-today-1280x720-v2.mp4",
            },
            {
                "title": "Chicken Coop and Fish Pond: An Integrated Farm System",
                "date": "26 December 2026",
                "format": "Educational video (5 min)",
                "summary": (
                    "Using a real-world integrated farm to teach systems thinking: producers, processors, "
                    "consumers, feedback loops, limits, and failure."
                ),
            },
        ],
        "repo_url": None,
        "demo_url": "https://muse.ai/podcasts/feed/580222428518505/7350bfb0-30f1-4af4-a027-76d370bf4790",
        "demo_label": "Public Podcast RSS Feed",
        "image": None,
        "image_alt": None,
        "owner_todo": None,
    },
    {
        "slug": "iot-adaptive-sensor-network",
        "title": "IoT-Based Adaptive Sensor Network",
        "category": "IoT & Research",
        "date": "Research Project",
        "lastmod": "2026-12-26",
        "status": "Research Prototype",
        "role": "Lead Researcher / Engineer",
        "summary": (
            "A smart agricultural monitoring framework designed for West African farm settlements. "
            "Uses adaptive sensing algorithms to adjust sensor sleep cycles based on environmental "
            "conditions, balancing power efficiency and data reliability."
        ),
        "problem": (
            "Fixed-interval agricultural sensors deplete battery reserves quickly in remote, "
            "off-grid farm settlements where maintenance visits are infrequent."
        ),
        "outcome": (
            "Simulation demonstrated adaptive scheduling behaviour and interval telemetry logging over MQTT, "
            "adjusting reporting cadence to changing environmental conditions."
        ),
        "stack": ["Embedded Java", "MQTT", "Adaptive Sensing", "IoT Simulation"],
        "features": [
            "Embedded Java simulation with dynamic sensor scheduling",
            "Wireless data collection and MQTT integration",
            "Performance analytics via adaptive interval logging",
        ],
        "icons": ["cpu", "wifi", "graph-up"],
        "repo_url": None,
        "demo_url": None,
        "image": "images/adaptive_iot_project.png",
        "image_alt": "Architecture diagram of the IoT adaptive sensor network for smart agriculture",
        "owner_todo": "Confirm dates, GitHub repo link (if public), and quantitative battery/reliability metrics.",
    },
    {
        "slug": "moving-window-qr-attendance",
        "title": "Moving Window QR Attendance System",
        "category": "Backend & Security",
        "date": "Prototype",
        "lastmod": "2026-12-26",
        "status": "Prototype",
        "role": "Designer / Backend Developer",
        "summary": (
            "A cost-effective lecture attendance tracking solution leveraging dynamically changing "
            "QR codes to reduce proxy attendance without relying on GPS or Wi-Fi proximity."
        ),
        "problem": (
            "Static QR codes or paper sign-in sheets are trivial to share remotely, while "
            "biometric or GPS-based attendance tools add cost and privacy friction."
        ),
        "outcome": (
            "Server-side API validates rotating encrypted payloads within adaptive time windows, "
            "blocking out-of-window submissions while keeping client integration lightweight."
        ),
        "stack": ["Python", "REST API", "Dynamic QR Codes", "Time-Based Validation"],
        "features": [
            "Encrypted payload validation via adaptive time windows",
            "Server-side API for QR generation and verification",
            "Client-side rendering with offline handling (planned)",
        ],
        "icons": ["shield-lock", "cloud-arrow-up", "phone"],
        "repo_url": None,
        "demo_url": None,
        "image": "images/moving_window_project.png",
        "image_alt": "Diagram showing moving time-window validation for dynamic QR lecture attendance",
        "owner_todo": "Confirm dates, repo/demo link, and any classroom pilot metrics.",
    },
    {
        "slug": "carstand-marketplace",
        "title": "CarStand: Smart Vehicle Marketplace",
        "category": "Mobile & Full-Stack",
        "date": "Mobile App Project",
        "lastmod": "2026-12-26",
        "status": "Case Study",
        "role": "Mobile & Backend Developer",
        "summary": (
            "A mobile-first car marketplace for buyers, sellers, and swappers in Nigeria, "
            "integrating secure messaging, media listings, and premium monetisation."
        ),
        "problem": (
            "Fragmented vehicle listings and informal chat workflows made comparing cars, "
            "verifying enquiries, and arranging swaps inefficient."
        ),
        "outcome": (
            "Delivered a Flutter and Firebase marketplace prototype featuring in-app chat, "
            "voice/video enquiry support, media listings, and boosted listing analytics."
        ),
        "stack": ["Flutter", "Firebase", "In-App Chat", "Media Storage"],
        "features": [
            "Secure chat with voice/video calls",
            "Boosted listings and analytics dashboard",
            "Developed using Flutter and Firebase",
        ],
        "icons": ["chat-dots", "broadcast-pin", "phone"],
        "repo_url": None,
        "demo_url": None,
        "image": None,
        "image_alt": None,
        "owner_todo": "Confirm role, dates, screenshot, repo/demo link, and outcome.",
    },
    {
        "slug": "creovue-analytics",
        "title": "Creovue Analytics Tool (Prototype)",
        "category": "Web & Analytics",
        "date": "Web Prototype",
        "lastmod": "2026-12-26",
        "status": "Prototype",
        "role": "Developer",
        "summary": (
            "A Flask-based prototype that assists content creators in tracking engagement, "
            "video metrics, and optimisation opportunities for YouTube channels."
        ),
        "problem": (
            "Creators often need a simplified view linking publishing habits and engagement "
            "trends without wading through complex raw studio exports."
        ),
        "outcome": (
            "Built a modular API-first Flask dashboard prototype presenting channel engagement "
            "metrics and structured optimisation summaries."
        ),
        "stack": ["Python", "Flask", "REST API", "Analytics Dashboard"],
        "features": [
            "Real-time performance dashboard",
            "AI-assisted content insights (prototype)",
            "Modular API-first architecture",
        ],
        "icons": ["graph-up-arrow", "pie-chart", "file-earmark-code"],
        "repo_url": None,
        "demo_url": None,
        "image": "images/creovue_project.png",
        "image_alt": "Mockup of the Creovue Flask analytics dashboard for content creators",
        "owner_todo": "Confirm dates, repo/demo link, and current prototype status.",
    },
    {
        "slug": "sentinelpi",
        "title": "SentinelPi: Intelligent Infrastructure Surveillance",
        "category": "IoT & Edge Security",
        "date": "Research Project",
        "lastmod": "2026-12-26",
        "status": "Research Prototype",
        "role": "Researcher / Architect",
        "summary": (
            "An IoT-driven cyber-physical framework for detecting infrastructure vandalism "
            "and theft using distributed edge sensors and machine learning."
        ),
        "problem": (
            "Remote utility and telecom infrastructure suffers vandalism and theft where "
            "continuous central video streaming is too costly in power and bandwidth."
        ),
        "outcome": (
            "Designed a hierarchical L0–L4 edge/fog node simulation model performing local "
            "anomaly detection and forwarding compact alerts to the cloud."
        ),
        "stack": ["Edge Computing", "Fog Computing", "Python", "Anomaly Detection"],
        "features": [
            "Edge-based anomaly detection with fog computing",
            "Hierarchical L0–L4 node simulation",
            "Cloud sync and adaptive node metrics",
        ],
        "icons": ["camera-video", "diagram-3", "cloud-check"],
        "repo_url": None,
        "demo_url": None,
        "image": None,
        "image_alt": None,
        "owner_todo": "Confirm dates, diagram, repo/paper link, and evaluation results.",
    },
    {
        "slug": "geo-mec",
        "title": "GEO-MEC: Geographic Context-Aware Mobility Management",
        "category": "Edge & 6G Research",
        "date": "Research Framework",
        "lastmod": "2026-12-26",
        "status": "Research Framework",
        "role": "Researcher",
        "summary": (
            "A research-driven edge computing framework integrating predictive mobility analytics "
            "and geospatial intelligence for next-generation 6G edge orchestration."
        ),
        "problem": (
            "Mobile edge workloads experience service interruption when handovers ignore "
            "geographic context and predicted movement trajectories."
        ),
        "outcome": (
            "Formulated a Multi-Access Edge Computing (MEC) and Cyber-Physical Systems orchestration "
            "model using geospatial context to plan proactive service handovers."
        ),
        "stack": ["Multi-Access Edge Computing (MEC)", "Cyber-Physical Systems", "Geospatial Analytics"],
        "features": [
            "Predictive mobility using geographic context",
            "Edge orchestration aimed at lower-latency handovers",
            "Built upon MEC and CPS integration concepts",
        ],
        "icons": ["globe", "router", "lightning"],
        "repo_url": None,
        "demo_url": None,
        "image": None,
        "image_alt": None,
        "owner_todo": "Confirm publication/IEEE SMC link, dates, diagram, and quantitative findings.",
    },
    {
        "slug": "iotlibre",
        "title": "IoTLibre: Open IoT Management Platform",
        "category": "IoT & Microservices",
        "date": "Open Platform",
        "lastmod": "2026-12-26",
        "status": "Project Entry",
        "role": "Developer / Architect",
        "summary": (
            "A modular open-source IoT orchestration platform for device, data, and "
            "rule-based automation management supporting BLE, MQTT, and REST APIs."
        ),
        "problem": (
            "Small teams often stitch together incompatible brokers and dashboards when "
            "onboarding heterogeneous BLE and MQTT devices."
        ),
        "outcome": (
            "Structured an extensible Flask microservice architecture unifying device provisioning, "
            "token-authenticated data flows, and rule-based automation."
        ),
        "stack": ["Python", "Flask Microservices", "MQTT", "BLE", "REST API"],
        "features": [
            "Unified device provisioning and monitoring",
            "Extensible module interface with Flask microservices",
            "Token-based security and data flow control",
        ],
        "icons": ["hdd-network", "code-square", "lock"],
        "repo_url": None,
        "demo_url": None,
        "image": None,
        "image_alt": None,
        "owner_todo": "Confirm GitHub repo link, dates, diagram, and licence.",
    },
    {
        "slug": "dynamic-fog-simulation",
        "title": "Dynamic Fog Network Simulation",
        "category": "Simulation & Research",
        "date": "Simulation Tool",
        "lastmod": "2026-12-26",
        "status": "Simulation Tool",
        "role": "Developer / Researcher",
        "summary": (
            "A Python-based simulation of multi-layer fog networks for agricultural IoT "
            "environments, tracking adaptive node health, PLR, CPU, and RTT over time."
        ),
        "problem": (
            "Evaluating multi-layer fog topologies directly on field hardware is slow and "
            "expensive before key KPIs (PLR, RTT, CPU load) are understood."
        ),
        "outcome": (
            "Exports structured JSON and CSV logs per simulation run alongside Matplotlib "
            "visualisations for comparing node KPIs across topologies."
        ),
        "stack": ["Python", "Matplotlib", "JSON / CSV Telemetry", "Fog Networking"],
        "features": [
            "Node-level KPI tracking and anomaly detection",
            "Matplotlib visualisation with persistent polling",
            "Exportable JSON and CSV logs per simulation run",
        ],
        "icons": ["activity", "bar-chart-line", "filetype-csv"],
        "repo_url": None,
        "demo_url": None,
        "image": None,
        "image_alt": None,
        "owner_todo": "Confirm GitHub repo link, dates, sample chart image, and key findings.",
    },
]

DETAIL_PROJECTS_BY_SLUG: dict[str, dict] = {p["slug"]: p for p in DETAIL_PROJECTS}


def get_project_by_slug(slug: str) -> dict | None:
    return DETAIL_PROJECTS_BY_SLUG.get(slug)


def get_project_sitemap_entries(site_url: str) -> list[dict]:
    return [
        {
            "loc": f"{site_url}/projects/{p['slug']}",
            "lastmod": p.get("lastmod", "2026-12-26"),
            "changefreq": "monthly",
            "priority": "0.6",
        }
        for p in DETAIL_PROJECTS
    ]
