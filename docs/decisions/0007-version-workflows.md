# ADR 0007 — Immutable workflow structure and snapshots

Status: Accepted in planning; implementation unverified.

## Context
User must see historical execution even after editing the graph or agent.

## Alternatives considered
Mutable workflow rows only; version comparison UI.

## Decision
Immutable graph revision on structural save, version-qualified relational nodes/edges, execution snapshot of nonsecret config, preserve revision; live permission revocation remains enforced.

## Consequences
Some duplication and storage cost; constraints and concurrency needed; advanced compare/restore deferred.
