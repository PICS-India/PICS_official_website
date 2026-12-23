from django.contrib import admin
from .models import Registration


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = (
        "order_ref",
        "participant",
        "event",
        "seats",
        "amount_paid",
        "status",
        "payment_status",
        "created_at",
    )
    list_filter = ("status", "payment_status", "event", "created_at")
    search_fields = ("order_ref", "participant__full_name", "participant__email", "event__title")
    list_editable = ("status", "payment_status")
    readonly_fields = ("order_ref", "created_at", "updated_at")
    ordering = ("-created_at",)
