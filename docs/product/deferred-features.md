# Deferred features

These ideas are not MVP requirements. Do not implement them or introduce dependencies for them during the current release.

## Independent Review / Review Panel (working names)

**Status:** On hold.  
**Origin:** User-proposed optional review of a main AI response by a configurable number of other models, using user-authored evaluation instructions, returning findings, reasons and potential corrections.

**Why deferred:** The proposal introduces material latency, token cost, prompt injection and privacy risks; models may share biases or errors. Agreement is not proof of correctness or impartiality. A complicated revision/verification pipeline could reduce usability. The feature does not strengthen the core v0.1.0 acceptance criteria enough to warrant the added scope at this time.

**Reconsider only after MVP:** Validate a concrete high-value use case against a simple baseline. Explore explicit reusable user-defined quality criteria, deterministic checks first, and optional external review for exceptions. Measure quality with a representative benchmark and human evaluation; measure latency, cost, partial failures and privacy impact. Do not claim impartiality or guarantee quality. Any external model/provider or paid service requires a separate decision. No experiment size, threshold or provider is approved yet.
