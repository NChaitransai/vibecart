# config.py
# ------------------------------------
# This file holds all configurations
# like Secret Key, Database connection
# details, Email settings, Razorpay keys etc.
# ------------------------------------

import os

# Try to load env variables from a local .env file if it exists
env_path = os.path.join(os.path.dirname(__file__), '.env')
if os.path.exists(env_path):
    with open(env_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                key, val = line.split('=', 1)
                # Strip quotes from values if present
                val_clean = val.strip().strip('"').strip("'")
                os.environ[key.strip()] = val_clean

# Retrieve values from environment variables with placeholder fallbacks
SECRET_KEY = os.environ.get("SECRET_KEY", "your_secret_key_placeholder")

# MySQL Database Configuration
DB_HOST = os.environ.get("DB_HOST", "localhost")
DB_USER = os.environ.get("DB_USER", "root")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "")  # default to empty password
DB_NAME = os.environ.get("DB_NAME", "smartcarts_db")

# Email SMTP Settings
MAIL_SERVER = os.environ.get("MAIL_SERVER", "smtp.gmail.com")
MAIL_PORT = int(os.environ.get("MAIL_PORT", "587"))
MAIL_USE_TLS = os.environ.get("MAIL_USE_TLS", "True").lower() in ("true", "1", "yes")
MAIL_USERNAME = os.environ.get("MAIL_USERNAME", "your_email_placeholder@gmail.com")
MAIL_PASSWORD = os.environ.get("MAIL_PASSWORD", "your_email_app_password_placeholder")

# Razorpay API keys
RAZORPAY_KEY_ID = os.environ.get("RAZORPAY_KEY_ID", "your_razorpay_key_id_placeholder")
RAZORPAY_KEY_SECRET = os.environ.get("RAZORPAY_KEY_SECRET", "your_razorpay_key_secret_placeholder")
