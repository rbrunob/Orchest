# Custom Workflow Execution Engine

A directed acyclic graph (DAG) with a single manual Trigger, AI Agent, Tool, Condition, and Output nodes. Each normal step has at most one outgoing edge; conditions define true/false handles. Only one branch is activated at runtime, convergence permitted where unambiguous. No loops or parallel fan-out in MVP. Persist unfinished drafts, but execute only a graph that passes validation.

## Contracts and components
- WorkflowValidator checks graph, type configs, exactly one trigger, valid source/target/ports, reachability, no self-loop/cycles, supported nodes, valid agent/tool references, expected data compatibility and terminal output on every reachable path.
- GraphResolver determines next step and branch.
- ExecutionContext carries structured input and prior outputs under stable node IDs; bounded sizes, explicit field access.
- NodeExecutorRegistry maps node types to NodeExecutor strategies. Trigger receives input; Tool validates arguments and uses central policy; Condition uses whitelist operators (equals, comparisons, etc. on compatible types), never eval; Agent delegates to Agent Runtime; Output returns validated result.
- ExecutionManager owns claim, state transitions, sequence, timeouts, persistence and errors.

Example condition config: `{"field":"classification","operator":"equals","value":"urgent"}`. Define consistent missing-field/type-error behavior, reject arbitrary expressions. Save graph version transactionally; run snapshot includes version and current nonsecret agent, tool and policy settings. Live permission reductions still apply.

Run statuses: pending, queued, running, succeeded, failed, interrupted, timed_out. Step statuses: pending, running, succeeded, failed, skipped (record why: alternate/unreached path). Record input/output/error, count attempts and duration; optional model metrics; preserve immutable run linkage. Workers honor deadlines, heartbeat, token-fenced writes, retry only safe bounded operations. No auto-resume of interrupted partial runs.

Acceptance: graph tests for invalid connections/cycles/branches, deterministic path with real registered tool, failure/timeout branch handling, no duplicate claim, real hybrid workflow with sequential agents, blocked tool audit.
