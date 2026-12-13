---
name: capacity-and-resources
description: Size real resource bottlenecks before scaling. Use when the agent is implementing or changing real software and this concern applies.
---
# Capacity And Resources

## Trigger
Size real resource bottlenecks before scaling. Do not activate for unrelated work.

## Operating procedure
Measure baseline throughput, p50/p95/p99 latency, queue depth, memory/CPU, storage and I/O, saturation and goodput. Estimate via transparent formulas and labeled assumptions; compare measurements. Use Little’s Law only with stable-system assumptions. Introduce queues/caches/shards only when a bottleneck is shown.

## Required output
- Decision and rationale grounded in inspected repository paths.
- Changed files or explicit reason no changes were made.
- Reproducible verification evidence or clearly marked NOT_RUN.
- Risks, rollback, and next action.

## Stop rules
Never silently change production data, publish, deploy, rotate secrets, or overwrite unrelated user changes. Obtain authorization for consequential external actions.

## Output quality gate (v8.6)
Compute peak demand, service rate and resource headroom with units and measured inputs.
Identify saturation threshold and overload behavior; unknown inputs remain unknown.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
