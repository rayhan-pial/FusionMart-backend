# Third Party imports
import re

from rest_framework import serializers


class ErrorSerializer(serializers.Serializer):
    detail = serializers.CharField()

    def create(self, validated_data):
        return validated_data

    def update(self, instance, validated_data):
        return instance


class ErrorResponseSerializer(serializers.Serializer):
    errors = serializers.ListField(
        child=ErrorSerializer(),
    )

    def create(self, validated_data):
        return validated_data

    def update(self, instance, validated_data):
        return instance
