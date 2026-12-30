# Orchest — Approved Project Plan

**Status:** Planning complete; public repository created. Implementation not yet verified. See [STATUS.md](STATUS.md).
**Repository:** https://github.com/rbrunob/Orchest  
**Target sprint:** January 4–23, 2027 (20 calendar days; 18 planned work days, 2 reserve/rest days).  
**Target effort:** 108–126 hours at 6–7 hours on planned work days; estimated, not guaranteed.  
**Budget:** R$0 paid services.  
**Tagline:** Build, orchestrate and secure intelligent workflows.

## 1. Vision and value

Build an original developer-oriented platform for creating, configuring, connecting, executing, monitoring, and securing AI agents in visual workflows. Hybrid execution means combining deterministic rules and tools with constrained AI agents. It is not a complete n8n clone. The project is also a learning and portfolio initiative: Bruno is an experienced React/TypeScript frontend developer and wants practical Backend Engineering, AI Engineering, Cybersecurity, DevOps, and architecture skills relevant to international opportunities.

## 2. MVP

- Visual Workflow Studio; create, edit, connect, configure, save and execute workflows.
- Five node types: manual Trigger, AI Agent, Tool, Condition, Output.
- Agent Manager, predefined Tools Registry, custom Workflow Engine, custom Agent Runtime, Security Policy Engine, execution history, per-step inputs/outputs/status/errors and security audit.
- Dashboard, Workflow Studio, Agents, Executions, Security screens; tool catalog available where needed.
- Single active path per execution, conditional true/false branches, DAGs without graph loops or parallel fan-out. Bounded internal tool-calling iterations are allowed.
- Local Edition runs real AI via compatible local Ollama model. Public Demo is free without signup, uses fictional data, editable flows and agents, browser persistence and explicitly simulated execution; no real LLM API keys, network tools or paid services.
- Public GitHub repository, English documentation, installation instructions, automated critical tests and published demo.

Outside MVP: Independent Review (multi-model review panel; on hold — see docs/product/deferred-features.md), marketplace, broad integrations, RAG/vector databases, MCP integration, arbitrary code/shell or unrestricted HTTP tools, scheduled workflows, realtime collaboration, accounts/organizations/multi-tenancy, billing, mobile apps, unlimited autonomy, complex loops, restart/resume at arbitrary nodes, advanced version restoration/comparison.

## 3. Approved stack

Frontend: React, TypeScript, Vite, React Flow, Tailwind CSS, shadcn/ui, Zustand, TanStack Query, Zod, React Router, Vitest, React Testing Library, Playwright, ESLint.
Backend: Python, FastAPI, Pydantic, Uvicorn, SQLAlchemy, Alembic, uv, Pytest, HTTPX, Ruff.
Infrastructure: PostgreSQL (system of record), Redis (broker), Celery (worker), Docker/Compose, Nginx (compiled Local Edition), GitHub Actions, GitHub Pages (static Public Demo).
AI: Ollama Python SDK / local LLM provider, custom workflow engine and custom agent runtime; provider abstraction allows future providers. LangChain/LangGraph, RAG and MCP are later scope.
Security: Gitleaks, Bandit, Trivy, dependency audits (pip-audit and frontend package-manager audit), input/output validation, tool allowlists, resource limits, redaction and audit events.

## 4. Architecture

Single Python modular monolith, deployed as independent API, worker and minimal outbox dispatcher processes from the same codebase. Pragmatic Clean Architecture: presentation -> application -> domain; infrastructure implements contracts. Modules: workflows, agents, tools, executions, security, audit; engine, ai/runtime, ai/providers, workers, messaging, shared.

Workflow Engine validates graph structure, resolves next node, propagates ExecutionContext, selects registered NodeExecutor strategies, executes nodes and records typed results. No eval/arbitrary expressions; predefined condition operators. Agent Runtime constructs prompts, invokes provider, checks structured outputs, requests only registered tools through policy mediation, observes iteration/time/tool-call limits and returns validated output.

API validates a run, stores the exact immutable workflow revision and config snapshot, and writes dispatch outbox in the same PostgreSQL transaction. Dispatcher publishes execution reference to Redis; Celery worker atomically claims execution and records steps. Duplicate deliveries are possible: idempotent claims and guarded updates are required; heartbeat detects interruptions; no automatic replay of partial external effects. Frontend polls API using TanStack Query. Execution states: pending, queued, running, succeeded, failed, interrupted, timed_out. Steps record pending/running/succeeded/failed/skipped, with reasons. Re-run creates a distinct execution.

Development: relative `/api/v1/...` requests through Vite proxy to FastAPI (host localhost:8000 or Compose api:8000). Compiled Local Edition: Nginx serves static React and proxies /api to api:8000, preserving API path. Browser sees one origin. Internal Postgres, Redis, Ollama, API and worker not exposed publicly. Public Demo: same UI, shared contracts, DemoAdapter instead of APIAdapter; no backend or live model calls.

