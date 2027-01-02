# PostgreSQL logical database model

Approved baseline: 13 tables. Physical DDL, precise lengths, nullability/defaults and migrations to be implemented incrementally and tested. All primary IDs are UUID except composite relation keys; timestamps TIMESTAMPTZ. Use named FKs, unique constraints, checks, transactions, JSONB for flexible validated fields, not arbitrary relations. No accounts/organizations/plans.

## Tables (PK = primary key; FK = foreign key)
| Table | Columns and constraints |
|---|---|
| workflows | id UUID PK; name VARCHAR; description TEXT nullable; security_policy_id UUID FK; created_at, updated_at, archived_at nullable |
| workflow_versions | id UUID PK; workflow_id UUID FK; version_number INT positive; schema_version INT positive; created_at; UNIQUE(workflow_id, version_number) |
| workflow_nodes | id UUID logical; workflow_version_id UUID FK; type VARCHAR allow five node types; name VARCHAR; position_x, position_y DOUBLE PRECISION; agent_id UUID FK nullable; tool_id UUID FK nullable; config JSONB object; PK(workflow_version_id,id); type-specific references checked |
| workflow_edges | id UUID; workflow_version_id UUID FK; source_node_id, target_node_id UUID scoped composite FKs to workflow_nodes; source_handle, target_handle VARCHAR; PK(version_id,id); no self edges; unique outgoing source handle per version |
| agents | id UUID PK; name VARCHAR; description TEXT; provider VARCHAR; model VARCHAR; system_prompt TEXT; settings, output_schema JSONB; max_iterations INT positive; is_active BOOLEAN; created_at, updated_at |
| tools | id UUID PK; key VARCHAR UNIQUE; name VARCHAR; description TEXT; version VARCHAR; input_schema, output_schema JSONB; is_active BOOLEAN; created_at |
| agent_tools | agent_id UUID FK; tool_id UUID FK; created_at; composite PK(agent_id,tool_id) |
| executions | id UUID PK; workflow_version_id UUID FK; status VARCHAR; input, output, config_snapshot, error JSONB (nullable as lifecycle requires); worker_token UUID nullable; heartbeat_at nullable; created_at, started_at nullable, finished_at nullable; UNIQUE(id,workflow_version_id) for composite step integrity |
| execution_steps | id UUID PK; execution_id UUID; workflow_version_id UUID; node_id UUID; status VARCHAR; input, output, error, metrics JSONB; attempts INT >=0; started_at, finished_at nullable; composite FK(execution_id,workflow_version_id) and FK(workflow_version_id,node_id); UNIQUE(execution_id,node_id) |
| outbox_events | id UUID PK; execution_id UUID FK; event_type VARCHAR; payload JSONB (minimal ID data); status VARCHAR pending/published/failed; attempts INT; next_attempt_at; locked_until nullable; last_error TEXT nullable; created_at, published_at nullable; unique logical dispatch per run where needed |
| security_policies | id UUID PK; name VARCHAR UNIQUE; description TEXT; max_execution_seconds, max_workflow_steps, max_tool_calls, max_agent_iterations INT positive; created_at, updated_at |
| policy_tools | policy_id UUID FK; tool_id UUID FK; composite PK(policy_id,tool_id) |
| audit_logs | id UUID PK; execution_id UUID FK nullable; step_id UUID FK nullable; event_type, severity, resource_type VARCHAR; resource_id UUID nullable for generalized resource; details JSONB; created_at |

In the workflow_edges row, version_id denotes workflow_version_id. Enforce matching audit step/run if both are supplied. Config/output nullability reflects draft/lifecycle. Use non-null required statuses, IDs, core timestamps and constraints; reject incomplete or invalid graph at run time.

Policy names are unique in the catalog so each name identifies a single choice in the workflow editor. Workflows reference policies by ID and can share the same policy.

```mermaid
erDiagram
  WORKFLOWS ||--o{ WORKFLOW_VERSIONS : has
  WORKFLOW_VERSIONS ||--o{ WORKFLOW_NODES : contains
  WORKFLOW_VERSIONS ||--o{ WORKFLOW_EDGES : contains
  WORKFLOW_NODES ||--o{ WORKFLOW_EDGES : connects
  AGENTS o|--o{ WORKFLOW_NODES : used_by
  TOOLS o|--o{ WORKFLOW_NODES : used_by
  AGENTS ||--o{ AGENT_TOOLS : allows
  TOOLS ||--o{ AGENT_TOOLS : assigned
  SECURITY_POLICIES ||--o{ WORKFLOWS : governs
  SECURITY_POLICIES ||--o{ POLICY_TOOLS : allows
  TOOLS ||--o{ POLICY_TOOLS : assigned
  WORKFLOW_VERSIONS ||--o{ EXECUTIONS : executed_as
  EXECUTIONS ||--o{ EXECUTION_STEPS : contains
  WORKFLOW_NODES ||--o{ EXECUTION_STEPS : tracks
  EXECUTIONS ||--o{ OUTBOX_EVENTS : dispatches
  EXECUTIONS o|--o{ AUDIT_LOGS : generates
  EXECUTION_STEPS o|--o{ AUDIT_LOGS : relates
```

## Revision and snapshot
On structural save create immutable version and associated nodes/edges in one transaction; use safe version allocation under concurrency. Select latest saved revision, allow non-executable draft save; validate at run. Preserve stable logical node identifiers across revisions where possible, with version-qualified PKs. Execution config_snapshot records nonsecret agent instructions/settings, tool registry versions and policy state at submission; live revocations and global disable still apply. Do not dereference mutable current agent settings for historical replay. Archive referenced workflows/agents rather than destroy history; define explicit local data cleanup rules.

## Indexes
- workflow_versions(workflow_id,version_number) unique
- executions(workflow_version_id,created_at), executions(status,created_at)
- execution_steps(execution_id,status)
- audit_logs(execution_id,created_at), audit_logs(event_type,created_at)
- outbox_events(status,next_attempt_at)
- add other FK/lookup indexes where queries justify. GIN for JSONB only as measured query needs arise.

## Lifecycle
Executions pending/queued/running/succeeded/failed/interrupted/timed_out; no retrograde state on publish/claim race. Steps pending/running/succeeded/failed/skipped. Claim transaction and worker token protect writes; no exactly-once guarantee. Outbox must be created with execution in same transaction; dispatcher retries safely and records errors. Audit example event types TOOL_ACCESS_GRANTED, TOOL_ACCESS_DENIED, EXECUTION_LIMIT_EXCEEDED, INVALID_AGENT_OUTPUT, SECURITY_POLICY_UPDATED, WORKFLOW_EXECUTION_FAILED.

Alembic autogenerate is a candidate migration, manually review named constraints and generated SQL; migrate empty database in CI, exercise upgrade and critical version/edge constraints. Keep data payloads bounded, sanitize errors, no credentials in JSONB snapshots/logs.
