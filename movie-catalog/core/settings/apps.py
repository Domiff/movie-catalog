"""
Application definition.
https://docs.djangoproject.com/en/6.0/ref/settings/#installed-apps
"""

INSTALLED_APPS = [
    "daphne",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "dmr",
    "corsheaders",
    "movie.apps.MovieConfig",
]
