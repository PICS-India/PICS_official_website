from rest_framework import serializers
from apps.participants.serializers import ParticipantSerializer
from .models import Registration


class RegistrationSerializer(serializers.ModelSerializer):
    participant_name = serializers.CharField(source="participant.full_name", read_only=True)
    event_title = serializers.CharField(source="event.title", read_only=True)

    class Meta:
        model = Registration
        fields = [
            "id",
            "order_ref",
            "participant",
            "participant_name",
            "event",
            "event_title",
            "seats",
            "unit_price",
            "group_discount",
            "amount_paid",
            "status",
            "payment_status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "order_ref",
            "unit_price",
            "group_discount",
            "amount_paid",
            "status",
            "payment_status",
            "created_at",
            "updated_at",
        ]


class CheckoutItemSerializer(serializers.Serializer):
    event_id = serializers.IntegerField(required=False)
    event_code = serializers.SlugField(required=False)
    seats = serializers.IntegerField(min_value=1, max_value=10, default=1)

    def validate(self, attrs):
        if not attrs.get("event_id") and not attrs.get("event_code"):
            raise serializers.ValidationError("Each item must include event_id or event_code.")
        return attrs


class CheckoutParticipantInputSerializer(serializers.Serializer):
    full_name = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    phone = serializers.CharField(max_length=18)
    college_name = serializers.CharField(max_length=200, required=False, allow_blank=True, default="")
    department = serializers.CharField(max_length=120, required=False, allow_blank=True, default="")
    academic_year = serializers.ChoiceField(
        choices=["first", "second", "third", "fourth", "working", "other"],
        required=False,
        default="other",
    )
    city = serializers.CharField(max_length=100, required=False, allow_blank=True, default="")
    state = serializers.CharField(max_length=100, required=False, allow_blank=True, default="")

    def validate_full_name(self, value):
        return ParticipantSerializer().validate_full_name(value)

    def validate_email(self, value):
        return value.strip().lower()

    def validate_phone(self, value):
        return ParticipantSerializer().validate_phone(value)


class CheckoutSerializer(serializers.Serializer):
    participant = CheckoutParticipantInputSerializer()
    items = CheckoutItemSerializer(many=True, allow_empty=False)
