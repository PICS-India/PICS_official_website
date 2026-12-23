from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import CheckoutAPIView, RegistrationViewSet

router = DefaultRouter()
router.register(r"", RegistrationViewSet, basename="pics-registrations")

urlpatterns = [
    path("checkout/", CheckoutAPIView.as_view(), name="registration-checkout"),
] + router.urls
