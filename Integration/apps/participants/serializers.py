from rest_framework import serializers
from .models import Participant


class ParticipantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Participant
        fields = [
            "id",
            "full_name",
            "email",
            "phone",
            "gender",
            "college_name",
            "department",
            "academic_year",
            "city",
            "state",
            "profile_image",
            "is_verified",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "is_verified", "created_at", "updated_at"]

    def validate_email(self, value):
        return value.strip().lower()

    def validate_phone(self, value):
        cleaned = value.strip().replace(" ", "").replace("-", "")
        digits = cleaned.lstrip("+")
        if not digits.isdigit() or len(digits) < 10 or len(digits) > 15:
            raise serializers.ValidationError("Enter a valid phone number (10–15 digits).")
        return cleaned

    def validate_full_name(self, value):
        cleaned = value.strip()
        if len(cleaned) < 2:
            raise serializers.ValidationError("Please enter your full name.")
        return cleaned
