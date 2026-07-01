# Simple Django Login App

A minimal Django project with user registration, login, logout, and a protected home page.

## Setup

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then visit http://127.0.0.1:8000/

- `/register/` — create a new account
- `/login/` — log in
- `/` — protected home page (redirects to login if not authenticated)
- `/logout/` — log out
- `/admin/` — Django admin (create a superuser with `python manage.py createsuperuser`)

## Structure

- `mysite/` — project settings and root URL config
- `accounts/` — app with views, urls, and templates for auth
- `templates/base.html` — shared page layout/styling
