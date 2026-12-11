---
title: Quick Start
category: guides
critical: true
freshness:
  ttl_days: 90
  sources:
    - "docker-compose.yml"
    - "src/main.py"
    - "src/cli/main.py"
    - "src/db/seed.py"
---

# Quick Start

Run a local library with Docker Compose.

## 1. Launch with Docker Compose

```bash
git clone https://github.com/onlydole/overdue.git
cd overdue
docker compose up --build --detach
```

Open `http://localhost:8000` once the server starts. Overdue seeds demo shelves and volumes when the database has no librarians. Docker Compose keeps the database in the `overdue-data` volume between runs.

## 2. Register a librarian

Visit `http://localhost:8000/register` in your browser, pick an avatar, and create your account. You now have a library card.

## 3. Shelve your first volume

Open a shelf and click **+ Add Volume**. Give your volume a title and some content.

## 4. Watch the dust settle

Head to the Reading Room (`http://localhost:8000`). Your volume's Dewey Score is already ticking down. The clock is running.

## 5. Review before it's too late

Wait until the Dewey Score drops below 99.9. Open your volume and press `Enter` to review it. The score resets to 100 and you earn XP. Reviewing again while the score is at least 99.9 earns no XP and adds no review to the history.

## 6. Check the leaderboard

Visit `/leaderboard` to see where you stack up against the bot players. They're already accumulating XP. Can you catch them?

## Using the CLI

Docker Compose commands for managing the library:

```bash
# Shuffle the bot leaderboard
docker compose exec overdue overdue bots simulate

# Add more bots to the competition
docker compose exec overdue overdue bots add obsessive --count 2

# Sign in to the CLI with your librarian account and check your stats
docker compose exec overdue overdue auth login
docker compose exec overdue overdue stats summary
```

## Using the API

If you prefer curl, register and get a library card first:

```bash
# Register
curl -X POST http://localhost:8000/api/librarians/register \
  -H "Content-Type: application/json" \
  -d '{"username": "ada", "email": "ada@example.com", "password": "Lovelace1815!"}'

# Login (get your library card)
curl -X POST http://localhost:8000/api/librarians/login \
  -H "Content-Type: application/json" \
  -d '{"username": "ada", "password": "Lovelace1815!"}'

# Check the library's mood
curl http://localhost:8000/api/reading-room/health
```

## Next steps

- [Gameplay Guide](gameplay.md) -- XP, ranks, badges, streaks, and mood
- [Configuration](configuration.md) -- Tune decay rates and game balance
- [Bot Players](bots.md) -- Manage your AI competition
- [API Endpoints](../api/endpoints.md) -- Full endpoint reference
- [Architecture](../architecture/overview.md) -- How it all fits together
