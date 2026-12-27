# models.py
from datetime import datetime
from flask_security import UserMixin, RoleMixin
from .extensions import db
import uuid

# Association table for roles and users
roles_users = db.Table(
    'roles_users',
    db.Column('user_id', db.Integer(), db.ForeignKey('user.id')),
    db.Column('role_id', db.Integer(), db.ForeignKey('role.id'))
)

class Role(db.Model, RoleMixin):
    id = db.Column(db.Integer(), primary_key=True)
    name = db.Column(db.String(80), unique=True)
    description = db.Column(db.String(255))

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    active = db.Column(db.Boolean(), default=True)
    confirmed_at = db.Column(db.DateTime(), default=datetime.utcnow)
    
    # Required by Flask-Security-Too >= 4.0
    fs_uniquifier = db.Column(db.String(64), unique=True, nullable=False, default=lambda: str(uuid.uuid4()))

    roles = db.relationship('Role', secondary=roles_users, backref='users', lazy='joined')

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class PodcastEpisode(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    date_label = db.Column(db.String(80), nullable=False)
    format_label = db.Column(db.String(80), nullable=False, default="Podcast episode & webcast")
    summary = db.Column(db.Text, nullable=False)
    video_file = db.Column(db.String(500), nullable=True)
    display_order = db.Column(db.Integer, nullable=False, default=10)
    is_published = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "date": self.date_label,
            "format": self.format_label,
            "summary": self.summary,
            "video_file": self.video_file,
            "display_order": self.display_order,
            "is_published": self.is_published,
        }


class BlogPost(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(180), unique=True, nullable=False)
    title = db.Column(db.String(200), nullable=False)
    summary = db.Column(db.String(400), nullable=False)
    body = db.Column(db.Text, nullable=False)
    is_published = db.Column(db.Boolean, nullable=False, default=False)
    published_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class PageViewStat(db.Model):
    """Privacy-respecting, cookieless daily aggregate counter (no IPs, no user agents)."""
    id = db.Column(db.Integer, primary_key=True)
    path = db.Column(db.String(255), nullable=False)
    view_date = db.Column(db.String(10), nullable=False)  # YYYY-MM-DD (UTC)
    hits = db.Column(db.Integer, nullable=False, default=0)
    __table_args__ = (db.UniqueConstraint("path", "view_date", name="uq_pageview_path_date"),)


class SiteSetting(db.Model):
    """Simple key-value store for admin-toggled site options."""
    key = db.Column(db.String(80), primary_key=True)
    value = db.Column(db.String(255), nullable=False)
