from django.urls import path
from .views import CertificateVerifyView

urlpatterns = [
    path("<str:certificate_id>/", CertificateVerifyView.as_view(), name="certificate-verify"),
]
