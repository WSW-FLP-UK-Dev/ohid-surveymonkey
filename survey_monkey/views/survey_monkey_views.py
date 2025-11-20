# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import logging

from survey_monkey.services.survey_monkey_service import SurveyMonkeyService

logger = logging.getLogger(__name__)


class SurveyMonkeyListAPIView(APIView):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.sm_service = SurveyMonkeyService()

    def get(self, request):
        try:
            page = int(request.query_params.get("page", 1))
            per_page = min(int(request.query_params.get("per_page", 50)), 1000)
            data = self.sm_service.get_surveys(per_page=per_page, page=page)

            if "data" in data:
                response_data = data["data"]
            else:
                response_data = data

            return Response(response_data, status=status.HTTP_200_OK)

        except ValueError:
            return Response({"error": "Invalid pagination parameters"}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            logger.error("SurveyMonkey API error in surveys list: %s", e)
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


class SurveyMonkeyDetailsAPIView(APIView):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.sm_service = SurveyMonkeyService()

    def get(self, request, survey_id):
        if not survey_id:
            return Response({"error": "Survey ID is required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            data = self.sm_service.get_survey_details(survey_id)
            return Response(data, status=status.HTTP_200_OK)

        except Exception as e:
            logger.error("SurveyMonkey API error in survey detail: %s", e)
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
