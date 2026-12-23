from decimal import Decimal
import uuid
from django.core.validators import MinValueValidator
from django.db import models


def generate_order_ref():
    return f"PICS-{uuid.uuid4().hex[:8].upper()}"


class Registration(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("cancelled", "Cancelled"),
    ]

    PAYMENT_STATUS_CHOICES = [
        ("pending", "Pending"),
        ("paid", "Paid"),
        ("failed", "Failed"),
        ("refunded", "Refunded"),
        ("not_required", "Not Required"),
    ]

    order_ref = models.CharField(max_length=32, default=generate_order_ref, db_index=True)
    participant = models.ForeignKey(
        "participants.Participant",
        on_delete=models.CASCADE,
        related_name="registrations",
    )
    event = models.ForeignKey(
        "events.Event",
        on_delete=models.CASCADE,
        related_name="registrations",
    )
    seats = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    group_discount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default="pending")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.order_ref} — {self.participant.full_name} — {self.event.title}"

    class Meta:
        db_table = "pics_registrations"
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["participant", "event"],
                name="unique_participant_event_registration",
            )
        ]
