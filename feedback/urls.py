from django.urls import path
from . import views

urlpatterns = [
    # Web UI Routes
    path('feedback/', views.submit_feedback_ui, name='feedback_submit_ui'),
    path('dashboard/', views.dashboard_ui, name='feedback_dashboard_ui'),
    path('feedback/<int:pk>/review/', views.mark_reviewed_ui, name='feedback_mark_reviewed_ui'),

    # REST API Routes (DRF)
    path('api/v1/feedback/', views.FeedbackListCreateAPIView.as_view(), name='api_feedback_list_create'),
    path('api/v1/feedback/<int:pk>/', views.FeedbackStatusUpdateAPIView.as_view(), name='api_feedback_status_update'),
    path('api/v1/feedback/export_csv/', views.FeedbackExportCSVAPIView.as_view(), name='api_feedback_export_csv'),
]
