==============
Django Survey Monkey
==============

Quick start
-----------

1. Add "survey_monkey" to your INSTALLED_APPS setting like this::
    INSTALLED_APPS = [
        ...
        'survey_monkey',
    ]

2. Add to your settings.py file:
    SURVEY_MONKEY_API_KEY = 'your_api_key_here' and
    SURVEY_MONKEY_ACCESS_TOKEN = 'your_access_token_here'

3. Include the survey_monkey URLconf in your project urls.py like this::

    path('survey-monkey/', include('survey_monkey.urls')),

4. Run ``python manage.py migrate`` to create the survey_monkey models.

5. Visit http://127.0.0.1:8000/survey-monkey/ to use the app.