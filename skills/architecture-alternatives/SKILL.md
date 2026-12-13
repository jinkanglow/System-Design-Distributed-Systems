---
name: architecture-alternatives
description: Use when selecting architecture patterns or deciding whether to add infrastructure.
---
# Architecture Alternatives

## When to use
Use when selecting architecture patterns or deciding whether to add infrastructure.

## Procedure
Describe workload and correctness constraints; enumerate simple baseline and at least one alternative. Evaluate consistency, failure domains, operational complexity, migration cost, reversibility and observability. Use a decision table with explicit evidence. Reject technologies without a concrete constraint they satisfy. Never propose microservices solely for future scale. Record an ADR and a rollback path.

## Output contract
Repository evidence, decision record, implementation or explicit no-op, tests with commands and actual results, rollback, unresolved risks.

## Safety
Do not deploy, mutate production data, or perform destructive actions without explicit approval.

## Output quality gate (v8.6)
Compare viable designs against the same workload and failure constraints; reject each losing option with a concrete condition.
Show a simpler option and the measurable trigger for escalation.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
