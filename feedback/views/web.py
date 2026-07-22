from typing import Any
from django.contrib import messages
from django.db.models import QuerySet
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from ..forms import FeedbackForm
from ..models import Feedback


def submit_feedback_ui(request: HttpRequest) -> HttpResponse:
    """
    Renders the public customer/staff feedback submission form page.
    Handles POST submissions using Django ModelForm validation.
    """
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! Your feedback has been submitted successfully.")
            return redirect('feedback_submit_ui')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field.replace('_', ' ').title()}: {error}")
    else:
        form = FeedbackForm()

    return render(request, 'feedback/submit.html', {'form': form})


def dashboard_ui(request: HttpRequest) -> HttpResponse:
    """
    Renders the internal operations feedback dashboard.
    Displays metrics counters and allows filtering by rating and operational status.
    """
    queryset: QuerySet[Feedback] = Feedback.objects.all()
    selected_rating: str = request.GET.get('rating', '')
    selected_status: str = request.GET.get('status', '')

    if selected_rating:
        try:
            queryset = queryset.filter(rating=int(selected_rating))
        except ValueError:
            pass

    if selected_status and selected_status.upper() in Feedback.Status.values:
        queryset = queryset.filter(status=selected_status.upper())

    total_count: int = Feedback.objects.count()
    pending_count: int = Feedback.objects.filter(status=Feedback.Status.PENDING).count()
    reviewed_count: int = Feedback.objects.filter(status=Feedback.Status.REVIEWED).count()

    return render(request, 'feedback/dashboard.html', {
        'feedback_list': queryset,
        'selected_rating': selected_rating,
        'selected_status': selected_status,
        'total_count': total_count,
        'pending_count': pending_count,
        'reviewed_count': reviewed_count,
    })


def mark_reviewed_ui(request: HttpRequest, pk: int) -> HttpResponse:
    """
    Action handler for dashboard button to toggle feedback status to REVIEWED.
    """
    if request.method == 'POST':
        item = get_object_or_404(Feedback, pk=pk)
        item.status = Feedback.Status.REVIEWED
        item.save()
        messages.success(request, f"Feedback #{item.id} from {item.customer_name} marked as Reviewed.")
    return redirect(request.META.get('HTTP_REFERER', 'feedback_dashboard_ui'))
