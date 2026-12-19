# Overdue

> Your knowledge is fading. Fight back.

[![Ask Dosu](https://img.shields.io/badge/Ask%20Dosu-our%20archivist-f0c543?style=flat&labelColor=0f0e17)](https://app.dosu.dev/04283041-db40-47f2-9553-9b7452d3ac02/ask)
[![Docs Freshness](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fonlydole%2Foverdue%2Fgh-pages%2Ffreshness-badge.json)](.github/workflows/freshness.yml)

Overdue is a gamified knowledge library where every fact you capture starts decaying the moment you shelve it. You're a **librarian** in a pixel art world -- shelving **volumes** of knowledge, watching their **Dewey Scores** crumble as dust settles, and racing to review them before they're lost. Earn XP ("pages read"), climb ranks from Page to Head Librarian, unlock badges, and keep your streak alive. Neglect your stacks and the Reading Room descends into chaos.

This isn't a to-do app with a theme. It's a game that happens to make you smarter.

## What Makes It Tick

- **Dewey Score decay** -- Every volume starts at 100 and rots toward 0. Review it to reset the clock. Ignore it and watch it crumble.
- **XP and ranks** -- Earn pages read for every action. Rise from Page (0 XP) through Shelver, Librarian, Archivist, and Head Librarian to Living Document (10,000 XP) -- the ultimate rank.
- **11 badges across two tiers** -- From "First Shelve" (Common) to "Marathon Reader" (Rare, 30-day streak). Collect them all for the Completionist badge.
- **Streaks** -- Review daily for +20 bonus pages. Miss a day and your streak resets. The pressure is real.
- **Reading Room mood** -- The library's ambient atmosphere shifts from "Quiet Study" (golden glow) to "Closed for Renovation" (crisis mode) based on your collective Dewey Scores.
- **AI bot players** -- Casual, diligent, and obsessive bots populate the leaderboard and keep things competitive while you sleep.
- **Pixel art everything** -- 26 hand-crafted SVG icons, 8 heroic librarian avatars, custom dark parchment palette. Zero emoji.
- **Keyboard shortcuts** -- `Enter` to review, arrows to navigate, `Escape` to go back. Fly through your stacks.

## Quick Start

```bash
git clone https://github.com/onlydole/overdue.git
cd overdue
docker compose up --build
```

Open `http://localhost:8000`, register your first librarian, and start shelving.

The database, demo data, and bot players are all set up automatically. Manage the library with Docker Compose:

```bash
docker compose exec overdue overdue bots simulate     # Shuffle the leaderboard
docker compose exec overdue overdue auth login        # Sign in to the CLI
docker compose exec overdue overdue stats summary     # Personal stats summary
docker compose exec overdue overdue seed seed --reset # Re-seed demo data (wipes existing data)
```

<details>
<summary>Running without Docker</summary>

```bash
git clone https://github.com/onlydole/overdue.git
cd overdue
uv sync --locked --extra dev
source .venv/bin/activate  # Windows: .venv\Scripts\activate
uvicorn src.main:app --reload
```

</details>

## The Stack

| Layer | Tech |
|---|---|
| Backend | FastAPI (Python 3.12+), fully async |
| Frontend | Jinja2 + HTMX, Alpine.js for small UI state |
| Styling | Tailwind CSS with custom dark parchment palette |
| Database | SQLAlchemy async + aiosqlite (SQLite default) |
| Auth | PyJWT (HS256) with HMAC-safe key derivation |
| CLI | Typer with subcommands for everything |
| Deployment | Docker (Python 3.15-slim image), non-root, healthcheck |

## API Quick Reference

| Endpoint | What It Does |
|---|---|
| `POST /api/librarians/register` | Create your librarian profile |
| `POST /api/librarians/login` | Flash your credentials, get your library card |
| `POST /api/volumes/` | Shelve new knowledge |
| `POST /api/volumes/{id}/review` | Brush off the dust |
| `GET /api/reading-room/health` | Check the library's mood |
| `GET /api/librarians/leaderboard` | See who's on top |

Full reference: [docs/api/endpoints.md](docs/api/endpoints.md)

## Configuration

All settings use the `OVERDUE_` prefix. Key variables:

| Variable | Default | What It Controls |
|---|---|---|
| `OVERDUE_SECRET_KEY` | insecure default | JWT signing -- **change in production** |
| `OVERDUE_DATABASE_URL` | `sqlite+aiosqlite:///./overdue.db` | Where your library lives |
| `OVERDUE_DEWEY_DECAY_SECONDS` | `10` | How fast dust settles (86400 for daily) |
| `OVERDUE_STREAK_COOLDOWN_SECONDS` | `5` | Seconds between streak-eligible reviews |
| `OVERDUE_PORT` | `8000` | Server port |
| `OVERDUE_ALLOWED_ORIGINS` | `["*"]` | CORS allowlist |

Full list: [docs/guides/configuration.md](docs/guides/configuration.md)

## Development

```bash
make check                        # Lint, format check, types, and tests
pytest                            # Run the test suite
ruff check src/ tests/ scripts/   # Lint
ruff format src/ tests/ scripts/  # Format
mypy src/                         # Check types in strict mode
npm ci --ignore-scripts           # Install locked frontend dependencies
npm run css:build                 # Rebuild Tailwind CSS
npm run js:build                  # Re-vendor the pinned HTMX and Alpine.js builds
python scripts/build_icons.py     # Regenerate pixel art SVGs
```

## Project Structure

```text
src/
  api/          # REST endpoints (volumes, shelves, catalog, reading room, bulletins)
  auth/         # JWT library cards, session cookies, role-based access
  cli/          # Typer CLI (serve, seed, auth, stats, bots, shelves, volumes)
  config/       # Pydantic Settings, game balance constants, rate limiting
  db/           # Async engine, ORM tables, demo seed data
  errors/       # Library-themed exceptions and handlers
  game/         # XP engine, badges, streaks, mood, bots, pixel art icons & avatars
  models/       # Pydantic schemas and SQLAlchemy models
  web/          # HTML routes, Jinja2 template config, mood middleware
templates/      # Jinja2 templates and partials
static/         # CSS, JS, pre-rendered SVG pixel art
tests/          # pytest suite
docs/           # Guides, API reference, architecture, changelog
```

## Documentation

- [Installation](docs/guides/installation.md)
- [Quick Start](docs/guides/quickstart.md)
- [Configuration](docs/guides/configuration.md)
- [Gameplay Guide](docs/guides/gameplay.md) -- XP, ranks, badges, streaks, mood
- [Bot Players](docs/guides/bots.md) -- AI competition
- [API Endpoints](docs/api/endpoints.md)
- [Authentication](docs/api/authentication.md)
- [Architecture](docs/architecture/overview.md)
- [CI/CD and Automation](docs/architecture/ci-cd.md)
- [Changelog](CHANGELOG.md)

## Documentation Freshness

Every page under `docs/` gets a 0--100 score from three deterministic signals: how old the doc is relative to the source files it describes, whether it's past the `ttl_days` it declared in frontmatter, and whether the backticked symbols it references still exist in those source files. The CI workflow posts a sticky comment with per-page deltas on every PR, routes any 35--64 gray-zone page to Claude for a semantic STILL_ACCURATE / DRIFTED / NEEDS_HUMAN_REVIEW call, and fails the build when the median drops below 75 or any `critical: true` page scores 60 or below. The badge above is regenerated on every push to `main`.

Recompute locally:

```bash
uv run python .github/scripts/freshness.py
```

### Bootstrap Mode

During initial adoption, use `--bootstrap` (or set `FRESHNESS_BOOTSTRAP=1`) to skip the drift signal for pages that don't yet declare a `freshness.sources` block. Day-one adopters won't be penalized for pages they haven't mapped yet -- instead of a sea of 60s caused by inline-code false positives, unmapped pages get an honest baseline score. Age and TTL checks still apply.

```bash
uv run python .github/scripts/freshness.py --bootstrap
```

The distinction is whether a page has *declared* sources (key present and non-empty), not whether the globs resolved to files. A page with a stale or broken `sources: ['src/missing.py']` (file renamed or deleted) still gets drift scoring -- bootstrap is for unmapped pages, not for masking broken configs. The `freshness.json` output includes a `"bootstrapped": true` field for pages that were scored in bootstrap mode, and the CLI reports how many pages were bootstrapped.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
