from django.contrib import admin
from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "code",
        "category",
        "level",
        "mode",
        "start_date",
        "status",
        "mrp",
        "discount_percent",
        "seats_left",
        "bestseller",
    )
    list_filter = ("status", "category", "mode", "level", "bestseller")
    search_fields = ("title", "code", "description", "venue", "partner")
    prepopulated_fields = {"slug": ("title",)}
    readonly_fields = ("created_at", "updated_at", "seats_left")
    ordering = ("-popularity", "start_date")
