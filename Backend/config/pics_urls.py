from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),

    # REST API Endpoints
    path("api/events/", include("apps.events.event_urls")),
    path("api/participants/", include("apps.participants.participant_urls")),
    path("api/registrations/", include("apps.registrations.registration_urls")),

    # Frontend HTML Pages (from UI-UX repo)
    path("", TemplateView.as_view(template_name="index.html"), name="home"),
    path("events/", TemplateView.as_view(template_name="events.html"), name="events"),
    path("register/", TemplateView.as_view(template_name="register.html"), name="register"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
