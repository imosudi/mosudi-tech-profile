import os, time

from os.path import join, dirname
from dotenv import load_dotenv

# Load environment variables from .env file
#load_dotenv()
dotenv_path = join(dirname(__file__), '.env')
#print(dotenv_path); time.sleep(300)
load_dotenv(dotenv_path)

#print(os.getenv("MIO_SECRET_KEY")); time.sleep(300)
class Config:
    # Core Flask configuration
    SECRET_KEY = os.getenv("MIO_SECRET_KEY", "default-secret-key")

    RECAPTCHA_SITE_KEY      = os.getenv("MIO_RECAPTCHA_SITE_KEY", '6LeFlWkrAAAA')
    RECAPTCHA_SECRET_KEY    = os.getenv("MIO_RECAPTCHA_SECRET_KEY", '6LeFlWkrAAAA')
    RECAPTCHA_PUBLIC_KEY    = os.getenv("MIO_RECAPTCHA_SITE_KEY", '6LeFlWkrAAAA')
    RECAPTCHA_PRIVATE_KEY   = os.getenv("MIO_RECAPTCHA_SECRET_KEY", '6LeFlWkrAAAA')
    
    # Database configuration
    SQLALCHEMY_DATABASE_URI     = os.getenv("MIO_DATABASE_URL", "sqlite:///mosudi_tech_profile.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Flask-Security-Too configuration
    SECURITY_PASSWORD_SALT  = os.getenv("MIO_SECURITY_PASSWORD_SALT", "default-salt")
    SECURITY_REGISTERABLE   = os.getenv("MIO_SECURITY_REGISTERABLE", "False") == "True"
    SECURITY_CONFIRMABLE    = os.getenv("MIO_SECURITY_CONFIRMABLE", "True") == "True"
    SECURITY_RECOVERABLE    = os.getenv("MIO_SECURITY_RECOVERABLE", "True") == "True"
    SECURITY_CHANGEABLE     = os.getenv("MIO_SECURITY_CHANGEABLE", "True") == "True"
    SECURITY_SEND_REGISTER_EMAIL = os.getenv("SECURITY_SEND_REGISTER_EMAIL", "False") == "True"
    SECURITY_EMAIL_SENDER   = os.getenv("MIO_MAIL_DEFAULT_SENDER", "info@mioemi.com")
    SECURITY_POST_LOGIN_VIEW = "/admin/podcast"
    SECURITY_POST_LOGOUT_VIEW = "/"
    SECURITY_POST_REGISTER_VIEW = "/login"
    SECURITY_POST_CONFIRM_VIEW = "/login"
    SECURITY_POST_RESET_VIEW = "/login"
    SECURITY_POST_CHANGE_VIEW = "/admin/podcast"
    SECURITY_USER_IDENTITY_ATTRIBUTES = [
        {"email": {"mapper": lambda v: v.strip().lower(), "case_insensitive": True}}
    ]

    # Limit uploads to 200 MB for MP4 episode uploads
    MAX_CONTENT_LENGTH = int(os.getenv("MAX_CONTENT_LENGTH", 200 * 1024 * 1024))

    # Optional: Email configuration
    #MIO_MAIL_SERVER = os.getenv("MIO_MAIL_SERVER", "localhost")
    #MIO_MAIL_USE_SSL = os.getenv("MIO_MAIL_USE_SSL", "False") == "True"
    #MIO_MAIL_PORT = int(os.getenv("MIO_MAIL_PORT", 25))
    #MIO_MAIL_USE_TLS = os.getenv("MIO_MAIL_USE_TLS", "False") == "True"
    #MIO_MAIL_USERNAME = os.getenv("MIO_MAIL_USERNAME")
    #MIO_MAIL_PASSWORD = os.getenv("MIO_MAIL_PASSWORD")

    # AWS SES Configuration
    MAIL_SERVER = os.getenv('MIO_MAIL_SERVER', 'email-smtp.us-east-1.amazonaws.com')
    MAIL_PORT = int(os.getenv('MIO_MAIL_PORT', 587))
    MAIL_USE_TLS = os.getenv('MIO_MAIL_USE_TLS', 'True').lower() == 'true'
    MAIL_USE_SSL = os.getenv('MIO_MAIL_USE_SSL', 'False').lower() == 'true'
    MAIL_USERNAME = os.getenv('MIO_MAIL_USERNAME')  # Load from env
    MAIL_PASSWORD = os.getenv('MIO_MAIL_PASSWORD')  # Load from env
    MAIL_DEFAULT_SENDER = os.getenv('MIO_MAIL_DEFAULT_SENDER', 'info@mioemi.com')

    # Optional Google Search Console verification token (leave unset until owner adds it)
    GOOGLE_SITE_VERIFICATION = os.getenv("GOOGLE_SITE_VERIFICATION", "")

    # Optional sender auto-confirmation email (disabled until owner approves SES template/test)
    SEND_CONTACT_CONFIRMATION = os.getenv("SEND_CONTACT_CONFIRMATION", "False").lower() == "true"

    # Security / static asset caching defaults
    SEND_FILE_MAX_AGE_DEFAULT = int(os.getenv("SEND_FILE_MAX_AGE_DEFAULT", 60 * 60 * 24 * 30))


RECAPTCHA_SITE_KEY      = os.getenv("MIO_RECAPTCHA_SITE_KEY", '6LeFlWkrAAAA')