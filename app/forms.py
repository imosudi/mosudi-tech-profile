from flask_security.forms import LoginForm
from flask_wtf import FlaskForm, RecaptchaField
from flask_wtf.file import FileAllowed, FileField
from wtforms import BooleanField, IntegerField, SelectField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, Length, NumberRange, Optional, ValidationError

# Contact form with optional subject dropdown and reCAPTCHA
class ContactForm__(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(min=2, max=50)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    
    # Optional dropdown subject options
    subject_choice = SelectField(
        "Subject Category (Optional)",
        choices=[
            ("", "Select a category..."),
            ("project", "Project Collaboration"),
            ("research", "Research Partnership"),
            ("career", "Career / Mentorship"),
            ("consult", "Consultation / Advisory"),
            ("other", "Other"),
        ],
        validators=[Optional()]
    )

    subject = StringField("Subject or Topic", validators=[Optional(), Length(max=100)])
    message = TextAreaField("Message", validators=[DataRequired(), Length(min=10)])
    submit = SubmitField("Send Message")


# Contact form with optional subject dropdown and reCAPTCHA
class ContactForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(min=2, max=50)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=120)])
    
    subject_choice = SelectField(
        "Subject Category (Optional)",
        choices=[
            ("", "Select a category..."),
            ("project", "Project Collaboration"),
            ("research", "Research Partnership"),
            ("career", "Career / Mentorship"),
            ("consult", "Consultation / Advisory"),
            ("other", "Other"),
        ],
        validators=[Optional()]
    )

    subject = StringField("Subject or Topic", validators=[Optional(), Length(max=100)])
    message = TextAreaField("Message", validators=[DataRequired(), Length(min=10)])

    # Lightweight honeypot field to catch automated spam bots (hidden from humans via CSS/aria-hidden)
    website = StringField("Website", validators=[Optional(), Length(max=100)])

    # ✅ Add Google reCAPTCHA v2
    recaptcha = RecaptchaField()

    submit = SubmitField("Send Message")


class PodcastEpisodeForm(FlaskForm):
    title = StringField("Episode Title", validators=[DataRequired(), Length(min=3, max=200)])
    date_label = StringField("Release Date", validators=[DataRequired(), Length(min=3, max=80)])
    format_label = StringField(
        "Format",
        validators=[DataRequired(), Length(min=3, max=80)],
        default="Podcast episode & webcast",
    )
    summary = TextAreaField("Summary", validators=[DataRequired(), Length(min=10, max=2000)])
    video_file = StringField(
        "Video URL or Static Path (https://...mp4 or videos/episode.mp4)",
        validators=[Optional(), Length(max=500)],
    )

    def validate_video_file(self, field) -> None:
        val = (field.data or "").strip()
        if not val:
            return
        lower = val.lower()
        if lower.startswith(("javascript:", "data:", "vbscript:")):
            raise ValidationError("Invalid video URL scheme.")
    video_upload = FileField(
        "Or Upload MP4 Video",
        validators=[Optional(), FileAllowed(["mp4"], "Only .mp4 video files are allowed.")],
    )
    display_order = IntegerField(
        "Display Order (lower appears first)",
        validators=[DataRequired(), NumberRange(min=1, max=9999)],
        default=10,
    )
    is_published = BooleanField("Published on site", default=True)
    submit = SubmitField("Save Episode")


class AdminActionForm(FlaskForm):
    """CSRF-protected empty form for admin toggle/delete POST actions."""
    pass


class AdminLoginForm(LoginForm):
    """Allow logging in with either a username (e.g. from .env) or an email address."""
    email = StringField("Username or Email", validators=[DataRequired(), Length(max=255)])


class RssImportForm(FlaskForm):
    """Import podcast episodes and enclosure URLs from an RSS feed."""
    feed_url = StringField(
        "Podcast RSS Feed URL",
        validators=[DataRequired(), Length(min=10, max=500)],
        default="https://muse.ai/podcasts/feed/580222428518505/7350bfb0-30f1-4af4-a027-76d370bf4790",
    )
    publish_imported = BooleanField("Publish imported episodes immediately", default=False)
    submit = SubmitField("Import from RSS")


class BlogPostForm(FlaskForm):
    title = StringField("Post Title", validators=[DataRequired(), Length(min=3, max=200)])
    slug = StringField(
        "URL Slug (optional, auto-generated if blank)",
        validators=[Optional(), Length(max=180)],
    )
    summary = TextAreaField("Summary (1–2 sentences)", validators=[DataRequired(), Length(min=10, max=400)])
    body = TextAreaField("Article Body (plain text / paragraphs)", validators=[DataRequired(), Length(min=20)])
    is_published = BooleanField("Publish on /blog", default=False)
    submit = SubmitField("Save Post")


