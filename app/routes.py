import os
import re
import time
import urllib.request
from collections import defaultdict, deque
from email.utils import parsedate_to_datetime
from xml.etree.ElementTree import Element, SubElement, fromstring, tostring
from flask import Response, abort, render_template, redirect, request, url_for, flash
from flask_mail import Message
from flask_security import login_required, roles_required
from werkzeug.utils import secure_filename

from app.config import RECAPTCHA_SITE_KEY
from . import app, mail
from .extensions import db
from .forms import AdminActionForm, ContactForm, PodcastEpisodeForm, RssImportForm
from .models import PodcastEpisode, Project
from .projects_data import (
    CUSTOM_PROJECTS,
    DETAIL_PROJECTS,
    get_project_by_slug,
    get_project_sitemap_entries,
)
from .seo import (
    SITE_URL,
    faq_jsonld,
    get_sitemap_entries,
    professional_service_jsonld,
    resolve_seo,
)

# Simple in-memory contact form rate limiter (per remote IP).
# NOTE: On multi-process WSGI deployments, enforce rate limiting at Apache/reverse proxy too.
_CONTACT_RATE_LIMIT = int(os.getenv("CONTACT_RATE_LIMIT", "5"))
_CONTACT_RATE_WINDOW_SEC = int(os.getenv("CONTACT_RATE_WINDOW_SEC", "600"))
_contact_submissions: dict[str, deque[float]] = defaultdict(deque)


def _is_rate_limited(client_ip: str) -> bool:
    now = time.monotonic()
    hits = _contact_submissions[client_ip]
    while hits and now - hits[0] > _CONTACT_RATE_WINDOW_SEC:
        hits.popleft()
    if len(hits) >= _CONTACT_RATE_LIMIT:
        return True
    hits.append(now)
    return False


SERVICES_FAQ: list[tuple[str, str]] = [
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
        "English is the primary working language; basic German communication is available for initial coordination "
        "(German service summaries are currently in draft).",
    ),
]


@app.route("/robots.txt")
def robots_txt():
    lines = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /admin",
        "Disallow: /login",
        "Disallow: /register",
        "Disallow: /reset",
        "Disallow: /confirm",
        "Disallow: /change",
        "Disallow: /debug-mail",
        f"Sitemap: {SITE_URL}/sitemap.xml",
        "",
    ]
    return Response("\n".join(lines), mimetype="text/plain")


@app.route("/sitemap.xml")
def sitemap_xml():
    urlset = Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    all_entries = get_sitemap_entries(extra_entries=get_project_sitemap_entries(SITE_URL))
    for entry in all_entries:
        url_el = SubElement(urlset, "url")
        SubElement(url_el, "loc").text = entry["loc"]
        if entry.get("lastmod"):
            SubElement(url_el, "lastmod").text = entry["lastmod"]
        if entry.get("changefreq"):
            SubElement(url_el, "changefreq").text = entry["changefreq"]
        if entry.get("priority"):
            SubElement(url_el, "priority").text = entry["priority"]
    xml_bytes = tostring(urlset, encoding="utf-8", xml_declaration=True)
    return Response(xml_bytes, mimetype="application/xml; charset=utf-8")


@app.route('/')
def index():
    projects = Project.query.all()
    return render_template('index.html', title='Home', projects=projects)


@app.route('/about')
def about():
    return render_template('about.html', title='About Me')


@app.route('/projects')
def projects():
    return render_template(
        'projects.html',
        title='Projects',
        custom_projects=CUSTOM_PROJECTS,
        detail_projects=DETAIL_PROJECTS,
    )


@app.route('/projects/<slug>')
def project_detail(slug: str):
    project = get_project_by_slug(slug)
    if not project:
        abort(404)
    project_view = project.copy()
    if slug == "inside-digital-systems":
        db_episodes = (
            PodcastEpisode.query.filter_by(is_published=True)
            .order_by(PodcastEpisode.display_order.asc(), PodcastEpisode.id.desc())
            .all()
        )
        if db_episodes:
            project_view["episodes"] = [ep.to_dict() for ep in db_episodes]
    page_seo = resolve_seo(
        None,
        override={
            "title": project_view["title"],
            "description": project_view["summary"],
            "path": f"/projects/{project_view['slug']}",
        },
        fallback_path=f"/projects/{project_view['slug']}",
    )
    return render_template("projects/project_detail.html", project=project_view, page_seo=page_seo)

