## User Service - FastAPI + PostgreSQL (Async)

**Stack**: FastAPI, async SQLAlchemy 2.x, PostgreSQL (asyncpg), Pydantic v2.

### Folder structure

- **app/main.py**: FastAPI application factory and ASGI app.
- **app/core/config.py**: Settings and async Postgres DSN.
- **app/db/session.py**: Async engine and session dependency.
- **app/db/base.py**: Declarative base for ORM models.
- **app/models/user.py**: `User` SQLAlchemy model.
- **app/schemas/user.py**: Pydantic schemas for input/output.
- **app/crud/user.py**: Async CRUD helpers for `User`.
- **app/api/v1/routes/users.py**: Versioned user CRUD routes.

### Setup

1. **Create and activate virtualenv (recommended)**

```bash
python -m venv .venv
source .venv/bin/activate
```

2. **Install dependencies**

```bash
pip install -r requirements.txt
```

3. **Configure PostgreSQL**

Update values in `app/core/config.py` (`POSTGRES_SERVER`, `POSTGRES_PORT`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`) or override via environment variables compatible with the `Settings` class.

Create the database manually, for example:

```bash
createdb user_service
```

4. **Create tables (one-time)**

You can create tables using a simple script:

```bash
python -c "import asyncio; from app.db.session import engine; from app.db.base import Base; async def main(): async with engine.begin() as conn: await conn.run_sync(Base.metadata.create_all); asyncio.run(main())"
```

Or wire this into a dedicated script/module as needed.

5. **Run the app**

```bash
uvicorn app.main:app --reload
```

### API endpoints (v1)

- **GET** `/api/v1/users/` – list users (query: `skip`, `limit`).
- **POST** `/api/v1/users/` – create user.
- **GET** `/api/v1/users/{user_id}` – get user by id.
- **PUT** `/api/v1/users/{user_id}` – update user.
- **DELETE** `/api/v1/users/{user_id}` – delete user.

All DB operations are implemented using `async` / `await` with async SQLAlchemy sessions.


Migration
1. ONLY created the migration file.
alembic revision --autogenerate -m "create rbac tables"

2. apply it to the database.
alembic upgrade head

3. Delete ALL migration files
alembic/versions/