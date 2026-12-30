# ADR 0008 — Public simulation and complete local edition

Status: Accepted in planning; implementation unverified.

## Context
Recruiters need free accountless demo; developers need real functionality.

## Alternatives considered
Deploy live unauthenticated backend, or separate apps.

## Decision
Single UI/contract with Public Demo adapter, fixtures and browser persistence, clearly simulated edits and runs; Local API adapter with real backend/AI.

## Consequences
Simulation parity and contract drift checks; no public secrets/API/network tools; real local acceptance separate.
