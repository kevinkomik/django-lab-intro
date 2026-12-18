"""Настройки проекта mysite (лабораторная «Знакомство с Django», вариант 8)."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# В учебном проекте ключ лежит в открытом виде — так требует лабораторная.
# В настоящем проекте его хранят в переменной окружения.
SECRET_KEY = "django-insecure-lab-intro-medicine-2026-change-me-in-production"

DEBUG = True

# Пункт 5.4 лабораторной: Replit выдаёт публичный домен вида *.replit.dev,
# поэтому без этих двух настроек сервер отвечает DisallowedHost.
ALLOWED_HOSTS = ["*"]

CSRF_TRUSTED_ORIGINS = [
    # Replit
    "https://*.replit.dev",
    "https://*.repl.co",
    # GitHub Codespaces: публичный адрес порта выглядит как <имя>-8000.app.github.dev,
    # а при пробросе порта в редактор — https://localhost:8000
    "https://*.app.github.dev",
    "https://localhost:8000",
    "http://localhost:8000",
    "https://127.0.0.1:8000",
    "http://127.0.0.1:8000",
]


INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # своё приложение (пункт 5.1 лабораторной)
    "core",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "mysite.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "mysite.wsgi.application"


# SQLite — база по умолчанию: ничего устанавливать не нужно
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


LANGUAGE_CODE = "ru-ru"
TIME_ZONE = "Asia/Novosibirsk"
USE_I18N = True
USE_TZ = True


# Пункт 7.5 лабораторной: статические файлы
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
