from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAdminUser
from .event_models import Event
from .event_serializers import EventSerializer


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    filterset_fields = ["category", "mode", "status"]
    search_fields = ["title", "description", "venue"]
    ordering_fields = ["start_date", "created_at", "registration_fee"]
    ordering = ["-start_date"]

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            permission_classes = [AllowAny]
        else:
            permission_classes = [IsAdminUser]
        return [permission() for permission in permission_classes]
