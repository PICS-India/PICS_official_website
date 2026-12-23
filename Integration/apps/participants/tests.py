from django.test import TestCase
from django.db import IntegrityError, transaction
from rest_framework.test import APIClient

from .models import Participant


class ParticipantTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.participant = Participant.objects.create(
            full_name="Test User",
            email="TEST@Example.com",
            phone="9876543210",
            college_name="DY Patil International University",
            department="Computer Science",
            academic_year="second",
        )

    def test_email_normalized_lowercase(self):
        self.assertEqual(self.participant.email, "test@example.com")

    def test_duplicate_email_blocked(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Participant.objects.create(
                    full_name="Another",
                    email="test@example.com",
                    phone="9876543211",
                )

    def test_public_create_and_admin_only_list(self):
        list_res = self.client.get("/api/participants/")
        self.assertIn(list_res.status_code, (401, 403))

        create_res = self.client.post(
            "/api/participants/",
            {
                "full_name": "Priya Nair",
                "email": "priya@example.com",
                "phone": "+91 98765-43212",
                "academic_year": "working",
            },
            format="json",
        )
        self.assertEqual(create_res.status_code, 201)
        self.assertEqual(create_res.data["email"], "priya@example.com")
