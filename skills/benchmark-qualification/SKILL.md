---
name: benchmark-qualification
description: Use to substantiate performance improvements or regressions before completion.
---
# Benchmark Qualification

## When to use
Use to substantiate performance improvements or regressions before completion.

## Procedure
Require comparable environments, reproducible setup, load shape, warmup, measurement duration, repeats, percentile distribution, error rates, resource cost, and confidence caveats. Reject single-run comparisons, client-side bottlenecks, coordinated omission, and changes in data size. Track P50/P95/P99 and throughput together. Performance claim is NOT_VERIFIED unless observed evidence is attached.

## Output contract
Repository evidence, decision record, implementation or explicit no-op, tests with commands and actual results, rollback, unresolved risks.

## Safety
Do not deploy, mutate production data, or perform destructive actions without explicit approval.

## Output quality gate (v8.6)
Freeze task, oracle, model, budget and environment before comparison.
Report failures and missing telemetry; compare correctness before speed.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
