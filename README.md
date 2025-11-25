# Book Management System (FastAPI + Async PostgreSQL + Llama3)

This repository contains a modular, testable prototype of an intelligent book management system built with FastAPI, async SQLAlchemy (PostgreSQL), JWT authentication, and an extensible Llama3 client wrapper for local model inference (e.g., Ollama/Hugging Face).

Features

- Async CRUD for books and reviews (PostgreSQL)
- JWT authentication with role-based access control
- Llama3 wrapper to generate book and review summaries (pluggable; falls back to simple summarizer)
- Recommendation service (genre-based + average rating)
- REST API documented with OpenAPI/Swagger
- Docker and Docker Compose to run app + PostgreSQL locally
- Unit tests (pytest + pytest-asyncio)

Quick start (development)

1. Create a `.env` file in the project root (see `.env.example`) and set values for DATABASE_URL and SECRET_KEY.

2. Create and activate a virtual environment, then install dependencies:

PowerShell (recommended):

```powershell
cd 'C:\Users\win10\Desktop\MOUNESH\Desktop\WORKSPACE\book_management_system'
python -m venv .venv
# if activation fails due to execution policy, run:
# Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process -Force
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Command Prompt (cmd.exe):

```cmd
cd C:\Users\win10\Desktop\MOUNESH\Desktop\WORKSPACE\book_management_system
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install -r requirements.txt
```

3. Run Postgres locally (Docker Compose) or set `DATABASE_URL` to your PostgreSQL instance. To use Docker Compose (Docker Desktop required):

```powershell
docker-compose up -d
```

4. Run the application:

```powershell
uvicorn app.main:app --reload
```

5. Browse API docs at `http://127.0.0.1:8000/docs`.

Running tests

Set the database URL for tests that require a database (some tests use an in-memory SQLite DB by default). Example (PowerShell):

```powershell
$env:DATABASE_URL = "postgresql+asyncpg://postgres:password@localhost:5432/bookdb"
python -m pytest -q
```

Note: a subset of unit tests uses an in-memory SQLite DB and do not require a running Postgres instance. The test suite is located under `app/tests`.

Notes

- The Llama client attempts to call a local `ollama` CLI if present; otherwise it uses a simple fallback summarizer. See `app/services/llama_client.py` to plug in your local model.
- The repository is organized into `app/core`, `app/db`, `app/api`, `app/auth`, and `app/services` for modularity and testability.
