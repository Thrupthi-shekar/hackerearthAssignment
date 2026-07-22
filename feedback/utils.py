"""
Utility functions for Feedback Application.
"""
from typing import Optional
from django.db.models import Q, QuerySet
from rest_framework import serializers

from .models import Feedback


def filter_feedback_queryset(
    queryset: QuerySet[Feedback],
    rating_param: Optional[str] = None,
    status_param: Optional[str] = None,
    search_query: Optional[str] = None,
    ordering: Optional[str] = None,
) -> QuerySet[Feedback]:
    """
    Applies rating, status, search, and ordering filters to a Feedback QuerySet.
    Uses Django Q objects for clean search queries and raises explicit DRF validation errors for invalid filters.
    """
    if rating_param:
        try:
            rating_val = int(rating_param)
            queryset = queryset.filter(rating=rating_val)
        except ValueError:
            raise serializers.ValidationError({
                "rating": "Filter query parameter 'rating' must be a valid integer between 1 and 5."
            })

    if status_param:
        normalized_status = status_param.upper()
        if normalized_status in Feedback.Status.values:
            queryset = queryset.filter(status=normalized_status)
        else:
            raise serializers.ValidationError({
                "status": f"Invalid status filter. Must be one of: {list(Feedback.Status.values)}"
            })

    if search_query:
        queryset = queryset.filter(
            Q(customer_name__icontains=search_query) |
            Q(comment__icontains=search_query)
        )

    if ordering in ['rating', '-rating', 'created_at', '-created_at']:
        queryset = queryset.order_by(ordering)

    return queryset
