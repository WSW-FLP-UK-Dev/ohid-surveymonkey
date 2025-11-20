import logging
import requests
from django.conf import settings

logger = logging.getLogger(__name__)


class Singleton(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super(Singleton, cls).__call__(*args, **kwargs)
        return cls._instances[cls]


class SurveyMonkeyService(metaclass=Singleton):
    def __init__(self):
        self.access_token = settings.SURVEYMONKEY_ACCESS_TOKEN
        self.base_url = settings.SURVEYMONKEY_API_BASE_URL
        self.headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

    def _make_authenticated_request(self, endpoint, method="GET", data=None, params=None):
        url = f"{self.base_url}/{endpoint}"

        try:
            response = requests.request(
                method=method, url=url, headers=self.headers, json=data, params=params, timeout=30
            )

            response.raise_for_status()

            return response.json()

        except requests.exceptions.HTTPError as e:
            logger.error("HTTP Error: %s", e)
            logger.error("Response content: %s", response.content)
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
