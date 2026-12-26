from flask_security.forms import LoginForm
from flask_wtf import FlaskForm, RecaptchaField
from flask_wtf.file import FileAllowed, FileField
from wtforms import BooleanField, IntegerField, SelectField, StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, Length, NumberRange, Optional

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
        "Existing Video Path (relative to static/, e.g. videos/episode.mp4)",
        validators=[Optional(), Length(max=255)],
    )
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