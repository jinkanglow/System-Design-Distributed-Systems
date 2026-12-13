---
name: invariant-design
description: Translate business correctness into executable invariants. Use when the agent is implementing or changing real software and this concern applies.
---
# Invariant Design

## Trigger
Translate business correctness into executable invariants. Do not activate for unrelated work.

## Operating procedure
Name authoritative state, ownership, transitions, atomicity boundaries, duplicate delivery semantics, read consistency, ordering, reconciliation, and compensations. Each invariant must map to schema constraint or code guard and at least one negative test. Prefer single transactional boundary when possible. No exactly-once end-to-end claim without defined scope.

## Required output
- Decision and rationale grounded in inspected repository paths.
- Changed files or explicit reason no changes were made.
- Reproducible verification evidence or clearly marked NOT_RUN.
- Risks, rollback, and next action.

## Stop rules
Never silently change production data, publish, deploy, rotate secrets, or overwrite unrelated user changes. Obtain authorization for consequential external actions.

## Semantic evidence (v8.3)
Use `runtime/semantic.py` as documented in `integration/LIFECYCLE.md`. Preserve unresolved edges and candidate status; never skip fresh full regression based on static impact.

## Output quality gate (v8.6)
Express each invariant as a predicate over authoritative state and allowed transitions.
Test a forbidden transition or duplicate effect at the actual enforcement boundary.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
