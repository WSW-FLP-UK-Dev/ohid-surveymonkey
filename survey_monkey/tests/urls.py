from django.urls import include, path

urlpatterns = [path("", include("survey_monkey.urls"))]