@app.route('/portfolio')
def portfolio():
    projects = Project.query.all()
    return render_template('portfolio.html', title='Portfolio', projects=projects)

@app.route("/contact", methods=["GET", "POST"])
def contact():
    form = ContactForm()
    if request.method == "POST":
        client_ip = (request.headers.get("X-Forwarded-For", "").split(",")[0].strip()
                     or request.remote_addr or "unknown")
        if _is_rate_limited(client_ip):
            flash("Too many submissions in a short period. Please try again later or email directly.", "error")
            return render_template("contact.html", title='Contact', form=form, RECAPTCHA_SITE_KEY=RECAPTCHA_SITE_KEY), 429

    if form.validate_on_submit():
        # Silent honeypot check for automated spam bots
        if form.website.data and form.website.data.strip():
            return redirect(url_for("message_sent"))

        try:
            subject_category = dict(form.subject_choice.choices).get(form.subject_choice.data, "")
            subject_text = form.subject.data.strip() or subject_category or "General Enquiry"

            msg = Message(
                subject=f"[Portfolio] {subject_text}",
                sender=os.getenv('MIO_MAIL_DEFAULT_SENDER', 'info@mioemi.com'),
                recipients=["info@mioemi.com"],
                body=f"From: {form.name.data} <{form.email.data}>\n\n{form.message.data}",
                reply_to=form.email.data
            )
            mail.send(msg)

            # Optional sender confirmation (disabled by default until owner approves SES test/template)
            if app.config.get("SEND_CONTACT_CONFIRMATION"):
                confirm_msg = Message(
                    subject=f"We received your message: {subject_text}",
                    sender=os.getenv('MIO_MAIL_DEFAULT_SENDER', 'info@mioemi.com'),
                    recipients=[form.email.data],
                    body=(
                        f"Hello {form.name.data},\n\n"
                        "Thank you for contacting Isiaka Mosudi (mioemi.com). "
                        "Your message has been received and I will reply as soon as possible.\n\n"
                        "Best regards,\nIsiaka Mosudi (Mio)\nhttps://mioemi.com"
                    ),
                )
                mail.send(confirm_msg)

            flash("Thank you! Your message has been sent successfully.", "success")
            return redirect(url_for("message_sent"))
        except Exception as e:
            print(f"Error sending email: {e}")
            flash("Sorry, there was an error sending your message. Please try again or email directly.", "error")

    return render_template("contact.html", title='Contact', form=form, RECAPTCHA_SITE_KEY=RECAPTCHA_SITE_KEY)

@app.route('/services')
def services():
    return render_template(
        'services.html',
        title='IT Stability Services',
        faqs=SERVICES_FAQ,
        extra_jsonld=[professional_service_jsonld(), faq_jsonld(SERVICES_FAQ)],
    )


@app.route("/network-infrastructure")
def network_infra():
    return render_template("projects/project_enterprise_network.html", title="Enterprise Network Infrastructure")    

@app.route("/icinga2-monitoring-system")
def infra_monitoring():
    return render_template("projects/icinga2.html", title="Icinga2 Monitoring System")

@app.route("/kvm_virtualisation")
def kvm_gluster_legacy():
    return redirect(url_for("kvm_gluster_infra"), code=301)

@app.route("/kvm-virtualisation")
def kvm_gluster_infra():
    return render_template("projects/kvm_virtualisation.html", title="KVM & GlusterFS Virtualisation")

@app.route("/point-to-point")
def point_to_point():
    return render_template("projects/point-to-point.html", title="Point to Point Wireless Link")

@app.route("/gallery")
def gallery():

    api_project_images = [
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
    ]

    training_images = [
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
    ]

    network_images = [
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
    ]

    data_centre_images = [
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
    ]

    personal_images = [
        ("vienna_winter_portrait.jpg", 1050, 1400),
        ("full_length_winter_portrait.png", 1050, 1400),
    ]

    return render_template(
        "gallery.html",
        title="Gallery",
        api_project_images=api_project_images,
        training_images=training_images,
        network_images=network_images,
        data_centre_images=data_centre_images,
        personal_images=personal_images,
    )



