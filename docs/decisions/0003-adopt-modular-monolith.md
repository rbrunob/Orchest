# ADR 0003 — Modular monolith and independent workers

Status: Accepted in planning; implementation unverified.

## Context
Solo MVP with distinct domains and background tasks.

## Alternatives considered
Microservices, one synchronous API for all execution.

## Decision
Pragmatic Clean Architecture in one Python codebase; API, Celery worker and outbox dispatcher processes with PostgreSQL authoritative and Redis broker.

## Consequences
Simpler boundaries and deployment; independent scaling later; concurrency and state transitions must be tested.
