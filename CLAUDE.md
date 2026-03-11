# Salas O'Brien — Claude Code Project Standards

This file is automatically loaded by Claude Code in every session. It defines
the engineering conventions and guardrails for all SOBE projects.

## Stack Defaults

- **Backend**: Python 3.12+ with FastAPI and async SQLAlchemy
- **Database**: PostgreSQL 16 (never SQLite in production)
- **Frontend**: Jinja2 templates + HTMX + Tailwind CSS (static build, never CDN)
- **Containers**: Docker + docker-compose for every project
- **Auth**: Session-based with OIDC support where needed

## Coding Standards

- All Python code must pass `ruff check` and `ruff format`
- Use type hints on all function signatures
- Use `async/await` for all database and HTTP operations
- Environment variables for all configuration — never hardcode secrets, IPs, or ports
- Use `.env.example` to document every env var with safe defaults
- All new endpoints must have at least a smoke test

## Configuration — Everything Must Be Configurable

These patterns are mandatory. Hardcoded values are the #1 source of deployment friction.

### Database
- Always use `POSTGRES_USER`, `POSTGRES_DB`, `POSTGRES_PORT` env vars
- Never hardcode usernames, database names, or ports in docker-compose.yml
- Use variable interpolation with defaults: `${POSTGRES_USER:-appuser}`

### Ports and Binding
- App port binding must use env vars: `${APP_BIND_HOST:-127.0.0.1}:${APP_PORT:-8000}:8000`
- Default bind host is ALWAYS `127.0.0.1` (loopback), never `0.0.0.0`
- Document `APP_BIND_HOST` and `APP_PORT` in `.env.example`

### Logging
- Never hardcode `logging.INFO` — read from `LOG_LEVEL` env var
- Pattern: `getattr(logging, os.environ.get("LOG_LEVEL", "INFO").upper(), logging.INFO)`

### Timeouts
- Never hardcode HTTP request timeouts — read from env vars with sensible defaults
- Pattern: `float(os.environ.get("REQUEST_TIMEOUT", "30.0"))`

### Startup Behavior
- If the app fetches/syncs external data, add an `AUTO_SYNC_ON_STARTUP` env var (default `false`)
- A fresh deploy should not require manual action to populate initial data

## Performance Patterns

- Use `asyncio.gather()` for independent async operations — never await them sequentially
- Use database connection pooling (`pool_pre_ping=True`)
- Cache expensive lookups where appropriate

## Tailwind CSS — Static Builds Only

The Tailwind CDN performs JIT compilation in the browser. This is development-only and must never be used in deployed applications.

**Required pattern:**
1. Install Tailwind CLI via `package.json` with a build script
2. Create `tailwind.config.js` pointing at template files
3. Generate CSS with `npx tailwindcss -i input.css -o static/css/tailwind.css --minify`
4. Commit the generated CSS to the repository (Docker build should not require Node)
5. Reference `/static/css/tailwind.css` in templates — never the CDN

## Security Rules — Non-Negotiable

- NEVER commit `.env`, credentials, API keys, or secrets
- NEVER bind to `0.0.0.0` by default — use `127.0.0.1` unless explicitly configured
- NEVER use `--no-verify` on git hooks
- NEVER skip input validation on user-facing endpoints
- Always use parameterized queries (SQLAlchemy handles this)
- Always set `HttpOnly`, `Secure`, and `SameSite` on session cookies

## Docker Standards

- Every project must have a `Dockerfile` and `docker-compose.yml`
- Use multi-stage builds when the image includes a build step
- Run as non-root user inside containers (`adduser appuser`)
- Always include `EXPOSE` for documented ports
- Always include health checks
- Pin base image versions (e.g., `python:3.12-slim`, not `python:latest`)
- All ports, usernames, and database names must use env vars with defaults

## Git Conventions

- Branch naming: `feature/short-description`, `fix/short-description`, `chore/short-description`
- Commit messages: imperative mood, explain "why" not "what"
- One logical change per commit
- Always create a PR for review — never push directly to `main`

## Project Structure

```
project-name/
├── .claude/              # Claude Code config (skills, settings)
├── .env.example          # Documented environment variables
├── docker-compose.yml    # Container orchestration
├── Dockerfile            # App container definition
├── requirements.txt      # Python dependencies (pinned)
├── src/                  # Application source code
│   ├── main.py           # FastAPI app entry point
│   ├── config.py         # Settings from env vars
│   ├── models/           # SQLAlchemy models
│   ├── api/              # API route modules
│   ├── crud/             # Database operations
│   ├── services/         # Business logic and integrations
│   └── web/              # Web UI routes (if applicable)
├── templates/            # Jinja2 templates (if applicable)
├── static/               # Static assets
├── tests/                # Test suite
├── scripts/              # Utility scripts
└── README.md
```

## When Starting a New Feature

1. Create a feature branch
2. Write tests first (or at minimum, alongside)
3. Keep changes focused — one feature per branch
4. Run `ruff check` and tests before committing
5. Create a PR with a clear description and test plan
