import os
from datetime import datetime, timezone
import click
from flask import Flask, request, url_for
from flask_security import Security, SQLAlchemyUserDatastore, hash_password
from flask_mail import Mail
from flask_moment import Moment
from .extensions import db
from .forms import AdminLoginForm
from .models import (
    BlogPost,
    ContactEnquiry,
    GalleryPhoto,
    PageViewStat,
    PodcastEpisode,
    ProjectEntry,
    Role,
    ServiceFaq,
    ServiceOffering,
    SiteSetting,
    User,
)
from .config import Config
from .seed_data import seed_all_defaults
from .seo import resolve_seo, person_jsonld, website_jsonld, SITE_URL

# Instantiate Flask app directly
app = Flask(__name__)
app.config.from_object(Config)

# Register Jinja filter
app.jinja_env.filters['zip'] = zip

# Initialise extensions
db.init_app(app)
mail = Mail(app)
moment = Moment(app)
# Flask-Security setup
user_datastore = SQLAlchemyUserDatastore(db, User, Role)
security = Security(app, user_datastore, login_form=AdminLoginForm)


def asset_url(filename: str) -> str:
    """Return a versioned static URL (?v=<mtime>) for long-lived caching."""
    full_path = os.path.join(app.static_folder or "", filename)
    try:
        version = int(os.path.getmtime(full_path))
    except OSError:
        version = None
    return url_for("static", filename=filename, v=version) if version else url_for("static", filename=filename)


def _get_setting(key: str, default: str = "") -> str:
    try:
        row = db.session.get(SiteSetting, key)
        return row.value if row is not None else default
    except Exception:
        return default


@app.context_processor
def inject_site_globals():
    gsc = _get_setting("google_site_verification", "") or app.config.get("GOOGLE_SITE_VERIFICATION", "")
    return {
        "site_url": SITE_URL,
        "current_year": datetime.now(timezone.utc).year,
        "seo": resolve_seo(request.endpoint, fallback_path=request.path),
        "base_jsonld": [person_jsonld(), website_jsonld()],
        "google_site_verification": gsc,
        "asset_url": asset_url,
        "site_contact_email": _get_setting("contact_email", "imosudi@outlook.com"),
        "site_contact_phone": _get_setting("contact_phone", "+43 681 20662665"),
        "site_contact_reply_time": _get_setting("contact_reply_time", "Usually within 1–2 business days."),
        "show_current_proof": _get_setting("show_current_proof", "true").lower() == "true",
    }


@app.after_request
def apply_security_and_cache_headers(response):
    # Security headers (compatible with Bootstrap/jsDelivr, Google Fonts, reCAPTCHA, Mermaid)
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
    response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    response.headers.setdefault("Permissions-Policy", "geolocation=(), microphone=(), camera=()")
    response.headers.setdefault(
        "Content-Security-Policy",
        "default-src 'self'; "
        "script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://www.google.com https://www.gstatic.com; "
        "style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://fonts.googleapis.com; "
        "img-src 'self' data: https:; "
        "media-src 'self' https:; "
        "font-src 'self' https://cdn.jsdelivr.net https://fonts.gstatic.com; "
        "frame-src https://www.google.com https://recaptcha.google.com; "
        "connect-src 'self' https://www.google.com https://cdn.jsdelivr.net; "
        "base-uri 'self'; "
        "form-action 'self'; "
        "frame-ancestors 'self'",
    )

    is_https = (
        request.is_secure
        or request.headers.get("X-Forwarded-Proto", "").lower() == "https"
        or os.getenv("FORCE_HSTS", "False").lower() == "true"
    )
    if is_https:
        response.headers.setdefault("Strict-Transport-Security", "max-age=31536000; includeSubDomains")

    # Static asset caching headers
    if request.path.startswith("/static/") and response.status_code == 200:
        if request.args.get("v"):
            response.headers["Cache-Control"] = "public, max-age=31536000, immutable"
        else:
            response.headers.setdefault("Cache-Control", "public, max-age=86400")

    # Privacy-respecting cookieless daily pageview aggregate (no IPs, no user agents)
    if (
        request.method == "GET"
        and response.status_code == 200
        and response.mimetype == "text/html"
        and not request.path.startswith(("/static/", "/admin", "/login", "/register", "/reset", "/confirm", "/change", "/logout"))
        and request.headers.get("Purpose", "").lower() != "prefetch"
    ):
        try:
            today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
            stat = PageViewStat.query.filter_by(path=request.path, view_date=today).first()
            if stat:
                stat.hits += 1
            else:
                db.session.add(PageViewStat(path=request.path, view_date=today, hits=1))
            db.session.commit()
        except Exception:
            db.session.rollback()

    return response


# Create database tables
with app.app_context():
    db.create_all()
    admin_role = user_datastore.find_or_create_role(
        name="admin",
        description="Administrator with access to site management",
    )
    admin_identity = (os.getenv("MIO_ADMIN_EMAIL") or os.getenv("username") or "").strip()
    admin_password = os.getenv("MIO_ADMIN_PASSWORD") or os.getenv("password") or ""
    if admin_identity and admin_password:
        env_admin = user_datastore.find_user(email=admin_identity)
        if not env_admin:
            env_admin = user_datastore.create_user(
                email=admin_identity,
                password=hash_password(admin_password),
                confirmed_at=datetime.now(timezone.utc),
            )
        else:
            env_admin.password = hash_password(admin_password)
            env_admin.active = True
            if not env_admin.confirmed_at:
                env_admin.confirmed_at = datetime.now(timezone.utc)
        user_datastore.add_role_to_user(env_admin, admin_role)

    if os.getenv("SEED_DEMO_ADMIN", "False").lower() == "true":
        demo_user = user_datastore.find_user(email="admin@example.com")
        if not demo_user:
            demo_user = user_datastore.create_user(
                email="admin@example.com",
                password=hash_password(os.getenv("DEMO_ADMIN_PASSWORD", "password123")),
                confirmed_at=datetime.now(timezone.utc),
            )
        elif not demo_user.confirmed_at:
            demo_user.confirmed_at = datetime.now(timezone.utc)
        user_datastore.add_role_to_user(demo_user, admin_role)
    db.session.commit()
    seed_all_defaults()


@app.cli.command("create-admin")
@click.option("--email", prompt=True, help="Admin email address")
@click.option("--password", prompt=True, hide_input=True, confirmation_prompt=True, help="Admin password")
def create_admin_command(email: str, password: str) -> None:
    """Create or update an admin user for /admin/podcast."""
    admin_role = user_datastore.find_or_create_role(
        name="admin",
        description="Administrator with access to podcast management",
    )
    user = user_datastore.find_user(email=email)
    if user:
        user.password = hash_password(password)
        user.active = True
        if not user.confirmed_at:
            user.confirmed_at = datetime.now(timezone.utc)
        click.echo(f"Updated password and ensured admin role for {email}.")
    else:
        user = user_datastore.create_user(
            email=email,
            password=hash_password(password),
            confirmed_at=datetime.now(timezone.utc),
        )
        click.echo(f"Created admin user {email}.")
    user_datastore.add_role_to_user(user, admin_role)
    db.session.commit()

# Import routes after app setup to avoid circular import
from . import routes, errors # noqa: E402

