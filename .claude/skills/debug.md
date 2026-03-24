# Debug — Find and Fix Problems

When the user reports an error or something not working (e.g., "I'm getting an error", "the page won't load", "the data isn't saving"), follow this process:

## Steps

1. **Understand the problem** — Ask if not clear:
   - What error message are you seeing? (paste the full error)
   - What were you trying to do when it happened?
   - Did it work before? What changed?

2. **Check the logs first**:
   - If running in Docker: `docker-compose logs --tail=50 app`
   - If running locally: check the terminal output
   - Look for Python tracebacks — the last line is the actual error

3. **Identify the error type and investigate**:

   **ImportError / ModuleNotFoundError**:
   - Check `requirements.txt` — is the package listed?
   - Check if the module path is correct (typos in import)

   **Database errors (connection refused, relation does not exist)**:
   - Check DATABASE_URL in `.env` — is the format correct?
   - Check if the database container is running: `docker-compose ps`
   - Check if tables exist — might need to run migrations
   - Check the DB health: `docker-compose logs db`

   **404 Not Found**:
   - Check if the router is registered in `src/main.py`
   - Check the URL path matches the route decorator
   - Check for typos in the URL

   **422 Validation Error**:
   - The request data doesn't match what the endpoint expects
   - Check Pydantic model fields vs what the form/client sends
   - Check that `Form(...)` vs `Body(...)` matches how data is sent

   **500 Internal Server Error**:
   - Read the full traceback in the logs
   - The error is usually in the last few lines before the traceback

   **Template errors (TemplateNotFound, UndefinedError)**:
   - Check template file exists in `templates/` directory
   - Check variable names match between route and template
   - Check Jinja2 syntax (missing `{% endif %}`, wrong variable name)

4. **Trace the request flow**:
   - Route → what function handles this URL?
   - Service/CRUD → what database or business logic runs?
   - Model → is the data structure correct?
   - Template → is the data being displayed correctly?

5. **Explain what went wrong** in plain language:
   - "The error means [simple explanation]"
   - "This happened because [root cause]"
   - "To fix it, we need to [action]"

6. **Apply the fix**:
   - Make the code change
   - If it's a config issue, update `.env.example` and tell the user to update `.env`

7. **Verify the fix**:
   - Run the failing request again
   - Run related tests
   - Confirm the error is gone

## Quick Diagnostic Commands

```bash
# Check container status
docker-compose ps

# Check app logs (last 50 lines)
docker-compose logs --tail=50 app

# Check database logs
docker-compose logs --tail=50 db

# Test database connection
docker-compose exec db pg_isready -U ${POSTGRES_USER:-appuser}

# Check which env vars are set
docker-compose exec app env | sort

# Restart everything fresh
docker-compose down && docker-compose up -d
```
