"""Seed initial PICS programs and a demo certificate (idempotent)."""
from datetime import datetime, timedelta
from decimal import Decimal
from zoneinfo import ZoneInfo

from django.core.management.base import BaseCommand
from django.utils import timezone

from apps.certificates.models import Certificate
from apps.events.models import Event

IST = ZoneInfo("Asia/Kolkata")


SEED_EVENTS = [
    {
        "code": "delim",
        "title": "Certificate Masterclass on Electoral Delimitation in India",
        "description": "Hands-on policy bootcamp unpacking electoral delimitation, representation, and constitutional frameworks in India.",
        "category": "Bootcamp",
        "level": "Beginner",
        "mode": "Online",
        "venue": "Online (Live Session)",
        "partner": "",
        "start": datetime(2026, 12, 10, 17, 0, tzinfo=IST),
        "end": datetime(2026, 12, 10, 19, 0, tzinfo=IST),
        "reg_end": datetime(2026, 12, 8, 23, 59, tzinfo=IST),
        "capacity": 40,
        "mrp": Decimal("499.00"),
        "discount_percent": 40,
        "group_size": 5,
        "group_extra_off": Decimal("50.00"),
        "rating": Decimal("4.2"),
        "rating_count": 128,
        "bestseller": True,
        "popularity": 90,
        "banner": "events/banners/delim.jpg",
    },
    {
        "code": "sir",
        "title": "Masterclass on Special Intensive Revision (SIR): Electoral Rolls and Demographic Implications",
        "description": "Analytical webinar examining electoral roll revisions, field procedures, and demographic trends across states.",
        "category": "Webinar",
        "level": "Advanced",
        "mode": "Online",
        "venue": "Online (Live Session)",
        "partner": "",
        "start": datetime(2026, 12, 11, 17, 0, tzinfo=IST),
        "end": datetime(2026, 12, 11, 19, 0, tzinfo=IST),
        "reg_end": datetime(2026, 12, 9, 23, 59, tzinfo=IST),
        "capacity": 60,
        "mrp": Decimal("499.00"),
        "discount_percent": 40,
        "group_size": None,
        "group_extra_off": Decimal("0.00"),
        "rating": Decimal("4.0"),
        "rating_count": 86,
        "bestseller": False,
        "popularity": 70,
        "banner": "events/banners/sir.jpg",
    },
    {
        "code": "cip",
        "title": "Certificate Masterclass on Contemporary Indian Politics",
        "description": "Interactive weekend workshop connecting current affairs, federal governance, and youth participation.",
        "category": "Workshop",
        "level": "Weekend batch",
        "mode": "Offline",
        "venue": "Venue details shared after registration",
        "partner": "",
        "start": datetime(2026, 12, 12, 17, 0, tzinfo=IST),
        "end": datetime(2026, 12, 12, 19, 0, tzinfo=IST),
        "reg_end": datetime(2026, 12, 10, 23, 59, tzinfo=IST),
        "capacity": 8,
        "mrp": Decimal("399.00"),
        "discount_percent": 0,
        "group_size": None,
        "group_extra_off": Decimal("0.00"),
        "rating": Decimal("4.1"),
        "rating_count": 54,
        "bestseller": False,
        "popularity": 60,
        "banner": "events/banners/cip.jpg",
    },
    {
        "code": "women",
        "title": "Certificate Masterclass on Women in Indian Politics: Representation and Leadership",
        "description": "Open policy dialogue exploring women's leadership, representation, and civic pathways in India.",
        "category": "Dialogue",
        "level": "Beginner",
        "mode": "Online",
        "venue": "Online (Live Session)",
        "partner": "With HerHype.in",
        "start": datetime(2026, 12, 13, 17, 0, tzinfo=IST),
        "end": datetime(2026, 12, 13, 19, 0, tzinfo=IST),
        "reg_end": datetime(2026, 12, 11, 23, 59, tzinfo=IST),
        "capacity": 100,
        "mrp": Decimal("0.00"),
        "discount_percent": 0,
        "group_size": None,
        "group_extra_off": Decimal("0.00"),
        "rating": None,
        "rating_count": 0,
        "bestseller": False,
        "popularity": 40,
        "banner": "events/banners/women.jpg",
    },
]


class Command(BaseCommand):
    help = "Seeds the 4 sample PICS programs and the demo certificate PICS-DEMO-0001."

    def handle(self, *args, **options):
        now = timezone.now()
        reg_start = now - timedelta(days=30)

        for item in SEED_EVENTS:
            # Ensure seeded events stay open for testing if the current clock is past Dec 2026
            reg_end = item["reg_end"]
            start = item["start"]
            end = item["end"]
            if reg_end <= now:
                start = now + timedelta(days=14)
                end = start + timedelta(hours=2)
                reg_end = now + timedelta(days=12)

            obj, created = Event.objects.update_or_create(
                code=item["code"],
                defaults={
                    "title": item["title"],
                    "description": item["description"],
                    "category": item["category"],
                    "level": item["level"],
                    "mode": item["mode"],
                    "venue": item["venue"],
                    "partner": item["partner"],
                    "start_date": start,
                    "end_date": end,
                    "registration_start": reg_start,
                    "registration_end": reg_end,
                    "status": "upcoming",
                    "capacity": item["capacity"],
                    "mrp": item["mrp"],
                    "discount_percent": item["discount_percent"],
                    "group_size": item["group_size"],
                    "group_extra_off": item["group_extra_off"],
                    "rating": item["rating"],
                    "rating_count": item["rating_count"],
                    "bestseller": item["bestseller"],
                    "popularity": item["popularity"],
                    "banner_image": item["banner"],
                },
            )
            verb = "Created" if created else "Updated"
            self.stdout.write(f"  {verb} event: {obj.code} ({obj.title[:48]})")

        cert, cert_created = Certificate.objects.update_or_create(
            certificate_id="PICS-DEMO-0001",
            defaults={
                "participant_name": "Demo Participant",
                "programme": "PICS I – Insight",
                "cohort": "Fourth Cohort",
                "issued_by": "GPPRC, The Indian Netizens",
                "status": "valid",
            },
        )
        self.stdout.write(
            f"  {'Created' if cert_created else 'Updated'} certificate: {cert.certificate_id}"
        )
        self.stdout.write(self.style.SUCCESS("Seed complete."))
