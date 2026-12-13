---
name: using-system-design
description: Primary entry point for coding agents implementing, modifying, debugging or measuring real software. Inspect repository and choose task-specific engineering skills.
---
# Using System Design Superpowers

## Invocation contract
Read repository instructions and inspect the real code before suggesting architecture. Respect existing user edits. Do not deploy, migrate production data, publish or mutate external resources without authorization.

## Task router
- New feature: `architecture-discovery` → `constraint-reasoning` → `invariant-design` → `architecture-alternatives` → `implementation-planning` → `architecture-execution` → `runtime-verification`.
- Bug: `causal-debugging` → `critical-thinking` → targeted domain skill → `architecture-execution` → `runtime-verification`.
- Performance: `workload-and-capacity` → `performance-engineering` → `benchmark-qualification` → targeted implementation → remeasurement.
- Distributed side effects: additionally `distributed-protocols` and `fault-injection-verification`.
- Unknown codebase: `architecture-repository-map` before major design changes; use `architecture-drift` after changes.
- Simple local changes: do not force unnecessary architecture documents or irrelevant skills.

## Mandatory gates
1. Repository evidence: inspect entrypoints, tests, storage, external calls, dependency boundaries and constraints.
2. Correctness: write testable invariants and identify concurrency/failure windows where relevant.
3. Reasoning: use the decision engine in `references/DECISION-ENGINE.md` for nontrivial decisions; challenge your favored explanation.
4. Implementation: make small, reviewable changes; run focused tests then regression tests.
5. Qualification: record exact commands, exit codes and observed results. Performance requires comparable measurements.
6. Completion: report changed paths, tests actually run, residual risks and rollback. Use UNVERIFIED rather than claiming success without evidence.

## Stop rules
Never silently overwrite user work or change production resources. Never treat tests of a Skill package as proof that an Agent performs better.


## v6 Mandatory mechanism routing
Before any nontrivial software change, read `knowledge/ENGINEERING-PLAYBOOK.md`, choose task family in `knowledge/TASK-ROUTING.json`, and inspect matching entries in `knowledge/mechanisms/mechanism-cards.json`. Never load all cards indiscriminately. Record which card IDs informed the implementation and which tests were actually executed.

## v8.1 runtime dispatch
Use `runtime/runtime.py plan` first. For repeated repository discovery, use `runtime/accelerate.py index REPO EXTERNAL_INDEX.json`. Inspect changed entries and resolve imports against actual source; static imports are not runtime traces. For independent trusted read-only checks use `parallel REPO TASKS.json`; declare dependencies and never parallelize overlapping edits. For deterministic hermetic checks only, use `cache REPO EXTERNAL_CACHE --environment-id FINGERPRINT --argv JSON_ARRAY`. Cache hits are historical evidence, not fresh execution. Always rerun final release gates. Missing native upstreams must be reported; never substitute a local tool silently.

## Output quality gate (v8.6)
Route by task risk and evidence gap; load only relevant native skills and mechanism cards.
Do not force architecture artifacts on trivial edits; escalate when a concrete risk appears.
For nontrivial decisions use `references/OUTPUT-QUALITY.md` (package root). Record concrete evidence or mark the gate unresolved; do not manufacture evidence to pass.
