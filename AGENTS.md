# Orchest repository instructions

## Mission
Build an original hybrid AI workflow orchestration MVP while helping Bruno learn Backend, AI Engineering, Cybersecurity, and architecture. Public free demo + complete local edition; R$0 paid services; code, UI and repository docs in English. Do not recreate an existing product.

## Canonical context
Read ORCHEST-PLAN.md and STATUS.md before starting work. For each task read only the relevant product, architecture, security, development and learning documents indexed by docs/README.md. Respect approved ADRs and MVP acceptance. If instructions diverge, follow current user guidance and explicitly resolve the conflict. Do not duplicate global instructions across agent-specific files.

The repository is https://github.com/rbrunob/Orchest. Inspect the actual checkout, branch and diff before starting; the planning files are not proof of completed implementation. For Day 1, use docs/development/day-01-bootstrap.md.

## Development rules
- Work on the approved roadmap phase and small verifiable slices. Start read-only inspection, propose plan and checks; get approval for material architecture/scope/dependency changes or external publication. Do not commit/push/deploy without authorization.
- Recommend a branch name before each feature or roadmap slice and a Conventional Commit message when a coherent change is ready to commit. Bruno creates branches. Follow the [development workflow](docs/development/setup.md#dev-workflow).
- When a branch is ready for a pull request, prepare the English PR title, description, and extended merge commit description. Recommend Squash and merge by default and explain when another method better serves the branch history.
- Explain unfamiliar concepts and trade-offs before large changes, offer focused exercises; do not hide complexity behind generated code. Use learning/planning/implementation/review/challenge modes. 
- Modular Python backend, explicit domain/application/infrastructure boundaries, own graph engine and bounded agent runtime, typed contracts, PostgreSQL authoritative; no paid API reliance.
- Organize the frontend by feature and import public APIs through the folder entry point. Define a feature's single standalone public component as a named export in `index.tsx`. Use Compound Components when consumers need to arrange, omit, or combine distinct parts. Define those parts in contextual files and group them under a public namespace in `index.ts`. See docs/development/frontend-conventions.md.
- Use descriptive `*.spec.ts` or `*.spec.tsx` names for frontend tests, including colocated tests such as `health.spec.tsx`. Python tests follow Pytest `test_*.py` naming.
- Keep shared, immutable application configuration in one configuration file per app. See the [application configuration rules](docs/development/setup.md#application-configuration).
- Security by design: deny-by-default tool permission intersection and limits, validate model outputs and args, no arbitrary code/shell/network, no secrets/sensitive actual data in public files or logs. Bind local-only by default, no public live API. Demo simulation explicitly labeled; do not substitute demo for real local acceptance.
- Prefer small code changes; preserve prior working behavior. Generate contracts from OpenAPI, never hand-edit generated code; validate at runtime. Review migrations. Do not bypass or suppress checks to claim success.
- Test critical success and failure paths. Update the relevant ADRs and guides when decisions change.
- The assistant owns the verification log in `STATUS.md` in every working mode, including when Bruno writes the implementation or runs the checks. Record commands, observed results, remaining issues, and the next step as milestones are verified. Attribute results to whoever ran the checks and identify verification still pending.
