from rest_framework import serializers


def codes():
    return serializers.ListField(
        child=serializers.RegexField(r"^[a-z][a-z0-9_]*\Z"),
        required=False,
        default=list,
    )


class RecommendationRequestSerializer(serializers.Serializer):
    completed = codes()
    interests = codes()


class EligibilityRequestSerializer(serializers.Serializer):
    completed = codes()


class StatsRequestSerializer(serializers.Serializer):
    completed = codes()
