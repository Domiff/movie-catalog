"""
Database settings.
https://docs.djangoproject.com/en/6.0/ref/settings/#databases
"""

from .base import BASE_DIR

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}
