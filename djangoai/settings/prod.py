from .base import *
from decouple import config

DEBUG = False
ADMIN = [
    ('Asfand', 'asfand.asfand@gmail.com'),
]

# ALLOWED_HOSTS = ['*']
ALLOWED_HOSTS = ['asfanddev.com', 'www.asfanddev.com']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': config('POSTGRES_DB', default='postgres'),
        'USER': config('POSTGRES_USER', default='postgres'),
        'PASSWORD': config('POSTGRES_PASSWORD', default='postgres'),
        'HOST': 'db',
        'PORT': 5432,
    }
}

# openssl req -x509 -newkey rsa:2048 -sha256 -days 3650 -nodes \-keyout ssl/educa.key -out ssl/djangoai.crt \-subj '/CN=*.asfandev.com' \-addext 'subjectAltName=DNS:*.asfanddev.com'
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.postgresql',
#         'NAME': config('POSTGRES_DB', default='postgres'),
#         'USER': config('POSTGRES_USER', default='postgres'),
#         'PASSWORD': config('POSTGRES_PASSWORD', default='postgres'),
#
#         'HOST': 'db',
#         'PORT': 5432,
#     }
# }

CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True
SECURE_SSL_REDIRECT = True
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / "static"

# MEDIA_URL = '/media/'
# MEDIA_ROOT = BASE_DIR / "media"
