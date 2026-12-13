---
name: concurrency-and-os
description: Reason about processes, memory, scheduling and concurrency. Use when the agent is implementing or changing real software and this concern applies.
---
# Concurrency And Os

## Trigger
Reason about processes, memory, scheduling and concurrency. Do not activate for unrelated work.

## Operating procedure
Use OSTEP mechanisms: shared-state race, lock granularity, atomic operations, blocking vs spinning, queueing, memory budgets, process lifecycle, fsync and crash windows. Identify contention and lock order; produce deterministic race tests and resource-bound tests. Do not claim scheduling or memory behavior without profiling.

## Required output
- Decision and rationale grounded in inspected repository paths.
- Changed files or explicit reason no changes were made.
- Reproducible verification evidence or clearly marked NOT_RUN.
- Risks, rollback, and next action.

## Stop rules
Never silently change production data, publish, deploy, rotate secrets, or overwrite unrelated user changes. Obtain authorization for consequential external actions.

## Output quality gate (v8.6)
Identify shared state, ownership, synchronization and happens-before relationships.
Construct an interleaving that violates the invariant and a deterministic regression test.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
