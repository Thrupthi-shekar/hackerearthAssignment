from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Feedback(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        REVIEWED = 'REVIEWED', 'Reviewed'

    customer_name = models.CharField(max_length=100, help_text="Name of customer or staff submitting")
    customer_email = models.EmailField(help_text="Customer contact email")
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Rating score out of 5 (1 to 5)"
    )
    comment = models.TextField(help_text="Detailed feedback or issue report")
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

    def __str__(self):
        return f"{self.customer_name} ({self.rating}/5) - {self.status}"
