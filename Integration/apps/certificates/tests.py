from django.test import TestCase
from rest_framework.test import APIClient

from .models import Certificate


class CertificateTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.valid_cert = Certificate.objects.create(
            certificate_id="pics-demo-0001",
            participant_name="Asha Rao",
            programme="PICS I – Insight",
            cohort="Fourth Cohort",
            status="valid",
        )
        self.revoked_cert = Certificate.objects.create(
            certificate_id="pics-rev-0002",
            participant_name="Revoked User",
            programme="PICS I – Insight",
            cohort="Third Cohort",
            status="revoked",
        )

    def test_certificate_id_uppercased(self):
        self.assertEqual(self.valid_cert.certificate_id, "PICS-DEMO-0001")

    def test_verify_valid_case_insensitive(self):
        res = self.client.get("/api/certificates/pics-demo-0001/")
        self.assertEqual(res.status_code, 200)
        self.assertTrue(res.data["valid"])
        self.assertEqual(res.data["name"], "Asha Rao")

    def test_verify_revoked(self):
        res = self.client.get("/api/certificates/PICS-REV-0002/")
        self.assertEqual(res.status_code, 200)
        self.assertFalse(res.data["valid"])
        self.assertEqual(res.data["status"], "revoked")

    def test_verify_missing_returns_404(self):
        res = self.client.get("/api/certificates/DOES-NOT-EXIST/")
        self.assertEqual(res.status_code, 404)
        self.assertFalse(res.data["valid"])
