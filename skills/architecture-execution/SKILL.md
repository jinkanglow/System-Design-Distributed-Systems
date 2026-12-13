---
name: architecture-execution
description: Implement design with a closed evidence loop. Use when the agent is implementing or changing real software and this concern applies.
---
# Architecture Execution

## Trigger
Implement design with a closed evidence loop. Do not activate for unrelated work.

## Operating procedure
Work in isolated branch/worktree when available. Implement one vertical slice at a time. For each task: RED failing test -> GREEN minimal code -> REFACTOR -> integration test -> record evidence. If plan conflicts with repo, record decision and revise plan. Do not fabricate tool execution or commit hashes.

## Required output
- Decision and rationale grounded in inspected repository paths.
- Changed files or explicit reason no changes were made.
- Reproducible verification evidence or clearly marked NOT_RUN.
- Risks, rollback, and next action.

## Stop rules
Never silently change production data, publish, deploy, rotate secrets, or overwrite unrelated user changes. Obtain authorization for consequential external actions.

## Output quality gate (v8.6)
Use native TDD; implement the smallest vertical behavior change, preserving existing contracts.
Show failing behavior before fix and passing behavior after; unrelated failure is not RED.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
