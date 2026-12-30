# Technology stack

| Layer | Approved choices |
|---|---|
| Web | React, TypeScript, Vite, React Flow, React Router |
| UI | Tailwind CSS, shadcn/ui, composition where justified |
| Data and state | TanStack Query, feature-scoped Zustand, Zod |
| Python backend | Python, FastAPI, Pydantic, Uvicorn, uv |
| Database | PostgreSQL, SQLAlchemy, Alembic |
| Jobs | Celery and Redis; PostgreSQL remains authoritative |
| AI | Ollama local SDK/provider; custom engine and agent runtime |
| Infrastructure | Docker Compose, Nginx, GitHub Actions, GitHub Pages |
| Contracts | FastAPI OpenAPI export, openapi-typescript |
| Web tests | Vitest, React Testing Library, Playwright |
| Backend tests | Pytest, HTTPX |
| Quality / security | ESLint, Ruff, Bandit, Trivy, Gitleaks, pip-audit and frontend package audit |

## Rationale
React/Vite fit an interactive SPA and static demo, without requiring server rendering. Keep proven React expertise; learn Python/FastAPI, relational DB, async workers, and agent engineering. React Flow provides the graph editor, not engine execution. Build own orchestration and agent runtime to learn validation, state, tool boundaries, dispatch, and failures; do not rely on a full orchestration framework in MVP. Defer LangChain, LangGraph, MCP, RAG. Use versions supported together and pin them in lockfiles during bootstrap; no unverified versions specified.

## Cost and environment
No paid infrastructure or inference required. Public repository and static demo; local Ollama is subject to model support and available RAM/GPU. Run a real-model proof early. Demo explicitly simulates and cannot substitute for local real-AI acceptance. Verify actual tool license and platform terms before publishing.
