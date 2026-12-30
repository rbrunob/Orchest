# Frontend conventions — Composition Pattern

React with TypeScript, feature-based architecture. Apply composition to components with meaningful structural variants, reused subsections, or optional content (workflow nodes, cards, dialogs, sidebars, dropdowns, panels, notifications, data tables, execution timelines). Avoid forced decomposition of simple buttons, badges, spinners. Use shadcn/ui primitives and preserve accessibility, keyboard behavior, semantics and styling. Tailwind; state scoped to feature with Zustand when needed; TanStack Query for remote state, Zod for forms/runtime data as needed.

## Contextual file names and public API (explicit user decision)
Folder names provide context. Do not repeat folder prefix in internal filenames.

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
    ├── spec.tsx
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

The parts are internal to their parent component context; external consumers import only through index.ts, not ./workflow-node/header. Use ESLint boundaries/restricted import rules, including relative/aliased imports where feasible. Context only when subcomponents require shared behavior/state; if a part depends on Root, guard its context hook with a meaningful error. Do not add Context solely to enforce structural nesting for pure visual parts. File name alone does not prevent direct imports; test lint enforcement. Each part has its own responsibility; avoid boolean-prop proliferation. Clear public types. File/folder names kebab-case; exported components PascalCase.

## Naming tests (explicit user decision)
- Contextual colocated component test: spec.tsx; contextual utility/hook: spec.ts.
- Standalone: name.spec.ts or name.spec.tsx; Playwright: name.spec.ts, separate E2E location.
- Configure Vitest to include **/spec.ts and **/spec.tsx in addition to chosen *.spec.* patterns; ensure test runner excludes Playwright E2E and dependencies. Verify actual discovery and failure detection. Do not use bare test.tsx for frontend.
- Python follows Pytest test_*.py.
- Test compound public API, allowed composition, interactions/accessibility, error guards, API/demo adapter parity and graph editor behavior.

References supplied by Bruno for inspiration: https://www.youtube.com/watch?v=oPOKpSFqy-I&t=864s and https://dev.to/wallacefreitas/understanding-the-composition-pattern-in-react-3dfp . The article was consulted; direct video content was not retrieved. Use the conceptual pattern, not a literal copy of external code or UI.
