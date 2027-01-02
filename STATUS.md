# Status and implementation handoff

**Repository:** https://github.com/rbrunob/Orchest  
**Default branch:** main  
**Initial snapshot (2026-12-29):** [commit 594ef273](https://github.com/rbrunob/Orchest/commit/594ef273541423f343f0c968db062f0eb10d16f9) contained the public README. The planning documents were later added to the repository. Day 1 implementation started on `feat/day-01-health-check` from `9b4dd49`.

## Planning and implementation

Planning baseline approved: vision/hybrid MVP, stack, architecture, logical database model, monorepo/same-origin proxy/contract generation, feature-based Composition Pattern, contextual filenames, spec naming and 20-day roadmap. Independent Review is on hold.

- [x] Public repository created with initial overview (verified on GitHub).
- [x] Import planning documents into the local checkout and review the diff.
- [x] Day 1 FastAPI health route and backend test.
- [x] Day 1 React health view through the Vite proxy.
- [x] Day 1 PostgreSQL and Redis services through Docker Compose.
- [x] Day 1 frontend lint with ESLint.
- [x] Day 1 backend lint and formatting with Ruff.
- [x] Day 1 GitHub Actions quality checks on pull requests.
- [x] Day 1 repository bootstrap and health checks.
- [x] Day 2 PostgreSQL persistence, initial seed, and workflow creation and retrieval.
- [ ] Day 6 deterministic async local workflow
- [ ] Day 12 real hybrid local workflow
- [ ] Day 17 complete interface and simulation demo
- [ ] Day 20 tested release and public demo

**Current phase:** Day 2 acceptance verified on `feat/day-02-persistence-foundation`. The workflow API, migrations from an empty PostgreSQL database, and repeatable seed are verified. The roadmap's original dates remain January 4–23, 2027. The log below records actual work dates.

## Next task

Review the Day 2 persistence changes for a pull request into `main`, then plan Day 3 workflow revisions and graph persistence.

## Backend health verification

Verified on Windows with CPython 3.13.17, uv 0.13.5, FastAPI 0.170.4, Pydantic 2.14.4, Uvicorn 0.58.0, pytest 9.2.0, and HTTPX 0.29.0. From `apps/backend`:

- `uv sync --no-python-downloads --no-progress` created the virtual environment and lockfile.
- `uv sync --locked --check --offline --no-cache --no-python-downloads` checked the environment and reported no changes.
- The pytest contract test returned `404` before the route was added. `uv run --locked --offline --no-cache --no-python-downloads pytest -q` passed afterward with one test.
- A live check against Uvicorn on `127.0.0.1:8000` returned HTTP `200` and `{"status":"ok"}`. The response schema at `/openapi.json` documents `"ok"` as the fixed value of `status`. The server stopped after the check.

## Frontend health verification

Bruno verified the app locally on Windows with pnpm 11.28.5, Vite 8.4.6, and Vitest 5.1.2.

- The browser requested `/api/v1/health` on the Vite origin at `http://localhost:5173`. With Uvicorn running, the request returned HTTP `200` and the page displayed `API is healthy`. With Uvicorn stopped, the proxy returned HTTP `502` and the page displayed `API is unhealthy`. Restarting Uvicorn and reloading restored the healthy state.
- `pnpm --filter web exec vitest run` discovered `health.spec.tsx` and passed both component tests for HTTP `200` and `502`.
- `pnpm --filter web build` passed TypeScript compilation and the Vite production build.
- `pnpm --filter web lint` passed without warnings after removing an unused catch parameter. That verification used the Oxlint script from the Vite template.
- The automated checks above ran before React Strict Mode was restored. The health view still worked in the browser after that change.

## Local Compose verification

Bruno verified the setup on Windows with WSL 3.0.5.0, Docker Desktop 4.103.0, Docker Engine 29.10.2, and Docker Compose v5.8.1.

- `docker version` connected the Windows client to the Linux Engine using `desktop-linux`. `docker run --rm hello-world` downloaded the image and printed `Hello from Docker!`.
- `docker compose config --quiet` passed with the local `.env`. `docker compose --env-file .env.example config --quiet` failed as expected because `POSTGRES_PASSWORD` was empty.
- `docker compose up -d postgres` and `docker compose up -d redis` started the two services. `docker compose ps` reported both as `healthy`, with internal ports `5432/tcp` and `6379/tcp` and no host mappings.
- A `psql` query through `docker compose exec` returned `orchest` for both the database and the user. `docker compose exec redis redis-cli -e PING` returned `PONG`.
- `docker inspect` confirmed that `orchest_postgres_data` is mounted at `/var/lib/postgresql`. Git reported the root `.env` as ignored and `.env.example` as available to track.
- Docker could not find its credential helper when Bruno ran `docker pull` in a fresh PowerShell. Prepending the Docker Desktop `resources/bin` directory to the session `PATH` and calling its `docker.exe` directly allowed the PostgreSQL and Redis images to download. Bruno used that executable for the successful Compose checks. A permanent fix for the helper lookup is pending.

## Frontend lint verification

Bruno selected TypeScript 6 for the build and lint to use a single compiler version supported by typescript-eslint. The frontend uses ESLint 10.17.0 with typescript-eslint 8.79.0, the React Hooks recommended preset, and the Vite Fast Refresh preset.

- `pnpm --filter web exec tsc --version` reported TypeScript 6.0.3. Bruno ran `pnpm --filter web build` after the compiler change, and both TypeScript and Vite passed.
- `pnpm --filter web lint` ran `eslint .` and passed after Bruno removed the Oxlint dependency and configuration.
- `pnpm --filter web exec vitest run` passed both health component tests after the lint migration.
- The assistant independently passed a TSX snippet with a conditional `useState` call to ESLint via `--stdin`. ESLint reported `react-hooks/rules-of-hooks` and exited with code `1` as expected.

## Backend Ruff verification

Bruno installed Ruff 0.17.8 with `uv add --dev ruff`. Ruff uses its default rules and infers Python 3.13 from `requires-python`. From `apps/backend`:

- `uv run --locked ruff check .` reported `All checks passed!`.
- `uv run --locked ruff format --check .` reported `3 files already formatted`.
- `uv run --locked pytest -q` passed the single health endpoint test.

The assistant repeated all three checks against the same checkout using the installed binaries in the backend virtual environment and confirmed the results.

## Shared verification commands

- Bruno confirmed that `pnpm lint` from the repository root ran ESLint and Ruff successfully in a new VS Code terminal after correcting an unmatched quote in the Windows system `Path` that prevented `cmd.exe` from finding `uv`.
- `pnpm test` from the repository root passed both Vitest health component tests and the single Pytest health endpoint test.
- `pnpm typecheck` from the repository root passed. The assistant also ran the installed TypeScript compiler with `tsc -b` in `apps/web` and confirmed it exited successfully.

## Pull request CI verification

- The GitHub Actions `verify` job passed on Ubuntu 24.04. The job installed frontend and backend dependencies from the committed lockfiles and passed `pnpm lint`, `pnpm test`, and `pnpm typecheck`. See the [CI run](https://github.com/rbrunob/Orchest/actions/runs/52894490633).
- [PR #6](https://github.com/rbrunob/Orchest/pull/6) was squash-merged into `main` on 2026-12-31. CI runs on pull requests targeting `main` and cancels superseded runs for each pull request.

## Project license

[PR #8](https://github.com/rbrunob/Orchest/pull/8) adds the root [MIT license](LICENSE) with the copyright notice `Copyright (c) 2026 rbrunob`. The license text was compared with the [standard MIT template](https://choosealicense.com/licenses/mit/), with only the year and copyright holder filled in.

## Day 1 acceptance

- Reviewed the [Day 1 checklist](docs/development/day-01-bootstrap.md#5-acceptance-and-evidence) on `main` at `1bb4969`, the squash commit for PR #8. The PR's [GitHub Actions run](https://github.com/rbrunob/Orchest/actions/runs/52899654233) passed.
- Recorded Git 2.55.0.windows.3, Node.js 24.18.0, and npm 11.16.0 on Windows. The [CI workflow](.github/workflows/ci.yml) installed dependencies from both committed lockfiles on Ubuntu, and the local health and Compose results are recorded above.
- Confirmed that the local `.env` paths are ignored and absent from the available Git history. A targeted check for common credential formats found no matches in tracked files. The Compose services publish no host ports, the example PostgreSQL password is blank, and CI uses a standard GitHub-hosted runner for pull request checks.
- `docker compose config --quiet` passed with a temporary placeholder password. The closeout session lacked access to the Docker engine, so acceptance uses Bruno's recorded live PostgreSQL and Redis checks.
- Bruno explained how Vite forwards the health request, how `uv --directory` selects the backend project from the repository root, and how Compose service names differ from `localhost` when applications run in separate containers.

## Day 2 persistence verification

- Bruno ran `uv add "sqlalchemy>=2,<3" "alembic>=1,<2" "psycopg[binary]>=3,<4"`, `uv run --locked alembic init migrations`, `uv run --locked alembic heads`, and `uv run --locked pytest -q` from `apps/backend`. The lockfile resolves SQLAlchemy 2.1.10, Alembic 1.20.1, and Psycopg 3.3.11. One Pytest test passed.
- The assistant reran `alembic heads` through the local virtual environment and confirmed it returned no revisions. Running `python -m pytest -q` in that environment passed one test in 0.41 seconds. Ruff flagged the generated import order in `migrations/env.py`; an independent recheck still reported `I001`.
- Bruno ran `uv run --locked --env-file ../../.env alembic current` from `apps/backend`. After an initial password authentication failure for `orchest` at `127.0.0.1:5432`, the retry connected successfully and reported `PostgresqlImpl` with transactional DDL. No revision was applied at that point.
- Bruno ran `uv run --locked ruff check --fix migrations` and Ruff reported `7 fixed, 0 remaining`. The assistant reran `ruff check .` and `ruff format --check .` in the backend virtual environment. Lint passed and all six Python files were formatted.
- The assistant ran `alembic upgrade head --sql` in the backend virtual environment. Revision `ff4a9813b0e0` rendered the `tools` table with UUID and JSONB columns, database-side defaults, and the `pk_tools` and `uq_tools_key` constraints.
- Bruno applied the migration with `uv run --locked --env-file ../../.env alembic upgrade head`, confirmed `ff4a9813b0e0 (head)` with `alembic current`, and reported one passing Pytest test. The assistant's independent connection to PostgreSQL timed out, so the live database verification relies on Bruno's terminal output.
- Bruno ran `docker compose -f compose.yaml -f compose.dev.yaml exec -T postgres psql -U orchest -d orchest -c '\d public.tools'`. The live table matched the revision: UUID primary key `pk_tools`, unique `key` constraint `uq_tools_key`, two `jsonb` columns, `is_active` defaulting to `false`, and `created_at` defaulting to `now()` with a time zone. The assistant reran backend lint and Pytest successfully, with one test passing in 0.43 seconds.
- Bruno ran Ruff and reviewed the offline SQL for revision `88922f003add`. The assistant independently rendered the upgrade and downgrade SQL. The upgrade creates `security_policies` and `policy_tools` with four positive-limit checks, unique policy names, a composite permission key, and two foreign keys. The downgrade drops `policy_tools` first. Ruff lint and formatting checks passed for all seven Python files.
- Bruno applied revision `88922f003add`, confirmed it was `(head)` with `alembic current`, and inspected both tables and their constraints in PostgreSQL using `psql`.
- Bruno ran `uv run --locked --env-file ../../.env python -m orchest.seed` twice from `apps/backend`. The first run reported `created`, the second reported `already exists`, and a PostgreSQL query returned one `Default` policy with `allowed_tools = 0`. The assistant reran Ruff lint and formatting checks successfully and confirmed that one Pytest test passed.
- Bruno ran `psql` through `docker compose exec` with `ON_ERROR_STOP=1` in a transaction and attempted `UPDATE public.security_policies SET max_tool_calls = 0 WHERE name = 'Default'`. PostgreSQL rejected the update with `ck_security_policies_max_tool_calls_positive` as expected.
- Bruno ran `uv run --locked --env-file ../../.env python -m orchest.seed` twice after adding `text.trim`. The first run reported `Text trim tool created.` and the second reported `Text trim tool already exists.` Both runs found the existing default policy. The assistant confirmed that Ruff lint and formatting passed for `src/orchest/seed.py`.
- Bruno ran `SELECT key, version, is_active FROM public.tools WHERE key = 'text.trim';` through `psql` in the PostgreSQL container. The query returned one row for `text.trim`, with version `1.0.0` and `is_active = false`.
- Bruno applied the workflow migration with `alembic upgrade head` and reported `(head)` from `alembic current`. The assistant confirmed `1a47c9e76fbe (head)` in the local revision chain and initially rendered SQL with `description TEXT NOT NULL`. Ruff lint and formatting passed.
- Bruno inspected `public.workflows` with `psql` and confirmed the primary and foreign keys, `description NOT NULL`, and a row count of zero. After Bruno changed the uncommitted revision to `nullable=True`, the assistant confirmed that its offline upgrade SQL renders `description TEXT` and its offline downgrade drops only `workflows`. A repeated `upgrade head` left the already-applied revision unchanged.
- Bruno ran `alembic downgrade 88922f003add`, reapplied the corrected migration with `alembic upgrade head`, and confirmed `(head)` with `alembic current`. The `psql` description of `public.workflows` confirmed that `description` now accepts `NULL`. The assistant reran Ruff lint and formatting and Pytest on the backend. All nine Python files passed the formatting check, lint passed, and one test passed in 0.50 seconds.
- Bruno registered the workflows router and started the backend. The assistant used HTTPX ASGI transport to confirm that OpenAPI exposes `POST /api/v1/workflows` and `GET /api/v1/workflows/{workflow_id}`, the health endpoint returns `200`, and a whitespace-only workflow name returns `422`. The existing Pytest suite passed one test. Ruff found two import-order issues and an unused `UUID` import.
- Bruno called `GET /api/v1/workflows/3fa85f64-5717-4562-b3fc-2c963f66afa6` from Swagger UI. The live backend returned `404` with `{"detail":"Workflow not found"}` as expected for that missing UUID.
- Bruno created a workflow through `POST /api/v1/workflows` in Swagger UI and received `201`. A `GET /api/v1/workflows/{workflow_id}` request with the returned ID returned `200` and the same workflow from PostgreSQL. The assistant reran Pytest with one pass in 0.73 seconds. `ruff format --check .` passed for all 12 files. `ruff check .` still reported two import-order findings and an unused `UUID` import in the configuration and seed files.
- Bruno corrected the imports and committed the workflow API as `01311ea`. The assistant independently confirmed that `ruff check .` and Pytest passed and that the local migration chain ends at `1a47c9e76fbe`.
- Bruno created the separate `orchest_day2_57502e2b` PostgreSQL database with `createdb` and temporarily pointed `POSTGRES_DB` at it. `uv run --locked --env-file ../../.env alembic upgrade head` applied `ff4a9813b0e0`, `88922f003add`, and `1a47c9e76fbe` in order. `alembic current` reported `1a47c9e76fbe (head)`. The first `python -m orchest.seed` run created the default policy and text trim tool. The second reported that both already existed.
- Bruno used `psql` to confirm the test database name and all five expected tables: `alembic_version`, `tools`, `security_policies`, `policy_tools`, and `workflows`. Queries returned one `Default` policy, one inactive `text.trim` at version `1.0.0`, and zero policy tool permissions.

## Open implementation details

Pin compatible supported versions, select a local model after hardware verification, settle exact column lengths/defaults/constraints and Alembic migration design, policy default limits, live revocation implementation, browser-origin/host boundary validation, and UI visual design. Preserve approved scope; resolve choices with tested evidence.

## Reusable start prompt

Read AGENTS.md, ORCHEST-PLAN.md, STATUS.md and docs/development/day-01-bootstrap.md. Start read-only: inspect the checkout, current branch, existing files and local tool versions; summarize gaps. Act in Learning Mode first, teach the day's concepts, ask me to reason about the implementation and propose only the smallest verifiable next task. Wait for decisions on material changes. Implement only the approved slice, verify it, explain trade-offs, update STATUS.md with evidence and stop before the next phase. Do not commit, push or deploy without my authorization.

## Implementation log

| Date | Milestone | Evidence | Remaining |
|---|---|---|---|
| 2026-12-29 | Repository inspection | Remote main at 594ef273; README only | Import documents and verify local environment |
| 2026-12-30 | Day 1 backend health route | Locked uv environment, one passing pytest test, and live HTTP 200 on loopback | Vite proxy, browser checks, and Compose baseline |
| 2026-12-30 | Day 1 frontend health integration | Same-origin browser HTTP 200 and 502, two passing Vitest tests, successful build, and clean Oxlint run | Review integration diff, verify Compose, and complete the quality baseline |
| 2026-12-30 | Day 1 local Compose baseline | PostgreSQL and Redis healthy, SQL query passed, Redis returned PONG, PostgreSQL volume mounted, and missing password rejected | Review and commit the Compose baseline, then complete the quality checks |
| 2026-12-30 | Day 1 frontend ESLint | Build passed with TypeScript 6.0.3, ESLint passed and detected a conditional Hook, and two Vitest tests passed | Review and commit the lint setup, then configure backend Ruff |
| 2026-12-30 | Day 1 backend Ruff | Lint passed, all three Python files were already formatted, and the health endpoint test passed | Review and commit Ruff, then add shared verification commands and prepare CI |
| 2026-12-31 | Day 1 root verification scripts | ESLint and Ruff passed, two Vitest tests and one Pytest test passed, and the TypeScript check passed | Review and commit the scripts, then prepare CI |
| 2026-12-31 | Day 1 pull request CI | GitHub Actions passed lint, tests, and typecheck on Ubuntu, and PR #6 was squash-merged into `main` | Review Day 1 acceptance |
| 2026-12-31 | Day 1 acceptance | Reviewed the bootstrap checklist, confirmed the MIT license and passing PR #8 CI in `main`, and completed the learning review | Plan Day 2 persistence and migrations |
| 2027-01-01 | Day 2 first PostgreSQL migration | Applied revision `ff4a9813b0e0`, inspected `public.tools`, and verified backend lint and Pytest | Review the foundation, then add policy and tool persistence |
| 2027-01-01 | Day 2 security policies and default seed | Verified revision `88922f003add`, one default policy after two runs, zero permissions, and rejection of a zero tool-call limit | Review and commit, then continue Day 2 persistence |
| 2027-01-01 | Day 2 initial tool seed | Ran the seed twice and confirmed one inactive `text.trim` catalog entry at version `1.0.0` in PostgreSQL | Review and commit the tool seed, then start workflow persistence |
| 2027-01-01 | Day 2 workflow schema | Applied revision `1a47c9e76fbe`, verified the policy foreign key, and confirmed `description` accepts `NULL` after a local downgrade and reapply | Review and commit, then add workflow API endpoints |
| 2027-01-02 | Day 2 workflow API | Verified live creation (`201`), retrieval (`200`), and missing workflow (`404`), plus whitespace-only name validation (`422`) through ASGI | Resolve Ruff imports, commit the API, and verify a clean migration |
| 2027-01-02 | Day 2 acceptance | Migrated an empty PostgreSQL database to `1a47c9e76fbe`, ran the seed twice, and inspected the five tables and initial records | Review the Day 2 pull request, then plan workflow revisions for Day 3 |

