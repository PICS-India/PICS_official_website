from django.contrib import admin
from .models import Certificate


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = (
        "certificate_id",
        "participant_name",
        "programme",
        "cohort",
        "status",
        "issued_date",
    )
    list_filter = ("status", "programme", "cohort")
    search_fields = ("certificate_id", "participant_name", "programme", "cohort")
    list_editable = ("status",)
    readonly_fields = ("created_at", "updated_at")
    ordering = ("-created_at",)
