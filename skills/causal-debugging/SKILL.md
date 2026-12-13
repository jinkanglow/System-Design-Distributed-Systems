---
name: causal-debugging
description: Use when defects are intermittent, distributed, or multi-layer and the root cause is not demonstrated.
---
# Causal Debugging

## When to use
Use when defects are intermittent, distributed, or multi-layer and the root cause is not demonstrated.

## Procedure
Reconstruct symptom -> trigger -> execution path -> state transition -> observable consequence. Build a causal graph with evidence at each edge; mark unobserved edges. Reproduce minimally; change one variable; preserve failing test; confirm fix against original reproduction and negative controls. Distinguish correlation from causation. If unable to reproduce, instrument rather than patch at random.

## Output contract
Repository evidence, decision record, implementation or explicit no-op, tests with commands and actual results, rollback, unresolved risks.

## Safety
Do not deploy, mutate production data, or perform destructive actions without explicit approval.

## Output quality gate (v8.6)
Invoke native thinking-scientific-method and systematic-debugging when multiple causes survive.
Use a discriminating observation to eliminate alternatives before changing code.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
