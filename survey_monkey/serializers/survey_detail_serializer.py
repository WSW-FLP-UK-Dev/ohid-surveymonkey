from rest_framework import serializers

from .page_serializer import PageSerializer


class SurveyDetailSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    title = serializers.CharField(read_only=True)
    nickname = serializers.CharField(read_only=True, required=False)
    language = serializers.CharField(read_only=True, required=False)
    date_created = serializers.DateTimeField(read_only=True)
    date_modified = serializers.DateTimeField(read_only=True)
    question_count = serializers.IntegerField(read_only=True, required=False)
    page_count = serializers.IntegerField(read_only=True, required=False)
    response_count = serializers.IntegerField(read_only=True, required=False)
    preview_url = serializers.URLField(read_only=True, required=False)
    collect_url = serializers.URLField(read_only=True, required=False)
    analyze_url = serializers.URLField(read_only=True, required=False)
    summary_url = serializers.URLField(read_only=True, required=False)
    pages = PageSerializer(many=True, read_only=True, required=False)
