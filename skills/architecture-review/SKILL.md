---
name: architecture-review
description: Independent architecture and code review. Use when the agent is implementing or changing real software and this concern applies.
---
# Architecture Review

## Trigger
Independent architecture and code review. Do not activate for unrelated work.

## Operating procedure
Review spec compliance first, then implementation quality: correctness, security, operations, changeability, resource cost, and rollback. Prioritize critical/major/minor findings with file/line and reproducible test. Check that simpler option was considered. Review cannot replace runtime tests.

## Required output
- Decision and rationale grounded in inspected repository paths.
- Changed files or explicit reason no changes were made.
- Reproducible verification evidence or clearly marked NOT_RUN.
- Risks, rollback, and next action.

## Stop rules
Never silently change production data, publish, deploy, rotate secrets, or overwrite unrelated user changes. Obtain authorization for consequential external actions.

## Output quality gate (v8.6)
Review changed behavior against requirements and failure paths before style.
Each blocking finding needs a concrete counterexample and affected path.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
