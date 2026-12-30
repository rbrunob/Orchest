# ADR 0001 — Monorepo and same-origin access

Status: Accepted in planning; implementation unverified.

## Context
One public project has React, Python and shared schemas but independent runtime processes.

## Alternatives considered
Separate repositories, fullstack in one process, Nx/Turborepo.

## Decision
Use pnpm Workspaces for TypeScript, uv for Python, Compose, root commands and Vite/Nginx same-origin /api proxy. Backend services private; static demo uses its own adapter.

## Consequences
Single history and contract coordination; independent dependencies and deploy modes; compose/runtime testing still required.
