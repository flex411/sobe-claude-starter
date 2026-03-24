# SOBE Claude Code Starter

A batteries-included template for Salas O'Brien citizen developers to build production-grade applications with Claude Code.

## What's Included

### Claude Code Configuration
- **CLAUDE.md** — Engineering standards and conventions automatically enforced in every session
- **`.claude/settings.json`** — Pre-configured permissions so common commands run without prompts
- **16 custom skills** — SOBE-specific workflows as markdown files (see full list below)
- **CHEAT-SHEET.md** — Copy-paste prompt guide for citizen developers

### Sample Application
A working FastAPI + PostgreSQL + Docker starter in `sample-app/` with a **complete CRUD example** (Notes):
- Full Notes feature: model, API routes, HTMX web pages, tests
- Async SQLAlchemy with UUID primary keys and timestamps
- Docker Compose with health checks and fully configurable ports, users, and databases
- Environment-variable-driven configuration (nothing hardcoded)
- Loopback-only binding by default
- Non-root container user
- Home page, health check endpoint, Tailwind CSS static build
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

Open Claude Code in the project directory and describe what you want to build. Check out `CHEAT-SHEET.md` for copy-paste prompts to get started fast.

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

## Available Skills

Skills are invoked contextually — just describe what you need:

### Building Features
| Skill | What to say |
|---|---|
| Scaffold Project | "Start a new project for [describe your app]" |
| CRUD Page | "Build a page to manage [employees/projects/etc]" |
| New Endpoint | "Create an endpoint for [describe what it does]" |
| Add Form | "Add a form to collect [user feedback/survey data/etc]" |
| Add Dashboard | "Create a dashboard showing [stats/metrics/recent items]" |
| Add Search | "Add search to the [items] page" |
| Add Export | "Add CSV export to the [items] page" |
| Add Auth | "Add login and registration to my app" |
| Connect API | "Connect to [Jira/ServiceNow/weather API/etc]" |
| Background Task | "Add a background task to sync [data] from [source]" |

### Database
| Skill | What to say |
|---|---|
| DB Migrate | "Help me create and run an Alembic migration" |

### Troubleshooting & Learning
| Skill | What to say |
|---|---|
| Debug | "I'm getting this error: [paste error]" |
| Fix Docker | "Docker won't start, help me troubleshoot" |
| Explain | "Explain [file/function] in plain English" |

### Quality & Deployment
| Skill | What to say |
|---|---|
| SOBE Standards | "Check this code against our standards" |
| Deploy Check | "Run the pre-deploy checklist" |

## Pre-Configured Permissions

The `.claude/settings.json` pre-approves common development commands so you don't get prompted for every action:
- **Approved**: ruff, pytest, docker, git (read operations + commits), alembic, npm/npx, common shell utilities
- **Not auto-approved** (requires confirmation): git push, destructive operations, production commands

## Project Standards

All standards are defined in `CLAUDE.md` and automatically enforced. Key points:

- **Stack**: Python 3.12+ / FastAPI / PostgreSQL / Docker
- **Security**: No hardcoded secrets, loopback-only bindings, non-root containers
- **Configuration**: Everything configurable via env vars — ports, DB credentials, log levels, timeouts
- **Performance**: `asyncio.gather()` for independent operations, connection pooling
- **Frontend**: Jinja2 + HTMX + Tailwind CSS static builds (never CDN)
- **Quality**: Type hints, async/await, ruff linting, tests required
- **Git**: Feature branches, PRs for review, imperative commit messages

## Sample App Structure

```
sample-app/
├── src/
│   ├── main.py              # FastAPI app with routers registered
│   ├── config.py             # Settings from env vars
│   ├── database.py           # Async SQLAlchemy engine
│   ├── models/
│   │   ├── base.py           # Base model (UUID PK + timestamps)
│   │   └── note.py           # Example: Note model
│   ├── crud/
│   │   └── notes.py          # Example: CRUD operations
│   ├── api/
│   │   └── notes.py          # Example: JSON API routes
│   └── web/
│       └── notes.py          # Example: HTMX web routes
├── templates/
│   ├── base.html             # Base layout with Tailwind + HTMX
│   ├── home.html             # Home page
│   └── notes/                # Example: CRUD templates
│       ├── list.html         # List view with table
│       ├── form.html         # Create/edit form
│       └── _rows.html        # HTMX partial for table rows
├── tests/
│   ├── test_health.py        # Health check test
│   └── test_notes_api.py     # Example: CRUD tests
├── docker-compose.yml
├── Dockerfile
├── .env.example
└── requirements.txt
```

This structure is the pattern all new features should follow. When you ask Claude to "build a page to manage X", it will create the same model/crud/api/web/template structure.
