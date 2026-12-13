---
name: implementation-planning
description: Write code-addressed executable implementation plans. Use when the agent is implementing or changing real software and this concern applies.
---
# Implementation Planning

## Trigger
Write code-addressed executable implementation plans. Do not activate for unrelated work.

## Operating procedure
Create docs/plans/<feature>.md with scoped tasks; each task names exact file paths, test to fail first, command to observe failure, minimal change, pass command, rollback notes, and invariant coverage. Preserve project patterns. For destructive migrations or external effects, request approval.

## Required output
- Decision and rationale grounded in inspected repository paths.
- Changed files or explicit reason no changes were made.
- Reproducible verification evidence or clearly marked NOT_RUN.
- Risks, rollback, and next action.

## Stop rules
Never silently change production data, publish, deploy, rotate secrets, or overwrite unrelated user changes. Obtain authorization for consequential external actions.

## Parallel scheduling
Separate read-only discovery and verification into a dependency DAG with unique task IDs. Use `runtime/accelerate.py parallel` only for trusted commands that do not write to the repository. Serialize edits, migrations and shared-state tests. Failed dependencies block downstream tasks. Inspect each result before implementation.

## Semantic evidence (v8.3)
Use `runtime/semantic.py` as documented in `integration/LIFECYCLE.md`. Preserve unresolved edges and candidate status; never skip fresh full regression based on static impact.

For dependent trusted tasks use the v8.5 multi-wave interface in README-V8.5.md; verify each intermediate candidate before advancing.

## Output quality gate (v8.6)
Use native writing-plans; derive task scopes from actual dependency and contract evidence.
Each task names a behavior oracle, exact path, dependency and rollback condition.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
