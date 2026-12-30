# Custom Agent Runtime

Each agent has a name, instructions, provider/model, settings, expected structured output schema, maximum iterations and allowed tools. Use Ollama local provider first; select model after a real tool-calling/structured-output compatibility test. Do not assume all models support all capabilities.

```mermaid
flowchart TD
  C[Receive workflow context] --> P[Build bounded prompt]
  P --> L[LLMProvider]
  L --> R{Tool request or final output?}
  R -->|tool| S[Validate policy and arguments]
  S -->|allowed| T[Run registered tool]
  T --> P
  S -->|denied| F[Audit and fail safely]
  R -->|final| V[Validate structured output]
  V --> O[Return to Workflow Engine]
```

Limit calls/iterations/tokens/time and data sizes. Treat user and model contents as untrusted; separate system instructions from data, parse structured requests, never execute direct model-generated code or commands. Tool outputs are untrusted inputs to next call. Runtime checks policy on every requested tool, never just at prompt construction. Never expose secrets to model/tool or logs. Invalid/denied calls use bounded, explicit error path. Provider interface returns typed results/tool calls/errors/optional metrics. Adapter Pattern isolates Ollama; fake implementation for tests; future providers optional. Custom runtime does not train LLMs. LangChain/LangGraph deferred.

Agent configuration snapshot preserves historical instructions/settings/references without secrets. Current tool availability and permission revocations intersect the original authorization. Do not silently substitute a changed tool implementation: validate registered version or return explicit incompatibility. No generic network, filesystem or shell tools. Start with pure bounded text formatter, parser and numeric calculator with predefined operations.
