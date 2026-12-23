from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAdminUser
from .models import Event
from .serializers import EventSerializer


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    filterset_fields = ["category", "mode", "status", "level", "bestseller"]
    search_fields = ["title", "description", "venue", "partner", "category"]
    ordering_fields = ["start_date", "created_at", "mrp", "popularity"]
    ordering = ["-popularity", "start_date"]

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            permission_classes = [AllowAny]
        else:
            permission_classes = [IsAdminUser]
        return [permission() for permission in permission_classes]
