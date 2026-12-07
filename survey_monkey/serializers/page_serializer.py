from rest_framework import serializers

from survey_monkey.serializers.question_serializer import QuestionSerializer


class PageSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    title = serializers.CharField(read_only=True, required=False)
    description = serializers.CharField(read_only=True, required=False)
    position = serializers.IntegerField(read_only=True, required=False)
    question_count = serializers.IntegerField(read_only=True, required=False)
    questions = QuestionSerializer(many=True, read_only=True, required=False)
