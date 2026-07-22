import csv
from typing import Any
from django.http import HttpResponse
from django.db.models import QuerySet
from rest_framework.views import APIView

from ..models import Feedback
from ..utils import filter_feedback_queryset


class FeedbackExportCSVAPIView(APIView):
    """
    GET /api/v1/feedback/export_csv/ - Export filtered feedback as a downloadable CSV file.
    """
    def get(self, request: Any, *args: Any, **kwargs: Any) -> HttpResponse:
        queryset: QuerySet[Feedback] = filter_feedback_queryset(
            queryset=Feedback.objects.all(),
            rating_param=request.query_params.get('rating'),
            status_param=request.query_params.get('status'),
            search_query=request.query_params.get('search'),
            ordering=request.query_params.get('ordering'),
        )

        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="urbancart_feedback_report.csv"'

        writer = csv.writer(response)
        writer.writerow([
            'ID', 'Date Created', 'Customer Name', 'Customer Email', 'Rating', 'Comment', 'Status'
        ])

        for item in queryset:
            writer.writerow([
                item.id,
                item.created_at.strftime('%Y-%m-%d %H:%M:%S'),
                item.customer_name,
                item.customer_email,
                item.rating,
                item.comment,
                item.status
            ])

        return response
