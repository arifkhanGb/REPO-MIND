# REPO-MIND

Intelligent repository analysis backend built with FastAPI.

## Prerequisites

- Python 3.11+
- A virtual environment (recommended)

## Setup

```powershell
# From the repository root
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install runtime + development dependencies
pip install -r requirements-dev.txt
pip install -e .

# Local secrets (never commit .env)
copy .env.example .env
```

Fill these values in `.env` when you need external services:

| Variable | Purpose |
|----------|---------|
| `OPENAI_API_KEY` | OpenAI API access |
| `PINECONE_API_KEY` | Pinecone vector store |
| `GITHUB_TOKEN` | GitHub API access |

## Run (Uvicorn + auto-reload)

Development mode reloads when files under `app/` change:

```powershell
.\.venv\Scripts\Activate.ps1

# Option A — module entrypoint (reload when APP_ENV=development)
python -m app

# Option B — console script (same as above after editable install)
repo-mind

# Option C — explicit Uvicorn CLI
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

If you see `WinError 10013`, port `8000` is already in use. Free it or change `APP_PORT` in `.env`:

```powershell
# Find / stop whatever is listening on 8000
netstat -ano | findstr ":8000 "
Stop-Process -Id <PID> -Force

# Or run on another port
# In .env: APP_PORT=8001
python -m app
```


Then open:

- Health: [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)
- Interactive docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- Versioned API base: `/api/v1` (reserved for future endpoints)

## Lint & format (Ruff)

Configuration lives in `pyproject.toml` under `[tool.ruff]`.

```powershell
# Lint
python -m ruff check app tests

# Auto-fix lint issues where possible
python -m ruff check app tests --fix

# Format
python -m ruff format app tests

# Check formatting without writing
python -m ruff format app tests --check
```

## Tests (Pytest)

Configuration lives in `pyproject.toml` under `[tool.pytest.ini_options]`.
Shared fixtures are in `tests/conftest.py`.

```powershell
# Run the full suite
python -m pytest

# Verbose / single file
python -m pytest -v
python -m pytest tests/test_health.py
```

Async tests are supported via `pytest-asyncio` (`asyncio_mode = auto`).

## Project layout

```
REPO-MIND/
├── app/
│   ├── main.py           # FastAPI app factory
│   ├── __main__.py       # Dev server (uvicorn --reload)
│   ├── core/config.py    # pydantic-settings / .env
│   ├── api/routes/       # HTTP routes (health + future v1)
│   └── services/         # Domain / integration services
├── tests/
├── .env.example
├── pyproject.toml        # deps, ruff, pytest, scripts
└── README.md
```

## Stack

| Layer | Packages |
|-------|----------|
| API | FastAPI, Uvicorn |
| Config | Pydantic, pydantic-settings, python-dotenv |
| Integrations | httpx, PyGithub |
| Dev | pytest, pytest-asyncio, ruff |
