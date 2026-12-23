from rest_framework import serializers
from .models import Certificate


class CertificateVerifySerializer(serializers.ModelSerializer):
    name = serializers.CharField(source="participant_name", read_only=True)
    valid = serializers.SerializerMethodField()

    class Meta:
        model = Certificate
        fields = [
            "valid",
            "status",
            "certificate_id",
            "name",
            "programme",
            "cohort",
            "issued_by",
            "issued_date",
        ]

    def get_valid(self, obj):
        return obj.status == "valid"
