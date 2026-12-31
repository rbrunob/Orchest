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

## Application configuration

Keep shared, immutable configuration in a single file per app. Define environment overrides and their defaults in that file. Import the resolved values where they are used. Keep values specific to a single feature close to that feature.

The web app exports shared configuration from `apps/web/src/config/index.ts`. It reads `VITE_API_BASE_PATH` as an optional override and exports `API_BASE_PATH` with `/api/v1` as its default. Use a same-origin prefix with no trailing slash, then append the endpoint path in the request module. Keep `VITE_*` values public because [Vite bundles them into the frontend](https://vite.dev/guide/env-and-mode#env-variables).

Apply the same convention in the backend through a Python configuration module when it needs shared settings. Keep local environment files outside version control and use example files to document overrides.

## Dev workflow

Start each feature or roadmap slice from `main` on a short-lived branch. Use `<type>/<short-description>` in lowercase English with hyphens. Choose a prefix that reflects the work, such as `feat/`, `fix/`, `refactor/`, `docs/`, `test/`, or `chore/`. Bruno creates the branch after reviewing the proposed name. Open a focused pull request into `main` when the slice is verified and publication is authorized.

Use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) with the format `<type>[optional scope]: <description>`. Put the scope in parentheses when it helps identify the affected area. Write a short, imperative description in English. Keep each commit focused on one logical change and include tests that verify it. Review the diff, run the relevant checks, and stage only the files that belong to the commit.

- `feat(api): add the health endpoint` for a new API capability and its tests.
- `fix(web): show an error when the health request fails` for a correction to existing behavior.
- `docs: document the Git workflow` for a documentation-only change.

Recommend a branch name at the start of each feature or roadmap slice and a commit message when a verified change is ready to commit. Commit, push, and public deployment each require Bruno's authorization. Use English for code, docs, UI, and Git history. Teaching can be in Portuguese.

MIT is the planned license for original work. Check dependency licenses and confirm attribution.

### Pull request handoff

When the branch is ready for a pull request, the assistant prepares a Conventional Commit-style title, a PR description, and the extended description for the merge commit. Write all three in English. Use a summary and a verification section in the PR description and state any known limitations relevant to review. In the extended description, summarize the changes that will reach `main`.

Recommend GitHub's **Squash and merge** by default for short-lived branches. If preserving individual commits or an explicit merge point matters, recommend the appropriate merge method and explain the reason.

## Project versioning

Orchest uses [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html) for project releases. Development starts at `0.0.0`. The first planned public MVP release is `0.1.0`, tagged `v0.1.0` after the [Day 20 acceptance checks](../learning/roadmap.md).

- **PATCH** increases for backward-compatible fixes, for example `0.1.0` → `0.1.1`.
- **MINOR** increases for new backward-compatible functionality and resets PATCH, for example `0.1.1` → `0.2.0`. During initial development (`0.y.z`), use a minor release for breaking changes and describe them in the release notes.
- **MAJOR** increases for changes that break the stable public contract and resets MINOR and PATCH, for example `1.4.2` → `2.0.0`. Release `1.0.0` when Orchest commits to a stable public contract.

Choose the version based on the changes included in the release. Use commit history to inform the decision and document user-facing changes in release notes. After verification and authorization, tag the release commit on `main` as `vMAJOR.MINOR.PATCH`. Publish any subsequent changes under a new version.

## CI/CD
Progressively implement core lint/typecheck/unit/integration and contract drift; security scans (Gitleaks, Bandit, pip-audit/frontend dependency audit, Trivy); Docker build and compose smoke; Playwright; static Public Demo deploy after successful checks. Keep DB/model/broker private; local config example contains placeholders only. CI can use fake model; separately verify local real-model run before release. Do not falsely report passing tests. Publish only sanitized examples. 
