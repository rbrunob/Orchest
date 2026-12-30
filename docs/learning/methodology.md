# Learning methodology: AI-assisted, not AI-only

Reference day: 1h concepts, 3.5h practice, 1h tests/review, 0.5h English notes (6h). Adjust with availability; reserves for recovery/rest. Before code generation, explain concepts and ask Bruno to reason about alternatives. Use incremental vertical slices and keep implementation understandable.

## Modes
- Learning: explanation, small runnable exercise, ask Bruno to explain in own words.
- Planning: inspect actual files, identify goal, non-goals, tests, assumptions and trade-offs.
- Implementation: collaborate on the approved small slice, not a full product dump.
- Review: examine diffs, evidence, code quality, security and architecture; fix issues without suppressing checks.
- Challenge: exercises, mini-interview questions, English explanation.

Daily cycle: concepts -> planned implementation -> practice -> test -> review -> explain -> update English learning log / status -> commit if authorized. Ask for clarification before major architecture or scope change; never claim work without observed tests. Avoid over-automation that hides learning. Prioritize independent problem solving, debugging and technical reasoning.
 
## Checkpoint questions
Backend: Why async worker rather than API request? What are idempotency, transactions, outbox, execution states, and worker recovery trade-offs? How do DAG validation and composite FKs preserve integrity?
AI: LLM vs agent? Tool call schema? Structured validation? Deterministic vs intelligent decision? Provider abstraction and hardware limits?
Security: Why treat outputs as untrusted? How are permissions intersected and revoked? What risks remain despite prompt injection mitigation?
Frontend/DevOps: Why composition? Why same-origin proxy and separate services? How is simulated demo isolated? How does CI detect contract drift?
Practice explaining the actual implementation in English using concrete examples, assumptions, limits and trade-offs. Record evidence, not just completion checkboxes.
