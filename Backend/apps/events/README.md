# Events App (`apps.events`)

Manages PICS India events, workshops, hackathons, schedules, capacity limits, and registration fees.

## Folder Structure

```text
apps/events/
├── __init__.py
├── event_config.py        # Custom AppConfig registering event_models & event_admin
├── event_models.py        # Event database model (table: pics_events)
├── event_admin.py         # Django Admin panel configuration
├── event_serializers.py   # DRF ModelSerializer with auto-slug handling
├── event_views.py         # EventViewSet (Public read, Admin write)
├── event_urls.py          # DRF DefaultRouter URL definitions
└── README.md
