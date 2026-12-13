---
name: fault-injection-verification
description: Use when code handles retries, external APIs, queues, persistence, or concurrent workers.
---
# Fault Injection Verification

## When to use
Use when code handles retries, external APIs, queues, persistence, or concurrent workers.

## Procedure
Build failure matrix: timeout before commit, commit then response loss, duplicate delivery, process crash, delayed/out-of-order message, partial dependency outage, concurrent requests. Define invariants and expected post-recovery state. Inject faults in isolated test environments, never production without authorization. Verify idempotency keys, durable state, bounded retries, dead-letter/reconciliation paths, and no double side effects. Save commands and observed outcomes.

## Output contract
Repository evidence, decision record, implementation or explicit no-op, tests with commands and actual results, rollback, unresolved risks.

## Safety
Do not deploy, mutate production data, or perform destructive actions without explicit approval.

## Output quality gate (v8.6)
Inject a fault at the identified boundary, not an unrelated generic exception.
Assert durable state and external effects after recovery, not merely response status.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
