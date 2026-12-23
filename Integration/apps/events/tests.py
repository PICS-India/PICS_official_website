from datetime import timedelta
from decimal import Decimal
from django.test import TestCase
from django.utils import timezone
from django.core.exceptions import ValidationError
from rest_framework.test import APIClient

from .models import Event


class EventModelAndAPITests(TestCase):
    def setUp(self):
        now = timezone.now()
        self.event = Event.objects.create(
            code="test-ev",
            title="Test Policy Bootcamp",
            description="Hands-on policy challenge.",
            category="Bootcamp",
            level="Beginner",
            mode="Online",
            start_date=now + timedelta(days=10),
            end_date=now + timedelta(days=10, hours=3),
            registration_start=now - timedelta(days=1),
            registration_end=now + timedelta(days=5),
            capacity=50,
            mrp=Decimal("500.00"),
            discount_percent=40,
            group_size=5,
            group_extra_off=Decimal("50.00"),
            rating=Decimal("4.5"),
            rating_count=120,
            bestseller=True,
            popularity=90,
        )
        self.client = APIClient()

    def test_final_price_and_open_state(self):
        self.assertEqual(self.event.final_price, Decimal("300"))
        self.assertEqual(self.event.seats_left, 50)
        self.assertTrue(self.event.is_registration_open)

    def test_unique_slug_generation(self):
        other = Event.objects.create(
            title="Test Policy Bootcamp",
            category="Webinar",
            start_date=self.event.start_date,
            end_date=self.event.end_date,
            registration_start=self.event.registration_start,
            registration_end=self.event.registration_end,
        )
        self.assertNotEqual(self.event.slug, other.slug)

    def test_invalid_dates_fail_clean(self):
        self.event.end_date = self.event.start_date - timedelta(hours=1)
        with self.assertRaises(ValidationError):
            self.event.clean()

    def test_public_list_and_admin_write_permissions(self):
        res = self.client.get("/api/events/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(res.data), 1)
        self.assertEqual(res.data[0]["code"], "test-ev")
        self.assertEqual(res.data[0]["final_price"], 300.0)

        post_res = self.client.post("/api/events/", {"title": "Unauthorized"}, format="json")
        self.assertIn(post_res.status_code, (401, 403))
