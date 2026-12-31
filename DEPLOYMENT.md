# Timetable Deployment & Setup Guide (`AddstafInallottedpage`)

Complete guide for running this Django project on **Vercel**, **AWS EC2 / local Linux**, and **Supabase PostgreSQL**.

> **Security notice:** Because `varunpnair92/timetable` is a **public** GitHub repository, never commit real passwords, `.env` files, `SECRET_KEY` values, or database backup JSON/SQL dumps. Store all secrets in **Vercel Environment Variables** and local gitignored **`.env`** files.

---

## 1. Architecture Overview

- **Application branch:** `AddstafInallottedpage` (note: this branch has an unrelated commit history from `main`)
- **Database:** Supabase PostgreSQL via the **IPv4 Session Pooler**
  - Host: `aws-1-eu-west-1.pooler.supabase.com`
  - Port: `5432`
  - Database: `postgres`
  - User: `postgres.pttbftkkdxfmjyngfxmy`
  - SSL: `sslmode=require`
- **Hosting:**
  - **Vercel:** `https://timetable-nine-pi.vercel.app` (native zero-config Django runtime on Fluid compute)
  - **AWS EC2 / Local:** `/home/varun/timetable` using `/home/varun/pscapp` Python virtualenv (reads `.env` automatically)

Both Vercel and AWS connect to the **same Supabase database**, so migrations and data changes run from your terminal appear on Vercel immediately.

---

## 2. Vercel Configuration Files

| File | Purpose |
| --- | --- |
| `vercel.json` | Selects Vercel's native `"django"` framework preset (`manage.py` → `fisatlab.wsgi:application`). |
| `.python-version` | Pins Python to `3.12` on Vercel. |
| `requirements.txt` | Runtime dependencies (`Django`, `XlsxWriter`, `Pillow`, `requests`, `psycopg2-binary`, `social-auth-app-django`, `django-cors-headers`). Uses stdlib `urllib.parse` — no `dj-database-url` needed. |
| `fisatlab/settings.py` | Auto-loads local `.env` / `.env.local`, reads env vars for security/hosts/CSRF/OAuth/database, configures `STATIC_ROOT = BASE_DIR / 'staticfiles'`, and defaults to the Supabase IPv4 Session Pooler. Previous `13.61.176.252` DB config is kept commented out. |
| `.env.example` | Reference template listing available environment variables (**not** loaded by Django). |
| `.gitignore` | Ignores `.vercel/`, `.env`, `.env.*` (except `.env.example`), `__pycache__/`, `.venv/`, `staticfiles/`, and `db.sqlite3`. |

> **Note:** Root `wsgi.py` is kept only for legacy Apache `mod_wsgi`. Vercel uses `fisatlab/wsgi.py` via `WSGI_APPLICATION`.

---

## 3. Environment Variables Reference

| Variable | Required | Description |
| --- | --- | --- |
| `DB_PASSWORD` | Yes (unless using `DATABASE_URL`) | Supabase database password. No URL-encoding needed when using `DB_PASSWORD`. |
| `SECRET_KEY` | Yes in production | Strong random Django secret key. Generate with: `python3 -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"` |
| `DATABASE_URL` | Optional | Full PostgreSQL URI (overrides `DB_HOST` / `DB_USER` / `DB_PASSWORD` / etc.). Parsed with stdlib `urllib.parse`. `POSTGRES_URL` is also accepted. |
| `DB_SCHEMA` | Optional | Set to `timetableweb` if your tables live in the `timetableweb` schema. Leave unset for `public`. |
| `DEBUG` | Optional | Defaults to `False` when `VERCEL` is set, and `True` locally. Set `DEBUG=False` in `.env` on AWS production too. |
| `ALLOWED_HOSTS` | Optional | Comma-separated extra hosts (custom domains). `.vercel.app`, `localhost`, `127.0.0.1`, `13.61.176.252`, `VERCEL_URL`, and `VERCEL_PROJECT_PRODUCTION_URL` are already included. |
| `CSRF_TRUSTED_ORIGINS` | Optional | Comma-separated extra origins including `https://`. `https://*.vercel.app` and `http://13.61.176.252:7777` are already included. |
| `SOCIAL_AUTH_GOOGLE_OAUTH2_KEY` | Optional | Google OAuth2 client ID (for `social_django`). |
| `SOCIAL_AUTH_GOOGLE_OAUTH2_SECRET` | Optional | Google OAuth2 client secret. |

---

## 4. Vercel Setup

### Select Production Branch
1. Open **Vercel Dashboard → `timetable` → Settings → Environments → Production**.
2. Confirm **Branch** is set to `AddstafInallottedpage`.

### Add Environment Variables
In Vercel's sidebar, **Environment Variables** lives inside **Settings → Environments → Production** (not directly under `Settings`):

1. Go to `https://vercel.com/vpn-0f5c/timetable/settings/environments/production`
   *(or click **`< Settings`** → **Environment Variables**, or use `https://vercel.com/vpn-0f5c/timetable/settings/environment-variables`)*.
