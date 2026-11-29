
from django.test import TestCase
from django.utils import timezone
from datetime import timedelta

from .event_models import Event


class EventModelTests(TestCase):

    def setUp(self):
        now = timezone.now()
        start = now + timedelta(days=10)

        self.event = Event.objects.create(
            title="PICS Technical Fest",
            description="Annual technical event.",
            category="Technical",
            venue="DYPIU Akurdi",
            mode="offline",
            start_date=start,
            end_date=start + timedelta(hours=5),
            registration_start=now,
            registration_end=now + timedelta(days=5),
            capacity=100,
            registration_fee=0,
        )

    # Test 1: Event creation
    def test_event_creation(self):
        self.assertEqual(
            self.event.title,
            "PICS Technical Fest"
        )

    # Test 2: Event slug creation
    def test_event_slug_creation(self):
        self.assertTrue(self.event.slug)

    # Test 3: Database table name
    def test_event_database_table(self):
        self.assertEqual(
            self.event._meta.db_table,
            "pics_events"
        )

    # Test 4: Default event status
    def test_event_status_default(self):
        self.assertEqual(
            self.event.status,
            "upcoming"
        )

    # Test 5: Event capacity
    def test_event_capacity(self):
        self.assertEqual(
            self.event.capacity,
            100
        )

    # Test 6: Event registration fee
    def test_event_registration_fee(self):
        self.assertEqual(
            self.event.registration_fee,
            0
        )

    # Test 7: Event date validation
    def test_event_dates(self):
        self.assertLess(
            self.event.start_date,
            self.event.end_date
        )

    # Test 8: Event string representation
    def test_event_string_representation(self):
        self.assertEqual(
            str(self.event),
            "PICS Technical Fest"
        )

    # Test 9: Unique slug generation
    def test_event_slug_is_unique(self):

        another_event = Event.objects.create(
            title="PICS Technical Fest",
            category="Technical",
            start_date=self.event.start_date,
            end_date=self.event.end_date,
            registration_start=self.event.registration_start,
            registration_end=self.event.registration_end,
        )

        self.assertNotEqual(
            self.event.slug,
            another_event.slug
        )
