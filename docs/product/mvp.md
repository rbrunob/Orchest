# MVP scope and acceptance

## Functional areas
1. **Workflow Builder:** visual graph, node palette, configurable nodes, connections, save/load immutable revisions, manual run.
2. **Agent Manager:** name, description, instructions, provider/model, settings, allowed tools, iteration limits and expected output.
3. **Tools Registry:** predefined typed tools (e.g. formatter, text parser, bounded calculator without eval), availability and permission selection. Python code is authoritative; no user-defined executable code.
4. **Execution Engine:** graph validation, directed sequential traversal, conditional branches, context propagation, durable asynchronous processing, errors and states.
5. **Security Layer:** deny-by-default authorization, schemas, resource limits, secret protection, audit.
6. **Execution Monitor:** run history, per-node data, statuses, timing, errors; provider token metrics only when available.

Screens: Dashboard, Workflow Studio, Agents, Executions, Security; tool catalog as part of relevant configuration. Five node types: Trigger (manual), AI Agent, Tool, Condition (typed true/false), Output. A run follows one active path; multiple agents can execute sequentially.

## Editions

| | Public Demo | Local Edition |
|---|---|---|
| Account | None | None, local-only by default |
| Edit workflows and agents | Yes | Yes |
| Execution | Clearly simulated | Real and optional simulated |
| Starting data | Fictional predefined examples | Seed examples, user data optional |
| Persistence | Browser | PostgreSQL |
| Credentials | None | Local protected configuration if needed |
| Tools | Simulated only | Registered and authorized tools |
| Deployment | Static GitHub Pages | Docker Compose |

Demo simulation must actually respect edited graph structure and conditional paths; it cannot be merely a predetermined playback. It does not call a real model, API, or external tools. No sensitive data in fixtures.

## Acceptance checklist
- [ ] Create, edit, connect, configure, save and load a visual workflow.
- [ ] Create/configure agents and permissions.
- [ ] Connect multiple agents and tools to a workflow with conditions and transferred data.
- [ ] Execute a real local workflow; inspect original revision, steps, logs, timing, outputs, errors and final state.
- [ ] Deny unauthorized tools and audit the denial; honor limits and invalid inputs.
- [ ] Persist and recover execution dispatch safely; prevent duplicate execution claims.
- [ ] Publish free accountless Public Demo, editable and clearly simulated.
- [ ] Public English repository, tested clean installation, instructions and critical automated tests.

## Explicit exclusions
Independent Review (multi-model review panel; on hold, see [deferred features](deferred-features.md)), marketplace, widespread integrations, RAG/vector DBs, MCP, arbitrary executable code, generic shell/HTTP tools, schedules, realtime collaboration, accounts, organizations/multi-tenancy, subscription/payment, mobile, unlimited agent autonomy, graph loops, concurrent branches, arbitrary-step resume and advanced version compare/restore. A future roadmap may revisit these only after MVP.
