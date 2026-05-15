# PyTrack

A task management REST API built as a Python upskilling project for Rails engineers.

**Stack:** Python 3.12 · FastAPI · SQLAlchemy · Alembic · Pydantic v2 · pytest · Poetry

---

## Getting started

```bash
poetry install
cp .env.example .env
poetry run alembic upgrade head
poetry run pytest
```

---

## Running the API

```bash
poetry run uvicorn pytrack.api.app:app --reload
```

---

## Running migrations

```bash
# Generate a migration after changing a model
poetry run alembic revision --autogenerate -m "describe the change"

# Apply all pending migrations
poetry run alembic upgrade head

# Roll back one migration
poetry run alembic downgrade -1
```

> **Always open the generated migration file and verify its `upgrade()` body before
> running `upgrade head`.** Alembic's autogenerate can silently produce `pass` — particularly
> with SQLite and enum types — meaning no schema change is applied even though Alembic
> records the migration as run. Tests won't catch this because they use `Base.metadata.create_all()`
> which bypasses migrations entirely.

---

## Project structure

```
src/pytrack/
├── api/          # FastAPI app, routes, API schemas
├── database/     # SQLAlchemy models, session, Alembic base
├── models/       # Domain models (pure Python, no DB)
├── repository/   # Database access layer
├── schemas/      # Pydantic schemas (domain-level)
├── service/      # Business logic layer
└── config.py     # Environment configuration (Pydantic Settings)

tests/
├── api/          # HTTP-level tests via TestClient
├── database/     # SQLAlchemy model tests
├── models/       # Domain model tests
├── repository/   # Repository tests
├── schemas/      # Pydantic schema tests
├── service/      # Service layer tests
└── conftest.py   # Shared session fixture
```
