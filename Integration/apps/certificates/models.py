from django.db import models


class Certificate(models.Model):
    STATUS_CHOICES = [
        ("valid", "Valid"),
        ("revoked", "Revoked"),
    ]

    certificate_id = models.CharField(
        max_length=64,
        unique=True,
        help_text="Unique certificate ID printed on the certificate (auto-uppercased).",
    )
    participant_name = models.CharField(max_length=150)
    programme = models.CharField(max_length=150, help_text="e.g. PICS I – Insight")
    cohort = models.CharField(max_length=100, help_text="e.g. Fourth Cohort")
    issued_by = models.CharField(max_length=150, default="GPPRC, The Indian Netizens")
    issued_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="valid")

    participant = models.ForeignKey(
        "participants.Participant",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="certificates",
    )
    event = models.ForeignKey(
        "events.Event",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="certificates",
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if self.certificate_id:
            self.certificate_id = self.certificate_id.strip().upper()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.certificate_id} — {self.participant_name}"

    class Meta:
        db_table = "pics_certificates"
        ordering = ["-created_at"]
        verbose_name = "Certificate"
        verbose_name_plural = "Certificates"
