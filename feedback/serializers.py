from typing import Any
from rest_framework import serializers

from .constants import MAX_RATING, MIN_RATING
from .models import Feedback


class FeedbackSerializer(serializers.ModelSerializer):
    """
    Serializer for creating and retrieving Feedback instances with validation.
    """
    class Meta:
        model = Feedback
        fields = [
            'id',
            'customer_name',
            'customer_email',
            'rating',
            'comment',
            'status',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'status', 'created_at', 'updated_at']

    def validate_customer_name(self, value: str) -> str:
        if not value or not value.strip():
            raise serializers.ValidationError("Customer name cannot be empty.")
        return value.strip()

    def validate_comment(self, value: str) -> str:
        if not value or not value.strip():
            raise serializers.ValidationError("Comment cannot be empty.")
        return value.strip()

    def validate_rating(self, value: int) -> int:
        if value < MIN_RATING or value > MAX_RATING:
            raise serializers.ValidationError(
                f"Rating must be an integer between {MIN_RATING} and {MAX_RATING}."
            )
        return value


class FeedbackStatusUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating feedback operational status.
    """
    class Meta:
        model = Feedback
        fields = ['status']

    def validate_status(self, value: str) -> str:
        valid_statuses = list(Feedback.Status.values)
        if value not in valid_statuses:
            raise serializers.ValidationError(
                f"Invalid status. Must be one of: {valid_statuses}"
            )
        return value
