from unittest import TestCase
from unittest.mock import patch

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient, APIRequestFactory

from survey_monkey.views import SurveyMonkeyDetailsAPIView


@patch("survey_monkey.views.survey_monkey_views.logger")
@patch("survey_monkey.views.survey_monkey_views.SurveyMonkeyService")
class SurveyMonkeyListAPIViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.url = reverse("surveymonkey:survey-list")

    def test_list_ok_default_params(self, mock_sm_service_class, logger_mock):
        mock_service_instance = mock_sm_service_class.return_value
        mock_service_instance.get_surveys.return_value = {
            "page": 1,
            "per_page": 50,
            "total": 1,
            "data": [
                {
                    "id": "123",
                    "title": "Demo survey",
                    "language": "en",
                    "question_count": 10,
                    "response_count": 5,
                    "preview_url": "https://example.com",
                }
            ],
            "links": {},
        }
        resp = self.client.get(self.url)
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        # the view unwraps SurveyMonkey's envelope and returns only the "data" list
        payload = resp.json()
        self.assertEqual(len(payload), 1)
        self.assertEqual(payload[0]["id"], "123")
        mock_service_instance.get_surveys.assert_called_once_with(per_page=50, page=1)

    def test_list_custom_params_passed_through(self, mock_sm_service_class, logger_mock):
        mock_service_instance = mock_sm_service_class.return_value
        mock_service_instance.get_surveys.return_value = {"data": []}
        resp = self.client.get(self.url, {"page": 2, "per_page": 99})
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        mock_service_instance.get_surveys.assert_called_once_with(per_page=99, page=2)

    def test_list_invalid_pagination_returns_400(self, mock_sm_service_class, logger_mock):
        mock_service_instance = mock_sm_service_class.return_value
        resp = self.client.get(self.url, {"page": "nope"})
        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        mock_service_instance.get_surveys.assert_not_called()

    def test_list_service_error_bubbles_as_400(self, mock_sm_service_class, logger_mock):
        mock_service_instance = mock_sm_service_class.return_value
        mock_service_instance.get_surveys.side_effect = RuntimeError("boom")
        resp = self.client.get(self.url)
        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resp.json()["error"], "boom")


@patch("survey_monkey.views.survey_monkey_views.logger")
@patch("survey_monkey.views.survey_monkey_views.SurveyMonkeyService")
class SurveyMonkeyDetailsAPIViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.survey_id = "123"
        self.detail_url = reverse("surveymonkey:survey-detail", args=[self.survey_id])

    def test_detail_ok(self, mock_sm_service_class, logger_mock):
        mock_service_instance = mock_sm_service_class.return_value
        mock_service_instance.get_survey_details.return_value = {
            "id": self.survey_id,
            "title": "Demo",
            "date_created": "2024-01-01T00:00:00+00:00",
            "date_modified": "2024-06-01T00:00:00+00:00",
        }
        resp = self.client.get(self.detail_url)
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertEqual(resp.json()["id"], self.survey_id)
        mock_service_instance.get_survey_details.assert_called_once_with(self.survey_id)

    def test_detail_service_error_returns_400(self, mock_sm_service_class, logger_mock):
        mock_service_instance = mock_sm_service_class.return_value
        mock_service_instance.get_survey_details.side_effect = RuntimeError("fail")
        resp = self.client.get(self.detail_url)
        self.assertEqual(resp.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resp.json()["error"], "fail")


class SurveyMonkeyDetailsAPIViewDirectCallTest(TestCase):
    """The URL converter never yields an empty id, so the guard is only reachable by calling the view directly."""

    def test_empty_survey_id_returns_400(self):
        request = APIRequestFactory().get("/surveys//")

        with patch("survey_monkey.views.survey_monkey_views.SurveyMonkeyService") as service_class:
            response = SurveyMonkeyDetailsAPIView.as_view()(request, survey_id="")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data["error"], "Survey ID is required")
        service_class.return_value.get_survey_details.assert_not_called()
