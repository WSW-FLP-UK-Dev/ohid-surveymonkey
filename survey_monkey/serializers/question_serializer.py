from rest_framework import serializers


class QuestionSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    position = serializers.IntegerField(read_only=True, required=False)
    visible = serializers.BooleanField(read_only=True, default=True)
    family = serializers.CharField(read_only=True, required=False)
    subtype = serializers.CharField(read_only=True, required=False)
    heading = serializers.ListField(read_only=True, required=False)
    required = serializers.BooleanField(read_only=True, default=False)  # pyright: ignore[reportAssignmentType]
