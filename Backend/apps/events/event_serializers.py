from rest_framework import serializers
from .event_models import Event


class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = "__all__"
        read_only_fields = ["id", "slug", "created_at", "updated_at"]
