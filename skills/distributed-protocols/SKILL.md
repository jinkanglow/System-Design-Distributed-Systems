---
name: distributed-protocols
description: Reason about networks, coordination and consistency. Use when the agent is implementing or changing real software and this concern applies.
---
# Distributed Protocols

## Trigger
Reason about networks, coordination and consistency. Do not activate for unrelated work.

## Operating procedure
Use Vitillo and Tanenbaum/van Steen: RPC ambiguity, partial failure, failure detection, clock uncertainty, consensus only when needed, leader epochs/fencing, replication, client-centric consistency, retries and idempotency. Document timeout budgets, replay behavior, stale-read tolerance and failover tests.

## Required output
- Decision and rationale grounded in inspected repository paths.
- Changed files or explicit reason no changes were made.
- Reproducible verification evidence or clearly marked NOT_RUN.
- Risks, rollback, and next action.

## Stop rules
Never silently change production data, publish, deploy, rotate secrets, or overwrite unrelated user changes. Obtain authorization for consequential external actions.

## Output quality gate (v8.6)
Use native consistency-coordination; trace lost response after remote commit and stale leader behavior where relevant.
Specify idempotency scope, retry owner, fencing and observable failure outcome.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
