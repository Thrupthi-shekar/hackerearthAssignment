import csv
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Feedback
from .serializers import FeedbackSerializer, FeedbackStatusUpdateSerializer


# -----------------------------------------------------------------------------
# REST API VIEWS (DRF)
# -----------------------------------------------------------------------------

class FeedbackListCreateAPIView(generics.ListCreateAPIView):
    """
    GET /api/v1/feedback/ - List all feedback entries with optional filtering by rating and status.
    POST /api/v1/feedback/ - Submit a new feedback entry.
    """
    serializer_class = FeedbackSerializer

    def get_queryset(self):
        queryset = Feedback.objects.all()
        rating = self.request.query_params.get('rating')
        status_param = self.request.query_params.get('status')

        if rating:
            try:
                queryset = queryset.filter(rating=int(rating))
            except ValueError:
                pass  # Ignore invalid rating filters cleanly

        if status_param and status_param.upper() in Feedback.Status.values:
            queryset = queryset.filter(status=status_param.upper())

        return queryset


class FeedbackStatusUpdateAPIView(generics.UpdateAPIView):
    """
    PATCH /api/v1/feedback/<id>/ - Mark feedback as REVIEWED or change status.
    """
    queryset = Feedback.objects.all()
    serializer_class = FeedbackStatusUpdateSerializer
    http_method_names = ['patch']


class FeedbackExportCSVAPIView(APIView):
    """
    GET /api/v1/feedback/export_csv/ - Export filtered feedback as a downloadable CSV file.
    """
    def get(self, request, *args, **kwargs):
        queryset = Feedback.objects.all()
        rating = request.query_params.get('rating')
        status_param = request.query_params.get('status')

        if rating:
            try:
                queryset = queryset.filter(rating=int(rating))
            except ValueError:
                pass

        if status_param and status_param.upper() in Feedback.Status.values:
            queryset = queryset.filter(status=status_param.upper())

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


# -----------------------------------------------------------------------------
# WEB UI TEMPLATE VIEWS (For Browser Use)
# -----------------------------------------------------------------------------

def submit_feedback_ui(request):
    """
    Web form interface for submitting feedback.
    """
    if request.method == 'POST':
        name = request.POST.get('customer_name', '').strip()
        email = request.POST.get('customer_email', '').strip()
        rating = request.POST.get('rating')
        comment = request.POST.get('comment', '').strip()

        errors = []
        if not name:
            errors.append("Name is required.")
        if not email or '@' not in email:
            errors.append("A valid email address is required.")
        if not rating or not rating.isdigit() or int(rating) < 1 or int(rating) > 5:
            errors.append("Please select a rating between 1 and 5 stars.")
        if not comment:
            errors.append("Comment cannot be blank.")

        if errors:
            for error in errors:
                messages.error(request, error)
            return render(request, 'feedback/submit.html', {
                'customer_name': name,
                'customer_email': email,
                'rating': rating,
                'comment': comment,
            })

        Feedback.objects.create(
            customer_name=name,
            customer_email=email,
            rating=int(rating),
            comment=comment
        )
        messages.success(request, "Thank you! Your feedback has been submitted successfully.")
        return redirect('feedback_submit_ui')

    return render(request, 'feedback/submit.html')


def dashboard_ui(request):
    """
    Internal operations dashboard view.
    """
    queryset = Feedback.objects.all()
    selected_rating = request.GET.get('rating', '')
    selected_status = request.GET.get('status', '')

    if selected_rating:
        try:
            queryset = queryset.filter(rating=int(selected_rating))
        except ValueError:
            pass

    if selected_status and selected_status.upper() in Feedback.Status.values:
        queryset = queryset.filter(status=selected_status.upper())

    total_count = Feedback.objects.count()
    pending_count = Feedback.objects.filter(status=Feedback.Status.PENDING).count()
    reviewed_count = Feedback.objects.filter(status=Feedback.Status.REVIEWED).count()

    return render(request, 'feedback/dashboard.html', {
        'feedback_list': queryset,
        'selected_rating': selected_rating,
        'selected_status': selected_status,
        'total_count': total_count,
        'pending_count': pending_count,
        'reviewed_count': reviewed_count,
    })


def mark_reviewed_ui(request, pk):
    """
    Action endpoint for dashboard button to mark feedback as REVIEWED.
    """
    if request.method == 'POST':
        item = get_object_or_404(Feedback, pk=pk)
        item.status = Feedback.Status.REVIEWED
        item.save()
        messages.success(request, f"Feedback #{item.id} from {item.customer_name} marked as Reviewed.")
    return redirect(request.META.get('HTTP_REFERER', 'feedback_dashboard_ui'))