2. Under **Environment Variables**, click the **`Project`** tab (not **`Shared`**).
3. Click **Add Environment Variable** and add:
   - `DB_PASSWORD` = `<your-supabase-password>`
   - `SECRET_KEY` = `<random-secret-key>`
   - `DB_SCHEMA` = `timetableweb` *(only if using that schema; omit for `public`)*
   - *(Optional)* `SOCIAL_AUTH_GOOGLE_OAUTH2_KEY` and `SOCIAL_AUTH_GOOGLE_OAUTH2_SECRET`
4. Select **Production** (and **Preview** if desired) and click **Save**.
5. Go to **Deployments → `⋯` on latest deployment → Redeploy**.
   *(Vercel only applies environment variable changes to **new** deployments.)*

### Optional: Run Migrations During Vercel Builds
Vercel does not have an interactive SSH shell. To run migrations automatically on production deploys only:
1. Go to **Settings → Build and Deployment**.
2. Enable **Override** for **Build Command** and set:
   ```bash
   if [ "$VERCEL_ENV" = "production" ]; then python3 manage.py migrate --noinput; fi
   ```
3. Save and **Redeploy**.

*(If a custom Build Command fails with missing Python modules, prefix it with `pip install -r requirements.txt && ` or run migrations from your terminal instead. Do **not** put `loaddata` or `createsuperuser` in Build Command.)*

---

## 5. Supabase Database Setup

### Use the IPv4 Session Pooler (Important)
Supabase's direct host (`db.<project-ref>.supabase.co:5432`) is **IPv6-only** on standard/free tiers, which causes `Network is unreachable` on IPv4-only machines and Vercel serverless functions.

Use the **Session Pooler** from **Supabase Dashboard → Connect → Connection string → URI → Method: Session pooler**:
- Host: `aws-1-eu-west-1.pooler.supabase.com`
- Port: `5432`
- User: `postgres.pttbftkkdxfmjyngfxmy`
- SSL: `?sslmode=require`

*(If constructing a full `DATABASE_URL`, URL-encode special characters in the password: `*` → `%2A`, `@` → `%40`, `#` → `%23`, `%` → `%25`, `?` → `%3F`.)*

### Optional: Create the `timetableweb` Schema
If you want tables in `timetableweb` instead of `public`, run in **Supabase → SQL Editor**:
```sql
CREATE SCHEMA IF NOT EXISTS timetableweb;
```
and set `DB_SCHEMA=timetableweb` in `.env` and Vercel.

### Unmanaged Table: `timetable.lab_allotment`
In `fisat/models.py`, `LabAllotment` uses `managed = False` and `db_table = '"timetable"."lab_allotment"'`, so `migrate` will **not** create it. To create it in **Supabase → SQL Editor**:

```sql
CREATE SCHEMA IF NOT EXISTS timetable;

CREATE TABLE IF NOT EXISTS timetable.lab_allotment (
    id SERIAL PRIMARY KEY,
    lab_name VARCHAR(50) NOT NULL,
    day_allotted VARCHAR(10) NOT NULL DEFAULT '',
    hours_allotted VARCHAR(50) NOT NULL,
    subject_name VARCHAR(100) NOT NULL,
    class_name VARCHAR(100) NOT NULL,
    start_date VARCHAR(100) NOT NULL,
    end_date VARCHAR(100) NOT NULL,
    external VARCHAR(10) NOT NULL DEFAULT 'external',
    skip_telegram BOOLEAN NOT NULL DEFAULT FALSE
);
```

---

## 6. Local / AWS EC2 Setup

### 1. Pull latest code
```bash
cd ~/timetable
git checkout AddstafInallottedpage
git pull origin AddstafInallottedpage
```

### 2. Create `.env` (permanent across terminal sessions)
`fisatlab/settings.py` automatically loads `.env` and `.env.local` using Python's stdlib (`os.environ.setdefault`, so real/Vercel env vars always take precedence).

```bash
nano .env
```
Add (use single quotes around the password):
```text
DB_PASSWORD='your-supabase-password'
# Uncomment if using the timetableweb schema instead of public:
# DB_SCHEMA=timetableweb
# Recommended on AWS production:
# DEBUG=False
```
Save in `nano`: **`Ctrl + O`**, **`Enter`**, **`Ctrl + X`**.

Verify the file exists and Django reads it:
```bash
ls -la .env
python3 -c "import os; os.environ['DJANGO_SETTINGS_MODULE']='fisatlab.settings'; import django; django.setup(); from django.conf import settings; print('PW SET:', bool(settings.DATABASES['default']['PASSWORD']), 'HOST:', settings.DATABASES['default']['HOST'])"
```
Expected output:
```text
PW SET: True HOST: aws-1-eu-west-1.pooler.supabase.com
```

### 3. Run Migrations & Create Admin User
```bash
python3 manage.py migrate
python3 manage.py createsuperuser   # optional
```

