
from django.test import TestCase
from django.db import IntegrityError, transaction

from .participant_models import Participant


class ParticipantModelTests(TestCase):

    def setUp(self):
        self.participant = Participant.objects.create(
            full_name="Test User",
            email="test@example.com",
            phone="9876543210",
            college_name="DY Patil International University",
            department="Computer Science",
            academic_year="second",
            city="Pune",
            state="Maharashtra",
        )

    # Test 1: Participant creation
    def test_participant_creation(self):
        self.assertEqual(
            self.participant.full_name,
            "Test User"
        )

    # Test 2: Participant email
    def test_participant_email(self):
        self.assertEqual(
            self.participant.email,
            "test@example.com"
        )

    # Test 3: Default verification status
    def test_participant_default_verification(self):
        self.assertFalse(
            self.participant.is_verified
        )

    # Test 4: Database table name
    def test_participant_database_table(self):
        self.assertEqual(
            self.participant._meta.db_table,
            "pics_participants"
        )

    # Test 5: String representation
    def test_participant_string_representation(self):
        self.assertEqual(
            str(self.participant),
            "Test User (test@example.com)"
        )

    # Test 6: Academic year
    def test_participant_academic_year(self):
        self.assertEqual(
            self.participant.academic_year,
            "second"
        )

    # Test 7: Default academic year
    def test_participant_default_academic_year(self):
        participant = Participant.objects.create(
            full_name="Another User",
            email="another@example.com",
            phone="9876543211",
            college_name="Another College",
            department="IT",
        )

        self.assertEqual(
            participant.academic_year,
            "other"
        )

    # Test 8: Unique email validation
    def test_participant_email_is_unique(self):

        with self.assertRaises(IntegrityError):
            with transaction.atomic():

                Participant.objects.create(
                    full_name="Another User",
                    email="test@example.com",
                    phone="9876543211",
                    college_name="Another College",
                    department="IT",
                )
