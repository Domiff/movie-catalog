"""
CORS settings (django-cors-headers).
https://github.com/adamchainz/django-cors-headers
"""

CORS_ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]
CORS_ALLOW_ALL_ORIGINS = True
