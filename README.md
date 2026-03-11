# SOBE Claude Code Starter

A batteries-included template for Salas O'Brien citizen developers to build production-grade applications with Claude Code.

## What's Included

### Claude Code Configuration
- **CLAUDE.md** — Engineering standards and conventions automatically enforced in every session
- **Custom skills** — SOBE-specific workflows as markdown files:
  - `sobe-standards` — Engineering standards checklist
  - `deploy-check` — Pre-deployment verification
  - `new-endpoint` — Guided API endpoint creation
  - `scaffold-project` — Full project scaffolding from requirements

### Recommended Plugins
- **superpowers** — Planning, debugging, code review, TDD, and parallel agent workflows
- **frontend-design** — Production-grade UI generation
- **ralph-loop** — Recurring task scheduling

### Sample Application
A working FastAPI + PostgreSQL + Docker starter in `sample-app/`:
- Async SQLAlchemy with UUID primary keys and timestamps
- Docker Compose with health checks and fully configurable ports, users, and databases
- Environment-variable-driven configuration (nothing hardcoded)
- Loopback-only binding by default
- Non-root container user
- Health check endpoint
- Test scaffold with pytest

### GitHub Templates
- Feature request and bug report issue templates

## Quick Start

### 1. Clone and setup

```bash
git clone https://github.com/flex411/sobe-claude-starter.git
cd sobe-claude-starter
chmod +x scripts/setup.sh
./scripts/setup.sh
```

### 2. Start the sample app

```bash
cd sample-app
cp .env.example .env
# Edit .env with your values (at minimum change POSTGRES_PASSWORD and SECRET_KEY)
docker-compose up -d
```

### 3. Verify it works

```bash
curl http://localhost:8000/health
```

### 4. Start building

Open Claude Code in the project directory and describe what you want to build. The CLAUDE.md file and skills will guide Claude to follow SOBE conventions automatically.

## Starting a New Project

Two options:

### Option A: Use this repo as a template
1. Click "Use this template" on GitHub
2. Clone your new repo
3. Modify the sample app or delete it and start from scratch

### Option B: Scaffold from scratch
1. Clone this repo and open Claude Code
2. Tell Claude: "Scaffold a new project for [describe your app]"
3. The `scaffold-project` skill will guide the process

## Project Standards

All standards are defined in `CLAUDE.md` and automatically enforced. Key points:

- **Stack**: Python 3.12+ / FastAPI / PostgreSQL / Docker
- **Security**: No hardcoded secrets, loopback-only bindings, non-root containers
- **Configuration**: Everything configurable via env vars — ports, DB credentials, log levels, timeouts
- **Performance**: `asyncio.gather()` for independent operations, connection pooling
- **Frontend**: Tailwind CSS static builds only (never CDN)
- **Quality**: Type hints, async/await, ruff linting, tests required
- **Git**: Feature branches, PRs for review, imperative commit messages

## Available Skills

Skills are invoked contextually — just describe what you need:

| Skill | Trigger |
|---|---|
| SOBE Standards | "Check this code against our standards" |
| Deploy Check | "Run the pre-deploy checklist" |
| New Endpoint | "Create an endpoint for..." |
| Scaffold Project | "Start a new project for..." |

## Plugin Capabilities

After running `setup.sh`, you'll have access to:

| Plugin | What it does |
|---|---|
| superpowers | Brainstorming, planning, TDD, debugging, code review, parallel agents |
| frontend-design | High-quality web UI generation |
| ralph-loop | Schedule recurring prompts (e.g., "check build status every 5 min") |

## Standards Baked In

These patterns came from real code reviews and are enforced by CLAUDE.md:

1. **No hardcoded config** — DB credentials, ports, timeouts, log levels all come from env vars
2. **Loopback by default** — App binds to `127.0.0.1`, not `0.0.0.0`
3. **Parallel async** — Independent async calls use `asyncio.gather()`, never sequential awaits
4. **Static Tailwind** — Pre-built CSS committed to repo, no CDN dependency
5. **EXPOSE in Dockerfile** — Always declare exposed ports
6. **Non-root containers** — Every Dockerfile creates and switches to `appuser`
7. **Health checks** — Every service has a health check in docker-compose.yml
8. **Auto-sync option** — Apps that fetch external data support `AUTO_SYNC_ON_STARTUP`
