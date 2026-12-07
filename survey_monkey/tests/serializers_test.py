from unittest import TestCase

from survey_monkey.serializers import SurveyDetailSerializer, SurveyListSerializer
from survey_monkey.serializers.page_serializer import PageSerializer
from survey_monkey.serializers.question_serializer import QuestionSerializer


class SurveyListSerializerTest(TestCase):
    def test_serializes_listed_fields_only(self):
        survey = {
            "id": "123",
            "title": "Demo survey",
            "language": "en",
            "question_count": 10,
            "response_count": 5,
            "preview_url": "https://example.com/preview",
            "ignored": "not exposed",
        }

        data = SurveyListSerializer(survey).data

        self.assertEqual(
            dict(data),
            {
                "id": "123",
                "title": "Demo survey",
                "language": "en",
                "question_count": 10,
                "response_count": 5,
                "preview_url": "https://example.com/preview",
            },
        )

    def test_optional_fields_are_omitted_when_missing(self):
        data = SurveyListSerializer({"id": "1", "title": "Only required"}).data

        self.assertEqual(dict(data), {"id": "1", "title": "Only required"})

    def test_declares_read_only_fields(self):
        self.assertEqual(
            SurveyListSerializer.Meta.read_only_fields,
            ("id", "title", "language", "question_count", "response_count", "preview_url"),
        )


class QuestionSerializerTest(TestCase):
    def test_serializes_question(self):
        question = {
            "id": "q1",
            "position": 1,
            "visible": True,
            "family": "open_ended",
            "subtype": "single",
            "heading": [{"heading": "Your name?"}],
            "required": True,
        }

        self.assertEqual(dict(QuestionSerializer(question).data), question)

    def test_boolean_defaults_when_missing(self):
        data = QuestionSerializer({"id": "q2"}).data

        self.assertEqual(data["id"], "q2")
        self.assertIs(data["visible"], True)
        self.assertIs(data["required"], False)


class PageSerializerTest(TestCase):
    def test_nests_questions(self):
        page = {
            "id": "p1",
            "title": "Page 1",
            "description": "First page",
            "position": 1,
            "question_count": 1,
            "questions": [{"id": "q1", "position": 1}],
        }

        data = PageSerializer(page).data

        self.assertEqual(data["id"], "p1")
        self.assertEqual(len(data["questions"]), 1)
        self.assertEqual(data["questions"][0]["id"], "q1")


class SurveyDetailSerializerTest(TestCase):
    def test_nests_pages_and_questions(self):
        survey = {
            "id": "123",
            "title": "Demo survey",
            "nickname": "demo",
            "language": "en",
            "date_created": "2025-01-01T10:00:00",
            "date_modified": "2025-01-02T10:00:00",
            "question_count": 1,
            "page_count": 1,
            "response_count": 7,
            "preview_url": "https://example.com/preview",
            "collect_url": "https://example.com/collect",
            "analyze_url": "https://example.com/analyze",
            "summary_url": "https://example.com/summary",
            "pages": [{"id": "p1", "questions": [{"id": "q1"}]}],
        }

        data = SurveyDetailSerializer(survey).data

        self.assertEqual(data["id"], "123")
        self.assertEqual(data["response_count"], 7)
        self.assertEqual(data["pages"][0]["id"], "p1")
        self.assertEqual(data["pages"][0]["questions"][0]["id"], "q1")
