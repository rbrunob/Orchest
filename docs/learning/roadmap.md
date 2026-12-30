# 20-day learning and delivery roadmap

January 4–23, 2027; 20 calendar days maximum as planning target. 18 work days at 6–7h (108–126h), 2 reserves/rest days. Scope ambitious; not guaranteed. Work can begin earlier if desired; January 4–23 remains the approved baseline. Anchor work to numbered days and record the actual start and completion dates in STATUS.md rather than declaring milestones complete based on the calendar. No paid services. Start with vertical slices, preserve approved acceptance, defer polish/optional infrastructure. 
Learning focus heuristic: 45% Backend, 25% AI, 15% Security, 10% Frontend, 5% DevOps; not literal time allocation. Security, tests and documentation continuous.

| Day/date | Learn and build | Exit criteria / exercise |
|---|---|---|
| 1 Jan 4 | [Bootstrap guide](../development/day-01-bootstrap.md): monorepo, AGENTS/docs, Python environment, React skeleton, Compose services, baseline CI/security hygiene | Health check through same origin; explain container/service/process; document actual commands |
| 2 Jan 5 | Python typing/Pydantic, REST, SQLAlchemy, Alembic, initial policy/tool/workflow schema and seed | Clean migrate; create/read resource; explain transaction/constraint and test invalid input |
| 3 Jan 6 | Graph persistence, immutable revision/version, node/edge constraints, workflow CRUD and OpenAPI | Save/load two versions, old revision unchanged, reject invalid execution graph; explain composite FKs |
| 4 Jan 7 | DAG, Strategy, registry, input context, deterministic Trigger/Tool/Condition/Output with initial policy | Both condition paths tested, no eval, denied tool never called; explain next-step resolution |
| 5 Jan 8 | State machine, execution & steps, config snapshots, bounded logs, audit | Persist success/failure with exact version; test invalid state and secret redaction |
| 6 Jan 9 | Celery, Redis, outbox, idempotent claim, heartbeat, concurrency | Async deterministic run; duplicate delivery and broker failure test; explain outbox trade-off |
| 7 Jan 10 | Reserve, review or rest | Revisit checkpoint; if no blocker, rest |
| 8 Jan 11 | LLMs, tokens, prompt and structured output, provider adapter | Real Ollama compatibility run (tool capability), fake adapter tests; explain provider contract |
| 9 Jan 12 | Agent CRUD, tool calling, bounded iterations, output validation | Real agent requests authorized registered tool; tests for invalid output and limits |
| 10 Jan 13 | Threat model, least privilege, complete policy intersection/live revocation and audit | Positive and negative authorization tests, limits and audit events; explain injection mitigation limits |
| 11 Jan 14 | Hybrid orchestration with multiple agents | Real multi-agent workflow with condition and tool; record per-step result |
| 12 Jan 15 | Failure, retries, timeout, queue/worker interruption, contract export | Local backend acceptance including negative cases; explain recovery limits and re-run behavior |
| 13 Jan 16 | React Flow, feature architecture, compound nodes, shared contracts/API adapter | Visual editor with five node types, wire save/load and validity feedback |
| 14 Jan 17 | Reserve, review or rest | Resolve blockers; if none, rest |
| 15 Jan 18 | Forms, agent/tool settings, node config, policy/security view | Configure all essentials through UI and persist; test access denied |
| 16 Jan 19 | Observability, polling, metrics and errors | Dashboard/executions list, step monitor; display live statuses and failed run |
| 17 Jan 20 | DemoAdapter, simulation, browser persistence and fixtures | Demo edits alter simulated execution, conditional runs, no real API or secrets, explicit simulation label |
| 18 Jan 21 | CI, E2E, Nginx local build, security checks | Fresh local compose smoke, E2E critical flows, scans and known limitations |
| 19 Jan 22 | English docs, ADRs, sample workflows, public deployment | Publish sanitized free demo and public repo with user authorization; document installation |
| 20 Jan 23 | Final review, fix blockers, release | All MVP acceptance conditions checked with evidence, fresh install and v0.1.0 release; report unresolved items honestly |

## Checkpoints
Day 6 real asynchronous deterministic local run; Day 12 real hybrid local run, failures/denial; Day 17 essential UI and demo behavior; Day 20 publish and validate. Hardware suitability is a critical early gate; if unable to run a compatible model, report it and adjust model/hardware strategy without paid dependency or falsely treating simulation as real. Keep optional UI cosmetics, extra tools, advanced version management, new integrations and unnecessary abstractions out until release. If a required acceptance item is at risk, explicitly obtain scope/timing decision rather than silently dropping.
