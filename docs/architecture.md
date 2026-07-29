# Sprint 1.1 Architecture

```text
Client
  |
  v
FastAPI Backend
  |-- Health API
  |-- Environment Configuration
  |-- Structured Logging
  |
  +--> PostgreSQL
  |
  +--> Redis
```

Domain modules, authentication, migrations, agents, RAG, and MCP servers are added in later sprints.
