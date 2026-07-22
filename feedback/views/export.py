import csv
from typing import Any
from django.http import HttpResponse
from django.db.models import QuerySet
from rest_framework import serializers
from rest_framework.views import APIView

from ..models import Feedback


class FeedbackExportCSVAPIView(APIView):
    """
    GET /api/v1/feedback/export_csv/ - Export filtered feedback as a downloadable CSV file.
    """
    def get(self, request: Any, *args: Any, **kwargs: Any) -> HttpResponse:
        queryset: QuerySet[Feedback] = Feedback.objects.all()
        rating_param = request.query_params.get('rating')
        status_param = request.query_params.get('status')

        if rating_param:
            try:
                queryset = queryset.filter(rating=int(rating_param))
            except ValueError:
                raise serializers.ValidationError({
                    "rating": "Filter parameter 'rating' must be an integer between 1 and 5."
                })

        if status_param:
            normalized_status = status_param.upper()
            if normalized_status in Feedback.Status.values:
                queryset = queryset.filter(status=normalized_status)
            else:
                raise serializers.ValidationError({
                    "status": f"Invalid status filter. Must be one of: {list(Feedback.Status.values)}"
                })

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
