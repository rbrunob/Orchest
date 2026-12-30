# ADR 0009 — Composition Pattern and contextual files

Status: Accepted in planning; implementation unverified.

## Context
Bruno explicitly selected Composition Pattern and short file names in each component folder.

## Alternatives considered
One large prop-driven component or unnecessary compound pattern for every component.

## Decision
Organize the frontend by feature. Use Compound Components when consumers need to arrange, omit, or combine distinct parts in their JSX. Give each of those parts a contextual file such as `root.tsx` or `header.tsx` and expose them through a public namespace. Keep fixed-structure components together and use props or variants for their supported options.

Define a feature's single standalone public component directly in `index.tsx` with a named export. Use `index.ts` to expose compound namespaces or group multiple exports. Consumers import through the folder so the import path has the same form in both cases.

Use descriptive `*.spec.ts` or `*.spec.tsx` names for frontend tests, including colocated tests. For example, `features/health/health.spec.tsx` lives beside the component and uses a suffix that editor icon themes recognize.

## Consequences
Flexible UI and readable consumers; no forced fragmentation/Context; preserve shadcn/ui accessibility, configure test discovery and ESLint boundaries.
