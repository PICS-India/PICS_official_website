from decimal import Decimal
from django.db import transaction
from rest_framework import status, viewsets
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.events.models import Event
from apps.participants.models import Participant
from .models import Registration, generate_order_ref
from .serializers import CheckoutSerializer, RegistrationSerializer


class RegistrationViewSet(viewsets.ModelViewSet):
    """Admin management for registration records."""
    queryset = Registration.objects.select_related("participant", "event").all()
    serializer_class = RegistrationSerializer
    permission_classes = [IsAdminUser]
    filterset_fields = ["status", "payment_status", "event"]
    search_fields = ["order_ref", "participant__full_name", "participant__email", "event__title"]
    ordering_fields = ["created_at", "amount_paid", "seats"]
    ordering = ["-created_at"]


class CheckoutAPIView(APIView):
    """Public atomic checkout endpoint for one or more program registrations.

    Computes all pricing and discounts server-side inside a DB transaction.
    Free programs are immediately marked confirmed / not_required; paid programs
    start as pending until a payment gateway confirms them.
    """
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = CheckoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        p_data = serializer.validated_data["participant"]
        items = serializer.validated_data["items"]
        order_ref = generate_order_ref()

        with transaction.atomic():
            participant, created = Participant.objects.get_or_create(
                email=p_data["email"],
                defaults={
                    "full_name": p_data["full_name"],
                    "phone": p_data["phone"],
                    "college_name": p_data.get("college_name", ""),
                    "department": p_data.get("department", ""),
                    "academic_year": p_data.get("academic_year", "other"),
                    "city": p_data.get("city", ""),
                    "state": p_data.get("state", ""),
                },
            )
            if not created:
                participant.full_name = p_data["full_name"]
                participant.phone = p_data["phone"]
                for field in ("college_name", "department", "city", "state"):
                    if p_data.get(field):
                        setattr(participant, field, p_data[field])
                if p_data.get("academic_year"):
                    participant.academic_year = p_data["academic_year"]
                participant.save()

            created_regs = []
            total_amount = Decimal("0.00")
            total_savings = Decimal("0.00")

            for item in items:
                lookup = {"pk": item["event_id"]} if item.get("event_id") else {"code": item["event_code"]}
                event = Event.objects.select_for_update().filter(**lookup).first()
                if not event:
                    transaction.set_rollback(True)
                    return Response(
                        {"detail": f"Program not found ({lookup})."},
                        status=status.HTTP_404_NOT_FOUND,
                    )

                if not event.is_registration_open:
                    transaction.set_rollback(True)
                    return Response(
                        {"detail": f"Registration is currently closed for '{event.title}'."},
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                seats = item["seats"]
                if seats > event.seats_left:
                    transaction.set_rollback(True)
                    return Response(
                        {"detail": f"Only {event.seats_left} seat(s) left for '{event.title}'."},
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                if Registration.objects.filter(participant=participant, event=event).exists():
                    transaction.set_rollback(True)
                    return Response(
                        {"detail": f"This email is already registered for '{event.title}'."},
                        status=status.HTTP_409_CONFLICT,
                    )

                unit_price = event.final_price
                mrp_total = event.mrp * seats
                discount_saving = mrp_total - (unit_price * seats)
                group_discount = (
                    event.group_extra_off * seats
                    if (event.group_size and seats >= event.group_size and event.group_extra_off > 0)
                    else Decimal("0.00")
                )
                line_total = max(Decimal("0.00"), (unit_price * seats) - group_discount)
                is_free = line_total == 0

                reg = Registration.objects.create(
                    order_ref=order_ref,
                    participant=participant,
                    event=event,
                    seats=seats,
                    unit_price=unit_price,
                    group_discount=group_discount,
                    amount_paid=line_total,
                    status="confirmed" if is_free else "pending",
                    payment_status="not_required" if is_free else "pending",
                )
                created_regs.append({
                    "id": reg.id,
                    "event_code": event.code,
                    "event_title": event.title,
                    "seats": reg.seats,
                    "line_total": float(line_total),
                    "group_discount": float(group_discount),
                    "status": reg.status,
                    "payment_status": reg.payment_status,
                })
                total_amount += line_total
                total_savings += max(Decimal("0.00"), discount_saving + group_discount)

        return Response(
            {
                "order_ref": order_ref,
                "participant_name": participant.full_name,
                "participant_email": participant.email,
                "total_amount": float(total_amount),
                "total_savings": float(total_savings),
                "payment_required": total_amount > 0,
                "registrations": created_regs,
            },
            status=status.HTTP_201_CREATED,
        )
