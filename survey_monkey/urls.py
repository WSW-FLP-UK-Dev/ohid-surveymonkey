from django.urls import path

from survey_monkey.views import SurveyMonkeyDetailsAPIView, SurveyMonkeyListAPIView

app_name = "surveymonkey"

urlpatterns = [
    # Survey list endpoint
    path("surveys/", SurveyMonkeyListAPIView.as_view(), name="survey-list"),
    # Survey detail endpoint
    path("surveys/<str:survey_id>/", SurveyMonkeyDetailsAPIView.as_view(), name="survey-detail"),
]