@app.route("/impressum")
def impressum():
    return render_template("impressum.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


def _save_uploaded_video(file_storage) -> str | None:
    if not file_storage or not file_storage.filename:
        return None
    filename = secure_filename(file_storage.filename)
    if not filename or not filename.lower().endswith(".mp4"):
        return None
    videos_dir = os.path.join(app.static_folder or "", "videos")
    os.makedirs(videos_dir, exist_ok=True)
    target_path = os.path.join(videos_dir, filename)
    file_storage.save(target_path)
    return f"videos/{filename}"


def _available_video_files() -> list[str]:
    videos_dir = os.path.join(app.static_folder or "", "videos")
    if not os.path.isdir(videos_dir):
        return []
    return sorted(
        f"videos/{name}"
        for name in os.listdir(videos_dir)
        if name.lower().endswith(".mp4")
    )


@app.route("/admin/podcast")
@login_required
@roles_required("admin")
def admin_podcast_list():
    episodes = PodcastEpisode.query.order_by(
        PodcastEpisode.display_order.asc(), PodcastEpisode.id.desc()
    ).all()
    action_form = AdminActionForm()
    rss_form = RssImportForm()
    page_seo = resolve_seo(
        None,
        override={
            "title": "Podcast Admin",
            "description": "Manage Inside Digital Systems episodes.",
            "path": "/admin/podcast",
            "robots": "noindex, nofollow",
        },
        fallback_path="/admin/podcast",
    )
    return render_template(
        "admin/podcast_list.html",
        episodes=episodes,
        action_form=action_form,
        rss_form=rss_form,
        page_seo=page_seo,
    )


def _strip_html(raw: str) -> str:
    return re.sub(r"<[^>]+>", " ", raw or "").strip()


def _parse_rss_items(xml_bytes: bytes) -> list[dict]:
    root = fromstring(xml_bytes)
    items: list[dict] = []
    for item in root.findall(".//item"):
        title = (item.findtext("title") or "").strip()
        if not title:
            continue
        desc = " ".join(_strip_html(item.findtext("description") or "").split())
        pub_raw = (item.findtext("pubDate") or "").strip()
        date_label = pub_raw
        if pub_raw:
            try:
                date_label = parsedate_to_datetime(pub_raw).strftime("%-d %B %Y")
            except (TypeError, ValueError):
                date_label = pub_raw[:32]
        enclosure = item.find("enclosure")
        media_url = (enclosure.attrib.get("url") if enclosure is not None else "") or ""
        media_url = media_url.strip() or None
        items.append(
            {
                "title": title[:200],
                "date_label": (date_label or "Unscheduled")[:80],
                "summary": (desc or title)[:2000],
                "video_file": media_url[:500] if media_url else None,
            }
        )
    return items


@app.route("/admin/podcast/import-rss", methods=["POST"])
@login_required
@roles_required("admin")
def admin_podcast_import_rss():
    form = RssImportForm()
    if not form.validate_on_submit():
        flash("Please provide a valid RSS feed URL.", "error")
        return redirect(url_for("admin_podcast_list"))

    feed_url = form.feed_url.data.strip()
    if not feed_url.startswith(("http://", "https://")):
        flash("RSS feed URL must start with http:// or https://.", "error")
        return redirect(url_for("admin_podcast_list"))

    try:
        req = urllib.request.Request(feed_url, headers={"User-Agent": "mioemi-podcast-admin/1.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            xml_bytes = resp.read(2 * 1024 * 1024)
        parsed_items = _parse_rss_items(xml_bytes)
    except Exception as exc:
        flash(f"Could not import RSS feed: {exc}", "error")
        return redirect(url_for("admin_podcast_list"))

    existing_titles = {ep.title.lower() for ep in PodcastEpisode.query.all()}
    added = 0
    for idx, item in enumerate(parsed_items, start=1):
        if item["title"].lower() in existing_titles:
            continue
        db.session.add(
            PodcastEpisode(
                title=item["title"],
                date_label=item["date_label"],
                format_label="Podcast episode (RSS)",
                summary=item["summary"],
                video_file=item["video_file"],
                display_order=100 + idx * 10,
                is_published=bool(form.publish_imported.data),
            )
        )
        existing_titles.add(item["title"].lower())
        added += 1

    db.session.commit()
    flash(f"Imported {added} new episode(s) from RSS ({len(parsed_items)} found in feed).", "success")
    return redirect(url_for("admin_podcast_list"))


@app.route("/admin/podcast/new", methods=["GET", "POST"])
@login_required
@roles_required("admin")
def admin_podcast_new():
    form = PodcastEpisodeForm()
    if form.validate_on_submit():
        uploaded_path = _save_uploaded_video(form.video_upload.data)
        video_path = uploaded_path or (form.video_file.data or "").strip() or None
        ep = PodcastEpisode(
            title=form.title.data.strip(),
            date_label=form.date_label.data.strip(),
            format_label=form.format_label.data.strip(),
            summary=form.summary.data.strip(),
            video_file=video_path,
            display_order=form.display_order.data,
            is_published=bool(form.is_published.data),
        )
        db.session.add(ep)
        db.session.commit()
        flash(f"Added episode: {ep.title}", "success")
        return redirect(url_for("admin_podcast_list"))

    page_seo = resolve_seo(
        None,
        override={
            "title": "Add Podcast Episode",
            "description": "Add a new Inside Digital Systems episode.",
            "path": "/admin/podcast/new",
            "robots": "noindex, nofollow",
        },
        fallback_path="/admin/podcast/new",
    )
    return render_template(
        "admin/podcast_form.html",
        form=form,
        episode=None,
        available_videos=_available_video_files(),
        page_seo=page_seo,
    )


@app.route("/admin/podcast/<int:episode_id>/edit", methods=["GET", "POST"])
@login_required
@roles_required("admin")
def admin_podcast_edit(episode_id: int):
    ep = db.session.get(PodcastEpisode, episode_id)
    if not ep:
        abort(404)
    form = PodcastEpisodeForm(obj=ep)
    if form.validate_on_submit():
        uploaded_path = _save_uploaded_video(form.video_upload.data)
        ep.title = form.title.data.strip()
        ep.date_label = form.date_label.data.strip()
        ep.format_label = form.format_label.data.strip()
        ep.summary = form.summary.data.strip()
        ep.video_file = uploaded_path or (form.video_file.data or "").strip() or None
        ep.display_order = form.display_order.data
        ep.is_published = bool(form.is_published.data)
        db.session.commit()
        flash(f"Updated episode: {ep.title}", "success")
        return redirect(url_for("admin_podcast_list"))

    page_seo = resolve_seo(
        None,
        override={
            "title": f"Edit: {ep.title}",
            "description": "Edit Inside Digital Systems episode.",
            "path": f"/admin/podcast/{ep.id}/edit",
            "robots": "noindex, nofollow",
        },
        fallback_path=f"/admin/podcast/{ep.id}/edit",
    )
    return render_template(
        "admin/podcast_form.html",
        form=form,
        episode=ep,
        available_videos=_available_video_files(),
        page_seo=page_seo,
    )


@app.route("/admin/podcast/<int:episode_id>/toggle", methods=["POST"])
@login_required
@roles_required("admin")
def admin_podcast_toggle(episode_id: int):
    form = AdminActionForm()
    if not form.validate_on_submit():
        abort(400)
    ep = db.session.get(PodcastEpisode, episode_id)
    if not ep:
        abort(404)
    ep.is_published = not ep.is_published
    db.session.commit()
    state = "published" if ep.is_published else "unpublished"
    flash(f"Episode '{ep.title}' is now {state}.", "info")
    return redirect(url_for("admin_podcast_list"))


@app.route("/admin/podcast/<int:episode_id>/delete", methods=["POST"])
@login_required
@roles_required("admin")
def admin_podcast_delete(episode_id: int):
    form = AdminActionForm()
    if not form.validate_on_submit():
        abort(400)
    ep = db.session.get(PodcastEpisode, episode_id)
    if not ep:
        abort(404)
    title = ep.title
    db.session.delete(ep)
    db.session.commit()
    flash(f"Deleted episode: {title}", "info")
    return redirect(url_for("admin_podcast_list"))


@app.route("/message-sent")
def message_sent():
    return render_template("message_sent.html")


@app.route('/debug-mail')
def debug_mail():
    """Shows mail configuration for debugging (development only)."""
    """if app.debug:
        return {
            'server': app.config.get('MIO_MAIL_SERVER'),
            'port': app.config.get('MIO_MAIL_PORT'),
            'use_tls': app.config.get('MIO_MAIL_USE_TLS'),
            'use_ssl': app.config.get('MIO_MAIL_USE_SSL'),
            'username': app.config.get('MIO_MAIL_USERNAME'),
            'password_set': bool(app.config.get('MIO_MAIL_PASSWORD'))
        }"""
    return "Not available", 403
# Note: Admin routes for managing projects would go here, protected by authentication.  
# These are omitted for brevity and focus on the main public routes.    
# You can implement them using Flask-Security or Flask-Login as needed.
# Example:
# from flask_security import login_required, roles_required
# @app.route('/admin')
# @login_required
# @roles_required('admin')
# def admin_dashboard():
#     return render_template('admin/dashboard.html')        
# @app.route('/admin/projects')