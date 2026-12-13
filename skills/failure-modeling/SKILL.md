---
name: failure-modeling
description: Turn fault models into executable failure cases. Use when the agent is implementing or changing real software and this concern applies.
---
# Failure Modeling

## Trigger
Turn fault models into executable failure cases. Do not activate for unrelated work.

## Operating procedure
Model process crash, timeout, packet loss, duplicate and reordered messages, DB disconnect, disk full, partial commit, worker death, overload and clock skew. For each: triggering point, visible symptom, invariant at risk, expected recovery, test harness, evidence. Distinguish transient from permanent failure.

## Required output
- Decision and rationale grounded in inspected repository paths.
- Changed files or explicit reason no changes were made.
- Reproducible verification evidence or clearly marked NOT_RUN.
- Risks, rollback, and next action.

## Stop rules
Never silently change production data, publish, deploy, rotate secrets, or overwrite unrelated user changes. Obtain authorization for consequential external actions.

## Output quality gate (v8.6)
Enumerate failure points around each irreversible side effect and durable commit.
For each relevant failure show surviving state, recovery owner and expected observable result.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
