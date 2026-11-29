
from django.test import TestCase
from django.utils import timezone
from django.db import IntegrityError, transaction
from datetime import timedelta

from apps.participants.participant_models import Participant
from apps.events.event_models import Event
from .registration_models import Registration


class RegistrationTests(TestCase):

    def setUp(self):

        self.participant = Participant.objects.create(
            full_name="Test User",
            email="test@example.com",
            phone="9876543210",
            college_name="DY Patil International University",
            department="Computer Science",
        )

        now = timezone.now()

        self.event = Event.objects.create(
            title="Python Workshop",
            description="Python programming workshop.",
            category="Workshop",
            venue="Pune",
            mode="offline",
            start_date=now + timedelta(days=10),
            end_date=now + timedelta(days=11),
            registration_start=now,
            registration_end=now + timedelta(days=5),
            capacity=100,
            registration_fee=0,
        )

    # Test 1: Registration creation
    def test_registration_creation(self):

        registration = Registration.objects.create(
            participant=self.participant,
            event=self.event
        )

        self.assertEqual(
            registration.status,
            "pending"
        )

        self.assertEqual(
            registration.payment_status,
            "pending"
        )

    # Test 2: Participant relationship
    def test_registration_participant_relation(self):

        registration = Registration.objects.create(
            participant=self.participant,
            event=self.event
        )

        self.assertEqual(
            registration.participant,
            self.participant
        )

    # Test 3: Event relationship
    def test_registration_event_relation(self):

        registration = Registration.objects.create(
            participant=self.participant,
            event=self.event
        )

        self.assertEqual(
            registration.event,
            self.event
        )

    # Test 4: Default amount paid
    def test_registration_default_amount(self):

        registration = Registration.objects.create(
            participant=self.participant,
            event=self.event
        )

        self.assertEqual(
            registration.amount_paid,
            0
        )

    # Test 5: Database table name
    def test_registration_database_table(self):

        self.assertEqual(
            Registration._meta.db_table,
            "pics_registrations"
        )

    # Test 6: String representation
    def test_registration_string_representation(self):

        registration = Registration.objects.create(
            participant=self.participant,
            event=self.event
        )

        self.assertEqual(
            str(registration),
            "Test User - Python Workshop"
        )

    # Test 7: Duplicate registration protection
    def test_duplicate_registration_not_allowed(self):

        Registration.objects.create(
            participant=self.participant,
            event=self.event
        )

        with self.assertRaises(IntegrityError):

            with transaction.atomic():

                Registration.objects.create(
                    participant=self.participant,
                    event=self.event
                )
