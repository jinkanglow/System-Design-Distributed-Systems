---
name: performance-engineering
description: Use when latency, throughput, CPU, memory, storage, or network performance is a requirement or reported defect.
---
# Performance Engineering

## When to use
Use when latency, throughput, CPU, memory, storage, or network performance is a requirement or reported defect.

## Procedure
Follow Brendan Gregg's method: define system under test and representative workload; establish baseline with units, percentiles and sampling window. For each relevant resource inspect Utilization, Saturation, Errors (USE); for services inspect Rate, Errors, Duration (RED). Investigate CPU on-CPU/off-CPU, run queues, lock contention, memory pressure/PSI, filesystem I/O, disk latency, network retransmits, database wait events. Distinguish queueing delay from service time. Form hypothesis -> instrumentation -> data -> revised hypothesis. Profile and trace the critical path before tuning. Compare before/after under matched workloads with variance, warm-up, sample counts, and resource cost. Stop if measurement is unavailable; output NOT_MEASURED and instrumentation plan, not an invented speedup.

Required artifacts: baseline.json, experiment.md, before-after.md. No unconditional use of privileged BPF/perf; check environment and permission first.

## Output contract
Repository evidence, decision record, implementation or explicit no-op, tests with commands and actual results, rollback, unresolved risks.

## Safety
Do not deploy, mutate production data, or perform destructive actions without explicit approval.

## Output quality gate (v8.6)
Measure latency distribution, throughput and resource saturation under comparable workload.
Reject speedup if correctness, workload or measurement boundary differs.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
