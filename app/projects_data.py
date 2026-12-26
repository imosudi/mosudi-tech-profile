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
        "date": "TODO: Owner to confirm date range",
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
        "date": "TODO: Owner to confirm date range",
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
        "date": "TODO: Owner to confirm date",
        "status": "Completed",
        "summary": (
            "Design and field line-of-sight analysis of a 34.99 km point-to-point wireless "
            "link interconnecting two geographically separated sites."
        ),
        "features": [
            "34.99 km line-of-sight survey between Alausa (Ikeja) and Sangotedo",
            "GNSS coordinate verification with multiple reference landmarks",
            "Low-latency wireless bridge design (TODO: owner to confirm measured latency, date, and test conditions)",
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
            "Internet infrastructure, networking, AI and distributed systems explained from first "
            "principles. Inside Digital Systems breaks down how real-world digital and physical "
            "systems behave, in plain, accessible British English with concrete analogies for "
            "students, technicians, SME owners, and curious non-specialists."
        ),
        "problem": (
            "Infrastructure, networking, and edge-computing concepts are often buried in jargon "
            "or abstract theory, making it hard to connect underlying mechanisms to real-world consequences."
        ),
        "outcome": (
            "Active public RSS podcast feed publishing weekly 6–8 minute episodes on Wednesday "
            "evenings (Vienna time), alongside horizontal webcast videos, concise vertical shorts, "
            "and educational systems-thinking videos."
        ),
        "stack": [
            "Public RSS Podcast Feed",
            "First-Principles Systems Education",
            "Webcast Videos (1280×720)",
            "Short-Form Video (9:16)",
        ],
        "features": [
            "Weekly 6–8 minute podcast episodes covering networking, IoT/edge, AI mechanics, and distributed systems",
            "Plain-language explanations with concrete analogies (e.g. MQTT broker as post office)",
            "Companion webcast videos and systems-thinking explainers reusing real-world examples",
        ],
        "icons": ["broadcast", "mic", "rss"],
        "episodes": [
            {
                "title": "Why Edge AI Must Stay Cool",
                "date": "23 December 2026",
                "format": "Podcast episode & webcast",
                "summary": (
                    "Edge versus cloud trade-offs: latency, offline reliability, bandwidth, privacy, "
                    "heat in sealed enclosures, explicit failure, and hybrid edge/cloud architecture."
                ),
                "video_file": "videos/why-edge-ai-must-stay-cool-webcast-official.mp4",
                "transcript": [
                    "This is Inside Digital Systems. Tonight we are asking a deceptively simple question. When a camera, a sensor, or a factory machine needs artificial intelligence, should it send everything to the cloud, or should it think for itself, right where it stands?",
                    "Most of us were taught that bigger is smarter. A distant data centre has enormous computers, so surely that is where the intelligence should live. Why would a small box on a wall ever be the better choice?",
                    "Because intelligence is not only about how clever the answer is. It is also about whether the answer arrives in time. Imagine a production line inspecting parts as they move past a camera. If the system spots a defect, it may need to react in a fraction of a second. Sending every image away, waiting for a reply, and then acting can be too slow, even when the network is working perfectly.",
                    "So the first reason is latency, the delay between seeing something and deciding what to do. But modern networks are fast. Is that delay really enough to matter?",
                    "Sometimes, yes. Distance itself imposes a limit, because signals cannot travel faster than light. Then you add the journey through routers, the queue at the other end, and the return journey. None of those steps is huge on its own, but together they can turn an instant reaction into a late one. At the edge, the decision happens beside the sensor, so the round trip almost disappears.",
                    "That makes sense for factories and vehicles. What about reliability? A cloud service can be very dependable.",
                    "It can, and that is why the cloud still matters. But a local system has a different kind of reliability. If the internet connection drops, a well designed edge device can keep doing its essential job. It can keep watching, keep counting, and keep raising alarms. Later, when the connection returns, it can send a summary of what happened. The cloud becomes the place for learning and coordination, not a single point of failure for every moment.",
                    "There is also the question of data volume. A camera does not produce a trickle. It produces a flood.",
                    "Exactly. Sending continuous video from hundreds of cameras is expensive, and most of those frames contain nothing interesting. Edge intelligence acts like a thoughtful filter. Instead of saying, here is everything I saw, the device can say, I saw three events that matter, and here is the evidence. That saves bandwidth, reduces storage, and often improves privacy, because raw images do not need to leave the building.",
                    "Privacy is a strong point. In a hospital, a home, or a workplace, people may accept a local alert without accepting that every image is uploaded somewhere else.",
                    "Yes. Processing near the source lets you design for data minimisation from the start. Keep the sensitive material local, share only the result, and be clear about what is retained. That is not automatic, of course. An edge device can still be badly designed. But the architecture gives you a better starting point.",
                    "So far, the edge sounds like the obvious winner. Where does the story become difficult?",
                    "Heat. A small computer doing artificial intelligence work consumes power, and that power becomes heat. In an office, a fan and cool air solve the problem. In a sealed enclosure on a factory floor, or outdoors in summer, heat has nowhere easy to go. As the processor gets hotter, it may slow itself down to protect itself. Then the very system you placed nearby for speed becomes slower precisely when it is working hardest.",
                    "That is a lovely paradox. The cloud has air conditioning and space. The edge has proximity, but it also has physics.",
                    "Precisely. Good edge design is therefore not only software design. It is thermal design, power design, and honest scheduling. You need to know which device is hot, which one is busy, which one has the right accelerator free, and which job can wait a moment without harm. A smart system does not merely ask, who is free? It asks, who can do this work safely, quickly, and without creating the next failure?",
                    "That sounds like traffic management. You do not send every car down the same road just because it was fastest a minute ago.",
                    "That is a good analogy. And it leads to the real lesson. The choice is rarely cloud or edge. The strongest systems use both, each for what it does best. The edge handles the immediate, the private, and the essential. The cloud handles training, long term analysis, fleet wide updates, and the questions that benefit from seeing patterns across many sites.",
                    "So if someone is designing a digital system, what should they ask first?",
                    "Ask four questions. How quickly must the decision be made? What happens if the connection fails? How much raw data truly needs to leave the site? And can the local hardware sustain the work in its real environment, not just on a laboratory bench? Those answers usually tell you where the intelligence belongs.",
                    "And perhaps a fifth question. What should the system do when every option is under pressure? Fail silently, or say clearly that it cannot safely do the work?",
                    "That may be the most important question of all. A trustworthy system makes its limits visible. It queues, it degrades gracefully, or it refuses explicitly, rather than pretending. In digital infrastructure, honesty is a feature.",
                    "So tonight's takeaway is simple. The cloud is powerful, but distance has a cost. The edge is responsive, but heat and power set boundaries. Great engineering is placing each decision where it belongs.",
                    "Exactly. Inside Digital Systems, the smartest place is not always the biggest place. Sometimes it is the closest place that can think clearly, stay cool, and tell the truth about its limits. Thank you for listening, and we will see you in the next episode.",
                ],
            },
            {
                "title": "MQTT: How Small Devices Talk Without Shouting",
                "date": "26 December 2026",
                "format": "Podcast episode & webcast",
                "summary": (
                    "Publish/subscribe messaging, the broker-as-post-office analogy, lightweight framing, "
                    "keep-alive and last-will messages, QoS 0/1/2, retained messages, security, and edge devices reporting home."
                ),
                "video_file": "videos/ids-mqtt-today-1280x720-v2.mp4",
                "transcript": [
                    "This is Inside Digital Systems. Last time, we asked where a small device should think: beside the sensor, or far away in the cloud? Today, we ask the next question. Once that device has something to say, how should it speak?",
                    "Imagine a temperature sensor in a home in Lagos. Imagine a meter in Vienna. Imagine a small device watching a pump, a gate, or a solar panel. None of them has much power to waste. None of them should be shouting all day just to say, \u201cI am still here. Nothing has changed.\u201d And yet, when something does change, we need to hear it quickly. That is the problem MQTT was designed to solve.",
                    "MQTT is a messaging protocol for small devices. It was created in 1999 by Andy Stanford-Clark of IBM and Arlen Nipper, originally to monitor oil pipelines over expensive and unreliable satellite links. Think about that for a moment. If every byte costs money, and the connection can disappear, you design your messages very differently. You make them small. You make them patient. You make them survive interruption. Those same qualities now serve sensors, meters, vehicles, factories, and homes all over the world.",
                    "So, how does MQTT work? It does not work like a telephone call. In a telephone call, one person calls another person directly. Both must be present. If the other person does not answer, the conversation does not happen. MQTT works more like a post office, or perhaps a notice board.",
                    "A device publishes a message to a named topic. A topic is simply an address made of words, such as home, living room, temperature. Another device, or an application, subscribes to that topic because it cares about those messages. Between them sits a broker. The broker receives each published message and delivers it to everyone who has subscribed. The sensor does not need to know who is listening. The listener does not need to know where the sensor is. They only need to agree on the topic.",
                    "That separation is powerful. Today, one dashboard may be listening. Tomorrow, we may add a phone application, a database, and an alarm. The sensor does not change. It keeps publishing to the same topic, and the broker shares the news with whoever has asked for it. We can also listen broadly. A subscriber can ask for every temperature in a building, or every message from one machine, without naming each sensor one by one. The topic becomes a map of the system: building, floor, room, device, measurement. A good topic structure is not decoration. It is how we keep thousands of small voices organised.",
                    "Now, why is MQTT so light? First, the messages can be very small. A temperature reading does not need a long letter with it. It can be just a number. MQTT adds very little overhead around that number, so a battery-powered device spends less energy transmitting.",
                    "Second, the connection is designed for poor networks. A device can say, in effect, \u201cIf I disappear unexpectedly, please tell the others.\u201d That is called a last will. It is prepared in advance, like leaving a note before a journey: if you do not hear from me, something has gone wrong. There is also a keep-alive. Every so often, the device quietly confirms that it is still there. Not a shout. A whisper. Just enough for the broker to know the connection is alive.",
                    "Third, MQTT lets us choose how carefully a message must be delivered. This is called quality of service, and there are three levels. Level zero means: send it once, and do not wait for confirmation. That sounds careless, but sometimes it is exactly right. If a sensor reports every ten seconds, losing one reading is not a disaster. The next reading is already coming. Level one means: keep trying until the receiver confirms. The message will arrive at least once. But notice those words: at least once. If the confirmation is lost, the sender may try again, and the message may arrive twice. For a temperature reading, a duplicate is harmless. For a payment, or for opening a gate, we must think more carefully. Level two means: exactly once. The sender and receiver go through a more careful exchange so that the message is delivered one time, and only one time. That promise is valuable, but it costs more messages, more time, and more energy.",
                    "Here is the lesson hiding inside those three levels. In distributed systems, reliability is not free. Every guarantee has a price. A good engineer does not ask for the strongest guarantee everywhere. A good engineer asks: what happens if this message is lost? What happens if it arrives twice? What happens if it arrives late? Then the engineer chooses the level that matches the consequence.",
                    "MQTT also has retained messages. The broker can remember the last known value on a topic. So when a new dashboard connects, it does not have to wait in silence for the next report. It immediately receives the last known temperature, the last known state, the last known truth. It may be a little old, and we should remember that. But it is a starting point, not a blank page.",
                    "Of course, quiet does not mean careless. A broker that accepts messages from anyone is an open door. Real systems need authentication, so we know which device is speaking. They need authorisation, so each device can publish only where it should. And they need encryption, so the message cannot be read or changed on its journey. A small protocol still deserves serious security. In fact, because these devices may sit in homes, factories, and streets for years, security matters more, not less.",
                    "So let us return to our sensor. It does not shout. It does not maintain a heavy conversation all day. It publishes a small message to a clear topic. The broker delivers it to those who care. If the connection drops, the system can notice. If the message matters, we can ask for stronger delivery. If a new listener arrives, the last known value is waiting. That is how small devices talk without shouting.",
                    "And it connects to what we said last time. Edge intelligence decides what is worth saying. MQTT gives that decision a light, patient way to travel. Think locally. Speak sparingly. And when you speak, make every byte earn its place. This is Inside Digital Systems. Thank you for listening. Join me next time, as we continue to open up the systems behind our everyday world.",
                ],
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
        "date": "TODO: Owner to confirm dates",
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
            "Simulation demonstrated adaptive scheduling behaviour logged over MQTT. "
            "[TODO: Owner to supply measured power-saving percentage, test date, and conditions.]"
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
        "date": "TODO: Owner to confirm dates",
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
            "Server-side API validates rotating encrypted payloads within adaptive time windows; "
            "offline client handling remains planned. [TODO: Owner to confirm repo/demo link and pilot results.]"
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
        "date": "TODO: Owner to confirm dates",
        "lastmod": "2026-12-26",
        "status": "Project Entry",
        "role": "TODO: Owner to confirm role",
        "summary": (
            "A mobile-first car marketplace for buyers, sellers, and swappers in Nigeria, "
            "integrating secure messaging, media listings, and premium monetisation."
        ),
        "problem": (
            "Fragmented vehicle listings and informal chat workflows made comparing cars, "
            "verifying enquiries, and arranging swaps inefficient."
        ),
        "outcome": "[TODO: Owner to supply status, user/pilot metrics, and public repo or store link.]",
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
        "date": "TODO: Owner to confirm dates",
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
        "outcome": "[TODO: Owner to confirm repo link, demo screenshots, and current status.]",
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
        "date": "TODO: Owner to confirm dates",
        "lastmod": "2026-12-26",
        "status": "Research Concept / Prototype",
        "role": "Researcher / Architect",
        "summary": (
            "An IoT-driven cyber-physical framework for detecting infrastructure vandalism "
            "and theft using distributed edge sensors and machine learning."
        ),
        "problem": (
            "Remote utility and telecom infrastructure suffers vandalism and theft where "
            "continuous central video streaming is too costly in power and bandwidth."
        ),
        "outcome": "[TODO: Owner to confirm simulation results, dates, and publication/repo links.]",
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
        "date": "TODO: Owner to confirm dates",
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
        "outcome": "[TODO: Owner to confirm paper citation (e.g. IEEE SMC 2025 if applicable), dates, and link.]",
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
        "date": "TODO: Owner to confirm dates",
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
        "outcome": "[TODO: Owner to confirm GitHub repo link, status, and supported device metrics.]",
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
        "date": "TODO: Owner to confirm dates",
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
            "Exports structured JSON and CSV logs per simulation run with Matplotlib plots. "
            "[TODO: Owner to confirm repo link, dates, and sample benchmark plot.]"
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
