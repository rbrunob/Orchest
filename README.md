# Orchest

**Build, orchestrate and secure intelligent workflows.**

Orchest is a visual workflow orchestration project for developers who want to combine local AI agents with deterministic rules and tools. Each run should leave a record of the steps that ran, the data they used and the reasons a tool call was allowed or denied.

> **Planning complete · Target release v0.1.0**
>
> This repository currently contains the project overview. The first implementation milestone is a browser health check from React through Vite to FastAPI. Setup instructions and the demo link will follow once verified.

## A workflow in practice

Imagine a support team sorting bug reports. A developer pastes a report into a manual trigger. A local model classifies the issue, a rule chooses the next step, and a formatter prepares a handoff for review.

```mermaid
flowchart TD
    A["Trigger · Submit a report"] --> B["AI Agent · Classify the issue"]
    B --> C{"Condition · Is it urgent?"}
    C -->|Yes| D["AI Agent · Draft a triage brief"]
    C -->|No| E["Tool · Format a standard ticket"]
    D --> F["Tool · Format the brief"]
    F --> G["Output · Return the result"]
    E --> G
```

For a report such as *“All users get a blank page after signing in,”* the classifier might return `{"priority":"urgent"}`. After validating that value, the engine takes the urgent branch. The execution record should show the classifier's output, the branch decision, the skipped step and the final brief.

Agents interpret text, conditions evaluate typed values, and tools perform predefined operations. Several agents can contribute to a single run, which follows one path through the graph.

## What the MVP will support

| Area | What a developer will be able to do |
| --- | --- |
| Workflow Studio | Connect Trigger, AI Agent, Tool, Condition and Output nodes. Save a draft, validate it and run a specific revision. |
| Agents | Define instructions, select a local model, specify an output schema and set tool permissions and iteration limits. |
| Tool registry | Choose from typed operations such as text formatting, parsing and bounded arithmetic. |
| Executions | Inspect the original workflow revision, step inputs and outputs, timing, skipped branches and failures. |
| Security | Review which policy allowed or denied a tool call and inspect the corresponding audit event. |
| Dashboard | Follow active runs and open recent results for investigation. |

The first release targets single-user workflows that start manually. Graphs must be acyclic. Each condition selects one branch, while an agent may make a limited number of internal tool requests.

## Two ways to explore Orchest

Both editions will share the editor and data contracts. The execution adapter determines where a run happens and how its results are stored.

| | Local Edition | Public Demo |
| --- | --- | --- |
| Execution | Real workflows with a compatible local Ollama model | Clearly labeled simulation that follows the edited graph |
| Storage | PostgreSQL on the developer's machine | Browser storage with resettable fictional examples |
| Tools | Registered operations subject to backend policy | Simulated operations only |
| Access | Docker Compose, bound to the local machine by default | Static GitHub Pages site, free to use without an account |

The design avoids paid inference services. Local model selection depends on hardware capacity and a real test of structured output and tool calling. The public demo will run entirely in the browser, with no model credentials or live backend connection.

## How a local run will work

The planned Python backend is a modular monolith. The API, dispatcher and worker will run as separate processes that share the same domain rules.

1. **Validate and save.** FastAPI checks the graph and configuration. One PostgreSQL transaction stores the execution, a reference to the exact workflow revision, a snapshot of nonsecret settings and an outbox event.
2. **Dispatch.** A dispatcher reads the outbox and sends the execution ID to Redis. If the broker is temporarily unavailable, the database still holds the request for a later retry.
3. **Claim and execute.** A Celery worker claims the run atomically. The workflow engine selects each next node and passes validated outputs through the execution context. An agent runtime handles model calls and tool requests.
4. **Inspect and recover.** The worker records step results in PostgreSQL. The UI polls the API for updates. A heartbeat helps detect interrupted runs, and a manual rerun creates a separate execution with its own history.

The design anticipates duplicate queue deliveries. Atomic claims and guarded writes protect a run from competing workers. Interrupted work that may have produced side effects requires review before another attempt.

## Tool permissions and limits

The backend will treat model responses, user input and tool results as untrusted data. Tool access is denied by default. Before invoking a tool, the backend must verify that the tool is registered and enabled, that the workflow and any requesting agent permit it, and that the arguments and remaining budgets are valid.

- Direct Tool nodes and requests from agents pass through the same policy checks.
- A permission revoked during a run takes effect before the next call. New grants apply to future runs.
- Deadlines, step counts, tool calls, agent iterations and payload sizes bound each execution.
- A denied call produces an audit event and a controlled error. The tool never runs.
- The registry excludes arbitrary code, shell commands and unrestricted filesystem or network access.

## Technology choices

| Layer | Planned stack |
| --- | --- |
| Editor | React, TypeScript, Vite, React Flow, Tailwind CSS, shadcn/ui |
| Client data | TanStack Query, Zustand, Zod, generated OpenAPI types |
| API and storage | Python, FastAPI, Pydantic, SQLAlchemy, Alembic, PostgreSQL |
| Execution and AI | Custom workflow engine and agent runtime, Celery, Redis, Ollama |
| Development and delivery | pnpm workspaces, uv, Docker Compose, Nginx, GitHub Actions, GitHub Pages |
| Verification | Pytest, HTTPX, Vitest, React Testing Library, Playwright, Ruff, ESLint, Gitleaks, Bandit, Trivy and dependency audits |

## Roadmap to v0.1.0

The 20-day plan includes 18 development days and two reserve days. Each milestone has a concrete acceptance check.

| Target | Evidence of completion |
| --- | --- |
| Day 1 · Bootstrap | A browser request to `/api/v1/health` reaches FastAPI through the Vite proxy and displays the result. |
| Day 6 · Workflow engine | A deterministic workflow runs asynchronously. Duplicate delivery and broker failure tests pass. |
| Day 12 · Local AI | A real multi-agent workflow completes locally. Tests cover denied calls, timeouts and interrupted workers. |
| Day 17 · Studio and demo | A user can edit, run and inspect a workflow. Editing a condition in the simulation changes the path taken. |
| Day 20 · Release | A clean installation, critical end-to-end tests, security checks and the published demo are verified. |

Orchest is also a hands-on engineering project. Its design decisions and tests will document the trade-offs behind reliable dispatch, local AI inference, least-privilege tool access and reproducible deployment.
