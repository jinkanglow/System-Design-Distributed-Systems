---
name: architecture-discovery
description: Repository-grounded discovery and architecture reconstruction. Use when the agent is implementing or changing real software and this concern applies.
---
# Architecture Discovery

## Trigger
Repository-grounded discovery and architecture reconstruction. Do not activate for unrelated work.

## Operating procedure
Inventory entry points, module boundaries, data owners, schema/migrations, dependency manifests, tests, CI, deploy and configuration. Use static dependency mapping, optionally Archify when installed; confirm findings by inspecting code. Produce docs/architecture/current-state.md with path-based evidence, dependency cycles, existing conventions, risks. No invented endpoints.

## Required output
- Decision and rationale grounded in inspected repository paths.
- Changed files or explicit reason no changes were made.
- Reproducible verification evidence or clearly marked NOT_RUN.
- Risks, rollback, and next action.

## Stop rules
Never silently change production data, publish, deploy, rotate secrets, or overwrite unrelated user changes. Obtain authorization for consequential external actions.

## Output quality gate (v8.6)
Trace one real request from entrypoint through authoritative write and response, including failure branch.
Identify unresolved dynamic edges instead of inventing a complete map.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
