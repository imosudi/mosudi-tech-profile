import os
from datetime import datetime, timezone
from flask import Flask, request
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


@app.context_processor
def inject_site_globals():
    return {
        "site_url": SITE_URL,
        "current_year": datetime.now(timezone.utc).year,
        "seo": resolve_seo(request.endpoint, fallback_path=request.path),
        "base_jsonld": [person_jsonld(), website_jsonld()],
        "google_site_verification": app.config.get("GOOGLE_SITE_VERIFICATION", ""),
    }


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

