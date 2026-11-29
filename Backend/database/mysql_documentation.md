# PICS Official Website — MySQL Database Documentation

## 1. Database Configuration

* **Database Name:** `pics_database`
* **Engine:** MySQL (`django.db.backends.mysql`)
* **Character Set:** `utf8mb4`
* **Collation:** `utf8mb4_unicode_ci`
* **Time Zone:** `Asia/Kolkata` (`+05:30`)

## 2. Active Database Tables

Django migrations automatically create and manage the following application tables inside `pics_database`:

1. **`pics_events`** (`apps.events`) — Stores event details, schedules, venues, capacities, and fees.
2. **`pics_participants`** (`apps.participants`) — Stores participant profiles, academic details, and verification status.
3. **`pics_registrations`** (`apps.registrations`) — Links participants to events with a unique constraint on `(participant_id, event_id)`.
4. **Django System Tables** — `auth_user`, `django_migrations`, `django_session`, `django_admin_log`, etc.

*(Future modules: `accounts` and `payments` will be added in upcoming milestones.)*

## 3. Initial Database Setup

1. Open MySQL Workbench or the MySQL Command Line Client:
   ```sql
   SOURCE backend/database/mysql_schema.sql;
