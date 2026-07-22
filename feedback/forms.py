from typing import Optional
from django import forms

from .constants import MAX_RATING, MIN_RATING
from .models import Feedback


class FeedbackForm(forms.ModelForm):
    """
    ModelForm for customer feedback submissions in the Web UI.
    """
    class Meta:
        model = Feedback
        fields = ['customer_name', 'customer_email', 'rating', 'comment']
        widgets = {
            'customer_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Ananya Sharma',
                'required': True
            }),
            'customer_email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. ananya@example.com',
                'required': True
            }),
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Tell us what went well or what we can improve...',
                'rows': 4,
                'required': True
            }),
        }

    def clean_rating(self) -> int:
        rating: Optional[int] = self.cleaned_data.get('rating')
        if rating is None or rating < MIN_RATING or rating > MAX_RATING:
            raise forms.ValidationError(
                f"Rating must be an integer between {MIN_RATING} and {MAX_RATING} stars."
            )
        return rating

    def clean_customer_name(self) -> str:
        name: str = self.cleaned_data.get('customer_name', '').strip()
        if not name:
            raise forms.ValidationError("Customer name cannot be empty.")
        return name

    def clean_comment(self) -> str:
        comment: str = self.cleaned_data.get('comment', '').strip()
        if not comment:
            raise forms.ValidationError("Comment cannot be empty.")
        return comment
