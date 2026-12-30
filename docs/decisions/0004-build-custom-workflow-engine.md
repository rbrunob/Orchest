# ADR 0004 — Custom workflow engine and agent runtime

Status: Accepted in planning; implementation unverified.

## Context
Learning and product differentiation require actual orchestration, not merely wrapping a framework.

## Alternatives considered
LangChain/LangGraph as core or a complete automation platform clone.

## Decision
Build own DAG validator/resolver, executor registry, execution state, bounded agent runtime and LLMProvider adapter. No graph loops or parallel branch execution.

## Consequences
Own correctness and failure handling; limited node types and single path make MVP realistic.
