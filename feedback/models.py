from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from .constants import MAX_RATING, MIN_RATING


class Feedback(models.Model):
    """
    Feedback model representing customer or staff feedback submissions.
    """
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        REVIEWED = 'REVIEWED', 'Reviewed'

    customer_name = models.CharField(
        max_length=100,
        help_text="Name of customer or staff submitting"
    )
    customer_email = models.EmailField(
        help_text="Customer contact email"
    )
    rating = models.IntegerField(
        validators=[MinValueValidator(MIN_RATING), MaxValueValidator(MAX_RATING)],
        help_text=f"Rating score out of {MAX_RATING} ({MIN_RATING} to {MAX_RATING})"
    )
    comment = models.TextField(
        help_text="Detailed feedback or issue report"
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        help_text="Operational status of feedback"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Customer Feedback'
        verbose_name_plural = 'Customer Feedback'
        indexes = [
            models.Index(fields=['rating']),
            models.Index(fields=['status']),
            models.Index(fields=['-created_at']),
        ]

    def __str__(self) -> str:
        return f"{self.customer_name} ({self.rating}/{MAX_RATING}) - {self.status}"
