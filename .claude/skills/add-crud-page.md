# Build a CRUD Page

When the user asks to build a page to manage data (e.g., "build a page to manage employees", "I need to track projects", "create a page for invoices"), follow this process:

## Steps

1. **Gather requirements** — Ask:
   - What entity are you managing? (e.g., employees, projects, tickets)
   - What fields does each item have? (e.g., name, email, status, due date)
   - Any dropdowns or predefined options? (e.g., status: draft/active/archived)
   - Do you need search or filtering?

2. **Create the model** in `src/models/`:
   - Use SQLAlchemy `mapped_column` style with `Base` and `TimestampMixin`
   - UUID primary key (inherited from Base)
   - Match field types: `String` for text, `Text` for long text, `Integer` for numbers, `Date`/`DateTime` for dates
   - Add import to `src/models/__init__.py`

3. **Create the CRUD module** in `src/crud/`:
   - `get_all(db)` — list all, ordered by `updated_at` desc
   - `get_by_id(db, id)` — single item or None
   - `create(db, **fields)` — create and return
   - `update(db, id, **fields)` — update and return, or None
   - `delete(db, id)` — delete, return True/False
   - All functions must be async

4. **Create the API routes** in `src/api/`:
   - `GET /api/{entity}/` — list all (JSON)
   - `POST /api/{entity}/` — create (JSON, 201)
   - `GET /api/{entity}/{id}` — get one (JSON, 404 if missing)
   - `PUT /api/{entity}/{id}` — update (JSON, 404 if missing)
   - `DELETE /api/{entity}/{id}` — delete (204, 404 if missing)
   - Use Pydantic models for request/response validation

5. **Create the web routes** in `src/web/`:
   - `GET /{entity}` — list page
   - `GET /{entity}/rows` — HTMX partial (table rows only)
   - `GET /{entity}/new` — new form
   - `POST /{entity}/new` — handle create with validation
   - `GET /{entity}/{id}/edit` — edit form
   - `POST /{entity}/{id}/edit` — handle update with validation
   - `DELETE /{entity}/{id}` — HTMX delete (returns updated rows)

6. **Create the templates** in `templates/{entity}/`:
   - `list.html` — extends base.html, table with columns, "+ New" button, HTMX delete
   - `_rows.html` — partial: just the `<tr>` rows (for HTMX refresh)
   - `form.html` — create/edit form with Tailwind styling, inline validation errors
   - Follow the pattern in `templates/notes/` exactly

7. **Register the router** in `src/main.py`:
   - Import both API and web routers
   - `app.include_router(...)` for each

8. **Write tests** in `tests/`:
   - Test list endpoint returns 200
   - Test create returns 201 with correct data
   - Test get with invalid ID returns 404
   - Test the web list page returns 200

9. **Run a migration** if the database is already initialized:
   - Use alembic to auto-generate and apply

10. **Show the user** what was created and how to access it:
    - Web UI: `http://localhost:8000/{entity}`
    - API: `http://localhost:8000/api/{entity}/`

## Reference

Look at the Notes example in the sample app for the exact pattern:
- Model: `src/models/note.py`
- CRUD: `src/crud/notes.py`
- API routes: `src/api/notes.py`
- Web routes: `src/web/notes.py`
- Templates: `templates/notes/`
