# PICS Official Website — Integrated Full-Stack App

This folder (`Integration/`) is a **self-contained, launch-ready** package combining:
- The responsive frontend ([index.html](index.html), [styles.css](styles.css), [script.js](script.js)) with embedded `Plus Jakarta Sans` font and fallback offline preview data.
- A full Django + Django REST Framework backend (`config/`, `apps/`) with:
  - **SQLite by default** (zero database setup required) and **optional MySQL toggle** via `.env`
  - **Live Events / Programs API** (`/api/events/`) with seeded sample data & banner images
  - **Atomic Registration Checkout API** (`/api/registrations/checkout/`) computing prices & group discounts server-side
  - **Certificate Verification API** (`/api/certificates/<id>/`) backed by Django Admin
  - **Production-ready config** (WhiteNoise static serving, Gunicorn `Procfile`, throttling, health check `/api/health/`)

> Opening `index.html` directly in a browser still works as an offline preview. Running Django connects every live API feature.

---

## 1. Quick Local Launch (Windows PowerShell)

```powershell
cd Integration
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py makemigrations events participants registrations certificates
python manage.py migrate
python manage.py seed_pics
python manage.py createsuperuser
python manage.py runserver
```

Then open:
- **Website:** http://127.0.0.1:8000/
- **Programs & Checkout:** http://127.0.0.1:8000/#/programs
- **Django Admin:** http://127.0.0.1:8000/admin/
- **Health Check:** http://127.0.0.1:8000/api/health/
- **Demo Certificate ID:** `PICS-DEMO-0001`

### macOS / Linux

```bash
cd Integration
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py makemigrations events participants registrations certificates
python manage.py migrate
python manage.py seed_pics
python manage.py createsuperuser
python manage.py runserver
```

---

## 2. Optional: Switch to MySQL

1. Install `mysqlclient` (uncomment it in `requirements.txt` and run `pip install mysqlclient`).
2. Create the database using `database/mysql_schema.sql`.
3. Update `.env`:
   ```env
   DB_ENGINE=mysql
   DB_NAME=pics_database
   DB_USER=root
   DB_PASSWORD=your_real_password
   DB_HOST=localhost
   DB_PORT=3306
   ```
4. Run `python manage.py migrate` and `python manage.py seed_pics`.

---

## 3. API Endpoints

| Endpoint | Method | Access | Description |
| --- | --- | --- | --- |
| `/api/health/` | `GET` | Public | Server & database health status |
| `/api/events/` | `GET` | Public | List/filter/search programs & events |
| `/api/events/<id>/` | `GET` | Public | Event detail |
| `/api/events/` | `POST/PUT/PATCH/DELETE` | Admin | Manage events |
| `/api/participants/` | `POST` | Public | Create participant record |
| `/api/participants/` | `GET/PUT/PATCH/DELETE` | Admin | Manage participants |
| `/api/registrations/checkout/` | `POST` | Public | Atomic cart checkout (server-side pricing + group offers) |
| `/api/registrations/` | `GET/POST/PUT/PATCH/DELETE` | Admin | Manage registrations |
| `/api/certificates/<certificate_id>/` | `GET` | Public | Verify certificate ID (case-insensitive) |

---

## 4. Production Deployment Notes

1. Set a strong random `DJANGO_SECRET_KEY`, `DEBUG=False`, and your real domain in `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS`.
2. Run `python manage.py collectstatic --noinput` (served automatically via WhiteNoise).
3. Start with `Procfile` / Gunicorn:
   ```bash
   gunicorn config.wsgi:application --bind 0.0.0.0:$PORT --workers 2
   ```
4. Never commit `.env` or `db.sqlite3` (already listed in `.gitignore`).

---

## 5. Run Tests

```bash
python manage.py test
```
