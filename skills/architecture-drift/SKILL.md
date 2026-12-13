---
name: architecture-drift
description: Detect discrepancies between planned and implemented software. Use when the agent is implementing or changing real software and this concern applies.
---
# Architecture Drift

## Trigger
Detect discrepancies between planned and implemented software. Do not activate for unrelated work.

## Operating procedure
Reconstruct actual import/call/data flow after change. Compare with approved boundary and dependency rules; flag new cycles, unexpected direct DB access, ownership leaks, undocumented APIs, bypassed guards. Use Archify if available, otherwise repository-native analysis; never claim Archify ran unless it did.

## Required output
- Decision and rationale grounded in inspected repository paths.
- Changed files or explicit reason no changes were made.
- Reproducible verification evidence or clearly marked NOT_RUN.
- Risks, rollback, and next action.

## Stop rules
Never silently change production data, publish, deploy, rotate secrets, or overwrite unrelated user changes. Obtain authorization for consequential external actions.

## Semantic evidence (v8.3)
Use `runtime/semantic.py` as documented in `integration/LIFECYCLE.md`. Preserve unresolved edges and candidate status; never skip fresh full regression based on static impact.

## Output quality gate (v8.6)
Compare approved dependency rules against before/after native graph; distinguish preexisting violations.
Provide a new violating edge with source location or state no observed new violation.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
