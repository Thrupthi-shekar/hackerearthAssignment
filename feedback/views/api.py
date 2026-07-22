from typing import Any
from django.db.models import QuerySet
from rest_framework import generics
from rest_framework.pagination import PageNumberPagination

from ..constants import DEFAULT_PAGE_SIZE, MAX_PAGE_SIZE
from ..models import Feedback
from ..serializers import FeedbackSerializer, FeedbackStatusUpdateSerializer
from ..utils import filter_feedback_queryset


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
        return filter_feedback_queryset(
            queryset=Feedback.objects.all(),
            rating_param=self.request.query_params.get('rating'),
            status_param=self.request.query_params.get('status'),
            search_query=self.request.query_params.get('search'),
            ordering=self.request.query_params.get('ordering'),
        )


class FeedbackStatusUpdateAPIView(generics.UpdateAPIView):
    """
    PATCH /api/v1/feedback/<id>/ - Mark feedback as REVIEWED or change status.
    """
    queryset = Feedback.objects.all()
    serializer_class = FeedbackStatusUpdateSerializer
    http_method_names = ['patch']
