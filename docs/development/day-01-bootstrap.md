# Day 1 — Start the Orchest monorepo

## Objective

Build a small, reproducible vertical slice: a React browser view requests the same-origin path `/api/v1/health`, Vite proxies it to FastAPI, and the browser shows a validated success or error. Learn why each layer exists before expanding the stack. This is preparation for the full 20-day roadmap, not a feature-complete application.

Repository: https://github.com/rbrunob/Orchest. Snapshot recorded in [STATUS.md](../../STATUS.md). All commands for the new application are proposals until created and successfully tested.

## 1. Verify the checkout and import the docs

If you already have a local clone, open it rather than creating a second repository. Otherwise clone the repository once using:

```powershell
git clone https://github.com/rbrunob/Orchest.git
cd Orchest
```

From its root:

```powershell
git status --short
git remote -v
git branch --show-current
git log -1 --oneline
```

Compare the remote and branch with the recorded snapshot. Do not reset, clean, force-push, or overwrite local changes. Extract the planning ZIP into a temporary folder first, then copy its planning files into the repository root after comparing any existing names. `README.md` in this archive exactly matches the inspected remote version; if your checkout has a different README, retain your newer version. The archive does not include a .git directory, application source or credentials. Run `git status --short` and `git diff -- README.md` to inspect the result.

Use `feat/day-01-health-check` for the browser-to-API health check. Verify the FastAPI route first. Then verify the Vite proxy and the browser's success and error states on the same branch. Follow the [development workflow](setup.md#dev-workflow) for commit messages and review.

## 2. Verify the environment

On the local machine (PowerShell examples; adjust for your shell):

```powershell
git --version
node --version
npm --version
pnpm --version
python --version
uv --version
docker --version
docker compose version
```

Check the installed tools and Docker availability (start the local Docker engine if appropriate and run `docker info`). Record missing tools or incompatible versions. Establish exact supported, mutually compatible versions from official documentation before generating lockfiles. Avoid paid infrastructure, public network binding and unbounded automation. Do not paste API keys or secret environment files into chat.

## 3. Learn first, scaffold incrementally

- Explain a polyglot monorepo, pnpm workspaces versus uv, HTTP, JSON, ports and processes.
- Create root workspace configuration for `apps/web` and `packages/contracts` (when needed) and the independent Python project in `apps/backend`. Use a pinned package manager/runtime strategy and commit lockfiles only with authorization.
- Scaffold minimal React + TypeScript + Vite and Python + FastAPI + Uvicorn with a discoverable `GET /api/v1/health`. Use the planned backend package under `apps/backend/src/orchest`. Avoid building screens or business modules yet.
- Define a small typed health response, e.g. `{"status":"ok"}`. Write a FastAPI test for the route and a frontend request/rendering test for success and failure. Keep the response free of internal details; this liveness endpoint does not imply DB/Redis readiness.
- Start both apps locally. Configure the Vite server proxy for `/api` to FastAPI on the host (`http://localhost:8000`) with no stripping of the API prefix. The React request uses a relative URL, never a hardcoded backend origin. Verify the generated scripts and their actual commands on your machine. For a containerized Vite server, the internal target is `http://api:8000`, not localhost.
- In the browser, verify a successful health response and a meaningful error when the backend is unavailable. Inspect the network tab; the request origin should remain Vite (typically `http://localhost:5173`). Do not add permissive CORS to solve an unrelated configuration problem.

## 4. Establish local infrastructure and quality baseline

After proving the host vertical slice, introduce the minimum Compose development services and configuration from [setup](setup.md). Add PostgreSQL and Redis service health checks; defer migrations, the worker's execution behavior and real inference to their roadmap phases. Keep internal services unexposed publicly; bind any necessary host-facing ports to loopback by default. Use explicit placeholder configuration in `.env.example`, ignore real envs, and preserve volumes by default. Do not download large models in this slice.

Set up initial lint, typecheck and test commands (ESLint, Vitest/RTL, Ruff and Pytest/HTTPX); confirm specs are actually discovered per [frontend conventions](frontend-conventions.md). CI begins with minimal checks and bounded job time/concurrency; confirm available quotas/billing controls before enabling workflows that consume hosted resources. No automatic deployment or paid service. Add the MIT license only after attribution is confirmed. Keep the compiled Nginx and static demo delivery details for their scheduled phase.

## 5. Acceptance and evidence

- [ ] Correct Git checkout and documentation reviewed.
- [ ] Compatible tools identified; local versions recorded.
- [ ] pnpm/uv projects install reproducibly and lockfiles generated.
- [ ] FastAPI health route responds and unit test passes.
- [ ] Browser relative request traverses Vite proxy and displays valid result; fails clearly when backend is unavailable.
- [ ] Local Compose baseline starts; intended services/ports/volumes are verified.
- [ ] Baseline lint and test commands run and results are recorded; CI configuration is ready for authorized use.
- [ ] No exposed secrets, paid services or unsafe default public ports.
- [ ] Explain in your own words the proxy, Python environment and difference between host and container networking.
- [ ] Update STATUS.md with actual commands, versions, observed output and blockers; do not mark the checkpoint done until verified.

Stop before Day 2 (persistence and migrations). Review the diff together before committing or pushing anything.
