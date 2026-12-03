# NutriMate: Personal Diet & Meal Agent

Personal diet, meal-planning, macro/water tracking, BMI/TDEE calculator, and AI nutrition coach built with Flask.

## Project Structure

- `app.py` — Flask application factory and Gunicorn entry point (`app`)
- `config.py` — Environment-driven configuration (`SECRET_KEY`, `DATABASE_URL`, `DB_PATH`, `ANTHROPIC_MODEL`)
- `database.py` — Database setup and settings persistence (SQLite by default, PostgreSQL when `DATABASE_URL` is set)
- `data/foods.py` — Curated food dataset and meal calorie splits
- `services/nutrition.py` — BMR/TDEE/macro calculations and meal plan generator
- `services/tracker.py` — Food log and water intake tracking
- `agent/agent.py` — Rule-based coach with optional Claude integration
- `routes/` — Flask blueprints (`Dashboard`, `Meal Plan`, `Food Log`, `Water`, `Calculator`, `History`, `AI Agent`, `Settings`)
- `templates/` & `static/` — Jinja2 templates, CSS, and JavaScript

## Local Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` (or set `PORT=5001` if port 5000 is in use on macOS).

To test the production server locally:

```bash
gunicorn app:app --bind 0.0.0.0:5000 --workers 2 --threads 4 --timeout 120
```

## Environment Variables

| Variable | Required | Description |
| --- | --- | --- |
| `SECRET_KEY` | Recommended (Prod) | Flask session secret key (auto-generated in `render.yaml`) |
| `DATABASE_URL` | Recommended (Prod) | PostgreSQL connection string (`postgres://` or `postgresql://`). If omitted, SQLite is used at `DB_PATH` |
| `DB_PATH` | Optional | Custom SQLite file path (defaults to `./nutrimate.db`; useful with a Render Persistent Disk, e.g. `/var/data/nutrimate.db`) |
| `ANTHROPIC_API_KEY` | Optional | Claude API key for open-ended AI Agent answers (can also be set in the app's Settings page) |
| `ANTHROPIC_MODEL` | Optional | Claude model ID (defaults to `claude-sonnet-4-5`) |
| `PORT` | Automatic on Render | Port to bind when running `app.py` or Gunicorn |

## Deploying to Render

1. Push this repository to GitHub (`https://github.com/srlikhith-tech/Nutripilot`, branch `main`).
2. In Render, deploy using **Docker** runtime (uses `Dockerfile` automatically) or **Blueprint** (`render.yaml`):
   - **Runtime**: `Docker` (reads `./Dockerfile` and starts `gunicorn app:app --bind 0.0.0.0:${PORT:-5000} --workers 2 --threads 4 --timeout 120`)
3. Add environment variables (`SECRET_KEY`, and optionally `DATABASE_URL` from a Render PostgreSQL database for persistent storage across deploys, plus `ANTHROPIC_API_KEY`).

### Local Docker Build & Run

```bash
docker build -t nutrimate .
docker run -p 5000:5000 -e PORT=5000 -e SECRET_KEY=dev-secret nutrimate
```