### 4. Restart the Running Server (AWS EC2)
Whenever you change `.env` or `settings.py`, restart the web server process:
- Check what is running:
  ```bash
  ps aux | grep -E "gunicorn|runserver|apache|nginx"
  ```
- For a `systemd` service:
  ```bash
  sudo systemctl restart <service-name>
  ```
- For `runserver`: press `Ctrl + C` in its terminal/tmux/screen session, then start it again.

---

## 7. Backup & Restore Guide

### Export from the Old Database (`13.61.176.252`)
1. Temporarily point `settings.py` to the old DB (or override with `DATABASE_URL` / `DB_HOST` / `DB_USER` / `DB_PASSWORD` / `DB_NAME` / `DB_SCHEMA`).
2. Dump as Django JSON (recommended for moving into Supabase):
   ```bash
   python3 manage.py dumpdata --natural-foreign --natural-primary \
     --exclude contenttypes --exclude auth.permission --exclude admin.logentry \
     --indent 2 > backup_timetable.json
   ```
   Or dump as PostgreSQL SQL:
   ```bash
   pg_dump -h 13.61.176.252 -U psc -d pscdb -n timetableweb --no-owner --no-privileges -f backup_timetableweb.sql
   ```

### Clean & Restore an Existing JSON Backup into Supabase
If your JSON dump includes `contenttypes`, `auth.permission`, or `admin.logentry` (or you want to skip `fisat.laballotment`):

```bash
python3 -c "
import json
data = json.load(open('timtabledec2026.json'))
skip = {'contenttypes.contenttype', 'auth.permission', 'admin.logentry', 'fisat.laballotment'}
clean = [o for o in data if o.get('model') not in skip]
print(f'Original: {len(data)}, Clean: {len(clean)}')
json.dump(clean, open('timtabledec2026_clean.json', 'w'))
"

python3 manage.py loaddata timtabledec2026_clean.json
```

*(Remove `'fisat.laballotment'` from `skip` if you created `timetable.lab_allotment` first. Do **not** commit backup JSON/SQL files to Git.)*

### Reset PostgreSQL Sequences (if inserts fail with duplicate ID)
After `loaddata`, if creating new records reports a primary key conflict, run:
```bash
python3 manage.py sqlsequencereset fisat
```
and execute the printed SQL against Supabase (or use your existing `reset_sequences.py` after checking it points at the right schema).

---

## 8. Troubleshooting

| Error | Cause | Fix |
| --- | --- | --- |
| `ModuleNotFoundError: No module named 'dj_database_url'` | Older commit or missing package | Pull `AddstafInallottedpage` (`d0c40e1`+) — `dj-database-url` was replaced with stdlib `urllib.parse`. |
| `connection to server at "db.*.supabase.co" ... Network is unreachable` | Direct Supabase host is IPv6-only | Use the IPv4 Session Pooler host `aws-1-eu-west-1.pooler.supabase.com` and user `postgres.pttbftkkdxfmjyngfxmy`. |
| `fe_sendauth: no password supplied` | `DB_PASSWORD` not loaded in shell / server / Vercel | Create `.env` locally and restart the server; add `DB_PASSWORD` in Vercel and **Redeploy**. |
| `duplicate key value violates unique constraint "django_content_type_app_label_model_76bd3d3b_uniq"` | Backup JSON includes `contenttypes` already created by `migrate` | Strip `contenttypes.contenttype`, `auth.permission`, and `admin.logentry` from the JSON before `loaddata`. |
| `relation "timetable.lab_allotment" does not exist` | `LabAllotment` is `managed = False` | Create `timetable.lab_allotment` using the SQL in Section 5, or skip `fisat.laballotment` when running `loaddata`. |
| Can't find Environment Variables in Vercel | New Vercel Settings sidebar layout | Go to `Settings → Environments → Production → Environment Variables → Project tab`, or open `/settings/environment-variables` directly. |

---

## 9. Known Limitations & Maintenance Notes

- **Missing migration (`0012`):** `AddstafInallottedpage` has unmigrated model changes (`DocumentCategory`, `Document`, `DummyTimetableEntry`, `SubjectEntry.allow_split_allotment`, `TimetableEntry.allotted_hours`, `Semester.layout_type`). Run `python3 manage.py makemigrations` + `migrate` and commit the generated migration if starting from a completely fresh database.
- **Read-only filesystem on Vercel:**
  - `edit_staff_config` in `fisat/views.py` writes to `fisat/config/staff_config.json`, which does not persist on Vercel serverless functions.
  - Uploaded media stored in `MEDIA_ROOT` is ephemeral on Vercel; use external object storage (e.g. Vercel Blob or S3) for persistent uploads.
- **LibreOffice PDF export:** `libreoffice` / `soffice` is not installed on Vercel; the app falls back to its A3 print view.
- **Password hygiene:** Rotate any database password that was ever shared in chat or committed to Git (including the old `13.61.176.252` credentials in Git history if that server remains active).
