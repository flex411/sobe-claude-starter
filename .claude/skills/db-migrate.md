# Database Migration with Alembic

When the user asks to run a migration, add a database field, or change the schema, follow this process:

## Steps

1. **Check if Alembic is initialized**:
   - Look for an `alembic/` directory and `alembic.ini` in the project root
   - If not present, initialize it:

2. **Initialize Alembic** (first time only):
   - Run `alembic init alembic`
   - Update `alembic.ini`: set `sqlalchemy.url` to empty (we'll use env var)
   - Update `alembic/env.py` for async SQLAlchemy:
     - Import the app's `Base` and set `target_metadata = Base.metadata`
     - Import all models so metadata sees them
     - Configure to read `DATABASE_URL` from environment
     - Use `run_async_migrations()` pattern for async engine
   - Ensure all models are imported in `src/models/__init__.py`

3. **Make the model changes** the user requested:
   - Add/remove/modify columns in the model file
   - Update `src/models/__init__.py` if adding a new model

4. **Generate the migration**:
   - Run `alembic revision --autogenerate -m "description of change"`
   - Read the generated migration file and show it to the user
   - Explain what it will do in plain language

5. **Review the migration**:
   - Check that the upgrade and downgrade functions look correct
   - Watch for common issues:
     - Nullable columns that should have defaults
     - Data loss from column drops (warn the user)
     - Index creation on large tables

6. **Apply the migration**:
   - Run `alembic upgrade head`
   - Verify it succeeded

7. **Update `.env.example`** if any new env vars were added

## Common Issues

### "Target database is not up to date"
- Run `alembic stamp head` to mark current state, then retry

### "Multiple heads detected"
- Run `alembic merge heads -m "merge migrations"` to create a merge migration

### "Can't autogenerate — no changes detected"
- Make sure all models are imported in `src/models/__init__.py`
- Check that `target_metadata` is set to `Base.metadata` in `env.py`

### Need to undo a migration
- Run `alembic downgrade -1` to go back one step

## Async env.py Pattern

```python
from src.models.base import Base
from src.models import *  # noqa: F401,F403 — ensure all models loaded

target_metadata = Base.metadata

def run_migrations_online():
    from src.config import settings
    connectable = create_async_engine(settings.database_url)
    # ... async migration runner
```
