# System architecture

Modular monolith with separately running processes using one Python codebase; pragmatic Clean Architecture. Domain rules do not import FastAPI, SQLAlchemy, Celery or Ollama. Application use cases depend on contracts; infrastructure supplies adapters. Avoid boilerplate layers for trivial modules.

```mermaid
flowchart TD
  B[Browser: React SPA] --> P[Vite dev proxy or Nginx]
  P -->|static UI| B
  P -->|/api/v1| A[FastAPI]
  A --> DB[(PostgreSQL)]
  D[Outbox dispatcher] --> DB
  D --> Q[(Redis broker)]
  Q --> W[Celery worker]
  W --> DB
  W --> E[Workflow Engine]
  E --> R[Agent Runtime]
  E --> S[Policy Engine]
  R --> L[Ollama through LLMProvider]
  R --> S
  S --> T[Authorized Tool Registry]
  S --> DB
```

Modules: workflows, agents, tools, executions, security, audit; shared minimal cross-cutting contracts, engine, ai, config, workers, messaging. Use case/service, repository, strategy, adapter, factory where useful, registry, state machine, and transactional outbox.

## Same origin and editions
- Web uses relative `/api/v1` paths, not hardcoded backend URL or Docker hostname in browser code.
- Dev: Vite localhost:5173 forwards /api to localhost:8000 or api:8000 if both containers. Preserve API prefix. Compiled local: Nginx localhost:3000 serves React SPA (history fallback) and proxies /api to api:8000.
- Compose internal service DNS; bind published entrypoint to 127.0.0.1 by default. Backend/database/broker/model not publicly exposed. Validate origin/host for browser requests; same-origin proxy is not an authorization mechanism.
- Public demo: static GitHub Pages, appropriate base/hash or SPA routing, DemoAdapter with browser persistence and deterministic simulation; never call backend or AI. Local APIAdapter consumes FastAPI using same public contract. Use clear demo badge and resettable seed data; no real secrets.

## Processing
API receives run request, validates version/graph/config, captures configuration snapshot and creates execution + outbox atomically. Dispatcher locks eligible events, publishes execution ID (not secrets), records publication and retry bounds. Worker claims eligible execution transactionally, uses worker token/heartbeat, processes selected path, persists step transitions and final status. State writes conditional on claim/token; interrupted workers cannot overwrite terminal state. Duplicate broker deliveries are expected and must not spawn duplicate runs. Manual rerun creates another execution. No exactly-once guarantee or arbitrary step resume in MVP. Safe operations may retry within configured deadlines. Recover stale queued/outbox/running states; publish/claim race must never move running backwards to queued.

API is versioned REST. Initial examples: GET/POST /api/v1/workflows, GET/PUT /api/v1/workflows/{id}, POST /api/v1/workflows/{id}/executions, GET /api/v1/executions/{id}, GET /api/v1/executions/{id}/steps, GET/POST /api/v1/agents, GET /api/v1/tools, GET /api/v1/audit-logs. Add management/list endpoints for MVP as needed; finalize schemas first. Poll active executions with bounded interval; SSE later.

## Tests
Unit graph/agent/policy transitions and conditions, real Postgres repository/integration constraints, outbox and Celery claim/retry/invalidation, mock provider tests plus local model smoke, API contracts, frontend adapters and editor, Playwright workflows, denied-call and limits tests. Security gates from bootstrap, not a final-only task.
