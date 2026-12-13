---
name: workload-and-capacity
description: Use for capacity planning, resource sizing, and scalability claims.
---
# Workload And Capacity

## When to use
Use for capacity planning, resource sizing, and scalability claims.

## Procedure
Specify workload distribution, burst factor, concurrency, payload, read/write ratio, retention and peak hours. Apply Little's Law only to stable measured/assumed conditions with units; model queueing sensitivity near saturation. Use Amdahl's Law to expose serial bottlenecks. State assumptions separately and run sensitivity analysis; never turn a hypothetical QPS into an observed metric. Compare cost/performance and scale-up versus scale-out, including failure and deployment costs.

## Output contract
Repository evidence, decision record, implementation or explicit no-op, tests with commands and actual results, rollback, unresolved risks.

## Safety
Do not deploy, mutate production data, or perform destructive actions without explicit approval.

## Output quality gate (v8.6)
Describe arrival distribution, concurrency, payload mix and service demand.
Separate measured baseline from projected demand; test burst and steady-state separately.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
