from django.contrib import admin
from .models import Feedback


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'customer_email', 'rating', 'status', 'created_at')
    list_filter = ('rating', 'status', 'created_at')
    search_fields = ('customer_name', 'customer_email', 'comment')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')
    actions = ['mark_as_reviewed']

    @admin.action(description='Mark selected feedback entries as Reviewed')
    def mark_as_reviewed(self, request, queryset):
        updated = queryset.update(status=Feedback.Status.REVIEWED)
        self.message_user(request, f"{updated} feedback entries marked as Reviewed.")
