import sys
from types import ModuleType
from unittest.mock import patch

from django.test import SimpleTestCase, override_settings

from survey_monkey.services.survey_monkey_service import get_setting


class _Config:
    """Stand-in for `constance.config`: declared keys resolve, anything else raises AttributeError."""

    def __init__(self, **values):
        self._values = values

    def __getattr__(self, name):
        try:
            return self._values[name]
        except KeyError:
            raise AttributeError(name) from None


def _fake_constance(declared, **live_values):
    constance = ModuleType("constance")
    constance.config = _Config(**live_values)  # pyright: ignore[reportAttributeAccessIssue]
    constance_settings = ModuleType("constance.settings")
    constance_settings.CONFIG = declared  # pyright: ignore[reportAttributeAccessIssue]
    constance.settings = constance_settings  # pyright: ignore[reportAttributeAccessIssue]
    return {"constance": constance, "constance.settings": constance_settings}


@override_settings(SURVEYMONKEY_ACCESS_TOKEN="from-django-settings")
class GetSettingTest(SimpleTestCase):
    def test_uses_django_settings_when_constance_is_not_installed(self):
        self.assertEqual(get_setting("SURVEYMONKEY_ACCESS_TOKEN"), "from-django-settings")

    def test_missing_setting_without_constance_raises(self):
        with self.assertRaises(AttributeError):
            get_setting("SURVEYMONKEY_DOES_NOT_EXIST")

    def test_constance_value_wins_when_declared(self):
        modules = _fake_constance(
            declared={"SURVEYMONKEY_ACCESS_TOKEN": ("", "token")},
            SURVEYMONKEY_ACCESS_TOKEN="from-constance",
        )

        with (
            patch("survey_monkey.services.survey_monkey_service.apps.is_installed", return_value=True),
            patch.dict(sys.modules, modules),
        ):
            self.assertEqual(get_setting("SURVEYMONKEY_ACCESS_TOKEN"), "from-constance")

    def test_falls_back_to_django_settings_when_constance_does_not_declare_name(self):
        modules = _fake_constance(declared={})

        with (
            patch("survey_monkey.services.survey_monkey_service.apps.is_installed", return_value=True),
            patch.dict(sys.modules, modules),
        ):
            self.assertEqual(get_setting("SURVEYMONKEY_ACCESS_TOKEN"), "from-django-settings")

    def test_reraises_when_declared_in_constance_but_lookup_fails(self):
        modules = _fake_constance(declared={"SURVEYMONKEY_ACCESS_TOKEN": ("", "token")})

        with (
            patch("survey_monkey.services.survey_monkey_service.apps.is_installed", return_value=True),
            patch.dict(sys.modules, modules),
            self.assertRaises(AttributeError),
        ):
            get_setting("SURVEYMONKEY_ACCESS_TOKEN")
