---
name: architecture-repository-map
description: Use when onboarding an unfamiliar codebase or before changing subsystem boundaries.
---
# Architecture Repository Map

## When to use
Use when onboarding an unfamiliar codebase or before changing subsystem boundaries.

## Procedure
Inspect actual source, dependency manifests, entry points, API handlers, data models, migrations, job workers, infra config and tests. Construct a dependency graph with file paths and call edges. Identify runtime boundaries and state owners, not merely directory names. Mark unverified dynamic dependencies. Prefer repository-native static analyzers when present; optional archify integration only if installed and verified. Produce architecture-map.md with evidence links to paths and uncertainty.

## Output contract
Repository evidence, decision record, implementation or explicit no-op, tests with commands and actual results, rollback, unresolved risks.

## Safety
Do not deploy, mutate production data, or perform destructive actions without explicit approval.

## Incremental discovery
Use the v8.1 index outside the target repository. Reuse unchanged Python AST entries; inspect deleted and changed paths. Resolve dynamic imports, dependency injection, entrypoints and actual execution paths separately. If Archify is available, inspect its native instructions and use its actual interface; the local index is not Archify.

## Semantic evidence (v8.3)
Use `runtime/semantic.py` as documented in `integration/LIFECYCLE.md`. Preserve unresolved edges and candidate status; never skip fresh full regression based on static impact.

## Output quality gate (v8.6)
Use native Archify facts; resolve changed symbols and callers against actual source.
Label static edges, unresolved calls and runtime observations separately.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
