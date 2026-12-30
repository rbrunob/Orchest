# ADR 0006 — Local AI provider

Status: Accepted in planning; implementation unverified.

## Context
R$0 budget and public demo cannot depend on paid inference.

## Alternatives considered
Paid cloud model as default; demo-only AI; train own model.

## Decision
Use compatible local Ollama model through LLMProvider, typed/validated tool calling; no paid service; simulation for demo.

## Consequences
Hardware/model compatibility uncertain; run smoke early; mock cannot satisfy real run acceptance. Future providers via adapter.
