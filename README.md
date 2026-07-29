# Enterprise Quality Intelligence Platform

A production-oriented foundation for a multi-agent pharmaceutical quality platform integrating SmartSolve-style eQMS workflows, LIMS, Agentic RAG, MCP servers, and event-driven processing.

## Sprint 1.1 Scope

This bootstrap includes FastAPI, Poetry, Docker Compose, PostgreSQL, Redis, environment configuration, health endpoints, structured logging, Pytest, Ruff, MyPy, and Make commands.

## Quick Start

```bash
cp .env.example .env
docker compose up --build
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
docker compose up --build
```

Open:

- API: http://localhost:8000
- Swagger: http://localhost:8000/docs
- Health: http://localhost:8000/api/v1/health
- Readiness: http://localhost:8000/api/v1/health/ready

## Local Poetry Run

```bash
cd backend
poetry install
poetry run uvicorn app.main:app --reload
```

## Commands

```bash
make up
make down
make logs
make test
make lint
make format
make typecheck
```

## Next Sprint

Sprint 1.2 adds request IDs, global exception handling, security foundations, and expanded configuration and logging.
