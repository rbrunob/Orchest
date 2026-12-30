# ADR 0009 — Composition Pattern and contextual files

Status: Accepted in planning; implementation unverified.

## Context
Bruno explicitly selected Composition Pattern and short file names in each component folder.

## Alternatives considered
One large prop-driven component or unnecessary compound pattern for every component.

## Decision
Feature-based, composition where eligible, public Compound namespace via index.ts, contextual root.tsx/header.tsx/etc, external direct imports restricted, simple props/variants for simple components, spec.ts(x) naming.

## Consequences
Flexible UI and readable consumers; no forced fragmentation/Context; preserve shadcn/ui accessibility, configure test discovery and ESLint boundaries.
