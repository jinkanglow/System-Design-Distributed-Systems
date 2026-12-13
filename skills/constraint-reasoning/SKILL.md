---
name: constraint-reasoning
description: Reason from forces rather than memorized architectures. Use when the agent is implementing or changing real software and this concern applies.
---
# Constraint Reasoning

## Trigger
Reason from forces rather than memorized architectures. Do not activate for unrelated work.

## Operating procedure
Define functional and nonfunctional requirements; throughput, latency, data retention, RPO/RTO, security, cost, team size. Separate known measurements, assumptions, and decisions. Generate at least two feasible options, including simplest viable monolith, and explicit rejection conditions. Do not invent load figures.

## Required output
- Decision and rationale grounded in inspected repository paths.
- Changed files or explicit reason no changes were made.
- Reproducible verification evidence or clearly marked NOT_RUN.
- Risks, rollback, and next action.

## Stop rules
Never silently change production data, publish, deploy, rotate secrets, or overwrite unrelated user changes. Obtain authorization for consequential external actions.

## Output quality gate (v8.6)
Translate user goals into measurable acceptance conditions and hard constraints.
Separate required behavior from optional design choices; do not invent SLOs.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