Security: deny by default; tool must be globally enabled, permitted by workflow policy, permitted by agent if applicable, and arguments/limits valid. Workflow tool nodes also pass policy. Execution permissions cannot expand mid-run; live revocations take effect before next call. LLM output untrusted. Only predefined bounded tools, no arbitrary shell, filesystem or internet actions. Protect secrets and redact logs, sanitize outputs, cap payloads/runs; local binding and request origin/host checks; no public unauthenticated backend. Audit append-only at application level, not tamper-proof. No claim of perfect injection defense.

## 5. Database

13 tables: workflows, workflow_versions, workflow_nodes, workflow_edges, agents, tools, agent_tools, executions, execution_steps, outbox_events, security_policies, policy_tools, audit_logs.
UUID IDs, timezone-aware timestamps, relational integrity, JSONB for flexible typed configs, schemas, snapshots and input/output. Workflow saves create immutable structural versions; executions retain original version and agent/policy config snapshot without secrets. Composite keys scope nodes/edges/steps to exact version. Unique execution/node step for MVP, indexed status and time, foreign keys, named constraints, archival for referenced workflows. Alembic migrations reviewed and tested. Detailed fields and relationships in docs/architecture/database.md.

## 6. Repository and conventions

Polyglot monorepo: apps/web, apps/backend, packages/contracts, infrastructure/docker, infrastructure/nginx, scripts, tests/e2e, docs, .github/workflows. pnpm Workspaces + uv, Docker Compose, root package.json commands. OpenAPI is API contract; export schema and generate TypeScript with openapi-typescript; track contract drift in CI. Two adapters share contract; demo maintains data without real API. GitHub public, short-lived branches, Conventional Commits, issues/PRs, ADRs, planned MIT license.

Organize the frontend by feature and import through public folder entry points. Define a feature's single standalone public component directly in `index.tsx` with a named export. Use ordinary props or variants for simple components.

Use the Compound Component form of the Composition Pattern when consumers need to arrange, omit, or combine distinct parts. Define those parts in contextual files such as `workflow-node/root.tsx`, `header.tsx`, and `content.tsx`. Group them in `index.ts` under a public namespace such as `WorkflowNode.Root`, `WorkflowNode.Header`, and `WorkflowNode.Content`. Use context for shared behavior or state, preserve accessibility, and use shadcn/ui primitives when appropriate.

Use descriptive `*.spec.ts` and `*.spec.tsx` names for frontend tests, including colocated tests such as `health/health.spec.tsx`. Configure Vitest to discover these tests inside the web source tree. Place Playwright `*.spec.ts` files in the separate E2E directory. Backend tests use `test_*.py`. Code and documentation are in English.

AGENTS.md is canonical instruction entry; CLAUDE.md and GEMINI.md direct agents to the same guidance. Context Bridge may be added later; no dependency now. Do not silently change approved decisions.

## 7. Twenty-day roadmap

Jan 4 (Day 1) bootstrap, docs, Compose, API health and test baseline.  
Jan 5 (2) Python API and Postgres migration foundations, default tool/policy.  
Jan 6 (3) workflows CRUD/revisions, graph persistence/validation, contracts.  
Jan 7 (4) deterministic DAG engine with Trigger, Tool, Condition, Output.  
Jan 8 (5) execution records, snapshots, state machine, logs and security validation.  
Jan 9 (6) Celery/Redis/outbox, claim, heartbeat, integration tests.  
Jan 10 (7) reserve/review/rest.  
Jan 11 (8) Ollama proof of compatibility, provider adapter, structured outputs.  
Jan 12 (9) Agent Runtime, agent CRUD, bounded tool calls.  
Jan 13 (10) complete policy intersection, live revocation, audit and negative tests.  
Jan 14 (11) real hybrid multi-agent workflow.  
Jan 15 (12) integration/failure tests, API contract and local backend acceptance.  
Jan 16 (13) visual workflow editor, five node types, composition patterns, save/load.  
Jan 17 (14) reserve/review/rest.  
Jan 18 (15) agents, tools, node configuration and security views.  
Jan 19 (16) execution monitor, dashboard, polling and errors.  
Jan 20 (17) Public Demo adapter, editable simulated execution and persistence.  
Jan 21 (18) E2E, CI/CD, Nginx, security checks, tested local build.  
Jan 22 (19) English docs, example workflows, public deployment.  
Jan 23 (20) final acceptance, fresh install, release v0.1.0, remaining defects.

Checkpoints: Day 6 async deterministic run; Day 12 hybrid real local run; Day 17 frontend + simulated demo functional; Day 20 clean install, published demo, repo and critical tests. Budget and scope fixed; polish/optional tooling yield to essential validation. Escalate blockers before compromising acceptance criteria. Hardware suitability and actual effort uncertain.

Learning loop: 1h theory, 3.5h implementation, 1h testing/review, 0.5h documentation (6h reference). Learn, plan, implement, test, explain, record. AI modes Learning, Planning, Implementation, Review, Challenge. Teach before generating significant new code; ask Bruno to explain trade-offs and write portions independently. Commit and record progress only when verified.

## Start here

Read AGENTS.md, STATUS.md, [the documentation index](docs/README.md), the detailed roadmap and relevant domain documents. For Day 1, follow [the bootstrap guide](docs/development/day-01-bootstrap.md). Work only on the current approved phase. First deliverable: bootstrap with reproducible local health check, no full product implementation or fabricated tests.
