# Security model and threat boundaries

Security by design, local single-user MVP, no public live backend. No claim of invulnerability, production-grade multitenant security or complete prompt injection prevention. Model input/output, UI-supplied data and tool outputs are untrusted.

| Risk | Mitigation | Verification |
|---|---|---|
| Prompt injection / unexpected model output | Explicit tool registry, strict args/output validation, no arbitrary code/network, policy enforcement independent of LLM | Attempt denied/unregistered tool, invalid output; no side effect and audit |
| Excessive agency | Deny by default, agent + workflow policy + enabled tool + bounded limits | Test all authorization combinations and live revocations |
| Cross-origin/local access | Loopback default, same-origin proxy, host/origin checks on sensitive requests, no public internal ports; validate local request boundary | Verify no unauthenticated public bindings; reject disallowed origins/hosts |
| Data leaks | Never log credentials; no secrets in snapshot or demo; minimize and sanitize stored data, input/output/log caps | Inspect fixtures, logs, errors; redaction tests |
| Unbounded compute | Execution deadlines, workflow steps, iterations, tool calls, payload/token limits | Timeout and limit tests with controlled mock |
| Duplicate dispatch / worker loss | Outbox, idempotent claim, guarded state updates, heartbeat, bounded retry | Repeated messages, crash and queue recovery tests |
| Vulnerable dependencies / credentials | Lockfiles, Gitleaks, Bandit, dependency audit, Trivy, review CI failures | CI reports and remediation or documented limitations |

## Authorization
A tool call is allowed only if the tool exists in the code registry, is globally enabled, its version/schema are supported, is allowed by the workflow policy snapshot and current policy, and for AI nodes by the agent snapshot and current permissions/active state, validated arguments and available budgets. Direct Tool nodes also obey policy. New permissions do not expand an existing run; revocations take effect before next tool call. Denial: do not invoke tool, persist audit and controlled error. No shell, user-supplied execution, unrestricted HTTP, arbitrary filesystem, paid LLM calls in demo.

Policies hold positive limits: max_execution_seconds, max_workflow_steps, max_tool_calls, max_agent_iterations. Agent runtime also has max_iterations; stricter limits win. Seed safe named default policy, no implicit broad permissions. Default values to choose/test at implementation. Audit application-level append-only records with timestamps and correlation, not tamper-proof against DB admins; data retention/erasure strategy to document for local use. Do not store secrets in prompts. Redaction is best effort, not a guarantee. 
