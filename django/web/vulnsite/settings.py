import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# 개발/실습 환경이므로 기본값을 두지만 실제 서비스라면 반드시 환경변수로만 관리
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "unsafe-default")

# 취약 실습 페이지라 DEBUG를 켜둔 상태(프로덕션에서는 False 필요)
DEBUG = True

# CTF 편의를 위해 모든 호스트 허용(실전에서는 제한 필수)
ALLOWED_HOSTS = ["*"]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "app",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
]

ROOT_URLCONF = "vulnsite.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [os.path.join(BASE_DIR, "templates")],
        "APP_DIRS": True,
        "OPTIONS": {"context_processors": [
            "django.template.context_processors.debug",
            "django.template.context_processors.request",
            "django.contrib.auth.context_processors.auth",
            "django.contrib.messages.context_processors.messages",
        ]},
    }
]

WSGI_APPLICATION = "vulnsite.wsgi.application"

DATABASES = {
    "default": {
        # MySQL을 사용하며 docker-compose의 db 서비스와 연동
        "ENGINE": "django.db.backends.mysql",
        "NAME": os.environ.get("DATABASE_NAME", "vuln"),
        "USER": os.environ.get("DATABASE_USER", "root"),
        "PASSWORD": os.environ.get("DATABASE_PASS", "rootpw"),
        "HOST": os.environ.get("DATABASE_HOST", "db"),
        "PORT": "3306",
    }
}

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True
STATIC_URL = "/static/"
DEFAULT_AUTO_FIELD = "django.db.models.AutoField"
