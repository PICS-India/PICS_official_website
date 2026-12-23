from datetime import timedelta
from decimal import Decimal
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient

from apps.events.models import Event
from .models import Registration


class RegistrationCheckoutTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        now = timezone.now()
        self.paid_event = Event.objects.create(
            code="delim",
            title="Electoral Delimitation",
            category="Bootcamp",
            start_date=now + timedelta(days=5),
            end_date=now + timedelta(days=5, hours=2),
            registration_start=now - timedelta(days=1),
            registration_end=now + timedelta(days=4),
            capacity=10,
            mrp=Decimal("500.00"),
            discount_percent=40,
            group_size=5,
            group_extra_off=Decimal("50.00"),
        )
        self.free_event = Event.objects.create(
            code="women",
            title="Women in Indian Politics",
            category="Dialogue",
            start_date=now + timedelta(days=6),
            end_date=now + timedelta(days=6, hours=2),
            registration_start=now - timedelta(days=1),
            registration_end=now + timedelta(days=5),
            capacity=10,
            mrp=Decimal("0.00"),
        )

    def test_group_discount_computed_server_side(self):
        payload = {
            "participant": {
                "full_name": "Ananya Sharma",
                "email": "ananya@example.com",
                "phone": "9876543210",
            },
            "items": [
                {"event_code": "delim", "seats": 5},
                {"event_code": "women", "seats": 1},
            ],
        }
        res = self.client.post("/api/registrations/checkout/", payload, format="json")
        self.assertEqual(res.status_code, 201)
        # 5 * (300 - 50) = 1250
        self.assertEqual(res.data["total_amount"], 1250.0)
        self.assertTrue(res.data["payment_required"])
        self.assertEqual(Registration.objects.count(), 2)
        self.assertEqual(self.paid_event.seats_left, 5)

        free_reg = Registration.objects.get(event=self.free_event)
        self.assertEqual(free_reg.status, "confirmed")
        self.assertEqual(free_reg.payment_status, "not_required")

    def test_duplicate_registration_rolls_back(self):
        payload = {
            "participant": {
                "full_name": "Ananya Sharma",
                "email": "ananya@example.com",
                "phone": "9876543210",
            },
            "items": [{"event_code": "women", "seats": 1}],
        }
        first = self.client.post("/api/registrations/checkout/", payload, format="json")
        self.assertEqual(first.status_code, 201)

        second = self.client.post("/api/registrations/checkout/", payload, format="json")
        self.assertEqual(second.status_code, 409)
        self.assertEqual(Registration.objects.count(), 1)
