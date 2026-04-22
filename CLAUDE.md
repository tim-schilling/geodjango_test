# geodjango_test

Minimal Django app for testing the Django Debug Toolbar with GeoDjango/PostGIS.

## Setup

```bash
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

PostGIS via Docker:
```bash
docker run -d --name postgis -e POSTGRES_PASSWORD=postgres -e POSTGRES_DB=geodjango -p 5433:5432 postgis/postgis:17-3.5
```

## Structure

- `proj/` — single Django app that doubles as the project package
- `proj/models.py` — `Location` model with a `PointField`
- `proj/views.py` — seeds 3 locations on first load, annotates with `Distance()` to trigger GeoDjango spatial SQL
- `proj/urls.py` — `/` → index view, `/__debug__/` → debug toolbar

## Key details

- Debug toolbar is installed as an editable local dependency from `../debug_toolbar/` (see `pyproject.toml` `[tool.uv.sources]`)
- DB engine: `django.contrib.gis.db.backends.postgis`; credentials are `postgres/postgres`, db `geodjango`, localhost:5433
- `INTERNAL_IPS = ['127.0.0.1']` is required for the toolbar to render
- Requires system libs: `libgdal-dev`, `libgeos-dev`, `libproj-dev`
