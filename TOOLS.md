---
title: Developer & Agent Tooling Reference
freshness:
  ttl_days: 180
  sources:
    - "pyproject.toml"
    - "src/cli/main.py"
    - "src/cli/commands/*.py"
    - "scripts/*.py"
    - ".github/scripts/*.py"
---

# TOOLS.md -- Overdue Developer & Agent Tooling Reference

This document catalogs every tool, command, and script available for developing, testing, deploying, and operating the Overdue application. It is designed for both human contributors and AI agents.

## CLI (`overdue`)

The Overdue CLI is built with [Typer](https://typer.tiangolo.com/) and registered as a console script via `pyproject.toml`. Install the locked environment with `uv sync --locked --extra dev` and activate `.venv` to get the `overdue` command.

### Top-Level Commands

| Command | Description |
|---|---|
| `overdue version` | Print the installed package version (currently `0.1.0a1`, read from package metadata) |
| `overdue serve` | Start the FastAPI server via uvicorn |

**`overdue serve` options:**

| Flag | Default | Description |
|---|---|---|
| `--host` | `0.0.0.0` | Bind address |
| `--port` | `8000` | Bind port |
| `--reload` | `false` | Enable auto-reload for development |

### Subcommand Groups

#### `overdue auth` -- Authentication

| Command | Description |
|---|---|
| `overdue auth login` | Log in and store your library card (JWT) locally |
| `overdue auth logout` | Clear your stored library card |
| `overdue auth whoami` | Show the current logged-in librarian's rank and XP |

#### `overdue shelves` -- Shelf management

| Command | Description |
|---|---|
| `overdue shelves list` | List all shelves |
| `overdue shelves create` | Create a new shelf |

#### `overdue volumes` -- Volume management

| Command | Description |
|---|---|
| `overdue volumes list` | List all volumes |
| `overdue volumes create` | Create a new volume |

#### `overdue bots` -- AI bot player management

| Command | Description |
|---|---|
| `overdue bots add` | Add bot librarians (casual, diligent, obsessive) |
| `overdue bots simulate` | Run a round of simulated bot activity |
| `overdue bots remove` | Remove all bot librarians and their data |

#### `overdue seed` -- Demo data

| Command | Description |
|---|---|
| `overdue seed seed` | Seed the database with demo shelves, volumes, and bots (`--reset` drops and recreates tables first) |

#### `overdue stats` -- Statistics

| Command | Description |
|---|---|
| `overdue stats summary` | Show personal stats summary |
| `overdue stats decay-forecast` | Predict which volumes will go overdue soon (CLI exclusive) |
| `overdue stats heatmap` | Show review activity heatmap (CLI exclusive) |

## Scripts

### `scripts/build_icons.py`

Pre-renders all pixel art icons and avatars as static SVG files to `static/icons/`.

```bash
python scripts/build_icons.py
```

**What it does:**
- Renders all 26 base icons as bare SVGs (no width/height/class attributes)
- Generates tinted variants for icons used in templates:
  - `{name}--green.svg` for: `checkmark`, `play`
  - `{name}--gold.svg` for: `book-open`, `books`, `chart`, `crown`, `fire`, `gamepad`, `house`, `award`
  - `{name}--flame.svg` for: `fire`
- Renders all 8 avatar SVGs (`avatar_01.svg` through `avatar_08.svg`)
- Prunes stale tinted SVG files no longer referenced by templates
- Reports count of written and pruned files

**When to run:** After any change to icon pixel maps (`src/game/icons/_*.py`), avatar definitions (`src/game/avatars.py`), or tint configuration.

### `scripts/build_vendor.mjs`

Copies the pinned HTMX and Alpine.js distributions out of `node_modules/` into `static/js/`, so the browser libraries the app serves are reproducible from the npm lockfile.

```bash
npm ci --ignore-scripts
npm run js:build
```

**What it does:**
- Copies `htmx.org/dist/htmx.min.js` to `static/js/htmx.min.js`
- Copies `alpinejs/dist/cdn.min.js` to `static/js/alpine.min.js`

**When to run:** After bumping the HTMX or Alpine.js versions in `package.json`. CI regenerates these files and fails if the committed copies differ.

## CSS Build (Tailwind)

Overdue uses Tailwind CSS with a custom configuration. The built output lives at `static/css/tailwind.css`.

```bash
# One-time build
npm run css:build

# Watch mode (auto-rebuild on template changes)
npm run css:watch
```

**When to run:** After adding or removing Tailwind utility classes in any template file.

## Development Tools

### Testing

```bash
# Run the full test suite
pytest

# Run with coverage
pytest --cov=src

# Run a specific test file
pytest tests/test_icons.py
```

Test configuration is in `pyproject.toml` under `[tool.pytest.ini_options]`:
- `asyncio_mode = "auto"` -- async tests run without explicit markers
- `testpaths = ["tests"]`

### Linting & Formatting

```bash
# Lint (errors, style, imports, naming, upgrades)
ruff check src/ tests/ scripts/

# Auto-fix lint issues
ruff check src/ tests/ scripts/ --fix

# Format code
ruff format src/ tests/ scripts/

# Check formatting without rewriting files (what CI enforces)
ruff format --check src/ tests/ scripts/

# Full quality check (lint, format check, types, tests)
make check
```

Ruff configuration (`pyproject.toml`):
- Target: Python 3.12
- Line length: 100
- Rules: E (pycodestyle errors), F (pyflakes), I (isort), N (naming), W (warnings), UP (pyupgrade)

### Type Checking

```bash
mypy src/
```

Configuration: strict mode, Python 3.12 target.

## REST API Endpoints

All API routes are mounted under `/api/`. Authentication uses JWT bearer tokens (library cards).

### Librarians (`/api/librarians`)

| Method | Path | Auth | Description |
|---|---|---|---|
| `POST` | `/api/librarians/register` | None | Register a new librarian |
| `POST` | `/api/librarians/login` | None | Authenticate and receive a library card (JWT) |
| `POST` | `/api/librarians/refresh` | Bearer | Refresh an expiring library card |
| `GET` | `/api/librarians/leaderboard` | None | Top librarians ranked by pages read |

### Volumes (`/api/volumes`)

| Method | Path | Auth | Description |
|---|---|---|---|
| `GET` | `/api/volumes` | None | List volumes (filterable) |
| `POST` | `/api/volumes` | Bearer | Create a new volume |
| `GET` | `/api/volumes/{id}` | None | Get a single volume |
| `PATCH` | `/api/volumes/{id}` | Bearer | Update a volume |
| `DELETE` | `/api/volumes/{id}` | Bearer | Delete a volume |
| `POST` | `/api/volumes/{id}/review` | Bearer | Review a volume (triggers game engine) |

### Shelves (`/api/shelves`)

| Method | Path | Auth | Description |
|---|---|---|---|
| `GET` | `/api/shelves` | None | List all shelves |
| `POST` | `/api/shelves` | Bearer | Create a new shelf |
| `GET` | `/api/shelves/{id}` | None | Get a shelf with its volumes |
| `PATCH` | `/api/shelves/{id}` | Bearer | Update a shelf |
| `DELETE` | `/api/shelves/{id}` | Bearer | Delete a shelf |

### Catalog (`/api/catalog`)

| Method | Path | Auth | Description |
|---|---|---|---|
| `GET` | `/api/catalog/autocomplete` | None | Quick autocomplete suggestions |

### Reading Room (`/api/reading-room`)

| Method | Path | Auth | Description |
|---|---|---|---|
| `GET` | `/api/reading-room/health` | None | Library health snapshot (used by Docker healthcheck) |
| `GET` | `/api/reading-room/overdue` | None | Report of overdue volumes |
| `GET` | `/api/reading-room/last-recalc` | None | Timestamp of the last Dewey Score recalculation |

### Bulletins (`/api/bulletins`)

| Method | Path | Auth | Description |
|---|---|---|---|
| `GET` | `/api/bulletins` | Bearer | List webhook subscriptions |
| `POST` | `/api/bulletins` | Bearer | Create a webhook subscription |
| `DELETE` | `/api/bulletins/{id}` | Bearer | Remove a webhook subscription |

## Web Routes

Web routes serve HTML pages via Jinja2 templates. Authentication uses session cookies.

| Path | Method | Description |
|---|---|---|
| `/` | GET | Reading room dashboard |
| `/reading-room/live` | GET | Live-updating Reading Room partial (HTMX polling) |
| `/login` | GET, POST | Login page and form handler |
| `/register` | GET, POST | Registration page and form handler |
| `/logout` | POST | Log out and clear session |
| `/shelves` | GET | Browse all shelves |
| `/shelves/create` | GET, POST | Create a new shelf |
| `/shelves/{id}` | GET | View a shelf and its volumes |
| `/volumes/{id}` | GET | View a volume with review action |
| `/volumes/{id}/reviews` | GET | Paginated review history partial |
| `/volumes/{id}/review` | POST | Review a volume (HTMX form action) |
| `/volumes/create` | GET, POST | Create a new volume |
| `/my-library` | GET | Personal library view |
| `/profile/{id}` | GET | Librarian profile page |
| `/settings` | GET | Library card editor |
| `/settings/card` | POST | Save library card changes (username, email, avatar) |
| `/leaderboard` | GET | Leaderboard page |
| `/how-to-play` | GET | How to play guide |

### Keyboard Shortcuts

| Page | Key | Action |
|---|---|---|
| Volume detail (`/volumes/{id}`) | `Enter` | Review / next volume / done (priority order) |
| Volume detail (`/volumes/{id}`) | `Escape` / `ArrowLeft` | Back to shelf |
| Volume detail (`/volumes/{id}`) | `ArrowRight` | Next volume |
| Shelves listing (`/shelves`) | `Enter` | Open the most overdue shelf |
| Shelf detail (`/shelves/{id}`) | `Enter` | Open the most overdue volume for review |
| Shelf detail (`/shelves/{id}`) | `Escape` / `ArrowLeft` | Back to shelves list |

## Docker

### Build and Run

```bash
# Build and start
docker compose up --build

# Run in background
docker compose up -d

# Stop
docker compose down
```

### Environment Variables (docker-compose.yml)

| Variable | Default | Description |
|---|---|---|
| `OVERDUE_PORT` | `8000` | Host port mapping |
| `OVERDUE_SECRET_KEY` | `change-me-in-production` | JWT signing secret |
| `OVERDUE_DATABASE_URL` | `sqlite+aiosqlite:////app/data/overdue.db` | Database path inside container |
| `OVERDUE_DEBUG` | `false` | Debug mode |

### Container Details

- **Base image**: `python:3.15.2-slim`
- **Dependencies**: installed from the committed `uv.lock` with `uv sync --locked --no-dev`; the compiler toolchain and bundled pip are not part of the final image
- **User**: `librarian` (non-root)
- **Data volume**: `overdue-data` mounted at `/app/data/`
- **Healthcheck**: `GET /api/reading-room/health` every 30 seconds
- **Restart policy**: `unless-stopped`

## Dependencies

Version ranges live in `pyproject.toml`; exact resolved versions are pinned in `uv.lock`, which Docker, CI, and `make check` all install with `--locked`.

### Runtime (from `pyproject.toml`)

| Package | Purpose |
|---|---|
| `fastapi` | Web framework |
| `uvicorn[standard]` | ASGI server |
| `sqlalchemy[asyncio]` | ORM with async support |
| `aiosqlite` | Async SQLite driver |
| `pydantic[email]` | Data validation |
| `pydantic-settings` | Settings from environment variables |
| `PyJWT` | JWT library card encoding/decoding |
| `bcrypt` | Password hashing |
| `typer` | CLI framework |
| `rich` | CLI output formatting |
| `jinja2` | Template engine |
| `python-multipart` | Form data parsing |
| `httpx` | Async HTTP client (webhooks) |
| `itsdangerous` | Session cookie signing |

### Development

| Package | Purpose |
|---|---|
| `pytest` | Test runner |
| `pytest-asyncio` | Async test support |
| `pytest-cov` | Coverage reporting |
| `ruff` | Linter and formatter |
| `mypy` | Static type checker |
| `PyYAML` | YAML parsing (freshness script) |
| `tree-sitter` | AST parsing framework (freshness script) |
| `tree-sitter-typescript` | TypeScript grammar for tree-sitter |

Install dev dependencies: `uv sync --locked --extra dev` (or `make venv`)

## Automation & CI

### Continuous integration

The [checks workflow](.github/workflows/checks.yml) runs on pull requests, pushes to `main` and manual dispatch. The `test`, `lint` and `types` jobs check Python 3.12. The `runtime` job repeats the tests on Python 3.15, and `frontend` audits the locked npm packages and checks generated assets. See [CI/CD and Automation](docs/architecture/ci-cd.md) for the commands and setup.

### Documentation Freshness (`.github/scripts/freshness.py`)

Scores each documentation page by comparing its `freshness.sources` references against symbols actually present in the source files and checking how recently the doc was edited.

**How it works:**
- Reads frontmatter from each `.md` file in the repository
- Extracts symbol references from the document body (functions, classes, types mentioned in inline code or code blocks)
- Compares those references against live symbols extracted from the declared source files
- Applies penalties for: age (time since last edit), missing source files, and unrecognized references
- Emits a JSON report and fails the CI check if the median score across pages drops below 75, or any `critical: true` page scores 60 or below

**Multi-language symbol extraction:**
- **Python (`.py`)**: Regex-based extraction of top-level `def`, `async def`, and `class` names
- **TypeScript (`.ts`, `.mts`, `.cts`)**: Tree-sitter AST parsing for functions, classes, methods, interfaces, and type aliases
- **Unknown extensions**: Contribute nothing to the live symbol set — pages behave as if the source had no definitions until an extractor is added

The tree-sitter grammar and query compile lazily on first TypeScript file encountered, so Python-only repos pay no import cost. Requires `tree-sitter>=0.27.0` and `tree-sitter-typescript>=0.23` (both in the `dev` extra).

**Bootstrap mode:** `--bootstrap` (or `FRESHNESS_BOOTSTRAP=1`) skips the drift signal for pages that don't yet declare a `freshness.sources` block, so day-one adopters aren't penalized for unmapped pages. Age and TTL still apply.

### Dependabot (`.github/dependabot.yml`)

Automated dependency updates configured for:
- **pip (uv)**: Weekly updates, prefix `chore(deps):`, minor/patch grouped as `uv-minor-patch`
- **npm**: Weekly updates, prefix `chore(deps):`, minor/patch grouped as `npm-minor-patch`
- **docker**: Weekly updates, prefix `chore(deps):`, minor/patch grouped as `docker-minor-patch`
- **github-actions**: Weekly updates, prefix `chore(deps):`, minor/patch grouped as `github-actions-minor-patch`

Minor and patch version updates are grouped by ecosystem to reduce PR noise; major updates remain as individual PRs for careful review.

## Jinja2 Template Globals & Filters

Registered in `src/web/templates.py` and available in all templates:

### Globals

| Name | Signature | Description |
|---|---|---|
| `render_avatar` | `(avatar_id: str, size: int = 32) -> Markup` | Render a heroic librarian avatar as inline SVG |
| `render_icon` | `(name: str, size: int = 16, color: str \| None = None) -> Markup` | Render a pixel art icon (static `<img>` or inline SVG for custom tints) |

### Filters

| Name | Signature | Description |
|---|---|---|
| `title_hash` | `(title: str) -> int` | Derive a stable integer from a string (used for visual variation) |

## Key Internal APIs

### Game Engine (`src/game/engine.py`)

The central game action processor. Call it from routes after a librarian action:

```python
from src.game.engine import on_volume_reviewed, on_volume_shelved

# After creating a volume
result = await on_volume_shelved(session, librarian_id, volume_id)

# After reviewing a volume
result = await on_volume_reviewed(session, librarian_id, volume_id, dewey_score_before)
# result is a GameResult with xp_awarded, xp_breakdown, total_xp, rank,
# rank_changed, badges_earned, streak info, ...
```

### Icon Rendering (`src/game/icons`)

```python
from src.game.icons import render_icon_svg, render_icon_svg_bare, get_icon_names

# Full SVG with width/height/class (for inline use)
svg_html = render_icon_svg("star", size=16)

# Bare SVG without attributes (for static files)
svg_bare = render_icon_svg_bare("star")

# List all registered icon names
names = get_icon_names()  # ["books", "star", "award", ...]
```

### Avatar Rendering (`src/game/avatars.py`)

```python
from src.game.avatars import render_avatar_svg, render_avatar_svg_bare, AVATAR_CATALOG, get_avatar_choices

# Full SVG with size attributes
svg_html = render_avatar_svg("avatar_01", size=32)

# Bare SVG for static files
svg_bare = render_avatar_svg_bare("avatar_01")

# Catalog of all avatars (dict keyed by avatar_id)
catalog = AVATAR_CATALOG

# List of avatar choices with id and display name (for forms)
choices = get_avatar_choices()  # [{"id": "avatar_01", "name": "..."}, ...]
```

### Auth Helpers (`src/auth/library_card.py`)

```python
from src.auth.library_card import create_library_card, verify_library_card

# Issue a JWT
token = create_library_card(librarian_id=1, username="archie", role="Librarian")

# Verify (used as FastAPI dependency)
# payload = verify_library_card(credentials)
```

### Settings (`src/config/settings.py`)

```python
from src.config.settings import settings

settings.secret_key              # Raw secret from env
settings.signing_secret_key      # HMAC-safe key (>= 32 bytes, cached)
settings.database_url            # Database connection string
settings.token_expiry_minutes    # JWT lifetime
```
