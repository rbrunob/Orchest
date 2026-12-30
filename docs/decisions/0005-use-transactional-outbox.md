# ADR 0005 — Transactional outbox for dispatch

Status: Accepted in planning; implementation unverified.

## Context
Database commit and broker publish are not atomic; worker failures may cause duplicates.

## Alternatives considered
Direct publish after commit; synchronous processing.

## Decision
Store execution and outbox atomically, dispatcher publish bounded retries, idempotent worker claim, worker token/heartbeat and guarded state transitions. Manual restart as new run; no arbitrary resume.

## Consequences
Durable dispatch and explicit states, extra table/process. No exactly-once guarantee; failure and race tests mandatory.
