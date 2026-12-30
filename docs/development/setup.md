# Repository, development environments, and conventions

Planning specification. The public repository exists at https://github.com/rbrunob/Orchest; the inspected main branch contains only README.md. This package provides the planned docs, not application files. Local changes or later commits may differ; inspect your checkout first. Create directories gradually, not empty boilerplate for every folder. Follow [Day 1 bootstrap](day-01-bootstrap.md).

```text
orchest/
├── apps/
│   ├── web/
│   │   ├── public/
│   │   ├── src/
│   │   │   ├── app/ (providers, router)
│   │   │   ├── features/ (dashboard, workflows, workflow-studio, agents, tools, executions, security)
│   │   │   ├── components/ (ui, layouts)
│   │   │   ├── data/ (adapters: api.adapter.ts, demo.adapter.ts; simulation, fixtures, client.ts)
│   │   │   ├── hooks/, lib/, config/, styles/
│   │   │   └── main.tsx
│   │   ├── package.json, vite.config.ts, tsconfig.json
│   └── backend/
│       ├── src/orchest/
│       │   ├── api/
│       │   ├── modules/ (workflows, agents, tools, executions, security, audit)
│       │   ├── engine/ (validators, executors, graph, context)
│       │   ├── ai/ (runtime, providers)
│       │   ├── workers/, messaging/, shared/, config/
│       │   └── main.py
│       ├── migrations/
│       ├── tests/ (unit, integration, security)
│       ├── pyproject.toml, uv.lock, alembic.ini
├── packages/contracts/ (schemas/openapi.json, src/generated/api.ts, src/index.ts, package.json)
├── infrastructure/ (docker, nginx)
├── scripts/
├── tests/e2e/
├── docs/ (product, architecture, security, development, decisions, learning)
├── .github/ (workflows, ISSUE_TEMPLATE)
├── AGENTS.md, CLAUDE.md, GEMINI.md
├── README.md, CONTRIBUTING.md, SECURITY.md, LICENSE, CHANGELOG.md
├── compose.yaml, compose.dev.yaml
├── package.json, pnpm-workspace.yaml, pnpm-lock.yaml
└── .env.example, .gitignore, .editorconfig
```

Complex backend module: domain/entities & repositories (contracts), application/use_cases & schemas, infrastructure/models & repositories, presentation/routes. Simpler modules need only useful layers. Keep engine and runtime in shared backend package, not independent microservices. No Nx/Turborepo initially.

## Commands to implement at root
| Command | Intention |
|---|---|
| pnpm dev | Compose development environment with Vite proxy and reload; design dev override explicitly |
| pnpm dev:demo | Run static simulation edition without backend |
| pnpm stop | Stop relevant dev services safely (do not drop volumes by default) |
| pnpm build | Build local/appropriate frontend; explicit demo mode for Pages |
| pnpm test / pnpm test:e2e | Run web/Python unit/integration and E2E as appropriate |
| pnpm lint / format / typecheck | ESLint/Ruff, formatting, TypeScript checks |
| pnpm db:migrate / db:seed | Alembic upgrade, idempotent initial demo/tool/policy seed |
| pnpm contracts:generate | Export FastAPI OpenAPI and generate TypeScript via openapi-typescript |
| pnpm security:check | Gitleaks, Bandit, dependency audit, Trivy at applicable layers |
| docker compose up --build | Run compiled Local Edition, Nginx and internal dependencies |

Use pnpm Workspaces for JS; uv manages Python and lockfile; scripts delegate to uv/Compose, not shell-incompatible assumptions. Export OpenAPI without requiring paid model or live DB if possible. Commit generated contract + source schema or define reproducible CI diff; no hand editing generated types. Runtime validation remains necessary; types alone do not validate data. Local and demo adapters use shared data shapes.

## Dev workflow
Short-lived feat/, fix/, refactor/, docs/, test/, chore/ branches; main integration; small PRs and issues; conventional commits e.g. feat(engine): validate graphs; no unnecessary Git Flow. Public repository, planned MIT license for original work; check dependency licenses and confirm attribution. No commit/push/public deploy without actual user authorization for that action. English code, docs, UI, Git history; use Portuguese teaching if helpful.

## CI/CD
Progressively implement core lint/typecheck/unit/integration and contract drift; security scans (Gitleaks, Bandit, pip-audit/frontend dependency audit, Trivy); Docker build and compose smoke; Playwright; static Public Demo deploy after successful checks. Keep DB/model/broker private; local config example contains placeholders only. CI can use fake model; separately verify local real-model run before release. Do not falsely report passing tests. Publish only sanitized examples. 
