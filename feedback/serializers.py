from rest_framework import serializers
from .models import Feedback


class FeedbackSerializer(serializers.ModelSerializer):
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

    def validate_customer_name(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Customer name cannot be empty.")
        return value.strip()

    def validate_comment(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Comment cannot be empty.")
        return value.strip()

    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Rating must be an integer between 1 and 5.")
        return value


class FeedbackStatusUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feedback
        fields = ['status']

    def validate_status(self, value):
        if value not in Feedback.Status.values:
            raise serializers.ValidationError(f"Invalid status. Must be one of: {list(Feedback.Status.values)}")
        return value
