# Participants App (`apps.participants`)

Stores and validates student/participant profile records across PICS India events.

## Folder Structure

```text
apps/participants/
├── __init__.py
├── participant_config.py        # Custom AppConfig registering participant_models & participant_admin
├── participant_models.py        # Participant database model (table: pics_participants)
├── participant_admin.py         # Django Admin panel with inline verification toggle
├── participant_serializers.py   # DRF ModelSerializer with phone & name validation
├── participant_views.py         # ParticipantViewSet (Public create, Admin manage)
├── participant_urls.py          # DRF DefaultRouter URL definitions
├── participant_tests.py         # Unit tests for Participant model
└── README.md
