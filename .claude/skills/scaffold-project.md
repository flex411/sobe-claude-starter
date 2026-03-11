# Scaffold a New SOBE Project

When the user asks to start a new project or scaffold an app, follow this process:

## Steps

1. **Gather requirements**
   - What does the app do?
   - Does it need a web UI, API only, or both?
   - What external integrations (if any)?
   - What data needs to be stored?

2. **Create the project structure** following CLAUDE.md conventions

3. **Generate core files:**
   - `requirements.txt` with pinned versions
   - `Dockerfile` with non-root user, `EXPOSE` directive, health check ready
   - `docker-compose.yml` with PostgreSQL, app service — ALL values configurable via env vars with defaults
   - `.env.example` with ALL variables documented (DB user, DB name, DB port, app port, bind host, log level, timeouts)
   - `.gitignore` covering Python, Node, Docker, IDE, OS files
   - `src/main.py` — FastAPI app with health endpoint, configurable log level
   - `src/config.py` — Settings from environment variables
   - `src/database.py` — Async SQLAlchemy engine and session
   - `src/models/base.py` — Base model with UUID primary key and timestamps
   - `tests/conftest.py` — Test fixtures
   - `tests/test_health.py` — Smoke test

4. **If web UI is needed:**
   - Set up Tailwind CSS with static build (NEVER use CDN — see CLAUDE.md)
   - Create `tailwind.config.js` pointing at template files
   - Create `package.json` with build script
   - Generate and commit the CSS file
   - Create `templates/base.html` with SOBE branding
   - Reference `/static/css/tailwind.css` in templates

5. **If the app syncs external data:**
   - Add `AUTO_SYNC_ON_STARTUP` env var (default `false`)
   - Use `asyncio.gather()` for independent fetch operations

6. **Initialize git** with an initial commit

7. **Print next steps** for the user:
   - Copy `.env.example` to `.env` and fill in values
   - Run `docker-compose up -d`
   - Verify health check
