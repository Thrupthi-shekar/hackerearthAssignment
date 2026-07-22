from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Feedback


class FeedbackModelTest(TestCase):
    def test_create_feedback_default_status(self):
        item = Feedback.objects.create(
            customer_name="Ravi Kumar",
            customer_email="ravi@urbancart.com",
            rating=5,
            comment="Awesome store experience!"
        )
        self.assertEqual(item.status, Feedback.Status.PENDING)
        self.assertEqual(str(item), "Ravi Kumar (5/5) - PENDING")


class FeedbackAPITestCase(APITestCase):
    def setUp(self):
        self.f1 = Feedback.objects.create(
            customer_name="Alice",
            customer_email="alice@example.com",
            rating=5,
            comment="Great service",
            status=Feedback.Status.PENDING
        )
        self.f2 = Feedback.objects.create(
            customer_name="Bob",
            customer_email="bob@example.com",
            rating=1,
            comment="Long wait time",
            status=Feedback.Status.PENDING
        )
        self.f3 = Feedback.objects.create(
            customer_name="Charlie",
            customer_email="charlie@example.com",
            rating=1,
            comment="Product out of stock",
            status=Feedback.Status.REVIEWED
        )

    def test_submit_feedback_success(self):
        url = reverse('api_feedback_list_create')
        data = {
            "customer_name": "Dave",
            "customer_email": "dave@example.com",
            "rating": 4,
            "comment": "Good overall"
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Feedback.objects.count(), 4)
        self.assertEqual(response.data['status'], 'PENDING')

    def test_submit_feedback_invalid_rating(self):
        url = reverse('api_feedback_list_create')
        data = {
            "customer_name": "Dave",
            "customer_email": "dave@example.com",
            "rating": 6,  # Invalid (>5)
            "comment": "Good overall"
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('rating', response.data)

    def test_filter_feedback_by_rating(self):
        url = reverse('api_feedback_list_create') + '?rating=1'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_filter_feedback_by_status(self):
        url = reverse('api_feedback_list_create') + '?status=REVIEWED'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['customer_name'], 'Charlie')

    def test_mark_as_reviewed_patch(self):
        url = reverse('api_feedback_status_update', kwargs={'pk': self.f1.pk})
        data = {"status": "REVIEWED"}
        response = self.client.patch(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.f1.refresh_from_db()
        self.assertEqual(self.f1.status, Feedback.Status.REVIEWED)

    def test_export_csv(self):
        url = reverse('api_feedback_export_csv') + '?rating=1'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response['Content-Type'], 'text/csv')
        content = response.content.decode('utf-8')
        self.assertIn('Bob', content)
        self.assertIn('Charlie', content)
        self.assertNotIn('Alice', content)  # Alice is rating 5
