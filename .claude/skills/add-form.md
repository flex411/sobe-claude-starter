# Add an HTML Form with Validation

When the user asks to add a form (e.g., "add a contact form", "I need a feedback form", "let users submit requests"), follow this process:

## Steps

1. **Gather requirements** — Ask:
   - What data does the form collect? (name, email, message, date, dropdown, etc.)
   - Which fields are required vs optional?
   - Any validation rules? (email format, max length, number ranges)
   - What happens on submit? (save to DB, send notification, show confirmation)
   - Own page or embedded in an existing page?

2. **Create or update the model** in `src/models/` (if saving to database):
   - Follow existing patterns: UUID PK, `TimestampMixin`
   - Match field types to the data
   - Add import to `src/models/__init__.py`

3. **Create CRUD functions** in `src/crud/` (if saving to database):
   - `create(db, **fields)` — insert the form data
   - `get_all(db)` — if submissions need to be viewed later

4. **Create the template** in `templates/`:
   - Extend `base.html`
   - Tailwind-styled form with proper spacing and labels
   - Each field: `<label>` + `<input>`/`<textarea>`/`<select>` + error `<p>` tag
   - Use HTMX for inline submission if desired:
     ```html
     <form hx-post="/submit" hx-target="#form-container" hx-swap="innerHTML">
     ```
   - Show success message after submission
   - Show inline error messages next to invalid fields

5. **Create web routes** in `src/web/`:
   - `GET` route — render the empty form
   - `POST` route — validate input server-side:
     - Check required fields are non-empty
     - Validate formats (email, phone, etc.)
     - Check length limits
     - If errors: re-render form with error messages and previously entered values
     - If valid: save data, show success message or redirect

6. **Register the router** in `src/main.py`

7. **Write tests**:
   - Test form page loads (GET returns 200)
   - Test valid submission succeeds
   - Test missing required fields shows errors
   - Test invalid format (e.g., bad email) shows error

## Validation Pattern

```python
errors: dict[str, str] = {}
if not name.strip():
    errors["name"] = "Name is required."
if email and "@" not in email:
    errors["email"] = "Please enter a valid email address."
if errors:
    return templates.TemplateResponse("form.html", {
        "request": request, "errors": errors,
        "name": name, "email": email,  # preserve entered values
    })
```
