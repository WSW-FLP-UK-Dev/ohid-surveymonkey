import logging

import requests
from django.apps import apps
from django.conf import settings

logger = logging.getLogger(__name__)


class Singleton(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


def get_setting(name):
    """Read a SurveyMonkey setting at call time.

    When django-constance is installed and declares `name`, the live value edited in the admin wins.
    Otherwise fall back to the plain Django setting, so projects without constance keep working.
    """
    if apps.is_installed("constance"):
        # constance is an optional dependency: only the host project may have it installed
        # pylint: disable=import-error
        from constance import (  # pyright: ignore[reportMissingImports]
            config,
            settings as constance_settings,
        )

        try:
            return getattr(config, name)
        except AttributeError:
            # Only "not declared in CONSTANCE_CONFIG" means fall back; any other AttributeError is a real bug.
            if name in constance_settings.CONFIG:
                raise
    return getattr(settings, name)


class SurveyMonkeyService(metaclass=Singleton):
    # The instance is a process-wide singleton, so credentials are resolved on every access
    # instead of being cached in __init__. That keeps rotated tokens effective without a restart.
    @property
    def access_token(self):
        return get_setting("SURVEYMONKEY_ACCESS_TOKEN")

    @property
    def base_url(self):
        return get_setting("SURVEYMONKEY_API_BASE_URL")

    @property
    def headers(self):
        return {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

    def _make_authenticated_request(self, endpoint, method="GET", data=None, params=None):
        url = f"{self.base_url}/{endpoint}"
        response = None

        try:
            response = requests.request(
                method=method, url=url, headers=self.headers, json=data, params=params, timeout=30
            )

            response.raise_for_status()

            return response.json()

        except requests.exceptions.HTTPError as e:
            logger.error("HTTP Error: %s", e)
            logger.error("Response content: %s", response.content if response is not None else None)
            raise e
        except requests.exceptions.RequestException as e:
            logger.error("Request Error: %s", e)
            raise e

    def get_surveys(self, per_page=50, page=1):
        params = {"per_page": per_page, "page": page}
        return self._make_authenticated_request("surveys", params=params)

    def get_survey_details(self, survey_id):
        endpoint = f"surveys/{survey_id}/details"
        return self._make_authenticated_request(endpoint)

    def get_survey_responses(self, survey_id, per_page=100, page=1):
        endpoint = f"surveys/{survey_id}/responses/bulk"
        params = {"per_page": per_page, "page": page}
        return self._make_authenticated_request(endpoint, params=params)

    def get_user_info(self):
        return self._make_authenticated_request("users/me")
