# Frontend conventions — Composition Pattern

Organize React and TypeScript code by feature. Use the Compound Component form of the Composition Pattern when consumers need explicit control over distinct parts, such as including a header, adding actions, or composing the content of a workflow node. Give each of those parts its own contextual file and group them under one public namespace. For a component with a fixed structure, keep the public component together and use props or variants for its supported options.

Use shadcn/ui primitives with Tailwind and preserve accessibility, keyboard behavior, semantics, and styling. Scope shared client state to the feature with Zustand when needed. Use TanStack Query for remote state and Zod for forms and runtime data as needed.

## Contextual file names and public API (explicit user decision)

When a feature exposes one standalone React component, define it in the feature's `index.tsx` and use a named export. Consumers import from the feature folder. For example, `features/health/index.tsx` defines `HealthStatus`, and `App.tsx` imports it with `import { HealthStatus } from "@/features/health";`. Keep feature-specific helpers and tests beside the component.

Use `index.ts` as the public entry point for compound components and for modules that group multiple exports.

Folder names provide context for component parts. Give those parts short names such as `root.tsx` and `header.tsx`. Test files follow the naming convention below.

```text
components/
└── workflow-node/
    ├── root.tsx
    ├── header.tsx
    ├── icon.tsx
    ├── title.tsx
    ├── content.tsx
    ├── status.tsx
    ├── footer.tsx
    ├── actions.tsx
    ├── workflow-node.spec.tsx
    └── index.ts
```

Add context.tsx, types.ts, utils.ts or hooks/ only when useful. Public namespace via index.ts:
```tsx
import { Root } from './root';
import { Header } from './header';
import { Content } from './content';
import { Title } from './title';

export const WorkflowNode = { Root, Header, Content, Title };
```

Consumer declares composition:
```tsx
import { WorkflowNode } from './components/workflow-node';

<WorkflowNode.Root>
  <WorkflowNode.Header>
    <WorkflowNode.Title>AI Agent</WorkflowNode.Title>
  </WorkflowNode.Header>
  <WorkflowNode.Content>Classify incoming request</WorkflowNode.Content>
</WorkflowNode.Root>
```

The parts are internal to their parent component context. External consumers import through the folder's public entry point. Use ESLint boundaries/restricted import rules, including relative/aliased imports where feasible. Context only when subcomponents require shared behavior/state; if a part depends on Root, guard its context hook with a meaningful error. Do not add Context solely to enforce structural nesting for pure visual parts. File name alone does not prevent direct imports; test lint enforcement. Each part has its own responsibility; avoid boolean-prop proliferation. Clear public types. File/folder names kebab-case; exported components PascalCase.

## Naming tests (explicit user decision)
- Use descriptive kebab-case names ending in `.spec.ts` or `.spec.tsx` for frontend tests, including colocated tests. Place each colocated test alongside the code it covers, for example `features/health/health.spec.tsx`. The suffix lets editor icon themes recognize test files.
- Configure Vitest to discover tests with `src/**/*.spec.{ts,tsx}`. Verify test discovery and failure detection. Keep Playwright `*.spec.ts` files in the separate E2E directory.
- Python follows Pytest test_*.py.
- Test compound public API, allowed composition, interactions/accessibility, error guards, API/demo adapter parity and graph editor behavior.

References supplied by Bruno for inspiration: https://www.youtube.com/watch?v=oPOKpSFqy-I&t=864s and https://dev.to/wallacefreitas/understanding-the-composition-pattern-in-react-3dfp . The article was consulted; direct video content was not retrieved. Use the conceptual pattern, not a literal copy of external code or UI.
