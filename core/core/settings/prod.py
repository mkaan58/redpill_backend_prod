# core/settings/prod.py
from .base import *
import os

DEBUG = False

#sadece backend URL
ALLOWED_HOSTS = [
    '127.0.0.1',
    'localhost',
]

#sadece frontend URL
CORS_ALLOWED_ORIGINS = os.environ.get('CORS_ALLOWED_ORIGINS', 'http://localhost:5173').split(',')

CORS_ALLOW_CREDENTIALS = True
CORS_ALLOW_ALL_ORIGINS = False  # Production'da False olmalı

# tüm urller
CSRF_TRUSTED_ORIGINS = [
    'http://localhost:5173',
    'http://localhost:8000',
    

]
# Frontend URL
FRONTEND_URL = os.environ.get('FRONTEND_URL', 'https://rushy.app')


#AWS PostgreSQL
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',

        'NAME': 'demo_1',
        
        'USER': 'mkaan',
        
        'PASSWORD': 'Mm51129035.',
        
        'HOST': 'database-1.cpgyuso0ut2p.eu-north-1.rds.amazonaws.com',
        'HOST': 'database-1.cypisumgsvuk.us-east-1.rds.amazonaws.com',
        
        'PORT': '5432',

    }
}




# HTTPS settings
SECURE_SSL_REDIRECT = False
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')  # Render proxy desteği
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

ACCOUNT_SESSION_REMEMBER = True
ACCOUNT_SESSION_COOKIE_AGE = 1209600  # 2 hafta (saniye cinsinden)


GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')


# Lemon Squeezy ayarları
LEMON_SQUEEZY_API_KEY = os.environ.get('LEMON_SQUEEZY_API_KEY')
LEMON_SQUEEZY_STORE_ID = os.environ.get('LEMON_SQUEEZY_STORE_ID')
LEMON_SQUEEZY_WEBHOOK_SECRET = os.environ.get('LEMON_SQUEEZY_WEBHOOK_SECRET')
LEMON_SQUEEZY_CHECKOUT_URL_BASIC = os.environ.get('LEMON_SQUEEZY_CHECKOUT_URL_BASIC')
LEMON_SQUEEZY_CHECKOUT_URL_PREMIUM = os.environ.get('LEMON_SQUEEZY_CHECKOUT_URL_PREMIUM')
# Product ID'leri - Bu değerleri Lemon Squeezy dashboard'unuzdan alıp .env dosyasına ekleyin
LEMON_SQUEEZY_BASIC_PRODUCT_ID = os.environ.get('LEMON_SQUEEZY_BASIC_PRODUCT_ID')
LEMON_SQUEEZY_PREMIUM_PRODUCT_ID = os.environ.get('LEMON_SQUEEZY_PREMIUM_PRODUCT_ID')
LEMON_SQUEEZY_BASIC_VARIANT_ID = os.environ.get('LEMON_SQUEEZY_BASIC_VARIANT_ID')
LEMON_SQUEEZY_PREMIUM_VARIANT_ID = os.environ.get('LEMON_SQUEEZY_PREMIUM_VARIANT_ID')  



# Celery ayarları
# CELERY_BROKER_URL = os.environ.get('REDIS_URL')
# CELERY_RESULT_BACKEND = os.environ.get('REDIS_URL')
# CELERY_ACCEPT_CONTENT = ['json']
# CELERY_TASK_SERIALIZER = 'json'
# CELERY_RESULT_SERIALIZER = 'json'


# CACHES = {
#     'default': {
#         'BACKEND': 'django.core.cache.backends.redis.RedisCache',
#         'LOCATION': os.environ.get('REDIS_URL', 'redis://127.0.0.1:6379'),
#     }
# }

