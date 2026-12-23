"""URL configuration for the integrated PICS website."""
import mimetypes
from pathlib import Path

from django.conf import settings
from django.contrib import admin
from django.db import connection
from django.http import FileResponse, Http404, JsonResponse
from django.urls import include, path, re_path
from django.views.static import serve

# Strict allow-list of root frontend assets so backend files are never exposed.
FRONTEND_ASSETS = {
    "styles.css": "text/css; charset=utf-8",
    "script.js": "application/javascript; charset=utf-8",
}


def serve_index(request):
    index_path = Path(settings.BASE_DIR) / "index.html"
    if not index_path.is_file():
        raise Http404("index.html not found.")
    return FileResponse(open(index_path, "rb"), content_type="text/html; charset=utf-8")


def serve_frontend_asset(request, filename):
    if filename not in FRONTEND_ASSETS:
        raise Http404("Asset not found.")
    asset_path = Path(settings.BASE_DIR) / filename
    if not asset_path.is_file():
        raise Http404("Asset not found.")
    content_type = FRONTEND_ASSETS[filename] or mimetypes.guess_type(str(asset_path))[0]
    response = FileResponse(open(asset_path, "rb"), content_type=content_type)
    response["Cache-Control"] = "no-cache" if settings.DEBUG else "public, max-age=3600"
    return response


def health_check(request):
    try:
        connection.ensure_connection()
        db_status = "ok"
    except Exception:
        return JsonResponse({"status": "error", "database": "unavailable"}, status=503)
    return JsonResponse({"status": "ok", "database": db_status})


admin.site.site_header = "PICS Administration"
admin.site.site_title = "PICS Admin"
admin.site.index_title = "Policy Impact Challenge Series — Management Portal"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", health_check, name="api-health"),
    path("api/events/", include("apps.events.urls")),
    path("api/participants/", include("apps.participants.urls")),
    path("api/registrations/", include("apps.registrations.urls")),
    path("api/certificates/", include("apps.certificates.urls")),
    # Root frontend files (exact allow-list)
    path("", serve_index, name="home"),
    path("index.html", serve_index, name="home-index"),
    path("styles.css", serve_frontend_asset, {"filename": "styles.css"}, name="frontend-css"),
    path("script.js", serve_frontend_asset, {"filename": "script.js"}, name="frontend-js"),
    # Uploaded / seeded event banner images
    re_path(r"^media/(?P<path>.*)$", serve, {"document_root": settings.MEDIA_ROOT}),
]
