from unittest import TestCase
from unittest.mock import MagicMock, patch

import requests
from django.conf import settings

from survey_monkey.services.survey_monkey_service import SurveyMonkeyService


class SurveyMonkeyServiceTest(TestCase):
    def setUp(self):
        SurveyMonkeyService._instances.clear()
        settings.SURVEYMONKEY_ACCESS_TOKEN = "test-token"
        settings.SURVEYMONKEY_API_BASE_URL = "https://api.test.surveymonkey.com/v3"
        self.service = SurveyMonkeyService()

    @patch("survey_monkey.services.survey_monkey_service.requests.request")
    def test_make_authenticated_request_success(self, mock_request):
        fake_resp = MagicMock()
        fake_resp.raise_for_status.return_value = None
        fake_resp.json.return_value = {"foo": "bar"}
        mock_request.return_value = fake_resp

        result = self.service._make_authenticated_request(endpoint="surveys", method="GET", params={"page": 1})

        mock_request.assert_called_once_with(
            method="GET",
            url="https://api.test.surveymonkey.com/v3/surveys",
            headers={
                "Authorization": "Bearer test-token",
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            json=None,
            params={"page": 1},
            timeout=30,
        )
        self.assertEqual(result, {"foo": "bar"})

    @patch("survey_monkey.services.survey_monkey_service.requests.request")
    @patch("survey_monkey.services.survey_monkey_service.logger")
    def test_make_authenticated_request_http_error(self, mock_logger, mock_request):
        fake_resp = MagicMock()
        fake_resp.raise_for_status.side_effect = requests.exceptions.HTTPError("404")
        fake_resp.content = b"not found"
        mock_request.return_value = fake_resp

        with self.assertRaises(requests.exceptions.HTTPError):
            self.service._make_authenticated_request("surveys/123/details")

        mock_logger.error.assert_any_call("HTTP Error: %s", fake_resp.raise_for_status.side_effect)
        mock_logger.error.assert_any_call("Response content: %s", fake_resp.content)

    @patch("survey_monkey.services.survey_monkey_service.requests.request")
    @patch("survey_monkey.services.survey_monkey_service.logger")
    def test_make_authenticated_request_request_exception(self, mock_logger, mock_request):
        mock_request.side_effect = requests.exceptions.RequestException("timeout")
        with self.assertRaises(requests.exceptions.RequestException):
            self.service._make_authenticated_request("users/me")

        mock_logger.error.assert_called_once_with("Request Error: %s", mock_request.side_effect)

    @patch.object(SurveyMonkeyService, "_make_authenticated_request")
    def test_get_surveys_calls_make_request(self, mock_make):
        mock_make.return_value = {"data": []}
        result = self.service.get_surveys(per_page=25, page=3)
        mock_make.assert_called_once_with("surveys", params={"per_page": 25, "page": 3})
        self.assertEqual(result, {"data": []})

    @patch.object(SurveyMonkeyService, "_make_authenticated_request")
    def test_get_survey_details_calls_make_request(self, mock_make):
        mock_make.return_value = {"id": "123"}
        result = self.service.get_survey_details("123")
        mock_make.assert_called_once_with("surveys/123/details")
        self.assertEqual(result, {"id": "123"})

    @patch.object(SurveyMonkeyService, "_make_authenticated_request")
    def test_get_survey_responses_calls_make_request(self, mock_make):
        mock_make.return_value = {"data": []}
        result = self.service.get_survey_responses("123", per_page=10, page=2)
        mock_make.assert_called_once_with("surveys/123/responses/bulk", params={"per_page": 10, "page": 2})
        self.assertEqual(result, {"data": []})

    @patch.object(SurveyMonkeyService, "_make_authenticated_request")
    def test_get_user_info_calls_make_request(self, mock_make):
        mock_make.return_value = {"user": "info"}
        result = self.service.get_user_info()
        mock_make.assert_called_once_with("users/me")
        self.assertEqual(result, {"user": "info"})
