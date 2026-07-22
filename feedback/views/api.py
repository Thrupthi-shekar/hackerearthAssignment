from typing import Any
from django.db.models import QuerySet
from rest_framework import generics, serializers
from rest_framework.pagination import PageNumberPagination

from ..constants import DEFAULT_PAGE_SIZE, MAX_PAGE_SIZE
from ..models import Feedback
from ..serializers import FeedbackSerializer, FeedbackStatusUpdateSerializer


class StandardResultsSetPagination(PageNumberPagination):
    """
    Standard pagination class for DRF endpoints.
    """
    page_size: int = DEFAULT_PAGE_SIZE
    page_size_query_param: str = 'page_size'
    max_page_size: int = MAX_PAGE_SIZE


class FeedbackListCreateAPIView(generics.ListCreateAPIView):
    """
    GET /api/v1/feedback/ - List all feedback entries with filtering (rating, status), search, & pagination.
    POST /api/v1/feedback/ - Submit a new feedback entry.
    """
    serializer_class = FeedbackSerializer
    pagination_class = StandardResultsSetPagination

    def get_queryset(self) -> QuerySet[Feedback]:
        queryset: QuerySet[Feedback] = Feedback.objects.all()
        rating_param = self.request.query_params.get('rating')
        status_param = self.request.query_params.get('status')
        search_query = self.request.query_params.get('search')
        ordering = self.request.query_params.get('ordering')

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
                customer_name__icontains=search_query
            ) | queryset.filter(
                comment__icontains=search_query
            )

        if ordering in ['rating', '-rating', 'created_at', '-created_at']:
            queryset = queryset.order_by(ordering)

        return queryset


class FeedbackStatusUpdateAPIView(generics.UpdateAPIView):
    """
    PATCH /api/v1/feedback/<id>/ - Mark feedback as REVIEWED or change status.
    """
    queryset = Feedback.objects.all()
    serializer_class = FeedbackStatusUpdateSerializer
    http_method_names = ['patch']