class ProjectEntryForm(FlaskForm):
    title = StringField("Project Title", validators=[DataRequired(), Length(min=3, max=200)])
    slug = StringField("URL Slug (optional)", validators=[Optional(), Length(max=180)])
    category = StringField("Category", validators=[DataRequired(), Length(min=2, max=80)])
    date_label = StringField("Date / Period", validators=[DataRequired(), Length(min=2, max=80)])
    status = StringField("Status", validators=[DataRequired(), Length(min=2, max=80)])
    role = StringField("Role", validators=[DataRequired(), Length(min=2, max=120)])
    summary = TextAreaField("Summary", validators=[DataRequired(), Length(min=10, max=1500)])
    problem = TextAreaField("Problem Statement", validators=[DataRequired(), Length(min=10, max=1500)])
    outcome = TextAreaField("Outcome & Metrics", validators=[DataRequired(), Length(min=10, max=1500)])
    stack_csv = StringField("Tech Stack (comma-separated)", validators=[Optional(), Length(max=500)])
    features_lines = TextAreaField("Key Highlights (one per line)", validators=[Optional(), Length(max=2000)])
    repo_url = StringField("Repository URL", validators=[Optional(), Length(max=500)])
    demo_url = StringField("Demo / Feed URL", validators=[Optional(), Length(max=500)])
    demo_label = StringField("Demo Button Label", validators=[Optional(), Length(max=120)])
    display_order = IntegerField("Display Order", validators=[DataRequired(), NumberRange(min=1, max=9999)], default=10)
    is_published = BooleanField("Published on /projects", default=True)
    submit = SubmitField("Save Project")


class GalleryPhotoForm(FlaskForm):
    section_key = SelectField(
        "Gallery Section",
        choices=[
            ("data_centre_operations", "Data Centre Operations"),
            ("api_project", "API Project Stakeholders Explainer"),
            ("training_session", "Technical Training Workshops"),
            ("network_project", "Network Implementation"),
            ("ieee_smc2025", "IEEE SMC 2025"),
            ("personal", "Personal"),
        ],
        validators=[DataRequired()],
    )
    alt_text = StringField("Alt Text / Caption", validators=[DataRequired(), Length(min=3, max=255)])
    photo_upload = FileField(
        "Upload Photo (JPG, PNG, or WebP)",
        validators=[Optional(), FileAllowed(["jpg", "jpeg", "png", "webp"], "Only JPG, PNG, or WebP images are allowed.")],
    )
    display_order = IntegerField("Display Order", validators=[DataRequired(), NumberRange(min=1, max=9999)], default=10)
    is_published = BooleanField("Published on /gallery", default=True)
    submit = SubmitField("Save Photo")


class ServiceOfferingForm(FlaskForm):
    group_key = SelectField(
        "Section",
        choices=[
            ("fast_fix", "Immediate Problem Fixes"),
            ("package", "Office Stability Packages"),
            ("care_plan", "Ongoing Care Plans"),
            ("audit", "Advanced Linux & Infrastructure Audit"),
        ],
        validators=[DataRequired()],
    )
    title = StringField("Service Title", validators=[DataRequired(), Length(min=3, max=160)])
    description = TextAreaField("Description", validators=[DataRequired(), Length(min=10, max=1000)])
    price_label = StringField("Price Label (e.g. €140 fixed)", validators=[DataRequired(), Length(min=2, max=80)])
    icon_class = StringField("Bootstrap Icon Class (e.g. bi-wifi)", validators=[DataRequired(), Length(min=3, max=60)], default="bi-shield-check")
    badge_text = StringField("Optional Badge (e.g. Most Selected)", validators=[Optional(), Length(max=40)])
    display_order = IntegerField("Display Order", validators=[DataRequired(), NumberRange(min=1, max=9999)], default=10)
    is_published = BooleanField("Published on /services", default=True)
    submit = SubmitField("Save Service")


class ServiceFaqForm(FlaskForm):
    question = StringField("Question", validators=[DataRequired(), Length(min=5, max=255)])
    answer = TextAreaField("Answer", validators=[DataRequired(), Length(min=10, max=2000)])
    display_order = IntegerField("Display Order", validators=[DataRequired(), NumberRange(min=1, max=9999)], default=10)
    is_published = BooleanField("Published on /services", default=True)
    submit = SubmitField("Save FAQ")


class PortfolioPdfForm(FlaskForm):
    pdf_file = FileField(
        "Upload New Portfolio / CV PDF",
        validators=[DataRequired(), FileAllowed(["pdf"], "Only .pdf files are allowed.")],
    )
    submit = SubmitField("Upload Portfolio PDF")


class SiteSettingsForm(FlaskForm):
    contact_email = StringField("Public Contact Email", validators=[DataRequired(), Email(), Length(max=160)])
    contact_phone = StringField("Public Phone / WhatsApp", validators=[DataRequired(), Length(min=5, max=60)])
    contact_reply_time = StringField("Expected Reply Time", validators=[DataRequired(), Length(min=3, max=160)])
    google_site_verification = StringField("Google Search Console Verification Token", validators=[Optional(), Length(max=200)])
    show_services_german_summary = BooleanField("Show German Summary on /services", default=True)
    show_current_proof = BooleanField("Show Current Work & Proof on Homepage", default=True)
    submit = SubmitField("Save Settings")