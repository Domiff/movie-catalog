# Movie Catalog API

An async **Django REST API** for managing a movie catalog. Built on **django-modern-rest** (dmr) with **msgspec**-powered validation and serialization, served over ASGI by **Daphne**.

## Features

- **Movies**: create, list, retrieve, update (full and partial), delete.
- **Fully async**: async controllers on top of Django's async ORM, no sync-to-async bridges.
- **Typed schemas**: msgspec `Struct` schemas with `*In` / `*Out` naming for request and response validation.
- **Repository layer**: all ORM queries isolated in a repository, controllers stay thin.
- **API docs**: auto-generated OpenAPI schema and **Swagger UI**.
- **Env-driven config**: settings split into focused modules, secrets loaded via django-environ.

## Tech stack

| Layer    | Technologies                                                        |
|----------|---------------------------------------------------------------------|
| API      | Django 6, django-modern-rest (msgspec), async controllers, Daphne (ASGI) |
| Database | PostgreSQL in production; SQLite when `DEBUG=True`                  |
| Config   | django-environ (`.env` file / environment variables)                |
| CORS     | django-cors-headers                                                 |
| Tooling  | Poetry, mypy (django-stubs), Black                                  |

## Application structure

```text
.
├── movie-catalog/
│   ├── manage.py
│   ├── core/                      # Django project (settings, routing, ASGI)
│   │   ├── asgi.py
│   │   ├── wsgi.py
│   │   ├── urls.py                # mounts /admin/ and movie routes
│   │   └── settings/
│   │       ├── env.py             # typed env vars declaration (django-environ)
│   │       ├── apps.py            # INSTALLED_APPS
│   │       ├── base.py            # core Django settings
│   │       ├── cors.py            # CORS configuration
│   │       └── database.py        # sqlite (DEBUG) / postgres switch
│   └── movie/                     # Movie catalog app
│       ├── migrations/
│       ├── admin.py
│       ├── models.py              # Movie model
│       ├── repository.py          # async ORM queries
│       ├── schemas.py             # msgspec In/Out schemas
│       ├── urls.py                # dmr Router + OpenAPI schema
│       └── views.py               # async dmr controllers
├── pyproject.toml
└── poetry.lock
```

## Requirements

- **Python 3.12+**
- **[Poetry](https://python-poetry.org/)** for dependency management
- **PostgreSQL** only for production-style runs (`DEBUG=False`)

## Configuration

Create a `.env` file next to `manage.py` (see `.env.example`; the file is gitignored — do not commit secrets):

| Variable                                                                                       | Purpose                                                        |
|------------------------------------------------------------------------------------------------|----------------------------------------------------------------|
| `SECRET_KEY`                                                                                   | Django secret key                                              |
| `DEBUG`                                                                                        | `True` for local dev (SQLite); `False` for production (Postgres) |
| `ALLOWED_HOSTS`                                                                                | Comma-separated list of allowed hosts                          |
| `DATABASE_NAME`, `DATABASE_USERNAME`, `DATABASE_PASSWORD`, `DATABASE_HOST`, `DATABASE_PORT`    | Postgres credentials, used only when `DEBUG=False`             |
| `CORS_ALLOWED_ORIGINS`                                                                         | Comma-separated list of allowed frontend origins               |
| `CORS_ALLOW_ALL_ORIGINS`                                                                       | `True` to allow any origin (dev only)                          |

Minimal local `.env`:

```env
DEBUG=True
SECRET_KEY=your-secret-key
CORS_ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```

## Local development

1. Install dependencies:
   ```bash
   poetry install
   ```

2. Apply migrations:
   ```bash
   cd movie-catalog
   poetry run python manage.py migrate
   ```

3. Start the API (Daphne is used automatically via the `daphne` app):
   ```bash
   poetry run python manage.py runserver
   ```

With `DEBUG=True` the project uses SQLite — no Postgres required.

## API overview

Base URL prefix: `/api/`.

| Method                | Path                | Description                    |
|-----------------------|---------------------|--------------------------------|
| `GET`                 | `/api/movies/`      | List all movies                |
| `POST`                | `/api/movies/`      | Create a movie                 |
| `GET`                 | `/api/movies/{id}/` | Retrieve a movie               |
| `PUT` / `PATCH`       | `/api/movies/{id}/` | Update a movie                 |
| `DELETE`              | `/api/movies/{id}/` | Delete a movie                 |

Request and response bodies are validated by msgspec schemas: `MovieIn` for input, `MovieOut` for output.

Interactive documentation:

- **OpenAPI schema**: `/docs/openapi.json/`
- **Swagger UI**: `/docs/swagger/`

Django admin: `/admin/`

CORS is preconfigured for Vite dev origins (`localhost:5173`); adjust `CORS_ALLOWED_ORIGINS` in `.env` if your frontend uses another URL.

## Development tooling

- **mypy** (with django-stubs): `poetry run mypy .`
- **Black**: `poetry run black .`
