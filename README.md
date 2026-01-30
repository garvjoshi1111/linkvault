# linkvault

A self-hosted personal link page builder built with Django. Create a clean profile page with all your links, track clicks, and switch between light and dark themes — all managed through Django admin.

## Features

- Public profile page at `/<slug>/`
- Light and dark theme per profile
- Click tracking with referrer logging
- Link ordering via `order` field
- Full Django admin with inline link editor and click count column
- SQLite out of the box — no external database needed

## Setup

### 1. Clone and install

```bash
git clone <repo-url>
cd linkvault
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Edit .env — set a strong SECRET_KEY for production
```

### 3. Run migrations

```bash
python manage.py migrate
```

### 4. Create a superuser

```bash
python manage.py createsuperuser
```

### 5. Start the server

```bash
python manage.py runserver
```

## Usage

1. Go to `http://localhost:8000/admin/`
2. Create a **Profile** — set a slug (e.g. `garv`), display name, bio, and theme
3. Add **Links** inline — set title, URL, emoji, and order
4. Visit `http://localhost:8000/garv/` to see your public page

## Project Structure

```
linkvault/         — Django project config (settings, urls, wsgi)
links/
  models.py        — Profile, Link, LinkClick
  views.py         — profile view, click-tracking redirect
  urls.py          — URL patterns
  admin.py         — admin with inline links and click counts
  migrations/      — database migrations
  templates/links/
    profile.html   — public profile page (light + dark theme)
```

## Click Tracking

Every link click goes through `/go/<id>/` which logs a `LinkClick` record (timestamp + referrer) before redirecting. Click counts are visible in the Links admin list.
