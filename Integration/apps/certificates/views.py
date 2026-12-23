from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Certificate
from .serializers import CertificateVerifySerializer


class CertificateVerifyView(APIView):
    """Public read-only endpoint to verify a PICS certificate by ID."""
    permission_classes = [AllowAny]

    def get(self, request, certificate_id):
        cleaned_id = certificate_id.strip().upper()
        if not cleaned_id:
            return Response(
                {"valid": False, "detail": "Certificate ID is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        cert = Certificate.objects.filter(certificate_id=cleaned_id).first()
        if not cert:
            return Response(
                {"valid": False, "detail": f"No certificate found with ID '{cleaned_id}'."},
                status=status.HTTP_404_NOT_FOUND,
            )

        return Response(CertificateVerifySerializer(cert).data, status=status.HTTP_200_OK)
