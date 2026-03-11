# Create New API Endpoint

When the user asks to create a new API endpoint, follow this pattern:

## Steps

1. **Clarify requirements** — Ask what the endpoint should do, what HTTP method, and what data it accepts/returns

2. **Create the model** (if new data is needed) in `src/models/` following existing patterns:
   - Use SQLAlchemy mapped_column style
   - Include TimestampMixin
   - Add relationships as needed

3. **Create the CRUD module** in `src/crud/`:
   - Async functions for all database operations
   - Use parameterized queries via SQLAlchemy

4. **Create the route** in `src/api/`:
   - Use FastAPI dependency injection for database sessions
   - Add proper type hints and response models
   - Include docstring describing the endpoint
   - If the endpoint calls external APIs, make timeout configurable via env var

5. **Register the router** in `src/main.py`

6. **Create a migration** if schema changed:
   - Use alembic to auto-generate
   - Review the generated migration before applying

7. **Write a test** in `tests/`:
   - At minimum a smoke test (endpoint returns expected status code)
   - Test with valid and invalid input

8. **Update `.env.example`** if any new env vars were added
