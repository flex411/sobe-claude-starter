# SOBE Engineering Standards Check

When the user asks to review code against SOBE standards, or before any PR is created, run through this checklist:

## Security
- [ ] No hardcoded secrets, IPs, or credentials
- [ ] All config comes from environment variables
- [ ] `.env.example` is updated with any new variables
- [ ] Input validation on all user-facing endpoints
- [ ] No `0.0.0.0` bindings without explicit `APP_BIND_HOST` env var

## Configuration
- [ ] Database user, name, and port are env vars (`POSTGRES_USER`, `POSTGRES_DB`, `POSTGRES_PORT`)
- [ ] App port binding uses `${APP_BIND_HOST:-127.0.0.1}:${APP_PORT}:container_port`
- [ ] Log level is configurable via `LOG_LEVEL` env var (not hardcoded)
- [ ] HTTP request timeouts are configurable via env var (not hardcoded)
- [ ] All env vars used in code exist in `.env.example` with defaults

## Code Quality
- [ ] Type hints on all function signatures
- [ ] Async/await used for IO operations
- [ ] Independent async calls use `asyncio.gather()` (not sequential awaits)
- [ ] No unused imports or dead code
- [ ] Consistent error handling (no bare `except:`)
- [ ] Logging with appropriate levels (not print statements)

## Docker
- [ ] Dockerfile runs as non-root user
- [ ] Dockerfile includes `EXPOSE` for the app port
- [ ] Health check defined in docker-compose.yml
- [ ] All ports, usernames, and DB names use env vars with defaults in docker-compose.yml
- [ ] Base images pinned to specific versions

## Frontend (if applicable)
- [ ] Tailwind CSS uses static build (never CDN)
- [ ] Generated CSS committed to repo (Docker build does not need Node)
- [ ] `tailwind.config.js` and `package.json` with build script present
- [ ] No inline `<script>` that redefines global functions loaded by other scripts

## Testing
- [ ] New endpoints have at least smoke tests
- [ ] Tests can run in isolation (no external dependencies)
- [ ] Test fixtures clean up after themselves

## Documentation
- [ ] README updated if setup steps changed
- [ ] `.env.example` documents all variables with descriptions
- [ ] API endpoints documented (docstrings at minimum)

Report findings as a checklist with pass/fail for each item.
