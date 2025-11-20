from rest_framework import serializers


class SurveyListSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    title = serializers.CharField(read_only=True)
    language = serializers.CharField(read_only=True, required=False)
    question_count = serializers.IntegerField(read_only=True, required=False)
    response_count = serializers.IntegerField(read_only=True, required=False)
    preview_url = serializers.URLField(read_only=True, required=False)

    class Meta:
        read_only_fields = (
            "id",
            "title",
            "language",
            "question_count",
            "response_count",
            "preview_url",
        )
