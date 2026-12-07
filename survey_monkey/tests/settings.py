"""Minimal Django settings used only by the test suite (see DJANGO_SETTINGS_MODULE in pytest.ini)."""

SECRET_KEY = "test-only-not-a-real-secret"
DEBUG = False
USE_TZ = True

ROOT_URLCONF = "survey_monkey.tests.urls"

INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django.contrib.auth",
    "rest_framework",
    "survey_monkey",
]

DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

SURVEYMONKEY_ACCESS_TOKEN = "test-token"
SURVEYMONKEY_API_BASE_URL = "https://api.test.surveymonkey.com/v3"
