# Recipe Builder

A full-stack **Recipe Builder** web application built with **Django**, **MySQL**,
**Bootstrap 5**, and **vanilla JavaScript**. Supports complete CRUD (Create, Read,
Update, Delete) on recipes, with search, category/difficulty filters, sorting,
pagination, image upload with live preview, and a Django admin panel.

---

## 1. Tech Stack

| Layer     | Technology                          |
|-----------|--------------------------------------|
| Frontend  | HTML5, CSS3, Bootstrap 5, Vanilla JS |
| Backend   | Django 5                             |
| Database  | MySQL                                |
| Images    | Pillow (Django ImageField)           |

---

## 2. Folder Structure

```
recipe_builder/
├── manage.py
├── requirements.txt
├── .env.example
├── recipe_builder/            # Project config
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── recipes/                   # Main app
│   ├── models.py              # Recipe model
│   ├── forms.py                # RecipeForm (validation)
│   ├── views.py                # CRUD + search/filter/sort/pagination
│   ├── urls.py
│   ├── admin.py
│   ├── migrations/
│   └── templates/recipes/
│       ├── base.html
│       ├── home.html
│       ├── add_recipe.html
│       ├── edit_recipe.html
│       ├── view_recipe.html
│       ├── about.html
│       └── contact.html
├── static/
│   ├── css/style.css
│   ├── js/script.js
│   └── images/
└── media/                     # Uploaded recipe images (runtime)
```

---

## 3. Step-by-Step Setup

### Step 1 — Install prerequisites
- Python 3.10+
- MySQL Server 8.x running locally (or remotely)
- `pip` and `venv`

### Step 2 — Create & activate a virtual environment
```bash
cd recipe_builder
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```
> `mysqlclient` requires MySQL's development headers.
> - Ubuntu/Debian: `sudo apt-get install default-libmysqlclient-dev build-essential pkg-config`
> - macOS (Homebrew): `brew install mysql-client pkg-config`
> - Windows: install the "MySQL Connector C" or use `pip install mysqlclient` with prebuilt wheels.

### Step 4 — Configure environment variables
```bash
cp .env.example .env
```
Edit `.env` and set your real `SECRET_KEY` and MySQL credentials.

### Step 5 — Create the MySQL database
```sql
CREATE DATABASE recipe_builder_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'recipe_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON recipe_builder_db.* TO 'recipe_user'@'localhost';
FLUSH PRIVILEGES;
```
Update `DB_NAME`, `DB_USER`, `DB_PASSWORD` in `.env` to match.

### Step 6 — Run migrations
```bash
python manage.py migrate
```
This creates the `recipes_recipe` table (and Django's built-in auth/admin tables).

### Step 7 — Create a superuser (for the admin panel)
```bash
python manage.py createsuperuser
```

### Step 8 — Run the development server
```bash
python manage.py runserver
```
Visit:
- App: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

---

## 4. Feature Overview

- **Home Page** — responsive recipe cards (image, name, category, cooking time,
  difficulty, short description), search bar, category filter, sort (Latest /
  Oldest / Cooking Time), and pagination (6 per page, configurable via
  `RECIPES_PER_PAGE` in `settings.py`).
- **Add Recipe** — Bootstrap form with server-side validation (`forms.py`) and
  a live image preview powered by vanilla JS (`FileReader` API).
- **View Recipe** — large image, full ingredient list, numbered preparation
  steps, and quick facts (category, time, difficulty, servings, created date).
- **Edit Recipe** — same form pre-filled with existing data; image is optional
  on update (keeps the current image if left blank).
- **Delete Recipe** — Bootstrap modal confirmation before a `POST` request
  deletes the record.
- **Admin Panel** — full CRUD via Django's built-in admin at `/admin/`, with
  search, filters, and organized fieldsets.

---

## 5. How Search / Filter / Sort Work

All three are implemented as `GET` query parameters handled in
`recipes/views.py::home`:

| Parameter    | Example                          | Behavior                                    |
|--------------|-----------------------------------|----------------------------------------------|
| `q`          | `?q=pasta`                        | Matches recipe name, ingredients, category   |
| `category`   | `?category=dessert`               | Exact match on category                      |
| `difficulty` | `?difficulty=easy`                | Exact match on difficulty                     |
| `sort`       | `?sort=cooking_time`              | `latest` (default), `oldest`, `cooking_time`  |
| `page`       | `?page=2`                         | Pagination (Django `Paginator`)               |

Filters combine (AND logic) and persist across pagination links.

---

## 6. Notes on Production Readiness

Before deploying to production, you should additionally:
- Set `DEBUG=False` and configure `ALLOWED_HOSTS` properly in `.env`.
- Serve static/media files via a proper web server (Nginx) or a storage
  backend (e.g. AWS S3) instead of Django's dev server.
- Set a strong, unique `SECRET_KEY` and never commit `.env` to version control.
- Add HTTPS, `SECURE_*` settings, and a process manager (Gunicorn + systemd
  or Docker).
- Consider adding automated tests (`python manage.py test`) — a good next
  step is unit tests for `RecipeForm` validation and the search/filter views.

---

## 7. Quick Command Reference

```bash
# Create a new migration after model changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Collect static files (for production)
python manage.py collectstatic

# Run the dev server
python manage.py runserver
```
