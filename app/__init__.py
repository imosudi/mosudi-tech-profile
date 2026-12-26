import os
from datetime import datetime, timezone
from flask import Flask, request, url_for
from flask_security import Security, SQLAlchemyUserDatastore
from flask_mail import Mail
from flask_moment import Moment
from .extensions import db
from .models import User, Role
from .config import Config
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
security = Security(app, user_datastore)


def asset_url(filename: str) -> str:
    """Return a versioned static URL (?v=<mtime>) for long-lived caching."""
    full_path = os.path.join(app.static_folder or "", filename)
    try:
        version = int(os.path.getmtime(full_path))
    except OSError:
        version = None
    return url_for("static", filename=filename, v=version) if version else url_for("static", filename=filename)


@app.context_processor
def inject_site_globals():
    return {
        "site_url": SITE_URL,
        "current_year": datetime.now(timezone.utc).year,
        "seo": resolve_seo(request.endpoint, fallback_path=request.path),
        "base_jsonld": [person_jsonld(), website_jsonld()],
        "google_site_verification": app.config.get("GOOGLE_SITE_VERIFICATION", ""),
        "asset_url": asset_url,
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

    return response


# Create database tables
with app.app_context():
    db.create_all()
    if os.getenv("SEED_DEMO_ADMIN", "False").lower() == "true":
        if not user_datastore.find_user(email="admin@example.com"):
            user_datastore.create_user(
                email="admin@example.com",
                password=os.getenv("DEMO_ADMIN_PASSWORD", "password123"),  # auto-hashed
            )
            db.session.commit()

# Import routes after app setup to avoid circular import
from . import routes, errors # noqa: E402

